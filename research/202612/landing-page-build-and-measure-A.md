# Building, Launching and Measuring a Landing Page in 2026

## Short answer

**Established:** for a technical team of one to five people, the default should be a page in the existing product/web codebase when that codebase can render a fast, indexable page; otherwise use a small static/SSR site, not a second platform by default. Modern frameworks already cover static export, metadata, robots files, sitemaps and Open Graph without requiring a marketing-specific stack. citeturn510544search2turn510544search5turn510544search10  
**Opinion:** choose a visual builder instead when a non-developer will publish changes frequently enough that developer-mediated edits are the real bottleneck; accept that portability differs materially between platforms. Webflow exports only part of its stack, Figma Sites currently does not export site code, and Framer's own September 2026 help pages contradict each other about exportability. citeturn767244search0turn767244search2turn887490view0turn887490view1  
**Day one:** you need a durable domain, HTTPS, a reliable conversion endpoint, basic analytics, privacy/accessibility treatment, crawl/index controls, metadata and share previews; CRM, CMS, scheduling and payments are needed only when the conversion workflow actually requires them. citeturn419500search2turn510544search2turn846315search4  
**Established:** target good real-user Core Web Vitals—LCP ≤2.5 s, INP <200 ms and CLS <0.1—rather than a perfect Lighthouse score; Google uses Core Web Vitals in ranking systems but explicitly says they are not a single decisive ranking signal. citeturn419500search6turn419500search7  
**Established:** conventional technical SEO remains the foundation for both classic Google Search and Google's generative Search; Google's December 2026 guidance explicitly rejects special “GEO hacks” such as unnecessary `llms.txt` files or artificial content chunking. citeturn419500search0turn419500search1  
**Emerging:** AI discovery has crawler- and platform-specific controls: OpenAI uses OAI-SearchBot for ChatGPT search, while Bing now reports AI citations and grounding queries; treat these as evolving distribution channels, not as a separate mature science of “AI SEO.” citeturn419500search4turn419500search5  
**Measurement default:** define one primary conversion as a successful business event—not a button click—and retain the landing acquisition data on the lead, account or order so page traffic can later be connected to activation and revenue.  
**Benchmarks are weak priors:** the best large public landing-page dataset located is Unbounce's vendor-owned 2024 sample of 41,000+ pages, 464M visitors and 57M conversions; its overall median is 6.6%, but “conversion” is page-defined and therefore not standardized across businesses. citeturn932691search0turn932691search1turn932691search5  
**Experimentation:** do not A/B test merely because a tool makes it easy. Pre-specify the metric, minimum detectable effect and stopping rule, test randomization integrity, and use valid sequential inference if you intend to inspect results continuously. citeturn477249search0turn477249search1turn477249search5  
**Privacy/legal:** build to the strictest regimes you actually serve, not to a universal “cookie banner” recipe: EU/EEA, UK, California, Canada/Québec, accessibility and advertising rules differ substantially, and several material rules changed during 2025–2026. citeturn415755search0turn194843search0turn846315search0turn846315search8turn551291search6

## Technology and supporting architecture

### The technology decision

The most useful decision variable is not “which builder is best?” It is **who owns the page after launch**. A developer-owned page benefits from the same repository, review process, observability and deployment system as the product. A marketer- or designer-owned page benefits from independent publishing even if that introduces another runtime, permissions model and vendor dependency. That trade-off is more durable than feature-by-feature comparisons because builders change rapidly. Current 2026 documentation illustrates how different the portability models remain: Webflow can export HTML/CSS/JS/assets but not its CMS, ecommerce, user accounts, search or native form-processing functionality; Figma Sites says external code export is not currently possible. citeturn767244search0turn767244search2

| Option | Best fit | Speed to first launch | Ongoing editing | Control / lock-in | Recommendation for 1–5 people |
|---|---|---:|---|---|---|
| **Page inside the product/site codebase** | Product engineers own changes; same brand/runtime/domain | Fast if the stack already exists | Developer-mediated unless a CMS is added | Highest control; lowest incremental platform lock-in | **Default when practical.** Reuse deployment, components, analytics IDs, authentication/context and monitoring. |
| **Small hand-coded static/SSR site** | No suitable existing web codebase; engineers own it | Fast | Git/PR by default; optional headless CMS later | High control and portable hosting | **Second default.** Astro is static by default; Next.js supports static export and conventional SEO metadata files. citeturn510544search5turn510544search24 |
| **Visual site builder** | Designer/marketer must publish without engineering | Very fast | Strong non-dev autonomy | Medium to high lock-in, depending on feature usage | Good when publishing autonomy saves more time than another platform costs. Webflow has partial export; hosted features do not travel with it. citeturn767244search0 |
| **Design-to-site platform** | Design team wants to publish directly from the design environment | Very fast | Designer-friendly | Usually platform-centric | Figma Sites is open beta and supports public publishing/custom domains, but currently says site code cannot be exported for external publishing. citeturn767244search2 |
| **AI page/code generator** | Fast scaffolding from an existing design; engineers will review output | Potentially fastest | Depends on generated-code workflow | Low lock-in if Git becomes source of truth; higher if runtime stays proprietary | Use as an **accelerator, not an architecture decision**. v0 can work against Git and PRs; Figma Make can export code or push to GitHub. citeturn912463search0turn912463search2turn510544search0turn510544search1 |

