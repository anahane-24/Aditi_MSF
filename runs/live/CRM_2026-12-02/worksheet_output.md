# Worksheet — Salesforce_Inc._20261202_181952_524415_Eastern Standard Time

Method: five-year owner-cash-flow DCF with Gordon-growth terminal value; 5-year projection. The rates come from the team-authored `config/valuation_worksheet_inputs.md`.

## Owner cash flow

Net income $7,457,000,000 + depreciation $3,631,000,000 - capital spending $594,000,000 = **$10,494,000,000**.

- Net income source: `NetIncomeLoss`; period end 2026-01-31; accession `0001108524-26-000060`; 10-K filed 2026-03-02.
- Depreciation source: `DepreciationAndAmortization`; period end 2026-01-31; accession `0001108524-26-000060`; 10-K filed 2026-03-02.
- Capital spending source: `PaymentsToAcquirePropertyPlantAndEquipment`; period end 2026-01-31; accession `0001108524-26-000060`; 10-K filed 2026-03-02.

## Value range

Formula: project owner cash flow for each year; discount each cash flow; calculate terminal value as final-year cash flow × (1 + terminal growth) / (discount rate - terminal growth); discount terminal value; add the present values; divide by diluted shares.

| Case | 5-year growth | Discount rate | Terminal growth | Owner-cash-flow value per diluted share |
|---|---:|---:|---:|---:|
| Bear | 4.0% | 10.0% | 2.0% | $152.26 |
| Base | 7.0% | 9.0% | 2.5% | $209.73 |
| Bull | 10.0% | 8.5% | 3.0% | $277.38 |

Diluted shares: 956,000,000; source `WeightedAverageNumberOfDilutedSharesOutstanding`; period end 2026-01-31; accession `0001108524-26-000060`; 10-K filed 2026-03-02.

This calculator uses the course definition of owner cash flow as an equity cash-flow proxy. It divides that value by diluted shares. It does not call the result enterprise value or subtract debt again. The course formula is simplified and does not include working-capital changes. The source file also lists terminal multiples; this implementation uses its explicit Gordon-growth formula and does not use those multiples.

Market close: $192.37 on 2026-12-02 (LSEG Data Library: TR.PriceClose). Margin of safety against base case: 8.28%. ROE using average equity: 12.40%. Debt/equity, including current and noncurrent debt: 24.41%.

Deciding number: Margin of Safety percentage against base-case value; measured value: 8.28%.

## Quantitative decision screen

Rule result: **Hold candidate**. Reason: Price and cash-flow gates fit Hold; the persona must confirm stable competitive advantages. Allocation tier: none; allocation: 0.0%. Dollar purchase size: $0.00.

## Policy reconciliation status

The investor persona, valuation input specification, and calculator rules are fully reconciled on the course formula (net income + depreciation - capital spending), the 3-case DCF rates, the Margin of Safety deciding number, and the $10,000,000 USD client portfolio size.
