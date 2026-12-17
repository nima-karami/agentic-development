# Visual review

A visual is done when it passes all four checks below, in this order. Judge the
rendered image, never the source.

## 1. Mechanical checks (script)

Run `render-check.mjs` (see `tools.md`). It fails the visual on:

| Check | Fails when |
|---|---|
| Smallest label | Under about 12 px at desktop width, or under about 10 px at phone width with no zoom or scroll |
| Overlaps | Any two labels overlap |
| Clipping | A label spills outside the visual's box |
| Page overflow | The page scrolls sideways at phone width |
| Hidden width | A visual sits in a sideways-scroll box and less than about 80% of it is in view (zoom containers with a fit view are fine) |

The script can't see arrows, crossings or meaning. Those are steps 2 and 3.

## 2. Author review (checklist, on the image)

| Area | Pass condition |
|---|---|
| Purpose | One question per visual. The title states the takeaway, not the topic |
| Size | No more than 7 boxes per view; otherwise nest or split |
| Flow | One reading direction. Arrows point the way data or control actually moves. Return paths look different (dashed). No double-headed arrows unless the flow really goes both ways. If the legend states a convention ("arrows point from the caller"), every arrow obeys it. A two-way link gets one label per direction, each beside its own arrow, or two separate arrows |
| Honesty | The title claims nothing the text qualifies: if the text names a way around the main rule, the visual shows it too |
| Completeness | The main path is drawn, not only the exceptions. A state diagram draws every allowed move or says which are omitted. Every arrow has a source |
| Lines | Aim for zero crossings. Straight or right-angled lines; none run behind a box. Shapes aligned to a grid with even spacing |
| Labels | Every arrow says what flows along it (a plain next-step arrow in a flowchart needs no label). Labels sit next to what they describe and point the right way |
| Ink | No decorative icons, gradients or shadows. Colour only to encode meaning, with a legend. Every fill, colour and line style that differs is in the legend |
| Claims | Labels are claims: they carry the same source tag as the text, and say nothing the text contradicts |
| Type | Right type for the content (see the shape table in SKILL.md). Boxes of text with no arrows are a table, not a diagram |
| Fit | Readable at display size on every width the reader might use (see the fit ladder) |
| Themes | Legible in light and dark |
| Motion | Animation only when the change itself is the point. Check it frame by frame; give it a pause or step control |

## 3. Cold read (a fresh reader, image only)

Give a fresh agent the rendered image at display size and a one-line purpose. It
gets no source, no surrounding text and no conversation. Brief it like this:

> Look only at this image. Its purpose: <one line>.
> 1. In one sentence, what is it telling you? (The takeaway, not the topic.)
> 2. Trace every arrow: from → to, and what flows along it. Mark any arrow whose
>    direction or meaning you can't tell.
> 3. Where did your eye get lost: crossings, too many boxes, unclear grouping,
>    text too small to read?
> 4. Clarity, 1–5.

**Pass:** the takeaway matches the intended one, every arrow trace matches, and
clarity is 4 or more. Anything else is a fail: fix and repeat steps 1–3, within
the review tier's cap (SKILL.md, Review depth).

## 4. Simplify instead of patching

A visual that fails twice is not fixed a third time. Pick one:

- Split it: an overview of no more than 7 parts, with each part opening its own
  detail view.
- Replace it with a table (for comparisons, or boxes of text with no flow).
- Cut it: if the paragraph says the same thing, the visual didn't earn its place.

## Fit ladder

Try these in order; stop at the first that makes the smallest label readable.

1. **Orient to the container.** Wide page or full screen: left to right. Narrow
   column or phone: top to bottom. A long chain wraps into rows instead of one
   thin strip.
2. **Zoom and pan.** Scroll or pinch to zoom, drag to pan, a "fit" reset and a
   full-screen button. Zoomed out, the title and the main shapes must still be
   readable, so the reader can find their way before zooming in.
3. **Split.** An overview plus detail views. On a page, clicking a part goes to
   its section; in a document, the details are sections further down.

## Minimal zoom and pan for an inline SVG

No library needed. Wrap the SVG and add this once per page:

```html
<div class="zoom" tabindex="0">
  <div class="zoom-bar"><button data-fit>Fit</button><button data-full>Full screen</button></div>
  <svg viewBox="0 0 1200 600">…</svg>
</div>
<style>
.zoom { position: relative; overflow: hidden; touch-action: none; border: 1px solid var(--line); }
.zoom svg { display: block; width: 100%; height: auto; cursor: grab; }
.zoom-bar { position: absolute; top: 6px; right: 6px; display: flex; gap: 4px; }
.zoom:fullscreen { background: var(--bg); display: flex; align-items: center; }
</style>
<script>
document.querySelectorAll('.zoom').forEach(box => {
  const svg = box.querySelector('svg');
  const base = svg.viewBox.baseVal; const home = [base.x, base.y, base.width, base.height];
  let [x, y, w, h] = home, drag = null;
  const set = () => svg.setAttribute('viewBox', `${x} ${y} ${w} ${h}`);
  const toSvg = (cx, cy) => { const r = svg.getBoundingClientRect();
    return [x + (cx - r.left) / r.width * w, y + (cy - r.top) / r.height * h]; };
  box.addEventListener('wheel', e => { e.preventDefault();
    const k = e.deltaY > 0 ? 1.15 : 1 / 1.15, [px, py] = toSvg(e.clientX, e.clientY);
    const nw = Math.min(home[2] * 1.5, Math.max(home[2] / 8, w * k)), s = nw / w;
    x = px - (px - x) * s; y = py - (py - y) * s; w = nw; h *= s; set(); }, { passive: false });
  svg.addEventListener('pointerdown', e => { drag = [e.clientX, e.clientY]; svg.setPointerCapture(e.pointerId); });
  svg.addEventListener('pointermove', e => { if (!drag) return; const r = svg.getBoundingClientRect();
    x -= (e.clientX - drag[0]) / r.width * w; y -= (e.clientY - drag[1]) / r.height * h;
    drag = [e.clientX, e.clientY]; set(); });
  svg.addEventListener('pointerup', () => drag = null);
  box.querySelector('[data-fit]').onclick = () => { [x, y, w, h] = home; set(); };
  box.querySelector('[data-full]').onclick = () =>
    document.fullscreenElement ? document.exitFullscreen() : box.requestFullscreen();
});
</script>
```

Zoom changes only the viewBox, so text stays crisp at every level. Pinch zoom on
touch screens is left to the browser's page zoom; for heavy use, see the pan-zoom
library in `tools.md`.
