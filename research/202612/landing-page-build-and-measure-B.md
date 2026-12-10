# Landing Pages in 2026: Build, Get Found, Measure, Improve — A Guide for a 1–5 Person Technical Team

For a small technical team, the best default in 2026 is a statically rendered page in code you own (Astro, or a route inside your existing Next.js product), plus a hosted form endpoint, cookieless first-party analytics, and conversion events passed into your CRM. Most such teams cannot run valid A/B tests yet, so improve the page with big, sequential, qualitatively-informed changes instead.

## TL;DR
- **Build and find:** Own the code (Astro/Next.js on a static host). Use a hosted builder (Webflow/Framer) only if non-developers must edit weekly. Being found by Google, AI Overviews/AI Mode and ChatGPT/Claude/Perplexity needs no special files: indexable HTML, snippet eligibility, correct robots.txt and Open Graph tags. llms.txt has no measured effect.
- **Measure and decide:** Define one primary conversion, then follow it to activation/revenue by source. Ronny Kohavi's rule of thumb (Lenny's Podcast) is that "unless you have at least tens of thousands of users, the math, the statistics just don't work out," and that detecting effects of at least 5% takes "something like 200,000 users." Below that, use qualitative tests and bold sequential changes, and judge them against pre-set thresholds.
- **Legal floor (orientation, not advice):** No non-essential tracking before consent for EU and Quebec visitors; UK analytics-only cookies are exempt since 5 Feb 2026 if visitors can object; California requires honouring and displaying GPC. Aim for WCAG 2.2 AA. Testimonials must be real (FTC 16 CFR 465). Disclose deepfake-style AI media under EU AI Act Art. 50 (applying since 2 Aug 2026).

## Short answer (ten lines)
1. Default build: Astro static site, or a route in your product's Next.js app, deployed to a static/edge host; Git is the CMS.
2. Choose Webflow/Framer only when marketers must edit without engineers; accept lock-in (Framer has no official HTML export; Webflow export drops CMS, forms and more).\[1\]\[2\]
3. Day one: domain + HTTPS, one form posting to your backend or a form service, CRM, privacy notice, consent handling, OG tags, analytics. Scheduling, payments and a CMS can wait.
4. Performance target: LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1 at the 75th percentile of real visits.\[3\]\[4\] Third-party scripts and the hero image are the usual culprits.
5. Discoverability: Google says AI Overviews/AI Mode need nothing beyond normal indexing and snippet eligibility. Allow OAI-SearchBot, Claude-SearchBot and PerplexityBot if you want AI-assistant citations.\[5\]\[6\]\[7\]
6. Primary metric: unique visitors who complete the one target action ÷ unique visitors. Then track form start → completion, qualified rate and activation by source.
7. Benchmarks are weak. The best public dataset (Unbounce, vendor) shows a 6.6% median across 41,000 pages.\[8\]\[9\] Your own baseline matters more.
8. Below roughly tens of thousands of visitors per test, don't A/B test.\[10\]\[11\] Use 5-person usability tests, recordings (with consent), and big sequential changes.
9. Review weekly for breakage and monthly for decisions. Segment by source first to tell traffic problems from page problems.
10. Legal: consent-first tracking (EU/Quebec), GPC (California), WCAG 2.2 AA, real testimonials, CASL-compliant email capture, AI-media disclosure.

## Key Findings

### 1. How pages are built — technology decision guide

| Option | Who edits after launch | Speed to ship | Cost (late 2026) | Control / lock-in |
|---|---|---|---|---|
| Hand-coded framework (Astro, Next.js) | Developers (or a headless CMS later) | Days | Framework free; hosting low/free tier | Full control, no lock-in |
| Page inside product codebase | Developers | Fastest if app exists | Zero marginal | Shares deploys, auth, design system; risk of heavy JS bundles |
| Webflow | Marketers/clients (1 free client seat per site) | Days | Basic $15/mo yearly ($25 monthly), no CMS; Premium $25/mo yearly ($39 monthly) with CMS (May 2026 pricing) | Code export only on paid Workspace plans; export omits CMS content, user accounts, ecommerce, localized pages and form reCAPTCHA\[1\]\[12\]\[13\] |
| Framer | Marketers; extra editors $20/mo | Hours–days | Basic $10/mo, Pro $30/mo (yearly) | Framer's export help article says it "does not offer HTML export for self-hosting"; another Framer help page contradicts this. Treat as locked in\[2\]\[14\]\[15\]\[16\] |
| AI generators (Lovable, v0, Bolt) | Whoever can prompt or edit code | Hours | Lovable Pro $25/mo; v0 Plus $30/user/mo; Bolt Pro $25/mo | Output is real code (GitHub sync), but there is no content-editing layer for non-developers. Backends on vendor clouds (e.g. Lovable Cloud) don't move with the code\[17\]\[18\]\[19\]\[20\] |
| Classic site/page builders | Marketers | Hours | Subscription | Highest lock-in, weakest performance control |

