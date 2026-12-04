# DocuSign DOCU live report

## Run record

- Company: Docusign, Inc. (`DOCU`)
- Event: Q3 FY2027 results, Form 8-K, accession `0001261333-26-000108`
- EDGAR accepted time: December 3, 2026 at 16:06:45 Eastern
- Desk run time: December 4, 2026 at 10:51:50 Eastern
- Run delay: 18 hours, 45 minutes, 5 seconds after acceptance
- Desk command: `py -3.12 desk_pipeline.py DOCU --filed 2026-12-03T16:06:45`
- Runtime: Python 3.12. This assistant-operated CLI run did not follow the README's Python 3.13 setup and does not count as the unaided ready check.
- Operator: Codex assistant, at Aditi's request
- GitHub evidence commit: `9e7ca6081ffeed6c221362cf18ef1f74cf3d1935`, pushed to [PR #15](https://github.com/anahane-24/Aditi_MSF/pull/15) at about 11:13 a.m. Eastern on December 4, 2026. PR #15 is open and unmerged.
- Share price: $76.72 per share, December 3, 2026 close
- Price source: LSEG Data Library, `TR.PriceClose`, RIC `DOCU.O`

The user authorized publishing the LSEG close in this GitHub evidence bundle. The private `.env` file and API credentials are not included.

## Result

The original model output is preserved in `report.md`. The original agent-report hook refused all 4 extracted claims. The original Strategy Manager check failed the Valuation Insights section. Those results remain recorded in `team_hook_marks.json` and `manager_checks.json`.

The deterministic source-backed report is `desk_final_report.md`. It separates the Q3 FY2027 results from the FY2026 annual facts used in the valuation worksheet. The Q3 release claims cite lines 10, 13, and 14 in the saved Form 8-K Exhibit 99.1. Annual facts cite the Form 10-K filed March 18, 2026. The latest 10-Q available to the desk at run time was filed September 4, 2026, for the quarter ended July 31, 2026; the October 31, 2026 10-Q was not present in the run's SEC results.

The SEC company-facts response did not provide current or noncurrent debt tags. The saved 10-K states that there were no outstanding borrowings under the Credit Facility as of January 31, 2026. The run records those two debt inputs as zero with that filing line and labels them as text-derived facts. The Q3 release facts in `facts.json` are also text-derived from the cited 8-K lines; they are not XBRL tags.

The final Verifier marked all 17 claims correct. The worksheet hook passed. The final evidence hook passed with 17 passed and 0 refused. Offline replay passed with 17 passed and 0 refused. See `verification_marks.json`, `worksheet_hook_marks.json`, `final_hook_marks.json`, and `replay_hook_marks.json`.

The worksheet uses the $76.72 close and returns a $27.65 base-case value, a -177.46% margin of safety, and **Sell / Avoid** with **0% allocation** under the saved policy. These are worksheet outputs, not a claim that the company is suitable for an investment.

The original agent report was refused. The passing final report is the separate deterministic source-backed correction. This is an assistant-operated live-report run. It is not an independent README ready-check run.

## Evidence files

- `filings.json` records filing forms, accessions, and accepted times.
- `10-K_2026-03-18.txt`, `10-Q_2026-09-04.txt`, and `8-K_Ex99.1_2026-12-03.txt` are the saved SEC filing texts.
- `facts.json` contains saved XBRL facts and separately labeled text-derived filing facts.
- `market_data.json` records the close, source, and RIC.
- `step_output.txt` records the filing steps and calculations.
- `report.md`, `role_outputs.json`, `team_hook_marks.json`, and `manager_checks.json` preserve the original model attempt and its refusals.
- `source_corrected_report.md` and `source_corrected_joined_report.md` contain the filing-backed correction and worksheet view.
- `desk_final_report.md`, `verification_items.json`, and `verification_marks.json` contain the final report and Verifier evidence.
- `worksheet_output.md`, `worksheet_calculations.json`, and `worksheet_hook_marks.json` contain the valuation worksheet and its check.
- `final_hook_marks.json` and `replay_hook_marks.json` contain the final and offline replay checks.
- `run_metadata.json` records the ticker, filing time, close, price source, and run time.

## Source links

- [DocuSign Q3 FY2027 results](https://investor.docusign.com/news-and-events/press-releases/news-details/2026/Docusign-Announces-Third-Quarter-Fiscal-2027-Financial-Results-Company-Increases-Fiscal-Year-2027-Guidance-for-Revenue-ARR-and-IAMs-Percentage-of-Total-ARR/default.aspx)
- [SEC filing index for accession 0001261333-26-000108](https://www.sec.gov/Archives/edgar/data/1261333/000126133326000108/)

Local workspace paths in copied run metadata were normalized to this evidence folder. Report claims, saved source values, and original model refusal marks were not edited to create a pass.
