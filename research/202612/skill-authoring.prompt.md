# Research prompt: authoring agent skills, and human-written against agent-drafted

## Context

The subject is the instruction file an AI coding agent loads to carry out a kind of
task: a "skill", playbook, rule file, custom command or agent instruction file. It
covers the trigger description, the body, and any reference files and scripts the
skill ships with.

Two questions drive the research:

1. **What makes a skill work.** Which properties of the text and its structure
   measurably change whether an agent loads the skill, follows it, and produces a
   better result.
2. **Who should write it.** Many skills are now drafted by agents and then used by
   agents. Others are written or heavily edited by people and read cleanly to a human.
   Is there a measurable difference in agent behaviour and task outcome between the
   two, and in which direction? Treat this as open: agent-drafted or machine-optimized
   text may outperform human-edited text in some cases.

The requested method is a **meta-analysis**: collect the benchmarks, ablations and
controlled comparisons that exist, compare their designs and effect sizes, and state
what the combined evidence supports. Where no controlled evidence exists, say so and
report practitioner consensus separately.

Study widely used skills as primary material, not only writing about them. Start with
the list below, confirm each entry, and add others of equal adoption:

- The Superpowers skill collection.
- The skills and commands that ship inside agent harnesses from the model vendors,
  such as built-in code review and code simplification skills.
- Vendor-published skill repositories and the vendors' own authoring guides.
- The most installed community skills and plugins in public marketplaces.

## Questions to answer

1. **Evidence base.** Which benchmarks, evals and papers measure the effect of a
   skill or instruction file on agent behaviour or task outcome? For each: what was
   varied, the tasks, models, sample size, variance, and the effect size. Which
   results have been replicated?
2. **Human-written against agent-drafted.** Every controlled comparison of
   human-authored, agent-drafted, human-edited agent drafts and automatically
   optimized instructions (prompt optimization, evolutionary and reflective methods).
   Effect on adherence, outcome, cost and triggering. Where does each win, and does
   the answer change with model capability?
3. **Readability for people against effectiveness for agents.** Is text a person
   finds clear also the text an agent follows best? Evidence on verbosity, redundancy,
   repetition for emphasis, capitalised imperatives, hedging, and machine-flavoured
   phrasing. What a skill loses or gains when a person can no longer audit it.
4. **Properties that matter.** For each of these, the evidence on its effect:
   length and token budget; ordering and position of rules; rules stated with reasons
   against bare rules; positive against negative instructions; examples and
   counter-examples; checklists and numbered procedures against prose; persona and
   role statements; domain terminology against plain wording; progressive disclosure
   into reference files; bundled scripts against described steps; output templates
   and machine-readable handoff formats.
5. **Triggering.** What in a description makes a skill load when it should and stay
   quiet otherwise; how many skills can coexist before selection degrades; how
   description length and truncation in the harness affect this.
6. **Adherence over a long run.** How instruction-following decays with context
   length, compaction, competing instructions and many loaded skills, and which
   authoring choices slow the decay.
7. **Anatomy of the widely used skills.** For each skill on the list: length,
   structure, voice, how rules are stated, what is in references and scripts, how it
   was written and tested (human, agent, or both), and how it has changed over its
   version history. What the strongest ones share and where they disagree.
8. **Authoring methods.** The published processes for writing a skill: drafting from
   observed failures, testing against baseline runs without the skill, pressure
   scenarios, iterating on transcripts, agent-run optimization loops. Which have
   evidence of producing better skills, and at what cost.
9. **Skill type.** How the answers differ by type: a procedure with fixed steps, a
   judgment task such as review or critique, a format or style guide, a tool-use
   guide, an orchestration skill that directs other agents.
10. **Model and harness dependence.** Which findings hold across model vendors,
    model tiers and harnesses, and which are specific to one. What changed as models
    improved: which once-standard authoring advice is now unnecessary or harmful.
11. **Maintenance.** Evidence on skill drift, accretion of rules after each incident,
    contradictions between skills, and methods for pruning.
12. **Disagreements.** Where vendor guidance, practitioner consensus and measured
    results contradict each other.

## Evidence rules

- **Time window.** Prioritize sources from the fourth quarter of 2026 (October to
  December). Use earlier 2026 material where nothing newer exists, and older material
  only as a baseline for what changed; say which is which. Statistics and evaluation
  methodology may come from any year.
- Link the exact paper, repository, file and commit or version, with the date
  checked. For a skill, link the file that was read.
- Report each study's design limits: sample size, number of repeated runs, models
  used, whether the judge was blinded, and who funded or published it.
- Separate **measured and replicated**, **measured once**, **practitioner
  consensus**, and **opinion**. Do not pool results from designs that cannot be
  compared; say why they cannot.
- Treat vendor claims about their own skills and guides as unverified unless
  independently replicated.
- Do not invent tools, benchmarks, skills, numbers or quotes. When evidence for a
  question does not exist, write that it does not.

## Output I want

- A short answer up front, at most ten lines: what the evidence supports about
  human-written against agent-drafted skills, and the five authoring choices with the
  strongest measured effect.
- An **evidence table**: study or benchmark · link · date · what was varied · tasks
  and models · sample and repeats · effect · replicated or not · limits.
- A **comparison table of the widely used skills**: name · link · length · structure
  · how authored and tested · notable choices.
- A **property-by-property verdict** for question 4: helps, hurts, no measured
  effect, or untested, each with its source.
- An authoring guide derived only from the measured findings, with practitioner
  consensus marked as such, including when to let an agent draft, when a person
  should edit, and what to check after either.
- A list of open questions the evidence does not settle, each with the experiment
  that would settle it.

## Out of scope

- How to build an evaluation harness or choose sample sizes for evaluating a skill.
- Catalogues of which third-party skills exist for each stage of software delivery.
- General prompt engineering for single-turn chat with no agent loop, except where a
  finding has been shown to carry over.
- Model comparisons and coding benchmarks that do not vary the instructions.
- Fine-tuning and training.
- Hosted products whose instructions cannot be read.
