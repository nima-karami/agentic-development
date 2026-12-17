# Model tiers

The skill speaks only in tiers. The rule underneath is the house canon: the session
holds decisions; judgment-heavy delegated work runs one tier below the session;
mechanical work two tiers below, with a floor at the mid tier; never delegate upward.

Here the judgment stays in the session: the problem statement, the options and the
recommendation are written by the session with the user. Everything delegated is
reading or lookup.

| Role | Tier | Why |
|---|---|---|
| Session: triage, problem statement, options, recommendation | session | holds every decision, and talks to the user |
| Evidence miner, repository researcher, field researcher | mechanical | reads and reports with quotes and anchors; gives no diagnosis |
| Session lister | bulk | lists files, sizes and first messages |

## Claude Code

| Tier | Model | Dispatch |
|---|---|---|
| session | Opus | the session itself |
| mechanical | Sonnet | subagent, `model: sonnet` |
| bulk | Haiku | subagent, `model: haiku` |

- Name `model` explicitly on every dispatch; an omitted model inherits the session's
  and silently runs every agent at session cost.
- The top tier (Fable) is never dispatched by this skill.
- Two to four agents per problem is normal. A batch of ten entries should merge into
  themes before step 3 so the search runs per theme, not per entry.

## When the harness cannot dispatch subagents

Do the reading and the lookups in the session, one at a time, writing each result to
its file before starting the next. Mark the report `isolation: sequential`.
