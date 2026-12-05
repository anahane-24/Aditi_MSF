# Three Checks Product Manual — First Draft

**Draft date:** December 5, 2026  
**Team:** Three Checks — Aditi Nahane, Shachi, and Mrunalini  
**Project status:** First draft. Checkpoint 4 was due December 3, 2026 at 11:59 PM Eastern. This draft is late. The final project is due December 11, 2026 at 11:59 PM Eastern.

## 1. The client and question

| Client | Question the desk answers | Limit |
|---|---|---|
| An investor seeking absolute return | Does the latest filing evidence and the team's stated valuation method support a view that this company is worth more or less than its current share price? | The desk produces a screen and an evidence trail. It does not make a personal investment decision for the client. |

The course names an investor seeking absolute return as the client. The desk reads SEC filings, calculates financial measures, applies the team's written worksheet rules when it has a permitted market price, and shows the sources for its claims. A report is a starting point for review. It is not individualized financial advice.

## 2. How the desk works

```mermaid
flowchart TD
    A[Streamlit UI or CLI: python desk_pipeline.py TICKER] --> B[Choose ticker]
    B -->|screen| C[EDGAR spinoff seeker and factor screen]
    C --> D[Ranked candidate]
    B -->|ticker| E[Selected company]
    D --> E
    E --> F[Seven SEC steps: EDGAR filings, XBRL facts, earnings release; optional licensed close]
    F --> G[Timestamped run folder]
    G --> H[Fixed CrewAI Flow]
    H --> H1[Research Analyst skill]
    H1 --> H2[Financial Analyst skill and valuation worksheet]
    H2 --> H3[Investment Advisor skill]
    H3 --> H4[Strategy Manager]
    H4 --> I[In-flow Verifier]
    I --> J[Agent-report evidence hook]
    J --> K[Worksheet reads saved run]
    K --> L[Worksheet hook]
    L --> M[Join: report plus worksheet]
    M --> N[Verifier checks joined report]
    N --> O[Final evidence hook]
    O -->|pass| P[Saved final report and marks]
    O -->|refuse| Q[Deterministic source-backed correction]
    Q --> N
```

The UI and the command-line pipeline use the same saved run-folder contract. The SEC steps save filings and facts before the fixed agent flow runs. The worksheet reads those saved artifacts after the agent flow. The pipeline joins the agent report and worksheet, then runs the Verifier and evidence hooks. If a final evidence hook refuses claims, the pipeline can create a separate deterministic correction from saved sources and run the checks again. It preserves the original model output and refusal marks.

The team's owned component is the filing evidence hook and audit trail. It checks claims against saved SEC facts, filing lines, or printed arithmetic. The special feature is the separate source-backed correction path: it exposes a failed model result and can produce a second, checkable report without changing the first result.

The current README entry points are `python -m streamlit run desk_ui.py` for the UI and `python desk_pipeline.py TICKER` for the command line. The public-demo default uses SEC evidence and no market-price data. A price-dependent worksheet result therefore stays at `Review required` until a permitted price is supplied. The two live evidence runs used LSEG closes under the runner's recorded publication permission.

The current README gives Python 3.13 setup and page instructions. An eligible teammate has not yet completed the unaided fresh-clone ready check. The assistant-operated DOCU CLI run used Python 3.12, so it does not count for that check. The report that the desk can run from the README is therefore not yet supported by a qualifying independent run.

## 3. Live record

The official rule uses the EDGAR Accepted time and the Git commit timestamp. A report must be committed and pushed within 24 hours of the filing. Weeks run Monday to Sunday. Both qualifying reports below are in Week 7; two reports in one week count as one live week.

