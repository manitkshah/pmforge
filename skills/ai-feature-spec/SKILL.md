---
name: ai-feature-spec
description: Writes a spec for an AI or LLM-powered feature or agent - the user problem, model behavior, inputs and context, tools, guardrails, failure modes, evaluation plan with test sets and launch thresholds, cost and latency budgets, and human oversight. Use when someone asks for a PRD or spec for an AI feature, copilot, chatbot, agent, RAG system, summarization or classification feature, or asks how to evaluate an AI feature before launch.
---

# AI feature spec

An AI feature is a product whose behavior is probabilistic. The spec has to define "good" precisely
enough to measure, say what happens when the model is wrong, and budget for cost and latency. If
the spec can't say how quality will be measured, it isn't ready.

## 1. Gather inputs

Start from the user's material. Establish (ask at most 3 questions in one message if missing):

- The user, the job, and what they do today without AI.
- Why AI: what a deterministic approach can't do. If a rule or a form would work, say so.
- The stakes of a wrong answer (annoying, costly, harmful, regulated). This sets every threshold.
- Data available: what the model can see, its freshness, and who is allowed to see it.

## 2. Write the spec

Use [references/ai-spec-template.md](references/ai-spec-template.md). The sections that make an AI
spec different from a normal PRD:

**Behavior spec.** Describe ideal behavior with 5-10 concrete input → expected output examples,
including at least 2 the model should refuse or hand off. Say what tone, length and format outputs
take, and what the feature must never do.

**Context and tools.** What goes into the prompt (user input, retrieved documents, account data,
history), where it comes from, and its size. For agents: each tool, what it can change, and which
actions need human confirmation.

**Failure modes.** For each, the likelihood, the impact, how we detect it and the mitigation:
hallucination or unsupported claims, wrong tool action, prompt injection from untrusted content,
sensitive data leaking across users, bias across user groups, over-refusal, stale data, outages and
rate limits. Mitigations are product design (citations, confirmations, undo, confidence display,
fallbacks), not just "better prompts".

**Evaluation plan.** Follow [references/eval-plan.md](references/eval-plan.md): a test set built
before building, graded with deterministic checks where possible and a calibrated model or human
grader elsewhere, with launch thresholds per metric and a regression gate for every prompt or
model change.

**Cost and latency budget.** Tokens per request, requests per user per day, cost per user per
month vs. what the feature earns, and p50/p95 latency targets. Note the levers (smaller model,
caching, shorter context, batching).

**Human oversight and feedback.** How users correct the AI, how corrections flow back into the
test set, and what's logged for review (with privacy limits).

## 3. Review before handing over

- [ ] "Good" is defined by examples and measurable metrics, not adjectives.
- [ ] Every high-impact failure mode has a product-level mitigation and a detection method.
- [ ] Launch thresholds exist for quality, safety, latency and cost.
- [ ] Actions that change data, spend money or contact people require confirmation or can be undone.
- [ ] The rollout starts small (internal, then a cohort) with monitoring of live quality.

## 4. Deliver

Return the spec. Then list the 3 riskiest assumptions and offer to draft the first 30 test cases
or run `agent-readiness-review` before launch.
