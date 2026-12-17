---
name: feature-delivery
description: Use when the owner wants one feature or task delivered in a project that is already set up — "build this feature", "deliver X", "take this from intent to main", "let's do the next feature", "small fix, just get it in", lead session with parallel builders, multi-harness feature build, Claude Codex Cursor builders, intent to merged.
allowed-tools: Read, Glob, Grep, Bash, Agent, Skill, Write, Edit, AskUserQuestion
---

# Feature Delivery

Take one feature from the owner's intent to main: spec, design, lanes, builders,
integration. The owner works with this session, the **Lead**; intent comes down,
product calls go back up.

## Core principle

Judgment sits at the front and the end; the middle is wide, cheap and mechanical. The
Lead (strong model) works through spec, design and decomposition with the owner, so
every card leaves with no open product call. A script runs the builders. The integrator
(strong model) merges and reads the whole result. Nothing in between is decided by an
agent that a script or a fixed rule can decide.

This skill composes the others and does none of their work. Each stage's handoff block
is captured and routed; a stage that produced no block did not run.

| # | Stage | Skill | Model | Skipped on the small path |
|---|---|---|---|---|
| 1 | Feature spec: behaviour and edge cases, checked against the PRD | `feature-spec` | Lead | yes |
| 2 | Feature design: contracts and file map inside the existing architecture | `implementation-plan` (+ `architecture-critic` when it adds structure) | Lead | yes |
| 3 | Decomposition: one card per lane, contracts and batch committed | `task-decomposition` | Lead | no |
| 4 | Build: one builder per card, watched by a script | `build-spine` → builders run `build-and-verify` | profile, per card tier | no |
| 5 | Integration: serial merge, reviews, merged gate, QA, fast-forward | `integrate` (uses `code-review`, `runtime-qa`) | integrator | no |

The owner's work board, if the project has one, is handled with `task-card`: the
intent card's body stays the owner's words; spec, design and reports are linked docs.

## When to use

- One feature or task, in a project whose PRD, architecture and standards exist.
- The owner is reachable for product calls during the front stages.

## When NOT to use

- The project has no PRD, architecture or standards yet: run `project-setup` first.
- A backlog to grind unattended: `autonomous-build-loop`. It may call this flow per
  item later, but its ledger and stop rule are its own.
- A one-line change the Lead can make and gate in fewer steps than a card: do it, then
  run `code-review` and fast-forward.

## Hard rules

- **Never leave a decision to an agent that a script or a fixed rule can make.** The
  path (small or full), lane ordering, harness, model, machine, stuck handling and the
  merge decision are rules or scripts. Agents decide behaviour, design and review
  findings.
- **Read the project's PRD, architecture and standards; never rewrite them here.** A
  feature that needs them changed stops and goes to the owner.
- **Models come from the build profile.** Lead and integrator use the profile's
  strong roles; builders use the model the profile maps to each card's tier; lane
  reviewers use a harness other than the builder's. A missing entry stops and asks.
- **Model tier rule.** The session holds decisions. Judgment-heavy delegated work runs
  one tier below the session; mechanical work two tiers below, with a floor at the mid
  tier; never delegate upward. The bottom tier never builds against slow or flaky
  suites and never writes a root-cause diagnosis.
- **No card is dispatched with an open product call.** Each call goes to the owner, one
  at a time, with a recommended default.
- **Settled decisions travel forward and are never re-litigated downstream.** A
  downstream stage that finds a settled decision genuinely broken says so and re-locks
  with the user (or, unattended, records a `Decisions Needed` item); it never silently
  adapts.
- **Over-production is a defect.** Triage before producing. A stage whose artifact
  would restate the previous stage's artifact at lower fidelity is skipped and the skip
  recorded.
- **Main moves only through `integrate`.** No stage, builder or Lead pushes to main.

## Steps

1. **Read the ground.** The PRD, architecture, standards, the gate commands and the
   build profile (`build-spine`'s profile check). Fix the Lead and integrator models
   from the profile and note them in the run record.
2. **Pick the path by rule.** Small when every one holds: the intent names the change;
   no new or changed contract; no open behaviour question; three files or fewer
   expected. Otherwise full. Doubt means full. State the path and which test failed.
3. **Full path:** run `feature-spec` with the owner (it checks the spec against the
   PRD), then `implementation-plan` for the design. Run `architecture-critic` when the
   design's tier is FULL and it adds a seam or boundary.
4. **Decompose:** run `task-decomposition`. On the small path, if its card check
   demands a file map and signatures for any card, the task was not small: go back to
   step 3.
5. **Build:** start `build-spine` as a detached process and return to the owner. Do not
   watch lanes yourself. When it exits, route `PARKED` lanes to the owner and `READY`
   lanes on.
6. **Integrate:** run `integrate` on the ready lanes. Returned lanes go back through
   the spine with the blockers as the resume message. Waiting cards start in a new
   spine run from the integration commit.
7. **Close:** report what landed, with commits, gate evidence and the QA verdict;
   what is still open; every owner call made. Append tagged learnings. Emit the block.

## Handoff

```
DELIVERY: <feature slug>
PATH: full | small
SPEC: <link> | skipped: small
DESIGN: <path> | skipped: small
BATCH: <batch dir>@<sha>
MAIN: advanced <old>..<new> | held: <reason>
OWNER_CALLS: <n>
```

## How it relates to the loop skills

- **`multi-agent-build-loop`**: replaced for feature work. Its contracts-first lanes,
  worktree isolation, merge by reviewed commit and failure lessons live on in
  `task-decomposition`, `build-spine` and `integrate`; its model-run watchdog does not.
- **`autonomous-build-loop`**: stays, for unattended backlogs with no owner present. Its
  ledger, gates and stop rule are unchanged; it can route a FULL item through stages
  3 to 5 here instead of its own build phase.
- **`project-setup`**: comes before this. This flow assumes its outputs exist.

## Common mistakes

- **The Lead watching builders.** That is the failure the spine exists to remove.
- **Spec and design for a small task.** Over-production; the small path skips them.
- **Calling a task small to skip the design**, then dispatching parallel lanes that
  share a contract nobody wrote.
- **Letting a builder or the spine make a product call.** It parks and asks.
- **Advancing main on per-lane greens.** Only the merged-tree result counts.

## Gotchas

- The owner may answer product calls hours later. The batch waits; nothing is
  dispatched with a guess.
- Builders on other harnesses have no house skills installed. The builder prompt points
  at the build skill's file path so every harness reads the same method.
- One Lead session can also act as the integrator, or a fresh one can. A fresh one
  reviews what it did not write; the profile's `integrator` role decides.

## Reference files

None. Each composed skill carries its own.
