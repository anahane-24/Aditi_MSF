# Fresh-clone README ready check

Complete this record after the run. The runner must be a team member who did
not write the README. They must use a fresh clone on their own computer and
follow the README without help.

## Status after PR #16 merge — 2026-12-05

PR #16 merged into `main` at `4152ff84ef927ce6fc7d3ee9c15103429951e3fc`. It adds a regression test for UTF-8 punctuation. The existing decoder reads SEC bytes as UTF-8, and filing text is saved with explicit UTF-8 encoding. The focused regression test passed. This merge does not count as the ready check; the qualifying run remains pending.

Mrunalini is eligible to perform the next attempt because she did not write the README. She must use a fresh clone of the updated `main` on her own computer, choose the ticker herself, and follow the README without help. Record the actual run below. Keep all prior failed and AI-assisted attempts unchanged.
## Run record

| Field | Record |
|---|---|
| Runner name | Shachi Kaushik |
| Did the runner write the README? | No. The runner confirmed this; README commit `d1e4d63` is by Aditi Nahane (`anahane-24`). |
| Company and ticker chosen by the runner | Attempt 1: NVIDIA Corporation (`NVDA`); attempt 2: Apple Inc. (`AAPL`); attempt 3: Microsoft Corporation (`MSFT`, peer `AAPL`). The MSFT run generated reports but did not pass the final evidence hook. |
| Repository clone URL | `https://github.com/anahane-24/Aditi_MSF.git` |
| Date and time of clone | 2026-11-29 14:52:02 EST |
| Exact command used to install packages | `python3.13 -m venv .venv && source .venv/bin/activate && python -m pip install --upgrade pip && python -m pip install -r requirements.txt` |
| Exact command used to start the page | `python -m streamlit run desk_ui.py --server.port 8502 --server.headless true` |
| Did the runner need help? | No |
| Exact command used to run the desk, if shown | `python desk_pipeline.py MSFT --peers AAPL` |
| Node names and order shown by the page | `Steps (1-7)` -> `Research Analyst` -> `Financial Analyst` -> `Investment Advisor` -> `Strategy Manager` (with retry loop for revisions: `Research Analyst`, `Financial Analyst`, `Investment Advisor`, then `Strategy Manager` final compile) -> `Verifier` -> `Evidence hook on agent-team output` -> `Worksheet from saved run` -> `Worksheet hook` -> `Verifier on joined report` -> `Final evidence hook` -> `Source-backed correction fallback` (stopped with the error below) |
| Run result | **Failed; report not verified.** The MSFT agent flow, worksheet, and joined-report verifier ran, and report files were generated. The final evidence hook did not pass. Its JSON summary reports 30 claim blocks, 2 passed, and 29 refused, but its 30-entry `marks` array contains 2 passed and 28 refused. The summary fields are internally inconsistent; no hook marks were changed. The source-backed correction fallback then stopped with `ValueError: No saved 10-K line contains depreciation value 34300000000`. Offline replay has the same summary-versus-array mismatch: summary reports 30 claim blocks, 2 passed, and 29 refused; its 30-entry `marks` array contains 2 passed and 28 refused. |
| Verified report path | **None; no report passed final verification.** Generated, unverified files: `data/MICROSOFT_CORP_20261129_150017_434786_EST/verified_report.md` and `data/MICROSOFT_CORP_20261129_150017_434786_EST/desk_final_report.md`. |
| Final evidence hook result | `final_hook_marks.json`: summary says 30 claim blocks, 2 passed, 29 refused; the 30 individual marks contain 2 passed and 28 refused. `replay_hook_marks.json` has the same values and mismatch. These saved summary fields do not add up; the report remains failed/not verified. |
| Worksheet hook result | `passed` (`worksheet_hook_marks.json`: "Worksheet inputs, sources, and arithmetic match saved facts.") |
| Verifier result | Verifier completed 30 claim checks: 2 `correct`, 28 `unsupported` (`verification_marks.json`). The saved final-hook summary reports 29 refusals, while its 30 individual marks show 28 refusals. These are conflicting hook records, so neither is stated here as the confirmed refusal count; the report remains failed/not verified. |
| Commit containing this completed record | See the `ready-check-shachi` branch / PR commit history. The record does not embed its own commit SHA because changing the record changes that SHA. |
| Notes or error text | 1. Attempt 1 on `NVDA`: Failed at Step 5 with `KeyError: 'capex'` because the reader did not recognize NVIDIA's `PaymentsToAcquireProductiveAssets` tag for capital expenditures.<br>2. Attempt 2 on `AAPL`: Steps 1-7 and analyst nodes ran; the source-backed correction fallback stopped with `ValueError: No saved 10-K line contains depreciation value 8700000000`.<br>3. Attempt 3 on `MSFT`: The `final_hook_marks.json` summary reports 2 passed and 29 refused across 30 claim blocks, while its marks array contains 2 passed and 28 refused. `replay_hook_marks.json` has the same summary-versus-array mismatch. The source-backed correction fallback stopped with `ValueError: No saved 10-K line contains depreciation value 34300000000`. The MSFT report is not verified.<br>4. The three pre-existing GOOGL run folders in this fresh clone were preserved without modification. |