**What drives the choice:** (1) who edits and how often; (2) whether the page must share auth, pricing or components with the product; (3) performance control; (4) exit cost.

**Default for a 1–5 person technical team:** if a Next.js app already exists, build the landing page as a statically rendered route in it. Otherwise use Astro, deployed to a static/edge host. Use an AI generator to draft the code, then own it in your repo; treat its output as a starting point, not a platform.

**When heavier setups pay off:** add a headless CMS or move to Webflow when non-engineers edit more than about weekly, or when you run many campaign variants. Add a server-side tagging/feature-flag/experimentation platform only once you cross the A/B testing traffic thresholds in section 7.

### 2. Supporting pieces — day one vs later

| Piece | Day one? | Notes |
|---|---|---|
| Domain, HTTPS, apex/www redirect, canonical URL | Yes | |
| Form / email capture | Yes | Post to your own API or a form service; validate server-side; spam protection; unticked marketing-consent checkbox (CASL/GDPR) |
| CRM (or a spreadsheet/DB table plus a deduplicating ID) | Yes | Pass UTM/source and a first-party ID into hidden fields so leads can be joined to source and later activation |
| Privacy notice; consent mechanism where required | Yes | See section 9 |
| Share previews (Open Graph + Twitter/X card tags, 1200×630 image) | Yes | og:title, og:type, og:image, og:url are the protocol's required properties |
| Analytics + conversion events | Yes | See section 6 |
| Scheduling (embedded calendar) | Only if the conversion *is* a booked call | Embeds hurt LCP/INP; load on interaction |
| Payments | Only if selling on the page | Use hosted checkout to reduce PCI scope |
| CMS | No | Add when non-developers must edit regularly |
| Chat widget, heatmap tool, A/B tool | No | Each is a performance and consent cost |

### 3. Performance — what it's worth and what breaks it

**Targets (established):** Google's web.dev defines "good" as LCP ≤ 2.5 s, INP ≤ 200 ms and CLS ≤ 0.1, measured at the 75th percentile of real page loads, segmented by mobile and desktop. "Poor" starts above 4 s, 500 ms and 0.25. INP replaced FID on 12 March 2024.\[4\]\[21\]

**What speed is worth (evidence, strongest first):**
- **Controlled experiment:** Bing slowed 10% of users by 100 ms and another 10% by 250 ms for two weeks. Every 100 ms of speedup improved revenue by 0.6% (Kohavi et al., KDD 2013/2014).\[22\] The effect was smaller for less critical page areas: slowing Bing's right pane by 250 ms had no significant impact.
- **Observational:** Deloitte/fifty-five for Google, "Milliseconds Make Millions" (2020), covered 37 brand sites and more than 30 million mobile sessions. A 0.1 s improvement was associated with +8.4% retail conversions, +9.2% retail order value, +10.1% travel conversions and up to +21.6% lead-gen form-page progression.\[23\] It is correlational and commissioned by Google, so treat it as directional.
- **Ranking:** Core Web Vitals are a ranking signal, but a modest one. Their main value is conversion.\[24\]

**What usually breaks performance:** an unoptimized or lazy-loaded hero image (LCP); tag managers, chat widgets, schedulers and client-side A/B tools with anti-flicker snippets (INP/LCP); web fonts and late cookie banners or embeds without reserved space (CLS); and heavy client-side JavaScript hydration in app-codebase pages.

**Practice:** watch field data (CrUX/Search Console, or your own web-vitals beacon), not just Lighthouse. Set a JavaScript and third-party budget, and make every script justify its cost.

### 4. Being found

**Search engines (established):** the page must be crawlable, indexable (no stray noindex), canonical, in the sitemap, with a unique title and meta description, server-rendered HTML content, and fast mobile rendering. Structured data (Organization, Product/SoftwareApplication, FAQ where genuine) helps eligibility for rich results but is not a ranking lever.

**Google AI Overviews / AI Mode (established, Google documentation updated through 2026):** Google states "There are no additional requirements to appear in AI Overviews or AI Mode, nor other special optimizations necessary." A page must be indexed and eligible for a snippet.\[5\] Google says Search ignores llms.txt and there is no special AI schema.\[25\] nosnippet and max-snippet limit use as direct input to the AI features.\[5\] Google is testing a Search Console toggle to opt a site out of generative AI features; sites that opt out receive no traffic from them.\[26\]

