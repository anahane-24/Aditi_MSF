"""Build a source-backed correction without changing saved filings or facts."""

from __future__ import annotations

import json
import math
import re
from datetime import date
from pathlib import Path
from typing import Any

import desk_app


FACT_ORDER = (
    ("total_revenue", "Revenue"),
    ("operating_income", "Operating income"),
    ("net_income", "Net income"),
    ("diluted_eps", "Diluted EPS"),
    ("equity", "Stockholders' equity"),
    ("current_debt", "Current long-term debt"),
    ("long_term_debt", "Noncurrent long-term debt"),
    ("cash_from_operations", "Cash from operations"),
    ("capex", "Capital spending"),
    ("depreciation", "Depreciation"),
    ("diluted_shares", "Diluted shares"),
)

LABEL_HINTS = {
    "total_revenue": ("total revenue", "net sales"),
    "operating_income": ("operating income",),
    "net_income": ("net income",),
    "diluted_eps": ("diluted net income per share", "diluted earnings per share"),
    "equity": ("stockholders’ equity", "stockholders' equity", "total equity"),
    "current_debt": ("current portion",),
    "long_term_debt": ("long-term debt", "long term debt"),
    "cash_from_operations": ("net cash provided by operating activities",),
    "capex": (
        "purchases of property and equipment",
        "purchases related to property and equipment",
        "additions to property and equipment",
    ),
    "depreciation": ("depreciation of property and equipment", "depreciation"),
    "diluted_shares": ("number of shares used in per share computation", "diluted shares"),
}


def _prior_end(end: str) -> str:
    parsed = date.fromisoformat(end)
    return parsed.replace(year=parsed.year - 1).isoformat()


def _display_value(fact: dict[str, Any]) -> str:
    value = float(fact["val"])
    unit = str(fact.get("unit", ""))
    if unit == "USD/shares":
        return f"${value:,.2f} per share"
    if unit == "shares":
        # A rounded display in millions can differ materially from the XBRL
        # base-unit fact and fail exact verification. Keep share counts exact.
        return f"{value:,.0f} shares"
    millions = value / 1_000_000
    rounded = round(value)
    if math.isclose(value, rounded, rel_tol=0, abs_tol=1e-6):
        remainder = abs(rounded) % 1_000_000
        decimals = 0 if remainder == 0 else 3 if remainder % 1_000 == 0 else 6
    else:
        decimals = 6
    return f"${millions:,.{decimals}f} million"


def _number_tokens(fact: dict[str, Any]) -> tuple[str, ...]:
    value = float(fact["val"])
    if fact.get("unit") == "USD/shares":
        return (f"{value:,.2f}",)
    million = abs(value) / 1_000_000
    # SEC HTML text often renders balance-sheet tables in thousands while
    # companyfacts stores the same USD amount in base units.
    tokens = [f"{million:,.0f}", f"{int(abs(value) / 1_000):,}", f"{int(abs(value)):,}"]
    # Some 10-K notes disclose depreciation in rounded billions rather than
    # the exact USD value used by XBRL (for example, $8.7 billion).
    if fact.get("unit") == "USD":
        billion = abs(value) / 1_000_000_000
        rounded_billion = round(billion, 1)
        if math.isclose(billion, rounded_billion, rel_tol=0, abs_tol=0.05):
            tokens.append(f"{rounded_billion:.1f} billion")
    return tuple(tokens)


def _contains_number_token(line: str, token: str) -> bool:
    """Match a printed number without accepting a suffix of a larger number."""
    normalized_line = re.sub(r"\s+", " ", line).strip().lower()
    normalized_token = re.sub(r"\s+", " ", token).strip().lower()
    pattern = rf"(?<![\d.]){re.escape(normalized_token)}(?!\d)"
    return re.search(pattern, normalized_line) is not None


def find_fact_line(lines: list[str], concept: str, fact: dict[str, Any]) -> int:
    """Return the strongest saved 10-K line for one fact."""
    if fact.get("source_type") == "explicit filing text" and float(fact.get("val", 0)) == 0:
        saved_line = fact.get("source_line")
        if isinstance(saved_line, int) and 1 <= saved_line <= len(lines):
            if re.search(r"no outstanding borrowings under the Credit Facility", lines[saved_line - 1], re.I):
                return saved_line
        for index, line in enumerate(lines, 1):
            if re.search(r"no outstanding borrowings under the Credit Facility", line, re.I):
                return index
        raise ValueError(f"No filing line supports zero debt for {concept}")
    tokens = _number_tokens(fact)
    hints = LABEL_HINTS.get(concept, ())
    best: tuple[int, int] | None = None
    for index, line in enumerate(lines, 1):
        lower = line.lower()
        token_hits = sum(_contains_number_token(line, token) for token in tokens)
        if not token_hits:
            continue
        hint_hits = sum(hint in lower for hint in hints)
        score = hint_hits * 10 + token_hits
        if best is None or score > best[0]:
            best = (score, index)
    if best is None:
        raise ValueError(f"No saved 10-K line contains {concept} value {fact.get('val')}")
    return best[1]


