# Verification, review and merge

A lane's report is a claim. Every step below turns a claim into evidence the lead holds
itself. The order matters: the cheap mechanical checks run first so a review is never
spent on a round that already failed.

## 1. Ownership check, then the lead commits

When a lane reports `STATUS: done`:

```sh
git -C <wt> rev-parse HEAD                       # still contract_sha (lanes don't commit)
git -C <wt> status --porcelain=v1 --untracked-files=all
```

Compare every path against the lane's owned list in `tasks.yaml`. Script it once per run
(`<temp>/ownership-check.mjs <wt> <owned-list>`) — it runs every round.

- **Any path outside the owned list** (ignoring `.autoloop/`) → the round fails. Do not
  revert it for the lane and carry on; send the lane the list and the rule, or re-brief.
  A change to a contract path is the worst case — it means the lane widened the seam.
- **Regenerated noise** (lockfile re-resolve, generated reports) → restore it; never
  commit it as part of the lane.
- Clean → the lead commits exactly the owned paths:
  ```sh
  git -C <wt> add -- <owned paths that changed>
  git -C <wt> commit -m "<type>(<scope>): <lane goal>" -m "Lane <lane-id> (<harness>/<model>)."
  ```
  Follow the repo's message convention and attribution trailer. Record the SHA in
  `lanes.yaml` as `sha`. Pre-commit hooks run here (Conduit: lint-staged) — a hook that
  rewrites files is read back with `git status` after the commit.

Why the lead commits: Codex's sandbox can't write a worktree's gitdir (it lives under the
main repo's `.git`), and a uniform rule turns the plan-fidelity diff into a mechanical
`git status` comparison instead of trust in the executor's change list.

## 2. Gate on the pinned SHA

Run by the lead or a Sonnet subagent, **never by the lane**, with no other heavy process
running:

```sh
git -C <wt> rev-parse HEAD     # == lanes.yaml sha
cd <wt> && npm run verify:quick; echo "exit=$?"
cd <wt> && npx vitest run <named test files>; echo "exit=$?"
```

Capture the exit code directly into `.autoloop/evidence/<lane>-gate.log` — never through
`| tail` or a pager (a red gate was reported green twice that way), and never trust a
background notification's exit status over the captured line (a background
`cmd; echo exit=$?` notification showed 0 on failure). Also diff the gate definitions
against `gate-baseline.txt`: a weakened, skipped or narrowed existing check fails the
round however green it is.

## 3. Integrity scan, then independent review

- **Integrity scan** over the lane's diff (`code-review/references/integrity-scan.md`):
  NUL bytes, BOMs, mixed line endings, wholesale rewrites. Different harnesses write
  files differently; this is where a CRLF-flipped or BOM-prefixed file is caught.
- **Review** with `code-review`, dispatched to a fresh agent on the judgment tier — an
  Opus subagent by default, or Codex (`reviewer-codex`, launched in the lane's worktree)
  when `review_harness: codex`. The packet is the **pinned range**
  `contract_sha..sha`, the contract files, the plan, the spec, and read-only tree access.
  **Not** the lane's report — the reviewer gets the artifact, not the author's story.
- The review is **against the contract and the plan**: does the lane implement its side
  of each contract exactly; are the red-first tests real (would they fail with the fix
  reverted); anything outside the plan's file map; anything that re-decides a locked
  decision.
- **Cross-harness second review (optional, recommended for Codex-authored core lanes and
  any OpenCode/Cursor lane with logic in it):** a different harness than the author
  reviews the same range with the same packet. Its findings merge with the first
  review's, deduped by anchor. The verdict stays the lead's — `code-review` Step 3 rules,
  any blocker ⇒ REVISE.
- A reviewer launched in a lane worktree must leave it clean: `git -C <wt> status
  --porcelain` after the review shows nothing new outside `.autoloop/`.

## 4. Merge by reviewed SHA

```sh
git -C <integration checkout> merge --no-ff <reviewed sha>   # the SHA, not the branch name
```

- **One lane at a time.** The reviewed SHA is the unit; if the lane branch has moved past
  it, the extra commits are unreviewed and do not come along.
- **The lead resolves conflicts.** A resolution is a code change nobody reviewed — keep it
  minimal, and if it is more than mechanical, review it like a lane.
- **After each merge:** `verify:quick` + the affected unit tests on the integration tree;
  `npm ci` first if the lane changed dependencies. Record `merged_sha` on the lane and
  advance the next lane only on green.
- `serial_last` lanes (shared entry files) start from the integration tree after the
  others merged — cut their worktree then, not earlier.

## 5. Failure handling — the ladder

Each lane gets at most two retries, then quarantine. Choose the rung by the failure kind:

| Failure | Rung |
|---|---|
| Gate red, review blocker with a clear anchor, ownership slip | **re-brief the same lane**: `hc send` the findings (short) or update `brief.md` and send "Re-read the brief; round 2." Same worktree, same harness |
| Lane misunderstood the task, looped, or is confused after a re-brief | **fresh lane, same harness**, new brief that names what went wrong; old worktree reset to `contract_sha` or discarded |
| Same failure twice, or the work needs judgment the harness lacks | **reassign up**: OpenCode/Cursor → Codex → Opus subagent (in the worktree) |
| A contract is wrong | **lead takes it**: fix the contract, re-pin, rebase/re-brief every affected lane |
| Small, well-understood remainder (a few lines) after a good lane | **lead finishes inline** on the lane branch, then the normal gate + review |
| Infeasible, or third failure | **quarantine** to `blockers.md` with the named blocker and what would unblock it; move on |

Never "help" a failing lane by editing its worktree mid-round — two writers in one tree is
the corruption isolation exists to prevent. Interrupt the lane first (`hc interrupt`) if
you must take over.

## 6. Integration, e2e and the release gate (once per feature)

When every lane of the feature is merged:

1. **Full gate on the integrated tree**, on an idle machine (no lanes running, no second
   verify): `npm run verify`, exit code captured. Grammar/timing tests flake under load;
   when local load can't be ruled out, the remote CI verify job is the reliable gate.
2. **Runtime QA** (`runtime-qa`) by one executor driving the real app, serial. User-facing
   items need an observed verdict; mock-only is `needs-human-smoke`, not done.
3. **E2E, serial and remote first:** `npm run e2e:remote` (`--affected` by default,
   `--full` before a release). Locally only one exact-name scenario at a time
   (`npm run e2e -- <name>`), and only for scenarios excluded from remote. Before believing
   a local PTY failure, re-run it alone on a quiet machine, then confirm remotely — a
   loaded machine fails PTY scenarios exactly like a broken PTY.
4. **Release gate:** merged-tree gate green, every lane APPROVE, QA verdicts recorded,
   e2e green, `CHANGELOG.md` updated for user-facing changes, gate definitions diffed
   against the baseline. Only then does the mainline advance (fast-forward to the
   integration branch). Versioning: `npm version --no-git-tag-version`, commit, then tag —
   `npm version` refuses a dirty tree.
