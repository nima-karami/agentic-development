# Tools

Concrete names live here, not in SKILL.md. Look up current versions before use.

## Media (Claude surfaces)

| Need | Use |
|---|---|
| Reader acts now | The chat or terminal reply: layers 1–2, then a link |
| Text people will keep editing or commenting on | A Claude Docs document (or the project's doc base, such as Notion) |
| Visuals, zoom, collapsible depth, interaction | A Claude HTML artifact, or a self-contained `.html` file |
| Spatial arrangement, boards, mockups | A canvas / whiteboard artifact |

When an artifact or doc tool has its own design guidance or skill, load it for the
look; this skill still decides order, tags and review.

## Diagrams

| Need | Tool |
|---|---|
| Graphs with more than a few boxes (auto layout, fewer crossings) | Graphviz (`dot`), ELK (elkjs), or Mermaid with the ELK renderer |
| Sequence diagrams | Mermaid `sequenceDiagram`, or PlantUML |
| State diagrams | Mermaid `stateDiagram-v2`, or Graphviz |
| Small, hand-tuned diagrams (no more than about 6 boxes) | Inline SVG |
| Charts | Follow the data-visualization guidance available in the session; Vega-Lite, Observable Plot or hand-written SVG |
| Mockups | HTML and CSS at real size, or a canvas artifact |
| Pan and zoom | The snippet in `visual-review.md`; for heavy use, `svg-pan-zoom` |
| Short animations | CSS or SVG animation with a pause control; a GIF only for a recording of real UI, captured from a headless browser |

Mermaid renders in the browser: give `render-check.mjs` a longer `--wait` so the
check runs after rendering. In documents that render Mermaid themselves, check the
rendered result, not the code block.

## Running the check script

`render-check.mjs` needs Node, `playwright-core` and a Chrome or Chromium binary.
It always runs headless; never open a visible browser window for checks.

```bash
tmp=$(mktemp -d) && cd "$tmp" && npm init -y >/dev/null && npm i playwright-core
cp <skill-dir>/references/render-check.mjs .
node render-check.mjs /path/to/page.html ./out            # exit 1 on any failure
CHROME_PATH=/path/to/chrome node render-check.mjs page.html ./out --wait=4000
```

Output: `desktop-light-page.png`, `phone-dark-visual-0.png` and so on, plus
`metrics.json` with, per visual, the smallest label height in px, overlapping
label pairs, clipped labels, whether it sits in a zoom container, and how much of it
is in view when it sits in a sideways-scroll box.
Review the screenshots yourself, then send one per visual to the cold reader.

For a Markdown document with Mermaid, render it to HTML first (any Markdown
renderer plus the Mermaid script), then run the check on that.
