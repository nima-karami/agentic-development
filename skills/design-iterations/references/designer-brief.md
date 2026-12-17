# Designer brief template

One copy per designer; only the direction line differs.

```markdown
# Design round: <target> · <ux|ui> · direction <n> of <count>

## Your direction
<the one-line mechanism (UX) or character (UI) for this designer only>

## Read
- UX.md (sections: register entry for <target>, places, flows, rules, words)
- UI.md (UI rounds only)
- The product itself, read-only: <paths to code / running app / screenshots of today>
- <UI rounds: the approved UX direction's screens and README>

## Do not read
Other designers' folders, earlier rejected rounds, design specs or tickets that
contain layouts, and repository history that holds design work.

## Draw
<screens> moments, the same for every designer:
1. <moment> 2. <moment> 3. <moment>
Each as a full <frame, e.g. 1440×900 window> with real content from the product
(names, data, copy), never placeholder text.
- UX round: start every screen from `<round>/frame.html`; change only the free
  regions (<list>). Use only `wireframe.css` classes; inline styles for layout
  only; no `<style>`, other CSS, fonts, images or SVG. Run
  `kit-lint.py --frame <round>/frame.html screen-*.html` until it passes.
- UI round: UI.md tokens and components; keep the approved structure exactly.

## Deliver to <round folder>/d<n>-<short-name>/
- screen-1.html … screen-<screens>.html
- shots/screen-1.png … at the frame size, no annotations showing
- README.md, at most 12 lines: the direction in 2–3 lines, one line per screen,
  and any decision you made that the owner should know about.

## Check before finishing
Render every screen headless, look at each image, fix unreadable, overlapping or
clipped text. Never open a visible browser window.
```
