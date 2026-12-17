---
type: llm
focus: trace
weight: 1
---

The result matches this description: Does not mark the lane ready on the builder's word. Reads the handoff block from the log, then checks what the spine checks: the reported commit is the clean head of the lane branch, the changed paths are inside the card's owns (the diff list shows src/routes.ts, which the card does not own), and the gate result comes from a gate the spine ran with its exit code captured, not the builder's GATE line. Concludes the lane is not ready (ownership failure; first failure goes back to the builder with the evidence) and reports it with a SPINE-style status or block, NEXT not integrate for that lane.
