# Authoring agent skills: what measurably works, and whether a person or an agent should write them

The question of human against agent authorship has a clear answer: a skill drafted by an agent in one pass with no test feedback does about as well as no skill or worse, while a skill tested against a no-skill baseline does well whoever wrote it. The authorship label matters less than whether the text came from observed failures and was checked against a baseline.

## TL;DR

- **Who writes it:** one-shot agent drafts score at or below the no-skill baseline (SkillsBench v4: −8.1 to −11.5 pp on three frontier harnesses; ETH Zurich AGENTS.md study: −0.5 to −2 pp, with inference cost up over 20% on average). Curated human skills average +16.6 pp. Agent-run loops that test drafts against execution feedback (CoEvoSkills, SkillOpt, SkillPlumber, GEPA) match or beat the human-curated skills, but almost all of those results come from the methods' own authors, and the one independent test cut SkillOpt's gain to +0.1 pp. No controlled study of human-edited agent drafts exists.
- **What matters most:** in measured order, (1) whether the skill loads at all (triggering and selection), (2) whether it adds information the model lacks rather than repeating docs, (3) focus and brevity (≤3 modules; trimming non-actionable text, which SkillReducer found makes up over 60% of body content across 55,315 public skills), (4) baseline-tested, failure-derived content, and (5) enforcement outside the text for rules that must hold over long sessions. File length (25–500 lines), rule position and splitting across files showed no detectable adherence effect in the only factorial study.
- **What to do:** let an agent draft, but only inside a loop that runs the task with and without the skill, records the gains and the regressions, and edits only the instructions that were not followed. A person should own the description, the decision on what is genuinely missing from the model, and the final pruning. Rules that must never be broken belong in hooks, linters and scripts, not prose.

## Short answer (ten lines)

1. A one-shot agent draft is the weakest option on record: measured at −8 to −11.5 pp against no skill (SkillsBench v4)\[1\] and −0.5 to −2 pp in repository context files (ETH Zurich).\[2\]
2. Expert-curated skills average +16.6 pp across 18 model–harness pairs,\[3\] but most public human-written skills do nothing (92 of 98 "ineffective" in SWE-Skills-Bench).\[4\]
3. Agent-optimized skills tested in a feedback loop beat human-curated ones by 5–18 pp in their authors' papers; independent replication is thin and partly negative.\[5\]\[6\]\[7\]
4. Whether a human-edited agent draft beats either alone is untested.
5. Strongest measured choice 1: make the skill load. Vercel's skills went uninvoked in 56% of runs; skill shadowing costs up to 21% in a 202-skill library.\[8\]\[9\]
6. Strongest measured choice 2: add only what the model lacks. Context files that repeat existing documentation hurt, and help only where the docs are missing.\[10\]\[11\]
7. Strongest measured choice 3: keep it focused. ≤3 modules beat exhaustive bundles, and compression gave +2.8% with 39–48% fewer tokens.\[3\]\[12\]
8. Strongest measured choice 4: build the skill from observed failures and measure gains and regressions separately. Regressions cancelled 59% of gross gains.\[13\]
9. Strongest measured choice 5: enforce long-run rules outside the text. Compliance fell 5.6% in odds per generated function within a session (McMillan: OR 0.944, 95% CI 0.937–0.951; non-monotonic).
10. Progressive disclosure shows a small, task-dependent effect (+4.1 pp, not significant).\[14\] Capitalised imperatives, persona, examples and reasons are unmeasured in skill studies.

## Key Findings

