---
name: integrate
description: Use when finished, gated lanes from a parallel build have to land on main — "merge the lanes", "integrate the batch", "land this", "review the merged tree", "fast-forward main", a lane is ready and the merged-tree gate has not run, choosing who reviews a lane, a red gate after a merge, whole-tree review after integration.
allowed-tools: Read, Glob, Grep, Bash, Agent, Skill, Write
---

# Integrate

Land ready lanes on main one at a time: merge on a temporary integration worktree, gate
the merged tree, review each lane with a different harness, review the whole tree,
QA it, and fast-forward main only when all of it is green.

## Core principle

Lanes that each pass can still break when combined, and the reviews that see the
combination find what per-lane reviews miss. In the field, whole-tree reviews after
integration found 9 server and 5 app blockers that every per-lane review had passed. So
integration is serial and slow by design, and it is the one stage where the strong
model reads the whole result.

Main moves only forward and only on green. Nothing is merged to main and then fixed;
nothing on main is reverted. A red result stays on the integration branch and goes back
to the lane that caused it.

## When to use

- One or more lanes are ready: handoff found and the quick gate green on a pinned
  commit.
- The merged tree of a batch has not yet been gated, reviewed and QA'd.

## When NOT to use

- A lane still building, or ready only on its own word: it needs its gate first.
- A one-lane change built in place on a branch: review and gate it, then fast-forward.
  The temporary worktree and per-lane merge loop are overhead there.

## Hard rules

- **Merge by the gated commit, one lane at a time.** The unit is the commit the lane
  reported and the gate passed, never the branch name; later commits on the branch are
  unreviewed and stay out.
- **The reviewer of a lane is a different harness from its builder.** It gets the
  pinned range, the card, the contracts, the design and the spec, never the builder's
  report.
- **The whole tree gets its own review and QA after the last merge**, by the strong
  model, against the spec. Per-lane approvals do not stand in for it.
- **Main fast-forwards only, only on green, and is never reverted.** Green means: the
  full gate on the merged tree with its exit code captured, every lane review APPROVE,
  the whole-tree review APPROVE, runtime QA pass for user-facing behaviour. Anything
  less holds main where it is.
- **A red merged tree goes back to the lane, not into an integration patch.** Fix
  what is mechanical in a conflict resolution, and review that resolution like a lane.
  Anything more is a lane rework with the evidence.
- **Gate integrity.** Never weaken, narrow, mock out, skip, or defer a gate to get
  green. Gates are development discipline, not production-only. A gamed gate is a
  failed task.
- **Done-claim gate.** No "done", "fixed", "passing", or "wired" without: the gate
  command run in this turn with its exit code captured directly (never through a pipe
  or pager); runtime proof for any user-facing behavior; the change list diffed against
  the plan. A report missing any of these bounces.
- **Concurrency hygiene.** Never run the full gate under concurrent subagent load.
  Never share temp or browser-profile directories across sessions. Never kill processes
  by image name. Verify a worktree's base commit before building on it. Never install
  dependencies in a directory you have not verified is the intended one.

## Steps

1. **Pin the inputs.** For each ready lane: its gated commit, builder harness, card.
   Record main's current commit as the base. Cut a temporary integration worktree on a
   new integration branch at that base, outside the repo, and read its head back.
2. **Review each lane in parallel** while nothing heavy runs: one independent review
   per lane by a harness other than its builder (the profile's reviewer, or the next
   one when the reviewer built the lane), on the range from the batch commit to the
   lane's gated commit. Any blocker returns the lane to its builder with the findings;
   it re-enters at step 1 with a new gated commit.
3. **Merge approved lanes serially** in wave order, each by its commit. After each
   merge: reinstall dependencies if the lane changed them, then the quick gate plus the
   lane's named check, exit codes captured. Red goes back to that lane; stop merging
   later lanes onto a red tree.
4. **Gate the merged tree in full** on an idle machine: no builders, no second gate.
   Diff the gate definitions against the batch commit; a narrowed or removed check is
   red however green the run is.
5. **Review the whole tree** with the strong model: the full range from the base to
   the integration head, against the spec and contracts. Look for what lanes cannot
   see: duplicated helpers across lanes, two shapes for one concept, a producer changed
   by one lane and its consumer by none, recovery paths no lane owned.
6. **Runtime QA** on the merged build for every user-facing acceptance criterion. Only
   observed results count; what was not driven is listed as not covered.
7. **Decide by rule.** All green: fast-forward main to the integration head and read
   main's commit back. Anything red: main stays put; each blocker goes to the lane that
   owns its file, or to the owner when no lane owns it.
8. **Clean up** only what this run created: lane worktrees and branches of merged
   lanes, the integration worktree. Then emit the block.

## Handoff

```
INTEGRATE: <integration branch>@<sha>
MERGED: <lane>@<sha>, ... | none
RETURNED: <lane>: <n> blockers, ... | none
MERGED_GATE: pass|fail <exit code> <command>
TREE_REVIEW: APPROVE|REVISE <n> blockers
TREE_QA: pass|fail|partial <report path> | n/a: <no user-facing change>
MAIN: advanced <old>..<new> | held: <reason>
```

## Who does what

| Step | Who | Why |
|---|---|---|
| Lane review | a harness that did not build the lane | the builder's blind spots are shared by its own reviewer |
| Merges, conflicts, the decision | the integrator, strong model | judgment on the combined result |
| Full gate | a script, exit code captured | no model in the authorization path |
| Whole-tree review | strong model, fresh context | sees cross-lane drift |
| Runtime QA | one executor driving the real build, serial | machine singletons, real observation |

## Common mistakes

- **Merging the branch, not the commit.** A builder that kept typing after its gate
  slips unreviewed code in.
- **Trusting the per-lane gates for the merged tree.** Each lane was green alone.
- **Fixing a red merge in place.** The fix is unreviewed code written by the one agent
  that most wants it green.
- **Reverting main.** Main never got a red commit, so there is nothing to revert. If it
  did, the rule was broken upstream; roll forward and record why.
- **Same harness reviewing its own lane.** It approves its own habits.
- **Running the full gate while builders still run.** Load fabricates failures that look
  exactly like real ones.

## Gotchas

- A lane that changed dependencies needs a clean install in the integration worktree
  before its gate, or the gate fails on missing modules.
- A conflict resolution in a shared stylesheet or barrel is the most common place for a
  lost brace. Re-run the lint and the related test after every hand resolution.
- Flaky tests: a test that passes only on retry is red. Re-running until green is
  gaming the gate.
- A fast-forward fails if main moved during integration. Re-base the integration branch
  on the new main, then gate and review the result again.

## Reference files

- `references/commands.md`: the git commands for the temporary worktree, merge by
  commit, fast-forward and cleanup.