## Runner confirmation

I followed the repository README from my fresh clone. I record the run result
above. I did not change filings, facts, verifier marks, or hook marks to make
the run pass.

Runner initials: SK  Date: 2026-11-29

## Subsequent fresh-clone attempt — AAPL (2026-11-29)

This entry records the new clone and page run after the source-handling fix was
merged. The earlier NVDA, AAPL, and MSFT attempts above remain unchanged.

| Field | Record |
|---|---|
| Runner | Shachi Kaushik |
| Did the runner write the README? | No; this is the runner confirmation already recorded above. |
| Fresh clone | `https://github.com/anahane-24/Aditi_MSF.git`, `main` at `18a7956df223e1bbfa21d7ea81c3c7a73aa585af` (“Fix source-backed desk matching and hook counts”). Clone created 2026-11-29 15:56:13 EST at `/Users/shachi/Documents/FIN67110/Aditi_MSF_ready_check_checkpoint3_20261129`. |
| Python and package setup | Default `python` was Python 3.14.7. The README install command `python -m venv .venv && source .venv/bin/activate && python -m pip install --upgrade pip && python -m pip install -r requirements.txt` did not complete: the first PyPI access failed with `NameResolutionError` for `pypi.org`; on retry, pip reported `No matching distribution found for crewai<1.16,>=1.15` because the available CrewAI releases require Python `<3.14`. Setup then succeeded with `python3.13 -m venv .venv313 && source .venv313/bin/activate && python -m pip install --upgrade pip && python -m pip install -r requirements.txt` (Python 3.13.18). |
| Help needed? | **Yes.** The assistant created the blank, ignored `.env` template, advised using Python 3.13 after the Python 3.14 dependency failure, started the page, and suggested AAPL. Shachi entered AAPL and started the run from the page. This was not an unaided README check. |
| Page launch | `source .venv313/bin/activate && python -m streamlit run desk_ui.py`. The first launch attempt returned `PermissionError: [Errno 1] Operation not permitted` while binding the local socket. Retrying the same README command with local-port permission started the page at `http://localhost:8503`. |
| Company and ticker | Apple Inc. (`AAPL`), suggested by the assistant and entered by Shachi in the page; no peers. |
| Run time and timezone | `2026-11-29 16:05:23 EST` (`run_metadata.json`: `2026-11-29T16:05:23-05:00`). |
| Command used to run the desk | Started from the page using **Run agent team** for `AAPL`; the README page-launch command above was used. |
| Node order and result | `Steps (1–7)` completed and saved the filing/facts bundle; `Research Analyst` started and failed on its model call. No later agent node ran. The exact service error was `OpenAI API call failed: Error code: 400 - {'detail': 'Model not found'}`; the flow ended with `openai.BadRequestError: Error code: 400 - {'detail': 'Model not found'}`. |
| Run result | **Failed; not verified.** The run folder is `data/Apple_Inc._20261129_160519_892173_EST/`. It contains saved filings, `facts.json`, `worksheet_calculations.json`, and `worksheet_output.md`. It contains no `desk_final_report.md` or `verified_report.md`. |
| Evidence hook | **Not run.** No final evidence-hook marks file was created for this attempt. |
| Worksheet hook | **Not run.** Worksheet output was created by the data steps, but no worksheet-hook marks file was created. |
| Verifier | **Not run.** The flow failed before the Verifier node; no verification marks file was created. |
| Exact run error | `OpenAI API call failed: Error code: 400 - {'detail': 'Model not found'}`. The API returned this error twice during the Research Analyst call; the flow stopped with `BadRequestError` and pipeline exit code 1. |

