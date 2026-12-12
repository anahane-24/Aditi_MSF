# Microsoft Corporation (MSFT) - Client Report

**Prepared from:** saved MSFT-AAPL run, December 10, 2026.  
**Market price used:** $457.89, LSEG close dated December 9, 2026.

## 1. Result

**Call: Hold (valuation-based; model confidence Low).** The share price is inside the model's bear-to-bull value range. This is a neutral valuation view. It is not a Buy or Sell call, and it does not set a client-specific portfolio allocation.

## 2. Why

The five-period FCFE-proxy screening model gives a range of **$406.65 to $502.04 per share**. Its base case is **$454.38**. At the saved $457.89 market price, the share price is near the base case and within the range. The saved recommendation is therefore Hold.

The peer cross-check gives a much higher implied value of **$751.51 per share**. This uses one peer, Apple, and is not a peer median or a price target. The difference from the base DCF is **65.4%**. This disagreement, plus the low model confidence, means the Hold view needs caution.

Microsoft's FY2026 revenue was **$331.839 billion**, up **17.8%** from FY2025. Operating income was **$155.237 billion**, and the operating margin was **46.78%**. FY2026 operating cash flow was **$182.935 billion** and capital expenditure was **$115.948 billion**, for a **$66.987 billion** cash-flow proxy. These results support business strength, but they do not remove valuation or model uncertainty.

## 3. Where to find the proof

- **Business and financial results:** this report's *Business context* and *Financial evidence* sections.
- **Value range and peer comparison:** *Valuation evidence* below.
- **Limits and warnings:** *Model limits* below.
- **Claim checks:** the saved [26-claim verification table](final_report.md) and [verification marks](verification_marks.json). The marks check selected claims and calculations; they do not prove the valuation is correct.

## Business context

Microsoft's Form 10-K describes a broad technology business with three reportable segments: Productivity and Business Processes, Intelligent Cloud, and More Personal Computing. Its SEC SIC is 7372. The SIC is a screening clue; the filing confirms the company's multi-segment technology business.

## Financial evidence

| FY2026 measure | Value | Source |
|---|---:|---|
| Revenue | $331.839 billion | 10-K accession `0001193125-26-323660`, line 1377; FY ended June 30, 2026 |
| Operating income | $155.237 billion | 10-K accession `0001193125-26-323660`, line 1410; FY ended June 30, 2026 |
| Net income | $133.749 billion | 10-K accession `0001193125-26-323660`, line 1429; FY ended June 30, 2026 |
| Diluted EPS | $17.95 | 10-K accession `0001193125-26-323660`, line 1444; FY ended June 30, 2026 |
| Operating cash flow | $182.935 billion | 10-K accession `0001193125-26-323660`, line 1716; FY ended June 30, 2026 |
| Capital expenditure | $115.948 billion | 10-K accession `0001193125-26-323660`, line 1770; FY ended June 30, 2026 |

The report calculates free cash flow as operating cash flow less capital expenditure: **$182.935 billion - $115.948 billion = $66.987 billion**. The valuation's starting cash-flow proxy is CFO less gross capital expenditure. The run labels this an FCFE proxy and assumes zero net borrowing. It is not standard FCFE or FCFF.

## Valuation evidence

| Case | Screening value per share | Upside or downside vs. $457.89 |
|---|---:|---:|
| Bear | $406.65 | -11.2% |
| Base | $454.38 | -0.8% |
| Bull | $502.04 | +9.6% |

The run uses five LSEG annual revenue consensus periods, a five-period FCFE-proxy screening model, and a dated market price of $457.89. Its full FCFF model was unavailable. The FCFE-proxy model places the price within the bear/base/bull range, which produced the saved Hold recommendation.

The single-peer P/E check uses Apple's $354.05 close dated December 8, 2026, and calculated TTM EPS of $9.05. That gives an Apple P/E of 39.13x. Applying that multiple to Microsoft's calculated TTM EPS of $19.20 gives **$751.51 per share**. This is one-peer context only. It does not replace the DCF or set the recommendation.

## Model limits

- **Model confidence is Low.** This describes evidence and method coverage. It is not a probability that the value is correct.
- The five-period FCFE-proxy model is a screening method. It assumes zero net borrowing and is not standard FCFE or FCFF.
- The full FCFF valuation was unavailable because the saved run lacked a dated market cost of debt and a WACC from CAPM and market-value capital structure. Normalized operating working-capital inputs were also flagged as unavailable.
- The live LSEG lookup failed. The run reused recent saved LSEG price and beta observations. Check the source dates before relying on them.
- Only 55.3% of the current fiscal year remained. The forecast uses an even cash-flow run rate for that stub because quarter-level forecast cash flow was unavailable.
- The present value of terminal value is **81.4%** of the base-case equity-proxy value. The result is sensitive to terminal assumptions.
- One peer was usable. The cross-check is not a peer median.

## Run and verification record

The saved MSFT-AAPL report was produced on December 10, 2026. Its assignment verifier marked **26 of 26 claims correct**. This is a successful saved report and claim-check result. It does not validate the valuation assumptions, the FCFE-proxy method, or future performance. The full [source and calculation report](final_report.md), [verification marks](verification_marks.json), and [valuation details](valuation.json) remain available beside this client copy.