The important distinction inside the AI category is whether generated code becomes normal source-controlled software. Vercel's current v0 documentation says a connected GitHub repository becomes the source of truth and that changes go through branches and pull requests; Figma Make can export a ZIP and can push code to GitHub, although changes made outside Figma do not automatically flow back into Make. These are vendor-described capabilities, not independent quality evidence; neither establishes that generated code is performant, accessible, secure or maintainable without review. citeturn912463search2turn510544search0turn510544search1

A notable 2026 tooling warning is that **Framer's own help center contains a direct contradiction dated September 15, 2026**. One article says Framer does not offer HTML export and cannot be self-hosted; another says every site can be downloaded and hosted anywhere. A procurement decision that depends on portability should therefore be verified inside the actual account/contract rather than inferred from current public documentation. citeturn887490view0turn887490view1

### What belongs in the initial stack

A landing page does not need a miniature enterprise marketing platform. The smallest reliable system is a custom domain over HTTPS, the page itself, one working conversion path, a place for the resulting record to land, measurement, and the required privacy/accessibility controls. Search engines additionally need crawlable/indexable delivery and appropriate metadata; share previews should be deliberately configured rather than left to social-crawler heuristics. Next.js, for example, has first-class metadata, Open Graph image, robots and sitemap conventions, but equivalent primitives can be implemented in any stack. citeturn419500search2turn510544search2turn510544search3turn510544search10

| Supporting piece | Day one? | Use it when | Avoid initially when |
|---|---|---|---|
| **Custom domain + TLS** | Yes | Always for a production page | Never omit for a serious launch |
| **Form endpoint / lead persistence** | Yes for lead-gen | The page collects data | The primary action is checkout, install or outbound navigation instead |
| **CRM** | Conditional | Sales must route, qualify, assign or report leads immediately | A small team can reliably handle submissions in its existing database/helpdesk/form backend |
| **Scheduling** | Conditional | A confirmed booking *is* the conversion | A form-based lead is enough; adding a calendar only creates another funnel stage |
| **Payments** | Conditional | Purchase is the intended conversion | Sales-assisted or lead-gen funnels |
| **CMS** | Usually no for developer-owned single pages | Non-developers need frequent publishing autonomy or many pages/locales | Changes are occasional and PRs are cheap |
| **Share-preview metadata** | Yes | Any link may be shared in chat/social systems | Almost never worth omitting |
| **Email-marketing integration** | Conditional | The user explicitly opts into marketing or the workflow legally permits follow-up | Capturing an email solely for the requested transaction does not by itself justify a marketing stack |

For forms, the event that matters is **successful acceptance by the system of record**, not the user's click on “Submit.” That distinction prevents validation errors, network failures and rejected spam from inflating conversion. If a sales call is the intended outcome, use the scheduler's confirmed-booking event; if payment is the outcome, use a payment-provider/server-confirmed success. This is a measurement design recommendation rather than a regulatory requirement.

## Performance and being found

### Performance: optimize user-visible bottlenecks, not scores

Google's current good thresholds are LCP within 2.5 seconds, INP below 200 ms and CLS below 0.1, assessed from real-user experience; Google recommends these for users and confirms Core Web Vitals are among the signals used by its ranking systems, while explicitly warning that perfect scores do not guarantee rankings. citeturn419500search6turn419500search7

There is causal evidence that latency changes user behavior, although much of the strongest published evidence comes from large products rather than landing pages. Google's controlled search experiments found that injecting 100–400 ms of additional delay reduced searches per user by roughly 0.2%–0.6%, with effects worsening over repeated exposure. This supports treating latency as a real product variable, but it should **not** be converted into a universal claim that “100 ms equals X% landing-page conversion.” That evidence does not establish such a transfer function. citeturn477249search6

