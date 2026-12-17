# UI.md template

No flows or screen orders. Extract from the code first; mark new items
`[proposed]`. Published DESIGN.md / style-reference files use this same shape.

```markdown
# UI: <product>

## 1. Character
Two sentences: the visual personality and what it must never feel like.

## 2. Tokens
| Colour role | Light | Dark | Token |
|---|---|---|---|
(surface, raised, text, muted, line, accent, accent-ink, success, warning, danger, focus)

| Type role | Family + fallback | Weight | Size | Line height | Token |
|---|---|---|---|---|---|

Spacing scale · density · radius by element · elevation · motion (and reduced motion)

## 3. Components
Per component: role · anatomy · variants · states (rest, hover, focus, pressed, disabled, selected, error) · do / don't

## 4. Icons and imagery

## 5. Accessibility floor
Contrast, focus, target sizes, colour never the only signal.

## 6. Do's and don'ts

## 7. Decisions
| Date | Decision | By | Why |
|---|---|---|---|
```
