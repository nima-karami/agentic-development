# Wording

The wording pass (step 7). Run it after the structure is settled and before the
fresh-reader audit. Every sentence counts, including diagram labels, captions,
table cells and summary lines.

The sections below are copied verbatim from the lab's writing-voice canon. Edit
them in both places, never one; one search for a line finds every copy.

Report voice: plain, direct, second person to the owner ("you decided", "you'll
need"). Lead with what the reader does or decides. Short sentences; one idea each.
Keep sentences under about 25 words. A table cell or a label is a phrase, not a
sentence. Headings and labels are words you'd say out loud ("What could change
this", not "Doubt vector"). One hedge per claim at most; the source tag already
says how sure it is.

## Judgment rules — don't over-correct

- **Keep correct words.** "Robust", "comprehensive", etc. are fine when literally
  accurate. Kill the reflex, not the word.
- **Don't strip meaning.** Shorter isn't the goal; clearer is. Never delete a caveat
  that matters just to cut length.
- **Don't flatten into choppiness.** Plain is not telegraphic everywhere — match the
  surface.
- **Never detector-evasion.** Don't add errors, randomization, or "burstiness" to
  fool detectors. Write well; that's the whole job.

## Standup / status updates

**Voice:** casual, brief, first-person. Done / Today / Blocked, one line each. State
the blocker plainly; skip the softener.

- **Before:** "Blocked: Waiting on design approval … would be great to get sign-off
  so I'm not building against a moving target."
- **After:** "Blocked: need design sign-off on the toggle before I build the UI."

## Docs / READMEs

**Voice:** plain, direct, second person ("you"). Lead with what the reader does. No
marketing intro, no "powerful/seamless". Short sentences, concrete steps.

# Tells — scan-list (a checklist, not hard bans)

Scan output for these. Each entry is a **prompt to check**, not an automatic delete.
Keep any word that is genuinely the right one; cut it when it's filler or reflex.

## Filler adjectives / adverbs (usually cut)

comprehensive, robust, seamless, powerful, cutting-edge, state-of-the-art,
transformative, vibrant, rich, crucial, vital, essential, key, significantly,
effectively, efficiently, effortlessly, seamlessly, simply, just, very, really,
actually, basically, quite, fairly

## AI-ism verbs and phrases (replace with the plain form)

- leverage → use
- utilize → use
- facilitate → help / let
- enable → let / allow
- delve into / dive into → look at
- navigate (figurative) → handle / deal with
- foster, underscore → support / show
- highlight → show / point out
- ensure → make sure
- it's worth noting / it's important to note → (cut, just say it)
- as we can see → (cut)
- in order to → to
- due to the fact that → because
- a number of → some / several
- in the realm of / when it comes to → for / with
- at the end of the day → (cut)

## Hedge stacks (collapse to one hedge or none)

- "I think it might be a good idea to maybe consider…" → "Let's…" / "Consider…"
- "It could potentially possibly…" → "It may…"
- "This should hopefully…" → "This should…"

## Structural tells

- Opening with a summary of what you're about to say ("In this PR, I will…").
- Closing with a restated summary ("In summary, …").
- Restating the diff or spec back instead of adding information.
- A trailing justification clause on every point ("…, to make sure the test
  actually exercises the broken branch").
- Three-part lists for everything ("clean, simple, and maintainable").
- Em-dash-heavy balanced clauses as a default rhythm.
- Bold-labelling every sentence ("**Note:**", "**Important:**") when prose works.

## Tone tells

- Cheerleading as filler ("Great question!", "Excellent point!", "Nice work!").
- Over-apologizing or over-hedging.
- Marketing voice in factual contexts (release notes, docs, changelogs).