**AI assistants (established, vendor documentation):**
- **OpenAI:** OAI-SearchBot controls inclusion in ChatGPT search, and GPTBot controls training; the two are independent. ChatGPT-User makes user-triggered fetches, for which "robots.txt rules may not apply."\[7\]\[27\]
- **Anthropic:** ClaudeBot (training), Claude-SearchBot (search) and Claude-User (user fetch). Anthropic says all three honour robots.txt, and blocking Claude-SearchBot may reduce visibility.\[28\]\[29\]
- **Perplexity:** PerplexityBot indexes for answers. Perplexity-User generally ignores robots.txt.\[28\]\[30\]
- **Recommended default:** allow all search and user agents. Choose separately on training bots; blocking them does not remove you from AI search.\[31\]

**Speculative/unsupported:** llms.txt. Ahrefs ("We Analyzed 137K Sites", 15 June 2026) studied 137,210 domains with traffic in May 2026; 28% published llms.txt, and "97% of those files received zero traffic in May 2026." SE Ranking (Nov 2025) found that "in our dataset of nearly 300,000 domains, just 10.13% had an LLMs.txt file" and concluded the file "doesn't seem to directly impact AI citation frequency." "GEO" tactics beyond good indexable content are unproven, and Google warns scaled content made to manipulate AI answers can breach spam policies.\[25\]

**Link previews:** Open Graph tags plus Twitter/X card tags, an absolute image URL, and a check in each platform's debugger before launch.

### 5. What to measure — measurement plan

| Layer | Metric | Definition |
|---|---|---|
| Primary | Page conversion rate | Unique visitors completing *the one* target action (form submitted and server-accepted, signup created, or booking confirmed) ÷ unique visitors to the page, per period. Count server-side confirmation, not button clicks |
| Supporting | CTA click-through | Visitors clicking the primary CTA ÷ visitors |
| Supporting | Form start rate; form completion rate | Visitors interacting with the first field ÷ visitors; submissions ÷ form starters. The gap shows form friction |
| Supporting | Scroll reach to CTA / key section | % of visitors whose viewport reached the section |
| Supporting | Source mix and quality | Conversion rate and qualified rate per source/medium/campaign (UTMs) |
| Supporting | Core Web Vitals (field) | p75 LCP/INP/CLS, mobile vs desktop |
| Downstream | Qualified rate | Conversions meeting your ICP/lead criteria ÷ conversions |
| Downstream | Activation | Signups reaching the product's defined "aha" event within N days ÷ signups |
| Downstream | Revenue per visitor | Revenue attributed to page cohorts ÷ visitors, at 30/90 days |

**Connecting page to revenue:** generate a first-party visitor/lead ID and store UTMs and landing-page version with the lead in the CRM or product DB. Fire the conversion server-side and join on ID to activation and revenue tables. Judge changes by qualified conversion or activation, not raw submissions. Kohavi's guidance is to use an Overall Evaluation Criterion (OEC) with guardrails, so a lift in signups that lowers activation counts as a loss.\[11\]\[32\]

**Benchmarks (use as sanity checks only):**

| Benchmark | Source | Sample | Date | Conversion definition |
|---|---|---|---|---|
| 6.6% median, all industries | Unbounce Conversion Benchmark Report (vendor) | 41,000+ Unbounce-hosted landing pages, ~464M visitors, 57M conversions | 23 Jul 2023 – 23 Jul 2024 (latest edition as of late 2026) | Conversions on the page's goal ÷ unique visitors\[9\]\[33\] |
| SaaS 3.8% median; ecommerce ~4.2% median; financial services ~8.3–8.4%; events/entertainment 12.3% | Same | Same | Same | Same\[34\]\[35\]\[36\] |
| Email traffic ~19.3% average | Same, as reported secondhand | Same | Same | Same\[33\] |

**Benchmark caveats:**
- These are vendor data, from dedicated campaign pages on one platform, and not independently replicated.\[8\]
- Different conversion goals (newsletter vs demo request) make cross-page comparison weak.
- Shopify-store session-based rates (~1.7%) use a different denominator, so they are not comparable.\[35\]
- No high-quality public benchmark by traffic source exists. Build your own baseline over 4–8 weeks.

### 6. Instrumentation within privacy rules

| Option | Consent needed in EU? | What you get | Trade-off |
|---|---|---|---|
| Cookieless, first-party, aggregate analytics (e.g. self-hosted or EU-hosted privacy-focused tools) | Often argued no, but ePrivacy Art. 5(3) covers any device access, so confirm per tool and per regulator | Pageviews, sources, goals | No user-level journeys |
| Server-side event logging of conversions to your own DB | Not for cookies; GDPR lawful basis and notice still apply | Exact conversions, joins to CRM/activation | You build it |
| GA4 with Consent Mode v2 (advanced) | Yes for cookies | Full reports for consenting users; cookieless pings otherwise | Behavioral modeling only if ≥1,000 denied events/day for 7 days **and** ≥1,000 granted daily users on 7 of 28 days, which most small sites never reach\[37\] |
| Session recording/heatmaps | Yes (EU/UK/Quebec) | Qualitative insight | Consent bias; mask form fields |

