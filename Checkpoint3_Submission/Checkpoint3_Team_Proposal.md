# Checkpoint 3 — Three Checks

**Team:** Three Checks  
**Members:** Aditi Nahane, Shachi, and Mrunalini

## Desk design and joins

```mermaid
flowchart TD
    A[Local page or one command] --> B{Input}
    B -->|ticker| D[Seven SEC data steps]
    B -->|screen| C[EDGAR spinoff seeker]
    C --> E[Candidate and evidence registry]
    E --> D
    D --> F[Timestamped run folder: filings, facts, and close]
    F --> G[Fixed CrewAI Flow: Research Analyst, Financial Analyst, Investment Advisor, Strategy Manager, Verifier]
    F --> H[Deterministic worksheet]
    G --> I[Five-part model report]
    H --> J[Joined report and calculation record]
    I --> J
    J --> K[Evidence hook: sources, values, periods, arithmetic]
    K --> L[Verifier marks and saved report]
```

Our skill-team join is the pipeline: one command runs the seven SEC data steps, the fixed CrewAI Flow, and the worksheet in order, using the timestamped run folder as the file contract. The worksheet reads saved facts and market data after the agent team. No role calls the seeker or worksheet as a tool. The evidence hook is the guard: it checks the agent report and worksheet outputs and can refuse unsupported claims. The Verifier checks filing meaning and saves marks.

**Current implementation:** The public repository contains the seven SEC steps, fixed CrewAI Flow, Verifier, LSEG close reader, Streamlit page, EDGAR seeker, worksheet, evidence hook, and one-command pipeline. The original GOOGL and MSFT model outputs remain preserved and were refused by the evidence hook. Separate corrected reports were checked against saved SEC text, facts, and the worksheet. Each corrected report has 21/21 model-verifier marks correct, 21 evidence-hook passes, and a passing worksheet hook. The original refusals remain in their run folders. The team-authored valuation inputs agree on the course formula, rates, deciding number, and $10,000,000 client portfolio.

A local seeker run used LSEG data. Its generated screen and detailed evidence are kept local and Git-ignored while the team checks the data-sharing terms. This page does not publish LSEG prices, market capitalizations, or derived scores. The public repository does not yet contain a shareable ranked-screen artifact.

Shachi made fresh-clone attempts on November 29. The earlier MSFT attempt failed verification, and its saved hook summary conflicts with its individual marks. The later AAPL attempt failed at the Research Analyst call with `Model not found`; it produced no report, Verifier result, or hook results, and Shachi recorded that she needed setup help. The ready-check record preserves both attempts and their errors. PRs #3 and #4 contain the MSFT evidence and source-handling fixes. PR #5 records the failed AAPL attempt. PR #6 updates the README to Python 3.13 and adds a model-access check. PRs #3, #4, #5, and #6 are merged. The ready check is still pending until a successful fresh-clone run follows the updated README.

## What the team owns

**Three Checks owns the filing evidence hook and audit trail.** The hook checks numbers against saved SEC facts, filings, or printed calculations. It writes marks in each run folder and stops a report that fails the checks.

## Member roles

- **Aditi Nahane:** integrate SEC and LSEG data, the run workflow, and the filing-backed run evidence.
- **Shachi:** lead claim audits and check the Verifier's marks against saved filing text.
- **Mrunalini:** lead the valuation worksheet and report interface, and record assumptions and limits.

## Live record so far

There is no eligible report in `runs/live`. The original and corrected GOOGL and MSFT practice reports were saved on 2026-11-22, after their October 28 releases. They are not views recorded within 24 hours of a release. No commit time is recorded. The team selected Salesforce (CRM), with Aditi as primary runner and Mrunalini as backup, and DocuSign (DOCU), with Aditi as primary runner and Shachi as backup. Their expected releases are December 2 and December 3, 2026, respectively. These are plans; neither is a completed live report.

| Ticker | Filing and Accepted time (Eastern) | Run time (Eastern) | Raw model report | Corrected report checks | Live within 24 hours? |
|---|---|---|---|---|---|
| GOOGL | 2026-10-28 16:01:33 | 2026-11-22 17:50:45 | Refused: 6 claims; preserved as `report.md` | 21/21 verifier marks correct; evidence replay 21 passed, 0 refused; worksheet passed | No |
| MSFT | 2026-10-28 16:04:44 | 2026-11-22 17:54:27 | Refused: 7 claims; preserved as `report.md` | 21/21 verifier marks correct; evidence replay 21 passed, 0 refused; worksheet passed | No |

The earlier Lab 09 practice companies were Google and Microsoft. The confirmed Google ticker is `GOOGL` (Alphabet Inc., Class A). [Lab 09 comparison and partner hand-check sheet](Lab09_GOOGL_MSFT_Comparison.md). Under the updated course instruction, the cross-team exchange is optional. The internal README-only ready check remains required and has not passed.

## Checkpoint 3 status

This Markdown page contains the team name, member names, desk diagram and joins, team-owned work, each member's role, and the live record so far. The linked Lab 09 comparison is supporting evidence. The original GOOGL and MSFT practice reports failed the evidence hook; their separate corrected reports passed saved checks. Shachi's latest AAPL fresh-clone attempt failed before it produced a report, and her earlier MSFT attempt failed verification. The ready check remains pending. PRs #3 through #6 are merged. No eligible live report is complete. The team has recorded Salesforce (CRM) with Aditi as primary runner and Mrunalini as backup, and DocuSign (DOCU) with Aditi as primary runner and Shachi as backup. The team will run each within 24 hours of the filing's EDGAR Accepted time. The seeker evidence that uses LSEG data remains local; only data allowed by its terms may be shared. Brightspace upload remains to be confirmed.

Course references: [Checkpoint 3 grading entry](https://cinderzhang.github.io/FIN67110-Fall2026/grading.html) · [Lab 09 instructions](https://cinderzhang.github.io/FIN67110-Fall2026/week-05/lab-09-prove-it-together.html)
