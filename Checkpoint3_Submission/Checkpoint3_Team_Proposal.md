# Checkpoint 3 — Three Checks

**Team:** Three Checks  
**Members:** Aditi Nahane, Shachi, and Mrunalini

## Desk design and joins

```mermaid
flowchart TD
    A[Streamlit page or one command] --> B{Input}
    B -->|ticker| E[Selected ticker]
    B -->|screen| C[EDGAR spinoff seeker]
    C --> D[Candidate registry and ranked pick]
    D --> E
    E --> F[Seven SEC data steps]
    F --> G[Timestamped run folder: filings, facts, market close, node records]
    G --> H[Fixed CrewAI Flow: Research Analyst, Financial Analyst, Investment Advisor, Strategy Manager, Verifier]
    H --> I[Agent report and in-flow verifier marks]
    I --> J[Agent-report evidence hook]
    J --> K[Worksheet reads the saved run]
    K --> L[Worksheet hook]
    L --> M[Join: agent report plus worksheet output]
    M --> N[Verifier checks the joined report]
    N --> O[Final evidence hook]
    O -->|pass| P[Verified final report]
    O -->|refuse| Q[Source-backed correction]
    Q --> N
```

Our skill-team join is the pipeline: one command runs the seven SEC data steps, the fixed CrewAI Flow, and the worksheet in order, using the timestamped run folder as the file contract. The worksheet reads saved facts and market data after the agent team. No role calls the seeker or worksheet as a tool. The evidence hook is the guard: it checks the agent report and worksheet outputs and can refuse unsupported claims. The Verifier checks filing meaning and saves marks.

**Current implementation:** The public repository contains the seven SEC steps, fixed CrewAI Flow, Verifier, LSEG close reader, Streamlit page, EDGAR seeker, worksheet, evidence hook, and one-command pipeline. The original GOOGL and MSFT model outputs remain preserved and were refused by the evidence hook. Separate corrected reports were checked against saved SEC text, facts, and the worksheet. Each corrected report has 21/21 model-verifier marks correct, 21 evidence-hook passes, and a passing worksheet hook. The original refusals remain in their run folders. The team-authored valuation inputs agree on the course formula, rates, deciding number, and $10,000,000 client portfolio.

A local seeker run used LSEG data. Its generated screen and detailed evidence remain local and Git-ignored. The public repository now includes the single LSEG closing-price observation used in the Salesforce CRM live run, with the runner's confirmation that the agreement permits this publication. It does not publish the local ranked screen, market capitalizations, or seeker scores. The public repository does not contain a shareable ranked-screen artifact.

The ready-check record preserves four earlier failed attempts by Shachi on November 29 and their exact errors. It also preserves Shachi's reported AAPL retry: its worksheet hook passed, but its final evidence hook refused 1 of 14 claims because the report rounded diluted shares to 14,720 million while the saved facts say 14,720,306,000. Her review reports 17 team-hook refusals with no source entries and maps each claim to the saved files needed for assessment; that map does not establish that the claims are correct. PR #10's exact-share-count fix was merged at `e896e005`; it does not alter the failed run or its marks.

A later AI-assisted practice by Mrunalini used Python 3.13, passed the model-access check and all 49 tests, and ran MSFT through the page. The original model report remained refused. Its deterministic source-backed correction produced 13 of 13 correct Verifier marks, a passing worksheet hook, a final evidence hook with 13 passed and 0 refused, and an offline replay with 13 passed and 0 refused. The record states that AI assistance was used. Under the current project rule, this proves that the corrected technical path can run, but it does not satisfy the unaided ready-check gate. PR #12 contains the evidence fix and signed practice record and was merged into `main` at commit `6f0ceea`.

## What the team owns

**Three Checks owns the filing evidence hook and audit trail.** The hook checks numbers against saved SEC facts, filings, or printed calculations. It writes marks in each run folder and stops a report that fails the checks.

## Member roles

- **Aditi Nahane:** integrate SEC and LSEG data, the run workflow, and the filing-backed run evidence.
- **Shachi:** lead claim audits and check the Verifier's marks against saved filing text.
- **Mrunalini:** lead the valuation worksheet and report interface, and record assumptions and limits.

