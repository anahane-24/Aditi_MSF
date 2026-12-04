# Worksheet — DOCUSIGN_INC._20261204_105149_317547_Eastern Standard Time

Method: five-year owner-cash-flow DCF with Gordon-growth terminal value; 5-year projection. The rates come from the team-authored `config/valuation_worksheet_inputs.md`.

## Owner cash flow

Net income $309,085,000 + depreciation $100,000,000 - capital spending $106,445,000 = **$302,640,000**.

- Net income source: `NetIncomeLoss`; period end 2026-01-31; accession `0001261333-26-000021`; 10-K filed 2026-03-18.
- Depreciation source: `Depreciation`; period end 2026-01-31; accession `0001261333-26-000021`; 10-K filed 2026-03-18.
- Capital spending source: `PaymentsToAcquirePropertyPlantAndEquipment`; period end 2026-01-31; accession `0001261333-26-000021`; 10-K filed 2026-03-18.

## Value range

Formula: project owner cash flow for each year; discount each cash flow; calculate terminal value as final-year cash flow × (1 + terminal growth) / (discount rate - terminal growth); discount terminal value; add the present values; divide by diluted shares.

| Case | 5-year growth | Discount rate | Terminal growth | Owner-cash-flow value per diluted share |
|---|---:|---:|---:|---:|
| Bear | 4.0% | 10.0% | 2.0% | $20.07 |
| Base | 7.0% | 9.0% | 2.5% | $27.65 |
| Bull | 10.0% | 8.5% | 3.0% | $36.57 |

Diluted shares: 209,118,000; source `WeightedAverageNumberOfDilutedSharesOutstanding`; period end 2026-01-31; accession `0001261333-26-000021`; 10-K filed 2026-03-18.

This calculator uses the course definition of owner cash flow as an equity cash-flow proxy. It divides that value by diluted shares. It does not call the result enterprise value or subtract debt again. The course formula is simplified and does not include working-capital changes. The source file also lists terminal multiples; this implementation uses its explicit Gordon-growth formula and does not use those multiples.

Market close: $76.72 on 2026-12-03 (LSEG Data Library: TR.PriceClose). Margin of safety against base case: -177.46%. ROE using average equity: 15.77%. Debt/equity, including current and noncurrent debt: 0.00%.

Deciding number: Margin of Safety percentage against base-case value; measured value: -177.46%.

## Quantitative decision screen

Rule result: **Sell / Avoid**. Reason: At least one written Sell / Avoid condition is true. Allocation tier: none; allocation: 0.0%. Dollar purchase size: $0.00.

## Policy reconciliation status

The investor persona, valuation input specification, and calculator rules are fully reconciled on the course formula (net income + depreciation - capital spending), the 3-case DCF rates, the Margin of Safety deciding number, and the $10,000,000 USD client portfolio size.
