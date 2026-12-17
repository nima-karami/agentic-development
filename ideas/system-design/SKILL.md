---
name: system-design
description: Use when a new system or product needs its architecture written before features are built — "design the architecture", "high-level design", "system design for this PRD", "components and data ownership", "what are the modules and who owns what data", "architecture doc", a PRD that adds a new deployable, data store, external integration or trust boundary to an existing system.
allowed-tools: Read, Glob, Grep, Write, Edit, Agent, AskUserQuestion
---

# System Design

Turn an approved product brief and its ranked engineering priorities into one
right-sized architecture doc: components, boundaries, data ownership, decisions and
the options they rejected. Downstream stages build from it without re-deciding it.

## Core principle

A strong model already avoids the loud mistakes: it does not reach for microservices,
event sourcing or a broker on a small system, and it keeps a platform the owner
settled. Baseline runs failed in quieter ways:

1. **Invented numbers.** Uptime, scale, recovery targets and costs the brief never
   gave, stated as facts.
2. **Quality words, not scenarios.** "Reliable", "secure" as a target table nobody can
   test.
3. **Over-production.** Column schemas, screen specs, build plans and a 380-line doc for
   a 40-user tool.
4. **Additions nobody approved.** A sync job, a staging environment, a vendor, a
   changed requirement, added without the owner seeing them as additions.
5. **Data with two writers.** An ownership table that says "one owner" while two
   functions write the same record.

This skill exists to stop those five. It decides structure; it does not judge it.

## When to use

- A new product has an approved brief and no architecture.
- A brief adds a new deployable, data store, external integration or trust boundary to
  an existing system.

## When NOT to use

- **A written design needs judging.** That is an independent review by another agent;
  this skill never scores its own design.
- **One feature's behaviour, states or acceptance criteria.** That is a spec. This skill
  stops at modules, owners, interface shapes and cross-cutting rules.
- **File placement, in-module signatures, task order.** That is a plan.
- **The work fits the current architecture.** SKIP (below).

## Inputs

| Input | If missing |
|---|---|
| Product brief (problem, users, scope in/out, success criteria) | Stop and ask for it. |
| Ranked priorities: quality scenarios, constraints, non-goals | Write the drivers section in that form yourself, thresholds blank, marked `not confirmed`. |
| Spike notes (what the prototype taught) | Note "no spike run"; open risks become listed spikes. |
| The repo, if one exists (manifests, infra config, existing decision records) | Greenfield. The incumbent stack, when there is one, is a constraint. |

## Hard rules

- **Over-production is a defect.** Triage before producing. A stage whose artifact
  would restate the previous stage's artifact at lower fidelity is skipped and the
  skip recorded.
- **Stay at system level.** No column lists, schema DDL, screen specs, CLI command
  names, function signatures or week-by-week plans. Depth scales with risk, not with
  how much you know.
- **Never invent a threshold or an organisational fact.** A number the brief or the
  priorities did not give is a blank (`__ ms`, `__ %`) or an `[assumption]` listed
  under Decisions Needed. "Approximately", "e.g." and "check this" do not make an
  invented number safe.
- **Every quality attribute is a scenario.** Source, stimulus, environment, response,
  measure. A row with only an adjective is unfinished.
- **Every module, store, job, environment, vendor and feature cites the driver that
  forces it** (a brief item, a scenario or a constraint by ID). No driver → cut it or
  list it under Deferred. Default to the least distributed shape that meets the
  drivers.
- **Every addition outside the brief and the settled constraints goes to the owner.**
  A new vendor, store, service, environment or job, and any change to a brief
  requirement, is a Decisions Needed entry. Build nothing on it until approved.
- **One writer per stateful thing.** Each entity, file or queue names exactly one
  writing module, its source of truth, and what happens on failure. Check every flow
  against the table: a second module that writes the record is a defect, not a note.
- **Settled decisions travel forward and are never re-litigated downstream.** A
  downstream stage that finds a settled decision genuinely broken says so and
  re-locks with the user (or, unattended, records a `Decisions Needed` item); it
  never silently adapts.
- **Spikes are listed, not run.** An unknown that could change the architecture
  becomes a spike entry (question, time box, what each answer would change) and the
  decision it blocks stays `proposed`.
- **Say each thing once.** A risk or limitation appears in one place; other sections
  point to its ID.

## Triage (state the tier first, with a one-line reason)

