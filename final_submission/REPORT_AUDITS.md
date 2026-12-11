**Ready check:** Command: `python -m streamlit run desk_ui.py`; date: December 6, 2026; runner: Mrunalini Pol; help: no person-to-person help was recorded. The initial launch had a local socket bind failure; she retried the README command. Full record: [READY_CHECK_RECORD.md](READY_CHECK_RECORD.md).

**Audit status:** Aditi personally checked the CRM and DOCU reports against their cited SEC filing lines and completed the hand audits. The comparisons were prepared with AI assistance. Completion was confirmed on December 6, 2026; the audit execution date was not provided. The original reports had 0 wrong claims; CRM omitted 7 of 9 expected financial highlights, and DOCU omitted 9 of 11. The completed copies include the omitted highlights and guidance.
# Two Live Report Hand Audits - CRM and DOCU


## Audit method and scope

- A wrong claim is a factual assertion in the final report that conflicts with, or is not supported by, its cited SEC source.
- For comparable missing-claim counts, the expected set is the list of bullets under the issuer's “Third Quarter Financial Highlights” heading in that quarter's 8-K earnings-release exhibit. Each source bullet counts as one expected claim. This set is fixed and auditable. It does not count omissions from other parts of the filings.
- Guidance omissions are noted separately. They are outside the missing-claim counts below because the two issuers present guidance in different formats.
- The audited reports are the final source-corrected desk reports. The original model outputs and their refusal marks remain separate and are not included in the final-report claim denominators.
- Report claim counts and live-week counts are separate. CRM and DOCU are two report rows, but both belong to Week 7 and count together as one live week.

## CRM — Salesforce, Inc.

