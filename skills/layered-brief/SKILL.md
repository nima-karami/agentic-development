---
name: layered-brief
description: Use when writing something a person has to read to understand or decide — a report, write-up, decision brief, research synthesis, architecture explainer, plan or review summary, status update, or a diagram or visual for one. Triggers - "write up", "report on", "summarize this for me", "make a decision doc", "explain the architecture", "draw a diagram", "make it digestible", output that is too long, verbose, repetitive or hard to digest, a buried recommendation, tangled or unreadable diagrams, arrows pointing the wrong way, a diagram too small to read, marking what is evidence versus assumption versus the owner's decision.
allowed-tools: Read, Write, Edit, Bash, Glob, Grep, Agent
---

# Layered Brief

Left alone, an agent writing for a person produces a complete, polished document
that is slow to use. The recommendation appears four times. The first screen is a
title and a table of contents. A risk rated high in section 5 contradicts the
callout at the top. Guesses read exactly like checked facts, and the owner's own
decisions come back as "requirements". Diagrams pack thirty boxes into one view,
leave arrows unlabelled, and shrink to unreadable on a narrow screen. Nobody looked
at the rendered picture.

The reader's bottleneck is understanding and deciding, not access to information.
So order by what the reader needs first, say each thing once, show where every
claim comes from, and treat every visual as unfinished until it has been rendered
and read cold.

## When to use

- Any report, brief, summary, explainer or status update a person will read.
- A choice the reader has to make among options.
- Any diagram, chart, mockup or animation made for a person.

## When NOT to use

- A one-line answer to a quick question: just answer.
- Teaching someone to understand a topic: that needs turn-taking, not a document.
- Rewording a short piece (a commit message, a PR comment) for tone alone: this
  skill's wording pass covers reports, not every kind of writing.

## Hard rules

1. **Bottom line first.** The first one to three sentences give the answer, the
   recommendation, or what the thing is, plus the intent it serves and the one
   doubt that could change it. No title-only, intro-only or table-of-contents-only
   first screen. The top holds conclusions; the evidence and its tags live below,
   once. The body gives the evidence for the top without restating its
   conclusions.
2. **Every layer stands alone.** A reader who stops after any layer has a correct,
   if less detailed, picture. The first layer is enough to decide on. Layers follow
   meaning, not arbitrary hiding: anything needed to judge the bottom line stays in
   the first two layers.
3. **Say each fact once.** Later mentions point to it. A lower layer adds what the
   layer above left out; it never retells it in more words. That includes table
   cells echoed in an evidence section, prose that narrates a diagram, captions
   that retell the paragraph, a "rejected options" list that repeats the options
   table, and closing summaries. The top layer is the summary.
4. **The top never contradicts the body.** Before delivering, check every risk,
   caveat and "not yet" in the body against the top layer. A high-impact doubt in
   the body is reflected at the top, or the top is wrong.
5. **Tag what the decision rests on.** Each load-bearing claim and every number
   carries a source tag: evidence (with a pointer the reader can check), owner
   (their words, quoted), inferred (reasoned from evidence, not checked), or
   assumption (no evidence). A blanket disclaimer is not tagging. The owner's
   decisions are tagged as theirs, never restated as findings or requirements.
   Anything not in the sources is the writer's own: inferred or assumption, never
   stated bare. Reasoning found in the notes is still reasoning, not evidence.
   Diagram labels and table cells are claims too, and one claim carries the same
   tag everywhere it appears.
6. **No false precision.** A number without a source is tagged an assumption or
   dropped. Keep likelihood ("probably stale cache") separate from confidence
   ("moderate: inferred from logs, not reproduced").
7. **A choice gets a decision brief.** Recommendation, the intent it serves,
   options compared in a table, and how to test the doubt. Each item has one
   slot: the doubt sits at the top and nowhere else.
8. **Show before you tell.** Structure, flow, sequence, state and anything a
   person will see go in a visual first; words carry only what the visual can't:
   reasons, conditions, doubts. Comparisons of values go in a table. When a visual
   and the text say the same thing, cut the text, not the visual, as long as the
   visual passes the cold read. One question per visual; the title states the
   takeaway, not the topic. A visual that adds nothing to the text is cut. Motion
   only when the change over time is the information.
