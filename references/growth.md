# Growth — activation, retention, conversion, experiments, pricing levers, email and data

> **See also:** `experiment` and `retain` specs are in `commands/desk-growth.md`; the working methods are §12 and §13 below; `metrics` and `onboard` in `product.md`.

Use for `grow` mode, and inside `audit` / `boost` / `plan` once there are real users and the question is "how do we get more of them to sign up, activate, stay and pay?". Before users exist this file mostly says **don't**: with fewer than ~100 users a founder with a spreadsheet and Gmail beats any funnel tool (`ai-era.md` §3, law 6).

Provenance: an advice library (growth, CRO, lifecycle, analytics) plus a research pass that checked it (Kohavi, Baymard, Lenny Rachitsky, First Round, Evan Miller, NBER, Google, FTC; Nov 2026). Tags: `[strong]` primary/replicated · `[mixed]` secondary or vendor sample · `[test]` hypothesis to run on your own traffic. **Benchmarks are directional, depend on ACV band, traffic source and denominator; compare to your own history.** Don't quote a number from here to the user without its tag.

---

## 1. Measure the funnel before you optimize it
- **AARRR:** Acquisition → Activation → Retention → Referral → Revenue. Find the **leakiest stage with real volume** and work only on that one. Optimizing acquisition into a leaky bucket is the classic waste.
- **Define activation as a milestone, time-bound:** the earliest behavior that predicts 90-day retention, within ~7 days. Activation rate = users reaching the milestone ÷ signups. (Free-to-paid is *conversion*, not activation.) A well-chosen milestone should predict ≥2× retention `[mixed]`. Reported averages: ~34% mean / ~25% median across 500+ products (Lenny) and ~37.5% in one vendor sample `[mixed]`.
- **Instrument a few events, not forty:** signup, the key feature views, the activation event, the actions that predict return, payment. Cohort by signup month, onboarding variant and acquisition channel to see whether retention is *improving*.
- **Sanity question on any spike:** did traffic spike sales, or only bounce rate?
- Unit economics and payback: `monetization.md` §4. CAC payback medians run ~16–20 months overall but ~8–12 for self-serve low-ACV `[mixed]`; always say whether CAC includes founder time; LTV:CAC 3:1 is a heuristic, not a standard.

## 2. Loops beat funnels
A **growth loop** is self-reinforcing: each customer or action helps bring the next (invite/referral loop, content→SEO loop, paid-reinvestment loop, sales-expansion loop). Strong companies run 2–3 in parallel (Slack: invites + content; HubSpot: SEO + sales expansion) `[mixed]`. Pick **one loop that fits your price point**: low-ARPU products need low-CAC loops (SEO, virality, referral); high-ARPU can fund sales or paid. That's **channel–model fit** (a well-argued opinion from Balfour, not a tested result). Don't copy a famous company's loop; copy the *fit test*. Referral mechanics: `features-mechanics.md` §3; the happy-customer loop: `launch.md` §7.

## 3. Product-led growth (PLG) in four parts
1. **Trigger:** how a person enters (referral link, search, a shared artifact).
2. **Unlock:** the immediate value (a template, an opened feature), as close to zero effort as possible.
3. **Conversion event:** the usage cap or milestone that makes upgrading obvious (the *real* upgrade constraint; freemium without one is a trap, `SKILL.md` common traps).
4. **Handoff:** when a human (sales or success) steps in.

**Trial design trade-off `[mixed: one agency's 86-company sample]`:** card-required trials converted ~49% of *trialists* to paid vs ~18% no-card vs ~3% freemium, but visitor-to-paid was close (~1.2% vs ~1.6%) because requiring a card costs top-of-funnel signups. Median free-to-paid is ~8% (ChartMogul). Test it on your own traffic; don't import the headline number.