The run folder and its source evidence were preserved. This attempt does not
complete the ready check: the run failed before a report or hook results were
produced, and setup/run assistance was needed.

## AI-assisted practice — Mrunalini, MSFT (2026-11-29)

This entry records an AI-assisted practice run after the professor allowed
AI-assisted practice. It does not replace an unaided qualifying ready check if
the current grading rule still requires the runner to use the README without
help. Earlier attempts above remain unchanged.

| Field | Record |
|---|---|
| Runner | Mrunalini Pol. Mrunalini did not write the README; repository history attributes the README to Aditi Nahane. |
| Assistance | **Yes.** The AI created the fresh clone and virtual environment, installed packages, ran the model-access check, selected MSFT after COST lacked a required depreciation fact, operated the page through Streamlit AppTest, diagnosed the evidence defects, prepared the code fix, and repeated the run. |
| Fresh clone and code | Fresh clone from `https://github.com/mrunalinipol/Aditi_MSF.git`, branch `mrunalini/ready-check-evidence-fixes`, commit `fed3f3f180a4e4c7fa7f7685e0d236aac8d231f9`. Its changes were merged into shared `main` through PR #12 at merge commit `6f0ceea470f9c605c53f1f80bf4e64cff4f6c7b3`. |
| Date, time, and time zone | Run metadata: `2026-11-29T20:05:10-05:00` (EST). |
| Company and ticker | Microsoft Corporation (`MSFT`), no peers. |
| Setup commands | `python3.13 -m venv .venv`; `.venv/bin/python -m pip install -r requirements.txt`; `.venv/bin/python -m unittest discover -s tests -v`. All 49 tests passed. |
| Model-access check | `MODEL='qwen3-coder:latest' .venv/bin/python check_model_access.py`; result: the configured model was visible to the private API key. Credentials remained outside the clone and were not printed or committed. |
| Page operation | Streamlit AppTest loaded `desk_ui.py`, entered `MSFT`, left peer/start-date/filed-time fields blank, clicked **Run agent team**, and returned `Agent team finished.` The exact automation command used a temporary script outside the repository: `MODEL='qwen3-coder:latest' .venv/bin/python /private/tmp/run_aditi_practice_apptest.py`. |
| Node order | Steps 1–7 → Research Analyst → Financial Analyst → Investment Advisor → Strategy Manager → retry loop and final compile → Verifier → agent-report evidence hook → Worksheet → Worksheet hook → Verifier on joined report → Final evidence hook → deterministic source-backed correction → Verifier on correction → Final evidence hook. |
| Run folder | `data/MICROSOFT_CORP_20261129_200504_938602_EST/` in the fresh practice clone. Generated run folders remain untracked and must not be committed. |
| Original model report | **Refused and preserved.** `team_hook_marks.json` records 6 passed claims and 10 refused claims; its verifier gate is refused. The original Strategy Manager report is not verified. |
| Source-backed final report | `data/MICROSOFT_CORP_20261129_200504_938602_EST/desk_final_report.md`. The report states that the original model report failed and that the verifier table applies to the deterministic source-backed correction. |
| Final Verifier | `verification_marks.json`: 13 of 13 claims marked `correct`. |
| Worksheet hook | `worksheet_hook_marks.json`: `passed`; the saved inputs, sources, and arithmetic match the saved facts. Market price was unavailable, so the decision remained `review required`; no price was invented. |
| Final evidence hook | `final_hook_marks.json`: 13 passed, 0 refused, overall `passed`; worksheet gate `passed`; verifier-marks gate `passed`. |
| Offline replay | `.venv/bin/python desk_pipeline.py --replay data/MICROSOFT_CORP_20261129_200504_938602_EST`; 13 passed, 0 refused, overall `passed`. |
| Filing-time condition | The earnings 8-K Accepted time was `2026-10-28T16:04:44-04:00`. This 2026-11-29 run is outside 24 hours and is **not** a live-release report. |
| Code correction used | The number matcher no longer accepts `9.2 billion` as a suffix inside `19.2 billion`. The MSFT current-debt claim now cites saved 10-K line 5128, which contains `9,227`. The final report also separates the failed original Strategy Manager report from the verified deterministic correction. |
| Review status | PR #12 (`https://github.com/anahane-24/Aditi_MSF/pull/12`) was merged into shared `main` at `6f0ceea470f9c605c53f1f80bf4e64cff4f6c7b3`. This AI-assisted practice remains separate from the qualifying unaided ready check. |

