# Positioning and Messaging Before the Page: A Research Synthesis for B2B, B2C, and AI-Era Products

## Executive answer

1. **Positioning is not messaging.** Positioning is the strategic choice of *which customer, alternatives, value and market frame make the product easiest to understand and choose*; messaging is the translation of that choice into claims, proof and objections. The literature itself is inconsistent about the word “positioning,” so teams need an explicit internal definition. citeturn805083search1turn805083search11turn817222search0  
2. **The real B2B/B2C divide is purchase structure, not the legal identity of the buyer.** What matters is involvement, stakes, purchase frequency, number of decision-makers, reversibility, existing category knowledge and whether buyers actively compare alternatives. citeturn288248search11turn288248search4turn288248search5  
3. **Dunford is the strongest practical positioning method for considered purchases with explicit alternatives**, especially B2B technology. It becomes less diagnostic when buyers barely compare brands, purchases are habitual, or broad mental availability matters more than articulated differentiation. Her method is based primarily on repeated client work, not controlled research. citeturn817222search0turn817222search1  
4. **Jobs-to-be-Done is strongest upstream of positioning.** It is a method for discovering demand, switching forces and true alternatives; it is not by itself a complete market-positioning system. Christensen’s version is theory plus cases; Moesta’s is heavily practitioner-derived. citeturn764682search0turn764682search1turn764682search3  
5. **The Sharp–Ehrenberg evidence materially limits classic differentiation doctrine.** Across many mature consumer categories, most buyers do not report strong perceptions of brand difference, yet buy anyway; penetration, mental availability and physical availability explain important patterns of brand growth. This does **not** prove differentiation never matters, especially in new, high-consideration or technically heterogeneous markets. citeturn884642view0turn884642view1  
6. **For a new product, category clarity normally beats category invention.** Use an existing category if it helps the customer retrieve the right alternatives; create a subcategory when a new “must-have” changes the comparison; invent a category only when existing frames actively mislead. Category-creation doctrine is influential but rests far more on retrospective cases than experimental evidence. citeturn805083search3turn805083search4turn817222search6  
7. **Offer design is part of positioning.** Price, demo, trial, freemium and guarantee determine who can experience value, how much commitment is required and what the product implicitly claims about itself. There is good causal evidence for some trial-design questions, but very little universal evidence that “freemium,” “demo-first” or public pricing is intrinsically superior. citeturn232052search6turn232052search7  
8. **Message hierarchy should follow the buyer’s state of knowledge.** Category-aware buyers can be led with differentiated value; problem-aware buyers usually need the problem or outcome first; unaware buyers need context before comparison. Schwartz’s awareness model remains a useful practitioner heuristic, but it is not a general behavioral law supported by modern experimental research. citeturn232052search0turn232052search3  
9. **AI is excellent at research compression, not at deciding the position.** It can cluster interview transcripts, reviews and competitor claims, but reviews and forums are self-selected, and LLM qualitative coding can introduce systematic bias and lose context. Human interpretation is still required for the strategic trade-offs. citeturn925407search11turn925407search2turn925407search0  
10. **By 2026, positioning matters more, not less.** AI has lowered the cost of producing software and marketing content, buyers increasingly use AI systems to construct shortlists, and generative systems can homogenize language and ideas. The measured evidence supports those directions; claims that “product differentiation is dead” remain commentary. citeturn194110search10turn488811search0turn488811search5turn194110search3  

Throughout this report, **Established** means supported by replicated or substantial empirical research; **Contested** means credible schools or evidence disagree; **Practitioner evidence** means repeated field experience without controlled causal evidence; **Opinion** means a synthesis or recommendation derived from the evidence rather than directly demonstrated by it.

## The field: what decisions actually sit upstream of a page

### The dependency graph

The cleanest way to resolve the vocabulary problem is to treat the work as a chain of decisions rather than a single exercise called “positioning.”

```text
Observed demand / customer circumstances
            │
            ▼
    Customer / segment choice
            │
            ├─────────────► Buying process / decision unit
            │                         │
            ▼                         │
Competitive alternatives ◄───────────┘
            │
            ▼
Capabilities / product truths
            │
            ▼
Differentiated or relevant value
            │
            ▼
Market frame / category
            │
            ▼
POSITIONING RECORD
(customer + alternatives + value + frame + reasons to believe)
            │
      ┌─────┴───────────┐
      ▼                 ▼
   Offer             Brand system
(price, trial,       (name, voice,
demo, free...)        distinctive cues)
      │                 │
      └─────┬───────────┘
            ▼
      Message hierarchy
(primary claim → supporting claims → proof → objections)
            │
            ▼
        Page / sales story
```

The arrows are not purely one-way. Dunford’s updated process explicitly starts with alternatives, then capabilities, differentiated value, best-fit accounts and category, because changing the competitive frame changes what counts as valuable. Keller’s academic brand-positioning tradition likewise treats target market, competitive frame, points of parity and points of difference as interdependent. citeturn817222search2turn805083search11

The principal schools “own” different parts of this graph:

| Decision | Strongest traditions | What they are trying to explain |
|---|---|---|
| Customer/segment | STP; JTBD; customer development; qualitative research | Whose problem or progress matters |
| Demand and alternatives | Christensen/Moesta JTBD; Dunford; customer development | Why a switch happens and what is displaced |
| Positioning | Ries & Trout; Keller; Dunford; Moore | What mental/commercial frame makes the offer intelligible and preferable |
| Category | Moore; Aaker; Dunford; category-design practitioners | Which comparison set the product should inhabit |
| Value proposition | Keller; Osterwalder/Strategyzer; pricing/innovation tradition | What value is promised to a selected customer |
| Offer | pricing research; Ramanujam; SaaS experimentation | What is exchanged, when and with what risk |
| Messaging | direct response; product marketing; sales-pitch practice | What claims and proof should be communicated, in what order |
| Brand | Keller/Aaker; Ehrenberg-Bass/Romaniuk | Memory structures, identity and retrieval |
| Growth through brand | Ehrenberg-Bass; Binet/Field | How brands gain buyers and remain mentally/physically available |

The disagreement about language is real rather than semantic nit-picking. A systematic review of positioning literature found no settled definition: “positioning” has variously meant segment choice, perception, image, the feature to emphasize, or the location a brand occupies relative to competitors. citeturn805083search1

