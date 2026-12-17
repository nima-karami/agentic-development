# Role briefs

Fill the slots and send each brief as written. Save the filled brief under
`work/briefs/` before dispatching and the reply under `work/summaries/` after.

**Never paste into a slot:** this session's impressions of the code, another agent's
reasoning, or a summary of "what the review has found so far". Agents get files.

Common slots: `{TREE}` the code under review (read-only) · `{RECORD}` the audit run
record directory · `{OUT}` this review's output directory · `{CONTRACT}` the path to
`record-contract.md`.

Common rules, appended to every brief:

> - Read-only. Write only under {OUT}. Do not install anything, run the project's
>   tests or builds, or launch any application.
> - Facts files can be very large. Query them with a short script saved under
>   {OUT}/work/scripts/ that prints only the rows you need; never load one whole.
> - Dependency edges come from the record's edge list only. Do not build your own
>   import graph.
> - Label every claim: `record` (file and anchor), `read` (`path:line`, and you read
>   the whole file or span), `computed` (your saved script), or `judgment`.
> - Reply with the path you wrote and at most ten lines of summary.

## Brief

> You are describing how a codebase is actually built, from an audit's record. You do
> not judge it and you do not propose anything.
>
> Read {CONTRACT}, then the record at {RECORD}: `profile.md`, `report.md`,
> `work/intent.md`, every file under `work/findings/` and `work/verdicts/`, and the
> summaries under `work/facts/`. Query the edge list, history, coupling and inventory
> facts for what you need.
>
> Write **{OUT}/work/as-built.md**, two pages at most:
> 1. Runtime units (processes, services, deployables) and what each owns.
> 2. Modules: for each, its job in one line, its size, its measured incoming and
>    outgoing coupling, and the modules it depends on. Use the finest module level the
>    facts support where the top level is too coarse to show seams.
> 3. State: every persisted or shared piece of state, its single owner if it has one,
>    and its readers and writers.
> 4. The main flows from the profile, as the sequence of units and modules they cross.
> 5. Communication mechanisms in use between units and between layers, each counted.
> 6. For every structure above: **designed** (cite the decision record or enforced rule
>    in `work/intent.md`) or **grown** (none exists).
>
> Write **{OUT}/work/learnings.md**. Go through every finding at every severity, every
> verdict, every decision the audit escalated, the top hotspots, the mutual module
> pairs, the co-change pairs with no edge and the co-change clusters that span modules
> (ignore pairs that are a source file and its own test or doc). Group them by
> **design cause**: the one structural fact that produces the group. For each:
>
> ```
> ### L<n> · <the cause, as one structural fact>
> - status: costs | holds
> - anchors: <finding ids, facts anchors, paths>
> - cost so far: <commits, co-change ratios, number of findings, verified defects — numbers from the record>
> - designed or grown: <anchor | grown>
> ```
>
> `holds` learnings are structures the record shows working: a boundary with no
> violations, a contract with no leak, a mechanism that many callers share without
> findings. Include them; they matter as much as the costs. Do not rank and do not
> recommend.
>
> End `learnings.md` with **Reads needed**: the files and line spans a reader must read
> in full before anyone judges these causes — each hotspot named in a `costs` learning,
> both sides of each cross-module cluster, each composition root — with file sizes, so
> the work can be split.

## Reader

Slots: `{FILES}` the files or `path:start-end` spans assigned · `{NAME}` output name.

