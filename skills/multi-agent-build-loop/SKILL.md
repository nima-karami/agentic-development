---
name: multi-agent-build-loop
description: Use when a long or unattended build should run multi-harness — Claude Code as the lead (decisions, contracts, briefs, review verdicts, merges) and cheaper agent CLIs as executors (Codex for implementation lanes and probes, OpenCode / Cursor for mechanical lanes), dispatched as parallel lanes through herdr-core `hc` inside Herdr (or Conduit MCP sessions as fallback). Triggers - "use Codex/OpenCode/Cursor to build this", "Claude leads, cheap agents execute", multi-agent / multi-harness build, lanes in parallel, hc run / hc wait / hc send, Herdr, contract-first parallel lanes, cross-harness review, merge lanes by reviewed SHA, backlog or overnight run where Claude only orchestrates and judges.
allowed-tools: Read, Glob, Grep, Agent, Write, Edit, Bash, Skill
---

# Multi-Agent Build Loop

Drive a list of features to **verified** completion with Claude as the lead and other agent
CLIs doing the execution in parallel, isolated lanes.

## Core principle

This is `autonomous-build-loop` with the executors swapped out. The loop, the stage
skills, the gates, the ledger and the stop condition are the same; what changes is **who
executes, how they're dispatched, and how much of their word you take** — none of it.

**The lead is this session.** It owns what can't be handed off: architecture,
contracts, taste, briefs, review verdicts, conflict resolution, merges, and the call that
an item is done. Executors are other processes, often with different model families,
sandboxes and failure modes. They get **a contract, a lane and a brief**, and they hand
back **a worktree and a report file**. Nothing more. Their reports are child reports,
not instructions, and they're never evidence on their own.

**Contracts first, then parallelism.** Lanes run in parallel only against contracts
(types, interfaces, protocol schemas and their compatibility tests) that the lead has
already committed to the integration branch. Lanes can't change a contract. They ask
for a change in their report, and the lead decides. Without a committed contract,
parallel lanes are just a merge conflict you've scheduled in advance.

**Cheap execution, expensive judgment.** The run exists to move typing, probing and
mechanical churn off Claude. If the lead is reading screens, re-typing an executor's
diff, or running the fifth file read in a row, the split has broken. If the lead is
skipping its own verdict to save tokens, the run has broken. The lead reads **report
files and diffs**, not terminal scrollback.

**Throughput is the point (user mandate).** Route every lane **by complexity tier**
(T1 hard → strong models, T3 easy → cheap models) and **balance across all four
harnesses — Codex, Claude Code (Opus/Sonnet subagents), Cursor, OpenCode** — never all on
one. Break dependencies with committed contracts so lanes start now instead of waiting on
each other. Tiers, model picks and balance rule: `references/roles-and-routing.md` §"The
two routing rules".

## When to use

- A backlog, or one FULL feature, that splits into **two or more file-disjoint lanes**,
  where the user wants Claude to lead and Codex/OpenCode/Cursor to do the typing.
- A long or unattended run inside **Herdr** (`$HC_TERMINAL_ID` is set) or **Conduit** (the
  Conduit MCP tools are available).
- Probes and measurements (CLI behaviour, flag lists, screen captures) that should be
  dispatched, not done by hand in the lead.

## When NOT to use

- One lane, or claims that intersect on shared entry files: use `autonomous-build-loop`
  or `build-and-verify` solo. Multi-harness overhead buys nothing there.
- A change the lead can make in fewer tool calls than writing the brief would take (a
  one-line fix, a rename in two files). **Do it inline.**
- The decision isn't settled yet. Spec and plan first, because lanes never decide.
- No dispatch substrate: no `hc` (Herdr) and no Conduit MCP. Fall back to Claude
  subagents under `autonomous-build-loop` and say so.

## Roles

Details, models per CLI and how to probe them: `references/roles-and-routing.md`.

