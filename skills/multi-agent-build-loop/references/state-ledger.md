# The state ledger (multi-harness)

Same contract as `autonomous-build-loop/references/state-ledger.md`: plan and progress live
on disk, the lead re-reads them after any compaction before acting, and they outrank any
recollection. Multi-harness adds one file — `lanes.yaml` — because the lead now has live
processes to account for, not just items.

Location: `./.autoloop/` at the root of the **main checkout**, gitignored (Conduit already
ignores it). Lane-local files (brief, report, scratch) live in each worktree's ignored
`.autoloop/`; the main ledger points at them by absolute path.

## Files

| File | Holds | Re-read on resume |
|---|---|---|
| `goal.md` | outcome, gate commands, mandate, conductor tier, **run config** (below) | yes |
| `tasks.yaml` | one entry per item: tier, deps, status, `contract_sha`, ownership map, integration branch, verdicts, `merged_sha`, notes | yes |
| `lanes.yaml` | one entry per lane ever launched (below) | **yes — first** |
| `blockers.md` | quarantined lanes/items, queued decisions, permission requests to the user, waivers with risk | yes |
| `gate-baseline.txt` | hashes of gate definitions at kickoff | on demand |
| `evidence/` | gate logs with captured exit codes, review packets/verdicts, QA reports | on demand |
| `learnings.md` | tagged process bullets (`[<skill>]`, `[<doc>]`, `[instruction-file]`, `[memory]`, `[none]`), including per-harness lessons | no |

## Run config additions (`goal.md`, recorded once, never re-asked)

```yaml
lead: t2                       # $HC_TERMINAL_ID, or the Conduit handle
substrate: hc                  # hc | conduit-mcp
conductor_tier: <model the session started on>
concurrency: 3
review_harness: opus           # opus | codex
harnesses:
  codex:    { template: implementer-codex, model: gpt-6.1-sol, effort: medium, canary: "status=yes hc_send=no commit=no" }
  opencode: { template: mechanic-opencode, model: opencode/deepseek-v4.1-flash-free, canary: "status=no hc_send=yes" }
  cursor:   { template: mechanic-cursor,   model: auto, canary: "status=no hc_send=prompts" }
permissions:                   # what the user granted at kickoff, verbatim
  templates_installed: yes
  cli_config_changes: none
waivers: []
mandate: "<time and/or scope>"
```

## `lanes.yaml` shape

Write the entry **before** `hc run`, then fill `terminal` from the launch JSON.

```yaml
- lane: sessions-host
  item: sessions
  harness: codex
  model: gpt-6.1-sol/medium
  template: implementer-codex
  terminal: t14                 # hc address; "" until launched
  branch: lane/sessions/host
  worktree: G:\awby\conduit-wt\sessions-host
  base_sha: 3f9c2e1a            # == item contract_sha
  owned: [electron/session-host.ts, electron/session-host.test.ts]
  brief: G:\awby\conduit-wt\sessions-host\.autoloop\brief.md
  report: G:\awby\conduit-wt\sessions-host\.autoloop\report.md
  round: 1                      # attempts so far (limit 3)
  status: running               # queued | running | reported | gating | reviewing | revise | approved | merged | quarantined | torn-down
  sha: ""                       # lead's commit of the owned paths
  gate: ""                      # "pass 0 .autoloop/evidence/sessions-host-gate.log"
  review: ""                    # "APPROVE 0 blockers (opus)" / "+ codex cross-review"
  merged_sha: ""
  notes: ""                     # last failure, rung taken on the ladder
```

Status moves only forward through that list, except `revise → running` (a new round).
Update the file on every transition — it is the checkpoint that makes any stop safe.

## Rebuilding the picture after compaction or restart

1. Read `goal.md`, `lanes.yaml`, `tasks.yaml`, `blockers.md` — in that order.
2. `hc ls --json` (or `list_sessions` on Conduit). For each lane with a `terminal`:
   - **live, address and name match** → still yours; its status in `lanes.yaml` stands.
     If `running`, check whether its report file exists — it may have finished while
     you were compacted.
   - **missing or finished** → the process is gone (lead restart kills children unless
     `--outlive-parent`). The worktree is intact: read its report if present, else
     `git -C <wt> status` to see what was typed, and re-dispatch as a new round.
   - A live terminal **not** in `lanes.yaml` is not yours, whatever its name looks like.
3. Treat any `gating`/`reviewing` lane as not yet gated/reviewed: re-run from the pinned
   `sha`. Never resume from memory of a verdict.
4. Verify each worktree's `HEAD` against `base_sha`/`sha` before building on it.
5. Re-check the mandate and the usage window, then continue the loop.

## Status semantics (lane level)

- `merged` → ownership check clean, gate pass on `sha` with captured exit code, review
  APPROVE on `base_sha..sha`, merged by that SHA, post-merge `verify:quick` green.
- `quarantined` → retry limit hit or infeasible; `blockers.md` names the blocker.
- An **item** is `done` only when all its lanes are `merged` **and** the item passed
  `autonomous-build-loop`'s integration requirements (full gate on the integrated tree,
  runtime verdict, e2e for the feature). A merged lane is not a done item.
