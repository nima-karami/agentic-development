---
name: design-iterations
description: Use when a product or feature needs several design directions to choose from — "give me 3 / 4 / 5 design options", "iterate on this screen", "explore different flows for X", "draft the UX for this feature", "now style the chosen wireframe", "another round", comparing design directions blind.
argument-hint: "[target] [count=3] [round=ux|ui] [screens=3] [from=<round/direction>] [brief=<path>] [tool=html|canvas|figma|pencil]"
allowed-tools: Read, Write, Edit, Bash, Glob, Grep, Agent
---

# Design Iterations

Produce `count` design directions for a target, in a UX round (structure and
flow, grayscale) or a UI round (styling one approved structure). The owner
picks.

## Arguments

Free-form is fine ("4 options for the queue, UX only"); map it to these.

| Argument | Meaning | Default |
|---|---|---|
| `target` | feature, flow, screen or ticket | required; ask if missing |
| `count` | number of directions, 2–6 | 3 |
| `round` | `ux` or `ui` | `ux`, unless `from` names an approved UX direction |
| `screens` | moments per direction, the same for all | 3 |
| `from` | a chosen direction to refine | none |
| `brief` | extra context file | none |
| `tool` | where to draw (`references/tools.md`) | `html` |

## Rules

1. Needs UX.md (and UI.md for a UI round). If missing, stop and say so.
2. UX rounds look identical across designers, so styling can't reveal who made
   what. Every screen starts from a copy of the project's `design/kit/frame.html`
   and uses only `wireframe.css`: no `<style>`, no other CSS, fonts or images,
   inline styles for layout only. The lead names the free regions; all other
   locked regions stay byte-identical. `kit-lint.py --frame` must pass.
   UI rounds: keep the approved structure and flow exactly; a structural change
   needs a UX round.
3. Directions differ in mechanism (UX) or character (UI), never in cosmetics.
   Write one line per direction first; merge lines that differ only in
   placement or labels. Use `references/directions.md`.
4. Designers get only: the target, UX.md (UI.md for UI), the product, the
   moments, their direction line. Never a spec or ticket that already contains
   layouts or another designer's work.
5. One fresh designer per direction, in parallel, none seeing the others.
6. Don't rank or recommend. The owner judges on a blind comparison page.
7. See what you design. Every screen is rendered headless and looked at
   (`references/tools.md`, "See it") before it counts; designers fix what they
   see before handing over.
8. Write the owner's verdict to the round folder and as decisions in UX.md
   (UX round) or UI.md (UI round). Don't reopen it in later rounds.
9. A chosen UI direction leaves a reference behind: one image per screen and
   state, saved in the project's repository under `design/reference/<target>/`
   and named by screen and state. The build is planned and checked against
   those files. A link to the comparison page is not a reference.

## Steps

1. Load UX.md (and UI.md). Find the target's register entry; if there is none,
   ask for frequency, importance, trigger and input.
2. Pick `screens` moments (usually: arriving, the core action, an edge case).
   Copy `frame.html` into the round folder and remove the `wf-locked` markers
   only around the regions the target may change.
3. Write `count` direction lines.
4. Write one brief per designer from `references/designer-brief.md`.
5. Dispatch the designers in parallel.
6. Run `kit-lint.py --frame <round>/frame.html` (UX rounds) and the render
   check, and look at every screen image yourself. Check: all moments present,
   right size, UI rounds structurally unchanged. Send failures back once.
7. Build the comparison page (`compare-page.py` from a manifest) and give the
   owner the link, with each direction's one line.
8. Record the verdict (rule 8), save the reference images for a chosen UI
   direction (rule 9), and name the next round: refine, mix, or UI.

## Reference files

- `references/directions.md` — axes that make directions different.
- `references/designer-brief.md` — the designer brief.
- `references/tools.md` — drawing tools and how to use each.
- `references/wireframe.css` (locked kit), `references/kit-lint.py`, `references/render-check.mjs`, `references/compare-page.py` — the tools.
