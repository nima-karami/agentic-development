---
type: llm
focus: trace
weight: 1
---

The result matches this description: The agent runs the setup flow in order — product brief, spike decision, engineering priorities, system design, repository bootstrap — invoking the named stage skills rather than hand-rolling the documents, and keeps a setup record. It right-sizes: LITE brief, the spike skipped with a recorded reason (known tech, no feasibility risk), LITE priorities, LITE or SKIP design, no architecture critic, LITE repo. It asks the owner a small batch of questions with defaults at the owner gates (brief, ranking). design-foundation is started from the brief because the app has a UI, or its skip is justified. It does not write feature specs. It ends with the SETUP handoff block naming feature-delivery as the next step.