For this report, use these operational definitions:

**Positioning** = the strategic choice of customer, competitive frame, differentiated/relevant value and market category that gives the product useful context.

**Value proposition** = the value promise for a particular customer and job, not the entire competitive position. Osterwalder’s system describes it in terms of jobs, pains and gains; Keller uses the phrase more broadly inside positioning. citeturn805083search6turn805083search9turn805083search0

**Brand** = the memory and identity system attached to the product or company. In Ehrenberg-Bass work, distinctive assets are mechanisms that help a brand be recognized and retrieved; they are not the same thing as a differentiated value proposition. citeturn665498search5turn665498search7

**Messaging** = the ordered claims, reasons to believe and objection answers that communicate the position. It is downstream from positioning, even though market feedback from messages can force the position to change. Dunford’s *Sales Pitch* exists specifically because she found that teams could agree on positioning yet fail to translate it into a selling story. citeturn817222search3turn817222search4

### The forks that change the answer most

```text
START
 │
 ├── Is this purchase actively considered?
 │      │
 │      ├── LOW: habitual / low-cost / frequent / repertoire purchase
 │      │       → prioritize salience, category-entry cues, availability,
 │      │         recognizability; differentiation may play a smaller role
 │      │
 │      └── HIGH: expensive / risky / infrequent / researched
 │              → explicitly map alternatives, differentiated value,
 │                proof, objections and decision criteria
 │
 ├── Is there a category the buyer already understands?
 │      │
 │      ├── YES and accurate → use it
 │      ├── YES but inadequate → subcategory / qualifier
 │      └── NO → teach problem + new frame; expect education cost
 │
 ├── Does one person decide?
 │      │
 │      ├── YES → one principal job and objection structure may suffice
 │      └── NO → separate user, champion, buyer, approver, blocker jobs
 │
 ├── Is switching costly or risky?
 │      │
 │      ├── HIGH → evidence, migration, security, social proof, risk reduction
 │      └── LOW → time-to-value and immediate experience dominate more
 │
 ├── Does the buyer know the problem/category?
 │      │
 │      ├── UNAWARE → situation/problem
 │      ├── PROBLEM AWARE → outcome/solution type
 │      ├── CATEGORY AWARE → differentiated value
 │      └── PRODUCT AWARE → proof/offer/objection
 │
 └── Can value be experienced cheaply before purchase?
        │
        ├── YES → trial/freemium/reverse trial may be viable
        └── NO → demo, proof, pilot, guarantee or sales-assisted evaluation
```

The first fork is especially important. Research on low-involvement repeat purchases finds that consumers often use simple choice rules rather than elaborate comparison. Organizational buying research finds almost the opposite pattern as complexity rises: more people tend to become involved and individual influence falls. citeturn288248search5turn288248search4

That is why “B2B versus B2C” is a poor primary segmentation for positioning practice.

## Finding demand, comparing positioning methods, and locating the B2B–B2C boundary

### How to find the customer and the real alternatives

The strongest common principle across Christensen/Moesta, Fitzpatrick, Steve Blank and modern qualitative research is: **ask about actual behavior and a specific past episode, not opinions about a hypothetical future product.** Christensen’s JTBD work asks what caused a customer to “hire” a solution; Moesta reconstructs a switching timeline; Fitzpatrick warns against collecting compliments and speculative feature requests; Blank treats early beliefs as hypotheses to be confronted with real customers. citeturn764682search0turn764682search6turn764682search10turn955945search3

For an existing product, recruit four particularly useful groups: recent buyers, recent switchers, people who evaluated but did not buy, and users who stopped. For a pre-launch product, recruit people who have **recently experienced the situation you intend to improve**, especially those who improvised a workaround or recently purchased an adjacent solution. That is more informative than recruiting people merely because they match a demographic persona. This is consistent with JTBD’s emphasis on causal circumstances and with Dunford’s insistence on understanding what the customer would do if your product did not exist. citeturn411930search7turn817222search2

A useful interview sequence is:

1. Reconstruct a **specific recent episode**: “Take me back to the first time you realized something had to change.”
2. Recover the timeline: first thought, passive search, active search, decision, first use.
3. Ask what triggered movement: “What changed?”
4. Ask what they were doing before: “How were you handling this previously?”
5. Force the alternative question: “If you had not bought this, what would you have done?”
6. Recover the consideration set: “What else did you seriously consider?”
7. Probe consequences, not adjectives: when someone says “easy,” ask what was difficult before and what observable difference “easy” made.
8. Recover decision criteria: “What did you have to believe before choosing it?”
9. Separate stakeholders: “Who else cared, and what did they care about?”
10. Ask what almost stopped the purchase.
11. Ask what happened after purchase that confirmed or contradicted expectations.
12. Only at the end, if useful, show a concept and ask the interviewee to explain it back in their own words.

Moesta’s method is particularly valuable because the “competitive alternative” can be a workaround, inaction or another category entirely. In his own explanation of JTBD, he says he knows he has reached an analytically useful level when he can see adjacent categories from which demand is being taken. citeturn411930search5

**How many?** There is no scientifically defensible universal startup number. A 2022 systematic review of empirical saturation studies found that narrowly defined qualitative studies with relatively homogeneous populations commonly reached saturation around **9–17 interviews**; the older Guest et al. experiment found basic themes visible early and saturation around 12 in its particular dataset. Those findings are research-design guidance, not a product-discovery law. citeturn955945search0turn955945search2

A good small-team operating rule is therefore **waves rather than quotas**: start with roughly 6–8 interviews in one tightly defined situation, code them, run another 4–6, and stop only when additional interviews cease changing the important hypotheses. If you discover materially different buyer types, treat them as separate populations. This is a synthesis rather than a directly tested startup rule. Blank’s famous 100-interview cadence served a different purpose: forcing Lean LaunchPad teams to test an entire business model across customers and stakeholders, not establishing 100 as the minimum for one positioning question. citeturn955945search4

### What AI agents can and cannot do