## Live record so far

The CRM live run is saved in `runs/live/CRM_2026-12-02/`. The original model report failed its verification and evidence checks; its marks remain unchanged. A separate deterministic, source-backed correction passed all required checks. The run and its GitHub publication were completed within 24 hours of the SEC accepted time. The DOCU live run is saved in `runs/live/DOCU_2026-12-03/`. Its original model report failed and remains preserved; a separate deterministic source-backed correction passed all required checks. The assistant-operated CLI run and its GitHub publication were completed within 24 hours of EDGAR acceptance. It is not an unaided README ready check. The GOOGL and MSFT practice reports were saved on 2026-11-22, after their October 28 releases, and are not live reports.

| Ticker | Filing and Accepted time (Eastern) | Run time (Eastern) | Original report and hook marks | Corrected report checks | Live within 24 hours? |
|---|---|---|---|---|---|
| GOOGL | 2026-10-28 16:01:33 | 2026-11-22 17:50:45 | Overall refused. Summary: 1 passed, 6 refused; 6 individual marks: 1 passed, 5 refused. Raw `report.md` preserved. | 21/21 verifier marks correct; evidence replay 21 passed, 0 refused; worksheet passed | No |
| MSFT | 2026-10-28 16:04:44 | 2026-11-22 17:54:27 | Overall refused. Summary: 0 passed, 7 refused; 6 individual marks: all 6 refused. Raw `report.md` preserved. | 21/21 verifier marks correct; evidence replay 21 passed, 0 refused; worksheet passed | No |
| CRM | 2026-12-02 16:06:37 | 2026-12-02 18:19:56 | Original model report failed; original marks are preserved. | Corrected report: 16/16 verifier marks correct; worksheet passed; final hook 16 passed, 0 refused; replay 16 passed, 0 refused. Close: $192.37 from LSEG Data Library. | Yes. Run and GitHub publication were within 24 hours. |
| DOCU | 2026-12-03 16:06:45 | 2026-12-04 10:51:50 | Original model report failed; original marks are preserved. | Corrected report: 17/17 verifier marks correct; worksheet passed; final hook 17 passed, 0 refused; replay 17 passed, 0 refused. Close: $76.72 from LSEG Data Library. | Yes. Run and GitHub publication were within 24 hours. |

The earlier Lab 09 practice companies were Google and Microsoft. The confirmed Google ticker is `GOOGL` (Alphabet Inc., Class A). [Lab 09 comparison and partner hand-check sheet](Lab09_GOOGL_MSFT_Comparison.md). Under the updated course instruction, the cross-team exchange is optional. The internal README-only ready check remains required and has not passed.

## Checkpoint 3 status

This page contains every Checkpoint 3 proposal element: the team name, a sequential desk diagram, the pipeline and guard joins, the team-owned component, each member's role, and the live record so far. The original GOOGL and MSFT practice reports were refused by their evidence hooks; their separate corrected reports passed saved checks. Shachi's reported AAPL retry remains failed and incomplete as an audit record. The successful AI-assisted MSFT practice remains recorded without being relabeled as an unaided pass. The ready check therefore remains pending. The CRM and DOCU original model reports remain failed and preserved. Separate deterministic source-backed corrections for both live reports passed the Verifier, worksheet hook, final evidence hook, and replay. Both reports were committed and pushed within 24 hours of their SEC accepted times. The local seeker screen remains private; the published CRM and DOCU prices are limited to their run evidence. The Markdown proposal is prepared for the student to upload; no Brightspace action was performed.

Course references: [Checkpoint 3 grading entry](https://cinderzhang.github.io/FIN67110-Fall2026/grading.html) · [Lab 09 instructions](https://cinderzhang.github.io/FIN67110-Fall2026/week-05/lab-09-prove-it-together.html)

This is a learning exercise, not financial advice.

AI assistance: OpenAI ChatGPT, Codex CLI, Purdue GenAI Studio (Qwen3-Coder), Google Antigravity, and Orca. I verified the sources myself; the judgments are mine.

Any remaining errors are my own.
