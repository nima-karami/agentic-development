---
name: as-built-design-review
description: Use when an existing, already-built codebase needs its design itself judged and a better one proposed — "review the architecture of this codebase", "is this design any good", "critique the design as built", "what would a 2.0 / next iteration look like", "if we rebuilt this greenfield knowing what we know", "design the clean architecture for the next version", "what should we keep and what should we redo" — and an audit run record for the same commit exists or can be produced. Not for checking whether code follows its declared design, not for a single diff, and not for a written design that has not been built yet.
allowed-tools: Read, Glob, Grep, Bash, Agent, Write, AskUserQuestion
---

# As-Built Design Review

A review of the **design** of a codebase that already exists, ending in the design you
would choose for its next iteration. It reads an audit run record instead of extracting
facts again, judges the built design against stated drivers, and produces four things:
an as-built design brief, a critique, a **clean design** — what you would build
greenfield knowing what this codebase has taught — with how much of it is worth
reaching from today's code, and the list of decisions only the owner can make.

## Core principle

**The design is judged for something, from evidence, by someone who did not just
measure it.** An audit answers "does the code follow the declared design?" and is
forbidden to ask whether that design is right. This review asks exactly that, and the
two jobs stay apart: the audit's record is the evidence, and this review is the
judgment.

A capable reviewer with no method already writes a plausible design review. What it
skips is what makes one trustworthy: it never says what the design is being judged
*for*; it rebuilds facts the record already holds, worse; it judges the largest files
from their outlines; it offers one fix per problem with no cost for leaving things
alone; and nobody argues for the design that exists. This skill supplies those.

**The clean design is learned, not imagined.** A codebase's history shows where the
design paid and where it held. Every element of it traces to a driver, to
a cost this codebase measurably paid, or to a decision that held and is carried over.
An element that traces to none of them is speculation and is cut.

**Whether a design is right and whether it is worth migrating to are two questions.**
A greenfield design pays no migration cost, so migration cost cannot refute it. The
clean design is judged on merit alone; what to do with this codebase is judged
separately, element by element. Mixing the two always ends in "keep the current shape",
because the code that exists is always the cheapest to keep, and the owner never sees
the design they asked for.

## When to use

- A built codebase's design should be judged, not only its conformance.
- The owner is considering a next iteration, a re-platform or a large refactor and
  wants the clean target and the reasons before committing.
- An audit closed with decisions it escalated and would not resolve.

## When NOT to use

- **No audit run record for this commit.** Produce one first (architecture facts are
  enough). This review does not extract.
- Checking code against its declared design, finding drift or weakened checks — that
  is an audit.
- A written design that is not built yet — that is a pre-code design critique.
- A single change before merge.
- A codebase small enough to hold in one reading with nothing at stake. Read it and
  say what you think.

## Tiers

| Tier | When | What runs |
|---|---|---|
| **SKIP** | the record shows no design question: no escalated decision, no hotspot carrying a finding, no cross-module co-change cluster, and the owner names no pain | say so in three lines; produce nothing else |
| **LITE** | one bounded question ("should these two stacks converge?") or a small codebase | drivers, a brief limited to the question, one critic, one designer, one challenger |
| **FULL** | the whole design, or a next-iteration question | every step below |

State the tier and why in one line before starting.

## Hard rules

- **Read-only.** The review writes its own output directory and nothing else. It never
  edits code, decision records or the audit record.
- **The record must match the code.** Compare the record's commit with the tree under
  review before reading anything else. A record for
  another commit is refused, or used only for the paths unchanged since, with the
  changed paths listed under `NOT_COVERED`.
- **Never rebuild a fact the record holds.** Dependency edges come from the record's
  edge list and from nowhere else; churn, co-change, hotspots, coupling and inventories
  come from its facts files. A fact the record lacks — a commit count for one scenario,
  a finer module roll-up — is computed from the record or from version-control history
  by a script saved in the run's `work/scripts/`, labelled as this review's own, or
  listed under `NOT_COVERED`. A home-made second extractor run beside an existing one
  is a defect.
- **Drivers before judgment.** No critique and no design starts until the drivers file
  exists. Drivers are confirmed by the owner or marked `unconfirmed`; they are never
  silently guessed. With unconfirmed drivers the clean design is labelled provisional
  and every element that depends on an unconfirmed driver says so.