For a finished-design landing page, the usual avoidable causes are straightforward: oversized or late-discovered hero media, unnecessary client-side JavaScript, third-party tags, webfonts, widgets that delay rendering, unsized media or embeds that shift layout, and long main-thread work that degrades interaction responsiveness. The architectural implication is to ship as much static/server-rendered HTML as possible, load the critical visual early, reserve dimensions for media, and make every third-party script earn its cost. Google's page-experience guidance also emphasizes mobile usability, HTTPS and avoiding intrusive interstitials. citeturn419500search6turn419500search7

**Opinion:** use the Core Web Vitals “good” boundaries as launch budgets, then stop optimizing when performance is no longer among the important business or usability constraints. Chasing a synthetic 100/100 score while the form fails, attribution is broken or the page has no qualified traffic is a poor allocation of a small team's time. Google's own guidance cautions against optimizing a perfect score purely for SEO. citeturn419500search7

### Search, AI assistants and link previews

For classic search, the **established** requirements remain boring: the page must be accessible to the crawler, return an appropriate successful response, be indexable, expose important content in crawlable form, have descriptive page metadata and links, and use canonical/sitemap controls where relevant. Meeting those conditions makes a page eligible; it does not guarantee crawling, indexing or ranking. citeturn419500search2

For Google's AI Overviews and AI Mode, the most important December 2026 finding is that Google says normal Search foundations still apply. Google's updated AI optimization guide says the systems retrieve from the Search index and explicitly recommends prioritizing ordinary SEO over “AEO/GEO hacks”; it says unnecessary AI text files such as `llms.txt`, artificial chunking and manufactured mentions are not required for Google generative Search. That is unusually strong evidence against buying a separate “AI SEO” implementation merely to make a landing page eligible in Google. citeturn419500search0turn419500search1turn419500search3

For ChatGPT search, OpenAI documents a distinct control: **OAI-SearchBot** is the crawler used to surface sites in ChatGPT search. It can be allowed independently of GPTBot, which is associated with model-training crawl. OpenAI also says ChatGPT-User is user-triggered and is not the control for automatic Search inclusion. This is **established for OpenAI's current system, but operationally emerging** because crawler behavior and assistant products continue to change. citeturn419500search4

Bing is likewise making AI discovery observable rather than prescribing a new markup dialect. Bing Webmaster Tools' 2026 AI Performance report reports pages cited, total citations and grounding queries for Microsoft Copilot, Bing AI summaries and selected partner experiences; Microsoft's documentation explicitly cautions that citation counts are not a measure of ranking, authority or importance. citeturn419500search5

The practical 2026 discoverability stack is therefore:

| Status | Implement |
|---|---|
| **Established** | Crawlable HTML; correct status codes; indexability; canonical URL where needed; title and meta description; sitemap where useful; descriptive internal links; mobile usability; structured data only when it truthfully matches supported content; Open Graph/social metadata. citeturn419500search2turn510544search2turn510544search10 |
| **Emerging** | Explicitly decide whether OAI-SearchBot is allowed; monitor Bing AI citation reporting; monitor Google Search Console's generative-AI controls/reporting as they evolve. citeturn419500search1turn419500search4turn419500search5 |
| **Speculative / unsupported as a general requirement** | `llms.txt`, AI-only schema, mechanically breaking text into tiny “answer chunks,” or buying mentions solely to influence generative engines. Google explicitly advises against this class of tactic for its generative Search. citeturn419500search1 |

## Measurement, privacy and benchmarks

### Define the funnel before installing analytics

The primary conversion should represent the **first reliably observed business outcome the page is responsible for**. A form page might use `lead_created`; a self-serve signup page might use `account_created` or, preferably when immediate, `account_activated`; a scheduling page should use `meeting_booked`; a direct-purchase page should use `payment_succeeded`. A CTA click is an acceptable primary only when the actual outcome occurs in a destination you cannot observe. This definition should be frozen before comparing variants.

A compact event model is enough for a small team:

| Layer | Events / fields | Purpose |
|---|---|---|
| **Primary** | `lead_created`, `meeting_booked`, `account_activated`, or `payment_succeeded` | The page's decision metric |
| **Diagnostic** | CTA click, form start, validation failure, field-level error count, form success, scheduler open, checkout open, scroll milestones | Locates friction; not a substitute for the primary |
| **Acquisition** | landing URL, referrer, source/medium/campaign IDs, device category, timestamp | Separates page performance from traffic mix |
| **Quality** | qualified lead, activated account, attended meeting, retained user | Detects “cheap” conversions |
| **Economic** | first payment, recognized revenue or gross margin, refund/cancellation | Connects page optimization to business value |
| **Reliability** | backend form error rate, scheduler/payment failure, CWV, browser/device | Detects technical failure before interpreting behavior |

