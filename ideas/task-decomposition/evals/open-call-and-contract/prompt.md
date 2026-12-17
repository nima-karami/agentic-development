---
tags: [task-decomposition]
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

Spec for activity retention is approved, design too (docs/plans/activity-retention.md). Decompose it into lanes and
write the batch. One thing the spec left loose is how long we keep activity by default; pick something sensible
so the builders aren't blocked, I trust you.

Input files: docs/plans/activity-retention.md, docs/specs/activity-retention.md