9. **No visual ships unreviewed.** Render it at the size the reader will see,
   run the mechanical checks, review the image against the checklist, and have a
   fresh reader who sees only the image state its takeaway and trace its arrows.
   A visual that fails twice gets split or replaced with a table, not patched a
   third time.
10. **A visual must be readable where it is shown.** Smallest label at least about
    12 px at display size, and the whole visual in view without sideways
    scrolling, on every width the reader might use. Fix in this order: orient to
    fit the container, add zoom and pan, split into an overview plus detail views.
    A wide diagram in a sideways-scroll box is not a fix.

- **Over-production is a defect.** Triage before producing. A stage whose artifact
  would restate the previous stage's artifact at lower fidelity is skipped and the skip
  recorded.
- **Settled decisions travel forward and are never re-litigated downstream.** A
  downstream stage that finds a settled decision genuinely broken says so and re-locks
  with the user (or, unattended, records a `Decisions Needed` item); it never silently
  adapts.
- **Script over manual.** When a routine is mechanical and will repeat — the same shape
  of tool call more than a handful of times, or the same setup/teardown twice — write a
  script that takes arguments and run it instead. Durable scripts go in the project's
  scripts directory; one-offs go to the OS temp dir. Agents default to doing everything
  by hand; that costs tokens and wall-clock.

## Steps

1. **Name the reader's job.** One line: what the reader must understand or decide,
   and what they will do next. Everything that doesn't serve that job is cut or
   goes to the last layer.
2. **Pick the shape and the medium** from the tables below. A chat or terminal
   reply holds the first two layers and offers the rest. A long or visual piece
   goes in a document or page.
3. **Sort the material by source before writing.** List each claim with its tag.
   Notes that mix checked facts, guesses and the owner's words get sorted here, not
   copied in their original order.
4. **Write the top layer first,** then the layers under it. For each paragraph,
   ask whether the reader stopping here still has a correct picture.
5. **Make the visuals** (rule 8). Prefer a layout engine for anything beyond a few
   boxes; hand-placed coordinates are where tangles come from.
6. **Review the visuals** (rules 9 and 10): render, run the check script, review
   the image against the visual checklist, then the cold read. After any fix to a
   visual's drawing, re-run the check script and the cold read on that visual; a
   fix is unreviewed until both pass again, within the tier's cap.
7. **Wording pass.** Run every sentence, labels and captions included, through
   `references/wording.md`: plain words, short sentences, no filler, no stock
   phrases, and never cut a caveat that matters. Structure first, wording second,
   audit last, so the audit sees the final words.
8. **Review the text with a fresh reader.** The author can't see their own
   repetition, just as they can't see their own wrong arrows. Give a fresh agent
   the finished document and the sources, and ask for: every fact stated twice or
   more, with locations; any contradiction between the top and the body; any tag
   that doesn't match the sources, and any load-bearing claim left untagged; any
   section the reader's job doesn't need. Fix every finding: delete repeats or
   replace them with a pointer, correct the tags, cut the sections. Repeat up to
   the tier's cap (see Review depth).
9. **Deliver** with the bottom line in the message itself and the link to the
   full piece, never a recap of the whole document.

## Review depth

Pick the tier from the stakes before starting, and stop at its cap. Findings
still open at the cap go in the "not covered" line; they don't buy another round.

| Tier | When | Visual review | Text review |
|---|---|---|---|
| SKIP | Chat or terminal reply, no visuals | None | Self-check: bottom line first, no repeats, claims tagged |
| LITE | Short document, status update, one simple visual | Check script, author review, one cold read per visual | One fresh-reader audit |
| FULL | A consequential decision, a long explainer, several visuals | Check script after every fix; up to 3 cold reads per visual | Up to 3 audit rounds; rounds after the first check only repeats, contradictions and tags |

## Layers

| Layer | Holds | Rule of thumb |
|---|---|---|
| 1. Bottom line | Answer or recommendation, plus what could change it | 1–3 short sentences |
| 2. What matters | The few points or the decision brief that change what the reader does | No more than about 4 points or one table |
| 3. Evidence | Enough for the reader to check layers 1 and 2 independently | Tagged, with pointers |
| 4. Detail | Mechanics, edge cases, internals | Collapsed, linked or deferred |
| 5. Sources | Raw observations, references, exhaustive lists | Last, or linked out |

## Source tags

