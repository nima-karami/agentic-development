# Contracts, ownership and the lane brief

## Contract-first parallelism

Parallel lanes are only as disjoint as the seams between them. The seam is a contract,
and the lead writes it **before any lane starts**:

1. **Cut the integration branch** from the mainline: `feat/<slug>` (finished lanes merge
   here, never straight to main — the mainline moves only after the end-of-feature gate).
2. **Write the contracts** the plan's producer/consumer scan names: shared types,
   interfaces, IPC/protocol message schemas, event names, file formats, function
   signatures at module boundaries. Real code, not prose — the thing both sides import.
3. **Write compatibility tests** that pin each contract: a schema round-trip, a type-level
   assertion, a fixture both producer and consumer tests load. They may be red (no
   implementation yet) — red against present-but-unimplemented code, not import-red.
4. **Commit, run `verify:quick`, pin the SHA** in `tasks.yaml` as `contract_sha`. Every
   lane branches from exactly that SHA.

Rules that keep it honest:

- **Contracts are read-only to lanes.** A lane that finds the contract wrong stops and
  says so in its report (`CONTRACT CHANGE REQUESTED: <what, why, proposed shape>`). The lead
  decides, edits the contract on the integration branch, re-pins, and re-briefs every
  affected lane (rebase onto the new SHA). Never let a lane "just widen the type".
- **A contract change mid-flight is a serialization point.** Lanes on the old SHA finish
  or stop; nothing merges across a contract version.
- **No contract, no parallelism.** If the plan has no seam that can be written down,
  the groups are not really disjoint — run them as one serial lane.

## The ownership map

Built from the plan's file map and `CLAIMS:`; written into `tasks.yaml` under the item and
copied verbatim into each brief.

```yaml
ownership:
  contract_sha: 3f9c2e1a
  lead: [src/protocol/messages.ts, src/protocol/messages.test.ts]   # contracts
  lanes:
    host:   [electron/session-host.ts, electron/session-host.test.ts]
    ui:     [webview/session-panel.tsx, webview/session-panel.css, test/unit/session-panel.test.ts]
    docs:   [docs/specs/2026-11-02-sessions.md, CHANGELOG.md]
  serial_last: [webview/app.tsx]        # shared entry file: one lane, after the others merge
```

- **Every writable path appears under exactly one owner.** Two lanes sharing a path is a
  plan defect — re-cut the groups or serialize.
- **Shared entry files** (root app component, route table, DI/plugin registry, global
  stylesheet, protocol barrel, `package.json`/lockfile) go to the lead or to a
  `serial_last` lane that starts from the merged result of the others.
- **New files are listed too**, with their exact path. An executor never chooses a
  placement.
- **Dependency changes** (`package.json`, lockfile) are owned by one lane at most and force
  that lane onto a real install (see `isolation.md`).
- The lead checks ownership mechanically after every round
  (`verification-and-merge.md` §1) — the map is what makes "touched a file outside its
  lane" a fact rather than a judgment.

## The lane brief

One brief per lane. The executor inherits **nothing** — not the plan, not this
conversation, not the decisions, not the meaning of "the worktree". Everything it needs is
in the brief, or in a file the brief names by absolute path.

Write the brief to `<worktree>/.autoloop/brief.md` (ignored path inside the lane's
workspace, so every sandbox can read it) and pass `"Read <path> and do it."` as the task —
short tasks paste reliably; long multi-line pastes are where sends go missing.

