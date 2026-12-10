#!/usr/bin/env python3
"""Layered market sizing (TAM → SAM → SOM) with low/base/high ranges and a sensitivity check.

Each layer multiplies its factors, starting from an earlier layer if it names one in "from".
The sensitivity table moves one factor at a time to its low and high, holding the rest at base,
and reports the effect on the last layer. Standard library only.

    python sizing.py model.json
"""

from __future__ import annotations

import json
import sys


def human(x: float) -> str:
    a = abs(x)
    for div, suffix in ((1e9, "B"), (1e6, "M"), (1e3, "k")):
        if a >= div:
            return f"{x / div:,.3g}{suffix}"
    return f"{x:,.3g}"


def compute(layers: list[dict], override: tuple[int, int, str] | None = None) -> dict[str, dict[str, float]]:
    """Values per layer for low/base/high; ``override`` = (layer index, factor index, scenario)."""
    out: dict[str, dict[str, float]] = {}
    for li, layer in enumerate(layers):
        out[layer["name"]] = {}
        for scen in ("low", "base", "high"):
            v = out[layer["from"]][scen] if layer.get("from") else 1.0
            for fi, f in enumerate(layer["factors"]):
                use = scen
                if override is not None:
                    use = override[2] if (li, fi) == override[:2] else "base"
                v *= float(f[use])
            out[layer["name"]][scen] = v
    return out


def main(path: str) -> None:
    with open(path, encoding="utf-8") as f:
        model = json.load(f)
    layers = model["layers"]
    names = [layer["name"] for layer in layers]
    for layer in layers:
        if layer.get("from") and layer["from"] not in names[: names.index(layer["name"])]:
            sys.exit(f"layer {layer['name']} starts from unknown or later layer {layer['from']!r}")
        for f in layer["factors"]:
            if not float(f["low"]) <= float(f["base"]) <= float(f["high"]):
                sys.exit(f"{layer['name']} / {f['label']}: need low <= base <= high")
    res = compute(layers)
    last = names[-1]
    unit = model.get("unit", "")

    print(f"# {model.get('name', 'Sizing')} ({unit})\n")
    print("| Layer | Factor | Low | Base | High | Source |\n|---|---|---|---|---|---|")
    for layer in layers:
        if layer.get("from"):
            print(f"| {layer['name']} | starts from {layer['from']} | | | | |")
        for f in layer["factors"]:
            print(
                f"| {layer['name']} | {f['label']} | {human(float(f['low']))} | {human(float(f['base']))} | "
                f"{human(float(f['high']))} | {f.get('source', '')} |"
            )
    print("\n| Layer | Low | Base | High |\n|---|---|---|---|")
    for n in names:
        print(f"| {n} | {human(res[n]['low'])} | {human(res[n]['base'])} | {human(res[n]['high'])} |")
    if len(names) >= 2:
        prev, share = names[-2], res[last]["base"] / res[names[-2]]["base"] if res[names[-2]]["base"] else 0
        print(f"\nBase {last} is {share:.1%} of base {prev}. Check that comparable companies reached that share.")
    print("\nLow and high multiply every factor's low or high together, so they are wide bounds, not likely outcomes.")

    rows = []
    for li, layer in enumerate(layers):
        if names.index(last) < li:
            continue
        for fi, f in enumerate(layer["factors"]):
            lo = compute(layers, (li, fi, "low"))[last]["base"]
            hi = compute(layers, (li, fi, "high"))[last]["base"]
            rows.append((hi - lo, f"{layer['name']}: {f['label']}", lo, hi))
    rows.sort(reverse=True)
    print(f"\n## Sensitivity of {last} (one factor at a time; base {human(res[last]['base'])})\n")
    print("| Assumption | At its low | At its high | Swing |\n|---|---|---|---|")
    for swing, label, lo, hi in rows:
        if swing == 0:
            continue  # the factor doesn't feed the last layer
        print(f"| {label} | {human(lo)} | {human(hi)} | {human(swing)} |")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
