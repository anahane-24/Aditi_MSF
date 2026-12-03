# Aditi_MSF — SEC Equity Research Desk

This repository contains a Python research desk. It reads SEC filings, runs the fixed agent workflow, builds a worksheet, and checks the report with evidence hooks. It also provides a local Streamlit page.

**Team-owned work:** Three Checks owns the filing evidence hook and audit trail.

**Join:** Our skill-team join is the pipeline: one command runs the SEC steps, fixed agent Flow, and worksheet in order through saved run files; the evidence hook is the guard that checks the team and worksheet outputs. No role calls the seeker or worksheet as a tool.

## Requirements

- Windows, macOS, or Linux
- Python 3.13. Python 3.14 is not supported by the current CrewAI requirement.
- Git
- An API key that is authorized for Purdue GenAI Studio
- A SEC User-Agent string with your name and email address

The agent calls Purdue GenAI Studio with the OpenAI-compatible API. It reads the API key, model name, and SEC User-Agent from a local `.env` file.

## Fresh setup

Open PowerShell, Terminal, or a shell. Clone the repository and enter its folder:

```powershell
git clone https://github.com/anahane-24/Aditi_MSF.git
cd Aditi_MSF
```

Create a virtual environment with Python 3.13, then activate it. Use the command for your operating system:

```powershell
py -3.13 -m venv .venv
```

On Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

On macOS or Linux:

```bash
python3.13 -m venv .venv
source .venv/bin/activate
```

Install the packages:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Configure local settings

Create a file named `.env` in the repository root. Put these lines in it and replace each placeholder on your own computer:

```dotenv
API_KEY=paste-your-authorized-Purdue-GenAI-key-here
MODEL=qwen3-coder:latest
SEC_USER_AGENT=Your Name your.email@example.edu
PUBLIC_DEMO=true
```

Do not send `.env` to anyone or commit it. The repository `.gitignore` excludes `.env`. Never put a real key in a README, report, issue, pull request, or screenshot. You can check that Git ignores it with:

```bash
git check-ignore .env
```

The SEC User-Agent must identify the person or project and give a working contact email. Use your own details.

The public demo uses SEC filings and facts. It does not request or save market-price data. The worksheet marks any price-dependent decision as `review required` until an eligible price is supplied.

Confirm that your local Purdue GenAI Studio API key can see the configured model:

```bash
python check_model_access.py
```

The command prints the model ID and whether the API key can see it. It does not print the key. If the check fails, correct `API_KEY` or `MODEL` in your local `.env` file before you start the desk.

## Start the local page

From the repository root, with the virtual environment active, run:

```bash
python -m streamlit run desk_ui.py
```

Open the local URL printed by Streamlit. It is usually `http://localhost:8501`. Enter one ticker. You can also enter comma-separated peer tickers. Press **Run agent team**. The page shows progress and displays the verified report when the run finishes.

The command-line pipeline is also available:

```bash
python desk_pipeline.py TICKER --peers PEER1,PEER2
```

The command-line run does not replace a required page run. Use the page when the course asks for the page.

## Find a report

Each run writes a new, time-stamped folder under `data/`. The page shows the saved verified report path when the run succeeds. The final report is named `desk_final_report.md`. Run folders also contain source filings, facts, worksheet output, verifier marks, and hook marks.

Do not edit saved filing texts, facts, verifier marks, or hook marks to force a pass. Keep API keys, licensed exports, and generated `data/` run folders out of Git. The repository ignores `data/` because run folders can contain licensed or private outputs.

## Local LSEG use

Public demo mode is on by default. Keep it on for public runs. To use LSEG data on your own licensed account, set `PUBLIC_DEMO=false` in your private `.env` and configure `LSEG_APP_KEY` or `LSEG_CLOSES_FILE` locally. Keep the key and export outside Git. The main desk requirements and `requirements-lseg.txt` use conflicting `httpx` constraints. Do not install both requirement files into the same environment. Use a separate environment for the LSEG desktop reader.

## Ready check record

Use `Checkpoint3_Submission/Ready_Check_Record.md` to record the fresh-clone run. The runner must be a teammate who did not write this README. They must run the desk from a fresh clone on their own computer, choose a company, and record the actual command, date and time, whether they needed help, and the report path. Do not fill the record before that run happens.
