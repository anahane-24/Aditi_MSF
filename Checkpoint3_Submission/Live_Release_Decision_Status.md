# Future live-release decision status

Checked: 2026-11-29

Status: **Team decision recorded. The live report is pending until Salesforce files its next eligible earnings release.**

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

Until the filing occurs and the desk runs within the 24-hour window, no Salesforce live report is complete.