**Report:** [CRM original live run](https://github.com/anahane-24/Aditi_MSF/tree/a09d5888392954fce5fa519c8a99d7a0d6c86b96/runs/live/CRM_2026-12-02)  
**SEC sources:** Form 8-K Exhibit 99.1, accession `0001108524-26-000258`; Form 10-K, accession `0001108524-26-000060`.  
**Original report result:** 17 numeric or financial claim entries checked, including 16 Verifier IDs and the report's separate diluted-share input; **0 wrong**. Of 9 expected third-quarter financial highlights, 2 appear in the report and **7 are missing**.  
**Completed copy:** [completed CRM report](CRM_desk_final_report_complete.md) adds all 7 omitted highlights and the remaining FY2027 guidance. **Wrong: 0. Missing: 0 of 9 highlights.**

### Report claim checks

| Report claim IDs | Filing support checked | Hand-audit result |
|---|---|---|
| C001 | 8-K Exhibit 99.1, line 00015: Q3 revenue of $11.6 billion, up 13% Y/Y and in constant currency, including $470 million Informatica contribution. | Correct |
| C002 | 8-K Exhibit 99.1, line 00017: GAAP diluted EPS of $2.47, up 13%; non-GAAP diluted EPS of $4.14, up 27%. | Correct |
| C003–C007 | 10-K lines 742, 754, 759, 1140, and 1108: FY2026 revenue $41,525 million; operating income $8,331 million; net income $7,457 million; diluted EPS $7.80; year-end stockholders' equity $59,142 million. | Correct |
| C008 | 8-K Exhibit 99.1, line 00032: Q4 FY2027 revenue guidance of $12.14–$12.29 billion, up 8%–10% Y/Y and 9%–10% in constant currency. | Correct |
| C009 | 10-K line 792: the cited description of subscription and support revenue growth, volume, pricing, and mix. | Correct |
| C010–C011 | 10-K lines 1092 and 1094: current debt $4,000 million and noncurrent debt $10,439 million. | Correct |
| C012–C014 | 10-K lines 881, 888, and 1217: operating cash flow $14,996 million; capital expenditures $594 million; depreciation and amortization $3,631 million. | Correct |
| C015 | 10-K line 1121: historical total revenue figures of $41,525 million, $37,895 million, and $34,857 million. | Correct |
| C016 | 10-K line 1448: the majority of noncurrent remaining performance obligation is expected to be recognized in 13–36 months. | Correct |
| Additional report input (not in Verifier table) | 10-K line 1142 and saved XBRL fact: weighted-average diluted shares of 956 million for FY2026. | Correct |

### Missing third-quarter financial highlights

The report covers the revenue highlight and the diluted EPS highlight. It omits these 7 of the 9 source bullets:

| # | Omitted claim from the 8-K exhibit |
|---:|---|
| 1 | cRPO of $33.6 billion, up 14% Y/Y and 15% in constant currency. |
| 2 | RPO of $65.3 billion, up 10% Y/Y. |
| 3 | Subscription and support revenue of $11.1 billion, up 14% Y/Y and in constant currency, including $454 million Informatica contribution. |
| 4 | GAAP operating margin of 22.8% and non-GAAP operating margin of 36.4%. |
| 5 | Operating cash flow of $1.6 billion, down 29% Y/Y, and free cash flow of $1.5 billion, down 33% Y/Y. |
| 6 | $366 million returned in dividends. |
| 7 | Completion of the $25 billion accelerated share repurchase; 133 million shares repurchased, representing a 14% reduction in shares outstanding. |

The CRM report includes Q4 revenue guidance. It omits other FY2027 guidance items. Those omissions are outside the comparable highlights count above and are not included in the missing-claim total. This count does not cover every disclosure in the filings.

## DOCU — Docusign, Inc.

**Report:** [DOCU original live run](https://github.com/anahane-24/Aditi_MSF/tree/a09d5888392954fce5fa519c8a99d7a0d6c86b96/runs/live/DOCU_2026-12-03), first published in commit [`9e7ca608`](https://github.com/anahane-24/Aditi_MSF/commit/9e7ca6081ffeed6c221362cf18ef1f74cf3d1935) and included in `main` at merge commit [`a09d588`](https://github.com/anahane-24/Aditi_MSF/commit/a09d5888392954fce5fa519c8a99d7a0d6c86b96). The later main commit replaces the stale PR #15 “open/unmerged” status.  
**Run record:** EDGAR accepted the 8-K on December 3, 2026, at 16:06:45 Eastern. The desk ran on December 4, 2026, at 10:51:50 Eastern, 18 hours, 45 minutes, 5 seconds after acceptance.  
**SEC sources:** Form 8-K Exhibit 99.1, accession `0001261333-26-000108`; Form 10-K, accession `0001261333-26-000021`; Form 10-Q, accession `0001261333-26-000099`. [SEC filing index](https://www.sec.gov/Archives/edgar/data/1261333/000126133326000108/0001261333-26-000108-index.htm).  
**Original report result:** 18 numeric or financial claim entries checked, including 17 Verifier IDs and the report's separate diluted-share input; **0 wrong**. Of 11 expected third-quarter financial highlights, 2 appear in the report and **9 are missing**.  
**Completed copy:** [completed DOCU report](DOCU_desk_final_report_complete.md) adds all 9 omitted highlights and the release guidance tables. **Wrong: 0. Missing: 0 of 11 highlights.**

### Report claim checks

| Report claim IDs | Filing support checked | Hand-audit result |
|---|---|---|
| C001–C003 | 8-K Exhibit 99.1, line 00013: Q3 revenue $896.9 million, 9.6% year-over-year growth, and approximately 1.0% foreign-exchange benefit. | Correct |
| C004 | 8-K Exhibit 99.1, line 00014: IAM was 17.4% of ARR at October 31, 2026, versus 15.1% at July 31, 2026. | Correct |
| C005–C010 | 10-K: FY2026 stockholders' equity $1,917.820 million; revenue $3,219.500 million; operating income $298.579 million; net income $309.085 million; diluted EPS $1.48; stockholders' equity $1,917.820 million. The report gives the related filing lines in C005–C010. | Correct |
| C011–C012 and C017 | 10-K: the 2023 and 2024 convertible notes were repaid in FY2024 (line 1677); no borrowings were outstanding under the Credit Facility at January 31, 2026 (line 1694). | Correct; the filing supports no current or noncurrent borrowing balance at year end. |
| C013–C015 | 10-K lines 1007–1008 and 1587: operating cash flow $1,165.007 million; capital expenditures $106.445 million; depreciation and amortization $100.000 million. | Correct |
| C016 | 10-K line 731: FY2026 revenue of $3,219.500 million. | Correct |
| Additional report input (not in Verifier table) | 10-K line 1231 and saved XBRL fact: weighted-average diluted shares of 209.118 million for FY2026. | Correct |

### Missing third-quarter financial highlights

The report covers the revenue highlight and the IAM share-of-ARR highlight. It omits these 9 of the 11 source bullets:

| # | Omitted claim from the 8-K exhibit |
|---:|---|
| 1 | GAAP and non-GAAP gross margin: 80.6% and 82.5%, versus 79.2% and 81.8%. |
| 2 | GAAP and non-GAAP operating margin: 15.6% and 33.4%, versus 10.4% and 31.4%. |
| 3 | GAAP basic EPS of $0.59 on 188 million shares, versus $0.41 on 202 million shares. |
| 4 | GAAP diluted EPS of $0.57 on 195 million shares, versus $0.40 on 208 million shares. |
| 5 | Non-GAAP diluted EPS of $1.25 on 195 million shares, versus $1.01 on 208 million shares. |
| 6 | Operating cash flow of $381.6 million, versus $290.3 million. |
| 7 | Free cash flow of $330.7 million (37% margin), versus $262.9 million (32% margin). |
| 8 | Cash, cash equivalents, and investments of $971.8 million at quarter end. |
| 9 | Common-stock repurchases of $274.7 million, versus $215.1 million. |

The DOCU report also omits the release's Q4 and FY2027 guidance tables. Those omissions are outside the comparable highlights count above and are not included in the missing-claim total. The run README records that the assistant-operated CLI run was not the independent README ready-check run. Automated Verifier and evidence-hook passes are recorded in the published files; they are not a personal hand-audit. Aditi confirms that she completed the personal source checks described here. Completion was confirmed on Dec. 6, 2026, by Aditi (A.); the audit execution date was not provided.

## Week count

CRM and DOCU remain separate report-level audit rows. Because both filings occurred in Week 7, they count together as **one live week**. Four-week outcomes remain **pending** because the reports are too recent to assess that period.


The saved UBER and GOOGL files in evidence/ are additional review snapshots. They are not counted as the two completed hand audits in this file. Their verifier outcomes remain separate from human audit results.