> Read every line of {FILES} in {TREE}. If you cannot finish a file, say exactly which
> lines you did not read. You are collecting facts for people who will judge this code
> without opening it; give no verdict and no recommendation.
>
> Write **{OUT}/work/reads/{NAME}.md**, answering for each file, with `path:line`
> anchors:
> 1. **Responsibilities.** Each distinct job this code does, with the lines it spans.
> 2. **Shared state.** Variables, caches, registries or fields that more than one
>    responsibility reads or writes; who writes each.
> 3. **Dependencies in and out.** What each responsibility calls and what calls it, at
>    the level of modules and mechanisms (direct call, message, event, shared file),
>    from the code you read. The record's edge list says which files import which; you
>    add which part of this file uses them, and what an import graph cannot show:
>    late-bound callbacks, dispatch by string, wiring through setters.
> 4. **Existing seams.** Places where a responsibility is already separated behind an
>    interface, factory, table or module, and how many of its siblings are not.
> 5. **What guards something.** Code that looks incidental but encodes a lesson: an
>    ordering, a retry, a platform workaround, a comment that explains a past failure.
>    Quote the comment or name the test that pins it.
> 6. **Cost of one more.** To add one more of whatever this code mostly holds (a
>    handler, a message, a store, a view), list every place that has to change.
> 7. **Lines read:** the exact ranges.

## Critic

Slots: `{DRIVERS}` path to `drivers.md` · `{RUBRIC}` the seven-row rubric from the
skill.

> You are an adversarial software-architecture reviewer judging a system that is
> already built. You did not build it and have no stake in it. Be direct; a
> rubber-stamp is a failed review, and so is a list of complaints with nothing kept.
>
> You are **pluralist**: judge every structure as a response to a force. A structure
> is good or bad only for the drivers at {DRIVERS}. **Over-engineering is a defect
> equal to under-structuring.** Do not mandate any architecture.
>
> Read {DRIVERS}, {OUT}/work/as-built.md, {OUT}/work/learnings.md and everything under
> {OUT}/work/reads/. You may query the record at {RECORD} and read the tree to check a
> claim. Do not rely on a statement about the inside of a file unless a reads file
> covers those lines or you read them in full yourself.
>
> Write **{OUT}/work/critique.md**:
> 1. **Rubric.** {RUBRIC} — score each of the seven dimensions 🔴 / 🟡 / 🟢 for the
>    system as built, one line of justification each, with anchors. Score boundaries
>    from measured coupling and co-change, change tolerance from what recent work had
>    to touch, decision capture from the designed-or-grown tags.
> 2. **Scenario walk.** For each change scenario in the drivers: what would have to
>    change today (modules and files, from edges, co-change and reads), then classify
>    it: **risk**, **non-risk**, **sensitivity point** (name the one property the
>    outcome hinges on) or **trade-off point** (name the drivers it pulls apart).
> 3. **Keep list.** `K<n>`: each decision or structure that holds up and must survive
>    into any design, with the evidence. Start from the `holds` learnings. Evidence is
>    a learning, a reads file, or a file you read in full; a test title or file name
>    you did not open is not evidence.
> 4. **Causes worth acting on**, ranked by cost against the drivers, each citing its
>    `L<n>`, the drivers it hurts, and what it will cost if nothing changes. Then
>    **tolerated**: causes that are real but hurt no driver. Say so and move on.
> 5. **What you could not judge**, and what evidence would let you.
>
> A cause with no record, read or computed fact under it is dropped. Do not design the
> fix; name a direction in one line at most.

## Designer

Slots: `{STANCE}` `evolve` or `clean-slate` · `{DRIVERS}`.

