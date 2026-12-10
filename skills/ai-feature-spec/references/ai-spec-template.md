# AI feature spec template

```markdown
# [Feature name]: AI feature spec

| Author | Status | Last updated | Model(s) | Stakes |
|---|---|---|---|---|
| | Draft | | | Low · Medium · High · Regulated |

## 1. Problem and user
Who, the job, what they do today, why AI (vs. rules or UI).

## 2. Success metrics
| Type | Metric | Baseline | Target |
|---|---|---|---|
| User outcome | e.g. time to complete task | | |
| Quality | e.g. answers graded correct on the test set | | ≥ ... |
| Adoption | e.g. weekly users who accept a suggestion | | |
| Guardrail | e.g. escalations, complaints, harmful outputs | | ≤ ... |

## 3. Behavior
### Examples
| # | Input | Expected behavior | Why |
|---|---|---|---|
| 1 | | | |
| 9 | (should refuse / hand off) | | |

### Output format, tone, length
### Must never
- ...

## 4. Context, data and tools
| Context source | What | Freshness | Size | Access control |
|---|---|---|---|---|

| Tool / action | What it changes | Confirmation needed? | Undo |
|---|---|---|---|

## 5. User experience
Entry points, how AI output is shown (labeled as AI, with sources/confidence), editing, feedback,
fallback when the model fails or is slow.

## 6. Failure modes and mitigations
| Failure mode | Likelihood | Impact | Detection | Mitigation |
|---|---|---|---|---|
| Unsupported claim | | | | |
| Prompt injection via retrieved content | | | | |
| Data leak across users/tenants | | | | |
| Wrong action taken | | | | |
| Bias across user groups | | | | |
| Over-refusal | | | | |
| Provider outage / rate limit | | | | |

## 7. Evaluation plan
Test set, graders, thresholds, regression gate (see eval-plan.md).

## 8. Cost and latency budget
| Item | Estimate |
|---|---|
| Input / output tokens per request | |
| Requests per active user per day | |
| Cost per active user per month | |
| p50 / p95 latency target | |
| Cost levers | |

## 9. Privacy, security and compliance
Data sent to model providers, retention, training opt-out, PII handling, audit logging.

## 10. Rollout
Internal → cohort → GA, with the quality metric watched at each step and the rollback trigger.

## 11. Open questions and assumptions
```
