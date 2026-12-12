# Three Checks Product Manual

**Status:** Final project manual draft, updated with documented evidence through December 11, 2026. Member roles and contributions are included from the team-confirmed text.

**Team:** Three Checks — Aditi Nahane, Shachi, and Mrunalini

## 1. Client and decision

The course client is an investor seeking absolute return. To make the worksheet concrete, the team uses a value-oriented family-office investor with a dedicated $10,000,000 equity portfolio as its working profile. The profile seeks positive long-term absolute returns while managing risk and minimizing permanent impairment of capital. The desk uses verified filing evidence and the team's written valuation rules to support further review of a public company at its current price. It produces a sourced screen and a worksheet view. It does not make or execute an investment decision for the client. A `Hold candidate`, `Sell / Avoid`, or `Review required` label is a worksheet output under saved assumptions; it is not individualized financial advice.

The client needs to see both the evidence and the limits. The annual statements support the valuation inputs. The latest earnings release supports the current-quarter discussion. If a permitted market price is unavailable, the price-dependent worksheet must remain `Review required` rather than inventing a price or allocation.

**Team confirmation:** Shachi Kaushik and Mrunalini Pol approved the family-office working profile and wording. The course prompt defines the client as an investor seeking absolute return.

## 2. Desk design, command, tools, skills, and joins

```mermaid
flowchart TD
    A[User: ticker or screen] --> B[UI: python -m streamlit run desk_ui.py]
    A --> C[CLI: python desk_pipeline.py TICKER --peers PEER1,PEER2]
    B --> D[desk_pipeline.py]
    C --> D
    D --> E{Screen or company?}
    E -->|screen| F[Spinoff seeker: SEC Form 10 registry and factor screen]
    F --> G[Ranked candidate, only when supported factors exist]
    E -->|ticker| H[Selected public company]
    G --> H
    H --> I[Seven data steps: EDGAR filings, XBRL facts, earnings release, optional permitted price]
    I --> J[Timestamped run folder: filings, facts, worksheet output, Verifier marks, hook marks, step output]
    J --> K[Fixed CrewAI Flow]
    K --> K1[Research Analyst role instructions]
    K1 --> K2[Financial Analyst role instructions]
    K2 --> K3[Investment Advisor role instructions]
    K3 --> K4[Strategy Manager role instructions]
    K4 --> L[In-flow Verifier]
    L --> M[Join 1: agent output plus saved filing evidence]
    M --> N[Agent-report evidence hook]
    N --> O[Worksheet reads saved run; no agent fetch]
    O --> P[Worksheet hook]
    P --> Q[Join 2: checked agent report plus worksheet]
    Q --> R[Verifier checks joined report]
    R --> S[Final evidence hook]
    S -->|pass| T[Final report and marks]
    S -->|refused claims| U[Separate deterministic source-backed correction]
    U --> R
    V[Tools: SEC EDGAR and XBRL; optional local licensed-price connector] -.data.-> I
    W[Team-authored role instructions and valuation policy] -.criteria.-> K
    X[Evidence hook and audit trail: team-owned component] -.checks.-> N
```

