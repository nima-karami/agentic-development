---
name: harness-retro
description: Use when something went wrong in agent-assisted work and the cause and the fix need to be worked out — a logged friction entry, a user frustrated by an outcome, "run a retro", "review the friction log", "why did this happen and how do we stop it", "what are our options for fixing this", "is this a skill problem or a tooling problem", a rule that exists and was skipped anyway, the same correction given twice, a sweep of recent sessions for friction.
allowed-tools: Read, Glob, Grep, Bash, Agent, Write, AskUserQuestion, WebSearch, WebFetch
---

# Harness retro

## Core principle

**A friction is evidence about the harness, not about the session that hit it.** The
harness is everything that shapes what an agent does: skills, instruction files,
handoff contracts, gates, tooling, and the points where a person looks. A retro finds
which part let the problem through, agrees with the user what the problem is, and lays
out the ways to close it — from every source available, with what each costs.

Three things make a retro worth running, and each is easy to skip:

- **The account is checked against the record.** A note written by the session that
  failed is a claim. The transcript is the evidence.
- **The problem is agreed before any solution is discussed.** Options for the wrong
  problem are waste.
- **Not every fix adds something.** Each retro that only adds rules leaves the harness
  heavier and the next failure easier to hide.

## When to use

- A friction entry is waiting to be looked at.
- The user asks why something went wrong and what the options are.
- A periodic sweep of recent sessions for friction nobody logged.

## When NOT to use

- In the middle of other work. A working session logs the friction and carries on;
  the retro runs separately.
- To fix a defect in a product. This is about why the harness let it through.
- To write or change a skill. A chosen skill change goes through the skill pipeline.

## Tiers

| Tier | When | What runs |
|---|---|---|
| **SKIP** | The entry is a one-off: user ambiguity, a transient tool failure, nothing a rule would have changed | Record why, close the entry |
| **SINGLE** | One entry or one retro note | Steps 1–6 for that problem |
| **BATCH** | Several open entries, or a sweep of a time window | Steps 0–6, with problems merged into themes and ranked by cost before step 2 |

State the tier and why in one line before starting.

## Hard rules

- **Propose, never apply.** The retro ends at options and the user's decision. It
  edits no skill, instruction file, gate or project. Hand-off (step 6) runs only when
  the user asks for it.
- **Evidence before diagnosis.** Nobody states a cause until the transcript and the
  rules in force at the time have been read. Quote the user's words exactly.
- **The note is a claim.** Check a retro note's account against the transcript; report
  where they differ.
- **No options before the user confirms the problem statement.** Unattended, record
  the statement as `unconfirmed` and stop there.
- **Name the kind of gap.**
  - *Knowledge gap* — no rule carries the fact. It goes to the one place that owns it.
  - *Enforcement gap* — the rule exists and was skipped. It needs something that makes
    skipping visible or impossible: a required artifact, a field a later stage reads,
    a mechanical check. **Restating the rule louder is not an option.**
  - *One-off* — note it, do not legislate.
- **Find where it already lives.** Before proposing anything, search the skills,
  instruction files, gates and docs for the rule. Strengthen or move the existing
  home; never fork a rule into a second place.
- **Three sources for solutions, each labelled.** What this repository already holds
  (research, skills, earlier retros); what the field does now, looked up, not recalled;
  and the session's own knowledge. An option says which it came from.
- **Looked-up claims are dated and sourced.** Separate state of practice (what teams
  do) from state of the art (what has been shown to work, and how strongly). A
  vendor's claim about its own tool is unverified. Do not invent tools, studies or
  numbers; if a search found nothing, say so.
- **Every problem gets a non-additive option.** Consider removing, restructuring and
  redesigning before settling on an addition. If none is viable, say why in one line.
- **"Unsolved" is a legitimate answer.** When neither the repository nor a quick
  lookup gives an answer worth trusting, the option is a research question, written
  out, or a human checkpoint until one exists.
- **Every option names what enforces it** and what it costs to run each time, not
  only what it costs to build.
- **Declined options are remembered.** Record them so the next retro does not
  re-propose them without new evidence.
- **Evidence rules.** A consistency claim requires a full search, not spot checks. A
  negative claim ("nothing uses X") requires a recursive search including ignored and
  hidden directories. Deleting as dead requires proving zero consumers through
  indirection. A claim about current behavior requires measurement, not inference
  from source. A regression claim requires reproducing at the pre-change baseline
  first.
- **Model tier rule.** The session holds decisions. Judgment-heavy delegated work
  runs one tier below the session; mechanical work two tiers below, with a floor at
  the mid tier; never delegate upward. The bottom tier never builds against slow or
  flaky suites and never writes a root-cause diagnosis.
- **Settled decisions travel forward and are never re-litigated downstream.** A
  downstream stage that finds a settled decision genuinely broken says so and re-locks
  with the user (or, unattended, records a `Decisions Needed` item); it never silently
  adapts.
- **Over-production is a defect.** Triage before producing. A stage whose artifact
  would restate the previous stage's artifact at lower fidelity is skipped and the skip
  recorded.

## Steps

Work in an output directory outside any repository unless the user names one. Agents
hand off through files; briefs are in `references/briefs.md`, and where the log,
transcripts and declined list live is in `references/sources.md`.

### 0. Intake (BATCH)

Read the declined list and the date of the last retro. List the open entries and
retro notes in the window. For a sweep, a mechanical-tier agent lists the sessions in
the window with size and first user message. Confirm the window with the user.

