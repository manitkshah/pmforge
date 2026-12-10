#!/usr/bin/env python3
"""Builds dist/<skill>.skill zip files (SKILL.md plus references/ and scripts/; evals are left out).

python scripts/package.py            # every skill
python scripts/package.py prd-drafter metrics-review
"""

from __future__ import annotations

import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP_DIRS = {"evals", "__pycache__"}


def package(skill: Path, dist: Path) -> Path:
    dist.mkdir(exist_ok=True)
    out = dist / f"{skill.name}.skill"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(skill.rglob("*")):
            rel = f.relative_to(skill)
            if f.is_dir() or SKIP_DIRS & set(rel.parts) or f.suffix == ".pyc":
                continue
            z.write(f, Path(skill.name) / rel)
    return out


def main(names: list[str]) -> None:
    skills = sorted(p for p in (ROOT / "skills").iterdir() if (p / "SKILL.md").exists())
    if names:
        skills = [s for s in skills if s.name in names]
    for s in skills:
        print(package(s, ROOT / "dist").relative_to(ROOT))


if __name__ == "__main__":
    main(sys.argv[1:])