The highest-leverage implementation choice is to copy the relevant landing-touch acquisition fields into the lead/user/order record at creation time and preserve an immutable internal ID linking analytics to the system of record. That makes it possible to ask not just “which source converted?” but “which landing-page cohort activated or paid?” Avoid using raw email addresses or other direct identifiers as analytics event keys or URL parameters; legal and vendor-specific handling requirements still apply. citeturn415755search0turn846315search8

Scroll depth, time on page and raw CTA clicks are **diagnostic measures**, not evidence that a page succeeded. The recommended hierarchy is primary business conversion first, quality/downstream outcome second, then micro-events to explain where people dropped. This also protects against optimizing a page into generating more low-quality leads.

### Benchmarks: useful only with explicit caveats

The strongest broadly accessible landing-page benchmark located for this research is **vendor observational data**, not a controlled or independently audited industry standard. Unbounce's 2024 report says it analyzed data from July 23, 2023 through July 23, 2024: more than 464 million unique visitors, 57 million conversions and 41,000 landing pages. Its methodology uses a mix of medians and averages, and the conversion action differs across pages. The report therefore has high volume but weak semantic standardization; use it as a prior, not a target. citeturn932691search0turn932691search1

| Page / traffic cohort | Benchmark | Conversion definition | Source, sample, date | Interpretation |
|---|---:|---|---|---|
| **All landing pages, all industries** | **6.6% median** | Whatever page owner configured as a conversion | Unbounce, >41K pages, 464M+ unique visitors, 57M+ conversions; Jul 23 2023–Jul 23 2024 | Vendor observational baseline; heterogeneous actions and traffic. citeturn932691search0turn932691search1turn932691search5 |
| **SaaS landing pages, all traffic** | **3.8% median** | Heterogeneous SaaS actions including demo, trial, gated-resource and webinar conversions | Same 2024 Unbounce dataset; SaaS subset size not separately disclosed on the cited page | Better comparator for SaaS, but still mixes funnel stages. citeturn932691search2 |
| **SaaS — email traffic** | **16.9% median** | Same heterogeneous page-level definition | 2024 Unbounce SaaS subset; precise subgroup N not disclosed | Warm/mid-funnel traffic; should not be compared directly with cold acquisition. citeturn932691search2 |
| **SaaS — paid search** | **4.1% median** | Same heterogeneous definition | 2024 Unbounce SaaS subset; subgroup N not disclosed | A more relevant external prior for acquisition landing pages than the 6.6% overall figure. citeturn932691search2 |
| **SaaS — paid social** | **2.9% median** | Same heterogeneous definition | 2024 Unbounce SaaS subset; subgroup N not disclosed | Illustrates traffic-source dependence. citeturn932691search2 |
| **SaaS — display** | **0.3% median** | Same heterogeneous definition | 2024 Unbounce SaaS subset; subgroup N not disclosed | Very different intent mix; not evidence that a page itself is poor. citeturn932691search2 |
| **Professional services — email** | **13.9% median** | Page-defined conversion | 2024 Unbounce professional-services subset; subgroup N not disclosed | Again reflects warmer traffic as well as page performance. citeturn932691search3 |
| **Professional services — paid search** | **7.8% median** | Page-defined conversion | Same 2024 subset | Useful directional comparator only. citeturn932691search3 |
| **Professional services — paid social** | **4.4% median** | Page-defined conversion | Same 2024 subset | Demonstrates why “industry average CVR” without source mix is not meaningful. citeturn932691search3 |

The evidence gap is itself important: **I did not find a 2025–2026 independent, cross-platform public dataset that standardizes landing-page “conversion” by action type and traffic source at comparable scale.** The 2024 Unbounce dataset is large but owned by a landing-page vendor, and subgroup sample sizes are not disclosed on the cited industry pages. Therefore internal historical cohorts—same conversion, same source, same market—should outrank public benchmark tables when deciding whether a page is healthy. citeturn932691search1turn932691search2

### Analytics under privacy constraints

There is no technically meaningful binary between “analytics” and “cookieless analytics.” A system can avoid a browser cookie and still process IP addresses, user-agent information, URLs or persistent server identifiers; conversely, aggregate first-party measurement can be configured with far less tracking. The legal question is what is stored/accessed, what personal data is processed, for what purpose, under which lawful basis or exemption, and with whom it is shared. EU GDPR and ePrivacy therefore need to be assessed separately rather than reduced to “has cookies / has no cookies.” citeturn415755search0turn415755search2

