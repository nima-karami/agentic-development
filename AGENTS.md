# AGENTS.md

This file provides guidance to coding agents (Codex and others) working in this repository. It mirrors `CLAUDE.md`; keep the two in sync.

## What this repository is

An **agentic-development lab**. The workflow it exists to support: drop in
research and field evidence, then turn them into reusable Claude Code **skills** for
agentic development. It is not an application — there is no build, test, or lint
toolchain. The artifacts are Markdown: research syntheses and skill definitions.

## The two-source research convention

Research lives in `research/YYYYMM/<topic>-A.md` and `<topic>-B.md`. **Each topic
has two independent deep-research syntheses**, produced by different researchers:

- **A** tends to be cautious and evidence-grounded (named, checkable sources:
  vendor docs, papers, benchmarks).
- **B** tends to be confident and prescriptive (opinionated defaults, a single
  recommended stack). B's specific citations, product names, and benchmark IDs are
  sometimes fabricated — **verify B's concrete claims before relying on them.**

When working a topic, read **both** A and B, identify where they agree (the
high-confidence consensus) and where they diverge, and design from the consensus
rather than either document alone.

## The evidence → skill pipeline

Skills come from two evidence sources: a research pair, or **field retros** from the
projects that run the skills for real (their `docs/runs/*/report.md|retro.md`).
Authoring is TDD for documentation, done with native planning and subagents:

1. **Design first.** Agree the skill's scope, handoff contract, and hard rules in
   conversation before writing. Specs and plans stay local and untracked.
2. **RED.** Baseline pressure scenarios with subagents *without* the skill. Field
   evidence (a retro documenting the failure in a real run) counts as RED. If nothing
   fails, say so and let the user decide whether to build anyway.
3. **GREEN.** Write `SKILL.md` targeting the observed gaps; run one pressure scenario
   per skill with a fresh subagent that has the skill text injected, judged against a
   checklist by a separate runner.
4. **REFACTOR.** Close the loopholes and rationalizations the GREEN run surfaced;
   re-test when the change is behavioral.

## The seed skills and the pipeline they form

```
request → feature-spec → implementation-plan → architecture-critic (FULL only)
        → build-and-verify → code-review → runtime-qa → integrate
```

`autonomous-build-loop` conducts that pipeline for a backlog; `solidify-repo` grounds
the repo first and re-audits for gate drift; `create-project-plugin` presses the seeds
into a **per-project plugin** (self-contained project skills + bindings + learnings
chain). Each stage ends with a **machine-parseable handoff block** (`SPEC:/TIER:`,
`PLAN:/…/CLAIMS:`, `BUILD:/GATE:/RUNTIME_PROOF:`, `REVIEW:/BLOCKERS:`,
`QA:/VERDICT:/NOT_COVERED:`) — keep those shapes stable; downstream stages grep them.

Origins: `agent-human-repo` → `solidify-repo`; `agent-driven-architecture-design` →
`architecture-critic`; `agent-driven-feature-spec` → `feature-spec`;
`long-running-agents` → `autonomous-build-loop`; `accelerated-human-cognition` →
`guided-learning` and `layered-brief` (with the 2026-11 baseline of agent-written
reports and diagrams). `implementation-plan`,
`build-and-verify`, `code-review`, `runtime-qa` and `create-project-plugin` came from
the 2026-09 field retro across Conduit and Vega plus a hand-built project plugin. `task-card` came from
the 2026-11 audit of 66 agent-maintained Conduit board cards (intent overwritten by
build reports). `design-foundation` and `design-iterations` came from the 2026-11 owner-judged
UX A/B on Conduit (Intent skills vs none: a tie; detailed briefs made every run converge).
`as-built-design-review` came from the 2026-12 Conduit audit (the audit checks fidelity and
may not judge the design) and a no-skill baseline on that record: a good review with no
drivers, a rebuilt graph, hotspots judged from outlines, no options and no challenge.
`harness-retro` came from the 2026-12 Conduit unreviewed-UI retro and a no-skill baseline
on it (the note taken as fact, no agreed problem statement, options from recall only),
with a project retro skill as the model for transcript mining.

## The friction log

Every session on this machine logs user frustration to `~/projects/agentic-lab-evidence/friction/` (one file
per incident, `status: open`, indexed in `INDEX.md`) and carries on with its work. It
does not investigate. **This lab is where the log is reviewed**, when the user asks or
before designing or changing a skill or harness rule.

Review it with the `harness-retro` skill: evidence from the transcripts, a problem
statement agreed with the user, then options from this repo's research, a web lookup
and the session's own knowledge, each with its kind, change type, home, enforcement,
effort and risk. The retro proposes; a chosen skill change goes through the pipeline
above with the entry as RED evidence. Recurring causes across entries are the input
for new harness rules.

## Skills: structure, house style, and dual location

Each skill is `skills/<skill-name>/SKILL.md` (+ optional `references/`) with YAML
frontmatter (`name`, `description`, `allowed-tools`). Match the house style:

- `description` starts with **"Use when…"** — triggering conditions and keywords
  only, never a workflow summary.
- Body sections: Overview/core principle → When to use / When NOT to use → **Hard
  rules** → numbered Steps → reference tables (rubrics) → Common mistakes →
  Gotchas → Reference files.
- **Language-agnostic methodology, not bundled tooling.** Detect the stack; look up
  current tools rather than hardcoding a toolchain.
- **No product, tool, or model names in the SKILL.md body.** Say "the gate command",
  "the judgment tier". Concrete names live only in `references/` files.
- **Pluralist, anti-over-engineering.** Over-production (a stage restating the
  previous stage's artifact) is a defect equal to under-structuring; triage with
  SKIP / LITE / FULL tiers.
- **Cross-cutting canon is worded identically wherever it appears** (gate integrity,
  done-claim gate, evidence rules, model-tier rule, script-over-manual, learnings
  tags, concurrency hygiene, over-production, settled decisions, and the writing-voice
  tells shared by `humanize-writing` and `layered-brief`). Copy, don't
  paraphrase — one search must find every copy.
- **No "Provenance" sections. Single-purpose skills never name sibling skills.**
  Exception: orchestrator-class skills (`autonomous-build-loop`,
  `create-project-plugin`) compose the others and MUST name them.

**Dual location — keep in sync manually.** The repository copy under `skills/` and
the *live* copy under `~/.claude/skills/<name>/` are independent files:

```bash
cp -r skills/<name> ~/.claude/skills/   # after any edit; both copies must match
```

When asked to "update the skill," update **both** copies unless told otherwise.

## Operating notes

- This is a public GitHub repo (`origin`). Git history is public — removing a file
  in a new commit does not erase it from history.
- Throwaway artifacts (test design docs, GREEN scratch repos, subject outputs) go to
  the OS temp dir, never the repo.
- **No other project's documents in this repo.** Run reports, audit and design
  review outputs, PRDs and anything else that describes another project live in that project's
  own repo. The private evidence repo `~/projects/agentic-lab-evidence/` holds two things
  only: `friction/` (what went wrong, logged by every session) and `retros/` (what this lab
  found when it looked). Commit and push there after writing. `docs/` is git-ignored here
  as a safety net.
- Field evidence lives in `G:\awby\projects\vega-life-os` (the worked example) and
  `G:\awby\projects\conduit`; re-read their `docs/runs` before improving a skill.