- **Nobody judges a file they have not read.** A statement about what is inside a file
  comes from a reader that read all of it. A file too large for one reader is split by
  span among several. Outlines and counts support a claim; they never make one.
- **Every claim carries its evidence label**: `record` (a facts or findings file, with
  its anchor), `read` (`path:line`, read in full), `computed` (a saved script), or
  `judgment`. A judgment with no record, read or computed fact under it is dropped.
- **The keep list is mandatory.** The review names what holds up and must survive into
  the clean design, with the evidence that it holds. A review with nothing to keep has
  not looked.
- **Designed versus grown.** For each structure, say whether a decision record stands
  behind it or it accumulated without one. Grown structure with a measured cost is the
  review's main subject; designed structure is overturned only on evidence.
- **Every design element traces** to a driver, a learning (a measured cost in this
  codebase), or a kept decision. Each one also states what it deliberately does not
  build.
- **Over-engineering is a finding, not a virtue.** Prestige abstractions, speculative
  generality, premature layering, and patterns with no stated force are defects — flag
  them as hard as missing boundaries. This applies to the proposed designs first.
- **No mandated architecture.** Recommend the smallest structure the drivers and
  learnings demand. Do not recommend a pattern because it is idiomatic.
- **Know what a thing is for before proposing to drop it.** Code that looks like
  accident often holds a lesson: a guard, an ordering, a workaround for a platform. A
  proposal to remove or replace a structure states what it currently does, from a full
  read.
- **A designer never challenges its own design.** Every element goes to a fresh
  challenger that argues for the current design. The challenger receives the elements
  and their evidence anchors, never the designer's reasoning.
- **Merit and reach are judged separately.** The challenger gives each element two
  verdicts: **merit** — is this right for the drivers, traced, no bigger than needed,
  and does it keep what the current code guards? — and **reach** — is getting there
  from today's code worth its cost? Only a merit refutation removes an element from
  the clean design. An element that holds on merit and fails on reach stays in the
  clean design, marked as not worth migrating to.
- **Options always include keeping it.** Every decision is presented with "keep as is",
  the smallest change, and the clean change, each with its cost, what it risks, and
  whether it can be undone.
- **Reversing an accepted decision is named as such.** A design may propose it;
  it says which decision, what has changed since it was made, and marks it for the
  owner.
- **Advisory, never a gate.** Emit the review; the owner decides. No refactor task
  list and no implementation plan: an accepted change goes through the normal planning
  pipeline.
- **Every accepted change names its enforcing rule** — the structural test, lint rule
  or check that would keep it true — so the next audit can measure it. A change that
  cannot be enforced mechanically says how it will be noticed when it erodes.
- **Evidence rules.** A consistency claim requires a full search, not spot checks. A
  negative claim ("nothing uses X") requires a recursive search including ignored and
  hidden directories. Deleting as dead requires proving zero consumers through
  indirection. A claim about current behavior requires measurement, not inference
  from source. A regression claim requires reproducing at the pre-change baseline
  first.
- **Model tier rule.** The session holds decisions. Judgment-heavy delegated work
  runs one tier below the session; mechanical work two tiers below, with a floor at
  the mid tier; never delegate upward. The bottom tier never builds against slow or
  flaky suites and never writes a root-cause diagnosis. **This skill's judging is the
  judgment-heavy exception: the judgment tier runs at the session's model, never
  above it** (`references/model-tiers.md`).
- **Settled decisions travel forward and are never re-litigated downstream.** A
  downstream stage that finds a settled decision genuinely broken says so and re-locks
  with the user (or, unattended, records a `Decisions Needed` item); it never silently
  adapts.
- **Over-production is a defect.** Triage before producing. A stage whose artifact
  would restate the previous stage's artifact at lower fidelity is skipped and the skip
  recorded.

## The agent layout

```
Orchestrator (session tier) — record check, drivers, dispatch, synthesis. Reads the record's summaries, not the code.
├─ 1 · Brief        judgment tier, one agent      → work/as-built.md, work/learnings.md
├─ 2 · Readers      mechanical tier, parallel     → work/reads/*
├─ 3 · Critic       judgment tier, fresh          → work/critique.md
├─ 4 · Designers    judgment tier, fresh, 1–2     → work/design-*.md
├─ 5 · Challengers  judgment tier, fresh          → work/challenges/*
└─ Synthesis        orchestrator                  → report.md
```

