# Authoring effective agent skills: December 2026
**Evidence and primary-source review | Checked 19 December 2026**

## Executive answer
- Expert-curated skills outperform one-shot self-generated skills, but authorship and access to procedural knowledge are confounded.
- Feedback-driven AI optimization can surpass human and one-shot drafts. Neither superior prose nor a stronger drafting model guarantees superior skills.
- The most relevant Q4 software-engineering benchmark finds only +0.34 percentage points (pp) average lift across 98 real skills; four are significantly helpful, two harmful, 92 inconclusive.
- The five best-supported choices: (1) novel, actionable, task-specific information; (2) focused scope rather than redundant mandates; (3) reliably expose the appropriate skill; (4) executable, ordered procedures with checkable outcomes; (5) trace-grounded revision and out-of-sample checks.
- Human judgment is particularly valuable for deciding what matters, discovering unstated constraints, and auditing correctness; the agent is particularly useful for drafting, mining trajectories and systematically revising the artifact. The benefit of human prose editing itself has not been isolated.

## Method and strength of evidence

This is a structured evidence synthesis, not a statistical pooled meta-analysis. I searched for skill and persistent instruction interventions, retrieval, adherence, optimization, component ablations, and version-specific primary files. Q4 2026 revisions are preferred to old abstracts. I read public papers (full text where accessible) and fetched repository file contents and recent file-level commit histories using GitHub's public interface. The primary-file audit includes all 15 current Superpowers skills and a purposive sample of high-install skills and official vendor examples. The ranking is an install-count snapshot, not measures of quality, unique users, or representative sampling.

**Measured and replicated in direction** means separate studies converge on a mechanism; it does not imply an exact independent reproduction of a numerical estimate. **Measured once** means a reported experiment without located independent replication. **Maintainer evidence** is reported testing by the artifact author, not independent. **Consensus** means recurring recommendations in multiple primary guides. **Inference/opinion** is clearly distinguished. Where confidence intervals (CI), seed repetitions, funding, or blinding cannot be established, they are not invented.

The denominators differ: task pass rates, fractional acceptance-test pass ratios, rubric scores, retrieval NDCG, procedural compliance, and fraction of initially failed runs repaired are different endpoints. A task-specific hint about the known fix differs from a generic reusable guide. Forced loading differs from autonomous discovery. Multiple studies reuse SkillsBench, so they are not independent samples. No meaningful universal pooled effect or ranking of phrasing choices can be computed.

## 1. Evidence table

All links point to the paper or a specific revision. All checked 19 Dec 2026. PP = percentage points. Deterministic verifier means no subjective outcome judge, not that the human study designers were blinded. Unless indicated, independent replication and author/test funding beyond affiliations are not established. Most studies are preprints; the conclusions are conditional on their stated tasks and evaluation.

### Q4 evidence