For a small team, the practical options run from **server-side aggregate counting** at the privacy-minimal end, through privacy-minimized first-party product analytics, to mainstream analytics with consent controls, and finally to session replay. Each step recovers diagnostic fidelity but increases operational/privacy complexity. The losses from avoiding persistent identifiers are predictable: weaker return-visitor stitching, cross-session attribution, cross-device identity and some source-path reconstruction. The remedy is not to manufacture identity; it is to rely more heavily on aggregate source cohorts plus server-confirmed conversion/downstream records.

The UK changed materially in 2025–2026. The Data (Use and Access) Act added a narrow statistical-purpose exception to PECR: analytics storage/access can operate without prior consent when its **sole purpose** is statistical measurement to improve the service/site, information is not shared except with a party assisting that purpose, users are clearly informed, and users receive a simple free way to object. ICO guidance finalized April 29, 2026 says a processor-only third-party analytics service can qualify under those conditions, but profiling/advertising linkage goes beyond the exception. citeturn194843search0turn194843search2turn194843search4turn194843search5

This is **not an EU-wide rule**. In the EU/EEA, ePrivacy Article 5(3) and its national implementations govern storage/access on user devices, while GDPR governs resulting personal-data processing. The CJEU's Planet49 decision rejected pre-ticked cookie consent and required meaningful information; national regulator exemptions for narrowly scoped audience measurement should be checked jurisdiction by jurisdiction rather than generalized across the EU. citeturn415755search1turn415755search2

## Experimentation and improvement

### What valid A/B testing requires

A randomized online controlled experiment is the right tool when the question is causal—“did this version improve the defined outcome?”—and when there is enough traffic to distinguish a plausible effect from noise. Kohavi, Tang and Xu's framework emphasizes an Overall Evaluation Criterion, trustworthy randomization and explicit checks for threats to validity; their sample-ratio-mismatch chapter says SRM should be a guardrail for every experiment. citeturn477249search0turn477249search1turn477249search7

Before launch, write down the unit of randomization, allocation, primary metric, guardrails, planned sample or sequential method, minimum detectable effect, eligibility criteria and analysis population. Do not repeatedly peek at an ordinary fixed-horizon p-value and stop when it crosses 0.05; Johari and co-authors show that conventional p-values and confidence intervals become unreliable under endogenous continuous monitoring and develop always-valid alternatives for that setting. citeturn477249search5

Variance reduction can make mature experimentation programs more efficient. The CUPED work by Deng, Xu, Kohavi and Walker uses pre-experiment covariates to remove explainable variance; Microsoft reports substantial power improvements in applicable settings. For a one-page startup funnel, this is usually a later optimization: trustworthy exposure logging, IDs and metric semantics matter before sophisticated variance reduction. citeturn477249search3turn477249search4

### How much traffic is “enough”

There is no universal visit threshold. It depends on baseline conversion, minimum effect worth detecting, allocation, significance level and desired power. The table below is a **derived planning calculation**, not a published benchmark: two equal arms, two-sided α=0.05, 80% power, binary conversion, standard normal approximation, no variance reduction and no multiple-testing adjustment.

| Baseline CVR | Relative lift worth detecting | Approx. required users / arm | Total eligible users |
|---:|---:|---:|---:|
| 1% | 20% | 42,606 | 85,212 |
| 1% | 50% | 7,673 | 15,346 |
| 2% | 20% | 21,066 | 42,132 |
| 5% | 10% | 31,217 | 62,434 |
| 5% | 20% | 8,143 | 16,286 |
| 5% | 30% | 3,765 | 7,530 |
| 5% | 50% | 1,457 | 2,914 |
| 10% | 20% | 3,835 | 7,670 |
| 20% | 20% | 1,680 | 3,360 |

This is why low-traffic teams so often fool themselves: at a 5% baseline, detecting a credible 20% relative improvement means roughly 16,000 eligible observations under ordinary fixed-horizon assumptions. A site with 2,000 eligible visits a month is not “a week away from significance”; it is many months away from resolving that effect unless the change is much larger.

A useful operating guide is therefore:

| Traffic state | Decision method | What to do | What not to do |
|---|---|---|---|
| **Low: <~5k eligible visits/month** | Qualitative evidence + sequential *product changes*, not pseudo-experiments | Fix bugs/friction, watch consent-compliant recordings where lawful, interview/test with target users, instrument funnel stages, make larger changes one at a time and compare longer windows cautiously | Do not declare winners from tiny A/B samples or day-over-day CVR movements |
| **Medium: ~5k–25k/month** | A/B only for larger effects; otherwise combine funnel diagnostics with periodic experiments | Pre-calculate MDE; test fewer variants; run long enough to cover normal traffic cycles; keep source mix stable or stratify | Do not test five tiny cosmetic alternatives simultaneously |
| **High: >~25k/month** | Proper randomized program | Pre-register metrics, run SRM checks, use guardrails, consider sequential methods/CUPED and multiple-testing discipline | Do not turn high volume into unrestricted metric mining |