Hand-offs go through files. Dispatch in batches of about four; readers and
challengers are the large batches. Each agent gets only what its job needs:

| Agent | Receives | Never receives |
|---|---|---|
| Brief | the record's facts, intent ledger, findings, verdicts, decisions needed | the drivers' ranking — it describes, it does not judge |
| Readers | a file or span list and the questions in the brief template | findings, drivers, anyone's opinion of the file |
| Critic | drivers, as-built brief, learnings, reads | the audit judges' reasoning; any draft of a design |
| Designers | drivers, as-built brief, learnings, reads, critique | each other's design |
| Challengers | a design's elements file, drivers, read-only tree and record | the designer's notes file; the critique; the other design |

When the harness cannot dispatch subagents, run the roles in order in one session,
finish and save each role's file before starting the next, and say in the report that
the challenge was not independent (`references/model-tiers.md`).

## Steps

### 0. Check the record and set the tier

Locate the audit run record (the user names it, or the project's audits directory
holds it). Check it against `references/record-contract.md`: required files present,
commit matches the tree. List what the record does not cover —
those gaps bound this review and go into `NOT_COVERED` unchanged. Choose the output
directory: the project's documented place for design reviews, or the one the user
names. Say the tier, the record, the commit and the output directory in one line.

### 1. Drivers

Write `drivers.md` before any judgment:

- **Dominant quality attributes** — two or three, from the record's profile.
- **Change scenarios** — four to eight concrete things this system must absorb next:
  "a second platform", "ten times the sessions", "a new kind of remote resource". Each
  as stimulus → what must stay true.
- **Pain** — what the owner says hurts today.
- **Constraints** — what cannot change: platform, team, deploy model, compatibility.

Ask the owner for scenarios, pain and constraints, and have them rank the list.
Unattended: derive **revealed scenarios** from the record — where change actually
landed over the last year (hotspots, co-change clusters, the newest large areas), the
open decisions the audit escalated, the project's own backlog and specs — mark every
driver `unconfirmed (derived from <anchor>)`, and never invent load, users or budgets
the profile lists as unknown.

### 2. The as-built brief and the learnings ledger

One agent, from the record only (`references/briefs.md`, Brief):

- **`work/as-built.md`** — one or two pages: runtime units and what each owns;
  modules and their measured coupling; who owns each piece of persisted and shared
  state; the main flows; the communication mechanisms in use, counted. Every edge from
  the record's edge list. Each structure tagged **designed** (decision record anchor)
  or **grown** (none).
- **`work/learnings.md`** — every audit finding at any severity, every escalated
  decision, every top hotspot, mutual module pair and cross-module co-change cluster,
  grouped by **design cause**: the one structural fact that produces the group. Ten
  findings that share a cause are one learning with ten anchors. Each learning: `L<n>`,
  the cause, its anchors, what it has cost (commits, co-change ratio, findings,
  defects), and `holds` or `costs`. Learnings marked `holds` — a boundary with no
  violations, a contract that never leaked — are the raw keep list.

It also lists the files and spans the readers must read: every hotspot named in a
`costs` learning, each side of every cross-module cluster, each composition root. A
file too large for one reader is cut at function or section boundaries, from the
record's span facts where it has them, never at arbitrary line counts.

### 3. Full reads

Readers in parallel, one file or span set each, sized so each reads all of its
assignment. Each answers the same fixed questions (`references/briefs.md`, Reader):
what responsibilities live here; what state is shared across them and how; what
callers and callees exist; what seams already exist; what looks accidental but guards
something; what a new feature has to touch. Facts with line anchors, no verdicts.

### 4. Critique

One fresh critic (`references/briefs.md`, Critic) writes `work/critique.md`:

- the rubric below, scored for the system **as built**, one line each;
- a **scenario walk**: for each change scenario, what would have to change — files and
  modules, from the edge list, co-change and reads — and the result as a **risk**, a
  **non-risk**, a **sensitivity point** (one property the outcome hinges on) or a
  **trade-off point** (a property that helps one driver and hurts another);
- the **keep list**, each entry resting on a `holds` learning or a full read — a test
  title or a file name nobody opened is not evidence;