| Study/version, publisher | Intervention and model/task design | Sample, repeats, evaluation | Effect and variance | Status, limitations |
|---|---|---|---|---|
| [SWE-Skills-Bench v2](https://arxiv.org/abs/2603.15401v2), 27 Oct; Nanjing U, MBZUAI, SCUT, Griffith; [code](https://github.com/ControllableModel/SWE-Skills-Bench) | Explicit native skill invocation vs no skill; 98 public SWE skills paired with actual repositories; Codex GPT-5.4-mini/Kimi-K2.6; Claude Code Kimi-K2.6/Haiku 4.5 | 980 requirements (10 per skill), 4 model–harness cells, 3,920 matched pairs/7,840 runs, once per arm; executable acceptance checks | 76.59→76.93% mean check pass ratio (+0.34pp); 4 significant positive, 2 negative, 92 not significant; Viper +17.7pp; asyncio-patterns −17.0pp; skill deltas correlations −.11 to .21; 40/98 reverse sign with same Kimi model across harnesses | Measured once, earlier v1 smaller not independent replication. Requirements derived from skills and selected for executable verification; 10 requirements/skill have limited power. Not skill triggering or pure authorship comparison. |
| [From Availability to Utility v1](https://arxiv.org/abs/2612.01715v1), 1 Dec; UNSW/Macquarie | Matched package + optional hint vs no package; hint-only, package-only, read-first controls; OpenHands SDK, GPT-5.5, Sonnet 4.6, Qwen3.7-Plus, MiniMax M3 | 87 SkillsBench tasks, 4 models, 3 independent trials/arm, 2,088 primary runs; majority of 3 per 348 paired cells; deterministic verifier | 32.2→42.0% (+9.8pp, task-cluster CI 4.9–14.7); 57 recoveries, 23 regressions; discovery 44.5%, read 43.4%, direct code reuse 9.2%; explicit reading +18.4pp vs package only (CI 11.2–25.6). Claude +21.8pp, Qwen +3.4pp; only Claude individually significant | Measured once; shares SkillsBench tasks, model calls done July. Clean matched packages, not selection among thousands. Reading vs non-reading observational; control is causal for prompt/package intervention. |
| [What Makes an Agent Skill Effective? v1](https://arxiv.org/abs/2612.12725v1), 8 Dec; Pasha et al. | Full vs no skill vs remove procedure/examples/validation/recovery sections mechanically; Claude Code Haiku 4.5/Sonnet 5; SWE-bench Lite and repo QuixBugs | 12+12 tasks, six conditions, 2 models, six independent trials/cell = 1,728 trajectories; deterministic SWE/hidden pytest tests; task bootstrap/permutation | SWE Haiku 30.6% (CI 11–51)→88.9% (76–99); Sonnet 80.6% (64–94)→100%; QuixBugs Haiku 90.3→91.7%, Sonnet 100→100. Procedure removal first-target-edit delay +6.7% of step budget (p<.001), recovery +2.1% (p=.043); examples and validation timing not detectable; no single section removal significant in pass rate. Trial halves varied up to 16.7pp | Measured once. Crucial limitation: 10/12 SWE skills state the required change, and reference-file localization is supplied; not transferable proof of generic skills. Ceiling effects and low task count. |
| [EvoSkill v2](https://arxiv.org/abs/2610.25931), Oct 19 (revised Oct 23); Sentient Labs | Persistent evolver vs SkillOpt/SkillBoost, unchanged Claude Code solver; fine-grained versus binary feedback; Sonnet 5.5 spreadsheets / Haiku 5.5 banking, stronger or matched evolver | Spreadsheet 57 train /57 select /104 held out, 3 tries each = 312 held-out episodes/skill; banking 19/20/31 tasks, 93 held-out episodes; cell-value/database/tool-action verifiers | Fine feedback: 81→126/312 spreadsheet (+14.4pp), best rival 102/312 (+7.7pp vs rival); banking 26→48/93 (+23.7pp), best rival 43 (+5.4pp). Haiku self-author 46/93 (+21.5pp); sparse spreadsheet 105 vs 107 SkillOpt; optimizer-only cost $0.53 vs $6.65 sparse. | Measured once, transfer on held-out tasks. Fine-grained feedback differs across optimizers; one training trajectory per method/setting; costs exclude solver and some versions differ. |
| [SkillPlumber v1](https://arxiv.org/abs/2611.25429v1), 19 Nov; Tan et al. | Instruction-level coverage guides repeated targeted skill repair vs outcome-only SkillRevise and CoEvoSkills; GPT-5.5, Opus 4.8, DeepSeek-V4-Pro; SkillsBench, SkillLearnBench, SWE-Hard | 87+50+70=207 tasks per executor; up to five revisions; deterministic target tests, LLM coverage labels; replay final skills 3 times on selected failed tasks | 64.7–70.5% solved, +25.6–30.4pp vs initial skill, +8.7–14.0pp vs strongest comparator; removing coverage on GPT-5.5 SkillsBench recovers 19 not 24 (−20.8% relative). Replay delta +5 tasks with bootstrap CI 0.3–9.7 on 52 initial failures | Measured once. Repeated repair on same tasks is not held-out transfer/reusable skill proof; compare matched budgets and distinguish eventual success from first-run pass. |
| [SkillBoost v4](https://arxiv.org/abs/2607.26643v4), 24 Nov; Lin et al.; [implementation](https://github.com/HQ-Lin/SkillBoost) | Constrained exploration/exploitation, localized edits, regression-bounded acceptance; compare human, one-shot and optimized skills | 23 model–benchmark cells; optimizer and target varied; full study reports benchmark-specific scores rather than one effect | In Table I, SkillBoost beats SkillOpt in all 20 core model–benchmark cells: +8.97 points mean, SD 7.11, paired p=1.92e−5; +6.33 vs per-cell strongest baseline (SD 5.96). Example Opus 4.6 Spreadsheet 50.0 no skill, 72.5 human, 75.0 one-shot, 82.5 optimized. Qwen-3.6-plus ALFWorld 60.6/62.3/56.9/87.5. Table XV same-content structured vs scrambled: +2.0 BFCL, +0.6 ALFWorld, +7.2 LiveMath, +2.5 Spreadsheet on Qwen-3.7-max. Authors count 23 configurations; variance across cells, not task-level or repeat-level variance. EvoSkill v2 independently compares against a version of SkillBoost | Measured once for author comparisons. EvoSkill v2 is a competing replication/comparison with different feedback and data; not proof universal superiority. |
| [Benchmarks Are Surprisingly Compaction-Friendly v2](https://arxiv.org/abs/2610.31778v2), 20 Nov; Salle et al. | OpenCode fixed, five compaction strategies, three frontier models, PaperBench/ProgramBench/PostTrainBench; additional SWE-chat real sessions | SWE-chat 44 sessions, 269 labeled constraints; judge-based omission analysis. Benchmark graders vary; some agent trajectories judged by Sonnet 5 | Process and prohibition instructions ~6× likelier to disappear than product requirements; no strategy consistently beats default self-summary; some alternative strategies lose up to 20 points | Measured once; constraint preservation not identical to adherence. Benchmark success can conceal guideline loss. |
| [Superpowers v7.0.1–v7.1.0 release notes](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/RELEASE-NOTES.md), 21 Oct, 3 Nov, 11 Dec; Prime Radiant/community | Before/after concrete skill revisions; Claude Code, Cursor CLI, Gemini; blind-graded brainstorming prompts in November | 24 before/after design-document scenario; 33 conversations; 35 opening replies; separate worktree and branch tests 24/9 and 21/21 repeats | Skipped design without approval 24/24→3/24; filler questions 41→23, why elicited 28/33→33/33, premature builds 4→0. Dec generic why question 15/35→6/35; unsafe branch commits 21/21→0/21; worktree deletion 24/24→0/9 | Maintainer evidence (not independent). Behavioral endpoints, narrow pressure tests, not task quality or independent sample. Only brainstorming explicitly described as blind graded. |

### Earlier 2026 foundations (not assumed superseded simply because older)

| Study/version, publisher | Intervention and design | Sample/repeats/scoring | Effect | Limits |
|---|---|---|---|---|
| [SkillsBench v4](https://arxiv.org/abs/2602.12670v4), 14 Jun; BenchFlow multi-institution team; infrastructure/API assistance acknowledged; [release](https://www.skillsbench.ai/blogs/skillsbench-1-1), [repo](https://github.com/benchflow-ai/skillsbench) | No skills vs curated bundles; 18 model/harness configs across Claude Code, Codex, Gemini CLI, OpenHands; 3 dedicated configurations also one-shot self-generated | 87 tasks, 8 domains; 3 trials per task/arm; 9,396 paired-arm trajectories, deterministic tests | 33.9→50.5% (+16.6pp), config lift +4.1–25.7pp; SWE +11.6pp (16 tasks); 13/87 tasks negative. Self-generated −8.1, −11.3, −11.5pp vs no skill (Opus 4.7, GPT-5.5, Gemini 3.1 Pro). Compact +19.0pp; standard +21.5; detailed +14.5; comprehensive +0.7; 1, 2–3, 4+ modules +18.0/+19.0/+10.1 | Direction of curated lift supported in other studies, not exact replication. Revision 1's +16.2pp was a different roster/configuration; do not combine. Length/number grouped post hoc, confounded by domain/content. Curated vs self-generated confounds source/experience. |
| [Evaluating AGENTS.md](https://arxiv.org/abs/2602.11988), Feb 12; ETH Zurich/LogicStar, ICLR MemAgents | None vs default /init-generated vs developer-committed repository rules; Codex GPT-5.2, GPT-5.1 mini; Claude Code Sonnet 4.5, Qwen Code Qwen3-30B | SWE-bench Lite and 138 CTXbench tasks across 12 Python repos; one sample per agent/task/condition; tests; GPT-OSS-120B trace coding | Generated rules −0.5pp SWE, −2pp CTX (p=.87/.37); +20/23% cost; developer rules +2.4pp vs none (p=.21), beat LLM (p=.038); more tests, traversal, reasoning; generating with stronger model inconsistent | Measured once; developer-committed provenance not verified human-only; task descriptions standardized; no test of prose editing alone. Outcome tests may not reward conventions; tables vs text in introduction summarize differently. |
| [Guardrails Beat Guidance v2](https://arxiv.org/abs/2604.11088v2), 28 May; Zhang et al., Amazon/HSBC affiliations | CLAUDE.md curated/random/popular/matched/mismatched/shuffled, rule count/type, 18-rule ablations; Opus 4.6 Claude Code | 679 files/25,532 rules mined; 500 SWE Verified screened ×3; 58 discriminative tasks (35 ablation); 3,544 experimental +1,500 screening runs; paired tests; ~$2,000 API | Curated/random +13.8pp on selected subset (50→63.8%); matched/wrong/shuffled similar; flat from 0 to 50 rules; individually favorable rules negative constraints; unfavorable positive directives | Measured once; polarity confounds scope/type, small ablation subset, one model. Screening enriches variable tasks. This is about persistent rules, not on-demand procedures. Not proof random rules improve arbitrary tasks. |
| [Skills in the Wild v1](https://arxiv.org/abs/2604.04323v1), 6 Apr; Liu et al. | Gold matched vs retrievable/real-world skills and refinement; ~34k library, skill selection and task alignment | SkillsBench tasks plus Terminal-Bench 2; compare conditions; benchmark verifiers | Performance advantage falls in less curated settings, often near no-skill; Terminal-Bench Opus 4.6 57.7→65.5% with retrieval/refinement | Measured once, retrieval method and content varied together. Complementary to December uptake study. |
| [SkillSeek](https://arxiv.org/abs/2609.38822), 30 Sep; Yang et al. | Compare retrieval strategy, indexed text, top-k, stage-1 depth, backbone and pools; OpenHands | 89 tasks, 4×11 grid; single-trial sweep; missing outcomes zero | Structured retrieval representation +2.2pp vs name+description, +3.2pp vs appending first 800 body characters in one setting; top-3 36.0%, top-5 36.0%, top-10 36.9%; BM25 parity with costly LLM loop in 3/4 settings; spend $27.54 vs $51.30 in cost comparison | Measured once; no uncertainty from repeated full runs; alternative retriever is not native description authoring. No universal installed-skill-count limit. |
| [SkillRet v1](https://arxiv.org/abs/2605.05726v1), 7 May; Cho et al. | Retrieval ranking vs baseline methods using skill query/tag taxonomy | 17,810 public skills, 63,259 training samples, 4,997 evaluation queries/disjoint pools | Specialized retriever +13.1 NDCG@10 points vs best prior, +16.9 vs off-the-shelf; model fine-tuning result is contextual only (not an authoring recommendation) | Measured once; retrieval relevance score does not measure end-task success. |
| [Skill-Use v1](https://arxiv.org/abs/2608.04828v1), 5 Aug; Tencent Hunyuan | Skill name/short description available, full file fetched autonomously; trigger/compliance/boundary separated | 79 real skills, 177 executable tasks, 9 domains, 8 LLMs/2 harnesses, 1,314 trajectory rubric items; judge-based | Strongest combined score .613, trigger and compliance separate failure modes, rankings vary by harness | Measured once; skill-exclusive criteria selected intentionally, not user utility, not direct comparison of styles. |
| [Skill Coverage](https://arxiv.org/abs/2606.20659), 9 Jun; Tan et al. | Rewrite only emphasis on observable failed instructions vs originals | 87 SkillsBench tasks, 202 task-associated skills, 5 agent-model configs (Codex/Claude Code/OpenHands), 3 reruns each; human-checked DeepSeek V4 Flash coverage judge; deterministic task verifier | Only 38.66–45.51% of constraints covered per trajectory; 16.0% mean recovery rate among failed tasks after targeted emphasis | Measured once, same tasks rerun; recovery fraction not pp; no general capitalization, repetition or typography experiment. |
| [A Framework for Evaluating Agentic Skills at Scale](https://arxiv.org/abs/2606.17819), 16 Jun; Shaposhnikov et al. | With vs without real skills, scoring both goal and instruction adherence | ~500 skills and 1,000 skill-derived tasks; 19 proprietary/open-source agent-model configs; Sonnet 4.6 judge sees trajectories, human spot checks | Overall rubric uplift +5.5 to +22.1 points; Sonnet 4.6 adherence 49.0→85.9, goal 89.8→97.0; Opus 4.8 adherence 59.8→88.0, goal 93.3→97.5 | Measured once. Rubric favors skill-dependent behavior by construction; single judge potential family bias; not binary solve rate. |
| [SkillLearnBench](https://arxiv.org/abs/2604.20087), 22 Apr; CMU/Amazon AGI; [repo](https://github.com/cxcscmu/SkillLearnBench) | One-shot, self-feedback, teacher feedback, skill creator; continual learning from traces | 20 skill-dependent tasks across 15 subdomains, instances varied; six generators (Haiku 4.5, Sonnet/Opus 4.6, Gemini 3.1 Flash Lite/Pro and 3 Flash), fixed Sonnet 4.6 solver, 100 turns; main single trial, three repeats of representative seed instance; GPT-5-mini judges relevant quality/trajectory metrics. | No skill 10.17%, human 74.50%, one-shot 30.44%, self-feedback 31.08%, teacher 27.47%, skill creator 27.33%; repeat seed SD for generated accuracy ~13–17pp, human 25.98pp. Token per solve: 727K none, 590K human, 390K self-feedback. Human coverage 92.77, automated 36.63–41.12. All four techniques improve baseline, none close human; higher-capability generators inconsistent. External feedback can help repeated evolution while self-feedback alone can drift. | Measured once. Small heterogeneous sample. Stronger drafting model no consistent win. |
| [EvoSkill v1](https://arxiv.org/abs/2603.02766v1), 3 Mar; Alzubi et al. | Evolve multi-agent skill folders from failures with held-out Pareto selection; frozen model | OfficeQA and SealQA; separate zero-shot BrowseComp transfer | OfficeQA 60.6→67.9% (+7.3pp), SealQA 26.6→38.7 (+12.1pp), transferred skill +5.3pp BrowseComp | Measured once; v2 different method/task experiments, not exact replication. |
| [Trace2Skill v1](https://arxiv.org/abs/2603.25158v1), 26 Mar; Ni et al. | Distill multiple local trajectory lessons, consolidate; augment human-written or draft from scratch | Spreadsheet/VisionQA/math tasks; cross-model/OOD tests, including Qwen3.5-35B to 122B | Beats official xlsx skill on evaluated tasks; up to +57.65pp WikiTableQuestions cross-scale transfer (maximum, not mean) | Measured once; lack of controlled human editing condition; domain-heavy workflows. |
| [SkillOpt](https://arxiv.org/abs/2605.23904), 22 May, updated June; Microsoft Research; [code](https://github.com/microsoft/SkillOpt) | Expert and one-shot GPT-5.5 drafts vs Trace2Skill, TextGrad, GEPA, EvoSkill, adaptive bounded skill patches and validation | 6 datasets, 7 target models, direct chat/Codex/Claude Code; 52 model×task×mode cells; common held-out split and scorer; some single-turn results excluded from coding-agent application | GPT-5.5 agent modes +24.8pp Codex and +19.1 Claude vs no skill, +14.0/+3.2 vs EvoSkill. 52/52 best/tied across all modes including chat; removing rejected-edit memory −1.6/−4.6/−2.4 points; omitting meta+slow update SpreadsheetBench 77.5→55.0 | Measured once, author comparison; 52 cells not independent samples; no equal-human-effort arm; not a coding-specific benchmark. EvoSkill v2 disputes strict acceptance advantage on noisy feedback. |
| [Library Drift v1](https://arxiv.org/abs/2605.19576v1), 19 May; Amazon-affiliated authors | Append-only self-evolution vs retirement, active cap, authoring prior; eight governance ablations | MBPP+ hard-100 over 100 rounds, held-out pass@1 | 0.258 baseline→0.584 late-window mean; early retirement can harm; false positives and declining retrieval with unbounded growth | Measured once; narrow program-synthesis setting, nonstationary rolling result not matched one-shot gain. |
| [SLBench](https://arxiv.org/abs/2607.09016v1), 10 Jul; Chen et al. | Logical relations (preconditions, constraints, overrides, recovery), Codex/Claude Code, six backbones; scaffolded checks vs default | >5,000 skills surveyed; 86 executable cases; human audit | 70% of scanned skills contain logical relations; unsafe-rate up to 70%; intervention reduces violations 63% on targeted tasks | Measured once; intentionally challenging tasks, scaffold intervention not wording-only. |
| [HANDBOOK.md v3](https://arxiv.org/abs/2607.25398v3), 3 Aug; Panavas et al., Scale AI | Long standing enterprise policy, multi-tool tasks, not cosmetic output format | 65 tasks in 10 simulated companies, deterministic state/trace checks, no LLM grader | Best strict pass 36.2% (Fable 5 max); most frontier configurations under 25%; tolerating one omitted criterion roughly doubles leading results | Measured once; long policy benchmark not skill-specific length or ordering intervention. |

Supplementary evidence: [EffiSkill](https://arxiv.org/abs/2603.27850v1) mines reusable operator/meta skills for code efficiency, improving optimization success by 3.69–12.52pp over strongest baseline; retrieval/composition are coupled. [Trace2Skill for EDA](https://arxiv.org/abs/2605.21810v1) uses verifier-backed feedback to localize and revise hardware workflows, but task-specific skills and richer evaluation feedback complicate attribution. [GEPA (ICLR 2026)](https://proceedings.iclr.cc/paper_files/paper/2026/hash/0e9e708b6f48e14fd0ac29e167413f76-Abstract-Conference.html) is relevant as reflective trajectory-based optimization, not as evidence for arbitrary single-turn prompting style. [AgentIF](https://agentif.github.io/) updated its configuration in October 2026 (three runs and a new judge); older leaderboard results are not directly comparable. [Ling et al.](https://arxiv.org/abs/2602.08004) analyzed 40,285 marketplace skills: distribution and duplicate intent are ecosystem evidence, not outcomes.

## 2. Human versus agent authorship: what is actually compared?

| Authoring method | What the evidence supports | What remains unproven |
|---|---|---|
| Human/expert curated | SkillsBench curated packages substantially beat model-only drafts; SkillLearnBench verifies human skills 74.5% vs 27.3–31.1% for four generated methods, fixed solver; developer-committed AGENTS.md beat /init-generated rules. | Same information, same time, same tools, different writer. Expert curated may include agent assistance. |
| One-shot agent draft | Underperforms no-skill in latest SkillsBench self-generation cells; generic repo docs add cost without detected benefit. Can be a useful first scaffold if grounded in user-provided information. | Does not establish that all AI drafts are bad, or that hand-editing the same draft improves it. |
| Human-edited agent draft | Public histories show real co-authorship and human-directed changes, e.g. frontend-design and hyperframes; no matched causal estimate found. | Incremental effect of editing for readability rather than content, time/effort parity, cost advantage. |
| Automatic trajectory-driven optimization | SkillOpt, EvoSkill, SkillBoost, Trace2Skill and SkillPlumber show substantial context-specific gains; SkillLearnBench shows varied outcomes. | Universal best optimizer; generalization beyond the evaluated task families; independent replication on ordinary coding agents at organization scale. |

The counterexample to a blanket “human always wins” rule is SkillBoost v4 Table I: one-shot already beats human Opus 4.6 on SpreadsheetBench (75.0 vs 72.5), and optimized instructions beat both (82.5). Conversely, SkillLearnBench human-authored skills beat all four machine methods by a large margin even when the solving agent is fixed.

The likely mechanism is *information acquisition plus selection*, not authorship as such. A prompt-only agent has no new information except the task and its latent knowledge, whereas an expert or a feedback loop can supply missing domain knowledge, exact tool affordances, and observed failure modes.

Optimization can also win with readable language: SkillOpt reports compact, versionable text with median ~920 tokens across case studies, and only one to four accepted edits. No evidence that opaque machine phrasing is required.

## 3. Property-by-property verdict

| Property | Verdict | Evidence and boundary |
|---|---|---|
| Length/token budget | Focus helps; excessive irrelevant content hurts in some settings | SkillsBench length groups correlate, not randomized; SWE-Skills-Bench detailed templates cause interference; AGENTS.md length/category analysis not strong predictor, extra cost. No universal ideal number. |
| Order/position of rules | Mixed; explicit procedure helps behavior; ordering itself unproven | December ablation removal delays first target edit; Guardrails shuffled files match curated generic rules; not same semantic ordering experiment. Compaction truncation demonstrates position matters if text is removed. |
| Reasons vs bare rules | Untested as controlled general comparison; maintainer evidence | TDD July commit reports removing rationale weakened test-first behavior; no study isolates equivalent rule + reason vs bare rule at equal budget. Anthropic skill creator recommends reasons rather than blanket mandates. |
| Positive vs negative | Negative scope constraints helpful in one persistent-rule study; positive generic directives sometimes hurt | Guardrails v2; polarity confounded with rule type and action scope. Dec SWE component study suggests positive procedure can still help operational tasks. |
| Examples & counterexamples | No detectable end-pass effect in small ablation; possible targeted benefit | December component study −1.4pp Haiku removing examples; ceiling and power limit. SWE-Skills harmful examples/templates override explicit task paths. |
| Checklists/numbered procedures vs prose | Procedure content helps some behaviors; hierarchy helps in one controlled formatting ablation; numbering vs prose untested | December component study −6.9pp Haiku on removal (not significant) and +6.7% step-budget delay. SkillBoost v4 Table XV removes Markdown structure preserving content; scores drop 0.6–7.2 points on four Qwen-3.7-max benchmarks. Not a pure numbering comparison. |
| Persona/role statements | Untested as same-content comparison | Guardrails includes persona category but content and type vary. Official simplifier/review role is operational scope, not proof persona helps. |
| Domain terminology vs plain wording | Untested as same-content comparison | Exact named tool/library helped Viper; this demonstrates specific knowledge not jargon superiority. |
| Progressive disclosure | Helps manage delivered context; causal task-outcome advantage not isolated universally | Skill-Use shows retrieval/compliance bottlenecks; December uptake experiment explicit reading helps; SkillsBench compact modules correlated. Superpowers trimmed files for compaction. |
| Bundled scripts vs described steps | Uncertain; distinguish execution affordances and docs | December uptake: among 39 recoveries after skill read, 33 documentation-only and six code reuse; post hoc engagement, not randomized scripts-vs-docs. Skill creators recommend scripts for deterministic repetition. |
| Output templates / machine-readable handoff | Helps where contract is explicit and checkable; rigid templates can hurt | SWE-Skills-Bench asyncio failure due to template overriding task requirements; SkillOpt largest lifts in workflow/format tasks; December uptake identifies incomplete artifacts and output contract errors. Direct fixed-format vs prose causal comparison not found. |
| Redundancy / repetition | Targeted reinforcement can help; broad repetition untested | Skill Coverage strengthened observed failed instructions and recovered 16% of failures; Superpowers pruned duplicative sections, reports rationale exceptions. |
| Capitalized imperatives | Untested | Superpowers uses them, Anthropic advises explaining rationale. No capitalization-only controlled coding-agent experiment located. |
| Hedging, human-natural vs machine-flavored prose | Untested | No paired semantic-preserving human vs machine readability intervention found. Avoid treating stylistic preference as measured efficacy. |

## 4. Triggering and scaling

Three variables: discoverability (listed/retrieved), selection (call the appropriate skill; abstain on near misses), and conversion (perform the skill correctly). A high trigger rate without precision may worsen aggregate outcomes. Native invocation, search retrieval and task results must not be equated.

- December uptake under a deliberately weak discovery hint: 44.5% inspect, 43.4% read; explicit reading yielded +18.4pp vs package alone. Not proof an individual description wording works.
- Skill-Use found trigger and compliance separate and harness-dependent.
- SkillSeek's September study tested 34K–marketplace retrieval, found semantic retrieval with richer indexing useful, but top-k gains saturated in one setup. It does not establish the number of native coexisting skills before degradation.
- [Agent Skills specification](https://agentskills.io/specification): name max 64 chars; description max 1,024 chars; recommendation to keep core body small and defer optional details. Specification constraints are not efficacy estimates.
- [Claude Code skills docs](https://code.claude.com/docs/en/skills): combined description/when_to_use display truncated at 1,536 characters; put decisive use case early. Description fallback differs by harness.
- [Codex current skills guide](https://developers.openai.com/codex/skills): default initial list uses names/paths, descriptions optionally included; budget 2% context or 8,000 chars if unknown, configurable to 10,000 tokens. Descriptions shorten first; excess skills omitted with warning. This explicitly undermines advice assuming descriptions are always present.
- Anthropic skill-creator advocates realistic trigger/negatives and description optimization on held-out queries, with three repeated calls. That is a shipped procedure, not independent evidence that wording is optimal.
- Superpowers changed description summaries to trigger-only wording after reports of agents treating description as a substitute for the body ([Dec 2025 commit history of dispatching-parallel-agents](https://github.com/obra/superpowers/commits/main/skills/dispatching-parallel-agents/SKILL.md)). Vercel find-skills clarified when to abstain in Dec 2026. These are practitioner observations, not calibrated precision/recall estimates.

Recommendation: name the task and distinguishing conditions, include common genuine user phrasings, state key exclusions, avoid promising broad capabilities already handled normally, and explicitly invoke critical/high-risk workflows. Do not optimize raw invocation rate alone. No controlled universal curve for 10, 25, 50, 100 installed skills exists in the evidence reviewed.

## 5. Long-run adherence and maintenance

Long-context models are not reliable policy enforcers. HANDBOOK.md fails strict policy adherence at high rates. Compaction drops work-process instructions more than product intent; Skill Coverage finds many constraints never exercised. The Superpowers 7.0.1 release recorded Claude Code reinserting 20,000-character skill prefixes after compaction, losing the fix-round limit and running 18 rounds in one session. The published 7.1.0 rule is to keep each core skill below 20,000 bytes and startup skills under 500 words; this is harness-specific engineering guidance, not a universal quality optimum. Use an external state/ledger or executable gate for costly/irreversible actions (SLBench supports scaffolded constraint checks). Re-read the source before irreversible phases and post-compaction where feasible; that authoring mitigation has not been independently quantified.

Library Drift supports outcome-driven pruning, bounded active collections and preserving evidence for each update; premature retirement is also harmful. SkillLearnBench shows unguided self-feedback drifts. SkillOpt supports bounded edits and validation gates; EvoSkill v2 argues strict gating on noisy scores is counterproductive and instead uses repeated training attempts plus stateful follow-through. Reconcile this by using regression evidence and stable held-out checks at deployment, not blindly accepting or rejecting every local patch using noisy singleton outcomes.

## 6. Primary-source anatomy and adoption

Files were fetched by exact latest file-affecting commit as of 19 Dec. Counts include frontmatter and code; bytes are actual UTF-8 response bytes, words whitespace-delimited, lines physical source lines. Not token estimates. For historical files, the latest change to that file need not coincide with repository release tag. Git author/co-author metadata is evidence of recorded contribution, not proof of what percentage of text a human or agent composed. Unless specifically documented, authorship proportions and validation are unknown.

The official Claude Code docs confirm bundled review/debug/loop/etc. Their installed private prompt body is not assumed equivalent to a public plugin. The public official code-review command and code-simplifier agent are inspected as separate, readable artifacts. Codex review-agent is a public bundled sample. OpenAI's old skills catalog points users toward current [OpenAI Plugins](https://github.com/openai/plugins), so both generations are included.

Marketplace snapshot: [skills.sh](https://skills.sh/) all-time list had find-skills ~4.9M, agent-browser ~2.1M, design-mobile-apps ~2.1M, hyperframes-cli and hyperframes ~2M, media-use ~1.9M, grill-me ~1.7M, frontend-design ~1.3M, Vercel React best practices ~1.0M. Install counts are not unique active users. The sample emphasizes these plus coding-specific canonical files rather than a catalogue of every marketplace entry.

### Source comparison
| Exact file (commit-pinned) | Physical length | Structure / authored and tested / revision decisions |
|---|---:|---|
| [obra/brainstorming](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/brainstorming/SKILL.md) (522986dabe61, 2026-12-12) | 355 lines; 3,143 words; 17,707 B | Conversational decision tree, progressive approval gates and small-change exceptions. Maintainer blind-graded trials and October/November/December retuning. Latest recorded commit author: Drew Ritter. |
| [obra/diagnosing-superpowers](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/diagnosing-superpowers/SKILL.md) (522986dabe61, 2026-12-12) | 121 lines; 1,068 words; 6,958 B | Harness diagnosis workflow and privacy boundaries; Dec Gemini issue-draft privacy test. Latest recorded commit author: Drew Ritter. |
| [obra/dispatching-parallel-agents](https://github.com/obra/superpowers/blob/6dbbbda3baeff8407f3dddb0cc9e8a9495a273bc/skills/dispatching-parallel-agents/SKILL.md) (6dbbbda3baef, 2026-07-05) | 167 lines; 865 words; 6,078 B | Independent domains, isolated context, focused handoff and integration. July removed social proof; Dec 2025 description trigger correction. Latest recorded commit author: Jesse Vincent. |
| [obra/executing-plans](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/executing-plans/SKILL.md) (522986dabe61, 2026-12-12) | 346 lines; 3,256 words; 19,928 B | Task loop and ledger with final checks and workspace protections. Q4 branch-control behavior tested by maintainers. Latest recorded commit author: Drew Ritter. |
| [obra/finishing-a-development-branch](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/finishing-a-development-branch/SKILL.md) (522986dabe61, 2026-12-12) | 286 lines; 1,854 words; 11,376 B | Tests, user choice, exact git commands and cleanup constraints. Q4 before/after deletion test. Latest recorded commit author: Drew Ritter. |
| [obra/receiving-code-review](https://github.com/obra/superpowers/blob/3fb75974186ea7fada621d8ab77b3b02169baf57/skills/receiving-code-review/SKILL.md) (3fb75974186e, 2026-07-05) | 205 lines; 913 words; 6,203 B | Review feedback as hypothesis, verify before complying, forbidden phrases/examples; July pruning. Latest recorded commit author: Jesse Vincent. |
| [obra/requesting-code-review](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/requesting-code-review/SKILL.md) (522986dabe61, 2026-12-12) | 69 lines; 366 words; 2,522 B | Delegation template and stop conditions. Q4 updated review instructions; no independent effect estimate. Latest recorded commit author: Drew Ritter. |
| [obra/subagent-driven-development](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/subagent-driven-development/SKILL.md) (522986dabe61, 2026-12-12) | 344 lines; 2,928 words; 19,980 B | Model selection, bounded fix/review loop and completion contract; helper scripts and prompt templates. Q4 compaction and workspace-target fixes. Latest recorded commit author: Drew Ritter. |
| [obra/systematic-debugging](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/systematic-debugging/SKILL.md) (522986dabe61, 2026-12-12) | 283 lines; 1,456 words; 9,536 B | Root-cause gate, four ordered phases, red flags and recovery; supporting tracing/waiting techniques. Test scenarios removed from deployed directory Nov 2026. Latest recorded commit author: Drew Ritter. |
| [obra/test-driven-development](https://github.com/obra/superpowers/blob/5bf4e78011075bcfc0dc295f0724994cd123ee71/skills/test-driven-development/SKILL.md) (5bf4e7801107, 2026-09-19) | 330 lines; 1,475 words; 9,578 B | Test-first gates, worked bug fix, anti-rationalization table, good-tests reference. July maintainer ablation reported rationale deletion worsened test-first behavior. Latest recorded commit author: Jesse Vincent. |
| [obra/using-git-worktrees](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/using-git-worktrees/SKILL.md) (522986dabe61, 2026-12-12) | 190 lines; 1,330 words; 8,671 B | Concrete environment detection, isolation, fallback commands and clean baseline. Cross-harness constraints. Latest recorded commit author: Drew Ritter. |
| [obra/using-superpowers](https://github.com/obra/superpowers/blob/5bf4e78011075bcfc0dc295f0724994cd123ee71/skills/using-superpowers/SKILL.md) (5bf4e7801107, 2026-09-19) | 65 lines; 492 words; 3,192 B | Short startup router, priorities and invocation instructions. June compressed always-on text; no independent test. Latest recorded commit author: Jesse Vincent. |
| [obra/verification-before-completion](https://github.com/obra/superpowers/blob/3be5aad3dd2400ef23b15680969f4bcd3b6d7b8b/skills/verification-before-completion/SKILL.md) (3be5aad3dd24, 2026-07-05) | 120 lines; 580 words; 3,646 B | Evidence gate and failure/rationalization tables. July removed persuasion and recap, keeping gate. Latest recorded commit author: Jesse Vincent. |
| [obra/writing-plans](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/writing-plans/SKILL.md) (522986dabe61, 2026-12-12) | 204 lines; 1,637 words; 10,307 B | Plan template, exact steps with completion tests, global constraints and review focus; Q4 refinements. Latest recorded commit author: Drew Ritter. |
| [obra/writing-skills](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/writing-skills/SKILL.md) (522986dabe61, 2026-12-12) | 399 lines; 2,423 words; 16,760 B | TDD analogy, pressure tests, examples, rationalization tables and resource routing; meta-skill in a human-maintained collection. Release testing documented, individual effect not established. Latest recorded commit author: Drew Ritter. |
| [anthropics/code-review.md](https://github.com/anthropics/claude-plugins-official/blob/c905cd8fec340e465dd66990b82b95b6e45db212/plugins/code-review/commands/code-review.md) (c905cd8fec34, 2026-10-26) | 110 lines; 1,179 words; 7,329 B | Read-only defect review command; parallel specialized reviews, verification, optional inline comments; Oct commit credited Claude, human/agent mix not known. Latest recorded commit author: Claude. |
| [anthropics/code-simplifier.md](https://github.com/anthropics/claude-plugins-official/blob/ceb9b72b4c4c20ad39efce780edd0aabe80ebce3/plugins/code-simplifier/agents/code-simplifier.md) (ceb9b72b4c4c, 2026-01-09) | 52 lines; 433 words; 3,129 B | Operational role, preserve behavior, modified scope, clarity and project conventions; introduced Jan 9 by Boris Cherny. No comparative test located. Latest recorded commit author: Boris Cherny. |
| [anthropics/frontend-design](https://github.com/anthropics/skills/blob/41bbe19d1a1a7eaab5e7bb9050a417e5c6cffc8f/skills/frontend-design/SKILL.md) (41bbe19d1a1a, 2026-09-03) | 71 lines; 1,516 words; 9,390 B | Opinionated design principles, plan/critique loop and specificity, mostly prose. Dec 2025 export commit explicitly Claude-coauthored; September avoid generic defaults. Latest recorded commit author: william qian. |
| [anthropics/pdf](https://github.com/anthropics/skills/blob/2c5958ecac7cee2b583967a2c4981d0f4a75c579/skills/pdf/SKILL.md) (2c5958ecac7c, 2026-11-06) | 314 lines; 1,006 words; 8,058 B | Library APIs and code examples, routing to forms/reference documents, bundled scripts; November license change. No independent package-specific outcome test. Latest recorded commit author: Mahesh Murag. |
| [anthropics/skill-creator](https://github.com/anthropics/skills/blob/b0cbd3df1533b396d281a6886d5132f623393a9c/skills/skill-creator/SKILL.md) (b0cbd3df1533, 2026-03-06) | 485 lines; 5,205 words; 33,168 B | Human-guided draft, baseline/skill comparisons, parallel evaluation scripts, viewer, description optimization and held-out queries; March optimizer subprocess change. Latest recorded commit author: zack-anthropic. |
| [designed-by-ai/design-mobile-apps](https://github.com/designed-by-ai/skills/blob/f47b51b1bccec1eb6394709edd0230db0c32863f/skills/design-mobile-apps/SKILL.md) (f47b51b1bcce, 2026-11-30) | 118 lines; 1,118 words; 8,746 B | API quick reference, setup/prerequisite, iterative screenshots and errors. Earlier 2026 commits explicitly AI-coauthored; Oct tested API/RN guidance, Nov error messaging. Latest recorded commit author: Stefano Faieta. |
| [heygen-com/hyperframes-cli](https://github.com/heygen-com/hyperframes/blob/f7da581a3008a7653305058e40a28bbf77640fb7/skills/hyperframes-cli/SKILL.md) (f7da581a3008, 2026-12-09) | 102 lines; 1,221 words; 8,216 B | Command-by-job reference, loop, failures and external references; Dec measure commands commit AI coauthored. Latest recorded commit author: WaterrrForever. |
| [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes/blob/14b604de7c7fe5f1531245dfbc6a0e4d81216177/skills/hyperframes/SKILL.md) (14b604de7c7f, 2026-12-19) | 83 lines; 1,300 words; 8,574 B | Editable artifact contract, work loop, conditional references; Dec doctor-before-design and timing instructions. Latest recorded commit author: Miguel Ángel. |
| [heygen-com/media-use](https://github.com/heygen-com/hyperframes/blob/0582d14217dd18dde02a66a3194a6649e0997f99/skills/media-use/SKILL.md) (0582d14217dd, 2026-12-10) | 63 lines; 864 words; 5,488 B | Conditional media sourcing/approval, compact references, executable CLI workflow; Dec sign-in and command error fixes. Latest recorded commit author: WaterrrForever. |
| [mattpocock/grill-me](https://github.com/mattpocock/skills/blob/fcf0071560d32913c9d4f820e0d7ca467c881619/skills/productivity/grill-me/SKILL.md) (fcf0071560d3, 2026-08-15) | 7 lines; 22 words; 157 B | Extremely short router to grilling skill; human author record and Claude-attributed August edits to explicit invocation wording. Length is stub, not full workflow. Latest recorded commit author: Claude. |
| [openai/review-agent](https://github.com/openai/codex/blob/83a418783707f4446aa832b2799d6cacfef75011/codex-rs/skills/src/assets/samples/review-agent/SKILL.md) (83a418783707, 2026-07-14) | 57 lines; 418 words; 2,661 B | Read-only defect-first review and structured findings, no mutation/delegation. July introduced for detached Codex review. Latest recorded commit author: jif. |
| [openai/frontend-testing-debugging](https://github.com/openai/plugins/blob/9d07fd08846a97e5414fbde239ac767793da3d41/plugins/build-web-apps/skills/frontend-testing-debugging/SKILL.md) (9d07fd08846a, 2026-05-06) | 142 lines; 1,462 words; 9,800 B | Browser vs Playwright branch, target flow, explicit QA report and validation checks; May Codex-labelled commit. No independent controlled test. Latest recorded commit author: khoi. |
| [openai/skill-creator](https://github.com/openai/skills/blob/4ab6e0fd99c6667163bc34173e3ed3a3fed75ebc/skills/.system/skill-creator/SKILL.md) (4ab6e0fd99c6, 2026-02-09) | 368 lines; 2,612 words; 18,664 B | Concise core, degrees of freedom, scripts/references/assets, scaffolding and validation; February stale references removed. Latest recorded commit author: Thomas Mustier. |
| [vercel-labs/agent-browser](https://github.com/vercel-labs/agent-browser/blob/4720bc3dd73f2c8f7c84f415adfa560330b924c4/skills/agent-browser/SKILL.md) (4720bc3dd73f, 2026-11-13) | 51 lines; 472 words; 3,306 B | Very short stub routes to CLI-version-matched core workflow and specialist references; Nov core slimmed and detail deferred. Latest recorded commit author: Railly Hugo. |
| [vercel-labs/react-best-practices](https://github.com/vercel-labs/agent-skills/blob/18e8440f8e9eebe072fe1617bf19af957e942a97/skills/react-best-practices/SKILL.md) (18e8440f8e9e, 2026-12-11) | 149 lines; 948 words; 7,254 B | 70 rules in 8 impact-ranked categories; individually linked rule examples, compiled reference; Dec 11 AGENTS.md renamed REFERENCE.md to avoid eager context leakage. Latest recorded commit author: Marvin Stickel. |
| [vercel-labs/find-skills](https://github.com/vercel-labs/skills/blob/48f4d097ff5bf9692d28d728c345356aecf85c25/skills/find-skills/SKILL.md) (48f4d097ff5b, 2026-12-15) | 140 lines; 806 words; 5,314 B | Intent/abstention, search commands, quality and install workflow. December 15 trigger clarification. Latest recorded commit author: wufei-png. |

### Selected recent file history

**obra/superpowers/skills/writing-skills/SKILL.md**

- [522986dabe61](https://github.com/obra/superpowers/commit/522986dabe61) (2026-12-12, Drew Ritter): Release v7.1.0: fewer brainstorming questions, quicker small fixes, safer worktree cleanup (#2792)
- [2ce8aa15d05b](https://github.com/obra/superpowers/commit/2ce8aa15d05b) (2026-10-21, Jesse Vincent): Release v7.0.1: brainstorming retune, skills that better survive compaction, contribution templates (#2581)
- [5bf4e7801107](https://github.com/obra/superpowers/commit/5bf4e7801107) (2026-09-19, Jesse Vincent): Release v6.4.1: diagnosing-superpowers, Native plan execution, OpenCode 2.0 and Muse support (#2338)

**obra/superpowers/skills/systematic-debugging/SKILL.md**

- [522986dabe61](https://github.com/obra/superpowers/commit/522986dabe61) (2026-12-12, Drew Ritter): Release v7.1.0: fewer brainstorming questions, quicker small fixes, safer worktree cleanup (#2792)
- [bb92a7774141](https://github.com/obra/superpowers/commit/bb92a7774141) (2026-10-10, Jesse Vincent): Release v7.0.0: rebuilt brainstorming, Antigravity Marketplace manifest, Windows hook fixes (#2489)
- [c74782ead66b](https://github.com/obra/superpowers/commit/c74782ead66b) (2026-07-05, Jesse Vincent): refactor(skills): drop social proof from systematic-debugging

**obra/superpowers/skills/test-driven-development/SKILL.md**

- [5bf4e7801107](https://github.com/obra/superpowers/commit/5bf4e7801107) (2026-09-19, Jesse Vincent): Release v6.4.1: diagnosing-superpowers, Native plan execution, OpenCode 2.0 and Muse support (#2338)
- [b9e75dddec7a](https://github.com/obra/superpowers/commit/b9e75dddec7a) (2026-07-05, Jesse Vincent): refactor(skills): fold TDD Why Order Matters rebuttals into rationalization table
- [9d8630d5d933](https://github.com/obra/superpowers/commit/9d8630d5d933) (2026-07-05, Jesse Vincent): feat(skills): absorb falsifiability discipline into writing-good-tests

**obra/superpowers/skills/brainstorming/SKILL.md**

- [522986dabe61](https://github.com/obra/superpowers/commit/522986dabe61) (2026-12-12, Drew Ritter): Release v7.1.0: fewer brainstorming questions, quicker small fixes, safer worktree cleanup (#2792)
- [22f0b463e7a5](https://github.com/obra/superpowers/commit/22f0b463e7a5) (2026-11-03, Jesse Vincent): Release v7.0.2: brainstorming tuning, harness bootstrap fixes, SDD helper fixes (#2657)
- [2ce8aa15d05b](https://github.com/obra/superpowers/commit/2ce8aa15d05b) (2026-10-21, Jesse Vincent): Release v7.0.1: brainstorming retune, skills that better survive compaction, contribution templates (#2581)

**obra/superpowers/skills/subagent-driven-development/SKILL.md**

- [522986dabe61](https://github.com/obra/superpowers/commit/522986dabe61) (2026-12-12, Drew Ritter): Release v7.1.0: fewer brainstorming questions, quicker small fixes, safer worktree cleanup (#2792)
- [22f0b463e7a5](https://github.com/obra/superpowers/commit/22f0b463e7a5) (2026-11-03, Jesse Vincent): Release v7.0.2: brainstorming tuning, harness bootstrap fixes, SDD helper fixes (#2657)
- [2ce8aa15d05b](https://github.com/obra/superpowers/commit/2ce8aa15d05b) (2026-10-21, Jesse Vincent): Release v7.0.1: brainstorming retune, skills that better survive compaction, contribution templates (#2581)

**anthropics/skills/skills/skill-creator/SKILL.md**

- [b0cbd3df1533](https://github.com/anthropics/skills/commit/b0cbd3df1533) (2026-03-06, zack-anthropic): skill-creator: drop ANTHROPIC_API_KEY requirement from description optimizer (#547)
- [3d5951151859](https://github.com/anthropics/skills/commit/3d5951151859) (2026-02-25, Kenshiro Nakagawa): chore: export latest skills (#465)
- [1ed29a03dc85](https://github.com/anthropics/skills/commit/1ed29a03dc85) (2026-02-06, Keith Lazuka): Update skill-creator and make scripts executable (#350)

**anthropics/skills/skills/pdf/SKILL.md**

- [2c5958ecac7c](https://github.com/anthropics/skills/commit/2c5958ecac7c) (2026-11-06, Mahesh Murag): Move Office skills to the Apache 2.0 license (#2146)
- [4e6907a33c3c](https://github.com/anthropics/skills/commit/4e6907a33c3c) (2026-02-04, Keith Lazuka): Update docx, xlsx, pdf, pptx skills with latest improvements (#330)
- [ef740771ac90](https://github.com/anthropics/skills/commit/ef740771ac90) (2025-12-01, ant-andi): Move example skills into dedicated folder and create minimal top-level folder structure (#129)

**vercel-labs/skills/skills/find-skills/SKILL.md**

- [48f4d097ff5b](https://github.com/vercel-labs/skills/commit/48f4d097ff5b) (2026-12-15, wufei-png): docs(find-skills): clarify discovery trigger (#2893)
- [773fb2c7bbf1](https://github.com/vercel-labs/skills/commit/773fb2c7bbf1) (2026-07-06, Cristian Nita): docs(find-skills): remove redundant check command
- [ceea0088e483](https://github.com/vercel-labs/skills/commit/ceea0088e483) (2026-06-23, Andrew Qu): init

**vercel-labs/agent-browser/skills/agent-browser/SKILL.md**

- [4720bc3dd73f](https://github.com/vercel-labs/agent-browser/commit/4720bc3dd73f) (2026-11-13, Railly Hugo): feat(skills): add feature flag overrides to the vercel skill (#2441)
- [bc348f0ba30a](https://github.com/vercel-labs/agent-browser/commit/bc348f0ba30a) (2026-11-12, Chris Tate): Add a Modern Web Guidance skill (#2577)
- [4f2b61ad674e](https://github.com/vercel-labs/agent-browser/commit/4f2b61ad674e) (2026-11-02, Railly Hugo): docs(skills): slim the core skill and route detail to references (#2303)

**vercel-labs/agent-skills/skills/react-best-practices/SKILL.md**

- [18e8440f8e9e](https://github.com/vercel-labs/agent-skills/commit/18e8440f8e9e) (2026-12-11, Marvin Stickel): fix: Use REFERENCE.md files instead of AGENTS.md to not leak tokens (#388)
- [805687f34e8c](https://github.com/vercel-labs/agent-skills/commit/805687f34e8c) (2026-04-14, Shu Ding): new bundler skill
- [93f5a2dee1a2](https://github.com/vercel-labs/agent-skills/commit/93f5a2dee1a2) (2026-04-02, Shu Ding): new rule

**openai/skills/skills/.system/skill-creator/SKILL.md**

- [4ab6e0fd99c6](https://github.com/openai/skills/commit/4ab6e0fd99c6) (2026-02-09, Thomas Mustier): Remove stale references in skill-creator (#110)
- [94fa19526eea](https://github.com/openai/skills/commit/94fa19526eea) (2026-02-01, Gav Verma): Add support for agents/openai.yaml in skill-creator (#76)
- [f1994cce0af2](https://github.com/openai/skills/commit/f1994cce0af2) (2026-02-01, Gav Verma): Remove zipped .skill packaging from skill-creator (#74)

**anthropics/claude-plugins-official/plugins/code-simplifier/agents/code-simplifier.md**

- [ceb9b72b4c4c](https://github.com/anthropics/claude-plugins-official/commit/ceb9b72b4c4c) (2026-01-09, Boris Cherny): Add code-simplifier plugin

**anthropics/claude-plugins-official/plugins/code-review/commands/code-review.md**

- [c905cd8fec34](https://github.com/anthropics/claude-plugins-official/commit/c905cd8fec34) (2026-10-26, Claude): code-review: bring in the newer command from anthropics/claude-code
- [4ca561fb8532](https://github.com/anthropics/claude-plugins-official/commit/4ca561fb8532) (2025-11-20, Noah Zweben MacBook): creating intital scaffolding for claude code plugins

**openai/codex/codex-rs/skills/src/assets/samples/review-agent/SKILL.md**

- [83a418783707](https://github.com/openai/codex/commit/83a418783707) (2026-07-14, jif): Run detached reviews as review-agent turns (#33156)

**obra/superpowers/skills/diagnosing-superpowers/SKILL.md**

- [522986dabe61](https://github.com/obra/superpowers/commit/522986dabe61) (2026-12-12, Drew Ritter): Release v7.1.0: fewer brainstorming questions, quicker small fixes, safer worktree cleanup (#2792)
- [b739a8af570e](https://github.com/obra/superpowers/commit/b739a8af570e) (2026-10-20, Jesse Vincent): Templates: require a human-written summary and the filer's instructions (#2570)
- [5bf4e7801107](https://github.com/obra/superpowers/commit/5bf4e7801107) (2026-09-19, Jesse Vincent): Release v6.4.1: diagnosing-superpowers, Native plan execution, OpenCode 2.0 and Muse support (#2338)

**obra/superpowers/skills/dispatching-parallel-agents/SKILL.md**

- [6dbbbda3baef](https://github.com/obra/superpowers/commit/6dbbbda3baef) (2026-07-05, Jesse Vincent): refactor(skills): drop social proof from dispatching-parallel-agents
- [f0e5117fa6bd](https://github.com/obra/superpowers/commit/f0e5117fa6bd) (2026-05-06, Jesse Vincent): Phase A: agent-neutral prose + CSO → SDO + spec
- [9ccce3bf07a4](https://github.com/obra/superpowers/commit/9ccce3bf07a4) (2026-03-11, Jesse Vincent): Add context isolation principle to all delegation skills

**obra/superpowers/skills/executing-plans/SKILL.md**

- [522986dabe61](https://github.com/obra/superpowers/commit/522986dabe61) (2026-12-12, Drew Ritter): Release v7.1.0: fewer brainstorming questions, quicker small fixes, safer worktree cleanup (#2792)
- [22f0b463e7a5](https://github.com/obra/superpowers/commit/22f0b463e7a5) (2026-11-03, Jesse Vincent): Release v7.0.2: brainstorming tuning, harness bootstrap fixes, SDD helper fixes (#2657)
- [2ce8aa15d05b](https://github.com/obra/superpowers/commit/2ce8aa15d05b) (2026-10-21, Jesse Vincent): Release v7.0.1: brainstorming retune, skills that better survive compaction, contribution templates (#2581)

**obra/superpowers/skills/finishing-a-development-branch/SKILL.md**

- [522986dabe61](https://github.com/obra/superpowers/commit/522986dabe61) (2026-12-12, Drew Ritter): Release v7.1.0: fewer brainstorming questions, quicker small fixes, safer worktree cleanup (#2792)
- [b36e0829c6d0](https://github.com/obra/superpowers/commit/b36e0829c6d0) (2026-08-12, Jesse Vincent): Release v6.3.0: Devin CLI and Hermes Agent support, brainstorming three-path router, SDD/Codex efficiency fixes (#2125)
- [0b47219ac864](https://github.com/obra/superpowers/commit/0b47219ac864) (2026-07-05, Jesse Vincent): fix(skills): capture worktree path before Step 5 changes directory

**obra/superpowers/skills/receiving-code-review/SKILL.md**

- [3fb75974186e](https://github.com/obra/superpowers/commit/3fb75974186e) (2026-07-05, Jesse Vincent): refactor(skills): drop The Bottom Line recap from receiving-code-review
- [6b9f1b214ab2](https://github.com/obra/superpowers/commit/6b9f1b214ab2) (2026-05-06, Jesse Vincent): Phase B: config-file refs + per-platform tool refs + spec
- [0fad59e91fe8](https://github.com/obra/superpowers/commit/0fad59e91fe8) (2026-05-13, Drew Ritter): [codex] replace Circle K signal with generic review guidance (#1531)

**obra/superpowers/skills/requesting-code-review/SKILL.md**

- [522986dabe61](https://github.com/obra/superpowers/commit/522986dabe61) (2026-12-12, Drew Ritter): Release v7.1.0: fewer brainstorming questions, quicker small fixes, safer worktree cleanup (#2792)
- [bb92a7774141](https://github.com/obra/superpowers/commit/bb92a7774141) (2026-10-10, Jesse Vincent): Release v7.0.0: rebuilt brainstorming, Antigravity Marketplace manifest, Windows hook fixes (#2489)
- [5bf4e7801107](https://github.com/obra/superpowers/commit/5bf4e7801107) (2026-09-19, Jesse Vincent): Release v6.4.1: diagnosing-superpowers, Native plan execution, OpenCode 2.0 and Muse support (#2338)

**obra/superpowers/skills/using-git-worktrees/SKILL.md**

- [522986dabe61](https://github.com/obra/superpowers/commit/522986dabe61) (2026-12-12, Drew Ritter): Release v7.1.0: fewer brainstorming questions, quicker small fixes, safer worktree cleanup (#2792)
- [bc868020bbce](https://github.com/obra/superpowers/commit/bc868020bbce) (2026-07-05, Jesse Vincent): refactor(skills): convert using-git-worktrees guard sections to rationalization table
- [d00f4ad4428e](https://github.com/obra/superpowers/commit/d00f4ad4428e) (2026-05-12, Drew Ritter): fix: remove global worktree path fallback (#1476)

**obra/superpowers/skills/using-superpowers/SKILL.md**

- [5bf4e7801107](https://github.com/obra/superpowers/commit/5bf4e7801107) (2026-09-19, Jesse Vincent): Release v6.4.1: diagnosing-superpowers, Native plan execution, OpenCode 2.0 and Muse support (#2338)
- [b36e0829c6d0](https://github.com/obra/superpowers/commit/b36e0829c6d0) (2026-08-12, Jesse Vincent): Release v6.3.0: Devin CLI and Hermes Agent support, brainstorming three-path router, SDD/Codex efficiency fixes (#2125)
- [777cc2fae446](https://github.com/obra/superpowers/commit/777cc2fae446) (2026-06-25, Jesse Vincent): Compress the using-superpowers bootstrap

**obra/superpowers/skills/verification-before-completion/SKILL.md**

- [3be5aad3dd24](https://github.com/obra/superpowers/commit/3be5aad3dd24) (2026-07-05, Jesse Vincent): refactor(skills): drop persuasion sections from verification-before-completion
- [48410c7f1973](https://github.com/obra/superpowers/commit/48410c7f1973) (2025-10-17, Jesse Vincent): Standardize skill frontmatter names to lowercase and kebab-case
- [9c9547cc042d](https://github.com/obra/superpowers/commit/9c9547cc042d) (2025-10-16, Jesse Vincent): Now that skills are a first-class thing in Claude Code, restore them to the primary plugin

**obra/superpowers/skills/writing-plans/SKILL.md**

- [522986dabe61](https://github.com/obra/superpowers/commit/522986dabe61) (2026-12-12, Drew Ritter): Release v7.1.0: fewer brainstorming questions, quicker small fixes, safer worktree cleanup (#2792)
- [8ca22dba9a94](https://github.com/obra/superpowers/commit/8ca22dba9a94) (2026-09-25, Jesse Vincent): Release v6.4.2: leaner plans from writing-plans (#2384)
- [5bf4e7801107](https://github.com/obra/superpowers/commit/5bf4e7801107) (2026-09-19, Jesse Vincent): Release v6.4.1: diagnosing-superpowers, Native plan execution, OpenCode 2.0 and Muse support (#2338)

**designed-by-ai/skills/skills/design-mobile-apps/SKILL.md**

- [f47b51b1bcce](https://github.com/designed-by-ai/skills/commit/f47b51b1bcce) (2026-11-30, Stefano Faieta): docs: tell agents to surface the out-of-credits message and link (#18)
- [fb90438ab226](https://github.com/designed-by-ai/skills/commit/fb90438ab226) (2026-10-05, Stefano Faieta): docs: add tested API and React Native implementation guidance (#14)
- [699c0fd58739](https://github.com/designed-by-ai/skills/commit/699c0fd58739) (2026-10-01, Stefano Faieta): docs: state the current Pro price ($69/month) (#17)

**heygen-com/hyperframes/skills/hyperframes-cli/SKILL.md**

- [f7da581a3008](https://github.com/heygen-com/hyperframes/commit/f7da581a3008) (2026-12-09, WaterrrForever): docs(skills): hyperframes-cli lists the measure commands (#9768)
- [021d069f8661](https://github.com/heygen-com/hyperframes/commit/021d069f8661) (2026-12-02, WaterrrForever): fix(cli): keyframes reads every timeline, clean stays in the project, quiet renders (#9266)
- [d57a2a53c180](https://github.com/heygen-com/hyperframes/commit/d57a2a53c180) (2026-12-02, Miguel Ángel): feat(cli): open Studio once per folder, and remember preferences across projects (#9174)

**heygen-com/hyperframes/skills/hyperframes/SKILL.md**

- [14b604de7c7f](https://github.com/heygen-com/hyperframes/commit/14b604de7c7f) (2026-12-19, Miguel Ángel): docs(skills): retiming a clip by hand moves its tweens and media start too (#10455)
- [58b0ce1e095b](https://github.com/heygen-com/hyperframes/commit/58b0ce1e095b) (2026-12-15, James Russo): fix(cli): send nothing on the first run; ask before agents read tool logins (#10256)
- [be53af1f9327](https://github.com/heygen-com/hyperframes/commit/be53af1f9327) (2026-12-14, WaterrrForever): feat(skills): community skills under skills/community/, installed on demand (#10209)

**heygen-com/hyperframes/skills/media-use/SKILL.md**

- [0582d14217dd](https://github.com/heygen-com/hyperframes/commit/0582d14217dd) (2026-12-10, WaterrrForever): fix(cli): sign in from ChatGPT and Codex cloud sandboxes (#9877)
- [d697881041a7](https://github.com/heygen-com/hyperframes/commit/d697881041a7) (2026-12-07, Miguel Ángel): fix(cli): find music and sound effects with the HyperFrames sign-in (#9546)
- [61cea64d69a7](https://github.com/heygen-com/hyperframes/commit/61cea64d69a7) (2026-12-02, WaterrrForever): fix(media-use): working from/params/reuse verbs, one JSON on failure, HeyGen through generate (#9265)

**mattpocock/skills/skills/productivity/grill-me/SKILL.md**

- [fcf0071560d3](https://github.com/mattpocock/skills/commit/fcf0071560d3) (2026-08-15, Claude): Switch Skill tool phrasing to `with "name"`, revert grill-with-docs rewording
- [d28dfdc39bea](https://github.com/mattpocock/skills/commit/d28dfdc39bea) (2026-08-15, Claude): Standardize cross-skill invocation on explicit "call the Skill tool" phrasing
- [cbf6db4233c7](https://github.com/mattpocock/skills/commit/cbf6db4233c7) (2026-05-31, Matt Pocock): refine: Update description for grill-me skill and adjust session instruction for clarity

**anthropics/skills/skills/frontend-design/SKILL.md**

- [41bbe19d1a1a](https://github.com/anthropics/skills/commit/41bbe19d1a1a) (2026-09-03, william qian): Update frontend-design skill to avoid generic design defaults (#1713)
- [2235be7c60b5](https://github.com/anthropics/skills/commit/2235be7c60b5) (2026-06-09, william qian): Update frontend-design skill (#1293)
- [00756142ab04](https://github.com/anthropics/skills/commit/00756142ab04) (2025-12-04, Keith Lazuka): Add doc-coauthoring skill and update example skills (#134)

**openai/plugins/plugins/build-web-apps/skills/frontend-testing-debugging/SKILL.md**

- [9d07fd08846a](https://github.com/openai/plugins/commit/9d07fd08846a) (2026-05-06, khoi): [Codex] Add frontend testing debugging skill (#218)

### Commonalities and disagreements among strong artifacts

Shared observable patterns: concrete triggers, named resources or tools, explicit boundaries and stop conditions, examples when needed, and a separation between core route and deeper context. But the most installed skills span 22-word routers and multi-thousand-word operating procedures. Popularity cannot establish the optimum. Reviewagent/simplifier emphasize scoped roles and discretion. Superpowers emphasizes strict procedure and pressure scenarios with corrective examples. Anthropic skill-creator emphasizes purpose, explainability, and empirical iteration. OpenAI skill-creator emphasizes context economy and freedom commensurate with risk. Vercel React uses a prioritized taxonomy. Hyperframes and agent-browser route the model to version-matched concrete tooling rather than rely on a huge fixed manual. These choices are sensible for different kinds of work, not evidence that one prose voice wins.

## 7. Authoring methods: a practical decision framework

**Measured evidence-derived process (not a harness-building tutorial):**

1. Define target outcome and prohibited behavior. Check if the agent already performs the task without the skill. Do not equate adherence with success. SWE-Skills-Bench shows minimal lift when the capability is already available.
2. Collect actual successful and failed executions, including exceptions, and identify information gaps. Distinguish wrong instruction, instruction not followed, and instruction not exercised (SkillPlumber/Coverage).
3. Write only useful new information: project/file/tool choices, an actionable sequence when order matters, explicit invariants, expected artifact and acceptance check. A one-shot draft may be an efficient starting point but not evidence of adequacy.
4. For repeated failures, target the responsible clause or tool affordance instead of making the whole skill more emphatic. Preserve conditional applicability. Rerun representative tasks and close near misses. Compare to previous skill and absent skill.
5. Retain corrections that improve held-out tasks and preserve previously good behavior. Compare cost, triggering and adherence alongside task outcomes. Use limited edits with rationale/evidence; don't allow unchecked accretion. No universal selection policy for noisy iterations has been established.
6. Audit after model, harness, tool, or repository upgrades; remove guidance already internalized or stale, retain exceptions and high-risk constraints; test critical stop conditions explicitly.

**Practitioner consensus (not isolated effects):** concise trigger with exclusions; body uses stable section headings, short conditional steps, examples, validation/recovery; references for specialist branches; scripts for repeatable deterministic steps; no giant always-loaded generic guide; explicit handoff format when another process consumes it.

**Who drafts what?**

- Let an agent draft from a real recorded workflow, usage examples, verified tool docs or rich traces, including generating candidate alternatives. It can also run critique and improvement loops.
- Have a human/domain expert define goal tradeoffs, hidden constraints, acceptance, allowed actions and exceptions; inspect any proposed instruction changing permissions, destructive commands, or externally visible actions.
- Human-edit for correctness, scope, auditability, and maintainability; don't rewrite merely to sound natural. Preserve the actual mechanism and check before/after if the skill matters. No controlled evidence specifically quantifies human-style editing.
- Require a human-approved final policy when mistakes are expensive; external deterministic enforcement where possible. This is a risk-management inference, not proof human wording is better.

### Vary by skill type

| Type | Best-supported design | Specific caveat |
|---|---|---|
| Fixed procedure | Ordered executable steps, inputs, exit checks, recovery. | Procedure omission has timing effect; no proof numbering beats prose. |
| Judgment/review | Define objective, scope boundaries, issue criteria, evidence threshold; avoid rigid unrelated mandates. Read-only preference and defect-first findings are vendor practice. | Subjective quality often unmeasured by test suites; judge bias possible. |
| Format/style | Small output contract and an example where unambiguous; validate machine parse and mandatory fields. | Templates should adapt to user's explicit request; comprehensive templates can be harmful. |
| Tool-use | Exact tool/library names, commands, environment/version preconditions; references and script for precise mechanics. | Viper and setup tasks showed specific gains; scripts not independently proven better. |
| Orchestration | Roles, explicit ownership, handoff, bounded retries, verification and state maintained outside transient memory. | Superpowers maintainer tests and compaction incident show behavioral hazards, not independent overall productivity gain. |

## 8. Model and harness dependence

Smaller models often benefit more in headroom; newer models still benefit when domain knowledge is missing. SkillsBench v4 Claude Code rows illustrate nonmonotonic lift; Haiku 4.5 8.8→30.1, Opus 4.7 43.0→61.2, substantial for both. CTXbench stronger generator is not consistently superior. SWE-Skills-Bench shows sign reversal for identical Kimi model across Codex/Claude Code. SkillOpt reports cross-harness transfer, but this is compatible with some skills failing across harnesses; transfer is an empirical property, not an assumption.

Old advice to always add repository summaries, generic personas, mandatory process for everything and maximal instruction detail has weak support on capable 2026 agents. Do not throw out truly necessary process, local constraints or reasons based solely on capability growth. Evaluate the deployed combination.

## 9. Disagreements and reconciliation

- Vendor recommendations to generate repo context versus CTXbench: generic init summaries cost more and do not significantly improve correctness. Repositories are not skill directories.
- Anthropic's advice to explain reasons and avoid overusing emphatic commands versus Superpowers' gates and rationalizations: separate styles for different risks; no controlled semantic-preserving comparison. Maintainer rationale-removal experiment is suggestive.
- Guardrails negative constraints versus procedural guidance: generic positive mandates can distract a competent coder, but concrete positive steps can supply missing expertise.
- SkillsBench curated gains vs SWE-Skills near-zero: different task distribution, task matching, baseline capability and metric. Do not average.
- SkillOpt validation-gated edits vs EvoSkill v2 accepting each epoch: noisy validation gates may reject good candidates while unchecked deployment is risky. Separate search exploration from release approval.
- Progressive disclosure vs mandatory read: disclosure reduces initial context cost; failing to retrieve the right document defeats the benefit. Explicit loading critical skills is compatible with keeping optional references deferred.
- More rules not harmful in Guardrails selected persistent-rule experiment vs large library drift: rule quantity in one always-loaded file differs from library retrieval and conflict.

## 10. Open questions and what would settle them

| Question | Discriminating experiment (not instructions for building a harness) |
|---|---|
| Does human prose editing improve agent behavior at equal information? | Same domain facts, author randomized to expert human, agent-only, human-edited agent, automated rewrite; matched budgets and blind outcome judges. Measure adherence, trigger precision, cost and user audit time. |
| Is readable prose more effective than machine-optimized language? | Produce semantically verified versions with matched length and instructions; independent readability raters, blind task verification. |
| Ideal length, redundancy or verbosity? | Within-skill additions/removals of necessary vs redundant information; vary tokens independently of content difficulty and body location. |
| Capitalization, urgency, hedging, reasons, examples, checklists? | Orthogonal semantic-preserving manipulations of typography, modality, rationale, counterexample and list vs prose; measure enforcement and task success separately. |
| Positive vs negative phrasing? | Same boundary as positive permitted action vs negative prohibition, matched specificity; separately vary scope-sensitive constraints and generic aspirational rules. |
| Does bundling executable code improve quality or reduce cost? | Equivalent procedure with code, without code, and with forced execution, matched verification; stratify repetitive vs judgment-heavy tasks. |
| Do handoff schemas beat natural language? | Same semantic data conveyed as prose, markdown, strict schema; downstream validation, parse and integration failures. |
| Native routing saturation and descriptions? | Vary number and overlap of candidate skills, name-only vs description vs keywords, metadata truncation; in-scope and near-miss tasks, false triggers and misses. |
| Compaction-resilient authoring? | Randomize critical rule placement, external state and reload reminders; fixed task through multiple compactions with direct compliance checks. |
| Skill drift and cross-skill contradictions? | Run a sustained evolving library with append-only, replacement, conflict detection and retirement; evaluate fixed old and new tasks plus false activation. |
| Which skill author/optimizer wins as models improve? | Same domain evidence, resource budget and evaluation across model/harness generations with matched execution and no-skill baseline. |
| Does human auditability pay off? | Measure reviewer error detection and maintenance time for semantically equivalent styles, and downstream failure rate after blinded revision. |

## Audit limitations

The search is substantial but not a registered systematic search across all bibliographic indexes, so it cannot claim every experiment. Some studies report only a subset of uncertainty metrics or exact run-count details available in verified passages; unreported/unverified fields were left blank or named as such, not extrapolated. Public version histories establish who committed or co-authored revisions, not who actually wrote every sentence. Internal bundled prompts and hosted proprietary instructions not publicly readable are excluded from anatomy comparisons. Public maintainer test reports are not independent. No new agent evaluations were run. Current docs and marketplace figures can change; file measurements are pinned to specific commits. No pooled quantitative estimate is warranted. The report intentionally excludes ordinary single-turn prompt tricks with no demonstrated agent-loop transfer.
