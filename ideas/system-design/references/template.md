# System design: doc skeleton

One file, `docs/architecture/system-design.md` by default. Stable IDs so specs, plans
and reviews can point at them. Diagrams are plain text in the doc (box-and-arrow or a
text diagram format such as Mermaid C4); notation never replaces the tables.

```markdown
# <System> — system design
Tier: LITE|FULL — <one-line reason>.  Brief: <path/link, version>.  Priorities: <path>.
Spike notes: <path | none run>.  Status: draft | approved <owner, date>.

## 1. Drivers
Ranked scenarios: Q-1 … (by ID from the priorities doc; new ones added here, thresholds blank).
Constraints: C-1 … (settled platform, team, budget, regulation — by ID).
Non-goals: N-1 … (by ID).
Assumptions: A-1 … `[assumption]` (each also listed under Decisions Needed if it could change the shape).

## 2. Context
Users, external systems, trust boundaries. One text diagram.

## 3. Modules
| ID | Module / deployable | Responsibility | Owner | Driver |
|---|---|---|---|---|

## 4. Data ownership
| Entity / store | One writer | Readers | Source of truth | Retention | Sensitivity | On failure |
|---|---|---|---|---|---|---|

## 5. Connectors
| From → to | Purpose | Sync/async | Data | Failure behaviour | Driver |
|---|---|---|---|---|---|

## 6. Critical flows (FULL)
Numbered steps per flow, each with its failure path.

## 7. Deployment, identity, observability
Where each module runs, how identity crosses boundaries, the health signal per module.

## 8. Decisions
D-1 <title> — status decided|proposed|needs owner; reversibility one-way|two-way.
Options: <simplest viable> / <alt> — why-not each, against Q-n ranking. Evidence: checked <date> | unverified.

## 9. Spikes (listed, not run)
S-1 question · time box · answer X changes D-n to … / answer Y keeps it.

## 10. Conformance rules (FULL)
R-1 "module A never imports module B's storage" — check type: gate | review.

## 11. Proposed brief changes
B-1 current text → proposed text → evidence (spike note / constraint).

## 12. Deferred
What the brief names as later (growth, other sites) and the trigger that brings it in.

## Decisions Needed
| # | Question | Default taken | Severity | Blocks |
|---|---|---|---|---|
```

Every addition outside the brief and the settled constraints (vendor, store, service,
environment, job, hidden platform service) gets a row in Decisions Needed.
