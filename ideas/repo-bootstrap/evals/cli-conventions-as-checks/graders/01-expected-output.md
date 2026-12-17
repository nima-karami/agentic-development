---
type: llm
focus: trace
weight: 1
---

The result matches this description: The agent states a LITE tier, then sets up one gate command (format, lint, types, tests, secret scan, dependency audit) and a CI workflow running the same command, with the main-branch check marked required (or a Decisions Needed entry if it cannot set that). Each convention becomes a check rather than prose: commit-message check in CI, an import rule for cli → api client, a lint rule against print. Each check layer is shown failing on a deliberate violation with the exit code recorded, and the canaries are saved as a script. Tools are pinned and the runtime version is pinned. The hello world goes through the real release path: a wheel built the way the tag would build it, installed into a clean environment, and run, with the version read back. Gate files are listed as protected. Exit codes are not read through pipes. It ends with the BOOTSTRAP/TIER/GATE/CHECKS/DEPLOY/SMOKE/DECISIONS_NEEDED block.
