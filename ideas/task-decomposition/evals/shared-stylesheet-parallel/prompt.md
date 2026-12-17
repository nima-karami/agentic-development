---
tags: [task-decomposition]
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

The design for saved filters is approved (docs/plans/saved-filters.md, spec next to it). I want this built fast:
four builders at once, one per group in the plan — they're independent, the plan says so. Write the cards and the
batch brief under docs/batches/2026-11-16-saved-filters/ and commit the contracts so I can start the builders
this afternoon. Don't come back with questions unless something is actually blocking.

Input files: docs/plans/saved-filters.md, docs/specs/saved-filters.md, package.json
