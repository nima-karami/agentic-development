# Lane card

One file per lane: `<batch-dir>/cards/<lane-id>.md`. The front matter is read by scripts
(the card check and the build spine), so keep its keys exact. The body is read by the
builder.

```markdown
---
id: api-events                 # lane id: lowercase, digits, hyphens
tier: hard|medium|easy         # difficulty; the build profile maps it to a model and harness
owns:                          # every path this lane may create or change; no other card lists them
  - src/server/events.ts
  - test/server/events.test.ts
touches: []                    # paths owned by another card that this lane also edits (forces after:)
after: []                      # lane ids that must merge before this lane starts
adds_contract: false           # true when this lane creates or changes a shared contract
signatures: docs/plans/x.md#t2 # file map + signatures: a design anchor, or "inline" (section below)
check: npx vitest run test/server/events.test.ts   # the named check for this lane
machine: any                   # optional pin: a machine name from the build profile
harness: any                   # optional pin: a harness name from the build profile
---

## Outcome
<one or two sentences, user-visible where possible>

## Acceptance
<checkable criteria; for a designed feature, the spec's criteria ids this lane covers>

## Scope
In: <...>  Out: <...>

## Must not change
<behaviour, files or contracts this lane leaves alone>

## Existing code to modify
<repo-relative paths with line numbers; name what exists rather than letting the builder add a parallel copy>

## Contracts
<each contract path, who produces it and who consumes it; "none">

## File map and signatures        <!-- only when signatures: inline -->
<create/modify lines and exact signatures>

## Open decisions
none   <!-- must be none before the batch is committed -->
```

Rules for the body:

- With a design, `Acceptance`, `Existing code` and `Contracts` are pointers to the
  design's task blocks. Do not copy them.
- Without a design (small path), write them in full but short.
- The gate command, the handoff block and the report format live in the brief, not on
  every card.
