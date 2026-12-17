---
name: task-card
description: Use when creating, writing, sizing, moving, or closing a task card on a work board shared by humans and agents — "make a card for this", "file a bug", "put this on the board", "pick up the next card", "move it to review / needs you / done", splitting a card that is too big, attaching a spec or report to a card, or an unattended loop reading and updating cards. Triggers - unit of intent, task card, ticket, backlog item, definition of ready, card got overwritten, intent lost by the time it shipped.
allowed-tools: Read, Glob, Grep, Write, AskUserQuestion
---

# Task Card

A card is the single source of truth for **why** a piece of work exists. Its body is
the human's **Intent** and nothing else. Everything an agent writes — the spec, the
diagnosis, the options, reports, proof — is a **linked doc** or a comment. Agents never
write the card body.

## Core principle

Agents already write plausible cards. Their real failures, from a field record of 66
agent-maintained cards, are:

1. **The intent is overwritten.** The body is rewritten at every status change, so by
   the time a card ships its intent has become a build report. A fix log keeps what
   the fix did, not what was wrong or why it mattered.
2. **Nothing marks which part is intent, which is spec, which is status.** A card
   waiting for sign-off reads as a pitch; a bug reads as a fix log.
3. **Cards are not sized.** Work too big for one session sits on one card, with a
   checklist inside standing in for real child cards.

So this skill's job is **a hard boundary between the human's card and the agent's
docs, a ready rule, and a size rule** — not teaching how to write a spec. The spec's
own structure belongs to the spec stage.

## When to use

- Creating a card from a request, an idea, a bug report, or a question.
- An agent attaching a spec, diagnosis, options, or report to a card; moving a card
  between statuses; closing it.
- A card is too big for one session and must be split.

## When NOT to use

- Writing the spec itself — the spec stage owns its structure. This skill says where
  the spec goes and when it is approved, not what is in it.
- Planning or building the work. The plan is ephemeral and never lives on the board.
- Personal todos that no agent will touch.

## The card and its docs

Four types. The card body holds the human's piece; the agent's piece is a linked doc.

| Type | Card body (human) | Linked doc (agent) |
|---|---|---|
| **Feature** | **Intent** — a short paragraph: what and why | **Spec** doc — produced by the spec stage, in its own structure |
| **Bug** | **Intent** — what is wrong and what was seen | **Spec** doc holding the diagnosis — repro, expected vs actual, root cause and fix, a regression test as the done check |
| **Task** | **Intent** — what should change and why | **Spec** doc only when a line or two of done check is not obvious from the Intent |
| **Decision** | **Intent** — the question and what it unblocks; later **Decision**, one line | **Spec** doc holding the options — each option, its trade-off, a recommendation |

Doc kinds: **Spec** (what to build), **Report** (evidence of what happened: QA, runs,
research), **Note** (anything else worth showing the human). A doc may carry images and
recordings and may link to several cards.

Card properties: type, status, size, project, priority, key, owner, release,
parent/child links, linked docs. The binding file maps these to the store.

## Hard rules

- **Agents never write the card body.** Not to draft, tidy, update, summarize, or
  append. An agent writes card properties, card comments, and docs — nothing else. When
  a human gives the intent in conversation and no card exists, the agent creates the
  card with the human's words verbatim as the Intent, and does not touch the body again.
  Only the filing instruction itself ("put it on the board", "card for…") is left out;
  nothing else is trimmed, reworded, or recased.
- **Status, proof, and progress never go in the card body.** Short updates, hand-off
  notes, and the reason for a move go in the card's comments. Anything longer — a QA
  record, a run report, research — is a Report doc linked to the card.
- **One spec doc per card.** The agent's spec, diagnosis, or options for a card live in
  one Spec doc, revised in place until approval. It does not restate the Intent and has
  no summary header above the spec stage's own structure.
- **Over-production is a defect.** Triage before producing. A stage whose artifact
  would restate the previous stage's artifact at lower fidelity is skipped and the skip
  recorded.
- **Size before ready.** **S** is well under one session. **M** is one session or one
  reviewable change. **L** is too big: split it into child cards, each independently
  shippable, before it can be ready. A checklist inside a card or a doc is not a split.
- **Ready means:** Intent present, the spec doc written where the type needs one, size
  S or M, no open questions, and no unfinished card it depends on. An `ASSUMED`
  premise the build depends on is an open question, not a note for the builder. A card
  that needs another unfinished card is blocked, with the blocker linked. Only ready
  cards enter the to-do column; only to-do cards get picked up.
