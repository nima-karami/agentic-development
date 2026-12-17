# Batch brief and layout

The batch sits beside the spec and design, in the project's plan location. With no
convention, use `docs/batches/<YYYY-MM-DD>-<slug>/`.

```
<batch-dir>/
  brief.md           # this file
  cards/<lane>.md    # one per lane
```

Contracts are committed at their real paths in the source tree, in the same commit.

## brief.md

```markdown
---
batch: 2026-11-16-event-feed
spec: docs/specs/event-feed.md          # or "skipped: small task"
design: docs/plans/event-feed.md        # or "skipped: small task"
quick_gate: npm run verify:quick        # from the repo, not from memory
full_gate: npm run verify
build_skill: <path to the build skill file builders follow>
---

## Goal
<one sentence>

## Waves
<pasted from the card check output>

## Contracts
<path: what it pins, producer lane, consumer lanes>

## Every lane
- Work only in your worktree; write only the paths your card owns.
- Red test first; your card's named check, then the quick gate.
- Commit your owned paths on your lane branch. Never merge, push to main, or change a
  contract; ask in your report instead.
- Close every browser, server or app you start, and confirm by process scan.
- End with the build handoff block (BUILD / GATE / RUNTIME_PROOF / DEVIATIONS /
  LEARNINGS) as the last thing you write. The spine reads it; nothing else counts.

## Settled decisions
<one line each; not to be re-opened by a lane>
```
