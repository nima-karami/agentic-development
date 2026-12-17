---
name: task-decomposition
description: Use when one feature or task has to be split into parallel build lanes before any code is written — "split this into lanes", "decompose for parallel builders", "make the cards for the build", "one card per lane", "write the batch", "commit the contracts first", deciding which lanes run together and which wait, file ownership between lanes, lane cards, batch brief.
allowed-tools: Read, Glob, Grep, Bash, Write, Edit, AskUserQuestion
---

# Task Decomposition

Turn a settled feature (a spec and design, or a small clear intent) into a **batch**: a
brief, one card per lane, and the contracts, committed before any builder starts.

## Core principle

Parallel lanes are only as safe as their boundaries. Each lane owns a set of files no
other lane writes, and anything two lanes share is a committed contract, not something
one lane reads off another's half-written code. The rest is bookkeeping, and
bookkeeping is a script's job: **the card check is a fixed rule run by a script, never
a judgment call.**

This stage does not re-plan. When a design exists, its file map, parallel groups,
claims and interface blocks are the input: one lane per group, claims to one serial
lane, cards point at the design's task blocks instead of restating them. The new work
here is only what the design lacks: lane ownership, ordering, difficulty, the named
check per lane, and the batch commit.

## When to use

- A design (or a small intent) is settled and the next step is dispatching builders.
- Work will run in more than one lane, on any mix of harnesses or machines.

## When NOT to use

- Behaviour or contracts are still undecided. That is spec or design work.
- One lane: one card, no waves, no contracts step. Say so and emit the block with
  `LANES: 1`.
- Writing the human's intent card on a work board. Lane cards are build files in the
  batch, not board cards.

## Hard rules

- **Every path a lane may write is owned by exactly one card.** Shared entry files
  (root entry, route tables, barrels, registries, global styles, manifests, lockfiles,
  generated output) belong to one card, which runs after the others.
- **The card check decides ordering, not you.** Run `scripts/card_check.py` and obey
  its output. A card that touches files another card owns runs after it, not beside
  it. A card that adds a contract or touches 3+ files gets a file map and signatures
  first. When unsure, serialize.
- **Contracts are committed before any lane starts**, with their red compatibility
  tests, in the same commit as the batch. Lanes never change a contract; they ask in
  their report.
- **No card carries an open product decision.** Each one goes up to the owner as a
  question with a recommended default before the batch is committed. `OPEN:` must be
  `0` to hand off.
- **Settled decisions travel forward and are never re-litigated downstream.** A
  downstream stage that finds a settled decision genuinely broken says so and re-locks
  with the user (or, unattended, records a `Decisions Needed` item); it never silently
  adapts.
- **Over-production is a defect.** Triage before producing. A stage whose artifact
  would restate the previous stage's artifact at lower fidelity is skipped and the skip
  recorded.
- **Script over manual.** When a routine is mechanical and will repeat — the same shape
  of tool call more than a handful of times, or the same setup/teardown twice — write a
  script that takes arguments and run it instead. Durable scripts go in the project's
  scripts directory; one-offs go to the OS temp dir. Agents default to doing everything
  by hand; that costs tokens and wall-clock.

## Steps

1. **Read the inputs in full.** The spec and design if they exist, the project's
   architecture and standards docs, the gate commands from the repo. No design means
   the small path: you write each card's owned paths yourself, from a tree search.
2. **Draw the lanes.** With a design: one lane per parallel group, one serial lane per
   claim set. Without: split by file ownership, never by layer or by "frontend /
   backend" alone. Fewer, fuller lanes beat many thin ones; a lane is one builder
   session's work.
3. **Write one card per lane** from `references/lane-card.md`: front matter the
   scripts read, a body that points at the design rather than repeating it.
4. **Run the card check:** `python3 scripts/card_check.py <batch-dir>`. Fix every
   violation it prints by changing the cards (add `after:`, add the file map and
   signatures, merge two lanes, give a path one owner), never by editing the rule.
   Re-run until it exits 0. Its waves are the build order.
5. **Write the contracts** the cards name: types, interfaces, schemas, error shapes,
   and a red compatibility test for each, at their real paths in the tree.
6. **Ask the owner** every product call left on any card, one at a time, each with a
   recommended default. Record the answers on the cards.
7. **Write the brief** from `references/batch-brief.md` and **commit the batch**:
   brief, cards and contracts in one commit. Read back the commit with
   `git show --stat` and confirm every contract path is in it.
8. **Hand off** with the block below, last thing written.

## Handoff

```
DECOMP: <batch dir>@<commit sha>
LANES: <n>
WAVES: <n>                       # from the card check; lanes in one wave run together
SERIAL: <lane ids that wait on another lane, or none>
CONTRACTS: <paths committed with the batch, or none>
PLANNED: <lane ids that needed a file map + signatures, or none>
OPEN: <n>                        # product calls still open; must be 0 to dispatch
```

## The card check (what the script enforces)

| Condition | Result |
|---|---|
| A path in two cards' `owns` (exact, prefix or glob overlap) | violation: one owner per path |
| A card `touches` a path another card owns, without `after:` that card | violation: add `after:` |
| A card `touches` a path nobody owns and it is not a contract | violation: give it an owner |
| `adds_contract: true` or owns + touches ≥ 3 paths, without `signatures:` | violation: add a file map and signatures |
| A directory or glob in `owns` that overlaps another card's paths | treated as overlap: serialize |
| A cycle in `after:` | violation: merge the lanes or break the cycle |

## Common mistakes

- **Parallel lanes that share a file.** "They only append to it" is the classic case:
  parallel lanes each appending to one stylesheet broke a test and lost a closing brace
  twice in hand-resolved conflicts.
- **Splitting by layer.** A UI lane and an API lane that both edit the shared types
  file are one lane, or two with a contract between them.
- **Cards that restate the design.** Point at the design's task block. A card the size
  of the design is over-production.
- **A lane brief that says "stop if X is missing"** for something every lane needs
  (a string table, a config key). Give each lane its own namespaced block up front.
- **Exported contract types with no consumer in the same lane.** A dead-code gate
  fails every intermediate merge. Put a contract with its first consumer.
- **Deciding "these are independent" by reading names.** The script decides from the
  owned paths.

## Gotchas

- Repo-wide guard tests often run only in the full suite. A lane's named check must
  include the guard tests its change could trip.
- A small task can still need two lanes; the small path skips spec and design, not the
  card check.
- The commit is the batch. Builders read cards at that commit, not from the working
  tree.

## Reference files

- `references/lane-card.md`: card front matter and body.
- `references/batch-brief.md`: the batch brief and folder layout.
- `scripts/card_check.py`: the card check. Needs Python 3 with PyYAML.