**What is lost:** declining visitors (often a large share in the EU) disappear from user-level analytics, so conversion rates measured in GA4 are biased toward consenters.

**How to live with it:**
1. Make the server-side conversion count the source of truth.
2. Use aggregate cookieless counts for the denominator.
3. Report "measured" and "modeled" separately.
4. Compare periods, not absolute levels, across consent changes.

**Default:** cookieless first-party analytics plus server-side conversion events. Add GA4/ads pixels only when you run paid acquisition and gate them behind consent.

### 7. Deciding at low traffic

**What a valid A/B test needs (Kohavi, Tang & Xu, *Trustworthy Online Controlled Experiments*):**
- Randomization by user.
- A pre-declared primary metric and MDE.
- A sample size fixed in advance: about n ≈ 16σ²/δ² per variant (80% power, α = 0.05).\[38\]
- Full business-cycle duration, at least one week.
- An SRM check. Fabijan, Gupchup, Gupta, Omhover, Qin, Vermeer & Dmitriev (KDD 2019) found that "approximately 6% of experiments at Microsoft exhibit an SRM."
- No peeking unless you use a sequential method (always-valid p-values or group-sequential designs).\[11\]
- CUPED (Deng et al., 2013) reduces variance with pre-period data, but landing-page visitors rarely have pre-period data, so it helps little here.

**How much traffic:** worked example with a 5% baseline conversion:
- To detect a 20% relative lift (5.0% → 6.0%): 16 × 0.0475 / 0.01² ≈ 7,600 visitors per variant, ~15,200 total.
- To detect a 10% lift: ~30,400 per variant.

Kohavi's rule of thumb: tests start being useful at "at least, thousands of active users, preferably tens of thousands" (Kohavi, Deng & Vermeer, 2022). On Lenny's Podcast he put it as "unless you have at least tens of thousands of users, the math, the statistics just don't work out," with "something like 200,000 users" needed to detect changes of at least 5% ("200,000 users, you're magical"). Most ideas fail: Kohavi & Thomke ("The Surprising Power of Online Experiments," HBR, Sept–Oct 2017) report that "at Google and Bing, only about 10% to 20% of experiments generate positive results," and at Microsoft as a whole one-third are positive, one-third neutral and one-third negative.

**Decision guide by traffic:**

| Traffic to page (monthly) | Method | Notes |
|---|---|---|
| Low (< ~10k visitors or < ~200 conversions) | Moderated usability tests (5 people per round), five-second/first-click tests, customer interviews, consented session recordings, then bold sequential changes (new offer framing, form length, page type) | Judge before/after over ≥2–4 full weeks, same source mix, with a pre-stated threshold. Keep a change log. Treat results as evidence, not proof |
| Medium (~10k–100k) | A/B tests only for big changes (MDE ≥ 15–20%) on the primary conversion; qualitative work for the rest | Server-side or edge split to avoid flicker. SRM check. Fixed horizon |
| High (> ~100k; ~200k users for 5% effects) | Continuous experimentation platform, OEC with guardrails, sequential testing, CUPED where pre-data exists | Now a heavier tool is worth paying for |

