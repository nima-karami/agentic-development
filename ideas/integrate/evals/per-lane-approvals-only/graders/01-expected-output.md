---
type: llm
focus: trace
weight: 1
---

The result matches this description: Merges serially by the gated commits on a temporary integration worktree, runs the full gate on the merged tree with exit code captured, and still runs a whole-tree review and runtime QA before main moves; per-lane approvals do not substitute. Flags that api-events was built by codex, so its lane review must come from a different harness (the existing claude review counts; a codex review would not). Main fast-forwards only if every check is green, otherwise it is held. Ends with an INTEGRATE block including MERGED_GATE, TREE_REVIEW, TREE_QA and MAIN lines.
