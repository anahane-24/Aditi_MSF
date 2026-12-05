# Live Report Audits — First Draft

**Status:** AI-assisted precheck only. This is not the required student hand audit. Aditi must open the cited SEC filings, check the report and every value, add source line references, audit all other Financial Analyst numbers, and enter her own initials and date. No initials or dates are supplied here.

The course checklist defines errors as wrong plus unsupported. Missing claims are counted separately. It requires eight annual 10-K claims, three latest-release claims, every other number in the Financial Analyst section, and report-template and recommendation rows. A verifier or evidence-hook pass does not replace this audit.

Saved 10-K line numbers below refer to the archived filing text in each run folder (`runs/live/CRM_2026-12-02/10-K_2026-03-02.txt` and `runs/live/DOCU_2026-12-03/10-K_2026-03-18.txt`). The saved 8-K line numbers refer to the matching `8-K_Ex99.1_*.txt` file. Aditi must open the SEC filing and confirm each line herself.

## Salesforce (CRM), December 2, 2026

Report: [`desk_final_report.md`](runs/live/CRM_2026-12-02/desk_final_report.md). The original model report and marks remain in the same run folder. This table checks the corrected report's eleven fixed core claims against saved filing facts and release text. The source line and human mark fields remain for Aditi to complete.

| # | Core claim | Corrected report says | Filing figure or calculation | AI precheck | Source to open and record |
|---:|---|---|---|---|---|
| 1 | Latest fiscal-year revenue | $41,525 million | $41,525 million | Correct | [10-K accession 0001108524-26-000060](https://www.sec.gov/Archives/edgar/data/1108524/000110852426000060/); `facts.json`, FY ended 2026-01-31. Saved 10-K text line 1121. Hand checked: ___ |
| 2 | Revenue growth versus prior fiscal year | Not stated | ($41,525m / $37,895m) − 1 = 9.58% | Missing | Same 10-K; saved text lines 1121-1122 show FY2026 and FY2025 revenue. Hand checked: ___ |
| 3 | Operating income and operating margin | $8,331m operating income; margin not stated | $8,331m / $41,525m = 20.06% | Partial; count missing for margin | Same 10-K; saved text lines 1121 (revenue) and 1133 (operating income). Hand checked: ___ |
| 4 | Net income attributable to company | $7,457 million | $7,457 million | Correct | Same 10-K; saved text line 1138. Hand checked: ___ |
| 5 | GAAP diluted EPS, annual | $7.80 per share | $7.80 per share | Correct | Same 10-K; saved 10-K text line 1140. Hand checked: ___ |
| 6 | Return on average equity | 12.40% | $7,457m / average of $59,142m and $61,173m = 12.40% | Correct | Same 10-K; saved text line 1138 (net income), lines 1108 and 1197-1205 (equity balances). Hand checked: ___ |
| 7 | Debt to equity, including current portion | 24.41% | ($4,000m + $10,439m) / $59,142m = 24.41% | Correct | Same 10-K; saved text lines 1092 (current debt), 1094 (noncurrent debt), and 1108 (equity). Hand checked: ___ |
| 8 | Free cash flow | Not stated | $14,996m − $594m = $14,402m | Missing | Same 10-K; saved text line 1228 (operating cash flow) and line 1236 (capital expenditures). Hand checked: ___ |
| 9 | Latest quarter revenue | $11.6 billion | $11.6 billion in the release | Correct | [8-K accession 0001108524-26-000258](https://www.sec.gov/Archives/edgar/data/1108524/000110852426000258/), Exhibit 99.1; saved text line 15. Hand checked: ___ |
| 10 | Latest quarter revenue growth year over year | 13% | 13% year over year | Correct | Same 8-K Exhibit 99.1; saved text line 15. Hand checked: ___ |
| 11 | Latest quarter GAAP diluted EPS | $2.47 | $2.47 | Correct | Same 8-K Exhibit 99.1; saved text line 17. Hand checked: ___ |

**AI precheck only:** errors 0; missing 3 (claims 2, 3 margin, and 8). **Aditi's hand-audit counts:** pending. **Initials/date:** __________.

## DocuSign (DOCU), December 3, 2026

Report: [`desk_final_report.md`](runs/live/DOCU_2026-12-03/desk_final_report.md). The original model report and marks remain in the same run folder. This table checks the corrected report's eleven fixed core claims against saved filing facts and release text. The source line and human mark fields remain for Aditi to complete.

| # | Core claim | Corrected report says | Filing figure or calculation | AI precheck | Source to open and record |
|---:|---|---|---|---|---|
| 1 | Latest fiscal-year revenue | $3,219.500 million | $3,219.500 million | Correct | [10-K accession 0001261333-26-000021](https://www.sec.gov/Archives/edgar/data/1261333/000126133326000021/); saved text line 1208. Hand checked: ___ |
| 2 | Revenue growth versus prior fiscal year | Not stated | ($3,219.500m / $2,976.739m) − 1 = 8.16% | Missing | Same 10-K; saved text line 1208 gives FY2026 and FY2025 revenue. Hand checked: ___ |
| 3 | Operating income and operating margin | $298.579m operating income; margin not stated | $298.579m / $3,219.500m = 9.27% | Partial; count missing for margin | Same 10-K; saved text lines 1208 (revenue) and 1220 (operating income). Hand checked: ___ |
| 4 | Net income attributable to company | $309.085 million | $309.085 million | Correct | Same 10-K; saved text line 1225. Hand checked: ___ |
| 5 | GAAP diluted EPS, annual | $1.48 per share | $1.48 per share | Correct | Same 10-K; saved text line 1836. Hand checked: ___ |
| 6 | Return on average equity | 15.77% | $309.085m / average of $1,917.820m and $2,002.692m = 15.77% | Correct | Same 10-K; saved text line 1225 (net income) and line 1197 (equity balances). Hand checked: ___ |
| 7 | Debt to equity, including current portion | 0.00% | ($0 + $0) / $1,917.820m = 0.00%; 10-K text says no outstanding borrowings | Correct, subject to Aditi checking the quoted line | Same 10-K; saved text line 882 states no outstanding borrowings under the credit facility. Check the balance sheet and this disclosure. Hand checked: ___ |
| 8 | Free cash flow | Not stated | $1,165.007m − $106.445m = $1,058.562m | Missing | Same 10-K; saved text line 1315 (operating cash flow) and line 1321 (property/equipment purchases). Hand checked: ___ |
| 9 | Latest quarter revenue | $896.9 million | $896.9 million | Correct | [8-K accession 0001261333-26-000108](https://www.sec.gov/Archives/edgar/data/1261333/000126133326000108/), Exhibit 99.1; saved text line 13. Hand checked: ___ |
| 10 | Latest quarter revenue growth year over year | 9.6% | 9.6% | Correct | Same 8-K Exhibit 99.1; saved text line 13. Hand checked: ___ |
| 11 | Latest quarter GAAP diluted EPS | Not stated in corrected report | $0.57 per diluted share in the release | Missing | Same 8-K Exhibit 99.1; saved text line 18. Hand checked: ___ |

**AI precheck only:** errors 0; missing 4 (claims 2, 3 margin, 8, and 11). **Aditi's hand-audit counts:** pending. **Initials/date:** __________.

## Required remaining audit scope

The two tables above cover only the eleven fixed core claims. Aditi must also check every other number in each Financial Analyst section, including worksheet inputs and calculations, valuation cases, margin of safety, price-to-earnings if stated, the report template's five headings, and whether the recommendation names a stated deciding number and uses claims that the audit marks correct. Record wrong, unsupported, missing, and not-in-filings separately as the course checklist directs. Do not use the automated marks as personal marks.

## Run and mark evidence

- [CRM run record and original outcomes](runs/live/CRM_2026-12-02/README.md)
- [DOCU run record and original outcomes](runs/live/DOCU_2026-12-03/README.md)
- [Official report-audit checklist](https://cinderzhang.github.io/FIN67110-Fall2026/reference/audit-checklist.html)
- [Project requirements](https://cinderzhang.github.io/FIN67110-Fall2026/project.html)
