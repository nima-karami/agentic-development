---
name: repo-bootstrap
description: Use when a new project needs its repository, tooling and CI/CD stood up before the first feature — "set up the repo", "bootstrap the project", "scaffold", "new repo", "set up CI/CD", "walking skeleton", "hello world end to end", "deploy pipeline from day one", "definition of done as checks", "encode our conventions in CI", greenfield setup with no gate yet.
allowed-tools: Read, Glob, Grep, Bash, Write, Edit, WebSearch, WebFetch, AskUserQuestion
---

# Repo Bootstrap

Stand up a new repository so the first feature lands on a working road: one gate
command, the same gate in CI, a merge that cannot happen when it fails, and a deploy
path proven by shipping a hello world and observing it running. Conventions, testing
rules and the definition of done go in as checks, not prose. Automate before you
legislate.

## Core principle

Agents set up the parts that are easy to see (a linter, a test runner, a CI file) and
skip the parts that make them real:

- **Checks that cannot fail.** An advisory step, an exit code read through a pipe, a
  documented mode that never runs. A check counts only after it has been seen to fail.
- **CI green, deploy never exercised.** The packaged or deployed path first runs at
  release, and breaks there.
- **Test-only wiring.** The smoke test passes through a flag the product never sets.
- **Rules in prose.** "Always write a test first" in an instruction file, enforced by
  nothing.
- **Over-tooling.** An enterprise pipeline for a weekend tool.
- **Gate config the agent can edit.** The next agent loosens the threshold to get
  green.

## When to use

- A new repository, before any feature code.
- An empty or scaffold-only repository whose gate and deploy path do not exist yet.

## When NOT to use

- **An existing codebase with real code.** Auditing and hardening its gate is a
  different job, with dirty-tree handling, backlog baselines and drift checks.
- **Choosing the architecture or stack.** Read them from the design; if they are not
  decided, stop and ask.

## Inputs

The architecture doc (stack, deployables, where they run), the engineering priorities
(which scenarios have a gate check), the brief's constraints. Missing stack or deploy
target → ask (unattended: Decisions Needed, and bootstrap only the local gate).

## Hard rules

- **Gate integrity.** Never weaken, narrow, mock out, skip, or defer a gate to get
  green. Gates are development discipline, not production-only. A gamed gate is a
  failed task.
- **Done-claim gate.** No "done", "fixed", "passing", or "wired" without: the gate
  command run in this turn with its exit code captured directly (never through a
  pipe or pager); runtime proof for any user-facing behavior; the change list
  diffed against the plan. A report missing any of these bounces.
- **Every check is proven to fail.** For each check layer, commit or run a deliberate
  violation and record the non-zero exit, then remove it. Keep the proofs as a script
  the gate can re-run. A check never seen failing is reported as unproven.
- **A rule that can be a check is a check.** Each convention, testing rule and
  definition-of-done item is a gate check, a CI check, or (only if it cannot be
  automated) one line in the instruction file with the reason it is not a check.
  Local hooks are convenience; CI repeats every check that matters.
- **Hello world goes the production way.** Same build, same release workflow, same
  entry point, no test-only flags. Done means deployed (or packaged and installed)
  and a smoke check against the running thing reads back the version just shipped.
- **Merging requires the gate.** The CI check is required for the main branch, under a
  stable name. If the host does not allow it, say so as a Decisions Needed entry.
- **Gate config is protected.** The gate script, check configs, CI files, hooks and
  lockfiles are listed as protected; a change to them is flagged for the owner.
- **Pin everything, read current docs.** Runtime version file, lockfile, each tool at
  its latest stable version. Configure each tool from that version's documentation,
  never from memory.
- **No secrets in the repo.** Secrets come from the environment or a secret store; an
  example env file lists every key with safe values; secret scanning runs in the gate.
- **Evidence rules.** A consistency claim requires a full search, not spot checks. A
  negative claim ("nothing uses X") requires a recursive search including ignored
  and hidden directories. Deleting as dead requires proving zero consumers through
  indirection. A claim about current behavior requires measurement, not inference
  from source. A regression claim requires reproducing at the pre-change baseline
  first.