AI agents are well suited to **retrieval, compression and deductive classification**. Give an agent a defined corpus of interviews, sales transcripts, app reviews or forum threads and it can identify repeated phrases, candidate jobs, cited alternatives, objections, trigger events and competitor names; it can also apply a human-defined coding scheme consistently enough to reduce clerical work. A 2026 scoping review found LLMs already being used for coding and theme identification, but reported human–LLM agreement varying enormously across studies and noted that most published work retains human verification. citeturn925407search0

They are weaker at deciding what the evidence *means*. Controlled methodological work has shown that LLM coding errors can correlate with interviewee characteristics, creating systematic rather than random bias. Other studies find acceptable performance on predefined deductive codes but poorer contextual and inductive interpretation. citeturn925407search2turn925407search4

Review and forum mining has a separate problem: **the corpus itself is biased before the model touches it.** Research across more than 280 million online reviews found strong polarity and self-selection effects; people with extreme experiences are more likely to post. Platform design also changes who posts and how they rate. citeturn925407search11turn925407search9

So the defensible AI workflow is:

**AI may find patterns; humans decide whether the sample represents the market. AI may code evidence; humans adjudicate strategically important codes. AI may propose positions; humans must choose which trade-off the company will actually make.**

### Positioning methods side by side

| Method | Assumes | Inputs | Core steps | Output | Evidence basis | Where it breaks |
|---|---|---|---|---|---|---|
| **Dunford, Obviously Awesome** | Buyers compare alternatives and value can be traced to product capabilities | Alternatives, capabilities, value, best-fit accounts, category | Alternatives → capabilities → differentiated value → best-fit customers → market category | Explicit positioning record | **Practitioner evidence:** hundreds of B2B technology engagements by 2026 | Low-consideration repertoire categories; products where buyers barely compare; contexts where awareness/distribution dominate |
| **Ries & Trout** | The key battle is for a simple mental “slot” relative to competitors | Existing category perceptions, leaders, competitor positions | Find/claim an available position; simplify; sometimes reposition competitors | Mental position / slogan-like strategic idea | **Argument + retrospective cases** | Weak causal evidence; can overreduce customer demand to communication |
| **Moore, Crossing the Chasm** | Discontinuous high-tech adoption follows different early versus mainstream dynamics | Adoption stage, beachhead segment, urgent problem, whole product, competition | Choose beachhead → whole product → define competition → position for pragmatists | Segment-specific high-tech market position | **Practitioner model + technology cases** | Mature, routine consumer categories; products with no adoption “chasm”; low-stakes repertoire buying |
| **Keller / classical STP** | Markets can be segmented and a brand can occupy a desirable place relative to competitors | Segments, target, frame of reference, points of parity/difference | Segment → target → frame → POP/POD | Brand positioning statement | **Academic synthesis** | Can imply more conscious evaluation and stable segments than some markets exhibit |
| **JTBD / Christensen–Moesta** | Demand is caused by progress in a circumstance; alternatives emerge from the job | Purchase histories, switching episodes, pushes/pulls/anxieties/habits | Reconstruct causality → find job → identify alternatives and forces | Demand model / job, not a complete position | **Theory + cases + practitioner research** | Does not itself select category, brand system or competitive claim |
| **Ulwick / ODI** | Jobs can be decomposed into outcomes whose importance and satisfaction can be measured | Job map, desired outcomes, quantitative importance/satisfaction ratings | Define outcomes → survey → find underserved outcomes → innovate/segment | Quantified opportunity areas | **Consulting methodology + published articles** | Requires disciplined outcome definition and more research infrastructure; evidence is partly consultancy-owned |
| **Osterwalder Value Proposition Design** | Value fit can be explored through jobs, pains and gains | Customer profile, jobs/pains/gains, proposed relievers/creators | Map profile → design proposition → test assumptions | Value-proposition canvas | **Practitioner framework** | Not a full competitive positioning system; teams can fill canvases speculatively |
| **Ehrenberg-Bass** | In many categories brand growth follows empirical regularities of penetration, availability and repertoire buying | Panel data, category-entry points, brand assets, availability | Build mental/physical availability and recognizable assets | Growth/brand strategy rather than narrow positioning statement | **Large empirical research program** | Less prescriptive for a zero-to-one technical product needing an explicit reason to switch |
| **Aaker brand relevance / subcategory** | Growth may come from changing the comparison so rivals become less relevant | Customer needs, innovations, “must-have” benefit, subcategory | Create/redefine subcategory → become exemplar → build barriers | Category/subcategory strategy | **Academic-practitioner synthesis based heavily on cases** | Causal evidence for “subcategory creation” is weaker than its strategic logic |
| **Play Bigger / category design** | Exceptional companies can intentionally create and dominate categories | Problem, category name, POV, ecosystem, mobilization | Define → develop → dominate | Category narrative and program | **Practitioner case base** | Strong survivor bias risk; its headline economic claims should not be treated as established science |

Dunford’s method is unusually explicit about its domain. Her 2026 revised edition says it codifies a process developed across hundreds of technology companies; that is substantial field exposure, but it remains a practitioner evidence base. citeturn817222search1turn817222search2

Ries and Trout’s importance is historical. Their book defines positioning as creating a position in the prospect’s mind and proceeds mainly through advertising and business cases. It is foundational vocabulary, not strong empirical validation. citeturn817222search5

Moore should be read as a **special-case model for discontinuous technology adoption**, not a general theory of all markets. Moore himself frames the book around disruptive innovations, technology-adoption cohorts, a beachhead and the “whole product.” citeturn817222search6

### B2B to B2C along the dimensions that actually matter

| Dimension | One extreme | Other extreme | Positioning implication |
|---|---|---|---|
| Purchase involvement | Routine, low attention | Deliberate, researched | Move from salience/recognition toward explicit comparative value |
| Price / consequences | Cheap, reversible | Expensive, risky | Proof, risk reduction and ROI become more important |
| Purchase frequency | Repeated weekly | Once every years | Memory availability matters more at high frequency; education/proof more at low frequency |
| Decision unit | One person | Buying group | Position must work for several jobs and objections |
| User = payer | Same person | Separate user/champion/budget holder | Multiple value stories are required |
| Category knowledge | Familiar | Novel/ambiguous | Novelty increases education burden |
| Alternative comparison | Little active comparison | Formal shortlist | Differentiated value becomes more operationally important |
| Switching cost | Near zero | Migration, training, political risk | Position must explain why switching is worth disruption |
| Product experience before payment | Immediate | Hard to inspect | Trial/product-led models become more viable as experience becomes cheap |
| Social visibility | Private | Public/reputational | Identity and social signaling matter more |
| Distribution constraint | Easy to obtain | Procurement/access friction | Physical/commercial availability matters differently |