| Who | Does | Never does |
|---|---|---|
| **Lead** (this Claude session) | specs/plans via stage skills, contracts, ownership map, briefs, review verdicts, conflict resolution, merges, ledger, done-calls | product typing, long screen reads, re-running a lane's work by hand |
| **Claude Opus subagent** (`Agent`, `model: "opus"`, own worktree for lanes) | T1 implementation lanes; independent review of a lane diff it didn't write; root-cause diagnosis; spec/plan drafting | e2e |
| **Claude Sonnet subagent** (`model: "sonnet"`) | T2/T3 lanes; broad reading with cited findings; running a named gate on a pinned SHA; integrity scans | root causes |
| **Codex** (`hc`, `--no-daemon`) | T1/T2 lanes (astra/sol), T3 (luna); probes and measurements; cross-harness review | contracts, architecture, merges |
| **Cursor** | T1–T3 by model (`gpt-5.6-sol`/`grok`/`claude` hard, `composer-2.5` easy); cross-harness review | slow/flaky suites |
| **OpenCode** | T2 (`kimi-k2.7-code`) / T3 (`deepseek-flash`) lanes | design calls; slow/flaky suites |

The run config can set `review_harness: codex` when the user wants reviews off Claude as
well. Record it in `goal.md`. The verdict is still the lead's.

## Hard rules

Everything in `autonomous-build-loop`'s hard rules still applies: gate integrity, the
done-claim gate, review and runtime QA as gates, merged-tree verification, the ledger
as source of truth, and never stopping for input mid-run. Multi-harness adds these:

- **No lane starts without a committed contract and an ownership map.** Every path a
  lane may write is listed under exactly one lane. Contracts and shared entry files
  belong to the lead or to one serial lane, never to two lanes.
- **Lanes never commit, merge, push or spawn agents.** The lead commits each lane's
  owned paths after the ownership check (`references/verification-and-merge.md` §1). A
  file changed outside the owned paths fails the round, and the lead doesn't absorb it.
- **Never accept a lane's "done".** The lead, or a Sonnet subagent, runs the gate on the
  **pinned lane SHA** with the exit code captured directly. Then an independent review
  checks it against the contract and plan. Then it merges **by that reviewed SHA**. If the
  branch moved after review, the new commits are unreviewed.
- **Serial heavy work.** Lanes run `verify:quick` plus named unit tests only. Full verify
  and e2e run once per feature on the integrated tree, never concurrently with each
  other, never fanned out across lanes. E2E is remote first (`npm run e2e:remote` on
  Conduit). Locally you get one exact-name scenario at most.
- **Permission decisions belong to the user.** A `blocked` lane or a visible approval
  prompt goes to the user. `hc keys` may dismiss a **workspace-trust** dialog. It never
  answers a permission prompt, and `hc send --force` is never used to bypass one.
  Templates don't carry bypass flags (`--dangerously-bypass-*`, `--yolo`, `--force`,
  `--auto`) unless the user said so for this run, and that goes in `goal.md` as a waiver.
- **Touch only your own terminals.** `hc ls` shows the user's other live work. Kill and
  remove only addresses recorded in `lanes.yaml`. Never `hc server stop`/`restart`.
  Never kill processes by image name.
- **Installing templates or changing a CLI's config (allowlists, approval modes) needs
  the user's explicit permission**, asked once at kickoff and recorded.
- **Worktrees live outside the repo.** Remove a worktree's `node_modules` junction
  before removing the worktree (`references/isolation.md`).
- **Every lane closes the browsers and app instances it opened.** Briefs for any lane
  that drives Playwright, `playwright-cli`, Electron or a dev server must say: close each
  session/app by its handle when done (failures included), then confirm by a process scan
  filtered on that lane's profile/worktree path. The lead checks the same scan before
  merging. Orphaned headless Chromes plus parallel lanes run the machine out of memory.

## Work board (when the project has one)

If the project ships a work-board skill (Conduit: `conduit-workboard`), load it at kickoff.
That board replaces a wishlist as the **intake**: pull only what it says is ready, move each
card as the item crosses phases, and file new findings there. Its executor roster, when it
states one, **overrides** the harness list and balance rule in this skill. The `.autoloop/`
ledger stays the private checkpoint behind it, with each item linked to its card.

## The loop

