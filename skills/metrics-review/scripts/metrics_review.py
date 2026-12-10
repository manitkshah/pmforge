#!/usr/bin/env python3
"""Period-over-period metrics review with anomaly flags and segment contributions.

Input: a CSV with one date column, numeric metric columns, and optionally one segment column.
Rows are summed per period (and per segment). Standard library only.

    python metrics_review.py data.csv --date-col date --period week --lookback 8
    python metrics_review.py data.csv --date-col date --segment-col channel --metrics signups,orders
"""

from __future__ import annotations

import argparse
import csv
import statistics
import sys
from collections import defaultdict
from datetime import date, datetime, timedelta

DATE_FORMATS = ("%Y-%m-%d", "%m/%d/%Y", "%d/%m/%Y", "%Y/%m/%d", "%Y-%m")


def parse_date(s: str) -> date:
    s = s.strip()
    for fmt in DATE_FORMATS:
        try:
            return datetime.strptime(s[:10] if fmt != "%Y-%m" else s[:7], fmt).date()
        except ValueError:
            continue
    raise ValueError(f"unrecognized date: {s!r}")


def period_key(d: date, period: str) -> date:
    if period == "day":
        return d
    if period == "week":  # weeks start on Monday
        return d - timedelta(days=d.weekday())
    return d.replace(day=1)


def to_number(s: str) -> float | None:
    s = (s or "").strip().replace(",", "").replace("$", "").replace("%", "")
    if s in ("", "-", "NA", "N/A", "null"):
        return None
    try:
        return float(s)
    except ValueError:
        return None


def load(path, date_col, segment_col, metrics, period):
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        cols = reader.fieldnames or []
        if date_col not in cols:
            sys.exit(f"date column {date_col!r} not found; columns: {', '.join(cols)}")
        rows = list(reader)
    if not metrics:
        skip = {date_col, segment_col}
        metrics = [c for c in cols if c not in skip and any(to_number(r.get(c, "")) is not None for r in rows)]
    totals: dict[str, dict[date, float]] = defaultdict(lambda: defaultdict(float))
    by_seg: dict[str, dict[date, dict[str, float]]] = defaultdict(lambda: defaultdict(lambda: defaultdict(float)))
    for r in rows:
        p = period_key(parse_date(r[date_col]), period)
        seg = r.get(segment_col, "") if segment_col else ""
        for m in metrics:
            v = to_number(r.get(m, ""))
            if v is None:
                continue
            totals[m][p] += v
            if segment_col:
                by_seg[m][p][seg] += v
    return metrics, totals, by_seg


def fmt(x: float) -> str:
    if abs(x) >= 1e6:
        return f"{x / 1e6:,.2f}M"
    if abs(x) >= 1e4:
        return f"{x / 1e3:,.1f}k"
    return f"{x:,.2f}".rstrip("0").rstrip(".") if x % 1 else f"{x:,.0f}"


def pct(new: float, old: float) -> str:
    return "n/a" if old == 0 else f"{(new - old) / abs(old):+.1%}"


def signal(z: float | None, n_hist: int) -> str:
    if z is None or n_hist < 4:
        return "too little history"
    if abs(z) >= 3:
        return "anomaly"
    if abs(z) >= 2:
        return "unusual"
    return "normal range"


def review(metrics, totals, by_seg, lookback):
    out = []
    for m in metrics:
        series = sorted(totals[m].items())
        if len(series) < 2:
            out.append(f"\n### {m}\nNot enough periods to compare.")
            continue
        (p_prev, v_prev), (p_last, v_last) = series[-2], series[-1]
        hist = [v for _, v in series[-1 - lookback : -1]]
        avg = statistics.mean(hist)
        sd = statistics.stdev(hist) if len(hist) > 1 else 0.0
        z = (v_last - avg) / sd if sd else None
        # Persistence: consecutive periods moving in the same direction.
        streak = 0
        direction = 0
        for (_, a), (_, b) in zip(reversed(series[:-1]), reversed(series[1:]), strict=True):
            d = (b > a) - (b < a)
            if d == 0 or (direction and d != direction):
                break
            direction = d
            streak += 1
        out.append(f"\n### {m}")
        out.append(f"| Latest | Value | Prior | Change | Trailing avg ({len(hist)}) | vs avg | z | Signal |")
        out.append("|---|---|---|---|---|---|---|---|")
        out.append(
            f"| {p_last} | {fmt(v_last)} | {fmt(v_prev)} | {pct(v_last, v_prev)} | {fmt(avg)} | "
            f"{pct(v_last, avg)} | {'n/a' if z is None else f'{z:+.1f}'} | {signal(z, len(hist))} |"
        )
        if streak >= 3:
            out.append(f"\nTrend: {'up' if direction > 0 else 'down'} {streak} periods in a row.")
        if by_seg.get(m):
            last, prev = by_seg[m].get(p_last, {}), by_seg[m].get(p_prev, {})
            delta = v_last - v_prev
            segs = sorted(set(last) | set(prev), key=lambda s: -abs(last.get(s, 0) - prev.get(s, 0)))
            out.append("\n| Segment | Prior | Latest | Change | Share of total change |")
            out.append("|---|---|---|---|---|")
            for s in segs[:10]:
                d = last.get(s, 0) - prev.get(s, 0)
                share = "n/a" if delta == 0 else f"{d / delta:.0%}"
                out.append(
                    f"| {s or '(blank)'} | {fmt(prev.get(s, 0))} | {fmt(last.get(s, 0))} | {d:+,.0f} | {share} |"
                )
    return "\n".join(out)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("csv")
    ap.add_argument("--date-col", default="date")
    ap.add_argument("--segment-col")
    ap.add_argument("--metrics", help="comma-separated metric columns (default: all numeric columns)")
    ap.add_argument("--period", choices=("day", "week", "month"), default="week")
    ap.add_argument("--lookback", type=int, default=8, help="trailing periods for the baseline")
    a = ap.parse_args(argv)
    metrics = [m.strip() for m in a.metrics.split(",")] if a.metrics else []
    metrics, totals, by_seg = load(a.csv, a.date_col, a.segment_col, metrics, a.period)
    print(f"# Metrics review input · by {a.period} · baseline = trailing {a.lookback} periods")
    print("Signal: |z| ≥ 3 anomaly, ≥ 2 unusual. Rates and ratios should be recomputed from their")
    print("numerators and denominators, not summed; pass counts here and derive rates in the review.")
    print(review(metrics, totals, by_seg, a.lookback))
    print(
        "\nNote: the latest period may be partial; check its end date before reading it as a drop.",
    )


if __name__ == "__main__":
    main()
