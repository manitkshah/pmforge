# Readiness checklist

Check every item. Items marked ★ are blockers at any launch beyond an internal beta.

## 1. Product and quality
- ★ All P0 requirements done and verified against acceptance criteria
- No open Sev-1/Sev-2 bugs in scope; known Sev-3s listed with workarounds
- Tested on supported platforms, browsers, locales and accessibility (WCAG AA for UI)
- Performance tested at expected peak (and 2x for public launches)
- Edge cases: empty states, errors, limits, slow networks, permissions

## 2. Rollout and rollback
- ★ Behind a feature flag or staged rollout, with stated % steps and hold times
- ★ Rollback tested, with an owner and a time-to-rollback estimate
- Data migrations reversible, or a documented one-way door with sign-off
- Kill-switch criteria written down (metric, threshold, window)
- Dependencies (other teams, vendors, API versions) confirmed ready on the date

## 3. Monitoring and alerting
- ★ Dashboard for the primary metric and guardrails, verified with live data
- Error rate, latency and saturation alerts with an on-call owner
- Logging sufficient to debug the new paths; no sensitive data in logs
- Baseline captured before launch so before/after is comparable

## 4. Security, privacy and compliance
- ★ Security review complete if new endpoints, auth, data stores or third parties are involved
- ★ Privacy review complete if personal data is newly collected, used or shared
- Data retention and deletion paths defined
- Regulatory needs checked (e.g. HIPAA, PCI, SOC 2 controls, GDPR/CCPA, accessibility law)
- Third-party and open-source licenses cleared

## 5. Support and operations
- Support team trained; macros/FAQ ready; escalation path known
- On-call schedule covers the first 72 hours
- Capacity and cost reviewed (infrastructure, model/API spend, vendor limits)
- Incident runbook updated

## 6. Documentation and enablement
- User-facing docs, release notes, in-product guidance
- Sales and customer success briefed; pricing and packaging settled
- Internal FAQ for likely questions

## 7. Communications
- Customer announcement plan (channels, timing, segments)
- Internal announcement; leadership informed of date and risks
- Plan for messaging a rollback if needed

## 8. Success measurement
- ★ Primary metric defined with baseline and target
- Guardrail metrics defined
- Experiment design if A/B (sample size, duration, decision rule)
- Review date set to decide keep / iterate / roll back
