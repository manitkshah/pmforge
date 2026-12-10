---
name: roadmap-prioritization
description: Prioritizes a backlog, feature list or set of initiatives into a ranked roadmap using RICE (or ICE / cost of delay when better suited), with explicit tradeoffs, capacity fit, and what's cut. Use when someone shares a list of features, requests, epics or bets and asks what to build first, for a prioritized roadmap, RICE scores, a now/next/later plan, or help saying no.
---

# Roadmap prioritization

A score is a conversation starter, not the answer. The output is a ranked plan that fits capacity,
names what we're *not* doing, and shows the judgment calls the scores can't make.

## 1. Gather inputs

- **The items**, each with a one-line description. Merge duplicates and split anything too vague
  to estimate ("improve onboarding").
- **The goal** they serve this period (one metric or outcome). Items that don't serve it go to a
  separate "other" list rather than being scored down silently.
- **Capacity**: people × weeks for the period. Without it you can rank but not plan.
- **Constraints**: commitments already made, dependencies, deadlines, compliance must-dos.

Ask for the goal and capacity if missing (one message). Estimate everything else and label it.

## 2. Score

Default to **RICE**: Reach × Impact × Confidence ÷ Effort.

| Factor | Scale |
|---|---|
| Reach | Users or accounts affected per quarter (a real number, from data where possible) |
| Impact | 3 massive · 2 high · 1 medium · 0.5 low · 0.25 minimal, on the stated goal |
| Confidence | 100% data-backed · 80% some evidence · 50% gut feel (never above 100%) |
| Effort | Person-weeks, whole team, including design and QA |

Use **cost of delay** instead when deadlines or revenue at risk dominate (contract renewals,
regulatory dates); use **ICE** for quick growth experiments.

If you can run code, put the items in a CSV and run the bundled script, which scores, ranks and
fits items into capacity:

```bash
python scripts/rice.py items.csv --capacity 24
```

CSV columns: `item,reach,impact,confidence,effort` plus optional `must_do` (yes/no) and `depends_on`.
See [references/items-example.csv](references/items-example.csv).

## 3. Apply judgment on top of the score

Scores miss things. Review the ranked list and adjust, writing down every override and why:

- **Must-dos** (security, compliance, committed deals) go first regardless of score.
- **Dependencies**: an item can't start before what it depends on.
- **Strategic bets**: one low-confidence, high-impact item may earn a slot as a deliberate bet
  with a time box and a kill criterion.
- **Confidence below 50%** usually means "run a cheap test first", not "build it".
- Watch for **effort sandbagging or reach inflation**; challenge numbers that look convenient.

## 4. Write the plan

```markdown
# Roadmap: [team] · [period]
**Goal:** ... · **Capacity:** N person-weeks

## Now (fits capacity)
| Rank | Item | RICE | Effort | Why now |
## Next
## Later
## Not doing (and why)
## Judgment calls
| Item | Score said | We decided | Because |
## Bets and tests
| Bet | Time box | Success signal | Kill criterion |
## Assumptions to check
```

## 5. Deliver

Lead with the Now list and the most contentious cut. Offer to draft the stakeholder message
explaining what's not being done (`exec-update`).
