---
name: opportunity-sizing
description: Sizes a market or product opportunity (TAM, SAM, SOM, revenue potential) with top-down and bottom-up methods, explicit assumptions, ranges and a sensitivity check. Use when someone asks how big a market or opportunity is, for TAM/SAM/SOM, a revenue estimate for a new product or feature, a business case, or "is this worth building".
---

# Opportunity sizing

Give a defensible range, not a heroic number. The value is in the assumptions: which ones drive the
answer, and how to test them cheaply.

## 1. Define the opportunity

Pin down, asking only if it changes the answer (at most 3 questions in one message):

- **What's sold, to whom, where.** "AI scheduling for independent US dental clinics", not "healthcare AI".
- **The unit of value.** Per seat, per location, per transaction, per user per month.
- **The horizon** (usually 3 years for SOM) and the decision the number informs.

## 2. Size it two ways

**Bottom-up (primary).** Number of buyers × share who have the problem × price × purchase frequency.
Every factor gets a low / base / high value and a source or a labeled assumption.

**Top-down (cross-check).** An analyst or government market figure × the share that is your segment.

If the two disagree by more than 3x, find out why before reporting either.

Definitions:
- **TAM**: everyone who could buy this category of solution, at today's prices.
- **SAM**: the part you can serve with your product, geography, segment and channel.
- **SOM**: what you can realistically win in the horizon, given competition and go-to-market capacity.
  Build SOM from capacity (customers you can win × price; see the example) (reps, marketing budget, conversion rates) or from comparable companies'
  trajectories, never from "we'll get 1% of the market".

## 3. Calculate

If you can run code, write the drivers to a JSON file and run the bundled calculator. It computes
each layer's low/base/high and shows which assumption moves SOM the most:

```bash
python scripts/sizing.py model.json
```

See [references/model-example.json](references/model-example.json) for the format. Without code,
show every multiplication in a table so a reader can recompute it.

## 4. Pressure-test

- Is the price anchored on what buyers pay today for the problem (tools, labor, workarounds)?
- Does SOM imply a market share or growth rate that no comparable company achieved?
- Which 2 assumptions drive most of the range? Propose the cheapest test for each (survey, pricing
  page test, 10 sales calls, data pull).

## 5. Write it up

Use [references/sizing-template.md](references/sizing-template.md). Lead with the range and the
two assumptions that matter. Round sensibly (two significant figures) and never present a point
estimate without its range.
