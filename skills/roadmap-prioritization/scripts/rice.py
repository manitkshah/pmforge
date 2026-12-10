#!/usr/bin/env python3
"""RICE scoring with must-dos, dependencies and a capacity cut. Standard library only.

    python rice.py items.csv --capacity 24

CSV columns: item, reach, impact, confidence, effort; optional must_do (yes/no) and depends_on
(an item name). Confidence may be 0.8 or 80 or 80%.
"""

from __future__ import annotations

import argparse
import csv
import sys


def num(s: str, name: str, item: str) -> float:
    try:
        return float(str(s).strip().rstrip("%"))
    except ValueError:
        sys.exit(f"{item}: {name} must be a number, got {s!r}")


def load(path: str) -> list[dict]:
    with open(path, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    items = []
    for r in rows:
        name = (r.get("item") or "").strip()
        if not name:
            continue
        conf = num(r.get("confidence", "0"), "confidence", name)
        conf = conf / 100 if conf > 1 else conf
        effort = num(r.get("effort", "0"), "effort", name)
        if effort <= 0:
            sys.exit(f"{name}: effort must be > 0")
        reach, impact = num(r.get("reach", "0"), "reach", name), num(r.get("impact", "0"), "impact", name)
        items.append(
            {
                "item": name,
                "reach": reach,
                "impact": impact,
                "confidence": min(conf, 1.0),
                "effort": effort,
                "rice": reach * impact * min(conf, 1.0) / effort,
                "must_do": (r.get("must_do") or "").strip().lower() in ("yes", "y", "true", "1"),
                "depends_on": (r.get("depends_on") or "").strip(),
            }
        )
    return items


def plan(items: list[dict], capacity: float | None) -> tuple[list[dict], list[dict], list[str]]:
    """Must-dos first, then by RICE; an item is placed only after its dependency."""
    order = sorted(items, key=lambda i: (not i["must_do"], -i["rice"]))
    names = {i["item"] for i in items}
    notes: list[str] = []
    placed: list[dict] = []
    left: list[dict] = []
    used = 0.0
    pending = list(order)
    progress = True
    while pending and progress:
        progress = False
        for it in list(pending):
            dep = it["depends_on"]
            if dep and dep in names and dep not in {p["item"] for p in placed}:
                if dep in {x["item"] for x in left}:
                    left.append(it)
                    pending.remove(it)
                    notes.append(f"{it['item']} waits on {dep}, which didn't fit.")
                    progress = True
                continue
            if dep and dep not in names:
                notes.append(f"{it['item']} depends on {dep!r}, which isn't in the list.")
            if capacity is None or used + it["effort"] <= capacity or it["must_do"]:
                if capacity is not None and used + it["effort"] > capacity:
                    notes.append(f"Must-do {it['item']} exceeds capacity; something else has to give.")
                placed.append(it)
                used += it["effort"]
            else:
                left.append(it)
            pending.remove(it)
            progress = True
    for it in pending:
        notes.append(f"{it['item']}: dependency cycle with {it['depends_on']}.")
        left.append(it)
    return placed, left, notes


def main(argv=None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("csv")
    ap.add_argument("--capacity", type=float, help="person-weeks available this period")
    a = ap.parse_args(argv)
    items = load(a.csv)
    placed, left, notes = plan(items, a.capacity)
    print("| Rank | Item | Reach | Impact | Conf. | Effort | RICE | Plan |")
    print("|---|---|---|---|---|---|---|---|")
    in_plan = {i["item"] for i in placed}
    for n, it in enumerate(sorted(items, key=lambda i: -i["rice"]), 1):
        tag = ("Now" if it["item"] in in_plan else "Next") if a.capacity is not None else ""
        if it["must_do"]:
            tag += " (must-do)"
        print(
            f"| {n} | {it['item']} | {it['reach']:,.0f} | {it['impact']:g} | {it['confidence']:.0%} | "
            f"{it['effort']:g} | {it['rice']:,.1f} | {tag.strip()} |"
        )
    if a.capacity is not None:
        used = sum(i["effort"] for i in placed)
        print(f"\nNow: {len(placed)} items, {used:g} of {a.capacity:g} person-weeks.")
        if a.capacity - used > 0 and left:
            print(f"- {a.capacity - used:g} person-weeks unplaced: split a Next item, or keep it as slack.")
    low_conf = [i["item"] for i in items if i["confidence"] < 0.5]
    if low_conf:
        notes.append("Confidence below 50% (test before building): " + ", ".join(low_conf))
    for note in notes:
        print(f"- {note}")


if __name__ == "__main__":
    main()
