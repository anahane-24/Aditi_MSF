# Live Run Record - Final Project

The course requires a report on a company that filed in each of Weeks 4-7, with the report committed within 24 hours of the SEC filing's **Accepted** time. CRM and DOCU are two reports from Week 7, so together they count as one qualifying week.

| Course week | Report or status | SEC earnings filing and Accepted time | Desk run time (Eastern) | First public evidence commit | Within 24 hours? | Result and record |
|---|---|---|---|---|---|---|
| Week 4, Nov. 9-15, 2026 | No qualifying report found in the reviewed record | - | - | - | No evidence | Missing from the reviewed record. |
| Week 5, Nov. 16-22, 2026 | NVDA | 8-K accession `0001045810-26-000088`; Nov. 17, 2026, 4:20:51 PM Eastern | Dec. 6, 2026, 1:33:05 PM | No timely commit recorded | No; 453 hours, 12 minutes, 14 seconds after acceptance | Source-corrected report; deterministic final hook passed 18/18 claims, 0 refused. The model Verifier was unavailable after an earlier endpoint failure. [NVDA run record](evidence/NVDA_20261206_late/NVDA_LATE_RUN_RECORD.md). Late; does not qualify. |
| Week 6, Nov. 23-29, 2026 | No qualifying report found in the reviewed record | - | - | - | No evidence | Missing from the reviewed record. The GOOGL practice snapshot used an Oct. 28 filing, outside Week 6; its Verifier marked 22/22 claims unsupported. [GOOGL snapshot](evidence/GOOGL_page_20261129_104436_EST/verified_report.md). |
| Week 7, Nov. 30-Dec. 6, 2026 | CRM | 8-K accession `0001108524-26-000258`; Dec. 2, 2026, 4:06:37 PM Eastern | Dec. 2, 2026, 6:19:56 PM | `191ccd6bd1809a5c99ace8624ca4a56676b033f1`; Dec. 3, 2026, 2:21:45 PM | Yes; 22:15:08 after acceptance | Original model report refused; separate source-backed report passed 16/16 Verifier marks and 16/16 final hook checks. [CRM run record](https://github.com/anahane-24/Aditi_MSF/tree/a09d5888392954fce5fa519c8a99d7a0d6c86b96/runs/live/CRM_2026-12-02). |
| Week 7, Nov. 30-Dec. 6, 2026 | DOCU | 8-K accession `0001261333-26-000108`; Dec. 3, 2026, 4:06:45 PM Eastern | Dec. 4, 2026, 10:51:50 AM | `9e7ca6081ffeed6c221362cf18ef1f74cf3d1935`; Dec. 4, 2026, 11:13:34 AM | Yes; 19:06:49 after acceptance | Original model report refused; separate source-backed report passed 17/17 Verifier marks and 17/17 final hook checks. The CLI run was not the fresh-clone README check. [DOCU run record](https://github.com/anahane-24/Aditi_MSF/tree/a09d5888392954fce5fa519c8a99d7a0d6c86b96/runs/live/DOCU_2026-12-03). |

## Additional late or practice runs

- **UBER:** 8-K accession `0001543151-26-000039`, accepted Nov. 4, 2026 at 11:55:39 UTC. The run was Nov. 22 at 2:03:42 PM Eastern, about 439.1 hours later. No commit was recorded. The filing predates Week 5 and the run was late. Its saved verifier marks were 34/34 correct, but it does not qualify. [Saved report](evidence/UBER_20261122_140108/verified_report.md).
- **GOOGL:** The practice run was Nov. 29, 2026. Its cited earnings filing was accepted Oct. 28, outside Week 6, and the Verifier marked 22/22 claims unsupported. It does not qualify.
- **MSFT:** The Nov. 22, 2026 run was a practice report on an Oct. 28 filing. It is outside Weeks 4-7 and does not qualify.

## Week count and limits

The reviewed evidence supports **one qualifying week: Week 7**. CRM and DOCU are two on-time reports in that week, not two weeks. The record does not show qualifying reports in Weeks 4, 5, or 6. Three qualifying weeks are a **top-tier ranking gate**. This does not by itself mean the project fails; the course's fail rule is no live report at all or no product manual. Do not backdate commits or count late runs as on time.

The independent fresh-clone README check is in [READY_CHECK_RECORD.md](READY_CHECK_RECORD.md). Automated verifier marks are not human audits; see [REPORT_AUDITS.md](REPORT_AUDITS.md) for the completed CRM and DOCU hand audits.
