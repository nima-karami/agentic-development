# Templates

Each template is a skeleton, not a form to fill. Drop any part the reader's job
doesn't need. Every layer must stand alone for a reader who stops there.

## Layered summary (research, investigations, long reports)

```
<Bottom line: one to three short sentences answering the question.> <What could
change it, if anything.>

What matters
- <finding or consequence> <tag>
- … (no more than about 4)

Not covered / couldn't verify: <1–3 items>

<details> Evidence — <one-line conclusion of this section>
<details> Detail — <one-line conclusion per subsection>
<details> Sources
```

## Decision brief (a choice among options)

```
Decision: <what is being decided, by whom, by when>
Recommendation: <option>, because <one short reason>. <What could change it, in
one sentence.>
Intent: <the goal the decision serves, so variants can be judged>

[Visual, if the recommendation is a routing or a branch: which work goes where]

| Need | Option A (recommended) | Option B | Option C |
|---|---|---|---|
| <the owner's need, quoted and tagged owner> | … | … | … |

Other options: <one line each for options with too little to compare>

Biggest other risk: <only a risk not already named at the top> — <mitigation>
If this turns out wrong: <a check to run, or the condition that switches the call>

<details> Evidence per need
```

Each thing has one slot. The doubt that could change the call lives at the top;
the risk line holds a different risk or is dropped; the check line says how to
test the doubt, not what it is. An option with nothing in most cells gets one
line under "Other options", not a column. Rejected options get no separate list:
the table already shows why.

The needs come from the owner's stated words. Quote them and tag them owner;
don't restate them as requirements the writer discovered. If the recommendation
came from the sources, cite where; don't present it as the writer's own idea.

## System explainer (architecture, how something works)

```
<What the system is and does, and the goal it serves, in one or two sentences.>
<Its current state if that differs from the design, such as built but never run
end to end.>

[Overview visual: no more than 7 parts, every arrow labelled with what flows]

<One short paragraph per part, in the order a request or card flows through it.>

Key decisions
| Decision | Why | Trade-off accepted | Source |
|---|---|---|---|

<details> Part A in depth — its own visual, one level down
<details> Part B in depth
<details> Gaps and open questions
```

The current state goes at the top when it changes how the reader should read the
rest ("designed, not yet run").

## Status update

```
<State in one line: on track / at risk / blocked, plus why.>
Needs from you: <decision or action, or "nothing">

Done since last: <only what changed>
Next: <1–3 items>
Risks: <only new or changed ones>
```

## Tag markup

**Markdown, editable docs and terminals:** a short bracketed tag after the claim.

```
Each MCP fetch of the PRD returned ~30k tokens [evidence: session log, 2026-11-12].
"I don't want the agent to be able to access a certain directory" [owner, 2026-11-12].
Local editing is probably 5–10× cheaper [assumption].
The connector acts as the owner, so comments show their name [inferred: from the incident].
```

**HTML pages:** a small badge with a key near the top. Distinguish tags by text
and shape as well as colour, so they survive colour blindness and print.

```html
<span class="tag ev" title="checked">evidence</span>
<span class="tag own" title="owner said">owner</span>
<span class="tag inf" title="reasoned, not checked">inferred</span>
<span class="tag asm" title="no evidence">assumption</span>
```

```css
.tag { font: 600 .72em/1 system-ui; padding: .15em .45em; border-radius: .3em;
       border: 1px solid currentColor; white-space: nowrap; }
.tag.ev  { color: var(--ok); }
.tag.own { color: var(--accent); }
.tag.inf { color: var(--muted); border-style: dashed; }
.tag.asm { color: var(--warn); border-style: dotted; }
```

Put the tag key right under the bottom line, before the first tag a reader meets.

## Fresh-reader text audit

Give a fresh agent the finished document (including collapsed sections) and the
sources it was written from, and brief it like this:

> Read this document and its sources. Report, with locations:
> 1. Every fact stated two or more times in substance, including table cells
>    retold in prose, diagram labels retold in captions or paragraphs, and
>    summaries that repeat the body.
> 2. Any place the top layer contradicts or softens something in the body.
> 3. Any source tag that doesn't match the sources (a guess or a piece of
>    reasoning tagged evidence; an owner statement not tagged owner; a claim not
>    in the sources stated bare), any claim tagged differently in two places,
>    and any number or load-bearing claim with no tag.
> 4. Any section the reader's job (<one line>) doesn't need.
> 5. Any passage a visual already shows. (Repeats between a visual and the text
>    are resolved by cutting the text, not the visual.)
> 6. Any filler word, stock phrase or hedge stack from the scan list in
>    `wording.md`, and any sentence a person wouldn't say that way.
> Don't fix anything; list findings only.

**Pass:** no findings in 1–3. Fix, then audit again, up to the tier's cap. From
the second round on, ask only for items 1–3.

## Collapsible depth

HTML and most Markdown renderers support `<details><summary>…</summary>…</details>`.
Write the summary line as that section's conclusion, not its topic: "Round-trip
loses toggles on 3 of 40 docs", not "Round-trip fidelity".
