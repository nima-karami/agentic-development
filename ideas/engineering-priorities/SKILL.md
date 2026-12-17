---
name: engineering-priorities
description: Use when a project needs its engineering quality priorities set before architecture or audits — "what do we care about technically", "quality attributes", "non-functional requirements", "NFRs", "rank performance vs security vs cost", "engineering priorities", "quality profile", "what are the -ilities for this project", "set the bar for reliability / privacy / accessibility / operability".
allowed-tools: Read, Glob, Grep, Write, Edit, AskUserQuestion
---

# Engineering Priorities

Decide, once per project, what matters from an engineering point of view and in what
order: performance, security, reliability, cost, privacy, accessibility, operability
and the rest. Each priority becomes a testable scenario, and each comes with the
constraints that bind it and the things the project will explicitly not pursue. The
architecture cites this doc; audits and the gate read it too.

## Core principle

Agents treat quality attributes as a checklist to optimise all at once, write them as
adjectives ("fast", "secure"), and fill missing numbers from their priors. The result
is a gold-plated small tool or an unexamined product. The fix is three moves the
owner controls: **rank** (a top three that wins trade-offs), **scenario** (each
priority stated so a test or monitor can check it), **exclude** (what the project
will not spend effort on). The agent drafts all three; the owner decides them.

This doc exists separately from the architecture because the ranking has to be fixed
before options exist (otherwise it gets rationalised to fit the chosen design) and
because audits, budgets and checks need it whether or not an architecture doc is
written.

## When to use

- A new project has a brief and needs its engineering bar set before design.
- An audit or design needs a quality profile and none exists.
- Priorities changed (new users, new data, a new market) and the old ranking no
  longer holds.

## When NOT to use

- **Choosing components or technology.** That is the architecture; it consumes this.
- **One feature's acceptance criteria.** That is a spec.
- **A throwaway prototype.** It has no engineering bar on purpose.

## Hard rules

- **The owner ranks.** The agent proposes a ranking with a reason per position; the
  owner confirms or changes it. Unattended: the ranking is marked `not confirmed` and
  listed under Decisions Needed.
- **Rank, don't list.** A strict order for the top three to five. Ties are not
  allowed among them. Everything else is either a guardrail (a floor that must hold,
  not optimised) or a non-goal.
- **Every priority is a scenario:** source, stimulus, environment, response, measure.
  An adjective with no measure is unfinished.
- **Never invent a threshold.** A measure the owner or evidence did not give is a
  blank (`p95 ≤ __ ms`) with status `owner to set`. A published external baseline may
  be proposed only with its source and date. A missing number lowers confidence; it
  never drops the priority or lowers the bar.
- **Constraints are decisions already made**, by the owner or the world (platform,
  sign-in, regulation, budget, team skills). Preferences are not constraints.
- **Non-goals are explicit.** Each one names the attribute, what will not be done, and
  the trigger that would reopen it ("no multi-region until a paying customer outside
  the region").
- **Every scenario names how it will be checked:** a gate check, a runtime monitor, or
  a review item, in that order of preference.
- **Over-production is a defect.** Triage before producing. A stage whose artifact
  would restate the previous stage's artifact at lower fidelity is skipped and the
  skip recorded.
- **Settled decisions travel forward and are never re-litigated downstream.** A
  downstream stage that finds a settled decision genuinely broken says so and
  re-locks with the user (or, unattended, records a `Decisions Needed` item); it
  never silently adapts.

## Steps

1. **Read** the brief (goals, users, constraints, success measures) and any spike
   notes. Extract every quality word and every number, with its source.
2. **Sweep** the attribute list (`references/attributes.md`) as an omission check,
   not a to-do list. For each, decide: candidate priority, guardrail, non-goal, or
   not applicable, with a one-line reason.
3. **Triage.** LITE for a small internal tool (top three, 3–5 scenarios, one screen).
   FULL for external users, money, personal or health data, or stated service levels
   (top three to five, up to about 10 scenarios, two screens).
4. **Ask, once.** The proposed ranking with reasons, the blanks that matter most, the
   constraints you inferred, and the proposed non-goals. Each with a recommended
   answer. Unattended: never ask; record each as a Decisions Needed entry and
   continue.
5. **Write the scenarios** for the ranked priorities and guardrails. Each gets an ID
   (`Q-n`), its blanks, and its check type.
6. **Trade-offs.** For each pair of top priorities that pull against each other, one
   line: which wins and where (per subsystem if it differs).
7. **Write** `docs/architecture/priorities.md` (or the project's location) from
   `references/template.md`, then the handoff block.

## Handoff

Emit once, as the last thing written:

```
PRIORITIES: <path>
TIER: LITE|FULL
RANKED: <attr> > <attr> > <attr>
SCENARIOS: <n> (blank measures: <n>)
CHECKS: gate <n>, monitor <n>, review <n>
CONFIRMED: owner <date> | not confirmed
DECISIONS_NEEDED: none | <n> (highest: high|normal)
```

## Common mistakes

- **Everything is priority one.** Security, performance and reliability all "high"
  means nothing wins a trade-off.
- **Enterprise bar on a small tool.** Multi-region, a formal threat model and load
  tests for a 40-person internal app. Make most attributes guardrails or non-goals.
- **Forgetting cost and operability.** Who runs it, who gets paged, what it costs per
  month, are priorities too, often the top ones for a small team.
- **Accessibility decided by habit.** Any user-facing interface gets at least a
  guardrail; whether it is a ranked priority is the owner's call.
- **Hedged numbers.** "~200 ms", "e.g. 99.9%" are invented. Leave the blank.
- **Designing here.** "Use a cache", "add a queue" are architecture. State the
  scenario; let the design answer it.

## Gotchas

- The same code is fine or broken depending on this doc. Write the load, data and
  stakes facts even when they are `unknown`; downstream judges read them.
- Privacy and security are different priorities: one is about who may see data at
  all, the other about keeping attackers out.
- A non-goal is not "later". Later items go in the brief's release boundary.

## Reference files

- `references/template.md` — the doc skeleton.
- `references/attributes.md` — the omission sweep, one question per attribute.
