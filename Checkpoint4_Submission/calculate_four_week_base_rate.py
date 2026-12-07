"""Reproduce the Checkpoint 4 historical four-week S&P 500 base rate.

Requires DuckDB. Reads the public point-in-time S&P 500 data release and
prints an aggregate result only; it does not save price data.
"""

from __future__ import annotations

import duckdb


PRICES_URL = "https://github.com/Johnbrick123/sp500-data/releases/download/data/prices.parquet"
MEMBERSHIP_URL = "https://github.com/Johnbrick123/sp500-data/releases/download/data/membership_intervals.parquet"
NO_TRADE_URL = "https://github.com/Johnbrick123/sp500-data/releases/download/data/no_trade_days.csv"
LOOKBACK_START = "2021-12-01"
DATA_CUTOFF = "2026-12-01"


def main() -> None:
    con = duckdb.connect()
    prices = f"read_parquet('{PRICES_URL}')"
    members = f"read_parquet('{MEMBERSHIP_URL}')"

    no_trade = f"read_csv_auto('{NO_TRADE_URL}')"
    result = con.execute(
        f"""
        WITH anchors AS (
            SELECT DISTINCT CAST(date AS DATE) AS anchor
            FROM {prices}
            WHERE ticker = 'SPY'
              AND date >= TIMESTAMP '{LOOKBACK_START}'
              AND date + INTERVAL 28 DAY <= TIMESTAMP '{DATA_CUTOFF}'
        ),
        member_windows AS (
            SELECT m.ticker, a.anchor
            FROM anchors a
            JOIN {members} m
              ON CAST(m.start AS DATE) <= a.anchor
             AND (m.end IS NULL OR CAST(m.end AS DATE) > a.anchor)
        ),
        valid_prices AS (
            SELECT p.ticker, CAST(p.date AS DATE) AS day, p.adj_close
            FROM {prices} p
            WHERE p.date >= TIMESTAMP '{LOOKBACK_START}' - INTERVAL 5 DAY
              AND p.date < TIMESTAMP '{DATA_CUTOFF}'
              AND p.adj_close IS NOT NULL
              AND NOT EXISTS (
                  SELECT 1 FROM {no_trade} n
                  WHERE n.ticker = p.ticker AND n.date = CAST(p.date AS DATE)
              )
        ),
        entries AS (
            SELECT m.ticker, m.anchor, p.day AS entry_day, p.adj_close AS entry_price
            FROM member_windows m
            ASOF LEFT JOIN valid_prices p
              ON m.ticker = p.ticker AND m.anchor >= p.day
        ),
        exits AS (
            SELECT e.*, p.day AS exit_day, p.adj_close AS exit_price
            FROM entries e
            ASOF LEFT JOIN valid_prices p
              ON e.ticker = p.ticker
             AND e.anchor + INTERVAL 28 DAY >= p.day
        ),
        eligible AS (
            SELECT *, exit_price / entry_price - 1.0 AS total_return
            FROM exits
            WHERE entry_price > 0 AND exit_price > 0
              AND entry_day >= anchor - INTERVAL 5 DAY
              AND exit_day >= anchor + INTERVAL 23 DAY
              AND exit_day > entry_day
        )
        SELECT
            count(*) AS eligible_stock_periods,
            count(DISTINCT anchor) AS four_week_periods,
            count(*) FILTER (WHERE total_return < 0) AS negative_periods,
            count(*) FILTER (WHERE total_return = 0) AS flat_periods,
            count(*) FILTER (WHERE total_return > 0) AS positive_periods,
            min(anchor) AS first_anchor,
            max(anchor) AS last_anchor,
            min(entry_day) AS first_entry,
            max(exit_day) AS last_exit,
            min(total_return) AS worst_return,
            max(total_return) AS best_return
        FROM eligible
        """
    ).fetchone()

    n, periods, negative, flat, positive, first_anchor, last_anchor, first_entry, last_exit, worst, best = result
    print(f"Historical window starts: {LOOKBACK_START}")
    print(f"Historical window cutoff: {DATA_CUTOFF}")
    print(f"Overlapping 28-calendar-day signal dates: {periods}")
    print(f"Eligible point-in-time S&P 500 stock-periods: {n}")
    print(f"Negative returns: {negative}")
    print(f"Flat returns: {flat}")
    print(f"Positive returns: {positive}")
    print(f"Negative-return base rate: {negative / n:.4%}")
    print(f"Signal-date range: {first_anchor} to {last_anchor}")
    print(f"Observed price-date range: {first_entry} to {last_exit}")
    print(f"Observed return range: {worst:.4%} to {best:.4%}")


if __name__ == "__main__":
    main()