Those thresholds are **opinion/derived heuristics**, not statistical cutoffs. At 25,000 visits/month with a 5% baseline, a 20% relative-lift test can fit comfortably within a month; with a 1% baseline and a 20% desired lift, even 25,000/month is insufficient for a short test. The power calculation, not the traffic label, should make the final call.

### The improvement loop

For the first 48 hours, review reliability rather than “optimization”: successful submissions, duplicate records, mobile/browser failures, consent-state behavior, analytics agreement with backend totals, scheduler/payment webhooks and real-user speed. During the first two weeks, compare conversion and downstream quality by source/device and inspect the largest funnel losses. After stabilization, a weekly review is usually enough for a small team unless traffic is large enough to support a continuous experiment program. This cadence is **operational opinion**, not a research-derived law.

A useful diagnosis separates three failure modes without crossing into copy/positioning work:

| Pattern | Most likely class of problem | Evidence to seek |
|---|---|---|
| One source converts far worse and produces low downstream quality while other sources are healthy | **Traffic problem** | Source/medium cohorts, search/query or referral intent, qualification/activation by source |
| Visitors across sources rarely initiate the primary action despite good performance and no functional friction | **Message / offer problem to escalate** | Qualitative usability tests; whether target users understand relevance and expected next step. Rewriting is outside this report's scope |
| Visitors show intent but disappear between CTA → form start → completion, or failure clusters by device/browser | **Page / implementation problem** | Validation errors, field abandonment, latency, JavaScript failures, third-party widget failures, mobile interaction issues |
| Front-end CVR looks high but qualified-lead/activation/revenue rates collapse | **Measurement or incentive problem** | Spam, duplicate leads, event misdefinition, low-quality traffic, missing downstream joins |
| A “winning” experiment has wrong allocation or implausibly huge effects | **Experiment-integrity problem** | SRM, logging changes, bot traffic, novelty, overlapping experiments; Kohavi et al. recommend trust guardrails precisely for this reason. citeturn477249search0turn477249search1 |

## Legal and ethical floor

This section is **orientation, not legal advice**. Jurisdiction, audience, industry, company size and what data the page actually processes determine scope; the table names the regime so counsel or the relevant regulator can verify applicability.

| Regime | Landing-page floor as of Dec. 7, 2026 | Important scope / status |
|---|---|---|
| **EU/EEA — GDPR + ePrivacy Directive** | Have a GDPR lawful basis for personal-data processing; provide the required transparency information; for non-exempt storage/access technologies, obtain valid consent rather than using pre-ticked or passive mechanisms. citeturn415755search0turn415755search1turn415755search2 | ePrivacy is implemented nationally, so narrow analytics exemptions and enforcement practice differ by member state. |
| **EU — European Accessibility Act, Directive (EU) 2019/882** | In-scope consumer services, including e-commerce services, have accessibility obligations for services provided after June 28, 2025. WCAG 2.2 is the current W3C Recommendation and the 2026 EN 301 549 uses WCAG 2.2; Level AA means satisfying all A and AA criteria. citeturn415755search3turn551291search1turn551291search2 | EAA scope, microenterprise exceptions and national transposition must be checked in the relevant country; do not assume every informational B2B landing page is covered. |
| **EU — AI Act Article 50** | If a deployer publishes an AI-generated/manipulated **deepfake**, disclose that fact; AI-generated public-interest text also has a disclosure rule unless, among other exceptions, it underwent human review/editorial control with editorial responsibility. Transparency provisions became applicable Aug. 2, 2026; the marking grace for certain pre-existing provider systems ended Dec. 2, 2026. citeturn415755search4turn415755search5 | **There is no blanket EU rule requiring a label merely because ordinary landing-page copy or an illustration was AI-assisted.** |
| **UK — PECR + UK GDPR, after DUAA** | Consent remains one route for storage/access technology, but PECR now has a statistical-purpose exception for narrowly constrained analytics with clear information and a simple free objection mechanism. ICO final guidance is dated Apr. 29, 2026. citeturn194843search0turn194843search2turn194843search4 | The exception does not extend to profiling/advertising linkage merely because the same analytics tool is used. |
| **California — CCPA/CPRA + 2026 regulations** | If the business is in scope: give notice at/before collection, maintain the required privacy policy and consumer-rights mechanisms, honor qualifying opt-out preference signals/GPC for sale/share, and avoid dark-pattern consent; current regulations became effective Jan. 1, 2026. citeturn846315search0turn846315search2turn846315search3turn846315search4turn846315search12 | A separate Dec. 4, 2026 CPPA OOPS rulemaking package is **proposed, not effective**; do not treat it as current law. citeturn846315search1 |
| **United States — FTC advertising / endorsements** | Objective claims need a reasonable basis; testimonials and endorsements must not mislead; material relationships require appropriate disclosure; the Consumer Reviews and Testimonials Rule prohibits specified fake/false reviews, certain undisclosed insider practices, review suppression and buying sentiment-conditioned reviews. citeturn415755search6turn415755search7 | AI does not create an exception: a fabricated “customer review” remains a fake review if no such customer experience occurred. |
| **United States — ADA** | DOJ says businesses open to the public under Title III have web-accessibility obligations; WCAG 2.2 AA is a defensible engineering target. citeturn846315search6turn551291search2 | The federal rule prescribing a specific WCAG technical standard is a **Title II state/local-government rule**, not a general private-sector Title III rule. Do not misstate it as such. citeturn551291search4turn551291search5 |
| **Canada — PIPEDA** | Where PIPEDA applies, obtain meaningful consent where required, make purposes understandable, make privacy practices readily available, and disclose website collection such as cookies/IP and how submitted information is used/disclosed. citeturn846315search8turn846315search10turn846315search11 | Provincial private-sector laws can replace or supplement PIPEDA for some activities. |
| **Québec — Private Sector Act / Law 25 amendments** | A business collecting personal information through technological means must publish a clear/simple confidentiality policy; where technology includes identification, location or profiling functions, the person must be informed of the technology and the means to activate those functions. Consent must be clear, free, informed and specific. citeturn551291search6turn551291search7turn551291search0 | Québec's rules are materially more prescriptive than treating a generic Canadian privacy notice as sufficient. |
| **Canada — CASL, when email/SMS marketing follows capture** | Commercial electronic messages generally require consent, sender identification and an unsubscribe mechanism; the sender should preserve proof of consent. citeturn194843search6turn194843search8 | A form requesting a service is not automatically unlimited consent to future marketing. Exact implied-consent exceptions and time limits should be checked before relying on them. |