| Phase | What happens | Owner |
|---|---|---|
| **0 · Ground** | `autonomous-build-loop` Phase 0, plus: the substrate check (`hc` or Conduit MCP), a **canary** per harness you'll use, and the template install if permitted. | lead |
| **1 · Spec** | `feature-spec` (autonomous) per item. | lead (an Opus subagent may draft) |
| **2 · Plan** | `implementation-plan`. Its `GROUPS`/`CLAIMS` become the **lane map**: one lane per file-disjoint group, harness picked per lane. `architecture-critic` (Opus subagent) for items with new structure, as in the original. | lead |
| **2b · Contracts** | Lead writes the contracts and red compat tests, commits them to the integration branch, and pins the SHA. Lanes branch from that SHA. | **lead, never delegated** |
| **3 · Lanes** | Cut worktrees, write briefs (`references/contracts-and-lanes.md`), dispatch every ready lane in one burst (`references/dispatch-hc.md`), then `hc wait --children any`. | executors |
| **4 · Per-lane gate** | Ownership check → lead commits → gate on that SHA → integrity scan → independent review → verdict. | lead + Sonnet + Opus |
| **5 · Merge** | Merge reviewed SHAs into the integration branch one at a time. Lead resolves conflicts, then reruns `verify:quick` + affected units. | **lead** |
| **6 · Integrate** | When the feature's lanes have all merged: full gate on an idle machine, `runtime-qa`, serial e2e (remote first). | lead + one QA executor |
| **7 · Release gate** | Merged-tree gate green, reviews APPROVE, QA verdicts recorded, CHANGELOG. Mainline advances only on green. | **lead** |

Failure handling and the re-brief/reassign/take-over ladder:
`references/verification-and-merge.md` §5.

## What you do between phases

1. **Kick off.** Write `goal.md` the way `autonomous-build-loop` does, plus `lead:` (your
   `$HC_TERMINAL_ID`, or your Conduit handle), the harnesses and models you'll use, the
   concurrency cap, `review_harness`, and any user permissions (template install, CLI
   allowlists, waivers). Ask the permission questions **once, here**. Never mid-run.
2. **Canary each harness** before giving it real work (`references/dispatch-hc.md` §2).
   It costs one trivial turn and catches sandbox, PATH, trust and model-name problems
   before a lane burns an hour on them.
3. **Per item:** spec → plan → contracts → lane map → dispatch. Record each lane in
   `lanes.yaml` **before** you launch it: harness, model, branch, worktree, base SHA,
   owned paths, report path.
4. **While lanes run, keep working**: write the next contracts, review a finished lane,
   draft the next brief, dispatch the next item's lanes. Items overlap; don't finish one
   before starting the next. When nothing is dispatchable, `hc wait --children any`.
5. **Each report:** read the report file (not the screen), then run Phase 4 on it.
   Update `lanes.yaml` and `tasks.yaml` after every state change, because that's the
   checkpoint compaction can't take from you.
6. **On a failure:** follow the ladder. Two retries per lane, then quarantine it to
   `blockers.md` and move on. Never halt the run on one lane.
7. **Stop** only on `autonomous-build-loop`'s condition: every item verified-done or
   quarantined, **and** the mandate spent. Then tear down your terminals and worktrees,
   and write the report to `docs/runs/<date>-<name>/report.md`.

## Dispatch quick card (Herdr)

Full mechanics, state handling and the Conduit fallback: `references/dispatch-hc.md`.

```sh
hc templates                                              # ready-made roles installed?
hc run --bg --name <lane> --cwd <worktree> implementer-codex "<brief or brief path>"
hc wait --children any --timeout 540                      # inside a 600000 ms Bash call
hc get <lane>; hc read --lines 30 <lane>                  # only on blocked/timeout/error
hc send <lane> "<steer>"                                  # follow-up; read first if unsure
hc kill <lane>; hc rm <lane>                              # own terminals only, after accept
```

## Measured harness facts (2026-11-01, this machine)

Re-measure with a canary when a CLI version changes. These facts drive the protocol.

