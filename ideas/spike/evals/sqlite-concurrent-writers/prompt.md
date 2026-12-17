---
tags: [skill-creator]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

Before we design anything: our brief's riskiest assumption is that SQLite can be
the store for the desktop app even though up to 20 background worker processes write
to it at once. Spike it. Box: this session. Python 3 is on the machine.

Input files: docs/product/brief.md
