#!/usr/bin/env python3
"""Validates every skill in skills/: frontmatter, links, size and eval cases. Exits 1 on any error."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
MAX_LINES = 500


def frontmatter(text: str) -> dict[str, str]:
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return {}
    out = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            out[k.strip()] = v.strip()
    return out


def check_skill(d: Path) -> list[str]:
    errs: list[str] = []
    md = d / "SKILL.md"
    if not md.exists():
        return [f"{d.name}: missing SKILL.md"]
    text = md.read_text(encoding="utf-8")
    fm = frontmatter(text)
    name, desc = fm.get("name", ""), fm.get("description", "")
    if name != d.name:
        errs.append(f"{d.name}: frontmatter name {name!r} must match the folder name")
    if not NAME_RE.match(name) or len(name) > 64:
        errs.append(f"{d.name}: name must be lowercase words joined by hyphens, at most 64 characters")
    if not 50 <= len(desc) <= 1024:
        errs.append(f"{d.name}: description must be 50-1024 characters (is {len(desc)})")
    if "<" in desc or ">" in desc:
        errs.append(f"{d.name}: description must not contain angle brackets")
    if "use when" not in desc.lower():
        errs.append(f"{d.name}: description should say when to use the skill ('Use when ...')")
    if len(text.splitlines()) > MAX_LINES:
        errs.append(f"{d.name}: SKILL.md over {MAX_LINES} lines; move detail into references/")
    for link in re.findall(r"\]\(([^)#]+?)\)", text):
        if not link.startswith("http") and not (d / link).exists():
            errs.append(f"{d.name}: broken link {link}")
    for script in re.findall(r"python (scripts/\S+\.py)", text):
        if not (d / script).exists():
            errs.append(f"{d.name}: SKILL.md runs {script}, which doesn't exist")

    ev = d / "evals" / "evals.json"
    if not ev.exists():
        errs.append(f"{d.name}: missing evals/evals.json")
        return errs
    try:
        data = json.loads(ev.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        return [*errs, f"{d.name}: evals.json is not valid JSON ({e})"]
    cases = data.get("cases", [])
    if data.get("skill") != d.name:
        errs.append(f"{d.name}: evals.json 'skill' must be {d.name!r}")
    if len(cases) < 2:
        errs.append(f"{d.name}: needs at least 2 eval cases")
    ids = [c.get("id") for c in cases]
    if len(set(ids)) != len(ids):
        errs.append(f"{d.name}: duplicate eval case ids")
    for c in cases:
        if not c.get("prompt") or not c.get("expectations"):
            errs.append(f"{d.name}/{c.get('id')}: each case needs a prompt and expectations")
        for f in c.get("files", []):
            if not (d / f).exists():
                errs.append(f"{d.name}/{c.get('id')}: missing file {f}")
    return errs


def main() -> int:
    dirs = sorted(p for p in SKILLS.iterdir() if p.is_dir())
    errs = [e for d in dirs for e in check_skill(d)]
    for e in errs:
        print(f"ERROR {e}")
    print(f"{len(dirs)} skills checked, {len(errs)} error(s)")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