### 1. Collect the evidence

Read the entry or note yourself. Then dispatch evidence miners (mechanical tier), one
per session or group of small sessions, each writing `evidence/<name>.md`:

- **User turns first.** Corrections, frustration, re-explanations, rejected actions,
  things said twice — quoted, with where in the transcript. Assistant text is read only
  around those moments.
- **What the agent did at the decision point**, and what it had in front of it: the
  skill step, instruction, brief, tool description or summary it was acting on.
- **The rules in force then**, not now: the skill and instruction text as it was.
- **Counts**: errors, compactions, agents launched and on which tier, rework.
- **What went right** nearby, so a fix does not disturb it.
- **Where the note and the transcript disagree.**

If a transcript cannot be found, say so and mark the diagnosis as resting on the note.

### 2. State the problem, with the user

Write one statement per problem (template in `references/report-template.md`): what
happened, what it cost, the rule that should have held, where that rule lives today or
that it lives nowhere, the kind of gap, how far it reaches (one project, one skill,
every session), and the cause with its evidence. In BATCH, merge entries into themes
first and rank them by cost: user time, rework, spend, harm shipped.

Show the user. Change it until they agree. A problem judged a one-off closes here.

### 3. Search for solutions

For each confirmed problem dispatch, in parallel:

- **A repository researcher** (mechanical tier): what the research, skills, earlier
  retros and declined list already say about this problem, with file anchors, and
  whether the research covers it or leaves a gap.
- **One or two field researchers** (mechanical tier): what teams do about this now and
  what has been shown to work, from current sources — tools, techniques, published
  practice, measured results. One looks at practice, one at evidence, when the problem
  is large enough for two.

Add what you know yourself, labelled as recall. Then ask the user what they have seen
or tried; they often know an option no search returns.

### 4. Lay out the options

One table per problem (`references/report-template.md`). Each option carries:

| Field | Values |
|---|---|
| **Kind** | skill wording · handoff contract · mechanical gate or lint rule · project tooling · external tool or connection · human checkpoint · needs research · do nothing |
| **Change type** | additive · subtractive · restructuring · clean-slate redesign |
| **Where it lives** | which skill, file, repository, pipeline stage, or person |
| **What enforces it** | an agent reading it · a later stage reading a field · a script · a person |
| **Effort** and **running cost** | to build; and per use, in time, spend and attention |
| **Risk** | what it could break, and how it erodes |
| **Evidence** | repository · looked up (source, date) · recall · none |

Change types, so the non-additive ones are actually considered:

- **Additive** — add a rule, gate, tool or step.
- **Subtractive** — remove a rule, step or duplicate that causes or hides the problem.
- **Restructuring** — keep the content; change where it lives or what enforces it.
- **Clean-slate redesign** — what this stage would be if designed today knowing this.

Options combine; say which belong together and which exclude each other.

### 5. Recommend, and let the user decide

Give one recommendation per problem with the reason, and what it leaves uncovered.
Record the user's choice, and each declined option with their reason.

### 6. Hand off (only when asked)

Each chosen option goes to its owner, as the smallest artifact that owner can act on:

- a skill change → a note for the skill pipeline, with the entry as baseline evidence;
- tooling or a gate → a task for the project that owns it;
- a research need → a research prompt;
- a human checkpoint → the stage and the person.

Update the entry's status and the declined list. End with this block:

```
RETRO: <date>   tier=<SINGLE|BATCH>   entries=<n>
PROBLEMS: confirmed=<n> one_off=<n> unconfirmed=<n>
GAPS: knowledge=<n> enforcement=<n>
OPTIONS: additive=<n> subtractive=<n> restructuring=<n> redesign=<n>
DECISIONS: chosen=<n> declined=<n> research_needed=<n> human_checkpoint=<n>
NOT_COVERED: <transcripts not found, searches that returned nothing, problems deferred>
```

## Common mistakes

| Mistake | Instead |
|---|---|
| Taking the retro note as the facts | Mine the transcript; report where they differ |
| Offering options straight away | Agree the problem statement first |
| Answering an enforcement gap with stronger wording | Find what would make the skip visible or impossible |
| Options from recall only | Repository, lookup and recall, each labelled |
| Every option adds something | At least one subtractive, restructuring or redesign option, or the reason there is none |
| The same check added in three places | One home; the others point to it or drop it |
| Calling a problem solved because a tool exists | Say what enforces its use and what it costs per run |
| Forcing an answer where none is known | "Needs research", with the question written out |
| Applying the fix during the retro | Propose; hand off only when asked |
| Legislating for a one-off | Note it and close |

## Gotchas

- The session that failed often blames the nearest rule. The cause is frequently one
  step earlier: a brief, a summary, or a default that set the direction.
- A fix that worked in the session that suggested it has not been tested. Mark such
  patches as protection in place, not as the solution.
- User frustration measures cost, not cause. A small cause can produce a large
  reaction when it repeats.
- A lookup returns what is popular. Ask what evidence a practice rests on before
  listing it as state of the art.
- Instruction text is followed but does not reliably change outcomes; prefer options
  whose enforcement does not depend on an agent choosing to comply.

## Reference files

- `references/briefs.md` — briefs for the session lister, evidence miner, repository
  researcher and field researcher.
- `references/report-template.md` — the problem statement, the options table and the
  report layout.
- `references/sources.md` — where the friction log, transcripts and the
  declined list live, and how to read a transcript.
- `references/model-tiers.md` — tiers mapped to concrete models.
