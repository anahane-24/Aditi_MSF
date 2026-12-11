# Live Run Record â€” Final Project

The course requires reports on companies that filed in each of Weeks 4â€“7. Each qualifying report must be committed within 24 hours of the filing's SEC **Accepted** time. These records distinguish an on-time live report from practice, failed, or late runs. CRM and DOCU are two reports but both belong to Week 7, so together they count as one qualifying week.

| Course week | Report | SEC earnings filing and Accepted time | Desk run time (Eastern) | First public evidence commit and time (Eastern) | Within 24 hours? | Result and record |
|---|---|---|---|---|---|---|
| Week 4, Nov. 9â€“15, 2026 | No qualifying report found in the reviewed live record | â€” | â€” | â€” | No evidence | Missing from the reviewed record. |
| Week 5, Nov. 16â€“22, 2026 | UBER review snapshot | 8-K accession `0001543151-26-000039`; Nov. 4, 2026, 11:55:39 UTC (Nov. 4, 6:55:39 AM Eastern) | Nov. 22, 2026, 2:03:42 PM | No commit recorded | No; approximately 439.1 hours after Accepted time | 34/34 automated verifier marks correct; the 8-K predates Week 5 and the run was late, so it does not qualify. [Saved report](evidence/UBER_20261122_140108/verified_report.md). |
| Week 6, Nov. 23â€“29, 2026 | GOOGL practice snapshot | 8-K accession `0001652044-26-000080`; Oct. 28, 2026, 4:01:33 PM Eastern | Nov. 29, 2026, 10:44:40 AM | No commit recorded | No | The 8-K predates Week 6; the Verifier marked 22/22 claims unsupported, so this practice run does not qualify. [Saved report](evidence/GOOGL_page_20261129_104436_EST/verified_report.md). |
| Week 7, Nov. 30â€“Dec. 6, 2026 | CRM live | 8-K accession `0001108524-26-000258`; Dec. 2, 2026, 4:06:37 PM Eastern | Dec. 2, 2026, 6:19:56 PM | `191ccd6bd1809a5c99ace8624ca4a56676b033f1`; Dec. 3, 2026, 2:21:45 PM | Yes; 22:15:08 after Accepted time | Original model report refused; separate source-backed report passed 16/16 verifier marks and 16/16 final hook checks. [CRM run record](https://github.com/anahane-24/Aditi_MSF/tree/a09d5888392954fce5fa519c8a99d7a0d6c86b96/runs/live/CRM_2026-12-02). |
| Week 7, Nov. 30â€“Dec. 6, 2026 | DOCU live | 8-K accession `0001261333-26-000108`; Dec. 3, 2026, 4:06:45 PM Eastern | Dec. 4, 2026, 10:51:50 AM | `9e7ca6081ffeed6c221362cf18ef1f74cf3d1935`; Dec. 4, 2026, 11:13:34 AM | Yes; 19:06:49 after Accepted time | Original model report refused; separate source-backed report passed 17/17 verifier marks and 17/17 final hook checks. The CLI run was not the fresh-clone README check. [DOCU run record](https://github.com/anahane-24/Aditi_MSF/tree/a09d5888392954fce5fa519c8a99d7a0d6c86b96/runs/live/DOCU_2026-12-03). |
| Practice, outside Weeks 4â€“7 | MSFT practice snapshot | 8-K accession `0001193125-26-436122`; Oct. 28, 2026, 4:04:44 PM Eastern | Nov. 22, 2026, 5:54:27 PM | No public live-evidence commit recorded | No | Practice run, outside the window. It is not a qualifying live-week report. |

## Week count and limits

The reviewed evidence supports **one qualifying week**: Week 7. The draft does not show qualifying reports for Weeks 4, 5, or 6. The course page sets three of four qualifying weeks as a **top-tier gate**. This result does not by itself mean the project fails; the course lists no live report at all or no product manual as the fail rule. Do not backdate a commit or count a late report as on time.

CRM and DOCU each have a recorded live report and commit within 24 hours. Both are Week 7, so they count as **one week**, not two. Their run records are permanent at the linked commit in the Aditi_MSF repository.

The independent fresh-clone README check is recorded separately in [READY_CHECK_RECORD.md](READY_CHECK_RECORD.md). Automated verifier marks are not human audits; see [REPORT_AUDITS.md](REPORT_AUDITS.md) for the completed CRM and DOCU hand audits.