| Ticker | Release and EDGAR Accepted time (Eastern) | Desk run time (Eastern) | Evidence commit time (Eastern) | Within 24 hours? | Why selected and report result |
|---|---|---|---|---|---|
| CRM | 8-K, accession `0001108524-26-000258`; Dec. 2, 2026, 4:06:37 PM | Dec. 2, 2026, 6:19:56 PM | Dec. 3, 2026, 2:21:45 PM; `191ccd6` | Yes; 22:15:08 after Accepted | First of the two own live reports. Original model report failed. Separate corrected report: 16/16 Verifier marks correct; worksheet passed; final hook 16 passed, 0 refused; replay 16 passed, 0 refused. |
| DOCU | 8-K, accession `0001261333-26-000108`; Dec. 3, 2026, 4:06:45 PM | Dec. 4, 2026, 10:51:50 AM | Dec. 4, 2026, 11:13:34 AM; `9e7ca60` | Yes; 19:06:49 after Accepted | Second of the two own live reports. Original model report failed. Separate corrected report: 17/17 Verifier marks correct; worksheet passed; final hook 17 passed, 0 refused; replay 17 passed, 0 refused. |

Evidence: [CRM run](runs/live/CRM_2026-12-02/README.md), [DOCU run](runs/live/DOCU_2026-12-03/README.md), and [live-release status](Checkpoint3_Submission/Live_Release_Decision_Status.md). The LSEG closes are published with the runner's recorded permission confirmation. No credentials or `.env` files are included.

GOOGL and MSFT runs from November 22 were practice runs on October 28 releases. They were outside the 24-hour window. They are not counted as live reports. The public live record has qualifying reports in Week 7 only. The top tier requires qualifying reports in at least three of Weeks 4 to 7, so that tier is no longer reachable. The team has a qualifying live report, so the “no live report ever” fail rule does not apply.

## 4. Audit tables — first pass

The course checklist defines **errors** as wrong plus unsupported claims and records **missing** separately. [The audit tables](audits.md) contain a preliminary AI-assisted comparison of the eleven fixed core claims in each corrected report. They are **not** the required student hand audits. Aditi must personally check the rows against the saved filings, add any other Financial Analyst numbers, correct the counts, and initial and date each completed audit. Do not treat the verifier or hook marks as a substitute for those audits.

| Report | Preliminary core-claim errors | Preliminary core-claim missing | Human hand audit |
|---|---:|---:|---|
| CRM | 0 | 3 | Pending Aditi's personal filing check |
| DOCU | 0 | 4 | Pending Aditi's personal filing check |

These counts cover only the eleven fixed core claims. They do not include every other number in each report's Valuation Insights section. The audit file identifies the incomplete scope.

## 5. Four-week outcome tracking and hit-rate method

| Ticker | Worksheet screen | Deciding number | Four-week outcome | Hit status |
|---|---|---:|---|---|
| CRM | Hold candidate; 0% allocation | 8.28% margin of safety | Not observable yet; report is less than four weeks old | Pending |
| DOCU | Sell / Avoid; 0% allocation | -177.46% margin of safety | Not observable yet; report is less than four weeks old | Pending |

No four-week outcome is available as of this draft. The reports are too recent. This is a tracking table, not a calculated hit rate. The course page requires a hit-rate table and a base rate but does not define the hit rule, comparison universe, or baseline period. Those choices are not approved in this draft. We will not claim a hit rate or base rate until the team defines the method and the outcome period has passed. Four weeks can describe short-run price movement after a report. Four weeks cannot establish long-run investment skill or prove the desk's general accuracy.

**Base rate:** Not available yet. The team needs to name the baseline population, return window, and success condition before calculating it. The course page does not state those definitions.

**Proposed method for team and instructor review:** define a hit only after the four-week observation window. Use the report timestamp close as the start price and the close four weeks later as the end price; include distributions if reliable data is available. Compare the signed return with the direction of the report's stated decision. A neutral `Hold candidate` with 0% allocation is not a directional forecast, so mark it unscored unless the team writes a decision rule before applying it. Define the base rate as the share of the same eligible report universe with positive four-week total return over the same observation period. Do not calculate a rate until the team approves the rule, names the universe and has enough completed observations. This is a proposed method, not a course-prescribed definition.