```markdown
# Lane <lane-id> — <one-line goal>

## Lead
Lead terminal: <t2>   (messages from it arrive wrapped <hc from="t2">…</hc>)
Report file: <absolute path>/.autoloop/report.md

## Goal
<the user-visible or contract-visible outcome of this lane, 1–3 sentences>

## Workspace
Work only inside: <absolute worktree path>
Branch: lane/<item>/<lane-id>   Base commit: <contract_sha>
Before your first command: `git rev-parse HEAD` must print <contract_sha>. If not, stop
and report.

## Owned paths (you may create/modify/delete only these)
<verbatim list from the ownership map, with one-line purpose each>

## Read-only paths (read, never edit)
<contracts, neighbouring modules, the plan and spec — absolute paths>

## Contracts
<paths of the contract files + contract_sha>. Read-only. If one is wrong or insufficient,
stop and write CONTRACT CHANGE REQUESTED in the report — do not widen, shim or copy it.

## Skills (read each SKILL.md before your first edit; this brief wins where they disagree)
<one line per skill: name + absolute SKILL.md path, picked by the lane's role — see
"Skills per role" below>

## Tasks
<verbatim task text from the plan for this lane's group>

## Red-first tests
<named tests, each with its key assertion>. Show each failing with an assertion red
before the implementation exists (an import error is not a red). Mutation-verify every
fix: revert it, see red, restore. Report both observations.

## Gate (run only this)
`npm run verify:quick` and `npx vitest run <named test files>`
Capture each exit code directly — never through a pipe, tail or pager.
Do NOT run `npm run verify`, `npm run e2e`, `npm run e2e:remote`, or any e2e scenario.

## Stop conditions — stop, write the report, end your turn
- the task is done and the gate is green;
- you need to touch a path outside Owned paths;
- a contract or a plan assumption is wrong (lead with the fix that keeps the decision);
- a design choice the brief did not make (name, placement, abstraction, UX);
- a permission prompt you cannot resolve within the rules below;
- the same failure twice in a row.

## Rules
- No subagents, no new agents, no `hc run`.
- Don't touch files outside Owned paths — not even "obvious" fixes; report them.
- Don't commit, merge, rebase, push or open a PR. The lead commits your owned paths.
- Don't install or remove dependencies unless the brief says so. Never `npm install`
  in this worktree (its node_modules is a shared junction).
- Never delete a directory you did not create; never `git worktree remove`.
- Scratch files go under <worktree>/.autoloop/scratch/ only.
- Comments explain why, never what; default to zero comments.
- Never kill processes by name.

## Report (write to the report file, then end your turn)
1. Status line: `STATUS: done | blocked | contract-change | stopped:<reason>`
2. Change list: every path, new/modified/deleted
3. Gate: each command, its exit code, the last ~20 lines of its output
4. Red-then-green and mutation-verify observations per test
5. Deviations: plan said / found / fix that keeps the locked decision
6. Skills followed (and any step skipped because this brief overrode it)
7. Anything not done, and why
Then: try `hc send <lead> "REPORT <lane-id> <report path>"` (if hc is unavailable or
prompts, skip it), and end your final message with the line `REPORT: <report path>`.
```

### Skills per role

Executors get the same skills the lead uses, so their work follows the same method.
Codex, Cursor and Claude subagents all load `~/.claude/skills` (Codex through the
`~/.agents/skills` links; verified 2026-11-06). If a canary shows a harness can't list a
skill, link it into that harness's skills folder before dispatching; never paste a skill
into a brief. The brief still names each skill by absolute path, so a lane that didn't
auto-load it reads it anyway.

| Lane role | Skills |
|---|---|
| Implementation (incl. mechanical) | `build-and-verify`, `superpowers:test-driven-development` |
| Review | `code-review` |
| Runtime QA | `runtime-qa`, plus `playwright-cli` when it drives a browser |
| Root cause / probe that diagnoses | `superpowers:systematic-debugging` |
| Docs, CHANGELOG, user-facing text | `humanize-writing` |

Lane rules beat skill steps: a skill that says commit, run the full gate, run e2e or
spawn agents is overridden by the brief. The report names which skills were followed.

### Rules for writing briefs

- **Absolute paths everywhere.** A bare repo name sends the executor to the main checkout.
- **Cite, don't recall.** A code fact in the brief carries a `file:line` from a read this
  session; anything relayed from memory or another report becomes a check the executor
  runs first.
- **One lane per brief.** Two groups in one brief re-serializes them.
- **No architecture, no taste.** If writing the brief forces a decision, make it, record
  it in the plan, then brief.
- **Carry the cadence.** Executors read "regression" as "run everything"; the gate section
  names exactly what to run and what never to run.
- **Carry the junction rule** in every brief that may create or remove directories —
  executors don't read the user's memory.
