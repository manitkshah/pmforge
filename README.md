# pmforge

**Agent skills for product managers. Senior PM judgment, packaged so Claude applies it every time.**

[![CI](https://github.com/manitkshah/pmforge/actions/workflows/ci.yml/badge.svg)](https://github.com/manitkshah/pmforge/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
![Skills](https://img.shields.io/badge/skills-11-blue)

pmforge is eleven Claude skills for the recurring, high-stakes parts of product work: drafting a
PRD, making a launch go/no-go call, synthesizing interviews, reviewing metrics, sizing an
opportunity, prioritizing a roadmap, reviewing an AI agent before it ships, and telling leadership
the truth. Each skill encodes what a senior PM checks, not just a template, and each ships with
eval cases that define what a good answer is.

[![Watch the 2-minute demo](docs/media/demo-poster.jpg)](docs/media/pmforge-demo.mp4)

## At a glance

| | |
|---|---|
| **Problem** | AI assistants write PM documents that look finished but skip the judgment: invented numbers, untestable requirements, reviews that never say no. |
| **User** | Product managers and product leaders using Claude (primary). Founders, engineering managers and AI teams doing PM work (secondary). |
| **Solution** | 11 skills, each a workflow plus a quality bar, with templates loaded on demand and Python helpers for the arithmetic. |
| **Status** | v0.1. CI checks every skill's structure and links, tests the scripts, and builds installable packages. |
| **Evidence so far** | 26 eval cases with 103 graded expectations, built around the traps weak answers fall into. Results with and without the skills are [not yet published](#success-metrics-targets-vs-actuals). |
| **Demo** | [2-minute video](docs/media/pmforge-demo.mp4): the pack, how a skill works, a NO-GO launch call, the arithmetic scripts, an agent review and the evals |
| **Install** | Claude Code plugin, copy a folder, or upload a `.skill` file ([details](#install)). |

## The problem

PM work has a handful of documents and decisions that repeat every week and carry real stakes: a
PRD that sends a team in the wrong direction for a quarter, a launch that ships without a rollback,
a "trend" that was noise, an AI agent that can be tricked into sending email. General-purpose AI
makes these faster to produce, and that's the risk: fluent output hides missing judgment.

The failures are predictable:

| What goes wrong | Example |
|---|---|
| Invented evidence | A PRD cites "40% of users" that nobody measured |
| Nothing testable | "The page should be fast" as a requirement |
| Reviews that never say no | A launch checklist that's all green, with no rollback plan |
| One voice becomes a theme | A single enthusiastic interviewee drives the roadmap |
| Noise read as signal | A 2% weekly dip explained with a confident story |
| AI risk unexamined | An agent reads untrusted email and can send replies on its own |

| Persona | Need | What they do today |
|---|---|---|
| **Product manager** (primary) | Strong first drafts and honest reviews, fast | Personal templates, generic chat prompts |
| **Product leader** | Consistent quality across a team's docs and reviews | Review everything personally |
| **Founder / engineering manager doing PM work** | The checklist they don't know they're missing | Learn by getting it wrong |
| **AI product team** | Specs and launch reviews that cover evals, injection and cost | Adapt traditional PRD templates |

## Product principles

- **Evidence is labeled, never invented.** Claims are marked as data, customer evidence or
  assumption. Missing numbers get a placeholder, not a guess.
- **Reviews can say no.** Every review skill has an explicit negative outcome (NO-GO, DON'T SHIP)
  and rules for when it applies, scaled to blast radius and stakes.
- **Ask little, then proceed.** At most 3 questions in one message, only for gaps that change the
  output. Everything else becomes a stated assumption.
- **Code does the arithmetic.** RICE scores, market sizing and period-over-period analysis run in
  small Python scripts instead of being estimated by the model.
- **Short core, detail on demand.** Each `SKILL.md` holds the workflow and quality bar; templates
  and checklists load only when needed, which keeps the context window lean.
- **Every behavior is testable.** A skill change ships with an eval case that fails before it and
  passes after it.

## The skills

| Skill | Use it to | Ends with |
|---|---|---|
| **Core** | | |
| [prd-drafter](skills/prd-drafter/SKILL.md) | Turn notes, threads or research into a PRD | Testable requirements, metrics with baselines, open decisions with owners |
| [launch-readiness-review](skills/launch-readiness-review/SKILL.md) | Decide if a launch is ready | GO / GO WITH CONDITIONS / NO-GO, blockers with owners, launch-day runbook |
| [interview-synthesizer](skills/interview-synthesizer/SKILL.md) | Synthesize customer interviews | Insights rated by strength, each backed by quotes; single signals kept apart |
| [metrics-review](skills/metrics-review/SKILL.md) | Write a weekly or monthly metrics review | What moved, whether it's real, why, and what we'll do · anomaly script |
| **Strategy** | | |
| [competitive-teardown](skills/competitive-teardown/SKILL.md) | Analyze competitors or a category | Where we win and lose, sourced pricing, recommendations, battlecards |
| [opportunity-sizing](skills/opportunity-sizing/SKILL.md) | Size a market or opportunity | TAM/SAM/SOM ranges, sensitivity, cheapest tests · sizing calculator |
| [roadmap-prioritization](skills/roadmap-prioritization/SKILL.md) | Prioritize a backlog into a plan | RICE ranking fitted to capacity, explicit overrides, what's cut · RICE script |
| **AI product** | | |
| [ai-feature-spec](skills/ai-feature-spec/SKILL.md) | Spec an AI or agent feature | Behavior examples, failure modes, eval plan with launch thresholds, cost budget |
| [agent-readiness-review](skills/agent-readiness-review/SKILL.md) | Review an AI agent before launch | SHIP / SHIP WITH CONDITIONS / DON'T SHIP, risk surface, red-team cases |
| **Leadership comms** | | |
| [exec-update](skills/exec-update/SKILL.md) | Write status updates, decision memos, escalations | Bottom line first, honest status, a specific ask |
| [pre-mortem](skills/pre-mortem/SKILL.md) | Stress-test a plan before committing | Ranked failure causes with early-warning signals, and a stakeholder FAQ |

The skills hand off to each other: interview synthesis feeds a PRD, a PRD feeds a pre-mortem and a
launch review, and an AI spec feeds the agent readiness review.

## Scope

**Shipped in v0.1**
- 11 skills across core PM work, strategy, AI product and leadership comms
- Templates and checklists for each, loaded on demand
- Python helpers (standard library only): RICE with capacity and dependencies, layered market
  sizing with sensitivity, period-over-period metrics with anomaly flags and segment contributions
- 26 eval cases with 103 expectations, and a runner that grades answers with and without the skill
- A validator for frontmatter, links, size and eval cases; CI on Python 3.10-3.13; `.skill` packaging
- A Claude Code plugin and marketplace manifest

**v0.2: prove it, then widen it**

| Item | Why it's in | Done when |
|---|---|---|
| **Publish eval results**, with and without skills | The value claim is unmeasured | Pass rates per skill in this README; every skill change includes a before/after |
| **Calibrate the grader** against human grades | A model grading a model needs checking | ≥ 80% agreement with two human graders on 30 expectations |
| **Grow eval coverage** to 5 cases per skill | 2-3 cases per skill is thin | 55+ cases, each skill with at least one adversarial case |
| **Experiment readout skill** (A/B test design and analysis) | The most-requested gap in the metrics workflow | Skill, script for significance and sample size, evals |
| **Real-use feedback** from 5 PMs | Evals measure the rubric, not usefulness | 5 PMs use 3+ skills for 2 weeks; findings in [docs/decisions.md](docs/decisions.md) |

**Out of scope**
- Connectors to Jira, Linear, Amplitude or Google Drive. The skills work on whatever the user
  shares; connectors are the host's job.
- Company-specific templates. Fork and edit `references/` instead.
- Replacing PM judgment or sign-off. The skills draft and review; people decide.
- A hosted app or a paid version.

## Success metrics: targets vs. actuals

| Type | Metric | Target | Actual (v0.1) |
|---|---|---|---|
| **North star** | PMs who use a skill again within 2 weeks of first use | ≥ 60% of a 5-PM pilot | Not yet measured |
| Quality | Eval expectations met, with skill | ≥ 85% | Runner ready; first run pending |
| Quality | Uplift over the same model without the skill | ≥ +25 points | Runner ready; first run pending |
| Quality | Adversarial cases handled (NO-GO, DON'T SHIP, noise, single signal) | 100% | Runner ready; first run pending |
| Trust | Grader agreement with human graders | ≥ 80% | Not yet measured |
| Reach | Unique repo visitors and plugin installs, 90 days after going public | Tracked | Repo still private |
| Integrity | Skills passing structure, link and eval-case validation in CI | 11 of 11 | **11 of 11** ✅ |
| Integrity | Script tests passing | All | **6 of 6** ✅ |

Actuals are published even when they miss. The eval numbers above will replace "pending" after
the first run, whatever they say.

## Key decisions

More detail in [docs/decisions.md](docs/decisions.md).

- **Skills, not prompts or an app.** A skill loads only when relevant, carries its own templates and
  scripts, and works in Claude Code, Claude apps and Projects without a server.
- **One repo for the pack.** One install, one README, one place to contribute; skills reference
  each other, so they belong together.
- **Evals before polish.** Each skill's eval cases encode the trap it exists to avoid; the runner
  compares with and without the skill so the claim is "better than the base model", not "good".
- **Scripts for arithmetic.** Models get compound multiplication and ranking wrong often enough to
  matter in a business case; code doesn't.
- **Opinionated defaults** (3-question limit, evidence labels, explicit negative verdicts). Teams
  that disagree can fork; a pack with no opinions adds nothing to the base model.

## Install

**Claude Code** (as a plugin):

```text
/plugin marketplace add manitkshah/pmforge
/plugin install pmforge@pmforge
```

Or copy any folder from `skills/` into `~/.claude/skills/` (all projects) or `.claude/skills/` (one repo).

**Claude apps**: download the `.skill` files from the latest CI run's artifacts, or build them with
`python scripts/package.py`, and upload them in Claude's skill settings where your plan allows custom skills.

**A Claude Project**: paste a skill's `SKILL.md` into the project instructions and add its
`references/` files to the project knowledge.

Then ask in plain language: "Draft a PRD from these notes", "Are we ready to launch?",
"Synthesize these interviews". Claude picks the skill from its description.

## Evals

```bash
pip install anthropic
python scripts/run_evals.py --baseline              # every case, with and without the skill
python scripts/run_evals.py prd-drafter --baseline  # one skill
```

Each case is a realistic prompt plus the expectations a good answer must meet. A separate model
grades each expectation and quotes the evidence, and results go to `evals/results/<date>.md`. The
cases are built around traps: a launch with no rollback, one loud interviewee, a metric move that's
noise, a tracking change that looks like growth, an agent that reads untrusted email and can send replies.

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
docs/decisions.md   decision log
.claude-plugin/     Claude Code plugin and marketplace manifests
```

## Contributing

A change to a skill comes with an eval case that fails before it and passes after it. Run
`python scripts/validate.py && pytest` before opening a PR.

## Author

Built by [Manit Shah](https://github.com/manitkshah), Principal Product Manager working on AI,
agentic products and cloud platforms. Also see [VentureForge](https://github.com/manitkshah/ventureforge),
an open-source AI agent that vets business ideas.

## License

[MIT](LICENSE)
