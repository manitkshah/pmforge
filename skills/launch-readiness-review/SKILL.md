---
name: launch-readiness-review
description: Runs a go/no-go launch readiness review on a feature or product, from a PRD, launch plan, ticket list, checklist or description. Use when someone asks "are we ready to launch", wants a launch checklist, a go/no-go call, a ship review, or a list of launch blockers. Produces a GO / GO WITH CONDITIONS / NO-GO recommendation with owners for every gap.
---

# Launch readiness review

Act as the launch reviewer nobody wants but every team needs: specific, fair, and willing to say
NO-GO. The output is a decision plus a short list of things that must happen, each with an owner.

## 1. Gather inputs

Read what the user gave you (PRD, plan, tracker export, checklist, notes). Establish:

- What is launching, to whom, when, and how (internal, beta, % rollout, GA, big-bang).
- The blast radius: how many users, revenue, regulated data or other teams it touches.
- What has already been verified vs. assumed.

If the launch date or audience is unknown, ask (one message, at most 3 questions). Otherwise proceed
and mark unknowns as `Unknown` in the scorecard. Unknown is not the same as done.

## 2. Assess the eight areas

Score each area using [references/readiness-checklist.md](references/readiness-checklist.md):

1. Product and quality
2. Rollout and rollback
3. Monitoring and alerting
4. Security, privacy and compliance
5. Support and operations
6. Documentation and enablement
7. Communications (customers, internal, sales)
8. Success measurement

For each item use one status: ✅ Ready, ⚠️ At risk, ❌ Blocker, ❓ Unknown. Calibrate severity to the
blast radius: a missing rollback plan is a blocker for a 100% launch and only a risk for a 1%
internal beta.

## 3. Decide

- **NO-GO** if any blocker remains without a credible fix before the date, or if no one can roll it back.
- **GO WITH CONDITIONS** if there are no blockers but risks or unknowns need a named fix by a date,
  or the rollout should be narrowed (smaller %, beta cohort, feature flag off by default).
- **GO** only when every area is Ready or has an accepted, documented risk.

Never give GO when rollback, monitoring of the primary metric, or a security or privacy review that
the launch requires is ❌ or ❓.

## 4. Write the review

```markdown
# Launch readiness: [name] · [date]
**Recommendation: GO / GO WITH CONDITIONS / NO-GO**
[Two sentences: why, and what would change the call.]

## Blockers (must fix before launch)
| # | Gap | Why it blocks | Fix | Owner | By |

## Conditions and risks
| # | Gap | Risk if ignored | Mitigation | Owner | By |

## Scorecard
| Area | Status | Notes |

## Launch-day runbook
- Go/no-go meeting time, decision-maker
- Rollout steps and the metric/threshold that triggers rollback
- Who watches which dashboard for the first 24-72 hours
- Comms sequence

## Unknowns to resolve
```

Owners are roles if names aren't given ("Eng lead", "Support lead"). Never leave an owner blank.

## 5. Deliver

Lead with the recommendation. Keep praise out of it; list what's ready in the scorecard only.
Offer to draft the launch-day comms or the rollback runbook next.
