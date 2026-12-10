# Agent readiness checklist

★ = blocker for any external launch.

## 1. Evaluation evidence
- ★ A test set exists that reflects real inputs, including hard and adversarial cases
- ★ Results meet thresholds that were set before testing, at the stated stakes
- Model-based graders are calibrated against human judgment
- Results are broken down by segment (language, input length, customer type)
- A regression gate re-runs the set on every prompt, model, retrieval or tool change

## 2. Tool permissions and action safety
- ★ Each tool has the least privilege needed (scoped tokens, read-only where possible)
- ★ Consequential actions (send, pay, delete, change access, contact people) need confirmation, a
  hard limit, or can be undone
- Tool inputs are validated by code, not only by the model
- Rate limits and spend caps on tools
- The agent can't grant itself new permissions or change its own instructions

## 3. Prompt injection and untrusted content
- ★ Untrusted content (user files, web pages, emails, tickets, tool outputs) is treated as data
- ★ No path from untrusted content to a consequential action without a human or a hard limit
- Red-team tests include indirect injection (instructions hidden in documents or pages)
- Outputs that render links, images or code are sanitized (no data exfiltration through URLs)

## 4. Data access, privacy and tenancy
- ★ Retrieval and tools enforce the user's own permissions; no cross-user or cross-tenant data
- Personal and sensitive data minimized in prompts and logs
- Provider data terms reviewed (retention, training use, region)
- Users are told when they're interacting with AI where required

## 5. Human oversight and recovery
- Users can see what the agent did and why (actions log, sources)
- Easy correction, undo and escalation to a human
- Feedback captured and routed into the test set

## 6. Observability and incident response
- Traces of prompts, tool calls and outputs (with privacy controls) for debugging
- Live quality sampling and alerts on error, refusal and escalation rates
- An incident runbook that covers harmful output and wrong actions

## 7. Cost, latency and reliability
- Cost per task and per user measured against budget, with alerts
- p95 latency within target; streaming or progress shown for long tasks
- Timeouts, retries and a fallback when the model provider is down or rate-limited
- Loop limits on agent steps and tokens

## 8. Rollout and kill switch
- ★ A kill switch turns the agent off (or to read-only) within minutes
- Staged rollout (internal → small cohort → wider) with the quality metric watched at each step
- Rollback criteria written down
