---
name: pre-mortem
description: Runs a pre-mortem on a plan, launch, PRD or strategy - imagines it has failed, works out the most likely reasons, ranks them, and turns them into mitigations, early-warning signals and a stakeholder FAQ with the hard questions answered. Use when someone asks for a pre-mortem, risk review, "what could go wrong", tough questions leadership or stakeholders will ask, an FAQ for a proposal, or wants to stress-test a plan before committing.
---

# Pre-mortem and stakeholder FAQ

Assume the plan failed, then explain why. Imagining a specific failure surfaces risks that
"what could go wrong?" misses, and it gives people permission to say what they're worried about.

## 1. Gather inputs

Read the plan (PRD, launch plan, strategy doc, or a description). Establish the goal and what
success looks like by when, the stakeholders (who approves, who's affected, who could block), and
the key assumptions. If success isn't defined, define a working version and label it.

## 2. Run the pre-mortem

1. **Set the scene**: "It's [date + horizon]. This failed. [Specific failure: missed the target by
   half / customers churned / we rolled it back]."
2. **Generate causes** across these lenses, aiming for 15-25 before filtering:
   customers and demand · competition · product and technology · execution and dependencies ·
   go-to-market · economics and pricing · people and organization · legal, security and compliance ·
   external events. Include at least two "we were wrong about the core assumption" causes and one
   "it worked too well" cause (capacity, cost, support load).
3. **Rank** each cause by likelihood (1-5) × impact (1-5). Keep the top 5-8; list the rest briefly.
4. **For each top cause**: the early-warning signal (a metric or event you'd see first, with a
   threshold), a mitigation (prevent it or reduce impact), a contingency (what we do if it happens),
   and an owner.
5. **Name the assumption** that, if wrong, sinks the plan, and the cheapest way to test it before
   committing.

## 3. Write the stakeholder FAQ

Write 8-12 questions the toughest stakeholders will actually ask: the CFO, the security lead, the
sales VP, the skeptical engineer, the customer. Answer each plainly in 2-4 sentences, including
"we don't know yet; here's how we'll find out by [date]" where true. Never dodge; an honest
unknown builds more trust than a confident guess.

## 4. Output

Use [references/premortem-template.md](references/premortem-template.md). Lead with the top 3
risks and the one assumption to test first.

## 5. Deliver

Keep the tone constructive: the goal is to make the plan stronger, not to kill it. If the
pre-mortem shows the plan shouldn't proceed as written, say so directly and propose the smallest
change that would make it viable.