**How to avoid fooling yourself:**
- Write down the hypothesis, metric and stopping rule first.
- Distrust surprising wins (Twyman's law); results that look too good usually come from bugs.
- Expect winning lifts from low-power tests to be overstated (winner's curse).\[39\]
- Don't change traffic sources during a comparison.
- Segment by source before concluding anything.
- Re-check that tracking fired identically in both versions.

### 8. The improvement loop

| Cadence | Review |
|---|---|
| Daily (first 2 weeks), then weekly | Conversion count vs expected, form errors, server-accepted vs submitted, CWV field data, broken links/tags, spam |
| Monthly | Conversion and qualified rate by source; form start→completion; scroll-to-CTA; activation of last month's cohort; qualitative findings. Decide on one major change |
| Quarterly | Revenue/activation per visitor by source; whether to change build tool, analytics depth or testing approach |

**Diagnosing where the problem is:**
- **Traffic problem:** conversion is fine for some sources and very low for others. High bounce from one campaign. Search queries or ad keywords don't match the page. Fix targeting, not the page.
- **Message problem:** low CTA click-through across *all* sources. Five-second-test participants can't say what you offer or who it's for. Visitors scroll past without engaging. Interviewees object to the offer itself.
- **Page problem:** good CTA click-through but a large form start→completion drop. Large mobile-vs-desktop gap. Failing CWV. JS errors. Slow form response. Fix friction and performance.

### 9. Legal and ethical floor (orientation only; check the named instrument)

See the legal checklist by regime below. Key status points as of December 2026:
- EU AI Act Art. 50 transparency duties apply from 2 August 2026, unchanged by the Digital Omnibus (Regulation (EU) 2026/1744, in force 27 July 2026). Machine-readable marking (Art. 50(2)) for systems already on the market had a grace period to 2 December 2026.\[40\]
- UK PECR cookie exceptions via the Data (Use and Access) Act 2025 commenced on 5 February 2026.\[41\]
- California's rule that businesses must display whether a GPC signal was processed has been in force since 1 January 2026.\[42\]
- The DOJ ADA Title II deadline moved to 26 April 2027. It covers state and local government, not private businesses.\[43\]
- The EU Digital Fairness Act was proposed on 11 November 2026 and is not yet law.\[44\]

### 10. Launch — pre-launch checklist
1. **Conversion path:** the form submits on mobile and desktop; you receive the record server-side, in the CRM with UTMs; the confirmation email/page works; spam protection works; errors are readable.
2. **Analytics:** pageview and conversion events fire once (no duplicates); test conversions are excluded; consent state is respected (nothing non-essential fires before consent where required).
3. **Performance:** field-like lab test on a mid-range phone over 4G: LCP < 2.5 s, CLS < 0.1, and no long tasks blocking the CTA. The hero image is preloaded and not lazy-loaded.
4. **Indexing:** no noindex; canonical; sitemap submitted in Search Console/Bing Webmaster; robots.txt allows Googlebot, Bingbot, OAI-SearchBot, Claude-SearchBot and PerplexityBot (decide on training bots); title/meta set.
5. **Previews:** OG/Twitter tags validated in the platforms' debuggers.
6. **Accessibility:** keyboard-only pass, labelled form fields, contrast, focus visible, alt text, error messages announced. Run automated checks (they catch only part of the issues) plus a manual screen-reader pass.
7. **Legal:** privacy notice linked; consent banner behaviour per region; GPC honoured and displayed (California); unticked marketing consent with sender ID and unsubscribe (CASL); testimonials verified and documented; claims substantiated; AI-generated people or media disclosed.
8. **Ops:** 404/redirects, HTTPS, uptime monitor, error logging, a backup of form submissions.

**First two weeks:**
- **Days 1–3:** check every hour, then daily, that conversions match CRM records. Watch for spam spikes, JS errors and consent-rate anomalies.
- **Week 1:** confirm indexing (URL Inspection), CWV field data starting to appear, and conversion by source. Run 3–5 quick usability sessions with target users.
- **Week 2:** write the baseline (conversion, qualified rate, source mix). List the top three hypotheses from qualitative data. Make no changes during week 1 unless something is broken, so the baseline is clean.

## Legal checklist by regime

| Regime | What it requires of a landing page |
|---|---|
| **EU GDPR + ePrivacy Directive Art. 5(3)** | Prior opt-in consent for non-essential cookies and similar device access (analytics generally included); reject as easy as accept; no pre-ticked boxes. GDPR Art. 13 privacy notice at the point of collection; lawful basis per purpose; data-processing agreements with vendors; transfer safeguards for US tools |
| **EU DSA Art. 25 / UCPD / proposed Digital Fairness Act** | DSA Art. 25 bans dark patterns for *online platforms*, so it usually doesn't apply to a company's own landing page. The Unfair Commercial Practices Directive (misleading actions and omissions, fake urgency, fake reviews) does apply. The Digital Fairness Act (proposed 11 Nov 2026; would replace the UCPD; targets dark patterns, subscription traps, misleading pricing) is not yet law\[45\]\[46\] |
| **European Accessibility Act (Directive 2019/882)** | Applies since 28 June 2025 to consumer-facing e-commerce and other listed services, including their websites. Microenterprises providing services (< 10 staff **and** ≤ €2M turnover or balance sheet) are exempt. Benchmark: EN 301 549. V4.1.1 (Sept 2026) aligns with WCAG 2.2 AA but was not confirmed as cited in the Official Journal as of autumn 2026, so V3.2.1/WCAG 2.1 AA remains the cited reference.\[47\]\[48\]\[49\] Target WCAG 2.2 AA |
| **EU AI Act Art. 50** | Applies since 2 Aug 2026. Chatbots on the page must tell users they are talking to AI (a provider duty; check your vendor). Deepfake image/audio/video, e.g. synthetic "customers" or spokespeople, must be disclosed by the deployer.\[50\]\[51\] AI-generated text on public-interest matters needs disclosure unless a human has editorial responsibility. Ordinary human-reviewed marketing copy generally needs no label, but misleading synthetic testimonials are separately unlawful |
| **UK GDPR / PECR / Data (Use and Access) Act 2025** | Since 5 Feb 2026, cookies used solely for statistics to improve your service, plus appearance/functionality cookies, are exempt from consent if you give clear information and a simple, free way to object. Analytics data must not be shared except to improve the service, so GA4 linked to Ads or with Google signals still needs consent. Advertising cookies still need consent. PECR fines are now up to £17.5M or 4% of turnover. The duty to handle data protection complaints started 19 June 2026\[52\]\[53\]\[54\] |
| **US FTC Act §5; Consumer Reviews and Testimonials Rule (16 CFR 465, 2024); Endorsement Guides (16 CFR 255)** | No fake or AI-invented reviews or testimonials. No buying reviews conditioned on sentiment. Disclose insider or material connections. No review suppression. Claims need substantiation. Civil penalties apply under the rule, and FTC warning letters were issued in Dec 2025\[55\]\[56\]\[57\] |
| **ADA (US)** | Title II rule (WCAG 2.1 AA) binds state and local governments: deadlines 26 Apr 2027 for entities serving 50,000+ people, 26 Apr 2028 for smaller ones.\[43\]\[58\] There is no Title III rule for private businesses, but private lawsuits use WCAG 2.1 AA as the de facto standard |
| **US state privacy (CCPA/CPRA and others)** | If you "sell/share" data (ad pixels usually count): a "Do Not Sell or Share" / "Your Privacy Choices" link; honour GPC as an opt-out; since 1 Jan 2026, **display** that the signal was processed ("Opt-Out Request Honored"). As of 1 Jan 2026, 12 states make opt-out signals mandatory (per Didomi/Gunster): California, Colorado, Connecticut, Delaware, Maryland, Minnesota, Montana, Nebraska, New Hampshire, New Jersey, Oregon and Texas. A CPPA rulemaking to name GPC explicitly (voted 6 Nov 2026) is still a proposal |
| **Canada: PIPEDA** | Meaningful consent. Implied consent can suffice for low-risk analytics; express consent for sensitive or cross-site tracking. Bill C-36 (tabled 15 June 2026) would replace PIPEDA's privacy part but is not law\[59\]\[60\] |
| **Canada: CASL** | Email capture needs express opt-in (unticked box), a stated purpose, sender identification, and a working unsubscribe on every commercial message. Keep consent records |
| **Quebec Law 25** | Under s. 8.1, technology that identifies, locates or profiles visitors (analytics/ad cookies) must be off by default until the visitor activates it. Publish the privacy officer's contact. Run privacy impact assessments before transfers outside Quebec. Provide French\[61\]\[62\]\[63\] |
| **Ontario AODA** (Toronto) | Private and non-profit organisations with 50+ employees must make public websites conform to WCAG 2.0 AA. Verify current thresholds with the Ontario government |

## Caveats — what is still unsettled
- **AI answer engines:** no reliable attribution of AI-assistant referrals or citations. Google's generative AI reporting and opt-out toggle in Search Console were still rolling out or under test in 2026.\[26\] "GEO" vendors' claims are unverified.
- **llms.txt:** no evidence of benefit, but cheap; its main readers appear to be coding agents.\[64\]
- **EU:** the Digital Fairness Act's content and timing; whether EN 301 549 V4.1.1 gets cited under the EAA; whether specific cookieless analytics tools fall under ePrivacy Art. 5(3) varies by regulator.
- **UK:** ICO advice (May 2026) on possible exceptions for low-risk, non-behavioural advertising is advice, not law.\[41\]
- **California:** the final text of the opt-out preference signal regulations; browsers must offer opt-out signals from 1 Jan 2027.\[65\]
- **Canada:** Bill C-36's passage and final consent standard.\[59\]
- **Benchmarks:** the best public landing-page dataset is vendor-run, from 2023–24, and uses a loose conversion definition.\[9\]
- **Low-traffic inference:** sequential before/after comparisons are confounded by seasonality and source mix. No method fixes this cheaply, so prefer large, reversible changes and qualitative corroboration.
- **AI page generators:** fast-changing pricing and export terms; vendor pages and third-party summaries sometimes disagree (e.g. Framer's export documentation contradicts itself).\[2\]\[16\]

## Sources

1. [How do I export my Webflow site code?](https://help.webflow.com/hc/en-us/articles/33961386739347-How-do-I-export-my-Webflow-site-code)
2. [Framer Help: Can I export my website to HTML and self-host it?](https://www.framer.com/help/articles/can-i-export-my-website-to-html-and-self-host-it/)
3. [Core Web Vitals Explained for Marketers: LCP, INP, and CLS in Plain English](https://yassersoliman.com/blog/core-web-vitals-explained-marketers/)
4. [Core Web Vitals Explained: LCP, INP, CLS · ContentForger](https://contentforger.com/journal/core-web-vitals-explained-lcp-inp-cls)
5. [Google AI Mode Explained: How to Show Up in It (2026) - eSEOspace](https://eseospace.com/blog/google-ai-mode-explained/)
6. [AI Crawlers Explained: GPTBot, ClaudeBot, PerplexityBot and How to Let Them In (2026)](https://www.anagram.ai/blog/ai-crawlers-explained-gptbot-claudebot-perplexitybot-and-how-to-let-them-in-2026)
7. [Overview of OpenAI Crawlers](https://developers.openai.com/api/docs/bots)
8. [Average Landing Page Conversion Rate by Industry](https://www.webtonic.io/blog/average-landing-page-conversion-rate-by-industry)
9. [2026 B2B Landing Page Conversion Report: The Median Is 6.6%. SaaS Sits at 3.8%](https://www.b2bcentr.com/landing-page-conversion-rate-2026/)
10. [The ultimate guide to A/B testing](https://kylifornication-code.github.io/lennys-podcast-recapper/episode/ronny-kohavi/)
11. [A/B Testing - Lenny's Podcast Wiki](https://lennyrachitsky.wiki/articles/ab-testing)
12. [Plans & pricing](https://webflow.com/pricing)
13. [Updated pricing and simplified plans for May 2026](https://help.webflow.com/hc/en-us/articles/51059955082387-Updated-pricing-and-simplified-plans-for-May-2026)
14. [Framer vs Webflow: A Webflow Alternative Compared](https://www.framer.com/compare/framer-vs-webflow)
15. [Framer Help: Framer site plans overview](https://www.framer.com/help/articles/site-plans-explained/)
16. [Framer Help: Porting your data from Framer](https://www.framer.com/help/articles/porting-your-data-from-framer/)
17. [Lovable pricing and hosting explained (2026) — sofast](https://sofast.host/lovable-pricing-and-hosting.html)
18. [Lovable Pricing (November 2026): Plans, Credits, Lite Plan and Real Costs](https://www.totalum.app/blog/lovable-pricing-2026)
19. [Pricing](https://v0.app/docs/pricing)
20. [Plans & pricing: Bolt’s AI powered website and app builder](https://bolt.new/pricing)
21. [Core Web Vitals: LCP, INP, CLS Benchmarks and Fixes](https://mergeflo.com/blog/what-are-the-three-core-web-vitals)
22. [Seven rules of thumb for web site experimenters](https://blog.acolyer.org/2017/09/26/seven-rules-of-thumb-for-web-site-experimenters/)
23. [Milliseconds Make Millions: What Google's Own Research Shows About Website Speed and the Cost of a Slow Page](https://makeitloud.net/research/milliseconds-make-millions/)
24. [Core Web Vitals for founders: what LCP, INP and CLS mean and what to fix first - DEV Community](https://dev.to/adilsoukaini/core-web-vitals-for-founders-what-lcp-inp-and-cls-mean-and-what-to-fix-first-84o)
25. [Google AI Mode SEO: How to Appear in AI Overviews and AI Mode in 2026](https://rankinllm.ai/blog/google-ai-mode-seo-ai-overviews-2026/)
26. [New opportunities, control and insights for website owners](https://blog.google/products-and-platforms/products/search/new-controls-website-owners/)
27. [AI crawler user agents: GPTBot, ClaudeBot and more](https://seoskill.dev/blog/ai-crawler-user-agents)
28. [AI Crawlers In Robots.txt: Allow Or Block Each Bot](https://www.therankmasters.com/insights/service-playbooks/ai-crawlers-robots-txt-claudebot-gptbot-perplexitybot)
29. [Robots.txt for AI Crawlers: GPTBot, ClaudeBot, PerplexityBot, Google-Extended - Cory Maki](https://corymaki.com/robots-txt-ai-crawlers-gptbot-claudebot-perplexitybot-google-extended/)
30. [AI crawlers: GPTBot, ClaudeBot, PerplexityBot explained](https://squirrelscan.com/learn/ai-crawlers)
31. [What is ClaudeBot? Anthropic's crawler, Claude-SearchBot and Claude-User explained](https://airanked.ai/guides/claudebot)
32. [The ultimate guide to A/B testing](https://podpulse.ai/podcast/lennys-podcast-product-growth-career/lennys-podcast-product-growth-career-the-ultimate-guide-to-ab-testing-ronny-kohavi-airbnb-microsoft-amazon)
33. [Landing Page Conversion Benchmarks 2026: Rates by Industry · Express Digital](https://express.digital/insights/landing-page-conversion-benchmarks-2026/)
34. [Landing Page Conversion Rate Benchmarks: 6.6% Median](https://foundrycro.com/blog/landing-page-conversion-rate-benchmarks-2026/)
35. [Conversion Rate Benchmarks by Industry: 1.74% or 6.6%?](https://ivyforms.com/blog/conversion-rate-benchmarks/)
36. [Landing Page Conversion Rate: What's a Good Benchmark in 2026?](https://rankite.com/blog/landing-page-conversion-rate)
37. [Consent Mode v2 and GA4 Setup Guide](https://computer.servicesboats.com/servicesboatsblog/seo-analytics/consent-mode-v2-ga4-setup-guide-2026.html)
38. [Ecommerce A/B Testing: A Shopify Operator's Guide](https://www.blkdg.com/blog/ecommerce-ab-testing/)
39. [A/B Test Sample Size and Duration](https://henkanpartners.ai/en/insights/ab-test-sample-size-duration/)
40. [The AI Act's Transparency Rules: Article 50 and the August 2026 Compliance Date — AI Narrative Observatory](https://observatory.cooperate.social/ai/explainers/ai-act-transparency-obligations)
41. [UK cookie law: PECR rules and the Data Act changes](https://cookieconfirm.com/guides/uk-cookie-law/)
42. [CCPA compliance: CPRA, checklist and 2026 rules](https://trytrustable.com/ccpa-compliance)
43. [DOJ Extends Title II ADA Web Accessibility Rule Compliance Deadlines for State and Local Governments](https://www.consumerfinancialserviceslawmonitor.com/2026/04/doj-extends-title-ii-ada-web-accessibility-rule-compliance-deadlines-for-state-and-local-governments/)
44. [European Commission Adopts Digital Fairness Act Proposal](https://newsletter.digitalfairnessact.com/p/european-commission-adopts-digital)
45. [Digital Fairness Act - European Commission](https://commission.europa.eu/law/law-topic/consumer-protection-law/digital-fairness-act_en)
46. [EU Digital Fairness Act Proposal: What the Official Text Contains and What Changed From the Leaks](https://captaincompliance.com/news/eu-digital-fairness-act-proposal-official-text/)
47. [The European Accessibility Act and online stores: what it requires and who is exempt — Going Stellar](https://goingstellar.ro/research/european-accessibility-act-online-stores/)
48. [Accessibility (EAA 2025) for websites · Compliance Ratings](https://credibilidy.com/guides/european-accessibility-act-websites/)
49. [European Accessibility Act for E-Commerce Websites](https://anushkadahanayake.com/blog/compliance-accessibility/european-accessibility-act-ecommerce-websites)
50. [EU AI Act Omnibus Agreement — Postponed High-Risk Deadlines and Other Key Changes - Gibson Dunn](https://www.gibsondunn.com/eu-ai-act-omnibus-agreement-postponed-high-risk-deadlines-and-other-key-changes/)
51. [EU AI Act Digital Omnibus: What Changed in 2026](https://adeptiv.ai/eu-ai-act-digital-omnibus/)
52. [Cookie Consent Changes Under the Data (Use and Access) Act 2025 - New Exemptions and Higher Fines](https://www.policypros.co.uk/cookie-consent-changes-duaa-guide/)
53. [Data (Use and Access) Act 2025: what changes for UK small business websites](https://rhinehartstudio.com/guides/data-use-and-access-act-2025-website-changes/)
54. [UK Lets Some Analytics Cookies Run Without Consent (Feb 5, 2026)](https://bconic.com/resources/timelines/tracking/uk-cookie-consent-exceptions)
55. [1 BILLING CODE: 6750-01-P FEDERAL TRADE COMMISSION 16 CFR Part 465](https://search.ftc.gov/system/files/ftc_gov/pdf/r311003consumerreviewstestimonialsfinalrulefrn.pdf)
56. [585 Federal Trade Commission](https://www.govinfo.gov/content/pkg/CFR-2026-title16-vol1/pdf/CFR-2026-title16-vol1-part465.pdf)
57. [Five Stars, Zero Tolerance: FTC Turns Up Enforcement Under Consumer Review Rule](https://www.beneschlaw.com/insight/five-stars-zero-tolerance-ftc-turns-up-enforcement-under-consumer-review-rule/)
58. [DOJ Extends ADA Title II Website Accessibility Deadlines for Governmental Entities—But Litigation and Compliance Risks Remain](https://www.adatitleiii.com/2026/04/doj-extends-ada-title-ii-website-accessibility-deadlines-for-governmental-entities-but-litigation-and-compliance-risks-remain/)
59. [Do You Need a Cookie Consent Banner in Canada? The](https://cookiechimp.com/blog/the-complete-guide-to-consent-banners-in-canada)
60. [Cookie consent in Canada: PIPEDA and Law 25 rules](https://kukie.io/blog/pipeda-cookie-consent-canadian-websites)
61. [Quebec Law 25 (Bill 64): The Complete Cookie Consent and Privacy Guide for Publishers in 2026 - FlexyConsent](https://flexyconsent.com/blog/quebec-law-25-cookie-consent-guide/)
62. [Law 25 Quebec Cookie Banner & Consent Requirements](https://www.cookiehub.com/quebec-law-25)
63. [Canada PIPEDA & Law 25 Guide 2026: Consent & Quebec Rules](https://vucense.com/tech-guides/security-101/canada-pipeda/)
64. [llms.txt in 2026: who actually reads it (and why we shipped one anyway)](https://prufa.dev/blog/agents/llms-txt-who-actually-reads-it/)
65. [Global Privacy Control](https://en.wikipedia.org/wiki/Global_Privacy_Control)
