# Agent briefs

Fill the slots and send as written. Agents get files and paths, never the session's
theory of what went wrong.

Common rules, appended to every brief:

> - Read-only everywhere except {OUT}. Do not edit any skill, instruction file or
>   project. Do not run builds or tests, and do not launch any application.
> - Do not launch agents yourself.
> - Quote exactly, with the file and line or the transcript position. Do not diagnose
>   and do not recommend.
> - Reply with the path you wrote and at most ten lines.

## Session lister

> List the session transcripts for {PROJECTS} modified between {FROM} and {TO}, using
> the locations in {SOURCES}. For each: path, size, and the first real user message
> (not a reminder or tool result). Skip files of nearly zero size. Write
> {OUT}/sessions.md.

## Evidence miner

Slots: `{TRANSCRIPTS}` the transcript paths · `{ENTRY}` the friction entry or retro
note · `{NAME}`.

> Something went wrong in the session(s) at {TRANSCRIPTS}. The note at {ENTRY} is one
> account of it; treat that account as a claim to check. Read {SOURCES} for how to
> read a transcript, and extract with a script saved under {OUT}/scripts/.
>
> Write **{OUT}/evidence/{NAME}.md**:
> 1. **Timeline** of the work in ten lines or fewer.
> 2. **User turns that show friction**: corrections, frustration, re-explanations,
>    rejected actions, anything said twice. Each quoted exactly with its position.
> 3. **The decision point.** For each friction: what the agent did just before, and
>    what it was acting on — the skill step, instruction, brief, tool description,
>    earlier message or summary. Quote that text.
> 4. **The rules in force.** Which skills and instruction files were loaded, and the
>    exact wording of any rule that bears on the friction. If the rule exists and was
>    not followed, show both. If no rule exists, say you searched and where.
> 5. **Counts**: errors, compactions, agents launched by model, rounds of rework.
> 6. **What went right** nearby.
> 7. **Where the note and the transcript disagree**, or "no disagreement found".
> 8. **Not found**: transcripts or files you could not locate.

## Repository researcher

Slots: `{PROBLEM}` the confirmed problem statement file · `{REPO}` · `{NAME}`.

> Read the problem statement at {PROBLEM}. Find what {REPO} already holds about it.
> Search fully: `research/` (every A, B and C report on a related topic), `skills/`
> including `references/`, the instruction files, the friction log and the declined list
> named in {SOURCES}.
>
> Write **{OUT}/research/{NAME}-repo.md**:
> 1. **Where the rule already lives**: every place that states it or part of it, with
>    file and line, and whether the copies agree.
> 2. **What the research says**: findings that bear on the problem, each with file,
>    line, and whether the report marks it measured, emerging or opinion. Note when
>    only a B report says it.
> 3. **Earlier retros and declined options** on the same or a similar problem.
> 4. **The gap**: what the repository does not cover.

## Field researcher

Slots: `{PROBLEM}` · `{ANGLE}` `practice` or `evidence` · `{NAME}`.

> Read the problem statement at {PROBLEM}. Look up, on the web, how this problem is
> handled today. Angle: **{ANGLE}**.
> - `practice`: what teams and tools do now — techniques, tool categories and named
>   tools, published engineering practice, how it is enforced, what it costs to run.
> - `evidence`: what has been shown to work or fail — studies, benchmarks, measured
>   results, post-mortems — and how strong each is.
>
> Prefer sources from the last twelve months for tools and agent practice; older
> sources are fine for established engineering practice. Prefer primary sources:
> documentation, papers, first-hand engineering accounts.
>
> Write **{OUT}/research/{NAME}-{ANGLE}.md**: at most twelve findings, each with what
> it is, the source and URL, its date, the kind of source (primary documentation,
> paper, first-hand account, vendor claim, commentary), and what it would take to
> adopt. Then: approaches you looked for and did not find, and whether the problem
> looks solved, partly solved or open. Do not invent tools, studies or numbers. A
> vendor's claim about its own product is marked as such.