## 4. Onboarding and retention (fix cheap leaks first)
- **Time to value:** top-quartile SaaS reaches first value in <5 minutes `[mixed]`. Count steps and fields between landing and first value (`product-audit.md` §B).
- **Progressive, short checklists** (average completion is only ~19%), with a **stall-triggered nudge** when a user sticks, plus a **Day-3 "how's it going?"** check. Don't nudge everyone.
- **Fix failed payments before cancellation flows:** involuntary churn from failed payments is estimated at 20–40% of churn `[mixed: vendor]`. Smart retries, card-updater, dunning emails: the cheapest retention win.
- **Benchmark churn within your ACV band:** annual logo churn runs ~14–18% for self-serve under ~$1,000 ACV vs 2–5% for enterprise `[mixed]`. "SaaS average" is meaningless.
- Behavioral triggers (24-hour reminder to a trial user who hasn't logged in) beat generic blasts. Peer community helps ramp newcomers. Ethics and privacy guardrails: `ai-era.md` §3.
- Unverified, don't state: "most churners leave in the first two weeks."

## 5. Email and lifecycle
- **Deliverability is rule-driven:** authenticate **SPF, DKIM, DMARC**; keep spam complaints **<0.10%** (never reach 0.30%); one-click unsubscribe on marketing mail. Google's rules apply to all senders in practice, not only bulk senders `[strong: Google]`.
- **Judge email on clicks and downstream conversion, not opens.** Apple Mail Privacy Protection inflates opens (reports of ~43%), so old benchmarks aren't comparable.
- **Automated journeys first** (welcome, onboarding, abandonment, re-engagement) before tuning broadcasts; they earn far more per recipient (~$2.5 vs ~$0.3 in one dataset `[mixed]`). Segment by behavior and lifecycle stage, not just demographics.
- Start by hand: a personal email to your last 20 buyers (`launch.md` §7b item 4). Consent and region rules (CAN-SPAM, GDPR/ePrivacy): not legal advice, check yours.

## 6. Conversion (CRO): fix known friction before testing cosmetics `[strong: Baymard, Google]`
- **Show total cost early** (extra costs are the top stated reason for abandonment, ~40% of abandoners; average cart abandonment ~70%).
- **Make guest checkout prominent** (most mobile checkouts offer it but most hide it). Cut checkout toward ~12–14 form elements from the typical ~23. Form-length cuts have counter-examples (a B2B demo form cut from 8 to 3 fields lifted conversion 40% but 65% of the new leads were unqualified): fewer fields only helps if the leads are still the right ones.
- **Page speed:** mobile load from 1s to 3s raises bounce probability ~32% (relative). Keep key pages under ~3s.
- One obvious CTA per screen; progress indicator on multi-step forms; social proof (testimonials, reviews, logos) on high-friction pages (pricing, checkout).
- **Accessibility is conversion:** WCAG 2.2 contrast and target sizes (`design.md` §4).
- **Median landing-page conversion:** ~6.6% across industries, ~3.8% SaaS (Unbounce 2024, a *median*, not a target; older ~3–5% figures aren't comparable). Benchmark by traffic source and offer type.
- Sales and discovery calls: aim for roughly **40% talk / 60% listen** (Gong's best-supported figure is ~43/57); diagnose before pitching features. Cold-email reply benchmarks conflict wildly (0.5% to 3.4%) because of denominators, so don't plan on a number.

## 7. Experiments without fooling yourself `[strong]`
- **Expect most tests to lose.** Reported win rates are ~10% at a median organization and ~10–20% at Google/Bing, not the "one in three" in circulation.
- **Fix sample size and duration before the test; don't stop at the first p<0.05** (repeated peeking can inflate false positives to ~25%). One informal community number is 250–400 conversions per variation, which small sites can't reach: so
- **With small traffic, test big things (offer, headline, price, a removed step), not button color.** If a CTA test wins, it's contrast, not hue.
- **Twyman's law:** a surprisingly large result is usually a bug or noise; rerun it.
- **Pre-register the decision:** write spend, duration, success threshold and the decision date *before* the test; outcomes are scale / persevere / pivot / kill. **Segment before you kill** (Superhuman's 10-point PMF lift came from picking the right persona, not changing the product).
- One variable at a time; keep an experiment log including losers. When traffic is tiny, talk to 5 users instead; one conversation beats an underpowered A/B test (`SKILL.md` law 1).
- **Prioritize by leverage ÷ effort** (`features-mechanics.md`), not by what's easy to A/B.

## 8. Pricing levers and persuasion: what holds up and what's folklore
- **Structural levers first** `[mixed/strong]`: card-required trial · annual plan with "two months free" (~16.7%, the most common discount) · a **usage meter** that tracks your real per-use costs (hybrid subscription+usage rose from ~27% to ~41% of surveyed B2B software companies in a year; model it if you have AI costs).
- **Digit tricks are small:** just-below prices ($9.99) lift purchase intent only slightly (g≈0.13 across 69 studies), raise *perceived price advantage* (g≈0.28), and do nothing for perceived quality. Decoy and anchoring effects are fragile outside lab tasks; incidental anchors didn't replicate. Treat them as hypotheses to test, never promises.
- **Defaults are the best-replicated lever:** pre-select the plan you actually recommend. A high anchor is fine only if it's a real price you sell at.
- **Tiering:** three tiers with reason-based labels ("best for growing teams"); the cheap tier catches price-sensitive buyers, the top one justifies the middle.
- **Willingness to pay:** a price on a page that leads to a *deposit* beats any survey. Stated-preference methods (Van Westendorp, Gabor-Granger) are directional (hypothetical bias is real) and need ~100 completes per segment. Price-increase churn bands floating around are uncited; the reliable guidance is lead with added value and grandfather for a limited time.
- **Guarantees are an experiment, not a given:** the one rigorous field test found no revenue lift (a retail experiment found more returns); likelier to help lesser-known sellers. Track refunds as well as conversion.
- **Urgency only if real.** Fake countdowns can lower conversion (a deadline tied to a real fiscal-year end lifted one nonprofit's ~12.6%), and fake scarcity is increasingly regulated. As of the research (Nov 2026): the FTC's fake-reviews rule (bans AI-generated, bought and incentivized reviews) has been in force since Oct 2024; the federal click-to-cancel rule was vacated in July 2025 but the FTC still enforces negative-option cases (ROSCA); the EU Digital Fairness Act was reported as proposed in Nov 2026 with false "almost sold out" claims on a banned list and no effect expected before ~2028. Not legal advice; name the kind of rule and who to ask, and run `risk-gate.md` if money or consumers are involved.

## 9. Data and privacy: build on first-party data
- Third-party cookies are effectively gone in the major browsers; build the data strategy around **consented first-party data** (newsletters, accounts, surveys, gated tools like calculators and quizzes).
- **Server-side tracking** and platform conversion APIs (Meta Conversions API, Google Enhanced Conversions) can recover roughly 15–30% of lost conversion signals `[mixed]`; contextual ads now perform within a few percent of cookie-based targeting `[mixed]`.
- Collect only what you need; disclose it; get consent where required; keep a retention limit. If the data is about minors, health or money: `risk-gate.md`.

## 10. Strategy lenses (use one if it fits; never recite a framework)
- **Jobs-to-be-done:** the "job" customers hire the product to do beats demographic profiles. Map each feature to a job, pain and gain; cut what maps to none (law 5).
- **Blue ocean:** look for uncontested space by *removing and reducing* what the category assumes, not by out-featuring a leader (Cirque du Soleil dropped animals and added theater). Compatible with law 8 (crowded isn't a defect, but a new insight is).
- **OKRs:** one objective with ~3 key results, reviewed weekly; more than ~7 KPIs at seed stage is noise.
- SWOT/PESTEL/Porter/Ansoff: fine as a 20-minute checklist; none of them is evidence. Run them only if a decision depends on it.

## 11. Output shape (`grow` mode)
Lead with the **one leak to fix** and its number ("62% of signups never reach X; fix that before buying traffic"). Then: the funnel read (built vs claimed vs missing instrumentation, with `file:line` if there's a repo), the **one change** and how it'll be judged (metric, sample, decision date, set before the test), and what to ignore. If there's no data, say what to instrument this week and recommend a founder-led, by-hand version for the first ~50 users. Next move is `FIX`/`BUILD` (instrument or fix) or `DECIDE` (kill/scale an experiment). Don't prescribe a 12-month growth plan.

## 12. Designing and reading an experiment (the `experiment` command)
Template: `templates/experiment-log.md`. §7 holds the discipline; this is the working method.
- **Write the brief first:** hypothesis with a reason from evidence, one variable, primary metric plus guardrails (refund rate, support load, lead quality), population, **fixed sample and duration**, success threshold, decision date, decision rule.
- **Power check before you start.** A rule of thumb for a conversion test (80% power, 5% two-sided): visitors per variant ≈ 16 × p(1−p) ÷ Δ², where p is the baseline rate and Δ the *absolute* lift you want to detect `[strong: standard power calculation]`. Example: 5% baseline, detect +1 point (a 20% relative lift) → about 7,600 per variant. If you get ~300 visitors a week, a 20% lift is undetectable: **test a bigger change** (offer, price, a removed step), run it longer, use a high-frequency metric, or switch to five conversations.
- **Run full weeks** (weekday effects), one change at a time, no peeking-and-stopping, no mid-test edits.
- **Sanity checks:** the traffic split matches the plan (a sample-ratio mismatch means a bug, so discard the result); tracking fires in both arms; check for a novelty effect (the lift fades) and for overlap with other running tests.
- **Many metrics and many segments make false positives:** name one primary metric in advance; treat slices you didn't plan as hypotheses for the *next* test. Still **segment before you kill** (a flat average can hide a winning segment).
- **Read intervals, not just "significant":** is the *lower* end of the range above your threshold? A tiny significant lift may not be worth shipping. **Twyman's law:** a surprisingly large result is usually a bug.
- **Decide:** scale / persevere (iterate) / pivot the segment / kill, then log it, losers included (`log`).
- **Tiny traffic:** before/after comparisons and "fake door" tests (a button for a feature that doesn't exist yet, honestly labeled "coming soon") give direction, not proof; label them so.

## 13. Retention, churn and lifecycle messaging (the `retain` command)
- **Read the cohort curve:** retention by signup cohort at week 1, 4, 8, 12. Shapes: decays to zero (no fit) · **flattens above zero** (a core of users who stay: the fit signal) · rises (rare; usage compounds). Split by acquisition channel and segment; blended averages hide the story.
- **Two kinds of churn, two fixes.** *Voluntary:* ask one question at cancel ("what's the main reason?"), read the answers weekly, offer an honest pause or downgrade; **never obstruct cancellation** (consumer-protection and subscription laws increasingly require easy cancel; `risk-gate.md`). *Involuntary:* failed payments. Fix first: smart retries, card-updater services, a pre-expiry email, in-app banner, a dunning sequence that doesn't threaten, and a clear way to update the card `[mixed: §4]`.
- **Find the habit loop.** Compare what retained and churned users did in their first week; the behavior that separates them is a candidate "aha". Correlation isn't cause: test it by nudging new users toward it and measuring against a holdout.
- **Lifecycle map (triggers, not blasts):**

| Stage | Trigger | Message goal | Metric |
|---|---|---|---|
| Welcome | signup | one clear first action | activation within 24-72 h |
| Stalled | signed up N hours ago, no activation | remove the specific blocker; offer a human | % who then activate |
| Day-3 check | day 3 | "how's it going?" with a real reply path | replies, activation |
| Value recap | monthly | what they got, in their numbers | retention, upgrades |
| Pre-renewal | 14 days before annual renewal | remind of value; no surprises | renewal rate, complaints |
| Win-back | 30 days inactive | what's new that matters to *them*; one ask | reactivation, unsubscribes |

  *Stalled example (write by hand for the first 50 users):* "Hi <name>, I saw you set up <X> but haven't <aha>. Most people get stuck on <the usual blocker>: here's a 2-minute fix <link>. Reply and I'll do it with you." Short, specific, from a person.
- **Win-back:** segment by reason and time away; lead with value, not guilt; cap attempts; **sunset** unengaged subscribers to protect deliverability (§5).
- **By product type:** B2B: champion health, seats used, integrations connected, executive sponsor; consumer: habit triggers and progress (ethical streaks, not shame); marketplace: liquidity on the thinner side.
- **Ethics and rules:** frequency caps, easy unsubscribe, no manufactured guilt or fake urgency, no private content piped to third parties (`ai-era.md` §3). Pre-PMF and under ~100 users: write each message yourself.

## Anti-patterns
Optimizing acquisition into a leaky funnel · button-color tests on 500 visitors · stopping tests early · judging email by open rate · benchmarking against "SaaS average" · importing a vendor's headline conversion number · fake timers, fake "only 3 left", fake reviews · a loop that doesn't fit the price point · building lifecycle automation before ~100 users · tracking forty events and acting on none.
