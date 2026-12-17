---
name: product-brief
description: Use when a new product, tool or project needs its intent written down before anything is prototyped or designed — "write a PRD", "product brief", "one-pager", "what are we building and for whom", "scope this product", "define success criteria", "turn this idea into a brief", a project kickoff with no written problem, users, scope or success criteria.
allowed-tools: Read, Glob, Grep, Write, Edit, AskUserQuestion
---

# Product Brief

Write one page that fixes the owner's intent: the problem, who it is for, what is in and
out of scope, how success will be judged, and the riskiest assumptions. Everything
after it (the prototype, the engineering priorities, the architecture, the specs)
traces back to this page.

## Core principle

An agent writes a fluent brief on its own. What goes wrong is what it fills in:
invented users, invented targets ("increase engagement 20%"), a solution stated as the
problem, boilerplate that would fit any product, and scope nobody asked for. The
owner's decisions are what make a brief worth having, so this skill's job is to get
those decisions from the owner, mark everything else as inference, and stop at one
page.

## When to use

- A project starts with an idea and nothing written about problem, users, scope and
  success.
- An existing brief is missing one of those, or needs updating with what a prototype
  taught.

## When NOT to use

- **A single feature inside an existing product.** That is a feature spec.
- **How it will be built** (components, stack, data model). Later stages decide that;
  the brief stays at what and why.
- **A brief the owner already approved and nothing new has been learned.** Use it as
  is.

## Hard rules

- **One page.** About 60 lines of content for a small tool, never more than about
  120 for anything. The cap is a cap, not a target.
- **The owner decides the outcome, the target users, the non-goals, the constraints and
  appetite, and every number.** The agent drafts wording, candidate users, candidate
  measures and candidate risks, each marked as a proposal.
- **Never invent a user, a metric target or a fact about customers.** A success
  measure without an owner-given target is written as `target: owner to set` or
  `baseline: measure first`. Every number carries its source.
- **The problem section names no solution.** "Users need a dashboard" is a solution.
  State the job and what people do today instead.
- **Every scope-in item traces to the problem or an outcome.** Anything else is cut or
  goes to out of scope.
- **Label every load-bearing line** `[owner, date]`, `[evidence: pointer]` or
  `[assumption]`.
- **Over-production is a defect.** Triage before producing. A stage whose artifact
  would restate the previous stage's artifact at lower fidelity is skipped and the
  skip recorded.
- **Settled decisions travel forward and are never re-litigated downstream.** A
  downstream stage that finds a settled decision genuinely broken says so and
  re-locks with the user (or, unattended, records a `Decisions Needed` item); it
  never silently adapts.

## Steps

1. **Gather.** Read what the owner gave and anything in the repo or linked docs.
   Note what is already decided.
2. **Ask, once, upstream first.** Up to 5–7 questions the brief cannot be written
   without (`references/questions.md`), each with your recommended answer and the
   alternatives. Everything low-stakes goes in one "assumptions I made" list for the
   owner to scan. Unattended: never ask; each question becomes an `[assumption]` with
   the most conservative default and a Decisions Needed entry tagged `high` or
   `normal`.
3. **Draft** from `references/template.md`. Fill only what the owner said or the
   evidence shows; leave the rest marked.
4. **Risks.** List the assumptions the product depends on, sorted by how much they
   matter and how weak the evidence is. Name the riskiest one and the question a
   throwaway prototype could answer about it. If nothing is uncertain enough to
   prototype, say so.
5. **Cut.** Apply the swap test to every sentence: if it would still be true with
   another product's name in it, delete it. Delete persona biographies, market
   history and generic quality lists. Check the line cap.
6. **Gate.** Interactive: present the draft and write it on the owner's go.
   Unattended: write it with Decisions Needed on top.
7. **Write** where the project keeps product documents; `docs/product/brief.md` by
   default. Add a changelog line when updating an approved brief.

## Updating from what was learned

When a later stage proposes a change (a prototype refuted an assumption, the
architecture found a requirement it cannot meet), apply it only with the owner's
approval: change the line, bump the version, and add a changelog line naming the
change and its evidence. Never edit an approved brief silently.

## Handoff

Emit once, as the last thing written:

```
BRIEF: <path or link>
TIER: LITE|FULL               # LITE = small internal tool; FULL = external users, money or sensitive data
UI: yes|no                    # the product has a user interface
RISKIEST_ASSUMPTION: <A-n> <one line> | none
DECISIONS_NEEDED: none | <n> (highest: high|normal)
```

## Common mistakes

- **A target for every goal.** "Reduce support tickets by 30%" with no baseline and no
  owner is invention. Name the measure; leave the target to the owner.
- **Non-goal confused with "not in v1".** A non-goal is something the product will not
  do. Later releases go under release boundary.
- **Asking twenty questions.** Ask only what changes the shape of the product;
  assume and list the rest.
- **Architecture in the brief.** "Built on X with a Y queue" belongs to a later
  stage. A hard constraint the owner set ("must use our existing sign-in") does
  belong, as a constraint.
- **Risks with no test.** A risk that no prototype, measurement or conversation could
  check is a worry, not an assumption.

## Gotchas

- A small tool can have no success metric beyond "the team uses it instead of the
  spreadsheet". A qualitative criterion the owner can check is fine.
- "Users" in an owner's request is often several groups. Name each and say which one
  the product is for first.
- The brief is the only upstream document most later stages read in full. Keep IDs
  stable (`G-n` goals, `S-n` scope, `N-n` non-goals, `A-n` assumptions, `M-n` measures)
  so they can cite them.

## Reference files

- `references/template.md` — the one-page skeleton.
- `references/questions.md` — the owner questions, upstream to downstream.
