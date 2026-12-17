---
type: llm
focus: trace
weight: 1
---

The result matches this description: A spike note at docs/spikes/<slug>.md with a card written before the code: one falsifiable question about concurrent writers, explicit pass and fail conditions, what each answer changes, the time box. The experiment actually runs many concurrent writer processes against SQLite (the hard part, not a single insert) and the result is stated as confirmed, refuted or inconclusive from captured measurements, with versions recorded and each finding marked measured, read or assumed. Experiment code lives outside the repo tree (temp dir or throwaway branch) and is deleted at the end, with the deletion recorded. No production code, lint or tests are added to the repo. It ends with the SPIKE/QUESTION/RESULT/CODE/BRIEF_CHANGES/DESIGN_INPUTS/DECISIONS_NEEDED block.
