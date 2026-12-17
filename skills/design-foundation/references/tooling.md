# Tooling

## Design tools
| Tool | Use for | Notes |
|---|---|---|
| HTML + `wireframe.css` | UX-round wireframes, in the repo | Default. Versioned, renderable, checkable |
| Claude HTML artifact | Sharing a page or the comparison page | Publish the folder with its images |
| Claude Design canvas (artifact type "Design") | Several screens laid out as artboards to compare or present | New; good for UI rounds and side-by-side boards |
| Claude Whiteboard (artifact type "Whiteboard") | Flow maps, place maps, rough boards the owner rearranges | For UX thinking, not finished screens |
| Figma | Teams that work in Figma; UI rounds and handoff | Via its plugin or MCP connector if installed |
| Pencil (pencil.dev) | Design canvas inside the editor, `.pen` files in the repo | Via its MCP if installed |

Use what the project already uses. Keep UX.md and UI.md as the source of truth
in any tool.

## Locked kit and frame
- `wireframe.css`: sharp corners, no shadows, Arial and Courier only, grayscale,
  black for the primary action and selection. Every UX-round screen uses it and
  nothing else.
- `design/kit/frame.html`: the product's base screen drawn once in the kit. Wrap
  each region in `<!-- wf-locked:NAME -->` … `<!-- /wf-locked:NAME -->`. Rounds
  copy it and unlock only the regions the target may change.
- `kit-lint.py [--frame frame.html] screen-*.html`: fails on `<style>`, other
  stylesheets, non-kit classes, non-layout inline styles, images or SVG, and any
  locked region that changed.

## Folder layout
```
UX.md
UI.md
design/
  kit/wireframe.css, kit/frame.html
  tools/kit-lint.py, render-check.mjs, compare-page.py
  rounds/<date>-<target>-<ux|ui>/
    d1-<name>/ screen-N.html, shots/, README.md
    manifest.json, compare/, verdict.md
```

## Render check
Headless. Needs Node, `playwright-core`, Chrome or Chromium.
```bash
tmp=$(mktemp -d) && cd "$tmp" && npm init -y >/dev/null && npm i playwright-core
node render-check.mjs /path/to/screen-1.html ./out
```

## Comparison page
```bash
python3 compare-page.py design/rounds/<round>/manifest.json design/rounds/<round>/compare
```
Manifest format is in the script's header.

## Split check
```bash
grep -nEi '#[0-9a-f]{3,8}\b|[0-9]+px|\brem\b|font-family|radius|shadow|rgb\(|hsl\(' UX.md
grep -nEi '^#+ .*(flow|journey|onboarding|step [0-9])' UI.md
```
Move each hit to the right file.

## See it (every screen, before it counts)
The agent must look at what it designs. Always headless; never a visible window.

- **Quick look:** `playwright-cli` (if installed). `file://` may be blocked, so serve the folder:
  ```bash
  python3 -m http.server 8731 --bind 127.0.0.1 &   # note the PID; kill only it afterwards
  playwright-cli -s=design open http://127.0.0.1:8731/screen-1.html
  playwright-cli -s=design resize 1440 900
  playwright-cli -s=design screenshot shots/screen-1.png
  playwright-cli -s=design close
  ```
  Then read the PNG and fix what's wrong.
- **Batch and checks:** `render-check.mjs` renders at desktop and phone widths in
  light and dark, saves screenshots, and fails on unreadable, overlapping or
  clipped text and sideways overflow.
- **Canvas, Figma, Pencil:** export each screen as PNG and look at it the same way.
