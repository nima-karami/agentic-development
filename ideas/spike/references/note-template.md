# Spike note

The branch-table idea (each finding mapped in advance to the outcome it would produce,
"unmeasured counts as fail") comes from a field spike that worked well. Time-box
lengths in the research are house defaults, not validated: roughly 30 minutes to 2
hours for a material decision, 1–3 days for an architectural one.

```markdown
# Spike: <slug>  ·  <date>

## Card (written before any code; never edited after the run)
- Question: <one falsifiable question>
- Assumption tested: <A-n from the brief | D-n from the design>
- Pass if: <observable condition>
- Fail if: <observable condition>
- If pass: <what we keep deciding>. If fail: <what changes>.
- Time box: <length> [owner | default]
- Code lives in: <temp path | throwaway branch>

## Result: confirmed | refuted | inconclusive
<two or three lines; for inconclusive, what blocked the measurement>

## Findings
| # | Finding | How known (measured / read in source or docs / assumed) | Evidence |
|---|---|---|---|

Versions: <runtime, library, platform versions used>

## Changes proposed
Brief: B-1 <current text> → <proposed text> — finding #n
Design inputs: <constraint or limit the architecture must respect> — finding #n

## Not answered (candidate spikes, not run)
- …

## Code
Deleted <how, when> | kept: <what> — owner approval <date>, reason <…>, to be rebuilt to standard.
```
