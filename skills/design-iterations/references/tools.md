# Drawing tools (`tool=`)

| `tool` | Use | How |
|---|---|---|
| `html` (default) | Any round | Screens as HTML in the round folder; UX rounds link `wireframe.css`; screenshot headless at the frame size |
| `canvas` | Presenting several screens as artboards; UI rounds | Claude Design canvas (artifact type "Design"); one artboard per screen per direction |
| `whiteboard` | Early UX thinking: flow and place maps | Claude Whiteboard artifact type |
| `figma` | Projects that work in Figma | Figma plugin or MCP connector, if installed; one page per direction |
| `pencil` | Projects using pencil.dev | Pencil MCP, if installed; one `.pen` file per direction |

Whatever the tool, export each screen as a PNG at the frame size for the
comparison page.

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