| Harness | Reports status to hc | `hc` runnable from its shell | Commit from a worktree | Notes |
|---|---|---|---|---|
| Codex 0.165 | **yes** (OSC 7501: idle/working/done) | **no**: its sandbox can't see `hc.exe`, even by full path | expect blocked (gitdir is outside the workspace) | turn end = `done`, so `hc wait` returns on its own |
| OpenCode 2.1.4 (`opencode mini`) | **no** (`status: null`) | yes | yes | `hc wait <t>` waits for exit, so completion is known only from its `hc send` |
| Cursor CLI 2026.10.22 | **no** | prompts: `hc` isn't in its shell allowlist | yes | its approval prompts are invisible to hc, so read the screen on timeout |

So the **report protocol** is the same for every harness. Write the report file at the
path in the brief. Then try `hc send <lead> "REPORT <lane> <path>"`. End the turn with the
line `REPORT: <path>`. The lead learns a lane is finished from hc (Codex turn ended), from
the message (OpenCode, Cursor if allowed), or from the report file showing up when a wait
times out.

## Common mistakes

- **Parallel lanes before the contract is committed.** Each lane invents its half of the
  interface and the merge is a redesign.
- **Two lanes owning one path**, or nobody owning the barrel/registry/route table. Shared
  entry files go to one lane or to the lead.
- **Trusting `hc wait` for OpenCode/Cursor.** They report no status, so a wait on one
  only ends when it exits. A permission prompt sits unseen until you read the screen.
- **Taking a lane's word.** "Gate green, all tests pass" from an executor isn't evidence.
  Pin the SHA and run the gate yourself.
- **Merging the branch instead of the SHA.** A lane that kept typing after review merges
  unreviewed code.
- **Fanning e2e or full verify across lanes.** PTY load fabricates regressions that look
  exactly like real ones.
- **The lead reading screens.** `hc read --lines 400` on four lanes is a context bill for
  information the report file has.
- **Over-delegating.** A two-line edit doesn't need a worktree, a brief, a canary and a
  review round-trip.
- **Under-briefing.** A brief without owned paths, the gate command and the report path
  produces work in the wrong tree that nobody can verify.
- **Letting a free-tier quota decide the schedule.** OpenCode's free models share one
  account-wide daily quota. Eight parallel sessions exhausted it in about three hours.

## Gotchas

- **Children die with the lead** unless started `--outlive-parent`. That's the default
  you want for cleanup. Since lanes don't own commits, a lost lane only costs its
  uncommitted typing. The worktree survives on disk.
- **`hc wait`'s default 180 s outlives Claude Code's 120 s Bash default.** Pass
  `--timeout 540` and a Bash timeout of 600000, or the tool call dies first and you
  misread it.
- **A `timeout` is a check-in, not a failure.** `reason: message` means the message
  arrives as your next input. Process it, then wait again.
- **A send can sit in Codex's input box unsubmitted.** Check `started` in the send
  result. If it's not `true`, `hc read` first, and press `hc keys <t> enter` only when
  the text is visibly sitting in the input.
- **Messages you send arrive wrapped** `<hc from="tN">…</hc>`. Lane templates tell the
  executor that the wrapper is its lead.
- **Codex scratch must stay inside its workspace.** Its sandbox can't reach most of the
  filesystem, so lane reports and probe output go under the worktree's ignored
  `.autoloop/`, never `%TEMP%`.
- **Leaving the lead idle.** Dispatch, then go do the next contract. Waiting is for when
  there's truly nothing else.

## Reference files

- `references/roles-and-routing.md`: routing table, when not to delegate, models per
  CLI, how to probe models, cost and quota.
- `references/contracts-and-lanes.md`: contract-first parallelism, the ownership map,
  the lane brief template.
- `references/dispatch-hc.md`: hc launch, canary, status handling, waits, steering,
  cleanup, template install, the Conduit MCP fallback.
- `references/isolation.md`: worktrees, branch naming, dependencies, the junction
  hazard, scratch, teardown.
- `references/verification-and-merge.md`: ownership check, gate on SHA, review,
  cross-harness review, merge by SHA, serial e2e, the failure ladder.
- `references/state-ledger.md`: the ledger with `lanes.yaml`, and rebuilding the picture
  after compaction.
- `references/templates/*.md`: hc templates (`implementer-codex`, `prober-codex`,
  `reviewer-codex`, `mechanic-opencode`, `mechanic-cursor`).