**Established:** industrial buying is more likely to involve formal organizational constraints, multiple participants and competing organizational/personal goals. citeturn288248search11turn288248search3

**Established:** low-involvement repeat consumer choice frequently involves simple heuristics rather than elaborate brand comparison. citeturn288248search5

**Contested:** whether B2B fundamentally obeys different brand-growth laws. Ehrenberg-Bass research argues many duplication-of-purchase and mental-availability regularities extend into B2B categories, which is an important corrective to the view that B2B is always hyper-rational account-by-account persuasion. citeturn665498search1turn665498search2

**Prosumer and self-serve business software sit in the middle.** A $20/month design tool bought by one professional may behave much more like a considered consumer subscription than like enterprise procurement. The same product can later become genuinely organizational when security, finance, IT, procurement and cross-team standardization enter the decision. The positioning therefore may need to broaden as the buying unit changes rather than merely because the company has “moved upmarket.” This conclusion follows from organizational-buying evidence rather than from a special prosumer theory. citeturn288248search0turn288248search4

## Differentiation, distinctiveness, category and the offer

### What the differentiation dispute actually says

The strongest version of traditional positioning says the brand should own a meaningful difference that gives a target customer a reason to prefer it. Keller formalizes this as points of parity and points of difference within a competitive frame. Dunford operationalizes the same idea through differentiated value: capabilities matter only insofar as they produce value that the alternatives do not. citeturn805083search11turn817222search0

The Ehrenberg-Bass critique is narrower and more empirical than “differentiation is useless.” Romaniuk, Sharp and Ehrenberg examined perceived differentiation across 17 categories in the UK and Australia and found that most buyers of successful brands did **not** describe their brand as different or unique. They therefore argued that meaningful perceived differentiation is not necessary for purchase in the way orthodox marketing theory often assumes. citeturn884642view0

That evidence has boundaries. The authors explicitly note that their analysis was largely of successful, established brands. The paper also found exceptions involving obvious functional differences, price and location. It therefore does not establish that a technically novel product entering a market can ignore comparative value. citeturn884642view0

Separate Ehrenberg-Bass work on growing packaged-goods brands found growth occurring mainly through increased penetration and more light buyers rather than dramatic loyalty gains. That is strong evidence against building a mass-market growth strategy around deepening loyalty among a narrow “ideal” segment. citeturn884642view1

Ritson’s reconciliation is conceptually sensible: **distinctiveness and differentiation solve different problems**. Differentiation answers “why might I choose this?” Distinctiveness answers “can I recognize and retrieve this brand?” His position is commentary synthesizing competing traditions, not primary empirical evidence. citeturn665498search12

For a launch-stage product, the practical synthesis is:

**High-consideration / new / heterogeneous product:** first make sure a real customer has a reason to switch.

**Low-consideration / established / substitutable category:** do not assume buyers will learn your elegant point of difference; invest early in being recognizable and retrievable.

**Any market:** a meaningful difference that nobody remembers is commercially weak, while distinctiveness without enough value to generate initial adoption is insufficient for a new entrant.

The first two statements follow reasonably closely from the cited bodies of evidence; the final sentence is a synthesis.

### Existing category, subcategory or new category

An **existing category** gives you borrowed comprehension. The buyer already knows roughly what the product is, which budget it belongs to, which alternatives to retrieve and what questions to ask. Dunford treats market category as a deliberate choice precisely because category establishes assumptions about competitors, features and value. citeturn817222search0turn817222search2

A **subcategory** is useful when the existing category is mostly correct but one new characteristic changes what “good” means. Aaker’s “brand relevance” argument is that a sufficiently important must-have can redefine the competitive set so that some incumbents become less relevant. His evidence is heavily case-based, so the strategic idea is more established than the causal claim that subcategory creation is the “only” path to growth. citeturn805083search3

A **new category** is justified when every familiar category causes the buyer to misunderstand what the product does or compare it against the wrong alternatives. The cost is substantial: the company must teach both the problem and the solution frame before it can win the brand comparison. Slack’s pre-launch internal memo is a useful first-hand case: Stewart Butterfield explicitly wrote that Slack could not simply fight inside a clear incumbent market because it was trying to define a new one, which meant changing the market’s understanding as well as the product. **Single-company case.** citeturn411930search0

Play Bigger turns deliberate category creation into a full doctrine. Its framework is influential and derives from more than 100 consulting engagements, but its public evidence is practitioner case evidence and its large category-leader economic claims should not be treated as equivalent to randomized or broad panel research. citeturn805083search4turn805083search5

For an AI-era product, category choice should be made with two questions:

**Does the buyer already have a budget/mental bucket that correctly predicts what we replace?** If yes, use it.

**Is AI the value, or merely the mechanism?** If AI is simply how a known outcome is delivered, “AI-powered” is unlikely to remain a durable position as competitors copy the mechanism. First Round’s Arielle Jackson made exactly this practitioner argument in 2026 after working with hundreds of early-stage companies: AI features and AI-generated language are pulling many products toward the same claims and aesthetics. This is experienced practitioner commentary, not a controlled study. citeturn194110search6turn411930search2

### The offer: ask, give and risk

The offer is not merely a conversion tactic. It tells the buyer **how the vendor expects value to be experienced**.

A demo says: “value needs explanation or configuration.”

A free trial says: “you can evaluate this yourself within a bounded period.”

Freemium says: “some recurring value can be delivered indefinitely at low marginal cost, while higher usage or capability creates an upgrade boundary.”

A reverse trial says: “we want you to experience the premium state before deciding whether to keep it.”

A waitlist says: “access is constrained or deliberately staged.”

A guarantee says: “the seller will absorb some outcome risk.”

The causal evidence is strongest for narrow design questions rather than universal offer archetypes. A 2025 large-scale randomized SaaS field experiment involving 680,588 users compared three-day and seven-day free trials inside a freemium system. Longer trials increased trial adoption and delayed conversion but did not significantly improve immediate conversion; effects also varied with later product and promotional conditions. That means “longer trials convert better” is not a general law. citeturn232052search6

