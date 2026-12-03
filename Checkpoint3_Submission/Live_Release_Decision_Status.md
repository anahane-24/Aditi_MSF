# Future live-release decision status

Checked: 2026-12-03

Status: **Salesforce CRM has a live run with a source-backed corrected report. The run and GitHub publication occurred within 24 hours of the 8-K accepted time. The original model report remains failed and preserved.**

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

## Second live report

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

The expected release date is a plan, not proof that an eligible filing is available. The team selected DOCU, with Aditi as primary runner and Shachi as backup. When DocuSign files its earnings 8-K, the runner must use that filing's EDGAR `Accepted` time and run the desk within 24 hours. Save its run evidence as a separate live report.

## Run requirements

When either selected company's eligible 8-K appears, its runner must:

1. Record the SEC filing URL, form, accession number, and EDGAR `Accepted` time with its time zone.
2. Start the desk no later than 24 hours after that `Accepted` time.
3. Save the original run folder, filing texts, facts, market-data output, node inputs and outputs, report, verifier marks, worksheet marks, evidence-hook marks, run time, and any errors.
4. Keep a failed run and its original marks. Correct only the source, code, or instructions, then rerun. Do not edit filings, facts, or marks to force a pass.
5. Record the result in `runs/live` or the team's documented live-run location and update the Checkpoint 3 live-run table.

The Salesforce report is recorded above. The DocuSign report remains pending until its eligible filing appears and its assigned runner completes and records a run within 24 hours.
