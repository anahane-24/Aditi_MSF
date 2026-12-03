# Salesforce CRM live run evidence

## Run record

- Company: Salesforce, Inc. (`CRM`)
- Earnings filing: Form 8-K, accession `0001108524-26-000258`
- SEC accepted time: December 2, 2026 at 16:06:37 Eastern Standard Time
- Desk run time: December 2, 2026 at 18:19:56 Eastern Standard Time
- Run delay: 2 hours, 13 minutes, 19 seconds after acceptance
- Price: $192.37 per share, December 2, 2026 close
- Price source: LSEG Data Library, `TR.PriceClose`, RIC `CRM.N`
- Runner: Aditi Nahane

The runner confirmed that the LSEG agreement permits publication of this price and its use in this report. The private `.env` file and API credentials are not included.

## Results

The original agent report is preserved in `report.md`. Its original agent-report hook record and nested model Verifier marks are in `team_hook_marks.json`; they record a failed original result. They were not changed to create the corrected result.

`source_corrected_report.md` records the deterministic, filing-backed correction. The corrected final report is `desk_final_report.md`; its 16 Verifier marks are in `verification_marks.json`. `verification_items.json` contains the claim set. It has 16 correct Verifier marks, a passing worksheet hook, five passing manager checks, a final evidence hook with 16 passed and 0 refused, and an offline replay with 16 passed and 0 refused.

The original hook summary reports 26 claims, 8 passed, and 19 refused. Those pass/refusal counts total 27. The original mark files are included unchanged; the count discrepancy is preserved rather than silently reconciled.

The worksheet records a $209.73 base-case value per diluted share and an 8.28% margin of safety at the $192.37 close. Its decision is **Hold candidate**, with **0% allocation** because the margin of safety is below the saved policy's 20.0% purchase threshold. The separate [qualitative review](qualitative_review.md) finds that the filings do not confirm a stable competitive advantage. The worksheet does not return “Review required” for this run because the required numeric inputs were present. These are worksheet outputs, not a claim that the company is suitable for an investment.

## Evidence files

- `filings.json` records filing forms, accessions, and accepted times.
- `facts.json` and the three filing text files contain the saved SEC evidence used in the run.
- `market_data.json` records the close and its data source.
- `step_output.txt` records the printed data steps and calculations.
- `role_outputs.json` and `report.md` preserve original agent output.
- `team_hook_marks.json` preserves original refusal marks; `verification_marks.json` records corrected report marks.
- `source_corrected_report.md`, `source_corrected_joined_report.md`, and `source_corrected_manager_checks.json` record the correction and checks.
- `desk_final_report.md`, `verification_items.json`, `final_hook_marks.json`, `worksheet_output.md`, `worksheet_calculations.json`, `worksheet_hook_marks.json`, and `replay_hook_marks.json` record the corrected report and final checks.
- `run_metadata.json` records the ticker, filing time, close, source, and run time.
- `qualitative_review.md` records the source-based moat assessment and its limits.

The preserved source filing index is available at [SEC EDGAR](https://www.sec.gov/Archives/edgar/data/1108524/000110852426000258/).

Local workspace paths in copied logs were normalized to this public evidence folder. Claim values and original mark values were not changed.
Trailing whitespace was removed from the copied original report for clean repository diffs; claim wording and values are unchanged.