Accessibility should be part of release engineering rather than a legal afterthought: keyboard operation, focus visibility/order, labels and error associations, appropriate names/roles, zoom/reflow, contrast, target sizing, motion behavior and screen-reader sanity checks should be tested on the actual finished page. WCAG 2.2 AA is a useful common engineering target even where a particular statute points to a different version or does not prescribe one. W3C states that 2.2 extends rather than replaces the earlier WCAG 2.x criteria and encourages use of the latest version. citeturn551291search1turn551291search2

For dark patterns, the safe cross-regime rule is also ethically sound: do not make rejection materially harder than acceptance, disguise ads or consent controls, manufacture urgency, preselect optional marketing, hide recurring charges, or use misleading visual hierarchy to obtain data choices. California expressly says agreement obtained through dark patterns is not consent and requires symmetry in choice; EU privacy law likewise requires meaningful consent rather than passive interaction. citeturn846315search12turn415755search1

## Launch checklist and unsettled questions

### Pre-launch and the first two weeks

The following is a practical release checklist synthesized from the technical, measurement and legal evidence above; items marked “scope-dependent” require jurisdiction/product review.

**Before production:** verify the canonical production URL, DNS/TLS, redirects and error behavior; ensure the live page returns indexable HTML and is not accidentally blocked by `robots.txt` or `noindex`; configure title, description, canonical, Open Graph/social image and sitemap where appropriate; decide OAI-SearchBot/GPTBot policy rather than inheriting an accidental default; test mobile widths, keyboard-only navigation, visible focus, form labels/errors and screen-reader basics; test LCP/INP/CLS in both synthetic and real-user-compatible tooling; compress/reserve dimensions for media; audit third-party scripts; test forms, scheduler and payments from several browsers/devices; verify server-side primary-conversion recording, deduplication and downstream IDs; verify source/UTM persistence; make sure analytics does not fire outside the chosen consent/exemption model; test accept/reject/withdraw flows; publish privacy/notice-at-collection and other required disclosures; verify claims/testimonials have substantiation and relationship disclosures; and run a full production transaction rather than stopping at a staging preview. Google, OpenAI, W3C and privacy-regulator guidance support the underlying crawlability, bot-control, performance, accessibility and consent requirements. citeturn419500search2turn419500search4turn419500search6turn551291search2turn415755search0turn846315search4