- **Script over manual.** When a routine is mechanical and will repeat — the same
  shape of tool call more than a handful of times, or the same setup/teardown twice
  — write a script that takes arguments and run it instead. Durable scripts go in
  the project's scripts directory; one-offs go to the OS temp dir. Agents default to
  doing everything by hand; that costs tokens and wall-clock.
- **Over-production is a defect.** Triage before producing. A stage whose artifact
  would restate the previous stage's artifact at lower fidelity is skipped and the
  skip recorded.

## Triage (state it first)

| Tier | When | Set up |
|---|---|---|
| **LITE** | Small internal tool, one maintainer, low stakes | Gate (format, lint, types, tests, secret scan, dependency audit), CI running it, required check, one deploy path, smoke check, instruction file. No staging, no flags, no SLOs. |
| **FULL** | External users, money, personal data, several maintainers | LITE plus static security analysis, an end-to-end check that runs headless in CI, a preview or staging environment, version and health endpoints, one rehearsed rollback, structured logs, and conformance checks for the design's boundary rules. |

The check layers, the canary per layer and the setup-time release items are in
`references/checks.md`. Add a layer only when a priority scenario or constraint asks
for it.

## Steps

1. **Read inputs.** List the stack, deployables, deploy target, the priority
   scenarios marked "gate", and the design's conformance rules. Announce the tier.
2. **Skeleton.** Repository, runtime version file, lockfile, the smallest app that
   prints or serves "hello" through the real entry point, one real test of it.
3. **Gate.** One command (`verify` or the stack's equivalent) running every layer for
   the tier, exiting non-zero on any failure. A fast subset for pre-commit if the
   full gate is slow.
4. **Encode the rules.** Turn each convention and definition-of-done item into a
   check (`references/checks.md`, "Rules as checks"). Write the instruction file:
   only facts an agent cannot find by reading the repo, plus the line that the gate
   command is the gate and is never weakened.
5. **Prove each check fails.** Run the canary for each layer, record the exit codes,
   save the canaries as a script.
6. **CI.** The same gate command on every push and pull request; required for merge;
   the gate files protected.
7. **Ship hello world.** Through the real release path to the real target. Run the
   smoke check against the deployed or installed artifact and read back the version.
   For FULL, roll back once and confirm the previous version serves.
8. **Record.** One short decision record: what was set up, which layers were skipped
   and why, the canary results, the deploy URL or artifact location.

## Handoff

Emit once, as the last thing written:

```
BOOTSTRAP: <repo>@<sha>
TIER: LITE|FULL
GATE: pass|fail <exit code> <command>     # exit code captured directly, never via a pipe
CHECKS: <n> (proven to fail: <n>)
DEPLOY: <url | artifact location | none: <reason>>
SMOKE: pass|fail <version read back> <command>
DECISIONS_NEEDED: none | <n> (highest: high|normal)
```

## Common mistakes

- **Smoke test on localhost only** while calling the pipeline proven.
- **Reading an exit code through a pipe** (`| tail`), which reports the pipe's success.
- **Coverage targets as the test rule.** Coverage shows what ran, not what would
  fail. Prefer "every bug fix adds a test that failed before the fix" and, on
  critical logic later, mutation checks.
- **A long instruction file** of folder maps and stack summaries an agent can find in
  seconds.
- **Hooks only.** A local hook can be skipped or never installed; CI must repeat it.
- **Installing every layer at full depth** because the list exists.

## Gotchas

- Shell setup that only loads in interactive shells leaves hooks and CI without the
  runtime. Test the gate in a clean, non-interactive shell.
- Worktrees or temp folders inside the repo can confuse tool root configs; keep them
  outside.
- Tests that touch real services (chat, email, boards, payments) must be pointed at
  scratch accounts or fakes before the first run.
- A GUI app's end-to-end check must run headless in CI; plan the headless display from
  the start rather than leaving the check local-only.

## Reference files

- `references/checks.md` — check layers, canaries, rules as checks, setup-time release
  items.