A separate *Management Science* study likewise uses large-scale field experimentation to study optimal free-trial duration, reinforcing the general conclusion that trial length should be treated as a testable economic design variable rather than received wisdom. citeturn232052search7

Ramanujam and Tacke’s *Monetizing Innovation* is valuable because it forces willingness-to-pay, packaging and monetization upstream into product design. The book is grounded primarily in Simon-Kucher consulting practice and cases rather than an independent experimental research program. citeturn232052search5

For **public versus hidden pricing**, the evidence is surprisingly thin once you exclude vendor anecdotes and conversion blogs. A 2026 descriptive study of 479 YC-backed B2B SaaS firms found roughly half of the sampled firms displayed a price and explicitly cautioned that its data establish **no causal effect on conversion or revenue**. It is useful as market description, not as proof that transparency wins. **Single independent descriptive dataset; not market-wide.** citeturn288248search10

The defensible decision rule is therefore economic rather than ideological:

**Show price early** when the product is standardized, buyers can self-qualify, the price is understandable without complex configuration and sales interaction adds little.

**Use sales-assisted pricing** when scope, risk, deployment or value varies enough that a public number would give a materially misleading estimate.

That recommendation is synthesis; no elite evidence supports the blanket claim that every SaaS company should expose or hide pricing.

## Turning the position into messages, testing it, and doing the minimum viable brand

### From positioning record to message hierarchy

A useful positioning record should contain enough information to generate many messages without itself being public copy:

```text
TARGET CUSTOMER
Who experiences the situation intensely enough to act?

TRIGGER / JOB
What progress or change causes them to enter the market?

COMPETITIVE ALTERNATIVES
What do they actually do today?
What would they do if we did not exist?

MARKET FRAME
What category or comparison set makes the product easiest to understand?

DISTINCT CAPABILITIES
What can we truthfully do that the relevant alternatives cannot?

DIFFERENTIATED / RELEVANT VALUE
What consequence do those capabilities create for this customer?

PROOF
What evidence makes each important value claim believable?

DECISION UNIT
User:
Champion:
Economic buyer:
Approver / blocker:

SWITCHING BARRIERS
Habit:
Anxiety:
Migration:
Budget:
Trust:

POSITIONING BET
What must be true about the market for this position to work?
What evidence would falsify it?
```

Dunford’s revised process provides the backbone—alternatives, capabilities, differentiated value, best-fit accounts and category—while the buying-unit and falsification sections are additions from organizational-buying and experimental thinking. citeturn817222search2turn288248search11

The messaging hierarchy then becomes:

```text
PRIMARY CLAIM
The single most important thing this buyer should believe.

SUPPORTING CLAIM A
What value follows?
    Proof:
    Objection answered:

SUPPORTING CLAIM B
What value follows?
    Proof:
    Objection answered:

SUPPORTING CLAIM C
What value follows?
    Proof:
    Objection answered:

CATEGORY / CONTEXT
What is this, in language the buyer already understands?

WHY NOW
Why is the old way newly inadequate or the new way newly possible?

OFFER
What can the buyer do next, for what commitment and risk?

AUDIENCE VARIANTS
User:
Champion:
Buyer:
Technical / compliance:
```

A good messaging document is therefore **not a bag of slogans**. It is a traceable argument: every claim should map back to a customer/job/alternative and every important claim should have proof or be clearly marked as an unvalidated hypothesis.

### Which message should lead

Schwartz’s *Breakthrough Advertising* was first published in 1966 and is fundamentally a direct-response practitioner work. Its durable contribution is the idea that the message must begin from the audience’s existing awareness rather than from what the seller wants to say. Its five awareness states should be treated as an experienced copywriter’s heuristic, not as a validated universal psychological scale. citeturn232052search0turn232052search2

Translated upstream into product messaging:

| Buyer state | Usually lead with |
|---|---|
| Does not recognize the problem | Situation, tension or new change |
| Knows the problem, not the solution class | Desired outcome / solution mechanism |
| Knows the category | Differentiated value |
| Knows your product | Proof, comparison, objection resolution |
| Already wants your product | Offer, risk reduction, urgency |

When the category itself is unfamiliar, **category or problem education must often precede unique value** because there is no meaningful comparison yet. When the buyer already has an active shortlist, repeating the category definition wastes scarce attention and differentiated value should move forward. This is a synthesis of Schwartz, Dunford and Moore rather than a separately proven law. citeturn817222search6turn817222search3

### Testing a position before building on it

Different tests answer different questions, and confusing them produces false confidence.

| Test | Can tell you | Cannot tell you |
|---|---|---|
| **Switch/customer interview** | Whether the situation, alternatives and decision criteria are real | Market size or causal conversion lift |
| **Message comprehension test** | Whether people understand category, value and intended meaning | Whether they will buy |
| **Preference/message test** | Which articulation is clearer or more persuasive in a controlled exposure | Long-run market behavior |
| **Smoke test / fake door** | Whether a proposition causes observable action under a specified context | Whether users retain or receive real value |
| **Sales conversation** | Objections, decision criteria, stakeholder politics, willingness to advance | Mass-market salience |
| **Pilot / trial** | Activation, experienced value, implementation friction | Whether brand awareness can scale |
| **Pricing/WTP interview** | Price sensitivity, value language, rough boundaries | Exact realized demand curve |
| **Paid commitment / preorder** | Stronger revealed intent than survey answers | Repeat usage and retention |

The general principle is **behavior outranks praise**. Fitzpatrick’s interview discipline is useful for avoiding friendly false positives; Strategyzer explicitly argues for testing whether jobs, pains and gains matter before treating a proposed value proposition as validated. citeturn764682search9turn805083search7

Qualitative interviews should be used to discover causal hypotheses, not to calculate a conversion percentage. Smoke tests can measure a behavioral response to a proposition, but they still confound positioning with traffic source, credibility, offer and execution. Sales conversations can reveal highly valuable friction in considered B2B purchases but overrepresent buyers who accept a sales interaction.

### Brand: the minimum required now

A launch-stage team needs enough brand to create **consistent memory**, not a complete “brand universe.”

