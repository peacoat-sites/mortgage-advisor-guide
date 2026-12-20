---
title: "Mortgage Payment Calculator 2026,  Estimate Your Monthly Payment"
hide_title: true
description: "Calculate your exact monthly mortgage payment including principal, interest, taxes, and insurance. Instantly compare 15-year vs 30-year terms."
date: 2026-05-21
layout: "page"
author: "Mortgage Advisor Guide Editorial Team"
author_slug: "editorial-team"
author_title: "Editorial team"
---
## Mortgage Payment Calculator

Calculate your complete monthly mortgage payment,  including taxes and insurance,  in seconds.

{{< mortgage-calculator >}}

*Rates are estimates. Contact a licensed mortgage professional for a personalized quote.*

## How this calculator works

The calculator estimates a fixed-rate loan with equal monthly payments. It converts the annual interest rate to a monthly rate by dividing by 100 and then by 12. It converts the term in years to a number of monthly payments by multiplying by 12. The standard payment is then:

payment = loan amount × monthly rate ÷ (1 − (1 + monthly rate)^−payments)

If the rate is 0, the payment is the loan amount divided by the number of payments.

To build the schedule, the script steps through the loan one month at a time. Each month, interest is the current balance times the monthly rate. The rest of the payment, which is the standard payment plus any extra amount, reduces the balance. The loop stops when the balance falls to 50 cents or less. It runs twice, once with no extra payment and once with the extra payment entered. The first run drives the "Standard schedule" line and the savings comparison. The second drives total interest, total of payments, the payoff date, and the solid chart line.

## What the inputs mean

- **Loan amount:** the amount borrowed, not the home price. It starts at 350000. If it is blank or zero, the results stop updating.
- **Interest rate:** the annual rate in percent. It starts at 6.5, accepts steps of 0.01, and the field allows up to 25. A blank rate is treated as 0.
- **Loan term:** a dropdown with 30, 20, 15, and 10 years. If no valid value is read, the script falls back to 30.
- **Extra monthly payment:** an optional amount added to every payment. It starts at 0 and moves in steps of 25.

The "Monthly payment" card always shows the standard payment without the extra amount. The interest, total, and payoff figures include the extra amount.

## Assumptions and limits

The calculation covers principal and interest only. Property tax, homeowners insurance, PMI, HOA dues, closing costs, and lender fees are not included, even though the introduction above the tool mentions taxes and insurance. The monthly payment shown will therefore be lower than a full housing payment.

The rate is treated as fixed for the whole term, so adjustable rates are not modeled. The extra payment is applied in every month from the first, and the tool has no option for one-time lump sums or extra amounts that change over time. The payoff date is simply today's date plus the number of months needed, so it does not reflect a real first-payment date. Amounts are rounded to whole dollars for display. The amortization table shows one row per year, with the principal paid, interest paid, and ending balance for that year.

The tool does not compare 15-year and 30-year loans side by side. To compare terms, change the dropdown and note each result.

## How to use the result

Use the monthly payment as the principal and interest portion of a budget, then add your own estimates for taxes, insurance, and any PMI or HOA charges. Compare terms by switching the dropdown and weighing the higher monthly payment of a shorter term against its lower total interest. To test extra payments, enter an amount and read the savings box, which shows the time and interest saved against the standard schedule.

Before relying on any figure, request a written quote from a licensed lender. Also ask whether extra payments are applied to principal and whether any prepayment terms apply.