| Tier | When | Produce |
|---|---|---|
| **SKIP** | No new deployable, store, integration or trust boundary, or a current design covers it | No doc. Cite the governing design and the constraints a spec must respect, in 2–4 lines. `DESIGN: inline`. |
| **LITE** | Small internal tool: one team, low blast radius, low data sensitivity | ≤ ~120 lines: drivers, context, modules, data ownership, trust boundary, deployment, inline decisions, Decisions Needed. One owner gate. |
| **FULL** | External users, money, personal or health data, stated service levels, or several teams | ≤ ~400 lines: LITE plus options for each significant decision, failure paths for critical flows, conformance rules, spikes. Two owner gates. |

Pick the smaller tier when unsure. A ten-user system holding credentials can still be
FULL. Line caps are caps, not targets.

## Steps

1. **Read inputs.** Brief, priorities, spike notes, repo. List what is settled
   (constraints, owner decisions) and what is missing.
2. **Triage.** Announce the tier.
3. **Drivers.** Copy the ranked scenarios, constraints and non-goals by ID; do not
   restate them. Add only scenarios the design needs and the priorities lack, with
   blank thresholds.
4. **Gate (a), FULL only: drivers and domain boundaries.** Show the owner the drivers
   and the proposed contexts before mapping technology. Unattended: record as
   Decisions Needed and continue.
5. **Shape.** Context and external systems; modules with responsibility, single owner,
   driver ID; data ownership table (entity → one writer, store, retention,
   sensitivity); connectors (purpose, sync or async, data, failure behaviour, driver
   ID); trust boundaries; deployment; health signals.
6. **Decisions.** Inline, as `D-n`. For a significant one (hard to reverse, or
   costly to get wrong): 2–3 options including the simplest viable one, compared
   against the ranked drivers, why-not for each, reversibility, status `decided`,
   `proposed` or `needs owner`. Technology claims carry "checked <date>" or
   "unverified".
7. **Feed back.** Write what the spike taught that changes the brief as proposed brief
   changes (`B-n`: current text → proposed text → evidence). Never edit the brief
   yourself.
8. **Self-check.** Run the checklist below against the draft. Fix, then cut anything
   over the line cap.
9. **Gate (b): significant decisions and additions.** Interactive: ask in one batch,
   each with a recommended default. Unattended: never ask; each becomes a Decisions
   Needed entry with the most conservative reversible default, tagged `high` or
   `normal`.
10. **Write and hand off.** Write `docs/architecture/system-design.md` (or the
    project's design location). End with the handoff block and one line saying an
    independent review comes next.

## Self-check

| Check | Fails when |
|---|---|
| Numbers | Any figure not traceable to the brief, the priorities or the owner |
| Scenarios | Any quality row without all five parts |
| Trace | Any module, store, job, environment, vendor or feature without a driver ID |
| Additions | Any item outside brief + constraints not listed under Decisions Needed |
| Writers | Any entity written by two modules across the flows |
| Level | Any column list, screen spec, signature or build plan |
| Repeats | Any risk or decision stated in full more than once |
| Size | Over the tier's line cap |

## Handoff

Emit once, as the last thing written:

```
DESIGN: <path | inline>
TIER: SKIP|LITE|FULL
MODULES: <n>                      # each with one owner and a driver ID
DECISIONS: <n> (open: <n>)        # open = proposed or needs owner
SPIKES: <n>                       # listed, not run
CONFORMANCE_RULES: <n>            # boundary rules the build gate should enforce
BRIEF_CHANGES: <n>                # proposed brief edits from what the spike taught
DECISIONS_NEEDED: none | <n> (highest: high|normal)
```

## Common mistakes

- **Hedged invention.** "~99.5%", "e.g. 200 sign-ups a minute", "a few dollars a month"
  are still invented. Leave the blank.
- **"Production-grade" or "future-proof" read as a driver.** They are not. Growth the
  brief names goes under Deferred with the trigger that would bring it in.
- **Vetting a vendor but not asking.** Giving a good reason for a new service is not
  approval. It goes to the owner.
- **Writing the workaround in.** A limitation in a settled platform is raised once as
  a decision with options. Its fix does not go into flows or messages before the
  owner picks.
- **Ownership by declaration.** The table says one writer; the flows show two. Walk the
  flows.
- **Restating the priorities doc** inside the design. Point to its IDs.

## Gotchas

- Infrastructure the platform hides (secret storage, logs, backups, CI, task queues)
  still counts as an addition if the brief and constraints did not name it.
- The design never edits the brief or the priorities. It proposes changes; the owner
  applies them.
- A design for an existing system records what is there (with file pointers) before
  proposing changes.

## Reference files

- `references/template.md` — doc skeleton with IDs and the data-ownership table.