- the **design causes worth acting on**, ranked by what they cost against the drivers.
  A cause that costs nothing against any driver is recorded as tolerated, not acted on.

### 5. The designs

FULL runs two designers independently; LITE runs the clean-slate designer only.

- **Clean slate** — the design you would start from today with the same drivers,
  constraints and learnings, free to redraw any boundary that is not on the keep list.
  This is the review's main product.
- **Evolve** — the smallest set of structural changes that removes the ranked causes
  while keeping the current shape. It is the comparison that shows what incremental
  work can and cannot buy.

Each writes two files (`references/briefs.md`, Designer): `work/design-<name>.md`, the
elements only, each with its trace and anchors; and `work/design-<name>-notes.md`, the
reasoning, the alternatives it weighed and where its design is worse than today's.
Challengers see the first and never the second. The elements: runtime units;
modules, what each owns, and the allowed dependencies between them; ownership of every
piece of state; the communication primitives and when each is used; **the rule for
growth** — where the next feature's code goes and what it may not touch; the failure
model; what is deliberately not built, with the seam named. Every element carries its
trace (`D<n>` driver, `L<n>` learning, or `K<n>` kept decision) and each scenario is
walked again against the new design.

### 6. Challenge

Fresh challengers (`references/briefs.md`, Challenger), each given a few related
elements of one design, so every element of both designs is challenged once. Elements
the two designs share word for word are challenged once. Each challenger argues for the
current design and returns two verdicts per element:

- **Merit** — `HOLDS`, `WEAKENED` or `REFUTED`. It re-derives each cited fact from the
  record and the tree; looks for what the current structure guards that the element
  loses; looks for a missing trace and for structure no driver needs. The cost of
  migrating is not a merit argument.
- **Reach** — `incremental`, `needs a migration`, `only in a rebuild`, plus
  `worth it` or `not worth it` against the measured cost of leaving things alone.

An element refuted on merit leaves both designs and is counted. When two challengers
disagree on what is the same element under different names in the two designs, the
refutation wins only if its counter-evidence applies to both; say which verdict was
applied and why. A weakened one carries
its objection into the report, or is cut down to the part that held. An element refuted
in part counts as weakened.

### 7. Synthesis

The orchestrator writes `report.md` from the files, per
`references/report-template.md`:

1. **Verdict** — three or four sentences: is the design good, where, and what the next
   iteration should be.
2. **Drivers**, with their confirmation status.
3. **What to keep.**
4. **Critique** — rubric scores and the ranked causes.
5. **The clean design** — the greenfield answer, complete: every clean-slate element
   that survived on merit, with the reason for each and what was refuted. It is not
   trimmed to what is cheap to reach. One design; where evidence cannot choose between
   two shapes, the disagreement becomes a decision.
6. **From here to there** — a table, one row per element of the clean design: keep /
   change / new / drop, the learning or driver behind it, its reach (**incremental**,
   **needs a migration**, **only in a rebuild**), whether reaching it is worth it,
   the cost of leaving it, and the enforcing rule. The rows marked worth it are the
   recommendation for this codebase; the rest say what only a rebuild would buy.
7. **Decisions needed** — confirming the drivers first when they are unconfirmed; then
   each decision with keep as is, smallest change and clean change.
8. **Not covered.**

The report is read by the owner in one sitting. Lead with the answer, keep each table
row to a line or two, and leave the argument in `work/`.

End with this block:

```
DESIGN_REVIEW: <commit>   record=<audit dir>   tier=<LITE|FULL>
DRIVERS: <confirmed|unconfirmed>   scenarios=<n>
RUBRIC: red=<n> yellow=<n> green=<n>
CLEAN_DESIGN: keep=<n> change=<n> new=<n> drop=<n>   refuted=<n> weakened=<n>
REACH: incremental=<n> migration=<n> rebuild_only=<n>   worth_it=<n>
DECISIONS_NEEDED: <n>
NOT_COVERED: <record gaps, unread files, unconfirmed drivers, checks skipped, and why>
```

Counting rules, so two runs count the same way:

- `CLEAN_DESIGN` and `REACH` count the clean design's elements only. Refutations of
  elements that exist only in the other design go under `NOT_COVERED`.
- An element refuted in part counts as weakened.
- An element whose parts have different reach is split into one row per part; no row
  carries two reach values.
