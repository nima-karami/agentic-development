# Roles and routing

The lead decides; everyone else does. Route by **what kind of thinking the work needs**,
not by who is free. The tier rule from `autonomous-build-loop` still holds for the Claude
side: never delegate upward, the conductor tier is fixed at kickoff and never escalated.

## The two routing rules (user mandate, 2026-11-03)

**1 · Route by task complexity — tier first, harness second.** Grade every lane before
picking a harness. Strong models get the hard lanes; cheap models get the easy ones.
Never spend a strong model on a mechanical lane, never hand a design-heavy lane to a cheap one.

| Tier | What the lane is | Models (pick across harnesses) |
|---|---|---|
| **T1 hard** | new logic against a contract with edge cases, concurrency/IPC/PTY, perf, root cause, cross-module change | Codex `gpt-6-astra` / `gpt-6.1-sol` (effort high); Claude **Opus** subagent; Cursor `gpt-5.6-sol-*` / `grok-*-high` / `claude-*` |
| **T2 medium** | a well-specified feature slice, tests for a named seam, UI component to a design, reviewable refactor | Codex `gpt-6.1-sol` (effort medium); Claude **Sonnet** subagent; Cursor `composer-2.5` / `gpt-5.3-codex`; OpenCode `opencode-go/kimi-k2.7-code` |
| **T3 easy** | every edit named in the brief: moves, renames, fixtures, docs, config, CHANGELOG, codemods | OpenCode `deepseek-v4.1-flash(-free)`; Cursor `composer-2.5`; Codex `gpt-6-luna`; Sonnet |

**2 · Balance across all four harnesses — Codex, Claude Code, Cursor, OpenCode.** No
burst puts every lane on one harness. With ≥4 lanes in flight, each harness carries at
least one; with fewer, no harness carries more than half. Claude Code subagents are a
harness like the others (Opus for T1, Sonnet for T2/T3) — not only reviewers. Spreading
also spreads quota risk: one harness hitting its limit stalls a quarter of the run, not all of it.

## Parallelism mandate — never wait on a piece

The point of the run is throughput. Waiting for one lane to finish before starting the next
is the failure mode.

- **Cut dependencies with contracts, not with sequencing.** If lane B needs lane A's output,
  the lead commits the interface (types + stub + red compat test) and both start now.
- **Dispatch every ready lane in one burst**, across items, not item by item. Spec/plan
  for item N+1 runs while item N's lanes build.
- **Reviews, gates and the next brief run while lanes type.** The lead never sits in
  `hc wait` while anything is dispatchable.
- Only machine singletons stay serial: full `verify`, e2e, runtime QA.

## Routing table

| Work | Route to | Why |
|---|---|---|
| Architecture, boundaries, contracts, API shape, naming, UX taste | **lead** | non-delegable; a lane that makes one of these calls is out of scope |
| Spec / plan drafting (FULL) | Opus subagent drafts via the stage skill; lead approves | judgment, and the lead must own the result |
| Root-cause diagnosis | Opus subagent (or lead) | cheap tiers produce confident wrong root causes the builder later disproves |
| Implementation lane against a committed contract | **Codex** (`implementer-codex`) | strongest cheap executor here; reports status to hc |
| Probe / measurement: CLI flags, screen captures, config-dir diagnosis, timing | **Codex** (`prober-codex`) | standing user preference; keeps hand-measuring out of the lead |
| Mechanical lane: move/rename, fixtures, scaffolds, docs, config, codemod-shaped edits | **OpenCode** (`mechanic-opencode`) or **Cursor** (`mechanic-cursor`) | cheapest; no design call needed |
| Broad reading / exploration with cited findings | Sonnet subagent | needs file:line evidence, not a lane |
| Running a named gate on a pinned SHA, integrity scan | Sonnet subagent (or lead) | mechanical, but its exit code is evidence, so it stays on the Claude side |
| Independent review of a lane | Opus subagent (default) — or Codex when `review_harness: codex` | fresh context, judgment tier, never the author |
| Cross-harness second review (optional) | a **different** harness than the author (Codex reviews an OpenCode lane, etc.) | different model family, different blind spots |
| Runtime QA driving the real app | one executor at a time (Codex or Sonnet), serial | machine singleton; PTY load fakes regressions |
| Conflict resolution, merge, release | **lead** | a resolution is unreviewed code otherwise |

### Choosing between harnesses for a lane

- Needs to **write code to a contract with red-first tests** → Codex.
- Needs **no judgment beyond the file map** (every create/move/delete is named) → OpenCode,
  or Cursor if OpenCode's free quota is spent.
