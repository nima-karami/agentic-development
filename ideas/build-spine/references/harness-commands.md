# Harness commands and what is confirmed

Investigated 2026-11-16 on the Linux workstation by reading each CLI's `--help` and
Conduit's source. **Nothing was launched**: no builder ran, no SSH connection was made.
Every template below is a starting point to confirm with a canary.

## Headless dispatch per harness

| Harness (version seen) | Headless start | Follow-up turn | Machine-readable output | Permissions without a prompt |
|---|---|---|---|---|
| Claude Code 2.1.326 | `claude -p "<prompt>"` | `claude -p --resume <id>`; `--session-id <uuid>` fixes the id up front | `--output-format stream-json` (or `json`) | `--permission-mode dontAsk` + `--allowedTools`; `--permission-prompts none` |
| Claude Code (background) | `claude --bg ...` prints an id | `claude --bg --resume <id>` | `claude logs <id>`, `claude agents --json` | as above |
| Codex CLI 0.169.0 | `codex exec -C <dir> "<prompt>"` | `codex exec resume <id> "<prompt>"` / `--last` | `--json`; `-o <file>` writes the last message | `-s workspace-write`; `--add-dir` for extra roots; `-a never` exists at top level |
| Cursor Agent 2026.11.13 | `cursor-agent -p --workspace <dir> "<prompt>"` | `--resume <chatId>`, `--continue` | `--output-format json|stream-json` | `--trust` skips workspace trust; `--force`/`--yolo` allow all (bypass; not used) |

Confirmed from help text: every flag in the table exists. **Not confirmed**: that each
combination runs without stopping; that `dontAsk` denials appear in stream-json as
`permission_denials` (the spine's denial pattern assumes it); whether Cursor's `-p`
mode runs shell commands without `--force`; whether `codex exec` defaults to never
asking; the exact field carrying each session id in each JSON stream (the Codex
template resumes `--last`, which is wrong if two Codex lanes share a worktree; they
never do, but confirm `--last` is per directory).

## Codex in a git worktree

A worktree's git directory lives under the main clone's `.git`, outside the worktree.
On the earlier Windows runs Codex's sandbox blocked commits there. Either add the main
`.git` with `--add-dir` (or `writable_roots` in its config, with the owner's
permission), or accept that a Codex lane cannot commit and switch it to a harness that
can. Not re-measured on Linux.

## Remote machines over SSH

The spine runs every machine command through `ssh -o BatchMode=yes <host> 'cd <dir> &&
...'`. On the remote: `git fetch origin`, `git worktree add` at the base commit, then the
same headless template under `nohup`, with its log in the remote worktree. The spine
reads the log, the head and the process over SSH on each check and runs the gate there.
The builder pushes nothing; the integrator fetches the lane branch from the remote clone
(`git fetch ssh://<host>/<clone> lane/<batch>/<id>`) or the profile adds a push step.

Not confirmed: no SSH session was opened. A headless VM (`conduit-peer`, alias `vm`)
exists and Conduit's own smoke reached it with BatchMode ssh on 2026-11-16, so the
transport is plausible. Unknown: whether the harness CLIs are installed and logged in
there.

## Conduit

- **No CLI or HTTP API for agents.** `/usr/bin/conduit` is the Electron app; its only
  command-line verbs are opening a path and a headless "stop all agents".
- **The MCP endpoint is a per-user Unix socket** (`<userData>/conduit-mcp/mcp.sock`).
  A connection lists tools only when its hello token resolves to a live Conduit
  session, and the token dies with that session's terminal. A plain script outside
  Conduit gets no tools.
- **Possible but unconfirmed:** a shell opened inside a Conduit terminal receives
  `CONDUIT_SESSION_TOKEN` and `CONDUIT_MCP_ENDPOINT`. A script started there could speak
  MCP through Conduit's shim, but the source gives a handle only "when a CLI
  initializes", so whether a script can call `open_session` or `send_message` is
  unknown.
- Conduit already detects usage-limit and provider-error screens itself
  (`src/cli-stuck-screens.ts`) and has a scheduler that auto-resumes. That helps
  interactive lanes inside Conduit, not headless ones.
- Conduit can register remote machines over SSH (`connect_machine`), but only through
  MCP.

So the spine drives builders directly and headless. Conduit stays the owner's
dashboard; its sessions are not the dispatch path.

## Gate runner option

If the project has a gate runner that records exit codes and evidence itself and a
heavy-slot lock (Nimbus has `nimbus gate` and `nimbus slots`), set `gate.quick` to that
command so the record lands in the run log as well.
