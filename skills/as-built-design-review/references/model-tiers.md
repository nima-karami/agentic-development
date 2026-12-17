# Model tiers

The skill speaks only in tiers. This file maps them to models. The rule underneath is
the house canon: the session holds decisions; judgment-heavy delegated work runs one
tier below the session; mechanical work two tiers below, with a floor at the mid tier;
never delegate upward; the bottom tier never builds against slow or flaky suites and
never writes a root-cause diagnosis.

**This skill is the judgment-heavy exception.** Judging an unfamiliar design and
proposing a better one is the work the review exists for, and a wrongly kept or wrongly
refuted element costs more than the tokens saved. So the **judgment tier runs at the
session's model** — the same tier, never above it. Mechanical and bulk work stay below.

**The session's tier caps everything.** Choose the session model once, at the start of
the review, and never dispatch above it. The top tier is not used for reviews — its
cost buys nothing the session tier cannot do here.

## Roles to tiers

| Role | Tier | Why |
|---|---|---|
| Orchestrator: record check, drivers, dispatch, synthesis, the chosen design | session | holds every decision |
| Brief, critic, designers, challengers | judgment | the judgment-heavy core; runs at the session's model |
| Readers | mechanical | they read in full and answer fixed questions; the floor keeps them off the bottom tier because a missed responsibility in a hotspot skews everything after it |
| Record queries and list pre-filtering (rows pulled from large facts files, co-change pairs that are a file and its own test or doc) | bulk | high volume, narrow output, spot-checked by the agent that asked |

## Claude Code

| Tier | Model | Dispatch |
|---|---|---|
| session | Opus | the session itself |
| judgment | Opus | subagent, `model: opus` |
| mechanical | Sonnet | subagent, `model: sonnet` |
| bulk | Haiku | subagent, `model: haiku` |

- Name `model` explicitly on every dispatch; an omitted model inherits the session's
  and silently runs every agent at session cost.
- The top tier (Fable) is never used by this skill. If the session is on it, do not
  orchestrate there: dispatch one Opus agent as the orchestrator and let it run the
  review, or switch the session's model first.
- Readers go out in one message so they run in parallel; about four at once.
- **Cost.** Challengers and readers dominate the bill. To spend less, drop to the
  lighter review tier or assign more elements per challenger — never lower the
  judgment model.

## Codex

Codex separates tiers mostly by reasoning effort on one model. Do not use the
top model. Run the session and the judgment roles at high effort, readers at medium. Phrase each step as
"spawn a fresh agent per …"; Codex spawns subagents only when asked explicitly. Model
names change on a short cycle — check the current ones before relying on any.

## When the harness cannot dispatch subagents

Run the roles **one at a time in the same session**, with discipline replacing
isolation:

1. Write every role's output to `work/` exactly as a subagent would, and finish it
   before starting the next role.
2. Before the critic, each designer and each challenger, start from a clean context if
   the harness allows it (a new session or task reading only the files the brief
   lists); otherwise re-read only the brief's inputs.
3. Never challenge a design in the pass that produced it.
4. Mark the report `isolation: sequential` so a reader knows the challenge was not
   independent.
