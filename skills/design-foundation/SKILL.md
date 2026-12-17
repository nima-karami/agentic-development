---
name: design-foundation
description: Use when a product or feature needs its design grounded before screens are drawn or styled — "set up design for this project", "draft the UX", "write UX.md / UI.md", "separate the experience from the look", "who is this for and how do they use it", "audit the design against the app", design drift, a project with no design docs.
argument-hint: "[mode=draft|audit|refresh] [scope=product|<feature>] [path=<repo>]"
allowed-tools: Read, Write, Edit, Bash, Glob, Grep, Agent
---

# Design Foundation

Write two documents for the project: **UX.md** (how it works for its users) and
**UI.md** (how it looks). Set up the design tooling.

## Arguments

| Argument | Values | Default |
|---|---|---|
| `mode` | `draft` · `audit` (report where the product differs from the documents) · `refresh` (apply new decisions) | `draft` if there is no UX.md, else `audit` |
| `scope` | `product` or a feature name | `product` |
| `path` | the product's repository or folder | current repository |

## Rules

1. UX.md has no colours, fonts, sizes or pixel values. UI.md has no flows or
   screen orders. Run the split check before handing over.
2. Never invent the users. Get them from the owner or from evidence. Mark
   anything else `[assumption]` and list it as a question.
3. Place every feature by its register entry (below), not by habit.
4. For an existing product, record what it does today (with file pointers)
   before proposing changes.
5. One name per concept, everywhere.
6. Set up the tooling so any agent can see what it designs (render headless,
   screenshot, look), and prove it works once on a sample page.
7. Mark each load-bearing line `[evidence: pointer]`, `[owner, date]` or
   `[assumption]`.

## Steps

1. Find existing design material: UX.md, UI.md, style files, theme or tokens in the code.
2. Read the product: screens, routes, components, copy, settings, styles.
3. Ask the owner the questions in `references/ux-questions.md`, in one batch,
   with your best guess beside each. Unattended: write the guesses as assumptions.
4. Write UX.md from `references/ux-md-template.md`. Use
   `references/ux-principles.md` to choose the product's rules.
5. Write UI.md from `references/ui-md-template.md`. Extract real tokens and
   components from the code first; mark new ones `[proposed]`.
6. Set up `design/` in the project (`references/tooling.md`): copy the locked
   kit, then draw `design/kit/frame.html`, the product's base screen in the kit,
   with each region wrapped in `wf-locked` markers. Render it headless and look
   at it to prove the loop works. Run `kit-lint.py` on it.
7. Run the split check. Hand over the two files and the open questions, most
   blocking first.

**Audit:** steps 1–2, then list each difference: document line · what the
product does · pointer. **Refresh:** apply recorded decisions to both files,
keep the decision log, re-run the split check.

## Feature register

One row per feature in UX.md:

| Field | Values |
|---|---|
| Frequency | constant · several times a session · daily · weekly · rare · set and forget |
| Importance | heart · core · supporting · nice to have |
| Trigger | what is happening when the user reaches for it |
| Input | pointer · keyboard · touch · voice · agent (API or tool call) · none (runs by itself) |
| Arrives unasked | yes (notice, request) · no |
| Cost of a miss | nothing · annoyance · lost work · harm |

## Placement

| Register | Place |
|---|---|
| Heart, constant | Always in view; the layout is built around it |
| Core, several times a session | One action away from anywhere; a keyboard path if input is keyboard |
| Supporting, daily or weekly | In its natural place; never competes with the heart |
| Rare | Findable (search, menu, settings), out of the way |
| Set and forget | Set up once; afterwards only a status, shown when it needs attention |
| Arrives unasked | Interrupts in proportion to urgency; never steals focus from typing |
| Nice to have | Last; cut before it costs the heart space |

## Users change the answer

| User | Design for |
|---|---|
| Expert, e.g. a developer | Density is fine; keyboard paths; little explanation |
| Novice or occasional, e.g. a 60-year-old first-time user | Few choices per screen; large targets; plain words; one path |
| Accessibility needs | Screen reader names, keyboard reach, contrast, captions, no time pressure |
| Impaired or distracted (tired, drunk, on the move) | Forgiving input, undo, confirmation for anything costly, big targets |
| An agent | Stable structure and names, machine-readable state, no hover-only or visual-only meaning |

A product with several user types records which features serve which.

## Reference files

- `references/ux-questions.md` — the owner interview.
- `references/ux-md-template.md` — UX.md skeleton.
- `references/ui-md-template.md` — UI.md skeleton.
- `references/ux-principles.md` — principles to choose rules from.
- `references/ui-principles.md` — visual principles for UI.md.
- `references/tooling.md` — design tools, folder layout, kit, checks.
- `references/wireframe.css` (locked kit), `references/kit-lint.py` (rejects own styling and changed locked regions), `references/render-check.mjs`, `references/compare-page.py` — the tools.
