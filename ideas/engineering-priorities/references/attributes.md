# Omission sweep

Use as a checklist of things not to forget, never as a list to optimise. The
international quality model (ISO/IEC 25010) is the long version; this short list is a
synthesis, not taken from any one source. For each line decide: ranked priority,
guardrail, non-goal or not applicable.

| Attribute | Question for the owner |
|---|---|
| Performance | Which flow, on what device and network, must respond within what time? |
| Capacity / scale | Peak users or requests, burst shape, data growth over a year? |
| Security | What assets matter, who is untrusted, what is exposed, what auth model? |
| Privacy | Which personal data classes, where may it live, what may never be logged? |
| Reliability / availability | What happens when a dependency fails; how much downtime or data loss is acceptable? |
| Accessibility | Is there a user-facing interface; is there a legal or institutional standard? |
| Operability / observability | Who runs it and gets paged; how will they know the scenarios hold? |
| Cost | Monthly run-cost ceiling; is operating and upgrade effort counted? |
| Maintainability | What is likely to change; who maintains it, with what skills? |
| Deployability | Release model: server, installed app with old versions in the wild, app store? |
| Portability / exit | Must it move off its platform or vendor one day? |

Published external baselines (for example the web vitals thresholds at the 75th
percentile: largest paint ≤ 2.5 s, interaction ≤ 200 ms, layout shift ≤ 0.1, as
published by the browser vendor and checked 2025-05) may be proposed only with their
source and date, and only where the owner has not set a number.