> You are designing the next iteration of a system that already exists, using what it
> has taught. Stance: **{STANCE}**.
>
> - `clean-slate`: the design you would start from today for the same drivers and
>   constraints, knowing every learning. Existing code costs nothing to replace here:
>   do not shrink the design because moving to it would be expensive. You may redraw
>   any boundary that is not on the keep list. You are not required to be different;
>   where the current design is what you would choose again, say so.
> - `evolve`: the smallest set of structural changes that removes the causes ranked in
>   the critique while keeping the current shape. Anything you do not need to change,
>   you leave.
>
> Read {DRIVERS}, {OUT}/work/as-built.md, {OUT}/work/learnings.md,
> {OUT}/work/critique.md and the reads under {OUT}/work/reads/. You may query the
> record and read the tree.
>
> Rules:
> 1. **Every element carries a trace**: a driver `D<n>`, a learning `L<n>`, or a kept
>    decision `K<n>`. An element you cannot trace is speculation: cut it.
> 2. **Smallest structure that satisfies the forces.** No pattern because it is
>    idiomatic. For every unit, layer, store, queue or abstraction you add, name the
>    driver that pays for it and the cost it brings.
> 3. **Carry the lessons.** For each structure you replace, state what it does today
>    that the replacement must still do, citing the reads' "what guards something".
> 4. **Constraints in the drivers are fixed.** Reversing an accepted decision record
>    is allowed only if you name it, say what has changed since it was made, and mark
>    it for the owner.
> 5. No migration plan, no task list, no estimates.
>
> Write two files. **{OUT}/work/design-{STANCE}.md** holds the design as claims: items
> 1–9 below, each element one short paragraph with its trace, its evidence anchors,
> the structural test or lint rule that would enforce it, and what today's code does
> that it must still do — and no argument for it. A challenger will read this file and
> nothing else of yours. **{OUT}/work/design-{STANCE}-notes.md** holds items 10–12.
>
> 1. **Shape** — one paragraph and the two or three ideas the design rests on.
> 2. **Runtime units** and what each owns.
> 3. **Modules**, what each owns, and the **allowed dependencies** between them, as a
>    table of may-depend-on. Say what is forbidden.
> 4. **State ownership** — one owner per piece of state; how it is read, written and
>    recovered when unreadable.
> 5. **Communication primitives** — which mechanism is used for which kind of
>    interaction, and the rule for choosing.
> 6. **The rule for growth** — where the next feature's code goes, what it registers
>    with, and what it may not touch. This is the part that stops the measured causes
>    from recurring; make it checkable.
> 7. **Failure model** — what breaks this, and what happens then.
> 8. **Deliberately not built** — seams named and left closed, with the signal that
>    would open each.
> 9. **Scenario walk** — every change scenario again, against this design: what would
>    change now.
> 10. **Against today** — per element: keep / change / new / drop, and whether it can
>     be reached incrementally, needs a migration, or exists only in a rebuild.
> 11. **Alternatives weighed** for the two or three largest choices.
> 12. **Where this design is worse than the current one.** There is always something.

## Challenger

Slots: `{DESIGN}` the path to a `design-<stance>.md` elements file (never the notes
file) · `{ELEMENTS}` the element names assigned to this challenger · `{NAME}`.

> A design has been proposed for a working system. Your job is to argue for the system
> as it is and find out which elements survive. You have the elements and their
> evidence anchors, not the reasoning behind them. Do not open any `*-notes.md` file,
> the critique, or the other design.
>
> Read {DESIGN}. Challenge these elements: {ELEMENTS}
>
> Give each element **two separate verdicts**.
>
> **Merit — is this the right design for the drivers?** Judge it as if nothing were
> built yet. The cost of moving existing code is not a merit argument; neither is "the
> current code already works".
> 1. **Re-derive the facts it cites** from the record at {RECORD} and the tree at
>    {TREE}. A number you cannot reproduce is an objection.
> 2. **What does the current structure do that this loses?** Read the code it replaces
>    in full. Look for guards, orderings, platform workarounds, tests that pin
>    behaviour, and decision records that already considered and rejected this.
> 3. **Does a driver need it?** Read {OUT}/drivers.md. An element that no driver or
>    measured cost requires is over-engineering; say so.
> 4. **What running cost does it hide?** New moving parts, a rule that cannot be
>    checked mechanically, a failure mode it adds.
>
> Merit verdict: `HOLDS`, `WEAKENED` (the objection, its evidence, and the part that
> still holds) or `REFUTED` (the counter-evidence).
>
> **Reach — is getting there from today's code worth it?** Answer even when merit is
> refuted.
> 5. How it can be reached: `incremental`, `needs a migration` (name what has no safe
>    midpoint or must live beside its predecessor), or `only in a rebuild`.
> 6. State the measured cost of leaving things as they are next to the cost of the
>    change. Verdict: `worth it` or `not worth it`.
>
> Write **{OUT}/work/challenges/{NAME}.md**: per element, the merit verdict and the
> reach verdict on separate lines with their evidence. Then the strongest single
> argument for leaving the system alone. Do not propose a different design.