def _fact_claim(
    concept: str,
    label: str,
    fact: dict[str, Any],
    filename: str,
    line: int,
    accession: str,
) -> str:
    period = str(fact["end"])
    return (
        f"{label}: {_display_value(fact)}; tag `{fact['tag']}`; period end {period}; "
        f"Form 10-K accession {accession}; {filename}, line {line}."
    )


def _ratio_claims(
    facts: dict[str, Any], filename: str, lines: dict[str, int], accession: str
) -> list[str]:
    revenue = float(facts["total_revenue"]["val"])
    prior_revenue = float(facts["total_revenue"]["prior_val"])
    operating = float(facts["operating_income"]["val"])
    income = float(facts["net_income"]["val"])
    equity = float(facts["equity"]["val"])
    prior_equity = float(facts["equity"]["prior_val"])
    current_debt = float(facts["current_debt"]["val"])
    long_debt = float(facts["long_term_debt"]["val"])
    cfo = float(facts["cash_from_operations"]["val"])
    capex = abs(float(facts["capex"]["val"]))
    period = facts["total_revenue"]["end"]
    growth = (revenue - prior_revenue) / prior_revenue
    margin = operating / revenue
    roe = income / ((equity + prior_equity) / 2)
    debt_equity = (current_debt + long_debt) / equity
    free_cash_flow = cfo - capex
    return [
        f"Revenue growth is current-year revenue minus prior-year revenue, divided by prior-year revenue: "
        f"({int(revenue)} - {int(prior_revenue)}) / {int(prior_revenue)} = {growth:.4%}. "
        f"Tag `{facts['total_revenue']['tag']}`; period end {period}; {filename}, line {lines['total_revenue']}; accession {accession}.",
        f"Operating margin is operating income divided by revenue: {int(operating)} / {int(revenue)} = {margin:.4%}. "
        f"Tags `{facts['operating_income']['tag']}` and `{facts['total_revenue']['tag']}`; period end {period}; {filename}, lines "
        f"{lines['operating_income']} and {lines['total_revenue']}; accession {accession}.",
        f"Return on average equity is net income divided by average beginning and ending equity: "
        f"{int(income)} / (({int(equity)} + {int(prior_equity)}) / 2) = {roe:.4%}. "
        f"Tags `{facts['net_income']['tag']}` and `{facts['equity']['tag']}`; period end {period}; {filename}, lines "
        f"{lines['net_income']} and {lines['equity']}; accession {accession}.",
        f"Debt to equity is current plus noncurrent long-term debt divided by ending equity: "
        f"({int(current_debt)} + {int(long_debt)}) / {int(equity)} = {debt_equity:.4%}. "
        f"Tags `{facts['current_debt']['tag']}`, `{facts['long_term_debt']['tag']}`, and `{facts['equity']['tag']}`; period end {period}; "
        f"{filename}, lines {lines['current_debt']}, {lines['long_term_debt']}, and {lines['equity']}; accession {accession}.",
        f"Free cash flow is cash from operations minus capital spending: {int(cfo)} - {int(capex)} = {int(free_cash_flow)}. "
        f"Tags `{facts['cash_from_operations']['tag']}` and `{facts['capex']['tag']}`; "
        f"period end {period}; {filename}, lines {lines['cash_from_operations']} and {lines['capex']}; accession {accession}.",
    ]


