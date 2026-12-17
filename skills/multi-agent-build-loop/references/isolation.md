# Isolation: one worktree per lane

Multiple executors writing at once means isolation is mandatory, not a judgment call. Walk
`build-and-verify/references/workspace-hazards.md` once per run; this file adds what
multi-harness lanes change.

## Layout and naming

- **Worktrees live outside the repo**, one per lane, in a sibling folder:
  `<repo-parent>/<repo>-wt/<item>-<lane>` (Conduit: `G:\awby\conduit-wt\<item>-<lane>`).
  Never inside the checkout — a repo-internal worktree breaks whole-tree linters
  (`biome check .`) and risks being committed.
- **Branches:** integration `feat/<item>`; lanes `lane/<item>/<lane-id>`; contracts are
  commits on `feat/<item>`, not a branch of their own.
- **Cut from the pinned contract SHA**, then read it back:
  ```sh
  git -C <repo> worktree add -b lane/<item>/<lane> <wt> <contract_sha>
  git -C <wt> rev-parse HEAD        # must equal contract_sha
  ```
  Harness-native worktree flags (`codex --worktree`, `cursor-agent --worktree`) are not
  used: they pick their own base and location, and the lead must control both.

## Dependencies

- **Default: junction the main checkout's `node_modules`** into the worktree (one install
  shared by N lanes):
  ```sh
  cmd //c mklink /J "<wt>\node_modules" "<repo>\node_modules"
  test -f "<wt>/node_modules/electron/package.json"    # real package probe, not .bin
  ```
- **A lane that changes dependencies gets a real install up front** (`npm ci` in its
  worktree, plus `node node_modules/electron/install.js` on Conduit), never a junction —
  `npm install` inside a junctioned worktree replaces the junction with a partial install.
- After merging a dependency-changing lane, the integration checkout needs `npm ci` (+ the
  Electron install) before its gate, or it fails `TS2307: Cannot find module`.
- **No executor runs `npm install`/`npm ci` in a junctioned worktree.** The brief says so.

## Ignored lane paths

Each worktree gets `<wt>/.autoloop/` for the brief, the report and executor scratch:

```sh
mkdir -p "<wt>/.autoloop/scratch"
git -C <wt> check-ignore -q .autoloop/brief.md && echo ignored   # must print ignored
```

Why inside the worktree: Codex's sandbox could not even see files under `AppData`
(measured), so `%TEMP%` is unreachable for it; the worktree is its workspace. The worktree
itself sits outside the project folder, so nothing lands in the repo. If the repo does
not ignore `.autoloop/`, add the pattern to the main repo's `.git/info/exclude` (shared by
all worktrees; a worktree's own `.git` is a file) rather than editing a tracked `.gitignore`.

Lead-side scratch (integrity scans, diffs, review packets) goes to the OS temp dir
(`%TEMP%\claude-scratch\<run>\` on Windows; in Git Bash use the resolved absolute path,
never `$env:TEMP`).

## Untracked local configuration

A fresh worktree boots against defaults. Copy in whatever the gate or the app needs that
is not tracked (local env files, test credentials) — or record why not. A lane that
"works" against missing config proves nothing.

## Machine singletons

One of each per machine: a fixed port, the e2e pipe lock (`\\.\pipe\conduit-e2e`), one
app profile directory, one emulator. Lanes never contend for them: only the QA executor in
Phase 6 drives the app, alone. Give each lane that must serve something its own port.

## Teardown (only after the lane's SHA is merged or the lane is quarantined)

```sh
cmd //c rmdir "<wt>\node_modules"          # removes the LINK, never the target
git -C <repo> worktree remove <wt>          # no --force unless status is verified clean
git -C <repo> branch -d lane/<item>/<lane>  # -d, not -D: refuses if unmerged
```

`git worktree remove --force` follows a `node_modules` junction and empties the **shared**
install (it happened mid-run, and again via an executor that never read the rule). The
`rmdir` comes first, every time. Delete only paths this run created, by absolute path;
leave other worktrees alone even when they look stale — they are usually another
session's. Recovery if the shared install is gone: `npm ci` + the Electron install in the
main checkout.
