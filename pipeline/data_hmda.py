"""Mortgage denial rates by state from HMDA (FFIEC Data Browser API). Writes data/mortgage_denials.json.
Usage: python pipeline/data_hmda.py [year]"""
import gzip, json, sys, time, urllib.request
from datetime import date
from pathlib import Path

H = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36', 'Accept': 'application/json, text/plain, */*', 'Accept-Language': 'en-US,en;q=0.9'}
API = 'https://ffiec.cfpb.gov/v2/data-browser-api/view'
STATES = {'AL': 'Alabama', 'AK': 'Alaska', 'AZ': 'Arizona', 'AR': 'Arkansas', 'CA': 'California', 'CO': 'Colorado', 'CT': 'Connecticut', 'DE': 'Delaware',
          'DC': 'District of Columbia', 'FL': 'Florida', 'GA': 'Georgia', 'HI': 'Hawaii', 'ID': 'Idaho', 'IL': 'Illinois', 'IN': 'Indiana', 'IA': 'Iowa',
          'KS': 'Kansas', 'KY': 'Kentucky', 'LA': 'Louisiana', 'ME': 'Maine', 'MD': 'Maryland', 'MA': 'Massachusetts', 'MI': 'Michigan', 'MN': 'Minnesota',
          'MS': 'Mississippi', 'MO': 'Missouri', 'MT': 'Montana', 'NE': 'Nebraska', 'NV': 'Nevada', 'NH': 'New Hampshire', 'NJ': 'New Jersey',
          'NM': 'New Mexico', 'NY': 'New York', 'NC': 'North Carolina', 'ND': 'North Dakota', 'OH': 'Ohio', 'OK': 'Oklahoma', 'OR': 'Oregon',
          'PA': 'Pennsylvania', 'RI': 'Rhode Island', 'SC': 'South Carolina', 'SD': 'South Dakota', 'TN': 'Tennessee', 'TX': 'Texas', 'UT': 'Utah',
          'VT': 'Vermont', 'VA': 'Virginia', 'WA': 'Washington', 'WV': 'West Virginia', 'WI': 'Wisconsin', 'WY': 'Wyoming'}


def get(path):
    for a in range(5):
        try:
            req = urllib.request.Request(f'{API}/{path}', headers=H)
            raw = urllib.request.urlopen(req, timeout=120).read()
            return json.loads(gzip.decompress(raw) if raw[:2] == bytes([31, 139]) else raw)['aggregations']
        except Exception:
            time.sleep(5 * (a + 1))
    raise RuntimeError(path)


def rates(aggs, key):
    out = {}
    for r in aggs:
        k = r[key]
        out.setdefault(k, {'1': 0, '2': 0, '3': 0})[r['actions_taken']] += r['count']
    return {k: (v['3'] / max(v['1'] + v['2'] + v['3'], 1), v['1'] + v['2'] + v['3']) for k, v in out.items()}


def available_year():
    y = date.today().year
    for cand in (y - 1, y - 2):
        try:
            if get(f'aggregations?states=DE&years={cand}&actions_taken=1,2,3&loan_purposes=1'):
                return cand
        except RuntimeError:
            continue
    raise RuntimeError('no HMDA year available')


year = int(sys.argv[1]) if len(sys.argv) > 1 else available_year()
rows, nat = [], {}
for code, name in STATES.items():
    p = rates(get(f'aggregations?states={code}&years={year}&actions_taken=1,2,3&loan_purposes=1,2,31,32'), 'loan_purposes')
    prev = rates(get(f'aggregations?states={code}&years={year - 1}&actions_taken=1,2,3&loan_purposes=1'), 'loan_purposes')
    rows.append(dict(state=name, apps=p['1'][1], purchase=p['1'][0], prev=prev['1'][0], refi=p['31'][0], cashout=p['32'][0], improve=p['2'][0]))
    time.sleep(0.3)
np_ = rates(get(f'nationwide/aggregations?years={year}&actions_taken=1,2,3&loan_purposes=1,2,31,32'), 'loan_purposes')
nprev = rates(get(f'nationwide/aggregations?years={year - 1}&actions_taken=1,2,3&loan_purposes=1'), 'loan_purposes')
pct = lambda x: f'{x * 100:.1f}%'
by = sorted(rows, key=lambda r: -r['purchase'])
lo = sorted(rows, key=lambda r: r['purchase'])
lst = lambda rs: ', '.join(r['state'] + ' (' + pct(r['purchase']) + ')' for r in rs)
findings = [
    f"Nationally, {pct(np_['1'][0])} of home purchase mortgage applications that reached a decision were denied in {year}, "
    f"{'up' if np_['1'][0] > nprev['1'][0] else 'down'} from {pct(nprev['1'][0])} in {year - 1}.",
    f"Highest purchase denial rates: {lst(by[:3])}.",
    f"Lowest: {lst(lo[:3])}.",
    f"Home improvement loans are the hardest to get: {pct(np_['2'][0])} of applications were denied nationally.",
    f"Refinancing is harder to get approved than buying: {pct(np_['31'][0])} of rate-and-term refinance and {pct(np_['32'][0])} of cash-out refinance applications were denied.",
]
out = {
    'title': f'Mortgage Denial Rates by State ({year} HMDA Data)',
    'as_of': f'{year} HMDA data, retrieved {date.today().isoformat()}',
    'source': 'FFIEC Home Mortgage Disclosure Act (HMDA) Data Browser',
    'source_url': 'https://ffiec.cfpb.gov/data-browser/',
    'findings': findings,
    'bars': {'title': f'Highest home purchase denial rates, {year}', 'items': [{'label': r['state'], 'value': round(r['purchase'] * 100, 1), 'display': pct(r['purchase'])} for r in by[:12]]},
    'note': ('Denial rate = applications denied divided by applications that reached a decision (originated, approved but not accepted, or denied). '
             'Withdrawn and incomplete files are excluded. Source: FFIEC HMDA Data Browser.'),
    'search_placeholder': 'Search your state…',
    'columns': [{'key': 'state', 'label': 'State', 'primary': True}, {'key': 'purchase', 'label': f'Purchase denial rate'},
                {'key': 'change', 'label': f'vs {year - 1}'}, {'key': 'apps', 'label': 'Purchase decisions'},
                {'key': 'refi', 'label': 'Refinance'}, {'key': 'cashout', 'label': 'Cash-out refi'},
                {'key': 'improve', 'label': 'Home improvement'}],
    'rows': [{'state': r['state'], 'purchase': pct(r['purchase']), 'change': f"{(r['purchase'] - r['prev']) * 100:+.1f} pts", 'apps': f"{r['apps']:,}",
              'refi': pct(r['refi']), 'cashout': pct(r['cashout']), 'improve': pct(r['improve'])} for r in rows],
}
Path('data/mortgage_denials.json').write_text(json.dumps(out, indent=1), encoding='utf-8')
print('\n'.join(findings))
