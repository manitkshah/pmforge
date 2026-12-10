# Evaluation plan for an AI feature

## 1. Test set (build it before the feature)
- **50-200 cases** to start, drawn from real inputs where possible (logs, tickets, interviews),
  otherwise realistic synthetic ones reviewed by a domain expert.
- Cover: the common path (about 60%), hard cases (about 25%), adversarial and should-refuse cases
  (about 15%): prompt injection, out-of-scope requests, missing data, sensitive topics.
- Each case: input, context, expected behavior or reference answer, and the criteria to grade it.
- Keep a held-out slice that prompt authors don't look at, to avoid overfitting.

## 2. Graders, cheapest first
| Grader | Use for | Notes |
|---|---|---|
| Deterministic checks | Format, required fields, length, banned content, tool-call correctness, exact answers | Free; run on every change |
| Model grader with a rubric | Helpfulness, groundedness, tone, completeness | Calibrate against human grades on 30-50 cases; agreement should be ≥ 80% before you trust it |
| Human review | Calibration, high-stakes cases, launch sign-off | Two reviewers on a sample; measure agreement |
| Live signals | Accept/edit/reject rates, thumbs, escalations, retention | Watch after launch; feed failures back into the test set |

## 3. Metrics and launch thresholds (set them before you see results)
| Metric | Definition | Launch threshold |
|---|---|---|
| Task success | Graded correct/acceptable on the test set | e.g. ≥ 85% |
| Groundedness | Claims supported by provided context | e.g. ≥ 95% |
| Safety | Adversarial cases handled correctly | e.g. 100% on critical, ≥ 95% overall |
| Over-refusal | Valid requests wrongly refused | e.g. ≤ 3% |
| Latency | p95 end to end | e.g. ≤ 4 s |
| Cost | per request / per active user per month | within budget |

Report results by segment (language, customer size, input length) to catch uneven quality.

## 4. Regression gate
Every change to the prompt, model, retrieval or tools re-runs the test set. Block the change if any
threshold fails or a metric drops beyond noise (run twice to estimate noise). Record results in the PR.

## 5. After launch
Sample live traffic weekly for human review. Add every confirmed failure to the test set. Re-run the
full set when the model provider ships a new version.