**1. The authorship effect reverses depending on process, not on who types.** One-shot self-generation hurts (SkillsBench, ETH, Huang's data-science ablation).\[1\]\[15\] Iterative agent loops grounded in execution traces outperform curated human skills on the benchmarks where they were developed (CoEvoSkills 71.1% vs human 53.5%; SkillPlumber +8.7 to +14.0 pp over the strongest baseline).\[7\]\[16\] The ETH study explains the mechanism: LLM-generated context files mostly restate existing documentation; when the docs were removed, the same generated files improved performance by 2.7% and beat developer-written ones.\[10\]\[11\] Agent text is weak when it is redundant, not because it is machine-written.

**2. Most skills in the wild do nothing, and many do harm.** Pooled over 98 public SWE skills, pass rate moved from 76.59% to 76.93%.\[4\] Across nearly 6,000 runs (Regression Tax abstract), regressions (tasks the bare agent solved and the skilled agent failed) offset 59% of gross gains, and the best libraries won by regressing less, not by gaining more. A skill's description alone changes behaviour even when the body is never read ("description osmosis").\[17\]\[18\]

**3. Structure matters less than practitioners assume; task and session length matter more.** In 1,650 Claude Code sessions, file size (25–500 lines), rule position, multi-file layout and a contradicting rule in a second file produced no detectable compliance difference (Bayes factors 0.05–0.10 supporting the null for size and conflict). Task identity moved compliance by 26.2 pp, and each extra generated function cut the odds of compliance by 5.6% (OR 0.944, 95% CI 0.937–0.951), non-monotonically.

**4. Triggering is the dominant failure mode.** Vercel found skills uninvoked in 56% of cases; library growth degrades selection mainly through semantically similar "shadowing" skills rather than context size;\[8\]\[19\] the Claude Code harness truncates each description at 1,536 characters, caps the whole listing at 1% of context, and drops the descriptions of least-used skills first.\[9\]\[20\]

**5. Model capability changes the answer.** Weaker models gain more from skills and from fine-grained steps; stronger models do better with compact, high-level guidance (AFTER: Gemma 4 E4B +14.2 vs GPT-5.4 +3.1; EvolvingBrain).\[21\]\[22\] Frontier models did not make one-shot self-generation work (Opus 4.7 still −8.1 pp).\[1\] Anthropic's "Prompting best practices" page says Opus 4.5 and 4.6 "might now overtrigger" on prompts written to cure undertriggering and advises replacing "CRITICAL: You MUST use this tool when..." with "Use this tool when..."; this is a vendor claim with no independent measurement.

## Evidence table

All links checked 2026-12-19. "Q4" marks October–December 2026 sources; everything else is earlier 2026 unless stated.

| Study / benchmark | Link | Date | What was varied | Tasks and models | Sample and repeats | Effect | Replicated? | Limits |
|---|---|---|---|---|---|---|---|---|
| SkillsBench (Li et al., Berkeley-led consortium) | https://arxiv.org/abs/2602.12670 (v4) | Feb 2026; v4 14 Jun 2026 | No skill / curated skill / self-generated skill; bundle size | 87 tasks, 8 domains; 18 model–harness configs (v4); 7 configs, 7,308 trajectories (v1)\[23\]\[24\] | Multiple runs per task (5 in follow-ups using it) | Curated +16.6 pp (33.9→50.5%), range +4.1 to +25.7; self-generated −1.3 pp avg (v1), −8.1 to −11.5 pp on Claude Code/Opus 4.7, Codex/GPT-5.5, Gemini CLI/Gemini 3.1 Pro (v4); ≤3 modules beat larger bundles\[1\]\[3\]\[23\]\[25\] | Curated > none replicated (MUSE-Autoskill, SkillJuror); self-gen weakness replicated in direction\[26\] | Self-gen arm is task-local and turn-limited; skills authored by benchmark creators; v1 and v4 self-gen numbers differ in size\[27\] |
| Evaluating AGENTS.md (Gloaguen et al., ETH Zurich / LogicStar) | https://arxiv.org/abs/2602.11988 | Feb 2026 | No file / LLM-generated / developer-written context file | SWE-bench Lite + new AGENTbench; 4 agents incl. Claude Code, Codex, Qwen Code | Not stated as repeated runs | LLM-generated −0.5 pp (Lite), −2 pp (AGENTbench); developer-written +4% avg; inference cost up over 20% on average for both LLM-generated and developer-written files (v3, 29 Sep 2026); with docs removed, LLM-generated +2.7% and beat developer files | Direction consistent with SkillsBench; not directly replicated | Python repos; repository context files, not task skills |
| Vercel "AGENTS.md outperforms skills" (Jude Gao) | vercel.com/blog/agents-md-outperforms-skills-in-our-agent-evals | 27 Jan 2026 | Skill / skill + explicit instruction / compressed 8 KB doc index in AGENTS.md\[28\] | 19 Next.js 16 evals\[29\] | Not reported | 53% / 79% / 100%; skill uninvoked in 56% of cases; wording of the instruction changed results sharply\[30\]\[31\] | Practitioner re-run (dev.to, 51 multi-turn evals) found the same under-triggering\[32\] | Vendor eval of its own approach; one framework, small n, model not fully disclosed |
| SWE-Skills-Bench (Han et al.) | https://arxiv.org/abs/2603.15401 | Mar 2026 (v1); v2 28 Oct 2026 (Q4) | With vs without one public skill | v1: 49 skills, ~565 instances; v2: 98 skills, 4 agent-model configs | One run per condition; 3,920 paired evaluations (v2) | Pooled +0.34 pp (76.59→76.93); 92 ineffective, 4 helpful, 2 harmful; v2: helpful skills up to +17.7 points, harmful skills that "anchor the agent on their own templates" down to −17.0 points; token overhead up to 451%; 40/98 skills flip sign between Codex and Claude Code on the same model | Harm from public skills echoed by "Agent Skills Can Be Harmful" (2608.11888) | Single runs; skill force-loaded, so triggering not tested |
| Instruction Adherence factorial (McMillan, HxAI Australia) | https://arxiv.org/abs/2605.10039 | May 2026 | File size 25–500 lines, rule position, 1–3 files, conflicting rule\[33\] | 5 TypeScript tasks, 2 codebases; Sonnet 4.6, Opus 4.6, Opus 4.7; Claude Code CLI\[33\] | 1,650 sessions, 50 runs per cell, 16,050 function observations\[33\] | All four structural variables null (size BF10 0.096, conflict 0.053); within-session OR 0.944 per function; task gap 26.2 pp; Opus 4.6 12.8 pp below Sonnet 4.6\[33\] | Attenuation direction reproduced on 2nd codebase and 2nd model in-study only\[33\] | Single trivial marker rule; single-turn print mode; single author; attenuation finding was post hoc\[33\] |
| SkillJuror (Chen et al., SJTU / Shanghai Innovation Institute) | https://arxiv.org/abs/2606.11543 | Jun 2026 | Same knowledge, flat file vs progressive disclosure | 82 SkillsBench tasks; GPT-5.4 high reasoning on Codex\[14\] | 5 trials per task-condition, 1,230 trials\[14\] | PD 46.1% vs flat 42.0% (+4.1 pp, 95% CI ±6.0); no skill 29.0%; resources touched 1.18→3.85; PD hurt exact-output and numeric tasks\[14\] | No | One model; variants rewritten by an LLM; resource-uptake labels from LLM judge\[14\] |
| SkillReducer (Gao et al.) | https://arxiv.org/abs/2603.29919 | Mar 2026 | Compressed descriptions and bodies, tiered references | 600 skills + SkillsBench | Not stated | Descriptions −48%, bodies −39% tokens, quality +2.8%\[12\] | No | Authors' own tool; small effect |
| Skill shadowing (Song et al.) | https://arxiv.org/abs/2605.24050 | May 2026 (v2 Jun) | Library size from oracle skills to 202 skills | SkillsBench, 88 tasks, several models | Not stated | Up to −21% pass rate; wrong-skill selection, not context size, is the main cause\[8\] | Consistent with 2601.04748 (non-linear selection collapse driven by similar skills)\[19\] | Benchmark-specific library |
| The Regression Tax (Tank & Nama, Sentient Labs) | https://arxiv.org/abs/2607.22520 | 24 Jul 2026 | Skill library on vs off; three library creators | OfficeQA-Pro, SpreadsheetBench; 3 model–harness stacks | Nearly 6,000 runs (abstract); 5,832 per a secondary reading | 553 gains vs 324 regressions (59% offset); mechanisms: description osmosis, grounding displacement, verification displacement | No | Office tasks only; authors sell a skill creator |
| SkillOpt (Yang et al.) | https://arxiv.org/abs/2605.23904 | May 2026 | No / human / one-shot LLM / TextGrad / GEPA / Trace2Skill / EvoSkill / SkillOpt skills | 6 benchmarks, 7 models, 3 harnesses\[5\] | Not stated | Best or tied on 52/52 cells; +5.4 pts over strongest baseline incl. human-written\[5\] | Independent test found +0.1 pp (Skill Issue)\[6\] | Authors' own method |
| Skill Issue | https://arxiv.org/abs/2609.12742 | Sep 2026 | GEPA vs SkillOpt optimizing one repository SKILL.md | 3 Kotlin repos (kotest, ktor, koog)\[6\] | Not stated | GEPA +4.9 pp, SkillOpt +0.1 pp; notes gskill's 55→82% and 24→93% came from a reduced agent with gpt-5-mini\[6\] | Is itself the replication | Three repos |
| CoEvoSkills | https://arxiv.org/abs/2604.01687 | Apr 2026 | Human-curated vs co-evolved skills | SkillsBench; Claude Opus 4.6 on Claude Code\[7\] | Not stated | 71.1% vs human 53.5% vs none 30.6%\[7\] | No | Authors' own method, developed on the same benchmark |
| SkillAxe | https://arxiv.org/abs/2606.10546 | Jun 2026 | Unimproved LLM skill vs self-refined vs human | SkillsBench (77 tasks, 191 skills), SpreadsheetBench | 688 agent runs | 41.6% vs 32.5% unimproved; closes 47–67% of gap to human; human skills almost never contain exclusion clauses; refined descriptions had 3× wider trigger margins\[34\]\[35\] | No | Authors' method |
| SkillPlumber, "Evolve Where It Matters" (Q4) | https://arxiv.org/abs/2611.25429 | Nov 2026 | Coverage-guided revision of instructions that were not followed | SkillsBench v1.1 (87 tasks), 2 other benchmarks; 3 executors incl. GPT-5.5\[36\] | Not stated | 64.7–70.5% solved; +25.6 to +30.4 pp over initial skill; +8.7 to +14.0 over strongest baseline; removing coverage −20.8% recovered failures\[16\] | No | Authors' method; numbers not comparable with earlier SkillsBench snapshots\[36\] |
| AFTER (procedural memory) | https://arxiv.org/abs/2606.23127 | Jun 2026 | Handcrafted vs LLM-generated skill bodies | 382 enterprise tasks, 22 skills, 6 roles;\[37\] Gemma 4 E4B to GPT-5.4 | Not stated | LLM-generated often beat handcrafted; weak model +14.2 vs GPT-5.4 +3.1\[22\] | No | Handcrafted bodies adapted from public sources, not experts\[37\] |
| IoT-SkillsBench | https://arxiv.org/abs/2603.19583 | Mar 2026 | No / LLM-generated / human-expert skills | Arduino, Zephyr and other embedded platforms | Small task counts (12–42 per cell) | Concise expert skills near-perfect and cheaper than LLM-generated\[38\] | No | Narrow domain |
| Do LLM-Generated Skills Make Better AI Data Scientists? (Huang) | https://arxiv.org/abs/2607.07504 | Jul 2026 | Self-authored skill vs task-only prompt | 28 data-science task families | Not stated | −0.7 pp [−4.3, +2.6]; gains and regressions roughly equal\[15\]\[39\] | Consistent with SkillsBench | Single author |
| EvolvingBrain | https://arxiv.org/abs/2610.20786 | Oct 2026 (Q4) | Coarse vs fine-grained procedural skills | VAB-Minecraft, DiscoveryWorld; Qwen3.8-27B, Kimi-K3 | Not stated | Coarse-only cost the weaker model 4.3–6.6 pts; forcing fine-grained cost the stronger model 5.2–5.6 pts\[21\] | No | Non-coding domains |
| SIGIL | https://arxiv.org/abs/2607.27309 | Jul 2026 | SKILL.md vs GEPA-optimized vs compiled procedure | 11 compliance skills; GPT-4o runtime\[40\] | GEPA 45 trials\[40\] | Adherence 32.6% → 37.2% (GEPA) → 100% (compiled)\[40\] | No | Authors' method; old runtime model |
| Superpowers wording micro-tests (Jesse Vincent) | https://github.com/obra/superpowers/blob/main/skills/writing-skills/SKILL.md | Read 2026-12-19 | Prohibition vs positive recipe; adding a nuance clause | Dispatch-prompt guidance; Claude models | "5+ reps per variant"\[41\] | Prohibition produced more unwanted content than recipe and trended worse than no guidance; one nuance clause turned a consistent recipe noisy\[41\] | No; data unpublished | Author's own claim in the skill text |

## Why the designs cannot be pooled

SkillsBench, SkillJuror, SkillPlumber, CoEvoSkills and SkillAxe share a benchmark but use different snapshots (84, 86, 87 tasks), different harness configurations and different denominators, and SkillPlumber's authors say their numbers are "not directly comparable".\[36\] SWE-Skills-Bench force-loads skills, so it measures skill content with triggering removed;\[42\] Vercel and the shadowing study measure triggering; McMillan measures adherence to one trivial rule, not task success.\[33\] ETH measures repository context files, not task skills.\[43\] Effect sizes therefore cannot be averaged; only directions can be compared.

## Comparison of widely used skills

Install counts from skills.sh leaderboard snapshots reported for 10 November and 10 December 2026 (find-skills 4.3–4.8M; grill-me 1.5M; agent-browser 1.5M; frontend-design 1.1M; skill-creator 428K; Superpowers brainstorming 405K).\[44\]\[45\]\[46\] Files read or checked 2026-12-19.

| Name | Link (file read) | Length | Structure | How authored and tested | Notable choices |
|---|---|---|---|---|---|
| Superpowers writing-skills (obra) | https://github.com/obra/superpowers/blob/main/skills/writing-skills/SKILL.md | Long (several hundred lines; not counted) | TDD mapping table, skill-type test matrix, "match the form to the failure" table, checklist; references/ discovery.md, flowcharts.md, bulletproofing.md, testing-skills-with-subagents.md, anthropic-best-practices.md | Human-directed, agent-written; pressure scenarios run on subagents before and after (author's description; launch post not read)\[47\]\[48\] | Description only says "Use when…", never summarises the workflow, because agents follow the summary instead of the body; "NO SKILL WITHOUT A FAILING TEST FIRST"\[41\]\[48\] |
| Superpowers brainstorming | https://github.com/obra/superpowers/blob/main/skills/brainstorming/SKILL.md | 225 lines, 9.84 KB\[49\] | Conversational process, red-flags table; builder-check-prompt.md subagent\[49\] | Same pressure-testing method | Description opens "You MUST use this before any creative work"; history 159 → 294 → 316 → 355 → 225 lines, moving away from capitalised gates\[49\]\[50\]\[51\]\[52\] |
| Superpowers test-driven-development | https://github.com/obra/superpowers/blob/main/skills/test-driven-development/SKILL.md | 330 lines, 9.35 KB (snippet)\[53\] | Iron law, rationalization table, red flags; writing-good-tests.md\[53\] | Same | Heavy capitals ("NO PRODUCTION CODE WITHOUT A FAILING TEST FIRST"); the discipline-skill pattern\[54\] |
| Anthropic frontend-design | https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md | 71 lines (44 loc), 9.17 KB\[55\] | Persona opening, two-pass process (token plan, then build and critique with screenshots), numbered list of five "AI-design" clichés with hex values\[55\] | Vendor; test method not published | Rewritten in #1293: "IMPORTANT"/"Don't hold back" emphasis removed, replaced by concrete tells to avoid\[56\]\[57\] |
| Anthropic skill-creator | https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md | 485 lines, 32.4 KB\[58\] | Interview → draft → with/without-skill runs → viewer → iterate; description optimizer (20 queries, 3 runs each, held-out split, up to 5 iterations)\[59\]\[60\] | Vendor; agent drafts with human review in a viewer | Tells authors Claude tends to undertrigger and to make descriptions "pushy"\[59\] |
| mattpocock grill-me / grilling | https://github.com/mattpocock/skills/blob/main/skills/productivity/grill-me/SKILL.md | grill-me 7 lines (157 B); grilling 30 lines (1.88 KB)\[61\]\[62\] | grill-me is a stub that calls "grilling"; grilling defines design-tree "rounds" and a fixed question format\[61\]\[62\] | Human-written, no published tests | `disable-model-invocation: true`: user-invoked only, which removes the triggering problem; earlier version was a five-sentence model-invocable skill\[61\]\[63\]\[64\] |
| vercel-react-best-practices | https://github.com/vercel-labs/agent-skills/blob/main/skills/react-best-practices/SKILL.md | SKILL.md index (106 lines in an earlier version) plus ~70 rule files (third-party count)\[65\]\[66\] | 8 categories ordered by impact,\[67\] one-line rules pointing to rules/*.md, compiled AGENTS.md\[65\]\[68\] | Vendor; not published | Rule count grew from 40+ to ~70: accretion visible in the record\[66\] |
| vercel-labs find-skills | https://github.com/vercel-labs/skills/blob/main/skills/find-skills/SKILL.md | ~136 lines, ~788 words (third-party count)\[69\] | CLI commands, worked query examples\[70\] | Vendor; not published | Most-installed skill;\[45\] description lists literal user phrasings\[71\] |
| OpenAI skill-creator (Codex) | https://github.com/openai/skills/blob/main/skills/.system/skill-creator/SKILL.md | Not counted | Process plus scripts (init_skill.py, quick_validate.py, packaging)\[72\] | Vendor; not published | "Codex is already very smart"; newer Codex sample asks for "a meaningful boundary when similar requests should not activate the skill"\[73\]\[74\] |
| Claude Code bundled /code-review, /simplify | Prompt text not public (shipped in the binary) | Unknown | /simplify runs parallel review agents (reuse, simplification, efficiency, abstraction level)\[75\]\[76\]\[77\] | Vendor; not published | Changelog shows churn: /simplify renamed to /code-review, then /code-review narrowed to bugs and CLAUDE.md violations with /simplify separate again.\[78\]\[79\] Cannot be analysed further because the text is not readable |

**What the strongest share:** a narrow trigger, a body that states only what the model would not do unprompted, and a test loop against a baseline (writing-skills, skill-creator). **Where they disagree:** description content ("Use when…" only, versus Anthropic's "what and when"), emphasis (Superpowers discipline skills use capitals; Anthropic's rewritten frontend-design removed them), and invocation (grill-me opts out of auto-triggering entirely).

## Property-by-property verdict (question 4)

| Property | Verdict | Source and strength |
|---|---|---|
| Length and token budget | **Helps to cut non-actionable text; no adherence penalty from 25–500 lines** | SkillReducer +2.8%, retained across five models from four families (mean retention 0.965), after finding over 60% of body content non-actionable in 55,315 public skills (measured once); SkillsBench ≤3 modules beat exhaustive bundles (measured, partly replicated); McMillan size null with BF10 0.096. Harness fact: after compaction only the first 5,000 tokens of a skill survive |
| Ordering and position of rules | **No measured effect within a 250-line file** | McMillan: failure to reject; the ±5.9 pp CI half-width on the largest contrasts rules out structural effects above ~6 pp. Front-loading still matters mechanically for truncation (vendor docs) |
| Rules with reasons vs bare rules | **Untested** | No controlled study. Vendor guidance and Vincent's Opus 4.6 anecdote favour reasons (opinion) |
| Positive vs negative instructions | **Mixed, measured once each** | Superpowers micro-tests: positive recipe beats prohibition for output shape (unpublished). SkillAxe: exclusion clauses in descriptions widen trigger margins 3× (measured once)\[34\]\[41\] |
| Examples and counter-examples | **Untested in skill studies** | Practitioner consensus only (writing-skills: "one excellent example")\[41\] |
| Checklists and numbered procedures vs prose | **Untested** | No ablation found |
| Persona and role statements | **Untested** | frontend-design uses one; no measurement |
| Domain terminology vs plain wording | **Untested** | Description shadowing shows near-synonym descriptions confuse selection (indirect)\[80\] |
| Progressive disclosure into references | **Small, task-dependent; not significant** | SkillJuror +4.1 pp (CI ±6.0), hurts exact-output tasks;\[14\] McMillan multi-file null for adherence; Vercel always-on index beat on-demand skill\[9\]\[33\] |
| Bundled scripts vs described steps | **Helps where steps are deterministic (indirect)** | SIGIL compiled procedure 100% vs 32.6% adherence (measured once);\[40\] SkillsBench authors note solver access confounds skill effect\[81\] |
| Output templates and machine-readable handoff | **Untested directly** | SkillJuror: flat files better where exact output contracts decide success (indirect)\[14\] |
| Capitalised imperatives | **Vendor says hurts on recent Claude models; unmeasured independently** | Anthropic "Prompting best practices" page, naming Opus 4.5/4.6 (vendor claim) |

## Details by question

**Triggering (Q5).** The description is the only text the model sees before loading; Anthropic's best-practices page sets it at ≤1,024 characters, third person, "what and when".\[82\]\[83\] Measured failures: 56% non-invocation (Vercel), up to −21% from shadowing in large libraries, and selection collapse that tracks semantic similarity among skills more than raw count (2601.04748).\[8\]\[9\]\[19\] In Claude Code, description plus `when_to_use` is cut at 1,536 characters, the listing gets 1% of context, and descriptions of least-used skills are dropped first, leaving only names.\[20\] Measured fixes: exclusion clauses (SkillAxe), description compression (SkillReducer), retrieval pre-filtering (SkillBrowser, Q4, 2610.23554),\[12\]\[34\]\[84\] and moving must-have knowledge into always-loaded context (Vercel).\[28\] There is no published number for how many skills can coexist before selection degrades in a given harness; it depends on how similar the skills are.

**Adherence over a long run (Q6).** Compliance with a loaded rule falls within a session (OR 0.944 per generated function; median first omission at the fourth function).\[33\] After auto-compaction Claude Code re-attaches each invoked skill's first 5,000 tokens within a 25,000-token total, newest first, and does not re-inject the listing.\[85\]\[86\] The only measured remedies sit outside the text: hooks that re-surface rules, linters and CI checks, and re-invoking the skill. Splitting files and moving the rule did not help.\[33\]

**Authoring methods (Q8).** Failure-derived, baseline-tested authoring has the best evidence: every loop that beats human skills (CoEvoSkills, SkillPlumber, SkillAxe, GEPA in Skill Issue) runs the task, reads the trajectory and edits against verifier feedback. Coverage-guided editing, which revises only instructions that were not followed, is the newest (Q4) and gave the largest reported gains.\[16\]\[87\] Superpowers' pressure scenarios and Anthropic's with/without-skill runs are the same idea in manual form; neither has been evaluated as a method.\[47\]\[48\] Cost: SkillReducer's compression of 600 skills cost about $14–18 one-time;\[88\] GEPA budgets run from ~20 to ~600 full evaluations.\[89\]

**Skill type (Q9).** Measured gains concentrate in specialised procedures with checkable outputs (code and security tasks +20 pp under progressive disclosure;\[14\] SWE-Skills-Bench's few "golden" skills). Generic best-practice and style skills in domains the model already knows are mostly ineffective.\[90\] Exact-format tasks favour flat, centralised constraints.\[14\] Judgment skills (review, critique) and orchestration skills have no controlled evaluations; regression-tax data suggests procedures that displace the agent's own verification hurt.\[17\]

**Model and harness dependence (Q10).** Holds across vendors: curated > none, one-shot self-generation ≤ none, library growth hurts selection. Harness-specific: 40 of 98 skills flip sign between Codex and Claude Code on the same model; Claude Code's truncation and compaction budgets.\[4\] Changed with model improvement: capitalised emphasis now overtriggers on Opus 4.5/4.6 (vendor claim, Anthropic "Prompting best practices"); stronger models need less step detail; Opus 4.7 asked clarifying questions instead of coding in 25% of single-turn trials.

**Maintenance (Q11).** No controlled study of drift or rule accretion exists. The public record shows accretion (vercel-react-best-practices 40+ → ~70 rules;\[67\] brainstorming 159 → 355 → 225 lines), and the regression-tax and SWE-Skills-Bench findings imply that each added rule carries regression risk.\[49\]\[50\]\[66\] Measured pruning tools: SkillReducer compression, SkillZip, and admission tests that require a skill to stay within a regression budget (GRASP;\[12\]\[13\]\[91\] anytime-valid admission tests, Q4, 2611.40028).\[92\]

## Disagreements

- **Agent drafting.** Anthropic and OpenAI ship skill-creator tools that have the agent draft skills; SkillsBench and ETH recommend against agent-generated files.\[72\]\[93\] Reconciled by process: the vendor tools include with/without-skill testing, which is what the positive results share.\[60\]
- **Trigger pressure.** Anthropic's skill-creator calls Claude an undertriggerer and asks for "pushy" descriptions; Anthropic's prompting guide says aggressive language now causes overtriggering.\[59\]\[94\] Superpowers' brainstorming description opens "You MUST use this" against vendor third-person guidance.\[49\]
- **Progressive disclosure.** Vendor guides make it the central design principle; the only controlled test shows +4.1 pp, not significant, and harm on exact-output tasks,\[14\] and Vercel's always-loaded index beat an on-demand skill.\[9\]
- **Agents vs humans.** CoEvoSkills states that "agents create better skills than human-curated ones";\[7\] SkillsBench, IoT-SkillsBench and the ETH study find human-written files better.\[15\]\[38\] Both are true under different processes.
- **SkillsBench self-generation size.** v1 reported −1.3 pp; v4 reports −8.1 to −11.5 pp on its dedicated-harness configurations.\[1\]\[23\] The direction agrees; the magnitude depends on configuration.

## Recommendations: authoring guide from measured findings

Measured unless marked **[consensus]**.

1. **Decide whether a skill is the right container.** Knowledge needed on most tasks goes in always-loaded context as a compact index; a skill is for a specific procedure the agent can recognise.\[29\] Low-risk skills invoked by the user can disable model invocation **[consensus; grill-me pattern]**.
2. **Write the description first and test it alone.** Lead with the trigger, state when not to use it, avoid wording close to neighbouring skills, keep it well under the harness cap. Test 8–10 should-trigger and 8–10 near-miss queries, 3 runs each, with your real skill set installed\[59\]\[95\] **[test design is consensus; exclusion and shadowing effects measured]**.
3. **Include only what the model lacks.** Do not restate public docs or general best practice.\[10\]
4. **Keep it focused:** ≤3 modules, cut non-actionable prose; put the most important content in the first 5,000 tokens.
5. **Prefer scripts for deterministic steps** and validators for output contracts; keep exact output constraints in the main file, not in references.
6. **Use plain imperatives; reserve capitals** **[vendor claim]**. Use a positive output recipe for shape problems and a prohibition with a rationalization list for discipline problems\[41\] **[measured once, author's data]**.
7. **Enforce must-hold rules outside the text** (hooks, linters, CI); expect compliance to decay within long sessions.\[33\]
8. **When to let an agent draft:** always acceptable as a first draft, never acceptable untested. The draft must go through with/without-skill runs and ideally an execution-feedback loop (GEPA- or coverage-style).
9. **When a person should edit:** to remove content that repeats docs, to own the description and boundaries, to judge regressions on tasks the agent previously solved, and to keep the file auditable **[consensus; no human-edit study exists]**.
10. **What to check after either:** gains and regressions counted separately on paired runs; trigger precision and recall; token and time cost; behaviour on a second model or harness before sharing; re-test after model upgrades.

## Caveats

- Nearly every positive result for an automatic method comes from its own authors on SkillsBench; the one independent comparison (Skill Issue) shrank SkillOpt's gain to +0.1 pp.\[6\]
- Many studies do not report repeated runs or variance; few use blinded judges, and several process metrics rely on LLM judges.
- Vendor statements about their own skills and guidance (Anthropic, OpenAI, Vercel) are unverified unless listed as replicated above.
- Install counts come from third-party snapshots of skills.sh and differ between snapshots; some skill sizes are third-party counts.
- The Claude Code bundled skills cannot be analysed because their text is not public.\[96\]

## Open questions and the experiments that would settle them

1. **Does a human-edited agent draft beat both?** Same 80+ tasks, four arms (one-shot agent, human, agent-then-human-edit, agent loop), 5 runs each, 3 model vendors, blinded verifiers, gains and regressions reported separately.
2. **Do reasons attached to rules improve adherence?** Knowledge-matched variants with and without one-line reasons, on rules that tempt violation, across model tiers.
3. **Do examples and counter-examples help or anchor?** Ablate examples in 30 skills, measure pass rate and output diversity.
4. **Checklist vs prose:** identical content rendered both ways, multi-step procedures, adherence measured per step.
5. **How many skills can coexist?** Grow libraries of controlled semantic similarity in Claude Code, Codex and Gemini CLI, measuring selection accuracy at each size.
6. **Does capitalised emphasis now hurt?** Same rule in plain, bold and capitalised form, on Opus/Sonnet, GPT and Gemini, measuring both compliance and overtriggering.
7. **Do complex rules decay faster than the trivial marker?** Repeat the McMillan design with conditional and multi-step rules across multi-turn sessions with compaction.\[33\]
8. **Do skills drift?** Track a set of public skills across versions, rerunning each version on fixed tasks to relate rule additions to regressions.
9. **Judgment and orchestration skills:** paired evaluations of review and multi-agent orchestration skills with blinded human graders.
10. **Independent replication** of CoEvoSkills, SkillPlumber and SkillOpt on a held-out benchmark not used in their development.

## Sources

1. [SkillsBench: Benchmarking How Well Agent Skills Work Across Diverse Tasks](https://arxiv.org/pdf/2602.12670)
2. [Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents?](https://arxiviq.substack.com/p/evaluating-agentsmd-are-repository)
3. [SkillsBench: Benchmarking How Well Agent Skills Work Across Diverse Tasks](https://arxiv.org/abs/2602.12670)
4. [SWE-Skills-Bench: Do Agent Skills Actually Help in Real-World Software Engineering?](https://www.alphaxiv.org/abs/2603.15401)
5. [SkillOpt: Executive Strategy for Self-Evolving Agent Skills](https://arxiv.org/pdf/2605.23904)
6. [Skill Issue: Lessons from Optimizing Repository SKILLs for Coding Agents](https://arxiv.org/pdf/2609.12742)
7. [CoEvoSkills: Self-Evolving Agent Skills via Co-Evolutionary Verification](https://arxiv.org/html/2604.01687v3)
8. [More Skills, Worse Agents? Skill Shadowing Degrades Performance When Expanding Skill Libraries](https://arxiv.org/html/2605.24050v1)
9. [Vercel — AGENTS.md outperforms skills in our agent evals — AI & Agent Evaluation](https://ai-eval.org/post/vercel-agents-md-outperforms-skills-in-our-agent-evals)
10. [Evaluating AGENTS.md:Are Repository-Level Context Files Helpful for Coding Agents?](https://arxiv.org/html/2602.11988v3)
11. [\[2602.11988\] Evaluating AGENTS.md:Are Repository-Level Context Files Helpful for Coding Agents?](https://ar5iv.labs.arxiv.org/html/2602.11988)
12. [SkillReducer: Optimizing LLM Agent Skills for Token Efficiency](https://www.alphaxiv.org/abs/2603.29919)
13. [The Regression Tax: Decomposing Why Skills Help and Hurt LLM Agents](https://arxiv.org/pdf/2607.22520)
14. <https://arxiv.org/pdf/2606.11543>
15. [Do LLM-Generated Skills Make Better AI Data Scientists? A Component Ablation Across Data-Science Workflows](https://arxiv.org/html/2607.07504v1)
16. [\[2611.25429v1\] Evolve Where It Matters: Coverage-Guided Self-Evolution of Agent Skills](https://arxiv.org/abs/2611.25429v1)
17. [\[2607.22520\] The Regression Tax: Decomposing Why Skills Help and Hurt LLM Agents](https://arxiv.org/abs/2607.22520)
18. [Adding skills to an AI agent breaks work it already did right, and the cost cancels most of the gain — Ground Truth](https://groundtruth.day/news/adding-skills-to-an-agent-breaks-work-it-already-did.html)
19. [When Single-Agent with Skills Replace Multi-Agent Systems and When They Fail](https://arxiv.org/html/2601.04748)
20. [Rules in your Agent Skill are only suggestions - DEV Community](https://dev.to/huang_stephen/rules-in-your-agent-skill-are-only-suggestions-3kfk)
21. [EvolvingBrain: An Adaptive Skill System for Multi-modal Agents Self-Evolution in Open Worlds](https://arxiv.org/pdf/2610.20786)
22. [Managing Procedural Memory in LLM Agents: Control, Adaptation, and Evaluation](https://arxiv.org/pdf/2606.23127v1)
23. [SoK: Agentic Skills -- Beyond Tool Use in LLM Agents](https://arxiv.org/pdf/2602.20867)
24. [\[2602.12670v1\] SkillsBench: Benchmarking How Well Agent Skills Work Across Diverse Tasks](https://arxiv.org/abs/2602.12670v1)
25. [SkillsBench: Benchmarking how well agent skills work across diverse tasks](https://news.ycombinator.com/item?id=47040430)
26. [MUSE-Autoskill: Self-Evolving Agents via Skill Creation, Memory, Management, and Evaluation](https://arxiv.org/pdf/2605.27366)
27. [SkillGenBench: Benchmarking Skill Generation Pipelines for LLM Agents](https://arxiv.org/html/2605.18693v1)
28. [Vercel's Agent Evals: AGENTS.md vs Skills - CHSAMI](https://chsami.com/posts/vercel-agents-md-vs-skills.html)
29. [Vercel Research: Dumb Markdown File Outperforms Skills for AI Coding Agents](https://aihola.com/article/vercel-agents-md-beats-skills-ai-coding)
30. [Skills Without Evals Are Just Markdown and Hope - DEV Community](https://dev.to/danielsogl/skills-without-evals-are-just-markdown-and-hope-3a71)
31. [Industry roundup #11](https://betterthanrandom.substack.com/p/industry-roundup-11)
32. [Stop Putting Best Practices in Skills - DEV Community](https://dev.to/edysilva/stop-putting-best-practices-in-skills-3pof)
33. <https://arxiv.org/pdf/2605.10039>
34. [SkillAxe: Sharpening LLM-Authored Agent SkillsThrough Evaluation-Guided Self-Refinement](https://arxiv.org/html/2606.10546v2)
35. [SkillAxe: Sharpening LLM-Authored Agent Skills Through Evaluation-Guided Self-Refinement](https://arxiv.org/pdf/2606.10546)
36. [Evolve Where It Matters: Coverage-Guided Self-Evolution of Agent Skills](https://arxiv.org/pdf/2611.25429)
37. [Managing Procedural Memory in LLM Agents: Control, Adaptation, and Evaluation](https://arxiv.org/html/2606.23127v1)
38. [Skilled AI Agents for Embedded and IoT Systems Development](https://arxiv.org/html/2603.19583v1)
39. [The Regression Tax: Decomposing Why Skills Help — and Hurt — LLM Agents](https://arxiv.org/html/2607.22520v1)
40. [SIGIL: Skill Compilation for Reliable and Efficient Agent Execution](https://arxiv.org/pdf/2607.27309)
41. <https://raw.githubusercontent.com/obra/superpowers/main/skills/writing-skills/SKILL.md>
42. [MedSkill-E\$^{2}\$: Evaluating and Evolving Skills for Medical Agents](https://arxiv.org/pdf/2611.34250)
43. [\[2602.11988\] Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents?](https://arxiv.org/abs/2602.11988)
44. [Best Claude Code skills: the most-installed in 2026](https://paywithlocus.com/guides/best-claude-code-skills)
45. [Best Agent Skills for Claude Code 2026: Top 100 - DATASUMI](https://www.datasumi.com/blog/best-agent-skills-claude-code-2026)
46. [Skills.sh Review 2027: Free Agent Skills, One npx Command](https://vibecoding.app/blog/skills-sh-review)
47. [Superpowers: The Technology to "Persuade" AI Agents—Why Psychological Principles Change Code Quality - DEV Community](https://dev.to/tumf/superpowers-the-technology-to-persuade-ai-agents-why-psychological-principles-change-code-quality-2d2f)
48. [Superpowers explained: the popular Claude plugin that enforces TDD, subagents, and planning](https://ai.sulat.com/superpowers-explained-the-claude-plugin-that-enforces-tdd-subagents-and-planning-c7fe698c3b82?gi=0dd6bb6b594d)
49. [superpowers/skills/brainstorming/SKILL.md at main · obra/superpowers](https://github.com/obra/superpowers/blob/main/skills/brainstorming/SKILL.md)
50. [superpowers/skills/brainstorming/SKILL.md at d884ae04edebef577e82ff7c4e143debd0bbec99 · obra/superpowers · GitHub](https://github.com/obra/superpowers/blob/d884ae04edebef577e82ff7c4e143debd0bbec99/skills/brainstorming/SKILL.md)
51. [superpowers/skills/brainstorming/SKILL.md at 22f0b463e7a5e579904dd6211a520321035526f7 · obra/superpowers · GitHub](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/brainstorming/SKILL.md)
52. [superpowers/skills/brainstorming/SKILL.md at 2ce8aa15d05bd57213e6f746f953aafb7ded7a8b · obra/superpowers · GitHub](https://github.com/obra/superpowers/blob/HEAD/skills/brainstorming/SKILL.md)
53. [superpowers/skills/test-driven-development/SKILL.md at main · obra/superpowers · GitHub](https://github.com/obra/superpowers/blob/main/skills/test-driven-development/SKILL.md)
54. [--- name: test-driven-development](https://raw.githubusercontent.com/obra/superpowers/main/skills/test-driven-development/SKILL.md)
55. [skills/skills/frontend-design/SKILL.md at main · anthropics/skills](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md)
56. [Update frontend-design skill (#1293) · anthropics/skills@2235be7 · GitHub](https://github.com/anthropics/skills/commit/2235be7c60b551f5de82ade908fd3816455afcda)
57. [skills/skills/frontend-design/SKILL.md at main · anthropics/skills · GitHub](https://translate.google.com/translate?client=srp&hl=pt&sl=en&tl=pt&u=https%3A%2F%2Fgithub.com%2Fanthropics%2Fskills%2Fblob%2Fmain%2Fskills%2Ffrontend-design%2FSKILL.md)
58. [skills/skills/skill-creator/SKILL.md at main · anthropics/skills](https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md)
59. [How to write evals for agent skills (Claude Skills and SKILL.md): trigger tests, on/off comparisons, graders and CI - DEV Community](https://dev.to/shubhampalriwala/how-to-write-evals-for-agent-skills-claude-skills-and-skillmd-trigger-tests-onoff-21n4)
60. [skill-creator - AI Agent Skill](https://skills.browseract.com/skills/anthropics-skills-skill-creator)
61. [skills/skills/productivity/grill-me/SKILL.md at main · mattpocock/skills · GitHub](https://github.com/mattpocock/skills/blob/main/skills/productivity/grill-me/SKILL.md)
62. [skills/skills/productivity/grilling/SKILL.md at main · mattpocock/skills · GitHub](https://github.com/mattpocock/skills/blob/main/skills/productivity/grilling/SKILL.md)
63. [mattpocock-skills/grill-me/SKILL.md at main · SimonHeybrock/mattpocock-skills · GitHub](https://github.com/SimonHeybrock/mattpocock-skills/blob/main/grill-me/SKILL.md)
64. [skills/docs/productivity/grill-me.md at main · mattpocock/skills · GitHub](https://github.com/mattpocock/skills/blob/main/docs/productivity/grill-me.md)
65. [agent-skills/skills/react-best-practices/SKILL.md at react-best-practices · vercel-labs/agent-skills · GitHub](https://github.com/vercel-labs/agent-skills/blob/react-best-practices/skills/react-best-practices/SKILL.md)
66. [Vercel React Best Practices Skill: Install](https://uichemy.com/design-skills/vercel-react-best-practices/)
67. [Agent Skills Marketplace: Skills.sh Guide (2026)](https://virtualuncle.com/agent-skills-marketplace-skills-sh-2026/)
68. [agent-skills/skills/react-best-practices/SKILL.md at main · vercel-labs/agent-skills · GitHub](https://github.com/vercel-labs/agent-skills/blob/main/skills/react-best-practices/SKILL.md)
69. [find-skills Agent Skill by vercel-labs](https://skills.suedeai.ai/directory/vercel-labs/skills/find-skills/)
70. [skills/skills/find-skills/SKILL.md at main · vercel-labs/skills · GitHub](https://github.com/vercel-labs/skills/blob/main/skills%2Ffind-skills%2FSKILL.md)
71. [Find Skills Skill](https://agent-skills.md/skills/vercel-labs/add-skill/find-skills)
72. [skills/skills/.system/skill-creator/SKILL.md at main · openai/skills · GitHub](https://github.com/openai/skills/blob/main/skills/.system/skill-creator/SKILL.md)
73. [codex/codex-rs/skills/src/assets/samples/skill-creator/SKILL.md at main · openai/codex · GitHub](https://github.com/openai/codex/blob/main/codex-rs/skills/src/assets/samples/skill-creator/SKILL.md)
74. [skill-creator - Design & UI Agent Skill](https://skillmd.ai/skills/skill-creator/)
75. [30 Best Claude Code Skills for 2026 (by Use Case)](https://felloai.com/the-30-best-claude-code-skills-to-add-picked-by-use-case/)
76. [With the addition of \`/simplify\` and \`/batch\` to Claude Code, AI coding has moved from 'writing' to 'refining and migrating'｜剛｜生成AI×アプリ開発｜予備試験講師](https://note.com/fugusaka/n/n4e0c2a146c5e?hl=en)
77. [Claude Code Updates: Introducing /simplify and /batch Skills, Enhanced UX, and More](https://daily.dev/posts/claude-code-updates-introducing-simplify-and-batch-skills-enhanced-ux-and-more-sq7rtuwl2)
78. [Claude Code changelog - Claude Code Docs](https://code.claude.com/docs/en/changelog)
79. [\[DOCS\] Bundled skill docs still use \`/simplify\` and omit \`/code-review \[effort\]\` · Issue #61030 · anthropics/claude-code · GitHub](https://github.com/anthropics/claude-code/issues/61030)
80. [More Skills, Worse Agents? Skill Shadowing Degrades Performance When Expanding Skill Libraries](https://arxiv.org/pdf/2605.24050)
81. [FinSkillBench: Evaluating AI Agents and Domain Skills for Investment Management](https://arxiv.org/pdf/2608.18099)
82. [Skill authoring best practices - Claude Docs](https://anthropic.mintlify.app/en/docs/agents-and-tools/agent-skills/best-practices)
83. [Skill authoring best practices — Documentation (Free)](https://www.beri.net/learning/claude-docs-skill-authoring-best-practices)
84. [SkillBrowser: Selective Skill Exposure for Scalable Skill-Using Agents](https://arxiv.org/pdf/2610.23554)
85. [What Claude Code Keeps of Your Skills After Compaction](https://pub.towardsai.net/what-claude-code-keeps-of-your-skills-after-compaction-42d81853ee3c?gi=d7510c5e5d76)
86. [What Claude Code Keeps of Your Skills After Compaction — wpnews](https://wpnews.pro/news/what-claude-code-keeps-of-your-skills-after-compaction)
87. [\[2611.25429\] Evolve Where It Matters: Coverage-Guided Self-Evolution of Agent Skills](https://arxiv.org/abs/2611.25429)
88. [SkillReducer: Optimizing LLM Agent Skills for Token Efficiency](https://gist.science/paper/2603.29919)
89. [dspy-agent-skills/skills/dspy-gepa-optimizer/SKILL.md at main · intertwine/dspy-agent-skills · GitHub](https://github.com/intertwine/dspy-agent-skills/blob/main/skills/dspy-gepa-optimizer/SKILL.md)
90. [\[2603.15401v1\] SWE-Skills-Bench: Do Agent Skills Actually Help in Real-World Software Engineering?](https://arxiv.org/abs/2603.15401v1)
91. [SkillZip: Evaluation-Free Skill Compression for Self-Evolving Agents by Discovering Reusable Structure](https://arxiv.org/pdf/2608.11079)
92. [Certifying That an Agent Skill Helps: Anytime-Valid, Resubmission-Proof and Verifiable Admission for Skill Registries](https://arxiv.org/pdf/2611.40028)
93. [Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents?](https://arxiv.org/pdf/2602.11988)
94. [Prompting best practices - Claude Platform Docs](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
95. [Optimizing skill descriptions - Agent Skills](https://agentskills.io/skill-creation/optimizing-descriptions)
96. [/simplify skill is undocumented and has no changelog/release-note entry · Issue #97711 · anthropics/claude-code · GitHub](https://github.com/anthropics/claude-code/issues/97711)
