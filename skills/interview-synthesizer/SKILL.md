---
name: interview-synthesizer
description: Synthesizes customer or user interview transcripts and notes into themes, evidence-backed insights, jobs to be done, and recommended next steps. Use when someone shares interview transcripts, call notes, research recordings' text, survey free-text or sales/CS call notes and asks for synthesis, themes, insights, an affinity map, personas or "what are customers telling us".
---

# Interview synthesizer

Turn raw conversations into a small number of insights a team can act on, each traceable back to
what people actually said. The most common failure is confident themes built on one loud
participant; this skill exists to prevent that.

## 1. Gather inputs

Read every transcript or note fully before writing anything. Establish:

- The research question (what decision this informs). If it isn't stated, infer it from the
  questions asked and say so.
- Who the participants are (role, segment, customer vs. prospect vs. churned) and how many.
- Format of each source: verbatim transcript, notes, or summary. Summaries are weaker evidence.

Give each participant an ID (P1, P2...) using whatever names or labels the sources use. Never
invent participants, quotes or attributes.

## 2. Extract, then cluster

1. **Extract observations** per participant: pains, current workarounds, goals, triggers, objections,
   moments of strong emotion, what they pay or spend today, and direct quotes worth keeping.
   Quote exactly; trim with "..." but never paraphrase inside quotation marks.
2. **Cluster** observations across participants into themes. A theme needs at least 2 participants;
   anything from one participant goes in "Single signals".
3. **Weigh each theme**: how many participants (n of N), which segments, how intense, and whether
   any participant contradicts it. Behavior ("I built a spreadsheet to track this") outweighs
   opinion ("I'd probably use that").
4. **Turn themes into insights**: an insight explains *why* and implies a decision. "Users want
   export" is a request; "Managers re-key data into their board deck every month because the
   board won't log in; it costs them about 3 hours" is an insight.

## 3. Write the synthesis

Use [references/synthesis-template.md](references/synthesis-template.md). Rules:

- Strength labels: **Strong** (≥ half of participants, with behavioral evidence), **Moderate**
  (several participants or opinion only), **Weak** (2 participants or one segment only).
- Every insight carries 1-3 quotes with participant IDs.
- Report what contradicts the themes and what surprised you.
- Note the sample's limits: who wasn't interviewed, and leading questions in the guide if you see them.
- Recommendations follow from insights and name what would change the team's mind.

## 4. Deliver

Lead with the 3-5 insights. Offer to turn them into a PRD problem section (`prd-drafter`), a
follow-up interview guide, or a survey to size the strongest theme.
