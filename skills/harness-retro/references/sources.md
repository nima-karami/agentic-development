# Where things live

| Thing | Location |
|---|---|
| Friction log | `~/projects/agentic-lab-evidence/friction/` — one file per incident, `INDEX.md` lists them with status `open`, `reviewed` or `fixed` |
| Declined options and last retro date | `~/projects/agentic-lab-evidence/friction/DECLINED.md` (create on first use): date · problem · option declined · the user's reason |
| Longer write-ups of an incident | also in the friction log, as a longer entry; a project may keep its own run reports in its `docs/runs/` |
| Research | the lab repository's `research/YYYYMM/` — each topic has independent A and B (sometimes C) reports; B's concrete citations need checking |
| Skills | the lab repository's `skills/`, and the installed copies, which can differ: diff before trusting either |
| Claude Code transcripts | `~/.claude/projects/<directory-name>/*.jsonl`, one directory per working directory |
| Codex transcripts | `~/.codex/sessions/` |
| Retro output | a dated directory under `~/projects/agentic-lab-evidence/retros/` unless the user names another; commit and push it there when the retro ends |

## Reading a transcript

A transcript is JSONL and can be many megabytes. Never load one whole; extract with a
short script.

- User text turns: `"type":"user"` with text content. Skip tool-result turns, lines
  wrapped as system reminders, and `"isSidechain":true` (subagent traffic).
- Errors: `"is_error":true`.
- Agents launched: tool calls named `Agent`, with their `model` field; an absent
  `model` means the agent inherited the session's.
- Compactions: summary entries. What a summary dropped is a common cause — compare the
  instruction before it with the behaviour after it.
- A file of nearly zero size is an aborted session; skip it.

## Updating the log

After the user confirms a problem statement, write `cause`, `evidence` and `where else
it exists` into the entry and set `status: reviewed`. Set `status: fixed` only when a
chosen option has landed, and say where.