- **Spec content never goes in a comment.** A task may skip the spec doc only when its
  done check follows from the Intent alone. If stating the done check takes a design
  choice, that choice goes in a spec doc and through the approval gate.
- **Approval gate.** An S card goes to to-do on its own. An M card goes to the human
  for approval of its spec doc. Any card whose spec doc has open questions goes to the
  human, whatever its size. The comment on the move says which: "spec ready for
  approval" or the open questions.
- **A done card is a record.** At close, add **Deviations** to the end of the spec doc
  only if something shipped differently, link the report doc if there is one, and set
  the release. The report and the close comment point to the Deviations; they do not
  restate them. After that neither the card nor its spec doc is edited. A later change
  is a new card whose comment and spec doc link the done card — the human's wording
  mentioning it is not a link.
- **Lasting contracts live in the repository.** When a spec defines an interface,
  schema, or rule the code depends on, the contract is written into the repository and
  the spec doc links to it.
- **Keys are allocated, not guessed.** Read the highest key for the project, add one,
  and read again immediately before writing; on a collision, take the next free key.
- **No store, no card.** If the store cannot be read, stop and say so. Never act on a
  remembered or guessed card.
- **Settled decisions travel forward and are never re-litigated downstream.** A
  downstream stage that finds a settled decision genuinely broken says so and re-locks
  with the user (or, unattended, records a `Decisions Needed` item); it never silently
  adapts.

## Steps

**1. Create.** Pick the type from the request. Create the card from that type's
template with the human's words as the Intent. Set type, project, and key; leave size
empty. Status: backlog. If the request is several independent outcomes, make several
cards.

**2. Write the spec doc.** Feature: hand the Intent to the spec stage; its output is
the Spec doc. Bug: measure the repro before writing a root cause; an unmeasured cause
is marked `ASSUMED`. Task: only when needed. Decision: options, trade-offs,
recommendation, inside the timebox the Intent gives. Link the doc to the card.

**3. Size and split.** Set S, M, or L from the spec doc, not the Intent. A Decision
card is S unless the analysis itself needs a session. An L card becomes a parent:
create one child card per shippable outcome and link them. When the children share a
foundation, the foundation is the first child and the others are blocked on it. A
child's Intent is one verbatim quote of the parent's sentence it serves — never
phrases stitched together. Write spec docs only for the children that are unblocked;
the rest stay in backlog, roughly sized, until the decision they wait on lands. The
parent keeps its Intent and gets no spec doc.

**4. Route.** Apply the ready rule and the approval gate. Comment the reason for any
move to the human.

**5. Work.** Moving through development and testing changes only the status. Progress
goes to comments; evidence goes to a Report doc.

**6. Close.** Deviations if any, report linked, release set, status done. Fetch the
card once more and confirm its body is byte-for-byte what it was at creation.

## Handoff

End every card operation with this block, so a loop can parse it:

```
CARD: <key> <link>
TYPE: feature|bug|task|decision
SIZE: S|M|L|unset
STATUS: <status>
DOCS: <spec link> [, <report link> …] | none
NEXT: build | human: <what is needed> | split | none
```

## Common mistakes

- **Rewriting the card at each status change.** The single defect that destroyed the
  intent on every shipped card in the field record. A status change touches the status
  property and the comments only.
- **Putting a proof report on the card.** "Built and green" is a comment; a QA record
  is a Report doc.
- **"Improving" the human's intent.** Verbatim. The human reviews intent, not prose.
- **A checklist instead of a split.** Sub-tasks inside an L card hide work from the
  board and from review.
- **A pitch instead of a spec.** A card waiting for approval has a spec doc and its
  open questions; it does not argue for itself.
- **Editing a done card or its spec.** They are the record of what shipped. Open a new
  card.

## Gotchas

- **Children quote, they don't paraphrase.** A child's Intent quotes the parent's line
  it serves, so the trail back to the human's words survives the split.
- **A Decision card is done when the decision is recorded** on the card by the human
  and the cards it unblocks link to it — never when code ships.
- **Docs outlive cards.** A report or note may serve several cards; link it to each
  rather than copying it.

## Reference files

- `references/notion-binding.md` — property, status, template, and docs mapping for a
  Notion task database.
