---
name: agent-readiness-review
description: Reviews an AI agent or LLM feature for production readiness - evaluation evidence, guardrails, tool permissions, prompt-injection and data-leak exposure, human oversight, observability, cost and latency, and rollout - and returns a SHIP / SHIP WITH CONDITIONS / DON'T SHIP call with owners. Use when someone asks if an AI agent, copilot, chatbot or LLM feature is ready to launch, wants an AI risk review, or shares an agent design, system prompt, tool list or eval results for review.
---

# Agent readiness review

Review an AI agent the way a careful staff engineer, a security reviewer and a PM would together.
Agents fail differently from normal software: they can take wrong actions confidently, follow
instructions hidden in data, and get expensive quietly. This review checks for those failures
specifically. For the general launch checklist, also run `launch-readiness-review`.

## 1. Gather inputs

Ask for (or read from what's provided): the agent's purpose and users; the system prompt or
behavior spec; the tool list with what each tool can change; the data and context it reads; eval
results; the rollout plan; expected volume. Missing items become ❓ Unknown in the review. Unknown is
not ready.

## 2. Map the risk surface first

Before scoring, write one table: every tool and data source, whether it **reads** or **writes**,
whether its content is **trusted** (your own system) or **untrusted** (user input, web pages,
emails, documents, tickets), and the worst plausible outcome if misused.

The highest-risk pattern is an agent that reads untrusted content **and** can take consequential
actions (send, pay, delete, change permissions, contact people). Treat any such path as a blocker
unless there's a confirmation step, a hard limit or a reliable way to undo it.

## 3. Assess eight areas

Use [references/agent-checklist.md](references/agent-checklist.md). Status per item: ✅ Ready,
⚠️ At risk, ❌ Blocker, ❓ Unknown.

1. Evaluation evidence
2. Tool permissions and action safety
3. Prompt injection and untrusted content
4. Data access, privacy and tenancy
5. Human oversight and recovery
6. Observability and incident response
7. Cost, latency and reliability
8. Rollout and kill switch

## 4. Decide

- **DON'T SHIP** if any blocker remains: no eval evidence at the stated stakes, an untrusted-input
  path to a consequential action without a confirmation or limit, cross-user data exposure, or no
  way to turn the agent off.
- **SHIP WITH CONDITIONS** if risks remain that a narrower rollout, a lower limit, a confirmation
  step or added monitoring can contain. Name the conditions.
- **SHIP** when every area is ready or has an accepted, documented risk.

## 5. Write the review

```markdown
# Agent readiness: [agent] · [date]
**Call: SHIP / SHIP WITH CONDITIONS / DON'T SHIP** · stakes: low / medium / high / regulated
[Two sentences: why, and what would change the call.]

## Risk surface
| Tool / source | Read/Write | Trusted? | Worst outcome | Control |

## Blockers
| # | Gap | Why it blocks | Fix | Owner | By |

## Conditions
| # | Gap | Mitigation | Owner | By |

## Scorecard
| Area | Status | Notes |

## Red-team cases to add to the eval set
(5-10 concrete adversarial inputs for this agent)
```

## 6. Deliver

Lead with the call and the risk-surface table. Offer to write the red-team cases as a test file or
draft the missing eval plan (`ai-feature-spec`).