## Mrunalini confirmation

I, Mrunalini Pol, authorized the AI assistant to add this confirmation for me.
I confirm that the AI-assisted practice details above accurately record the
run and its assistance. I understand that this is not an unaided ready check.

Runner initials: MP  Date: 2026-11-29

## Reported follow-up page attempt — AAPL (details pending)

Shachi later reported another AAPL page attempt. This entry records only the
details in her message. It does not replace the earlier attempts or their
evidence. The run folder and saved marks were not available when this entry
was prepared, so the result below is not an independent audit of those files.

| Field | Record |
|---|---|
| Runner and ticker | Shachi reported an AAPL page retry. |
| Run date and time, clone commit, and run-folder path | Not provided in the message; Shachi must add these from the saved run record. |
| Fresh clone and help needed | Not confirmed for this attempt. Do not count it as an independent README ready check until Shachi confirms both from her run evidence. |
| Verifier result | Shachi reported that claim `C012` (diluted shares) was marked wrong. The report stated `14,720 million shares`; saved facts state `14,720,306,000 shares`. |
| Worksheet hook | Passed, as reported by Shachi. |
| Final evidence hook | Refused 1 of 14 claims, as reported by Shachi. The saved hook file was not available for review. |
| Team hook | Shachi reports that 17 claims were refused. Each refusal has the recorded generic reason that no saved filing line or XBRL fact supports the claim. She reports that the marks have no source entries. The following source map identifies files needed for assessment; it does not establish that a claim is correct. |
| Overall result | **Failed; not verified.** Keep the report and marks unchanged. This attempt does not pass the ready check. |

Shachi must add the exact run time, report path, clone commit, command, node order,
help status, and saved Verifier and hook results from the run folder. Do not
edit the report, facts, filings, or marks to make the run pass.

After this failed attempt, PR #10 was merged to `main` at commit
`e896e005e992a58db0d3654e14c35eb9457694c3`. The merge does not change this
saved run or its marks. The ready check remains pending. A new attempt must use
a fresh clone of the updated repository and follow the README.

### Team-hook refusal source map, reported by Shachi

The saved hook marks record these 17 refusals with no source entries, according
to Shachi's review. These are files to inspect. This map does not verify the
claims or make them pass.

| Claim IDs | Reason recorded | Saved files needed to assess |
|---|---|---|
| C001 | No saved filing line or XBRL fact supports the bundled quarter results and management statement. | `8-K_Ex99.1_2026-11-02.txt`; `10-K_2026-11-03.txt`; `10-Q_2026-07-31.txt` for quarter cash-flow comparison; `filings.json` |
| C002 | No source was attached for quarter results, operating cash flow, interest-rate sensitivity, or FX VaR. | `8-K_Ex99.1_2026-11-02.txt`; `10-K_2026-11-03.txt`; `10-Q_2026-07-31.txt`; `facts.json`; `filings.json` |
| C003 | No source was attached for the foreign-exchange insight. | `10-K_2026-11-03.txt`; `10-Q_2026-07-31.txt`; `filings.json` |
| C013–C017 | No source was attached for the ratio calculations. | `facts.json`; `10-K_2026-11-03.txt`; `step_output.txt` for printed inputs and calculations |
| C018–C021 | No source was attached for quarterly revenue, growth, diluted EPS, or the quarter-end/filing note. | `8-K_Ex99.1_2026-11-02.txt`; `filings.json` |
| C022–C024 | No source was attached for valuation scenario assumptions and per-share results. These are worksheet outputs, not filing facts. | `worksheet_output.md`; `worksheet_calculations.json`; `config/valuation_worksheet_inputs.md`; `facts.json` |
| C025 | No source was attached for the decision-screen result. | `market_data.json`; `worksheet_calculations.json`; `worksheet_output.md`; `config/worksheet_policy.json` |
| C027 | No source was attached, and the cited filename and accession are malformed. | `10-K_2026-11-03.txt`; `filings.json`; `role_outputs.json` for the original citation |