- Touches a **slow or flaky suite**, or needs a root cause → not OpenCode/Cursor. Codex or
  the Claude side.
- A lane that failed twice on one harness is **reassigned up** (OpenCode → Codex → Opus
  subagent → lead), never retried a third time on the same one.

### When NOT to delegate

Dispatch costs a brief, a worktree, a canary-checked launch, a report read, an ownership
check and a review. Do it inline when the change is smaller than that:

- One or two files, a handful of lines, no new test seam — the lead edits directly on the
  integration branch (still gated and reviewed like any change).
- A single `git`/`grep`/read whose target you already know.
- A contract file — always the lead.

The opposite tell: the lead on its fifth consecutive file read or its second bulk edit is
doing executor work at the lead's price.

### Run-config knobs (record in `goal.md`)

- `review_harness: opus | codex` — default `opus`. An earlier self-hosting run had the user
  push reviews to the cheap harnesses too ("you are relying on Claude too much"); ask at
  kickoff when the run is explicitly cost-driven.
- `concurrency: <n>` — live lanes at once. Default 6, ceiling 8 (lanes run only
  `verify:quick` + named units; heavy work is serial anyway). Lower when the machine is
  memory-starved or the user is working on it.
- `harnesses:` — which of codex/opencode/cursor are in play, with the model per template.

## Models per CLI (found 2026-11-01; re-probe, don't trust this list blindly)

**Codex 0.165** — config default `gpt-6.1-sol`, reasoning `low`, `approvals_reviewer =
auto_review` (status bar shows "Approve for me"). Listed models (`~/.codex/models_cache.json`,
`visibility: list`): `gpt-6.1-sol` (workhorse), `gpt-6-astra` (frontier), `gpt-6.1-terra`,
`gpt-6-sol`, `gpt-6-luna` (fast/affordable), `gpt-5.6-sol`, `gpt-5.6-terra`, `gpt-5.6-luna`.
Effort via `-c model_reasoning_effort=<low|medium|high|xhigh|max|ultra>` (luna tops out at
`max`). Model via `-m <slug>`.

**OpenCode 2.1.4** — no default model in `~/.config/opencode/opencode.json`. Interactive
model selection needs `opencode mini -m <provider/model>` (the full TUI has no `--model`
flag). The user's usage history is dominated by `opencode/deepseek-v4.1-flash-free`, then
`opencode-go/deepseek-v4.1-flash` and `opencode-go/kimi-k2.7-code`. `opencode models` lists
~70 more across `opencode/` and `opencode-go/`. **Free models share one account-wide daily
message quota** (resets 8:00 PM local); ~8 parallel sessions exhausted it in ~3 h.

**Cursor CLI 2026.10.22** (`cursor-agent` / `agent`, installed in
`%LOCALAPPDATA%\cursor-agent\`, not `~/.local/bin`) — config default `auto`. `cursor-agent
models` lists the account's models (`composer-2.5`, `gpt-5.3-codex*`, `gpt-5.6-sol-*`,
`claude-*`, `grok-*`, `gemini-*` …). Model via `--model <id>`. Approval mode `allowlist`,
sandbox disabled; only `Shell(ls)` is allowlisted.

### How to probe models (don't hardcode guesses)

| CLI | Probe | Notes |
|---|---|---|
| Codex | read `~/.codex/models_cache.json` → `models[].slug` where `visibility == "list"`, plus `supported_reasoning_levels` | no `models` subcommand; the cache refreshes when Codex starts |
| OpenCode | `opencode models` | and `opencode stats --models` for what the user actually uses |
| Cursor | `cursor-agent models` (or `--list-models`) | on Windows run via `cmd /c` from Git Bash |

A template whose model name the CLI rejects fails at launch, not at install — the canary
(dispatch-hc.md §2) is where you find out.

## Cost discipline

- The lead reads **report files** and `git diff --stat`, not screens. `hc read --lines N`
  only to diagnose a blocked/timeout/error lane, N ≤ 40.
- Briefs point at files (plan path, contract paths) instead of pasting them; executors
  read them in their own context.
- Long executor output goes to the report file; the message is one line.
- Check the 5-hour usage window at each checkpoint. Near ~90%: finish and merge the
  in-flight lane if it is close, checkpoint the ledger, and `ScheduleWakeup` past the reset
  (chain ≤1 h wakeups). Live lanes keep running while the lead sleeps only if the session
  stays open — record that in the ledger.
- Plan OpenCode free-model work against the daily quota; when it hits, reassign to Cursor
  or `opencode-go/*` rather than idling.
