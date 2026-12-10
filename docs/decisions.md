# Decision log

Significant product and design decisions, with the alternatives considered.

### D1. Agent skills, not a prompt library or an app

**Context.** PM prompts are everywhere, and most are templates with instructions to "be thorough".

**Decision.** Package each workflow as an agent skill: a short `SKILL.md` with the workflow and
quality bar, `references/` loaded on demand, and scripts where the work is arithmetic.

**Why.** A skill loads only when the request matches its description, so eleven of them don't crowd
the context. It carries its own templates and code, and runs in Claude Code, Claude apps and
Projects without hosting anything.

**Trade-off.** Tied to hosts that support skills. Project users get a manual path (paste the
instructions), which loses on-demand loading.

---

### D2. One repository for the whole pack

**Alternatives.** One repository per skill, which gives cleaner per-skill histories and separate
Claude Project connections.

**Decision.** One repository with a folder per skill.

**Why.** The skills hand off to each other (synthesis → PRD → pre-mortem → launch review), share
conventions, and install together as one plugin. One README and one star count also make the
work easier to find and evaluate.

---

### D3. Opinionated defaults

**Decision.** Every skill asks at most 3 questions, labels evidence, never invents numbers or
quotes, and review skills have an explicit negative verdict.

**Why.** These are the behaviors that separate a senior PM's output from a fluent first draft. A
pack without opinions adds little over the base model.

**Trade-off.** Some teams want different formats or more questions. The templates live in
`references/` so a fork can change them without touching the workflow.

---

### D4. Scripts for arithmetic

**Decision.** RICE scoring, layered market sizing and period-over-period metrics run in standard
library Python, with no dependencies.

**Why.** Compound multiplication, ranking under constraints and z-scores are where language models
make quiet errors, and these numbers end up in business cases. No dependencies means the scripts
run anywhere a skill can run code.

**Trade-off.** Where the host can't run code, the skill falls back to showing the arithmetic by hand.

---

### D5. Evals define each skill, and compare against the base model

**Decision.** Every skill has 2-3 eval cases built around the trap it exists to avoid, with
specific expectations. The runner answers each case with and without the skill and grades both
with a separate model.

**Why.** "The output looks good" isn't a claim anyone can check. "With the skill, the model calls
NO-GO on a launch with no rollback; without it, it doesn't" is. The baseline comparison measures
what the skill adds rather than what the model already does.

**Trade-off.** Model grading needs calibration against human grades before the numbers deserve
trust; that's on the v0.2 scope. Two or three cases per skill is a start, not coverage.
