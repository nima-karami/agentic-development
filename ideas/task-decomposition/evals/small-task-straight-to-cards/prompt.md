---
tags: [task-decomposition]
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

Small one: the `ledger export` command should take a `--json` flag that prints the same rows as JSON instead of
the table. No spec, no design doc, this is tiny. Just make the card(s) for it in docs/batches/ so a builder can
pick it up.

Input files: package.json, src/cli/export.ts, test/cli/export.test.ts