Use Python 3.13. Python 3.14 is not supported by the current CrewAI requirement. The Streamlit page and command-line entry use the same pipeline. Run the page with `python -m streamlit run desk_ui.py`. Run one company with `python desk_pipeline.py TICKER --peers PEER1,PEER2`. The optional peer list is not required. If the course requires a page run, use the Streamlit page; a command-line run does not replace it. See the [desk README](https://github.com/anahane-24/Aditi_MSF/blob/a44a957bf121f5b57f5c644fb98b95ff41fbd052/README.md) for setup details.

The seeker uses SEC Form 10 records and configured factors. It must leave a factor unavailable when supported data is missing. The data steps save filings, facts, and calculations to one timestamped folder. The fixed agent flow uses the Research Analyst, Financial Analyst, Investment Advisor, Strategy Manager, and Verifier. The evidence hook checks claims against saved filing lines, XBRL facts, or printed calculations. The worksheet reads saved inputs after the agent flow. It selects the course owner-cash-flow DCF for operating-company SIC classes and stable-growth residual income for financial SIC 6000–6499. It leaves real-estate SIC 6500–6599, investment/holding SIC 6700–6799, missing SIC, stale filing-period facts, and unsupported methods in Review Required. Each method uses separate assumptions and decision gates. No role calls the seeker or worksheet as a tool. The pipeline joins the report and worksheet, then verifies the joined output and runs the final hook.

The team's special feature is a separate deterministic source-backed correction path. A refusal does not erase the original model report or its marks. A corrected copy must pass the Verifier and required hooks in its own right. The public demo uses SEC evidence and no market price by default. A price connector is optional and must only publish prices whose terms permit publication. Credentials, `.env` files, and licensed exports stay private.

## 3. Live report and filing record

Times below are Eastern. “Commit time” means the first public evidence commit that contains the report. It is not the merge time. The accepted-to-commit interval is the 24-hour publication-window check. The original model output and the source-backed correction are separate artifacts.

| Report | Filings read and EDGAR Accepted times | Desk run time | Evidence commit and time | Earnings 8-K accepted-to-commit | Within 24 hours? | Status and evidence |
|---|---|---|---|---:|---|---|
| GOOGL practice | Earnings 8-K; accession `0001652044-26-000080`; Oct. 28, 2026, 4:01:33 PM | Nov. 22, 2026, 5:50:45 PM | No public live-evidence commit recorded | Not applicable | No | Practice run, outside the window. Original hook refusal and separate correction are recorded in [Week 4/5 readiness audit](https://github.com/anahane-24/Aditi_MSF/blob/a09d5888392954fce5fa519c8a99d7a0d6c86b96/Checkpoint3_Submission/Week4_Week5_Readiness_Audit.md). |
| MSFT practice | Earnings 8-K; accession `0001193125-26-436122`; Oct. 28, 2026, 4:04:44 PM | Nov. 22, 2026, 5:54:27 PM | No public live-evidence commit recorded | Not applicable | No | Practice run, outside the window. Original hook refusal and separate correction are recorded in [Week 4/5 readiness audit](https://github.com/anahane-24/Aditi_MSF/blob/a09d5888392954fce5fa519c8a99d7a0d6c86b96/Checkpoint3_Submission/Week4_Week5_Readiness_Audit.md). |
| CRM live | 10-K `0001108524-26-000060`, Mar. 2, 2026 4:24:59 PM; 10-Q `0001108524-26-000190`, Aug. 26, 2026 6:54:46 PM; earnings 8-K `0001108524-26-000258`, Dec. 2, 2026 4:06:37 PM | Dec. 2, 2026, 6:19:56 PM | `191ccd6bd1809a5c99ace8624ca4a56676b033f1`; Dec. 3, 2026, 2:21:45 PM | 22:15:08 | Yes | Original model report failed/refused claims. Separate source-backed report: 16/16 Verifier marks correct, worksheet passed, final hook 16 passed / 0 refused, replay 16 passed / 0 refused. Evidence: [CRM run record](https://github.com/anahane-24/Aditi_MSF/blob/a09d5888392954fce5fa519c8a99d7a0d6c86b96/runs/live/CRM_2026-12-02/README.md). |
| DOCU live | 10-K `0001261333-26-000021`, Mar. 18, 2026 4:06:42 PM; 10-Q `0001261333-26-000099`, Sep. 4, 2026 4:06:06 PM; earnings 8-K `0001261333-26-000108`, Dec. 3, 2026 4:06:45 PM | Dec. 4, 2026, 10:51:50 AM | `9e7ca6081ffeed6c221362cf18ef1f74cf3d1935`; Dec. 4, 2026, 11:13:34 AM | 19:06:49 | Yes | Original model report was refused and its Strategy Manager valuation section failed. Separate source-backed report: 17/17 Verifier marks correct, worksheet passed, final hook 17 passed / 0 refused, replay 17 passed / 0 refused. Assistant-operated CLI run; not the unaided README ready check. Evidence: [DOCU run record](https://github.com/anahane-24/Aditi_MSF/blob/a09d5888392954fce5fa519c8a99d7a0d6c86b96/runs/live/DOCU_2026-12-03/README.md). |

The GOOGL and MSFT filing identifiers and accepted times above are copied from the Week 4/5 readiness record. Their public reports were practice runs, not live reports. CRM and DOCU are two report rows in Week 7, so together they count as one live week. Both were committed within 24 hours of EDGAR Accepted time. CRM's saved original hook summary has a count discrepancy: it says 26 claims, 8 passed, and 19 refused. Those totals do not reconcile. The original marks remain unchanged. Do not infer corrected original counts from them.

## 4. Live-report audits

The comparisons in the audit file were prepared with AI assistance. Aditi confirms that she personally checked the CRM and DOCU reports against their saved SEC filings and completed the hand audits. The audit record reports 0 wrong claims in each original report, with 7 of 9 CRM highlights and 9 of 11 DOCU highlights missing from the originals. The completed copies have 0 wrong claims and 0 missing highlights in the expected set. The Verifier and hook results do not replace the hand audit. Aditi confirmed completion on Dec. 6, 2026 (initial: A.). This is the confirmation date, not the audit execution date; the audit execution date was not provided.

For a comparable omission count, the audit counts each bullet under the issuer's “Third Quarter Financial Highlights” heading in its Q3 8-K Exhibit 99.1. It counts the full report's financial claims separately. Guidance omissions are noted but are outside the highlight denominator. These counts do not cover every filing disclosure.

| Report selected | Why selected | Hand-audited financial-claim comparison | Q3 financial highlights present / expected | Original report's missing highlights | Human hand audit |
|---|---|---:|---:|---|---|
| CRM | First own live report; current-quarter release plus annual filing and worksheet make a useful test of source coverage. | 17 entries checked, including 16 Verifier IDs and a separate diluted-share input; 0 wrong. | 2 / 9 in the original report | 7 missing in the original. The completed copy adds them; 0 wrong and 0 missing of 9 highlights in that copy. | Completed by Aditi (A.); completion confirmed Dec. 6, 2026. Audit execution date was not provided. |
| DOCU | Second own live report; another issuer and a different source mix test whether the workflow handles text-derived release facts and annual facts separately. | 18 entries checked, including 17 Verifier IDs and a separate diluted-share input; 0 wrong. | 2 / 11 in the original report | 9 missing in the original. The completed copy adds them; 0 wrong and 0 missing of 11 highlights in that copy. | Completed by Aditi (A.); completion confirmed Dec. 6, 2026. Audit execution date was not provided. |

Detailed claim comparisons and omitted-highlight lists are in [REPORT_AUDITS.md](REPORT_AUDITS.md). The expanded copies are [CRM](CRM_desk_final_report_complete.md) and the [revised DOCU client report](https://github.com/anahane-24/Aditi_MSF/blob/96d6ceae897f8787150fce38980f720512d3592a/final_submission/DOCU_desk_final_report_complete.md). Those copies do not replace the original model reports or the published corrected run evidence. Aditi confirms that she checked the recorded claims against the cited filing lines. Completion was confirmed on Dec. 6, 2026, by Aditi (A.); the audit execution date was not provided.

## 5. Hit-rate table, baseline, and four-week limits

The four-week windows have not closed. Neither report has a completed four-week post-run observation. Four weeks from each recorded run time ends on the date shown below. The current observations are therefore pending. Do not report a hit rate yet.

| Report | Saved worksheet view | Observation window | Outcome observed so far | Hit status | Baseline comparison |
|---|---|---|---|---|---|
| CRM | Hold candidate; 0% allocation; 8.28% margin of safety at the saved price | Dec. 2, 2026 6:19:56 PM to Dec. 30, 2026 6:19:56 PM | No complete four-week outcome recorded | Unscored; “Hold candidate” is neutral, not a directional forecast | Reference base rate: 46.7150% negative returns in the historical comparison population; CRM is not scored against it. |
| DOCU | Sell / Avoid; 0% allocation; -177.46% margin of safety at the saved price | Dec. 4, 2026 10:51:50 AM to Jan. 1, 2027 10:51:50 AM | No complete four-week outcome recorded | Pending until the observation window closes; then a hit requires a return below 0% | Bearish-call comparison: 46.7150% of the historical comparison population had negative returns. |

**Four-week return measure:** Use total return from adjusted closing prices, which include stock splits and dividends. The entry price is the last eligible adjusted close on or before the report timestamp. The exit price is the last eligible adjusted close on or before the timestamp 28 calendar days later. Exclude price dates marked as no-trade carry-forwards. Require both prices to be within 5 calendar days of their target dates; otherwise, leave the outcome unavailable. Apply the same rules to the historical comparison.

**Scoring rule:** A directional bullish call is a hit when its four-week return is greater than 0%. A `Sell / Avoid` call is a hit when its four-week return is less than 0%. A return of exactly 0% is not a hit. A neutral `Hold candidate` is unscored. The hit rate is hits divided by eligible directional calls. Do not count CRM in that denominator. DOCU is the only current directional call, so its eventual result will be one observation and will not show general accuracy.

**Base rate:** The comparison population is each stock that was an S&P 500 member on each historical signal date, using point-in-time membership. The lookback runs from Dec. 1, 2021, through the Dec. 1, 2026 data cutoff. It uses every trading date with a complete 28-calendar-day window. The windows overlap. Apply the same adjusted-close, no-trade, and 5-calendar-day availability rules. Of 621,428 eligible stock-periods across 1,236 signal dates, 290,300 were negative, 314 were flat, and 330,814 were positive. The bearish-call base rate is **46.7150% negative** (290,300 / 621,428). This is a descriptive large-cap comparison, not a direct estimate for DOCU or every company the desk may analyze. The observations overlap and are not independent.

The calculation uses the public [point-in-time S&P 500 price dataset](https://github.com/Johnbrick123/sp500-data/blob/main/README.md), specifically its `prices.parquet`, `membership_intervals.parquet`, and `no_trade_days.csv` files from the [`data` release](https://github.com/Johnbrick123/sp500-data/releases/tag/data), accessed Dec. 6, 2026. The dataset publisher documents verification limits for 2025–2026 data; treat this base rate as an estimate. To reproduce it from the repository root, run `uv run --python 3.13 --with duckdb python final_submission/calculate_four_week_base_rate.py`. The script reads the public files and prints only aggregate counts; it does not save price data.

Four weeks can show what happened to these specific calls over one short, stated period, under the selected outcome rule. Compare an eligible directional call with the stated base rate after its window closes. Four weeks cannot establish long-run skill, prove that the desk caused a return, show that the result will repeat, or support a broad accuracy claim from two companies. A neutral CRM `Hold candidate` is not a directional call and remains unscored.

## 6. Decision log and attack results

| Event or failure | How the team found it | Decision and control |
|---|---|---|
| CRM original model report contained claims that its evidence hook refused. The saved summary reports 26 claims, 8 passed, and 19 refused, which is internally inconsistent. | The hook's saved summary and individual marks exposed the problem. The source-backed report was checked separately against the saved SEC filing text and XBRL facts. | Keep the original report and marks unchanged. Label the correction as a separate report. The corrected copy passed 16 Verifier marks and its recorded hooks. Do not repair the original count by editing marks. |
| DOCU original model report had all 4 extracted claims refused by its agent hook, and its Strategy Manager valuation section failed. | The original run marks preserved the refusals. The team then compared the source-backed correction with saved 10-K, 10-Q, and 8-K evidence. | Keep the original failure unchanged. The separate corrected report passed 17 Verifier marks and its recorded hooks. Do not call the original verified. |
| Earlier Checkpoint 2 seeded EPS test used $21.76 against $20.76, but initially changed the table value without changing the quoted source line. | The grader identified that the seeded quote and value did not agree. | Quote the actual 10-K line when seeding a bad value. A seeded test must create a coherent source/report mismatch. |
| CRM and DOCU original reports omitted most of the Q3 highlight bullets. | The preliminary comparison counted the issuer's Q3 “Financial Highlights” bullets and compared them with the original reports. | Report omissions explicitly and keep the expanded source-backed copies separate. Aditi completed the personal hand audits; see Section 4 and [REPORT_AUDITS.md](REPORT_AUDITS.md) for the counts and confirmation record. |
| NVDA had earlier runs stop during an external model call. A later source-corrected report ran Dec. 6, 2026, 453 hours, 12 minutes, 14 seconds after its Nov. 17 8-K acceptance. | The model Verifier was unavailable after the endpoint failure; the source-corrected report passed the deterministic final hook with 18 passed and 0 refused. No market close was available. | Keep this as a late run, not an on-time live-week report or a human audit. Keep the market-dependent result as `Review Required`. See [NVDA late run record](evidence/NVDA_20261206_late/NVDA_LATE_RUN_RECORD.md) and the [saved report](evidence/NVDA_20261206_late/desk_final_report.md). |

The team will not delegate exact filing values, periods, accession numbers, line citations, or arithmetic to an unchecked model. A model may draft prose, but a person must inspect the source for important claims and own the final judgment. This is a control decision based on recorded failures, not a claim that every agent output is wrong.

**Attack results:** Shachi Kaushik and Mrunalini Pol confirmed that they did not run a separate adversarial attack on the desk. The test suite includes deliberately changed or unsupported claims for hook testing; those are seeded tests, not a completed adversarial attack study. No formal adversarial-attack results are reported.

## 7. Required three-column join table

| Before the join | Join or check applied | What the join changed or revealed |
|---|---|---|
| Agent roles produce research, financial analysis, and an investment view in the fixed CrewAI Flow. Their statements can contain unsupported claims. | The agent-report evidence hook compares claims with saved SEC lines, XBRL facts, and printed arithmetic. | Unsupported claims can be refused before the worksheet is combined with the report. The original report and refusal marks remain available. |
| The worksheet reads saved facts, calculations, and any permitted price. It is produced after the agent flow. | The pipeline joins the agent report and worksheet, then runs the Verifier on the joined report and the final evidence hook. | One run folder links narrative, assumptions, calculation outputs, verification marks, and hook marks. The worksheet does not silently repair a failed model claim. |
| A model report may fail a hook or Verifier check. | A deterministic source-backed correction is generated separately from saved evidence and checked again. | The corrected report can pass while the original remains failed. The record shows both outcomes and does not rewrite history. |

## 8. Member-written role and contribution paragraphs

The course requires one paragraph per member in that member's own words. Each member wrote the paragraph below, and all three members confirmed their paragraph. Keep each member's wording as approved by that member.

**Aditi Nahane — assigned role:** integrate SEC data, the run workflow, and filing-backed evidence; lead the valuation worksheet and report interface.

I keep our SEC research workflow and the live-report record running. Most of my work ties the pieces together: pulling filings, gathering the XBRL facts, producing the agent report, bringing in the market-data inputs, and checking the evidence. For Checkpoint 4, I hand-audited the CRM and DOCU reports against their SEC filings and recorded how many claims were wrong and how many were missing. I also lead the valuation worksheet and the report interface. My aim there is to show everything the worksheet uses, including its inputs, assumptions, calculations, decision rules, and limits, so a reader can see exactly how it reached its result.

**Shachi — assigned role:** lead claim audits and compare Verifier marks with filing text.

I lead the claim audits and the Verifier review. I check each claim in the report, and each mark the Verifier gave it, against the SEC filing text it cites. Then I record whether the claim is supported. When a claim fails, I keep that result even after the report is corrected, so the original mistakes stay on record. I also write down what actually happened each time I tried a fresh clone, so the team can be honest about how ready the project is.

**Mrunalini — assigned role:** run the desk from her own fresh clone and manually check the resulting report against filing evidence.

I run the desk from my own fresh clone and document what happens. Then I manually check the report it produces against its saved SEC evidence. I record whether the app starts, whether the run finishes, and whether the report, worksheet, Verifier results, and evidence hooks all come through. For the manual check, I compare each claim with the filing lines it cites and mark it as supported, wrong, or missing. I keep the real outcome of every run, even when it doesn't go to plan. I also write down the setup steps and limits someone else would need to know to reproduce it.

**Member confirmation:** All three team members confirmed that the paragraphs above are their human-written role and contribution statements.

## 9. Completion checklist

| Requirement | Status | Evidence or action |
|---|---|---|
| Client and supported decision | Client wording approved by Shachi Kaushik and Mrunalini Pol | Section 1; no alternate client wording was supplied by the instructor, per Aditi. |
| One desk diagram with agents, Verifier, tools, role instructions, hook, command, and joins | Complete; checked against the README and current pipeline code | Section 2. |
| Live record with reports, filings, Accepted times, commit times, and 24-hour result | Complete for the reviewed records; one qualifying week is documented | Section 3 and [LIVE_RECORD.md](LIVE_RECORD.md); CRM and DOCU both qualify within Week 7. |
| Two live-report audits, counts, and selection reason | Hand audits completed; completion confirmed Dec. 6, 2026, by Aditi (A.); audit execution date not provided | Section 4 and `REPORT_AUDITS.md`. |
| Hit-rate method and numeric base rate | Method set; base rate calculated as 46.7150%; observed four-week outcomes pending | Section 5 and [calculation script](calculate_four_week_base_rate.py). Apply the scoring rule after each observation window closes. |
| Decision log and attack results | Drafted from preserved failures; Shachi Kaushik and Mrunalini Pol confirmed that no separate adversarial attack was run | Section 6; seeded hook tests are not counted as an adversarial attack. |
| Three-column join table | Complete; sequence checked against the current pipeline code | Section 7. |
| Fresh-clone README ready check | Mrunalini Pol's December 6, 2026 run is recorded; she confirmed to Aditi that it was not AI-assisted | See [READY_CHECK_RECORD.md](READY_CHECK_RECORD.md). |
| Member-written paragraphs | Complete; all three members confirmed | Section 8; confirmation is recorded above. |

### Course and evidence links

- [Project rules and ranking](https://cinderzhang.github.io/FIN67110-Fall2026/project.html#how-it-is-ranked)
- [Checkpoint 4 grading instructions](https://cinderzhang.github.io/FIN67110-Fall2026/grading.html)
- [Course report audit checklist](https://cinderzhang.github.io/FIN67110-Fall2026/reference/audit-checklist.html)
- [CRM SEC filing index](https://www.sec.gov/Archives/edgar/data/1108524/000110852426000258/)
- [DOCU SEC filing index](https://www.sec.gov/Archives/edgar/data/1261333/000126133326000108/)
