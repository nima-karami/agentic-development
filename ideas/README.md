# Ideas: draft skills, parked

Drafts from 2026-11-16, not tested and not installed. They live here, outside
`skills/`, so nothing treats them as real skills. Move one into `skills/` only
after it has been tried on real work.

Project setup flow:

- `product-brief`: one-page PRD
- `spike`: throwaway prototype on the riskiest assumption
- `engineering-priorities`: ranked quality scenarios, constraints and non-goals
- `system-design`: architecture doc from the brief and priorities
- `repo-bootstrap`: new repo, gate, CI and a hello world deployed
- `project-setup`: orchestrator for the steps above

Feature delivery flow:

- `task-decomposition`: one card per lane, contracts committed first
- `build-spine`: script that dispatches headless builders and watches them
- `integrate`: serial merge, gate on the merged tree, whole-tree review
- `feature-delivery`: orchestrator for the steps above

Each has test cases in `evals/`, none run yet.

Suggested first try: `build-spine` on one small real feature with two builders,
since it targets the original problem (the lead forgetting to check on the
sessions it launches).
