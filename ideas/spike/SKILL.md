---
name: spike
description: Use when a project or decision rests on an assumption nobody has tested and a quick throwaway experiment could settle it — "spike this", "prototype it first", "proof of concept", "can X actually do Y", "will this work before we commit", "test the riskiest assumption", "time-boxed experiment", "try it before we design it".
allowed-tools: Read, Glob, Grep, Bash, Write, Edit, AskUserQuestion
---

# Spike

Answer one risky question with a throwaway experiment, record what it taught, and
delete the code. Learn before you formalize.

## Core principle

A spike buys information. It is worth running only when one experiment could change a
decision that is costly to get wrong. Its output is a short note, not code: the code
skips every standard on purpose and is deleted when the question is answered.

What goes wrong without discipline, in field runs and the research:

- **Success declared without evidence.** "It works" because code was written. An
  unmeasured result is not a pass.
- **A toy that proves nothing.** A hello-world shows the library installs; it does not
  show the hard part (the transaction under load, the redelivery, the guest page you
  cannot reach).
- **Scope growth.** An open-ended "explore X" grows into a half-built product.
- **The question moved to fit the result.** The pass condition is rewritten after the
  run.
- **Formalizing first.** A spike spec revised nine times, run after contracts froze,
  then contradicting five design claims.
- **Prototype becomes production by drift.** Code meant to be thrown away gets ported
  and carries its debts forward.

## When to use

- The brief names a riskiest assumption that an experiment can check (feasibility,
  performance, an integration, a platform limit).
- A design decision is high-impact and low-confidence and stays `proposed` until
  someone measures.
- A spec states a claim about a library or platform that nobody has measured.

## When NOT to use

- **No experiment could change the decision.** Choose and move on.
- **The answer is in documentation or source you can read in minutes.** Read it; note
  the source.
- **The risk is about demand or value.** A spike tests whether it can be built, not
  whether anyone wants it; that needs users.
- **The real code is what you want.** That is a build, with its standards.

## Hard rules

- **One question, written to fail.** State it before any code, with the pass
  condition, the fail condition, and what each answer changes (which brief line,
  which decision). Never rewrite them after the run; a changed question is a new spike.
- **Exercise the hard part.** The experiment must touch the thing that is actually in
  doubt, at a representative size. A hello-world is not a spike.
- **Unmeasured counts as fail.** A result is `confirmed` or `refuted` only from a
  measurement, a log or a run you captured. If the measurement was blocked, the
  result is `inconclusive` and the note says why.
- **Time-boxed.** The owner sets the box (default: one session). When it runs out,
  stop and record what is known.
- **Throwaway code stays out of the product.** Work in the OS temp dir or a throwaway
  branch, never the main tree. Skip lint, tests and structure. Delete the code at the
  end. Keeping any piece needs the owner's approval and a stated reason, recorded in
  the note; a kept piece is rebuilt to standard, never ported as is.
- **Observed vs assumed.** Every finding is marked `measured`, `read in source/docs`,
  or `assumed`.
- **Evidence rules.** A consistency claim requires a full search, not spot checks. A
  negative claim ("nothing uses X") requires a recursive search including ignored
  and hidden directories. Deleting as dead requires proving zero consumers through
  indirection. A claim about current behavior requires measurement, not inference
  from source. A regression claim requires reproducing at the pre-change baseline
  first.
- **Script over manual.** When a routine is mechanical and will repeat — the same
  shape of tool call more than a handful of times, or the same setup/teardown twice
  — write a script that takes arguments and run it instead. Durable scripts go in
  the project's scripts directory; one-offs go to the OS temp dir. Agents default to
  doing everything by hand; that costs tokens and wall-clock.
- **Over-production is a defect.** Triage before producing. A stage whose artifact
  would restate the previous stage's artifact at lower fidelity is skipped and the
  skip recorded.

## Steps

1. **Pick the question.** Take the riskiest assumption from the brief (or the decision
   that is blocked). Ask: could one experiment change what we decide? If no, stop and
   record `SPIKE: skipped: <reason>`.
2. **Write the card** at the top of the note (`references/note-template.md`):
   question, pass, fail, what each answer changes, time box, where the code will live.
   Interactive: the owner confirms the question and the box. Unattended: take the
   default box and record it as an assumption.
3. **Build the smallest thing that touches the hard part.** Outside the main tree.
4. **Measure.** Capture the command, the output, the numbers. Save evidence next to
   the note or in the temp dir and point to it.
5. **Stop** at the answer or the time box, whichever is first. Do not polish.
6. **Write the note.** Result, findings with their marks, surprises, what changes in
   the brief (proposed edits, current → proposed), and what the architecture must now
   respect (constraints, limits, failure behaviour seen). Open questions a further
   spike could answer go in a list; do not run them.
7. **Delete the code** and record how (folder removed, branch deleted).
8. **Write** the note to `docs/spikes/<slug>.md` (or the project's location). Under
   about 60 lines.

## Handoff

Emit once, as the last thing written:

```
SPIKE: <note path> | skipped: <reason>
QUESTION: <one line>
RESULT: confirmed|refuted|inconclusive
CODE: deleted | kept: <what, owner approval, reason>
BRIEF_CHANGES: <n>             # proposed edits to the brief
DESIGN_INPUTS: <n>             # constraints and limits the architecture must respect
DECISIONS_NEEDED: none | <n> (highest: high|normal)
```

## Common mistakes

- **Spiking the easy part** because it is quick to show working.
- **"Inconclusive" written as "mostly works".** Say what was blocked.
- **Fixing the product in the spike.** Ideas for the real build go in the note.
- **A spec for the spike.** The card is five lines. The note is one page at most.
- **Several questions at once.** Pick one; list the rest.
- **Keeping the code because it works.** Working is not the bar; the standards the
  real build has are.

## Gotchas

- A spike may refute the brief. That is the point; propose the change, do not argue
  the result away.
- Platform and library behaviour changes by version. Record versions with every
  measurement.
- Running against real accounts, money or user data is out of bounds unless the owner
  says so.

## Reference files

- `references/note-template.md` — the card and note skeleton.