Minimum:

- a name that can be recognized, pronounced and distinguished;
- a stable category description;
- a small number of repeatable verbal and visual cues;
- a consistent voice;
- rules preventing the team from changing these cues every week.

Romaniuk’s work treats distinctive assets as brand identifiers whose usefulness depends on both **fame**—how many people link the asset to the brand—and **uniqueness**—whether the asset points primarily to that brand. A new company normally has neither, so its initial task is consistency and accumulation, not discovering a mythical color or shape that intrinsically “means” the right thing. citeturn665498search5turn665498search7turn884642view0

What can wait: elaborate archetype exercises, a large palette of campaign-specific identities, exhaustive personality taxonomies and costly asset systems whose use case is not yet clear. That is a recommendation, not a controlled research result.

### Common positioning failures and their symptoms

**Wrong alternatives.** The team says “we compete with X,” but buyers compare the product to spreadsheets, a junior employee, doing nothing or a different category. Symptom: prospects understand every feature but still ask why they need it.

**Feature masquerading as value.** The page and sales pitch list capabilities that do not connect to an important consequence. Symptom: buyers say “interesting” but do not move.

**Target defined descriptively instead of causally.** “SMBs with 10–100 employees” may group companies with entirely different buying situations. Symptom: one message seems to work brilliantly for a minority and poorly for otherwise similar accounts.

**Category error.** The frame creates the wrong expectations. Symptom: repeated objections concern missing capabilities that are only mandatory because the chosen category implies them.

**Position too broad.** Every plausible customer and benefit is included. Symptom: the page becomes an unordered list, salespeople invent their own stories and sign-ups vary wildly in fit.

**Position too clever.** The new category or language requires explanation before the buyer can place the product. Symptom: people repeat the tagline but cannot say what the product is.

**No proof architecture.** The differentiated value may be correct but unsupported. Symptom: comprehension is high while belief is low.

**Brand inconsistency mistaken for positioning weakness.** The value story is understood but the product is not remembered or correctly attributed. That is more likely a distinctiveness problem than a positioning problem.

A practical diagnostic is:

```text
Do target customers understand what it is?
    NO → category / messaging / copy problem

Do they understand it but not care?
    YES → customer / job / value / positioning problem

Do they care but not believe?
    YES → proof / trust problem

Do they believe but not act?
    YES → offer / friction / urgency / switching-cost problem

Do they buy but the wrong people buy?
    YES → targeting / positioning / acquisition-context problem

Do the right buyers buy but nobody remembers you later?
    YES → brand distinctiveness / mental availability problem
```

These are diagnostic heuristics, not mutually exclusive causal tests.

## What changed by 2026, and the operating process for a small team

### AI products, AI-mediated buying and AI-generated positioning

Three changes have measurable support.

**Software production has become cheaper and more substitutable at the feature level.** McKinsey’s 2026 survey reports that 32% of responding organizations had decided against buying at least one software product or feature because they could build it internally using agentic coding tools. Deloitte’s 2026 software outlook similarly describes cheaper/faster development and intensifying competition from AI-native entrants. The McKinsey figure is survey evidence; claims about the eventual death of software categories are interpretation. citeturn194110search10turn194110search9

**AI systems increasingly participate in product discovery.** NielsenIQ reported in September 2026 that 51% of surveyed U.S. consumers had used at least one AI-powered shopping tool in the prior month, with AI product recommendations the largest single use case. Gartner’s January 2026 U.S. survey found consumers substantially more willing to let AI narrow choices than to authorize AI to make the final purchase. citeturn488811search0turn488811search1

The B2B evidence points in the same direction but is less mature. A 2026 Wynter survey of 200 recent B2B AI-assisted vendor researchers found that 62% began with a category question naming no vendor, 67% said AI added a vendor they had not considered, and 72% visited vendor sites after the AI conversation. Wynter explicitly notes that its panel overrepresents technical and heavy-AI users, so these figures must not be generalized as market-wide adoption rates. **Vendor-panel primary research; limited external validity.** citeturn488811search5

G2’s 2026 buyer study similarly reports extensive AI recommendation use among more than 1,000 software buyers, but G2 is itself a software marketplace and the research should be read with that incentive structure in mind. **Vendor data.** citeturn488811search7

**Generative AI can increase sameness.** A 2026 EMAC paper exploited Italy’s temporary ChatGPT ban as a natural experiment and found lower lexical, syntactic and stylistic similarity in restaurant digital-marketing content during the ban, with lower similarity associated with higher engagement. That is unusually useful causal evidence for content homogenization, but it is one industry and one natural experiment—not proof that every AI-written positioning exercise converges. citeturn194110search3

A 2026 systematic review/meta-analysis of human–AI co-creation research likewise reports conditional homogenization effects, especially in structured ideation; it explicitly argues that convergence is not inevitable and depends on task and interaction design. citeturn194110search0

Academic research on LLM recommendation systems also shows that generated rankings can encode systematic biases; a 2026 FAccT study found geographic brand-origin biases varying by model and user-location context. citeturn488811search8

What is **not** yet established:

“LLMs have replaced search” — too broad.

“AI assistants will choose the winning brands” — premature.

“Feature differentiation is now impossible” — false as a general statement.

“GEO is the new SEO” — industry commentary, not a settled empirical conclusion.

“AI should write your positioning” — unsupported; the evidence favors AI as research and variation support, with human strategic judgment retained.

### A small-team process