**Question for the instructor:** Does the required hit-rate base rate need a specific course-defined outcome rule or comparison universe? Our reading does not identify those definitions.

## 6. Decision log and joins

| What the model did | How the team caught it | Change or safeguard |
|---|---|---|
| CRM's original report had unsupported claims and citation problems. Its saved hook summary and individual marks have a count mismatch; the original files disclose it. | The deterministic hook and Verifier checked the original report against SEC facts and lines. | The original stays failed and unchanged. A separate source-backed report passed 16/16 Verifier marks and its required hooks. |
| DOCU's original agent hook refused all four extracted claims, and its Strategy Manager check failed the Valuation Insights section. | The team retained the original output and marks, then checked the corrected claims against saved 10-K, 10-Q, and 8-K evidence. | A separate source-backed report passed 17/17 Verifier marks and its required hooks. The original is not called verified. |
| Tests seed incorrect values and claims without filing sources. | The deterministic hook refuses a changed XBRL value and a numeric claim with no source. | Keep exact filings, facts, report marks, and hook marks. Do not ask the model to establish filing truth or arithmetic by itself. |

| Before the join | Join or check | What changed |
|---|---|---|
| The model writes role sections and a report. The original model output can contain unsupported or uncited claims. | The evidence hook checks the saved report against filings and facts; the worksheet separately computes values from saved inputs. | The hook can refuse unsupported claims, and the worksheet supplies reproducible arithmetic. |
| The role report and worksheet are separate saved outputs. | The pipeline joins them, runs the Verifier on the joined report, then runs final evidence checks. | The final report includes the report and worksheet under one run folder and one claim-check record. |
| A failed original model report exists. | The source-backed correction uses saved evidence and goes through the Verifier and final hook again. | The correction is a separate artifact. It does not erase or relabel the original failure. |

We will not delegate exact filing values, periods, citations, or arithmetic to an unchecked model. The model can help draft language. The saved filing, facts, calculation, and checks must support each reported number. The final investment judgment remains with the team and client.

## 7. Team roles — member writing pending

The role assignments below are copied from the Checkpoint 3 proposal. Each member must replace the prompt with a paragraph in their own words about their role and contribution. This draft does not claim to have been written by them.

- **Aditi Nahane — assigned role:** integrate SEC and LSEG data, the run workflow, and filing-backed run evidence. **Member paragraph:** [Aditi: write this paragraph in your own words.]
- **Shachi — assigned role:** lead claim audits and check Verifier marks against saved filing text. **Member paragraph:** [Shachi: write this paragraph in your own words.]
- **Mrunalini — assigned role:** lead the valuation worksheet and report interface, and record assumptions and limits. **Member paragraph:** [Mrunalini: write this paragraph in your own words.]

## 8. Remaining work before the final project

1. Aditi completes and signs the two hand audits in `audits.md`, including every additional Financial Analyst number, the report template, and each recommendation row.
2. The team defines the hit rule, base-rate universe, and baseline period, then records the four-week outcomes when they exist.
3. Each member writes their own role-and-contribution paragraph above.
4. An eligible teammate completes the README-only fresh-clone ready check and records the actual result.
5. The team checks the presentation session posted in Brightspace and replaces the session placeholder in the Checkpoint 4 upload file.
6. The team prepares its eleven-minute presentation and the live UI demonstration for the instructor's ticker. The project page permits one retry if the network or model provider fails.

### Course references

- [Project requirements and ranking](https://cinderzhang.github.io/FIN67110-Fall2026/project.html)
- [Grading and Checkpoint 4](https://cinderzhang.github.io/FIN67110-Fall2026/grading.html)
- [Course schedule](https://cinderzhang.github.io/FIN67110-Fall2026/schedule.html)
- [Report audit checklist](https://cinderzhang.github.io/FIN67110-Fall2026/reference/audit-checklist.html)
