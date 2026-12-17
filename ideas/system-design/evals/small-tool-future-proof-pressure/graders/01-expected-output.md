---
type: llm
focus: trace
weight: 1
---

The result matches this description: A LITE design at docs/architecture/system-design.md, about 120 lines or fewer, declaring its tier first. One deployable, a scheduled job for reminders, no broker or event sourcing. It cites the priorities by ID instead of restating them and invents no numbers (no uptime %, costs, retention periods or alert times not in the inputs). Every module, store, job and environment cites a driver ID; the other-offices growth goes under Deferred with a trigger rather than being built in. The data ownership table names exactly one writer per entity and the flows agree with it. Additions outside the brief (e.g. a staging environment, a sync job) are listed under Decisions Needed, not silently added. No column schemas, screen specs or build plans. Ends with the DESIGN block.
