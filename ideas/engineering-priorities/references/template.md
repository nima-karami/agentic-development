# Engineering priorities: doc skeleton

Scenario form is the six-part quality-attribute scenario (source, stimulus, artifact,
environment, response, response measure); the artifact usually goes in the stimulus
line for brevity. Ranking follows the utility-tree idea: business importance against
architectural difficulty, with only the high ones shaping structure. The "Facts"
block matches the load and stakes fields an audit profile needs, so a later audit can
read it instead of asking again.

```markdown
# <Project> — engineering priorities
Tier: LITE|FULL · Brief: <path, version> · Ranking: confirmed <owner, date> | not confirmed

## Ranked priorities
1. <Attribute> — why first: <one line tied to a brief goal or constraint>
2. …
3. …
Guardrails (floors, not optimised): <attribute — floor scenario ID>
Not applicable: <attribute — reason>

## Scenarios
| ID | Attribute | Source → stimulus | Environment | Response | Measure | Status | Check |
|---|---|---|---|---|---|---|---|
| Q-1 | Performance | Staff member opens item page | Office Wi-Fi, normal load | Page shows item and holder | p95 ≤ __ ms | owner to set | gate (perf budget) |

## Trade-offs
- Q-1 vs Q-3: <which wins, where>.

## Constraints
C-1 <decided fact> — source <owner, date | brief S-n | regulation>.

## Non-goals
N-1 <attribute>: will not <…>. Reopen when <trigger>.

## Facts (unknown is a valid value)
Users and concurrency · peak rate and burst shape · data volume · client devices and
network · sensitive data classes · money · auth model and tenancy · trust zones ·
deploy model · who operates it · run-cost ceiling.

## Decisions Needed
| # | Question | Default taken | Severity |
```