def build_source_report(run_dir: Path, ticker: str, peers: list[str]) -> str:
    """Build a minimal report whose claims can be recomputed from saved evidence."""
    facts = desk_app.read_json(run_dir / "facts.json")
    filings = desk_app.read_json(run_dir / "filings.json")
    metadata = desk_app.read_json(run_dir / "run_metadata.json")
    ten_k = run_dir / f"10-K_{filings['10-K']['date']}.txt"
    ten_k_lines = ten_k.read_text(encoding="utf-8", errors="replace").splitlines()
    fact_lines = {
        concept: find_fact_line(ten_k_lines, concept, facts[concept])
        for concept, _label in FACT_ORDER
    }
    accession = filings["10-K"]["accession"]
    quarterly_section: list[str] = []
    if ticker.upper() == "DOCU":
        release = filings.get("earnings_8k", {})
        release_filename = f"8-K_Ex99.1_{release.get('date')}.txt"
        release_path = run_dir / release_filename
        release_lines = release_path.read_text(encoding="utf-8", errors="replace").splitlines()
        quarter_line = next(
            (index for index, line in enumerate(release_lines, 1)
             if re.search(r"Revenue was \$[\d,.]+ million, a [\d.]+% year-over-year increase", line, re.I)),
            None,
        )
        iam_line = next(
            (index for index, line in enumerate(release_lines, 1)
             if re.search(r"(?:IAM|Intelligent Agreement Management).*represented [\d.]+% of our total", line, re.I)),
            None,
        )
        period_line = next(
            (index for index, line in enumerate(release_lines, 1)
             if re.search(r"third fiscal quarter ended", line, re.I)),
            None,
        )
        if not all((quarter_line, iam_line, period_line)):
            raise ValueError(f"Could not find the expected Q3 results in saved filing {release_filename}")
        period_text = re.sub(r"^[\s▪•]+", "", release_lines[period_line - 1]).strip()
        q3_revenue = float(facts["q3_revenue"]["val"]) / 1_000_000
        q3_growth = float(facts["q3_revenue_growth_pct"]["val"])
        q3_fx = float(facts["q3_fx_benefit_pct"]["val"])
        iam_arr = float(facts["iam_arr_share_pct"]["val"])
        prior_iam_arr = float(facts["iam_arr_share_pct"]["prior_val"])
        quarterly_section = [
            "## Q3 FY2027 earnings release",
            "",
            f"{period_text}; Form 8-K accession {release['accession']}; {release_filename}, line {period_line}.",
            f"Q3 total revenue was ${q3_revenue:,.1f} million; tag `{facts['q3_revenue']['tag']}`; "
            f"quarter ended 2026-10-31; Form 8-K accession {release['accession']}; {release_filename}, line {quarter_line}.",
            f"Revenue increased {q3_growth:.1f}% year over year; tag `{facts['q3_revenue_growth_pct']['tag']}`; "
            f"quarter ended 2026-10-31; Form 8-K accession {release['accession']}; {release_filename}, line {quarter_line}.",
            f"Foreign exchange provided an approximately {q3_fx:.1f}% benefit to revenue; tag `{facts['q3_fx_benefit_pct']['tag']}`; "
            f"quarter ended 2026-10-31; Form 8-K accession {release['accession']}; {release_filename}, line {quarter_line}.",
            f"IAM represented {iam_arr:.1f}% of total ARR as of October 31, 2026 (2026-10-31), compared with "
            f"{prior_iam_arr:.1f}% as of July 31, 2026 (2026-07-31); "
            f"tag `{facts['iam_arr_share_pct']['tag']}`; Form 8-K accession {release['accession']}; {release_filename}, line {iam_line}.",
            "",
        ]
    header = desk_app.filing_header(ticker, filings, peers, run_dir)
    claims = [
        _fact_claim(concept, label, facts[concept], ten_k.name, fact_lines[concept], accession)
        for concept, label in FACT_ORDER
    ]
    equity_claim = claims[4].replace("Stockholders' equity:", "Insight: Stockholders' equity was")
    revenue_insight = claims[0].replace("Revenue:", "Insight: Revenue was")
    debt_insight = claims[6].replace(
        "Noncurrent long-term debt:", "Insight: Noncurrent long-term debt was"
    )
    worksheet_result = json.loads((run_dir / "worksheet_calculations.json").read_text(encoding="utf-8"))
    decision = worksheet_result["quantitative_decision"]
    recommendation = str(decision["rating"])
    body = [
        header,
        f"Run time: {metadata.get('run_time', 'not recorded')}",
        "",
        "## Overview",
        "",
        "The original model report and its refusal remain saved as `report.md` and `team_hook_marks.json`. "
        "This correction contains only saved filing facts and printed calculations.",
        "",
        *quarterly_section,
        "## Market Positioning and Growth Outlook",
        "",
        "No unsupported qualitative claim is added in this correction.",
        "",
        equity_claim,
        "",
        "## Valuation Insights",
        "",
        *claims,
    ]
    body.extend([
        "",
        revenue_insight,
        "",
        "## Future Developments and Strategic Recommendations",
        "",
        "No unsupported forecast or catalyst is added in this correction.",
        "",
        "## Investment Recommendation",
        "",
        f"The deterministic worksheet screen returns **{recommendation}**. Its inputs, arithmetic, value cases, "
        "and price comparison remain visible in `worksheet_output.md` and `worksheet_calculations.json`.",
        "",
        "Screens to look at, not a recommendation.",
        "",
        debt_insight,
        "",
    ])
    return "\n".join(body)


def write_source_report(run_dir: Path, ticker: str, peers: list[str]) -> Path:
    target = run_dir / "source_corrected_report.md"
    target.write_text(build_source_report(run_dir, ticker, peers), encoding="utf-8")
    return target