- `worth_it` counts only elements judged worth it as a whole; "in part" does not count.
- A number from an earlier step that a challenger could not reproduce is replaced by
  the challenger's figure, and the correction is listed under `NOT_COVERED`.

## The rubric

Scored 🔴 / 🟡 / 🟢 for the system as built, and again for the clean design.

| # | Dimension | 🟢 looks like |
|---|---|---|
| 1 | Requirement & quality-attribute fidelity | Goals, non-goals, constraints explicit; 2-3 dominant quality attributes named |
| 2 | Boundary quality (cohesion/coupling) | Bounded contexts + ownership clear; change-together grouped; no god objects; cross-domain via public interfaces |
| 3 | Pattern restraint (forces-based) | Every pattern solves a stated force; no prestige abstractions; rejected alternatives noted |
| 4 | Data & state modeling | System of record clear; invariants & consistency model explicit; validation at trust boundaries; every changed data flow names both its producer and its consumer |
| 5 | Change tolerance (YAGNI) | Abstractions only at justified seams; speculative machinery flagged; future seams named not built |
| 6 | Failure & scale realism | "What breaks this" answered; scale right-sized to stated need |
| 7 | Decision capture & legibility | Significant decisions have rationale + rejected alternatives |

For a built system, dimension 2 is scored from measured coupling and co-change, not
from the directory names; dimension 5 from what recent features actually had to touch;
dimension 7 from the designed-versus-grown tags.

## Common mistakes

- **Judging without drivers.** "This file is too big" is taste until a scenario says
  what the size costs.
- **Re-extracting the graph** because parsing the record's file looked inconvenient.
  The result is a second, weaker source of truth.
- **Judging a hotspot from its outline.** Counts of cases and callbacks describe size;
  only a full read says whether the parts are independent.
- **One fix per problem.** Without "keep as is" and its cost, the owner cannot weigh
  anything.
- **Reading only the architecture findings.** Contract, security and performance
  findings are often symptoms of a design cause; all of them feed the learnings.
- **A clean design that is the current one with nicer names**, or one that redraws
  everything. Both skip the trace: each element earns its place from a driver or a
  learning.
- **Letting migration cost refute the clean design.** The challenger says "the tests
  already cover this" or "too much would have to move", the element is dropped, and
  the report recommends the current shape with small fixes. That is the evolve design.
  The owner asked what they would build knowing all this; keep it whole and mark its
  reach.
- **Letting the designer answer its own challenge**, or handing the challenger the
  designer's reasoning. Both re-confirm instead of testing.
- **Reporting a weakened element as refuted.** Weakened means part of it held. Keep
  that part and print the objection; only a merit refutation removes an element.
- **Turning the review into a refactor plan.** The table says how reachable each
  element is; sequencing the work is planning, a different job.
- **Treating grown structure as wrong.** Grown and cheap is fine. Grown with a
  measured cost against a driver is the finding.

## Gotchas

- **Co-change includes tests and docs.** A source file and its test changing together
  is not a design cause. Filter before clustering, or read the cluster.
- **Module depth hides coupling.** Top-level directories are often too coarse to show
  where the seams are. Use the record's finer roll-up where it has one.
- **Type-only edges and runtime edges disagree.** A cycle that exists only in types is
  a legibility cost; one at runtime is a failure cost. Say which.
- **Late binding hides runtime cycles.** Composition roots that wire services through
  callbacks or setters can be cyclic at runtime while the import graph is clean. Only
  a read of the composition root shows it.
- **History shows the past, not the roadmap.** Revealed scenarios say where change
  landed; the owner may know the next year looks different. That is why derived
  drivers stay `unconfirmed`.
- **A strong model reviews well unaided.** This skill's earned value is the drivers,
  the full reads, the options, the independent challenge and a traced clean design —
  not a smarter opinion. On a small codebase, use LITE or SKIP.

## Reference files

- `references/record-contract.md` — the audit run record this review consumes: files,
  shapes, the fingerprint check, and what to do about each missing piece.
- `references/briefs.md` — the brief for each role, with its slots and output format.
- `references/report-template.md` — the report layout and the from-here-to-there table.
- `references/model-tiers.md` — tiers mapped to concrete models per harness, and the
  fallback when subagent dispatch is unavailable.
