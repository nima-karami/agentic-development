# Report layout

Write `report.md` in the output directory. The user reads it in one sitting: lead with
the answer, keep table cells to a line or two, and leave the quotes and sources in the
`evidence/` and `research/` files behind links.

```markdown
# Harness retro — <subject>

<date> · tier <SINGLE|BATCH> · entries: <ids> · isolation <independent|sequential>

## In short
<Three or four sentences: what went wrong, what kind of gap it is, the recommended
way to close it, and what stays open.>

## Problem <n>: <one line>

**Status:** confirmed by the user on <date> | unconfirmed

| | |
|---|---|
| What happened | <facts, with a link to the evidence file> |
| What the user said | "<exact quote>" |
| What it cost | <user time, rework, spend, harm shipped> |
| The rule that should have held | <the rule, in one sentence> |
| Where that rule lives today | <file and line, each copy> or "nowhere" |
| Kind of gap | knowledge · enforcement · one-off |
| Reach | one project · one skill · every session |
| Cause | <the single most likely cause, with its evidence> |
| Where the note and the record differ | <or "they agree"> |

### What is already known
- **In the repository:** <findings with anchors; the gap>
- **In the field:** <practice and evidence, each with source and date>
- **Solved, partly solved or open:** <one line>

### Options

| # | Option | Kind | Change type | Where it lives | What enforces it | Effort | Running cost | Risk | Evidence |
|---|---|---|---|---|---|---|---|---|---|

<Which options combine, which exclude each other. If no subtractive, restructuring or
redesign option is viable, one line on why.>

### Recommendation
<The option or combination, the reason, and what it leaves uncovered.>

### Decision
<Chosen: … · Declined: … with the user's reason · Deferred: …>

## Hand-off
<Only when asked: one line per chosen option — the artifact and its owner.>

## Not covered
<Transcripts not found, searches that returned nothing, problems deferred.>
```

## Rules

- A problem section with status `unconfirmed` has no options under it.
- Every row in an options table has all ten cells filled; "none" and "unknown" are
  allowed values, an empty cell is not.
- "Do nothing" appears as a row whenever the cost so far is small.
- "Needs research" is a row, with the research question written under the table.
- The handoff block from the skill ends the report.
