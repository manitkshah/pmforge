---
name: metrics-review
description: Reviews product or business metrics (a CSV, spreadsheet export, dashboard screenshot or pasted numbers) and writes a weekly or monthly metrics review that separates real movement from noise, explains drivers, and ends in decisions. Use when someone asks for a metrics review, WBR/MBR, KPI readout, "why did X drop", dashboard commentary, or anomaly analysis.
---

# Metrics review

Write the review a sharp analyst and a skeptical exec would both accept: what moved, whether it's
real, why, and what we'll do. Lead with the 2-3 things that matter, not a tour of every chart.

## 1. Gather inputs

- **The data.** A CSV or table is best. For a screenshot, transcribe the numbers you can read and
  say which you couldn't.
- **The period** being reviewed and what to compare against (prior period, same period last year,
  target, forecast).
- **The metric tree**, if any: which metric is the goal (north star) and which are inputs. If not
  given, propose one from the metrics present and label it an assumption.
- **Known events**: launches, pricing changes, outages, holidays, marketing pushes, tracking changes.
  Ask for these if the user hasn't given any; they explain most moves.

## 2. Compute; don't eyeball

If you have a CSV and can run code, run the bundled script:

```bash
python scripts/metrics_review.py data.csv --date-col date [--segment-col segment] [--period week|month] [--lookback 8]
```

It prints, per metric, the latest period vs. the prior one, the change vs. the trailing average, a
z-score against the trailing periods, and, with a segment column, how much each segment
contributed to the change. Without code, compute the same by hand for the top metrics and show
the arithmetic.

Then apply judgment:

- **Real or noise?** A move inside the normal range (|z| < 2, or within past week-to-week swings)
  is noise unless it's persistent for 3+ periods. Small denominators make percentages jumpy; show counts.
- **Mix shift before behavior.** If a rate moved, check whether the segment mix changed (more
  traffic from a low-converting channel) before concluding that users behave differently.
- **Instrumentation first.** A sudden step change with no product event is a tracking change until
  proven otherwise.
- **Follow the tree.** Explain a goal-metric move by the input metrics that moved with it.
- **Don't invent causes.** If the data can't explain a move, say so and propose the query or
  experiment that would.

## 3. Write the review

Use [references/review-template.md](references/review-template.md). The headline section is at most
5 bullets. Every claim cites a number. Separate "what happened" (data) from "why" (hypothesis,
with confidence) from "what we'll do" (decision or next step, with owner).

## 4. Deliver

Lead with the headline. Flag data-quality problems at the top if they change the reading. Offer to
draft the follow-up analysis queries or an experiment design for the biggest open question.
