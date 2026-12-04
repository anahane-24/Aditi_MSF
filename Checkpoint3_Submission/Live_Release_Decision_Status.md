# Live-release decision status

Checked: 2026-12-04

Status: **Salesforce CRM and DocuSign DOCU have live runs with source-backed corrected reports. Both runs and their GitHub publication are recorded within 24 hours of the relevant 8-K accepted times. Both original model reports remain failed and preserved.**

## Salesforce live report

```text
Company: Salesforce, Inc. (CRM)
Filing: Form 8-K, accession 0001108524-26-000258
SEC accepted time: 2026-12-02 16:06:37 Eastern Standard Time
SEC filing index: https://www.sec.gov/Archives/edgar/data/1108524/000110852426000258/
Runner: Aditi Nahane
Run time: 2026-12-02 18:19:56 Eastern Standard Time
Run delay: 2 hours, 13 minutes, 19 seconds after acceptance
Market close: $192.37 on 2026-12-02
Market-data source: LSEG Data Library, TR.PriceClose, RIC CRM.N
Original model report: failed; original refusal marks preserved
Corrected report: 16/16 Verifier marks correct; worksheet hook passed; final hook 16 passed, 0 refused; offline replay 16 passed, 0 refused
Evidence: ../runs/live/CRM_2026-12-02/
```

The original model-generated report failed its checks. The deterministic, source-backed correction passed its Verifier and required hooks. The two stages are preserved separately in the evidence folder. The runner confirmed that the LSEG agreement permits publication of the price and report. No credentials or `.env` file are included.

The separate [qualitative review](../runs/live/CRM_2026-12-02/qualitative_review.md) found that the filings do not confirm a stable competitive advantage. The numeric result remains Hold candidate; the 8.28% margin of safety is below the 20.0% purchase threshold, so the saved policy requires 0% allocation. The worksheet does not mark missing numeric inputs as “Review required” for this run.

The run was committed and pushed before the 8-K's 24-hour deadline of 2026-12-03 16:06:37 Eastern Standard Time. The commit records the actual commit and publication time; no timestamp was backdated.

## DocuSign live report

```text
Company: Docusign, Inc. (DOCU)
Filing: Form 8-K, accession 0001261333-26-000108
SEC accepted time: 2026-12-03 16:06:45 Eastern Standard Time
SEC filing index: https://www.sec.gov/Archives/edgar/data/1261333/000126133326000108/
Operator: Codex assistant, at Aditi's request
Run time: 2026-12-04 10:51:50 Eastern Standard Time
Run delay: 18 hours, 45 minutes, 5 seconds after acceptance
Market close: $76.72 on 2026-12-03
Market-data source: LSEG Data Library, TR.PriceClose, RIC DOCU.O
Original model report: failed; original refusal marks preserved
Corrected report: 17/17 Verifier marks correct; worksheet hook passed; final hook 17 passed, 0 refused; offline replay 17 passed, 0 refused
Evidence: ../runs/live/DOCU_2026-12-03/
Runtime note: Python 3.12 CLI run; this was not an unaided README ready-check run
GitHub evidence commit: 9e7ca6081ffeed6c221362cf18ef1f74cf3d1935, pushed to PR #15 at about 11:13 a.m. Eastern on December 4, 2026; PR #15 remains open and unmerged
```

The original model-generated report was refused. The separate deterministic source-backed correction passed the Verifier, worksheet hook, final evidence hook, and offline replay. It includes the Q3 FY2027 release metrics from the saved 8-K lines and the FY2026 annual facts used by the worksheet. The Q3 release facts and zero-debt facts are labeled as text-derived filing facts; they are not XBRL tags. The run and its GitHub publication were completed before the 8-K's 24-hour deadline of 2026-12-04 16:06:45 Eastern Standard Time. The original report and refusal marks remain preserved. No timestamp was backdated.

```text
Company: Salesforce, Inc.
Ticker: CRM
Expected release date: December 2, 2026, after market close
Investor Relations page to watch: https://investor.salesforce.com/news/news-details/2026/Salesforce-Announces-Date-of-Third-Quarter-Fiscal-2027-Earnings-Release-and-Webcast/
EDGAR page to watch: https://www.sec.gov/edgar/browse/?CIK=1108524
Primary runner: Aditi Nahane
Backup runner: Mrunalini
Team members who agreed: Aditi Nahane, Shachi, and Mrunalini
Decision date: 2026-11-29
```

## DocuSign live-report plan and result

```text
Company: Docusign, Inc.
Ticker: DOCU
Expected release date: December 3, 2026, after U.S. market close
Investor Relations page to watch: https://investor.docusign.com/news-and-events/press-releases/news-details/2026/Docusign-to-Announce-Third-Quarter-Fiscal-2027-Financial-Results-on-December-3-2026/default.aspx
EDGAR page to watch: https://www.sec.gov/edgar/browse/?CIK=1261333
Primary runner: Aditi Nahane
Backup runner: Shachi
Team agreement: Confirmed
Decision date: 2026-11-29
```

The expected date was a plan. DocuSign filed the eligible 8-K on December 3, 2026. The completed report is saved separately at `../runs/live/DOCU_2026-12-03/`.

## Run requirements

When either selected company's eligible 8-K appears, its runner must:

1. Record the SEC filing URL, form, accession number, and EDGAR `Accepted` time with its time zone.
2. Start the desk no later than 24 hours after that `Accepted` time.
3. Save the original run folder, filing texts, facts, market-data output, node inputs and outputs, report, verifier marks, worksheet marks, evidence-hook marks, run time, and any errors.
4. Keep a failed run and its original marks. Correct only the source, code, or instructions, then rerun. Do not edit filings, facts, or marks to force a pass.
5. Record the result in `runs/live` or the team's documented live-run location and update the Checkpoint 3 live-run table.

The Salesforce and DocuSign reports are recorded above. Both original model reports failed; both separate source-backed corrections passed their recorded Verifier and required hooks. The DocuSign run was assistant-operated and does not satisfy the separate unaided README ready check.
