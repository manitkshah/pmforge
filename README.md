# pmforge

**Agent skills for product managers.** Eleven Claude skills that turn the recurring, high-stakes
parts of PM work into repeatable workflows: a PRD from rough notes, a go/no-go launch call, interview
synthesis you can trace back to quotes, and a metrics review that separates signal from noise.

[![CI](https://github.com/manitkshah/pmforge/actions/workflows/ci.yml/badge.svg)](https://github.com/manitkshah/pmforge/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

Each skill encodes the judgment a senior PM applies, not just a template: what to ask before
starting, which claims need evidence, when to say NO-GO, and what "done" looks like. Every skill
ships with eval cases that define what good output is.

## The skills

| Skill | Use it to | Ends with |
|---|---|---|
| **Core** | | |
| [prd-drafter](skills/prd-drafter/SKILL.md) | Turn notes, threads or research into a PRD | Testable requirements, metrics with baselines, open decisions with owners |
| [launch-readiness-review](skills/launch-readiness-review/SKILL.md) | Decide if a launch is ready | GO / GO WITH CONDITIONS / NO-GO, blockers with owners, launch-day runbook |
| [interview-synthesizer](skills/interview-synthesizer/SKILL.md) | Synthesize customer interviews | Insights rated by strength, each backed by quotes; single signals kept apart |
| [metrics-review](skills/metrics-review/SKILL.md) | Write a weekly or monthly metrics review | What moved, whether it's real, why, and what we'll do · includes an anomaly script |
| **Strategy** | | |
| [competitive-teardown](skills/competitive-teardown/SKILL.md) | Analyze competitors or a category | Where we win and lose, sourced pricing, recommendations, battlecards |
| [opportunity-sizing](skills/opportunity-sizing/SKILL.md) | Size a market or opportunity | TAM/SAM/SOM ranges, sensitivity, cheapest tests · includes a sizing calculator |
| [roadmap-prioritization](skills/roadmap-prioritization/SKILL.md) | Prioritize a backlog into a plan | RICE ranking fitted to capacity, explicit overrides, what's not being done · includes a RICE script |
| **AI product** | | |
| [ai-feature-spec](skills/ai-feature-spec/SKILL.md) | Spec an AI or agent feature | Behavior examples, failure modes, eval plan with launch thresholds, cost budget |
| [agent-readiness-review](skills/agent-readiness-review/SKILL.md) | Review an AI agent before launch | SHIP / SHIP WITH CONDITIONS / DON'T SHIP, risk surface, red-team cases |
| **Leadership comms** | | |
| [exec-update](skills/exec-update/SKILL.md) | Write status updates, decision memos, escalations | Bottom line first, honest status, a specific ask |
| [pre-mortem](skills/pre-mortem/SKILL.md) | Stress-test a plan before committing | Ranked failure causes with early-warning signals, and a stakeholder FAQ |

The skills hand off to each other: interview synthesis feeds a PRD, a PRD feeds a pre-mortem and a
launch review, and an AI spec feeds the agent readiness review.

## Install

**Claude Code** (as a plugin):

```text
/plugin marketplace add manitkshah/pmforge
/plugin install pmforge@pmforge
```

Or copy any folder from `skills/` into `~/.claude/skills/` (all projects) or `.claude/skills/` (one repo).

**Claude apps**: download a `.skill` file from the latest CI run's artifacts (or build them with
`python scripts/package.py`) and upload it in Claude's skill settings, where your plan allows custom skills.

**A Claude Project**: create a project per workflow, paste the skill's `SKILL.md` into the
project instructions, and add its `references/` files to the project knowledge.

Then just ask: "Draft a PRD from these notes", "Are we ready to launch?", "Synthesize these
interviews". Claude loads the right skill from its description.

## How the skills are designed

- **Evidence is labeled.** Claims are marked as data, customer evidence or assumption. Skills never
  invent numbers, quotes or customer names; they leave a placeholder instead.
- **They say no.** Review skills have an explicit negative outcome (NO-GO, DON'T SHIP) and rules
  for when it applies, calibrated to blast radius and stakes.
- **Ask little, then proceed.** At most 3 questions in one message, only for gaps that change the
  output; everything else is a stated assumption.
- **Deterministic where possible.** Arithmetic-heavy steps (RICE, sizing, period-over-period
  analysis) run in small standard-library Python scripts instead of being estimated by the model.
- **Short core, detail on demand.** `SKILL.md` holds the workflow and the quality bar; templates
  and checklists live in `references/` and load only when needed.

## Evals

Each skill has `evals/evals.json`: realistic prompts plus the expectations a good answer must meet,
including the traps (a launch with no rollback, a single loud interviewee, a metric move that's
just noise, an agent that reads untrusted email and can send replies).

```bash
pip install anthropic
python scripts/run_evals.py --baseline    # runs every case with and without the skill, then grades
```

The runner grades each expectation with a separate model and writes `evals/results/<date>.md`,
showing pass rates with the skill vs. without it. Results will be published here after the
first run.

## Repository layout

```text
skills/<name>/
  SKILL.md          workflow, rules, quality bar (frontmatter: name, description)
  references/       templates and checklists, loaded on demand
  scripts/          deterministic helpers (standard library only)
  evals/evals.json  test prompts and expectations
scripts/
  validate.py       checks frontmatter, links, size and eval cases (runs in CI)
  package.py        builds dist/<name>.skill
  run_evals.py      runs and grades the evals against Claude
.claude-plugin/     Claude Code plugin and marketplace manifests
```

## Contributing

Improvements to a skill should come with an eval case that fails before the change and passes
after it. Run `python scripts/validate.py && pytest` before opening a PR.

## Roadmap

- Publish eval results, with and without skills
- Experiment design / A/B test readout skill
- Customer-facing release notes and changelog skill
- Pricing and packaging review skill

## Author

Built by [Manit Shah](https://github.com/manitkshah), Principal Product Manager working on AI,
agentic products and cloud platforms. Also see [VentureForge](https://github.com/manitkshah/ventureforge),
an open-source AI agent that vets business ideas.

## License

[MIT](LICENSE)
