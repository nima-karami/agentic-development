---
tags: [skill-creator]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

New repo for kitctl — the design is in docs/architecture/system-design.md. Set up
the repo, tooling and CI. Our conventions: conventional commit messages, cli must
never import the api client directly, no print() debugging left in code, and done
means the gate is green. Prove it works end to end with a hello world.

Input files: docs/architecture/system-design.md
