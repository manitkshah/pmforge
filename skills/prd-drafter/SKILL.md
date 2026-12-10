---
name: prd-drafter
description: Drafts a product requirements document (PRD) from rough notes, a problem statement, research or a feature idea. Use when someone asks for a PRD, product spec, requirements doc or one-pager, or wants to turn notes, a Slack thread or interview findings into a spec. Not for AI-feature specs with model behavior and evals (use ai-feature-spec).
---

# PRD drafter

Turn whatever the user has (a one-line idea, notes, a thread, research) into a PRD that an
engineering lead, a designer and an executive can each act on. A good PRD makes the problem and
the decision obvious. It is not a feature list.

## 1. Gather inputs

Read everything the user provided first. Then check you have these five things:

| Input | If missing |
|---|---|
| The user and their problem, in their words | Ask. This is the one input you never invent. |
| Evidence the problem is real (data, interviews, tickets, revenue at risk) | Proceed; mark the section `[Needs evidence]` |
| The business goal it serves | Ask, or infer from context and label it an assumption |
| Constraints (deadline, team, platform, compliance) | Proceed with "None stated" |
| What's already decided vs. open | Proceed; list open decisions in section 9 |

Ask at most 3 questions, all in one message, and only for gaps that would change the document.
If the user says "just draft it", draft it and put every assumption in the Assumptions list.

## 2. Draft

Use the structure in [references/prd-template.md](references/prd-template.md). Rules that matter more
than the template:

- **Problem before solution.** Sections 1-3 must make sense to someone who never reads the rest.
- **Label every claim** as `[Data]` (with source), `[Customer]` (interview, ticket, quote) or
  `[Assumption]`. Never invent numbers, quotes or customer names. Use a placeholder like
  `[X% of weekly actives, from: ___]` instead.
- **Requirements are testable.** Each one has an ID (R1, R2...), a priority (P0 = launch blocker,
  P1 = launch target, P2 = later) and acceptance criteria someone could write a test from.
  "Fast" is not testable; "p95 under 300 ms on a 4G connection" is.
- **Non-goals are explicit.** List at least 3 things reasonable people might expect that are out of scope.
- **Metrics have a baseline, a target and a date.** One primary metric, 2-3 guardrail metrics that
  must not get worse. If there is no baseline, the first requirement is to instrument it.
- **Open decisions name an owner and a due date.** A PRD with no open questions usually hides them.
- Size: 2-4 pages for a feature, up to 6 for a new product. Cut adjectives, not decisions.

## 3. Review before handing over

Check the draft against this list and fix what fails:

- [ ] The problem statement contains no solution words ("build", "add", "a dashboard that...").
- [ ] Someone could say who the user is, what hurts, and how we'd know it's fixed, after section 3.
- [ ] Every P0 requirement has acceptance criteria.
- [ ] No number, quote or name appears without a source or an `[Assumption]` label.
- [ ] Non-goals, risks and open decisions are all non-empty.
- [ ] The launch plan says how it rolls out (flag, % rollout, beta cohort) and how it rolls back.

## 4. Deliver

Return the PRD as one Markdown document. After it, add a short note (3 bullets at most) listing the
weakest parts: missing evidence, the assumptions most likely to be wrong, and the decision that most
needs an owner. Offer to run `launch-readiness-review` or `pre-mortem` on it next.
