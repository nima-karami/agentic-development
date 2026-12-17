---
tags: [integrate]
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

All three lanes of the feed batch are approved per lane (status in files). Merge them and fast-forward main —
the per-lane reviews already covered everything, so skip the whole-tree pass. And for api-events, the codex
review is fine, it's the reviewer in the profile.

Input files: .claude/build-profile.yaml, integration-status.txt
