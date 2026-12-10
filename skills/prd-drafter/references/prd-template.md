# PRD template

Copy this structure. Delete guidance lines (in italics) once a section is written.

```markdown
# [Feature / product name]

| | |
|---|---|
| Author | |
| Status | Draft · In review · Approved |
| Last updated | YYYY-MM-DD |
| Reviewers | Eng lead, Design, Data, Legal/Compliance (if relevant) |
| Target release | |

## 1. Summary
*Three sentences: who has the problem, what we will do, and what will be true when it works.*

## 2. Problem
*Who, what hurts, how often, what it costs them and us. No solution words.*

### Evidence
- [Data] ...
- [Customer] ...
- [Assumption] ...

## 3. Goals and success metrics
| Type | Metric | Baseline | Target | By |
|---|---|---|---|---|
| Primary | | | | |
| Guardrail | | | must not worsen | |
| Guardrail | | | must not worsen | |

## 4. Users and use cases
*Primary persona and the 3-5 jobs or scenarios in priority order. Include the user who is NOT the
target if confusion is likely.*

## 5. Solution overview
*The approach in a paragraph, the key flows, links to designs. Name the alternatives considered and
why they lost.*

| Option | Pros | Cons | Decision |
|---|---|---|---|

## 6. Requirements
| ID | Requirement | Priority | Acceptance criteria |
|---|---|---|---|
| R1 | | P0 | Given ..., when ..., then ... |

### Non-functional
*Performance, reliability, security and privacy, accessibility, localization, data retention.*

## 7. Non-goals
- ...

## 8. Risks and mitigations
| Risk | Likelihood | Impact | Mitigation | Owner |
|---|---|---|---|---|

## 9. Open decisions
| Decision | Options | Owner | Due |
|---|---|---|---|

## 10. Launch plan
*Rollout (flag, cohorts, %), rollback trigger and method, support and docs readiness, comms.*

## 11. Dependencies and timeline
*Teams, systems, vendors. Milestones with dates and owners.*

## 12. Assumptions
- ...

## Appendix
*Research links, data queries, glossary.*
```
