---
name: project-setup
description: Use when starting a new project from an idea and everything that happens once, before the first feature, has to be done in order — "set up a new project", "kick off this product", "start a project from scratch", "from idea to first feature", "project kickoff", "greenfield", "PRD then prototype then architecture then repo", "get this project ready to build features".
allowed-tools: Read, Glob, Grep, Write, Edit, Bash, Agent, Skill, AskUserQuestion
---

# Project Setup

Conduct the once-per-project flow from an idea to a repository ready for its first
feature: brief, spike, engineering priorities, architecture, repository. Each stage
belongs to its own skill; this one runs them in order, right-sizes them, routes their
handoff blocks, and hands off to `feature-delivery`.

Two principles shape the order. **Learn before you formalize:** the spike runs before
the architecture is written. **Automate before you legislate:** standards end up as
checks in the repository, not prose in a doc.

## When to use

- A new product or tool, starting from an idea or a rough brief.
- A project whose setup was started and stopped part-way (resume from the record).

## When NOT to use

- **A feature in an existing project.** That is `feature-delivery`.
- **An existing codebase that needs its gate hardened.** Use `solidify-repo` directly.
- **A one-off script or throwaway.** No setup is the right setup.

## The flow

| # | Stage | Invoke | Capture | Runs when |
|---|---|---|---|---|
| 1 | Brief | `product-brief` | `BRIEF / TIER / UI / RISKIEST_ASSUMPTION / DECISIONS_NEEDED` | always |
| 1b | Design standards | `design-foundation` (scope=product) | its two docs and open questions | `UI: yes`; runs beside 2–5, independent of them |
| 2 | Spike | `spike` | `SPIKE / QUESTION / RESULT / CODE / BRIEF_CHANGES / DESIGN_INPUTS` | `RISKIEST_ASSUMPTION` is not `none` and an experiment could change a decision |
| 2b | Brief update | `product-brief` (update) | new `BRIEF:` version | `BRIEF_CHANGES > 0`, owner approves each change |
| 3 | Priorities | `engineering-priorities` | `PRIORITIES / TIER / RANKED / SCENARIOS / CHECKS / CONFIRMED` | always (LITE for small tools) |
| 4 | Architecture | `system-design` | `DESIGN / TIER / MODULES / DECISIONS / SPIKES / CONFORMANCE_RULES / BRIEF_CHANGES` | always; may return SKIP |
| 4b | Design review | `architecture-critic` | its verdict and findings | `DESIGN` tier FULL |
| 4c | Brief update | `product-brief` (update) | new `BRIEF:` version | the design's `BRIEF_CHANGES > 0`, owner approves |
| 5 | Repository | `repo-bootstrap` (new repo) or `solidify-repo` (code already exists) | `BOOTSTRAP / TIER / GATE / CHECKS / DEPLOY / SMOKE` | always |
| 6 | Hand off | `feature-delivery` | — | setup record complete |

## Right-sizing

| Project | Brief | Spike | Priorities | Architecture | Critic | Repo |
|---|---|---|---|---|---|---|
| Small internal tool, known tech | LITE | skip, recorded | LITE | LITE or SKIP | skip | LITE |
| Small tool, one unknown (an API, a platform limit) | LITE | yes, one question | LITE | LITE | skip | LITE |
| Product: external users, money or personal data | FULL | yes | FULL | FULL | yes | FULL |
| Several teams or deployables | FULL | yes, possibly several | FULL | FULL | yes | FULL |

Pick the smaller row when unsure. A skipped stage is recorded with its reason.

## Hard rules

- **Compose, don't reinvent.** Each stage names the skill to invoke. Calling it is
  mandatory — do not hand-roll a brief, a spike, a priorities doc, an architecture or
  a repository setup you have a skill for. Invoking a skill's name is not following
  it: capture its handoff block and route it, or the composition is fiction.
- **Order is fixed: brief → spike → priorities → architecture → repository.** No
  architecture before the spike reports (or is skipped with a reason); no repository
  before the architecture names the stack and deploy target.
- **The owner approves the brief, the ranking and the architecture's significant
  decisions.** These are the three owner gates. Changes a later stage proposes to an
  earlier document go back to the owner and into that document's next version; no
  stage edits an approved document silently.
- **Spike code never reaches the repository.** `CODE:` must read `deleted`, or `kept`
  with the owner's approval; anything else blocks stage 4.
- **Open decisions travel.** Every stage's Decisions Needed entries are copied into the
  setup record; a `high` entry blocks the stage that depends on it until the owner
  answers (interactive) or is carried to the handoff (unattended).
- **Over-production is a defect.** Triage before producing. A stage whose artifact
  would restate the previous stage's artifact at lower fidelity is skipped and the
  skip recorded.
- **Settled decisions travel forward and are never re-litigated downstream.** A
  downstream stage that finds a settled decision genuinely broken says so and
  re-locks with the user (or, unattended, records a `Decisions Needed` item); it
  never silently adapts.
- **Unattended: never ask.** Pass every stage skill the unattended signal; owner gates
  become Decisions Needed entries with conservative defaults, and the handoff says
  setup is `provisional`.

## Steps

1. **Start the record.** Write `docs/setup.md` (or the project's location): the idea in
   the owner's words, mode (interactive or unattended), and the tier row chosen with a
   one-line reason. Re-read it before every stage; it is the source of truth on resume.
2. **Brief.** Invoke `product-brief`. Record its block. If `UI: yes`, start
   `design-foundation` now; it needs only the brief.
3. **Spike.** If the riskiest assumption can be tested, invoke `spike` with it. Route
   `BRIEF_CHANGES` back through `product-brief` with the owner. Pass the note to
   stages 3 and 4.
4. **Priorities.** Invoke `engineering-priorities` with the brief and spike note.
5. **Architecture.** Invoke `system-design` with brief, priorities and spike note. On
   FULL, invoke `architecture-critic` on the result; route REVISE findings back to
   `system-design` once, then to the owner. Spikes the design lists are not run here;
   they go to the record as open items unless the owner asks for one now.
6. **Repository.** Invoke `repo-bootstrap` with the design, priorities and brief
   constraints (or `solidify-repo` when real code already exists).
7. **Check the record.** Every stage has a block or a recorded skip; every
   `high` decision is answered or carried; the gate is green and the hello world was
   observed deployed.
8. **Hand off** to `feature-delivery` with the record path and the block below.

## Handoff

```
SETUP: <path to setup record>
STATUS: ready | provisional | blocked: <stage>
BRIEF: <path> v<n>
UI_STANDARDS: <paths | n/a>
SPIKE: <note path | skipped: <reason>>
PRIORITIES: <path>
DESIGN: <path | inline>
REVIEW: PROCEED|REVISE|skipped
BOOTSTRAP: <repo>@<sha>   GATE: pass|fail <exit code> <command>
DECISIONS_NEEDED: none | <n> (highest: high|normal)
```

## Common mistakes

- **Architecture first** because the owner asked for "the design" on day one. Run the
  brief, and the spike if one is warranted, first.
- **Running every stage at FULL** for a small tool.
- **Treating the critic's verdict as a gate.** It is advice for the owner.
- **Design standards waiting on engineering.** They need only the brief; start them
  early.
- **Writing feature specs here.** The first feature belongs to `feature-delivery`.

## Gotchas

- `feature-spec` is not part of setup; it is the first stage of feature work.
- If the spike refutes the brief's central assumption, stop and take it to the owner
  before priorities; the project may change shape.
- Where the project keeps product documents outside the repository (a docs tool), the
  record links them rather than copying them.