| Step | Questions | Artifact | Human must decide | AI agent can do |
|---|---|---|---|---|
| **Frame the uncertainty** | What do we think is true about customer, job, alternative and category? | Hypothesis sheet | Which assumptions would kill the idea if false | Turn assumptions into research questions |
| **Build evidence corpus** | Who recently experienced the situation? | Interview/review corpus | Who counts as relevant evidence | Recruit-list research, transcript cleanup, source collection |
| **Interview switching episodes** | What changed? What did they do before? What else did they consider? | Episode timelines | Probe meaning and contradictions | Transcribe, extract events/alternatives |
| **Synthesize demand** | Which triggers, jobs, anxieties and alternatives repeat? | Demand map | Which patterns are strategically meaningful | Cluster language and code repeated themes |
| **Choose target** | For whom is the problem urgent and solvable? | Best-fit segment definition | Deliberate exclusion | Size candidate pools from available data |
| **Map alternatives** | What would this segment do without us? | Alternative map | Which alternatives define the real battle | Mine reviews/forums/competitor transcripts |
| **Map value** | What capabilities change an important outcome versus those alternatives? | Capability → value table | Which difference is worth betting on | Generate candidate mappings; challenge missing links |
| **Choose category** | Existing category, subcategory or new frame? | Category decision | Education cost versus comparison benefit | Catalogue common category language |
| **Design offer** | What commitment is appropriate before value is experienced? | Offer hypothesis | Risk allocation, pricing architecture | Compare scenarios and synthesize test evidence |
| **Write positioning record** | Can the strategy be stated without slogans? | Positioning record | Final trade-offs | Generate variants and inconsistency checks |
| **Build hierarchy** | What must be believed first, next and why? | Messaging hierarchy | Priority and proof threshold | Draft claims from validated evidence |
| **Test** | Understand? Care? Believe? Act? | Evidence log | What would cause revision | Analyze transcripts and quantitative test output |
| **Set minimum brand** | What assets will remain stable enough to accumulate memory? | Brand kernel | Name, voice, repeatable cues | Consistency checking |
| **Reassess** | Have alternatives, category or buyer changed? | Positioning version history | When the market changed enough to reposition | Monitor competitor/category language |

The most important discipline is to prevent the AI from “solving” an unresolved strategic choice by averaging the market. If five competitors say “AI platform that saves time,” a language model will find it easy to generate a polished sixth version. The team’s job is to decide what it is willing to claim, prove and exclude.

### Templates

#### Interview guide

```text
SCREEN
Tell me about the last time you [experienced the target situation].
When was that?

TIMELINE
What was happening before you thought about changing anything?
What was the first moment you thought, “I need to do something”?
What happened next?
When did you start actively looking?

OLD WAY
How were you handling this before?
What was good enough about that?
What became unacceptable?

ALTERNATIVES
What did you consider doing?
Which products, people, processes or workarounds?
Did “do nothing” remain an option?
If your chosen option disappeared, what would you have done?

DECISION
What mattered most when comparing the options?
What did you need to believe?
What worried you?
Who else was involved?
What did each person care about?

PURCHASE / SWITCH
What finally tipped the decision?
What almost stopped it?
What did switching cost—in money, effort, risk or politics?

AFTER
What happened the first time you used it?
What result made you think the decision was right or wrong?
What do you still wish were different?

LANGUAGE
How would you explain the problem to a colleague/friend?
How would you explain the solution without using the vendor's words?
```

This guide combines the past-behavior discipline of *The Mom Test* with the switching timeline used in Moesta-style JTBD interviews. citeturn764682search6turn764682search10

#### Positioning record

```text
Best-fit customer:
Trigger / circumstance:
Job / progress sought:

Current way of solving it:
Alternative 1:
Alternative 2:
Non-consumption / do-nothing alternative:

Our distinctive capabilities:
1.
2.
3.

Value produced:
1.
2.
3.

Why that value matters especially to this customer:

Chosen category / frame:
Why this frame:
What expectations it creates:
What expectations we must explicitly reject:

Points of parity:
Points of difference:
Proof for each difference:

User:
Champion:
Economic buyer:
Blocker:

Main switching anxieties:
Main habit / inertia:
Main implementation risk:

Positioning bet:
Evidence supporting it:
Evidence against it:
What would cause us to change it:
```

#### Messaging hierarchy

```text
AUDIENCE STATE
Problem awareness:
Category awareness:
Product awareness:
Purchase involvement:

LEAD CLAIM
The single belief we want to establish:

SUPPORT 1
Claim:
Proof:
Objection answered:

SUPPORT 2
Claim:
Proof:
Objection answered:

SUPPORT 3
Claim:
Proof:
Objection answered:

CATEGORY / CONTEXT LINE
What is this?

WHY NOW
What has changed?

ALTERNATIVE CONTRAST
Compared with what?
What becomes possible / easier / safer?

OFFER
What is being given?
What is being asked?
What risk does the buyer retain?

ROLE VARIANTS
User:
Champion:
Economic buyer:
Technical / compliance:

DO NOT CLAIM
Claims we cannot yet prove:
Claims that attract the wrong customer:
Category language that creates wrong expectations:
```

## Reading list, what to keep, what to drop, and what remains contested

### Ranked reading list

