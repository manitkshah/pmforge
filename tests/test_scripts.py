"""Offline tests for the bundled scripts, the validator, packaging and the eval runner."""

from __future__ import annotations

import importlib.util
import json
import zipfile
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"


def load(path: Path):
    spec = importlib.util.spec_from_file_location(path.stem, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


rice = load(SKILLS / "roadmap-prioritization" / "scripts" / "rice.py")
sizing = load(SKILLS / "opportunity-sizing" / "scripts" / "sizing.py")
metrics = load(SKILLS / "metrics-review" / "scripts" / "metrics_review.py")
validate = load(ROOT / "scripts" / "validate.py")
package = load(ROOT / "scripts" / "package.py")
run_evals = load(ROOT / "scripts" / "run_evals.py")


def test_all_skills_validate():
    assert validate.main() == 0


def test_rice_respects_must_dos_dependencies_and_capacity():
    items = rice.load(str(SKILLS / "roadmap-prioritization" / "references" / "items-example.csv"))
    placed, _left, notes = rice.plan(items, capacity=20)
    names = [i["item"] for i in placed]
    assert names[0] == "SSO for enterprise accounts"  # must-do first despite a low score
    assert sum(i["effort"] for i in placed) <= 20
    assert "Billing dashboard for admins" not in names  # its dependency didn't fit
    assert any("waits on Usage-based billing" in n for n in notes)
    by_name = {i["item"]: i for i in items}
    assert round(by_name["Onboarding checklist"]["rice"], 1) == 1066.7


def test_sizing_layers_and_sensitivity(capsys):
    model = json.loads((SKILLS / "opportunity-sizing" / "references" / "model-example.json").read_text())
    res = sizing.compute(model["layers"])
    assert round(res["TAM"]["base"]) == 190000 * 2400
    assert round(res["SAM"]["base"]) == round(190000 * 2400 * 0.72 * 0.3)
    assert round(res["SOM"]["base"]) == 360 * 2400
    sizing.main(str(SKILLS / "opportunity-sizing" / "references" / "model-example.json"))
    out = capsys.readouterr().out
    assert "Sensitivity of SOM" in out and "| TAM: US dental practices" not in out  # zero-swing rows hidden


def test_metrics_review_finds_the_paid_drop(capsys):
    metrics.main([str(SKILLS / "metrics-review" / "evals" / "signups.csv"), "--segment-col", "channel"])
    out = capsys.readouterr().out
    assert "anomaly" in out
    paid_row = next(line for line in out.splitlines() if line.startswith("| paid |"))
    assert paid_row.endswith("84% |")


def test_package_builds_installable_zips(tmp_path):
    out = package.package(SKILLS / "metrics-review", tmp_path)
    names = zipfile.ZipFile(out).namelist()
    assert "metrics-review/SKILL.md" in names
    assert "metrics-review/scripts/metrics_review.py" in names
    assert not any("/evals/" in n for n in names)


class FakeMessages:
    def __init__(self):
        self.calls = []

    def create(self, **kw):
        self.calls.append(kw)
        if "extra_body" in kw:  # grader
            exps = [
                line[2:]
                for line in kw["messages"][0]["content"].split("<expectations>\n")[1].splitlines()
                if line.startswith("- ")
            ]
            results = [{"expectation": e, "passed": i % 2 == 0, "evidence": "..."} for i, e in enumerate(exps)]
            text = json.dumps({"results": results})
        else:
            text = "A drafted answer."
        return SimpleNamespace(content=[SimpleNamespace(type="text", text=text)])


def test_eval_runner_with_baseline():
    client = SimpleNamespace(messages=FakeMessages())
    report = run_evals.run(client, [SKILLS / "metrics-review"], "m", "g", baseline=True)
    rows = report["skills"]["metrics-review"]
    assert len(rows) == 3 and {"with_skill", "baseline"} <= set(rows[0])
    first_system = client.messages.calls[0]["system"]
    assert "metrics-review" in first_system and "review-template.md" in first_system
    assert "signups.csv" in client.messages.calls[0]["messages"][0]["content"]  # case files are attached
    md = run_evals.markdown(report)
    assert "Without skill" in md and "| **All** |" in md