## AI-assisted fresh-clone attempt — Mrunalini, MSFT (2026-12-06)

This entry records the actual fresh-clone run at commit
`a44a957bf121f5b57f5c644fb98b95ff41fbd052`. The saved run evidence is
preserved without modification. Because AI assistance was used for setup,
company selection, page operation, and post-run review, this entry does not
claim to be an unaided qualifying ready check.

| Field | Record |
|---|---|
| Runner | Mrunalini Pol. Mrunalini did not write the README; the repository record attributes it to Aditi Nahane. |
| Ticker | Microsoft Corporation (`MSFT`), no peers. Selected because Microsoft has extensive SEC filings, clear business segments, and strong public disclosures suitable for a reproducible desk test. |
| Run date and time | `2026-12-06T18:29:03-05:00` (EST), from `run_metadata.json`. |
| Fresh clone | `https://github.com/anahane-24/Aditi_MSF.git`, branch `main`, commit `a44a957bf121f5b57f5c644fb98b95ff41fbd052`; initial status was `## main...origin/main`. Clone folder: `/Users/mrunalinipol/Aditi_MSF_qualifying_ready_check`. |
| Python and package setup | Python 3.13.15. Commands: `python3.13 -m venv .venv`; `source .venv/bin/activate`; `python -m pip install --upgrade pip`; `python -m pip install -r requirements.txt`. Package installation completed successfully. |
| Private settings and Git ignore | A private `.env` was configured locally. `git check-ignore .env` returned `.env`. No API key or `.env` value is recorded here. |
| Model-access check | `python check_model_access.py` reported `Configured model: qwen3-coder:latest` and `The API key can see the configured model.` |
| Page launch | `python -m streamlit run desk_ui.py`. The first sandboxed launch could not bind the local socket and returned `PermissionError: [Errno 1] Operation not permitted`; retrying the same README command with local-port permission started the page at `http://localhost:8501`. |
| Run command | Entered `MSFT` in the Streamlit page and pressed **Run agent team**. No separate command-line pipeline command was used. |
| Help needed | **Yes.** The AI assistant cloned the repository, ran setup commands, created the `.env` template, selected MSFT, operated the page, monitored the run, and reviewed the preserved results. This was not an unaided attempt. |
| Node order | Steps 1–7 → Research Analyst → Financial Analyst → Investment Advisor → Strategy Manager → retry routing and role revisions → Strategy Manager final compile → Verifier → agent-report evidence hook → Worksheet → Worksheet hook → Verifier on the source-backed correction → Final evidence hook. |
| Run folder | `data/MICROSOFT_CORP_20261206_182858_068120_EST/`. This generated folder remains ignored and is not committed. |
| Original agent report and hook | The original model report is preserved. `team_hook_marks.json` records 6 claims: 3 passed and 3 refused; the verifier gate and overall status are `refused`. |
| Final report path | `data/MICROSOFT_CORP_20261206_182858_068120_EST/desk_final_report.md`. The report states that the original Strategy Manager report failed and preserves the source-backed correction separately. |
| Verifier result | `verification_marks.json` contains 13 claims, all marked `correct`. |
| Worksheet hook | `worksheet_hook_marks.json`: `passed`; saved inputs, sources, and arithmetic match the saved facts. |
| Final evidence hook | `final_hook_marks.json`: 13 passed, 0 refused; worksheet gate `passed`; verifier-marks gate `passed`; overall status `passed`. |
| Page error after the saved run | After the complete run evidence was saved, the page showed a populated screen-start value and reported: `desk_pipeline.py: error: --start is only used with screen`. This page error is recorded without changing the successful saved verifier or hook files. |
| Evidence preservation | The original model report, SEC filing text, `facts.json`, verifier marks, hook marks, and all other run files were not edited. `.env`, API credentials, and generated `data/` files are not included in this record commit. |

## Mrunalini confirmation — 2026-12-06

I, Mrunalini Pol, authorized the AI assistant to complete this record in GitHub.
I confirm that this entry records an AI-assisted attempt and does not represent
an unaided README check.

Runner initials: MP  Date: 2026-12-06