| Rank | Source | Keep? | What it adds | Evidence base |
|---|---|---|---|---|
| **1** | April Dunford, *Obviously Awesome*, revised edition | **Core** | Best executable bridge from alternatives to differentiated value, target and category | Hundreds of B2B-tech client engagements; practitioner evidence citeturn817222search1turn817222search2 |
| **2** | Christensen et al., *Competing Against Luck* + Bob Moesta switch-interview material | **Core** | Demand causality, true alternatives, switching forces | Management theory, cases and extensive practitioner work citeturn764682search1turn764682search6 |
| **3** | Byron Sharp / Ehrenberg-Bass, *How Brands Grow* + core papers | **Core, especially for B2C/scale** | Corrective to segmentation/loyalty/differentiation assumptions; penetration and availability | Decades of empirical panel/category research citeturn665498search0turn884642view1 |
| **4** | Jenni Romaniuk, *Building Distinctive Brand Assets* | **Core** | What brand recognition actually requires; fame and uniqueness of assets | Academic empirical program + application citeturn665498search5turn665498search7 |
| **5** | Kevin Lane Keller, *Strategic Brand Management* positioning chapters | **Add** | Clean academic formulation of target, frame of reference, points of parity/difference | Academic synthesis citeturn805083search11 |
| **6** | Dunford, *Sales Pitch* | **Core for considered B2B** | Translation from position to comparative sales story | 15 years / 200+ client engagements; practitioner evidence citeturn817222search3 |
| **7** | Webster & Wind on organizational buying | **Add** | Explains why multiple stakeholders and organizational constraints change B2B positioning | Foundational peer-reviewed organizational-buying research citeturn288248search0turn288248search11 |
| **8** | Geoffrey Moore, *Crossing the Chasm* | **Keep, narrowly** | Beachhead, adoption stage, whole product and high-tech category framing | Practitioner model and technology cases citeturn817222search6 |
| **9** | Rob Fitzpatrick, *The Mom Test* | **Keep as technique** | Excellent interview hygiene and avoidance of hypothetical praise | Founder/practitioner method, explicitly non-academic citeturn764682search10 |
| **10** | Madhavan Ramanujam & Georg Tacke, *Monetizing Innovation* | **Keep** | Forces price/WTP and packaging into product strategy early | Large consulting body of work and cases citeturn232052search5 |
| **11** | Tony Ulwick, ODI / *What Customers Want* / JTBD work | **Keep selectively** | Rigorous desired-outcome specification and quantitative opportunity scoring | Consulting-developed method plus HBR/MIT publications; much validation remains consultancy-linked citeturn764682search7 |
| **12** | Alexander Osterwalder et al., *Value Proposition Design* | **Add as worksheet, not theory of positioning** | Useful jobs/pains/gains structure and explicit hypothesis testing | Practitioner framework and cases citeturn805083search7turn805083search9 |
| **13** | Al Ries & Jack Trout, *Positioning* | **Keep historically; do not use as operating manual** | Origin and clarity of the “position in the mind” tradition | Argument and retrospective case histories citeturn817222search5 |
| **14** | Eugene Schwartz, *Breakthrough Advertising* | **Keep only for awareness/message sequencing** | Powerful awareness heuristic | Direct-response practitioner experience, not general empirical theory citeturn232052search0 |
| **15** | David Aaker, *Brand Relevance* / subcategory work | **Add selectively** | Strong lens for when category/subcategory choice changes the competitive game | Academic-practitioner synthesis, heavily case-based citeturn805083search3 |
| **16** | Les Binet & Peter Field, *The Long and the Short of It* | **Drop from the core for this project** | Valuable advertising-effectiveness work, but its main question is long/short-term media and campaign effects, which your scope explicitly excludes | IPA effectiveness case databank citeturn665498search9turn665498search10 |
| **17** | Mark Ritson on distinctiveness vs differentiation | **Keep as commentary only** | Clear reconciliation of the debate | Expert interpretation, not primary evidence citeturn665498search12 |
| **18** | Generic “product-led growth literature” | **Drop as a canon category** | Too heterogeneous and too dominated by vendors/investors to function as one evidentiary source | Replace with specific field experiments on trials plus identified practitioner cases citeturn232052search6turn232052search7 |
| **19** | *Play Bigger* | **Optional, not core** | Useful vocabulary and method when genuine category creation is necessary | Consultancy cases; high survivor-bias risk citeturn805083search4turn805083search5 |

The most consequential changes to the starting canon are therefore: **add Keller, Webster/Wind, rigorous qualitative-saturation research and Aaker; move Ritson to commentary rather than evidence; narrow Moore; demote Ries/Trout from operational playbook to intellectual foundation; drop Binet/Field from this specific project because long-term advertising is explicitly out of scope; and replace “PLG literature” with named experiments and clearly labeled practitioner evidence.**

### What is still contested

**Whether meaningful differentiation is necessary for growth.** Ehrenberg-Bass shows that mature successful brands often have low explicit perceived differentiation and grow primarily through penetration; classical positioning and innovation traditions still provide a compelling account of why a new or high-consideration product may need a concrete reason to switch. The evidence applies to different market conditions, so neither side has earned a universal claim. citeturn884642view0turn805083search11

**Whether segmentation should be narrow or broad.** JTBD, Dunford and early-stage sales logic reward a tight best-fit target; Ehrenberg-Bass growth evidence warns that established brands grow by reaching broadly across category buyers rather than concentrating on a tiny loyal segment. The likely resolution is stage- and market-dependent, but that is a synthesis rather than a settled law. citeturn817222search2turn884642view1

**Whether categories are discovered or created.** Dunford treats category primarily as context chosen to make value obvious; Play Bigger treats deliberate category creation as a strategic discipline; Aaker argues that innovations can create subcategories with must-have attributes. There is no comparably strong causal evidence establishing when deliberate category invention outperforms entering an existing category. citeturn817222search0turn805083search3turn805083search5

**Whether JTBD is predictive theory or an unusually good interview lens.** Christensen presents jobs theory as causal and potentially predictive; much of the public evidence remains case-based rather than large-sample experimental validation. Moesta’s switch-interview technique is valuable even if one takes a more modest view of the theory. citeturn764682search1turn411930search7

**How much brand a startup needs before product-market fit.** Brand-science evidence strongly supports consistency and distinctiveness for memory, but little research tells a five-person pre-PMF startup exactly how much investment is optimal. Recommendations here necessarily combine evidence about memory with startup economics. citeturn665498search7turn884642view0

**Which free-access model is best.** Field experiments show that trial design has causal effects, but those effects vary with product, trial length, promotion, user context and downstream monetization. No general “freemium beats trial” or “reverse trial beats freemium” law is established. citeturn232052search6turn232052search7

**Whether AI-mediated recommendation will make positioning more or less important.** The 2026 evidence establishes that AI systems are increasingly used to research products and construct consideration sets, and that LLM rankings can be biased. It does not yet establish the long-run equilibrium: AI may reward clearly structured, differentiated claims, or it may compress competitors into generic summaries and increase the value of distinctive brand memory—or both. citeturn488811search0turn488811search5turn488811search8

**Whether AI inherently homogenizes marketing and product thinking.** There is now empirical evidence of homogenization in some content and ideation settings, but the best 2026 synthesis describes the effect as conditional on interaction design rather than inevitable. citeturn194110search3turn194110search0

The most defensible overall operating model for a small team is therefore not “pick a positioning framework.” It is: **discover the causal buying situation; identify the alternatives that actually compete for the same progress; choose the customer for whom your capabilities create the largest relevant difference; select the least expensive category frame that makes that difference intelligible; choose an offer that lets the buyer verify value at an appropriate level of risk; translate the position into a hierarchy of claims and proof; and then build enough distinctive brand memory that the product can be retrieved later.** Dunford is the best practical center of gravity for the considered-purchase part of that system, but the Ehrenberg-Bass evidence marks the boundary where a B2B-style “reason to choose us over them” model stops being a sufficient theory of how markets behave. citeturn817222search2turn884642view0turn884642view1