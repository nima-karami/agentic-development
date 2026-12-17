# Report layout

`report.md` is what the owner reads. Lead with the answer; keep it to what a decision
needs; link into `work/` for the rest. Tables for anything with more than three
parallel items.

```markdown
# Design review — <system> @ <short sha>

<date> · tier <LITE|FULL> · record <path> · drivers <confirmed|unconfirmed> · isolation <independent|sequential>

## Verdict
<Three or four sentences. Is the design good, and where? What is the one-sentence shape
of the clean design? How much of it is worth reaching from here, what is the single
most valuable change, and what should not be touched?>

## Drivers
| # | Driver | Kind | Status | Source |
|---|---|---|---|---|
| D1 | <attribute or scenario: stimulus → what must stay true> | quality / change / pain / constraint | confirmed / unconfirmed | <owner, date / record anchor> |

## What to keep
| # | Decision or structure | Designed or grown | Evidence it holds |
|---|---|---|---|
| K1 | … | designed (<anchor>) | <record / read anchors> |

## Critique
| # | Dimension | As built | Why, in one line |
|---|---|---|---|
| 1 | Requirement & quality-attribute fidelity | 🟢🟡🔴 | … |

### Design causes, ranked
| # | Cause | What it has cost | Hurts drivers | Evidence |
|---|---|---|---|---|
| L1 | <one structural fact> | <commits, co-change, findings, defects> | D2, D4 | <anchors> |

Tolerated (real, but costs nothing against a driver): <list>

### Scenario walk
| Scenario | Today | Result |
|---|---|---|
| D3 <scenario> | <what has to change, from edges / co-change / reads> | risk / non-risk / sensitivity point / trade-off point |

## The clean design
<One paragraph: what you would build today for these drivers knowing these learnings —
the shape, and the two or three ideas it rests on. This section is the whole greenfield
answer; it is not reduced to what is cheap to reach.>

<A diagram only if it shows something the tables do not: runtime units and the allowed
dependencies between modules. Arrows point from the dependent to what it depends on.>

| Element | What it is | Why (trace) | Deliberately not built |
|---|---|---|---|
| Runtime units | … | K1, D2 | … |
| Modules and allowed dependencies | … | L1, L4 | … |
| State ownership | … | L3 | … |
| Communication primitives | … | L2 | … |
| Rule for growth | <where the next feature goes; what it may not touch> | L1 | … |
| Failure model | … | D1, L3 | … |

**Refuted on merit:** <elements the challengers disproved, and the counter-evidence>.
Elements that hold on merit but are expensive to reach are not listed here; they stay
in the table above and get their reach below.

**Rubric for the clean design:** <seven marks, with a line for any that is not 🟢>.

## From here to there
| Element | Trace | Keep / change / new / drop | Reach | Worth it | Cost of leaving it | Enforcing rule | Merit challenge |
|---|---|---|---|---|---|---|---|
| … | L1, D4 | change | incremental / needs a migration / only in a rebuild | yes / no: <why> | <measured, from the learning> | <structural test, lint rule, check> | holds / weakened: <objection> |

**Recommended for this codebase:** <the rows marked worth it, in one or two sentences>.
**What only a rebuild buys:** <the rows that hold on merit and are not worth migrating to>.

## Decisions needed
### 0. Are these the right drivers, in this order?
<Only when drivers are unconfirmed. No options table: list what would change in the
design if a driver were dropped or re-ranked.>

### <decision, as a question>
| Option | What it means | Cost | Risk | Can it be undone |
|---|---|---|---|---|
| Keep as is | … | … | … | — |
| Smallest change | … | … | … | … |
| Clean change | … | … | … | … |

Recommendation: <one line, or "evidence does not settle this"> · Would settle it: <the
measurement or spike>

## Not covered
- <record gaps carried over; files not read in full; unconfirmed drivers; anything skipped>
```

Then the handoff block from the skill.

## Rules for the report

- One design in "The clean design". If two shapes survive and evidence cannot choose,
  the disagreement is a decision, not a second design section.
- The clean design is complete on its own. A reader who stops after that section knows
  what the 2.0 would be and why.
- Every row of "From here to there" has a trace and an enforcing rule; where no
  mechanical rule exists, the cell says how erosion would be noticed.
- A weakened element is not a rejected one. It stays, cut to the part that held, with
  its objection in the last column.
- Length: the owner reads this in one sitting — about 250 lines; past 300, move
  argument into `work/`. Table cells are a line or two; the
  argument stays in `work/` behind a link.
- Every row in "From here to there" has a reach. "Only in a rebuild" is a legitimate
  answer and is where the greenfield view earns its place: it tells the owner what
  incremental work can never buy.
- No sequencing, no estimates in days, no task list.
- Evidence labels (`record`, `read`, `computed`, `judgment`) stay on claims in the
  critique and the design; the verdict paragraph may drop them.