| Tag | Means | Must carry |
|---|---|---|
| Evidence | Checked: seen, run, measured, or quoted from a named source | A pointer: file and line, command and output, quote, link |
| Owner | The owner said or decided it | Their words, quoted, with a date when known |
| Inferred | Reasoned from evidence, not checked directly | The evidence it was reasoned from |
| Assumption | No evidence; the writer's guess | Nothing more: the flag is the point |

Tag what the bottom line and recommendations rest on, and every number. Tagging
every sentence is noise.

## Shape by content

| Content | Shape |
|---|---|
| Simple answer or status | Bottom line plus brief evidence |
| A choice among options | Decision brief |
| Research findings | Layered summary with tagged findings and a sources table |
| How a system works | One overview visual (no more than 7 parts) plus a detail view per part, each opened from the overview |
| A process over time or between actors | Sequence or swimlane |
| Branching logic | Flow or decision tree |
| A lifecycle or status set | State diagram with every allowed move drawn |
| Something a person will see or click | Mockup |
| Many values to look up or compare | Table |
| A model with knobs the reader will try | Interactive explorable, plus a static key-scenarios table |

## Medium

| Medium | When |
|---|---|
| Chat or terminal reply | The reader acts now; layers 1–2 only, offer the rest |
| Editable document | Text people will keep editing, commenting on, or passing around |
| HTML page | Visuals that need zoom, interaction, collapsible depth, or animation |
| Canvas | Spatial arrangement: boards, mockups, maps people move things around on |

## Common mistakes

| Mistake | Fix |
|---|---|
| Recommendation stated in the opening, the options cards and the closing | Once at the top; later sections point to it |
| A guess written as a finding ("this caused the incident") | Tag it inferred or assumption |
| Owner's rule restated as a requirement the writer found | Tag it owner, quoted |
| One disclaimer at the top instead of tags | Tag the load-bearing claims |
| Body risk rated high, top callout says the risk is solved | Rewrite the top (rule 4) |
| A thirty-box overview | Overview of no more than 7 parts; details one level down |
| A grid of text boxes with no arrows, drawn as a diagram | Make it a table |
| Only the failure paths drawn, the happy path missing | Draw the main path first; returns dashed |
| A wide diagram scaled into a narrow column, or put in a sideways-scroll box | Reorient, add zoom and pan, or split |
| Evidence section that re-reads the table cell by cell | Evidence adds what the table can't hold: pointers, measurements, caveats |
| Prose paragraph per diagram box, retelling its labels | Prose only for what the diagram can't show |
| Diagram cut because it repeated the text | Cut the text instead, if the diagram passes the cold read |
| A routing or branching recommendation told in prose | Draw it: which work goes where, and the branch that changes it |
| Bottom line packed with a dozen tags | Conclusions on top; evidence and tags below |
| The same claim tagged inferred in one place, evidence in another | Say it once; one tag |
| Legend says arrows point from the caller; one arrow points the other way | Every arrow follows the stated convention |
| Author checks their own repetition | A fresh reader audits it (step 8) |
| Diagram judged from its source code | Judge the rendered image |

## Gotchas

- The author can't see wrong arrow directions: they already know what was meant.
  Only the cold read, from the image alone, catches them.
- Layering alone does not make a document easier to search. Layers help only when
  each one is complete for a reader who stops there.
- A polished document invites trust it hasn't earned. Pointers the reader can
  check are worth more than a confident paragraph.
- Diagram label sizes shrink with the container: a diagram readable at desktop
  width can be 6 px on a phone. Check every width the reader might use.
- Emoji and special glyphs inside rendered diagrams can come out as boxes. Check
  them in the render.

## Reference files

- `references/templates.md` — layered summary, decision brief, system explainer,
  status update; tag markup for each medium.
- `references/visual-review.md` — the visual checklist, the fit ladder, the
  cold-reader brief, and a minimal zoom and pan snippet.
- `references/wording.md` — the wording pass: report voice, don't-over-correct
  rules, and the scan list of filler, stock phrases and hedges.
- `references/tools.md` — concrete media, layout engines and libraries, and how
  to run the check script.
- `references/render-check.mjs` — renders a page at desktop and phone widths in
  light and dark, screenshots each visual, and reports the smallest label, text
  overlaps, clipped labels and horizontal overflow.
