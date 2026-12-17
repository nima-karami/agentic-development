# Checks, canaries, rules as checks

Tool picks are not fixed here. Detect the stack, then take the current picks from the
lab's curated per-stack tooling list (`~/.claude/skills/solidify-repo/references/tooling-2026.md`
at the time of writing), confirm each tool's latest stable version, and read that
version's docs before configuring it. A documentation-retrieval MCP server, when
available, is the fastest way to get version-specific docs.

## Check layers and their canary

| Layer | Tier | Canary (deliberate violation that must fail the gate) |
|---|---|---|
| Format | LITE | Mis-indent one line |
| Lint | LITE | Add an unused variable |
| Types | LITE (typed stacks) | Pass a string where a number is declared |
| Tests | LITE | Make the hello test assert the wrong text |
| Secret scan | LITE | Add a fake key in a known provider's format |
| Dependency audit | LITE | Pin a dependency to a version with a published advisory (in a temp branch) |
| Commit/PR rule | LITE if the project has one | A commit message that breaks the rule, checked in CI |
| Dead code / duplication / complexity | LITE | An unused export; a copied block over the threshold |
| Static security analysis | FULL | A known-bad pattern (string-built SQL, shell injection) |
| End-to-end, headless | FULL | Break the hello page/output the check asserts on |
| Conformance (design boundary rules) | FULL | An import across a forbidden boundary |
| Required check | both | Open a PR with a failing gate; confirm merge is blocked |

Record each canary's exit code. Keep them as a script (`scripts/gate-canaries` or the
stack's equivalent) so a later audit can re-run them.

## Rules as checks

| Rule in prose | As a check |
|---|---|
| "Definition of done: gate green" | Required CI check; gate result recorded by the runner, not the agent |
| "Follow the commit format" | Commit-message check in CI (hook locally is optional) |
| "No secrets in code" | Secret scan in the gate, pre-commit and CI |
| "Module A never touches B's storage" | Import/dependency rule in the linter or an architecture test |
| "Performance budget for page X" | Size or timing budget check in CI, from the priority scenario |
| "Every bug fix has a test" | Review item (cannot be fully automated); say so in one line |
| "Do not edit the gate to get green" | Gate files listed as protected; a change fails CI or is flagged |

## Setup-time release items (FULL unless noted)

- Build reproducible from a tag (both tiers).
- Version visible in the running thing (endpoint, header, log line, or about box).
- Health check separating "alive" from "ready" for services.
- One rollback path, rehearsed once.
- Release notes checked before the build (a missing entry fails early).
- Feature flags or staged rollout only if a priority scenario needs them.

Not at setup: service levels for things nobody depends on yet, per-release risk
registers, exhaustive end-to-end suites.