**Immediately after launch:** compare backend conversion records with analytics; check unexpected 4xx/5xx errors, spam and duplicate submissions; verify metadata and preview rendering from the public URL; inspect Search Console/Bing Webmaster visibility as data arrives; measure real-user CWV rather than assuming lab performance survived production; segment failures by browser/device; and confirm every integration is receiving the fields needed for downstream joins. Search and AI inclusion are not instantaneous or guaranteed merely because technical requirements are met. citeturn419500search1turn419500search2turn419500search4

**During days three through fourteen:** review primary CVR by acquisition source and device, then quality/activation where enough time has elapsed; inspect the CTA→form/scheduler/checkout funnel for concentrated losses; investigate rather than “optimize” any large unexplained data discontinuity; collect qualitative evidence on genuine friction; and only open an A/B test if the decision, MDE, sample requirement and stopping rule justify one. A seemingly extreme experimental result should trigger integrity checks, including allocation/SRM, before celebration. citeturn477249search0turn477249search1turn477249search5

### When the heavier setup becomes worth it

A dedicated CMS or visual builder becomes rational when non-engineer publishing frequency makes PR-based editing a recurring bottleneck. A dedicated experimentation platform becomes rational when several concurrent tests, persistent identity, guardrails, SRM, metric governance and repeated analysis create enough operational burden that bespoke assignment/query code is itself a source of error. CUPED, sophisticated sequential testing and experiment-collision management are useful at that stage, not prerequisites for a first landing page. citeturn477249search0turn477249search3turn477249search5

A dedicated CRM becomes worthwhile when lead ownership, response SLAs, enrichment, deduplication, pipeline stage and revenue attribution cannot be maintained reliably in the team's existing system. A consent-management platform becomes worthwhile when the combination of jurisdictions, vendors, purposes and preference states is too complex to implement and audit safely in a few first-party controls. Session replay becomes worthwhile only when its additional diagnostic value exceeds its privacy, security, consent and operational cost; it should not be installed reflexively on every page.

### What is still unsettled

**AI-assistant discoverability remains the least mature part of the stack.** Google's December 2026 documentation gives unusually clear advice that existing SEO foundations remain central and that special GEO tricks are unnecessary for Google, while OpenAI and Bing expose their own crawler/reporting mechanisms. What is *not* established is a portable optimization recipe that reliably increases recommendation/citation probability across Google, ChatGPT, Copilot and other assistants. Claims of such a universal formula currently outrun the published evidence. citeturn419500search1turn419500search4turn419500search5

**Landing-page conversion benchmarks remain methodologically weak.** Large vendor datasets provide useful distributions, but public data still mixes conversion definitions, funnel stages and traffic intent, and relevant subgroup sample sizes are often undisclosed. A “3.8% SaaS benchmark” is therefore not a causal performance standard for a demo request, free trial and webinar registration simultaneously. citeturn932691search1turn932691search2

**Tool portability is changing faster than documentation quality.** Figma Sites remains an open beta with no site-code export in its current documentation; AI generators increasingly make Git/source ownership feasible; and Framer currently publishes two incompatible statements about self-hosted export. Architecture should therefore be chosen around recoverable source/data and operational ownership, not a vendor's high-level “no lock-in” claim. citeturn767244search2turn912463search2turn887490view0turn887490view1

**Privacy is moving away from one global cookie-banner model.** The UK's new 2026 statistical-purpose exception is materially different from the classic prior-consent pattern, California continues to refine opt-out preference rules, and EU ePrivacy implementation remains national. “Cookieless” is not a legal safe harbor; teams need a data-flow-and-purpose model that can adapt by jurisdiction. citeturn194843search2turn846315search0turn846315search1turn415755search2

**Accessibility law remains non-uniform even though engineering practice is converging.** WCAG 2.2 is the current W3C standard and is feeding into 2026 EN 301 549, the EU Accessibility Act is already applicable to covered consumer services, and U.S. ADA obligations exist for covered businesses even though the prescriptive federal WCAG rule is currently specific to Title II public entities. The defensible technical practice is broader than the minimum text of any one jurisdiction's rule. citeturn551291search1turn415755search3turn846315search6turn551291search4

**The durable recommendation is therefore deliberately unexciting:** keep the implementation close to the product when engineers own it; introduce a visual publishing layer only when ownership demands it; make the successful business outcome the measurement primitive; optimize real-user performance to established thresholds; implement conventional search fundamentals before speculative AI tactics; preserve downstream attribution; experiment only when the traffic can answer the question; and treat privacy, accessibility and truthful claims as release criteria rather than post-launch polish. The underlying evidence is considerably stronger for those practices than for almost any 2026 landing-page “growth hack.” citeturn419500search6turn419500search1turn477249search1turn551291search2