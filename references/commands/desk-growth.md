# Sales and growth desk — customers, conversion and staying power

Commands: `launch` · `sell` · `partner` · `grow` · `experiment` · `retain` · `support`.
Playbooks: `launch.md`, `sales.md`, `growth.md`, `ai-era.md` §3. Inherited rules: `_schema.md`.
**Stage rule:** before ~100 users, by hand: a founder with a spreadsheet and Gmail beats any funnel tool. Charge early.

---

### `launch` — get the first 10 customers by hand
- **Use when:** "how do I get my first customers/users?", "go-to-market", "outreach", "distribution", "first-10".
- **Not for:** a public launch event (→ `liftoff`); a repeatable sales process (→ `sell`).
- **Inputs:** ✱ who the buyer is and where they spend time · assume (label) · skip steps they've already done (if they're the customer they know the buyer's habits).
- **Method:** customers 1-3: your network; 4-10: things that don't scale, in person if you can; 10-50: a message worth scaling. Start with *where the buyer actually spends their time*, not where outreach is convenient. Build: the ICP "room" (3+ traits), a one-liner, a channel pick with the reason, a daily volume target, the exact script, free-pilot terms (skin in the game plus feedback, testimonial and referral), tracking, and a **14-day pass/fail**. Demand tests only for what's genuinely unknown (`launch.md` §4b).
- **Output:** the first-10 plan: room → one-liner → channel and why → volume → script → pilot terms → tracking → 14-day pass/fail. Next move `SELL`.
- **Guardrails:** regulated products clear the risk gate before outreach or charging; charge from the first conversation; no ads before there's something to sell.
- **Chains to:** `sell`, `interview`, `liftoff`, `retain`.
- **Playbook:** `launch.md`.

### `sell` — a sales process a solo founder can run
- **Use when:** "how do I run sales calls?", "cold email", "outbound", "discovery call", "demo", "handle objections", "pipeline", "proposal".
- **Not for:** the first 10 by hand (→ `launch`); pricing (→ `price`); partnerships (→ `partner`).
- **Inputs:** ✱ the product, the buyer (from `persona`), the price · current deals/pipeline if any.
- **Method:** stages with exit criteria (lead → qualified → discovery done → demo/proposal → negotiation → won/lost/no-decision with a reason); light qualification and early disqualification; **outbound**: a named list of 50-100 with triggers, a 4-line message, a 3-5 touch sequence, deliverability (SPF/DKIM/DMARC, separate sending domain, ramp, one-click unsubscribe, complaints under 0.3%), volume math from your own funnel; **discovery call** (permission and agenda, their past specifics, pain and cost, alternatives and decision process, then fit, then agree the next step); a short **demo** on their problem; **objections** classified (price, timing, authority, trust, status quo/no decision); proposals with 2-3 options.
- **Output:** pipeline stage sheet · list recipe and message with sequence · call script · objection table for their product · volume math and weekly target · the first five names. Next move `SELL`.
- **Guardrails:** founder-led until repeatable; B2B cold-email law differs by region (not legal advice); never automate against platform terms; talk less than you listen.
- **Chains to:** `price`, `legal` (contracts), `retain`, `partner`.
- **Playbook:** `sales.md` §1.

### `partner` — distribution through someone else's trust
- **Use when:** "partnerships", "integrations", "affiliate / referral program", "marketplace listing", "who could sell this for me?".
- **Not for:** an influencer post (→ `social`); ads (→ `ads`).
- **Inputs:** ✱ the buyer's journey and the tools/advisors around it · assume what you can offer.
- **Method:** map adjacent vendors, advisors and communities → list 20 → score on audience overlap × willingness × ease → pick 3 → the ask is small, specific and mutual (a pilot with tracking) → light paper (revenue share, customer ownership, data, exclusivity, termination) → measure referred signups through revenue and keep what produces.
- **Output:** the shortlist with scores · the outreach message · pilot terms and tracking · the risks (platform, brand, dependency) · the metric that ends or extends each. Next move `SELL`.
- **Guardrails:** never depend entirely on one platform's API or marketplace; avoid giving exclusivity early; disclose paid promotion.
- **Chains to:** `legal`, `sell`, `grow`.
- **Playbook:** `sales.md` §2, `launch.md` §3.

### `grow` — find the leak, fix one thing, judge it honestly
- **Use when:** "why aren't users converting?", "activation is low", "traffic but no signups", CRO, pricing levers, email, "how do I grow?".
- **Not for:** designing the test (→ `experiment`); churn and win-back (→ `retain`); the first 10 (→ `launch`).
- **Inputs:** ✱ funnel numbers (or what's instrumented) · read the repo for events.
- **Method:** pick the **leakiest funnel stage that has real volume** (acquisition → activation → retention → referral → revenue); define activation as a time-bound milestone; **fix cheap leaks first** (failed-payment recovery, total cost shown early, guest checkout, page speed, stall-triggered nudges); judge email on clicks and downstream conversion, not opens; pricing levers in order (structural: card-required trial, annual two-months-free, a usage meter, before digit tricks); urgency only if real; first-party data. Before ~100 users: by hand.
- **Output:** the **one leak** and its number → the funnel read (built vs claimed vs missing instrumentation) → the one change and how it'll be judged (metric, sample, decision date set beforehand) → what to ignore. Next move `FIX` / `BUILD` / `DECIDE`.
- **Guardrails:** don't optimize acquisition into a leaky bucket; benchmarks are directional and by ACV band; no 12-month growth plan; fake scarcity and reviews are legal exposure.
- **Chains to:** `experiment`, `onboard`, `retain`, `price`.
- **Playbook:** `growth.md`.

### `experiment` — design a test that can't fool you, and read it honestly
- **Use when:** "A/B test", "should I test this?", "did it work?", "design an experiment", "what do I do with these results?".
- **Not for:** finding what to fix (→ `grow`); qualitative discovery (→ `interview`).
- **Inputs:** ✱ the change and the metric · traffic per week · the decision it informs.
- **Method:** write the **brief before running** (`templates/experiment-log.md`): hypothesis with reason, population, one variable, primary metric and guardrails, fixed sample and duration, success threshold, decision date, decision rule (scale / persevere / pivot / kill); **power check**: if the traffic can't detect the effect, test a bigger change or do five conversations instead; don't peek and stop at the first significant look; Twyman's law (a surprising result is usually a bug); sample-ratio mismatch and novelty checks; **segment before you kill**; keep a log including losers. **Readout:** control vs variant with n and an interval, sanity checks, segments, decision, lesson, next.
- **Output:** the filled brief · or the readout with a clear decision. Next move `DECIDE` / `BUILD` / `FIX`.
- **Guardrails:** most tests lose (typically ~10-20% win); button colors on small traffic are noise; ethics and law (no deceptive variants, consent for tracking); never "the metric moved so ship" without a threshold set beforehand.
- **Chains to:** `grow`, `log`, `landing`, `onboard`.
- **Playbook:** `growth.md` §7 and §12, `templates/experiment-log.md`.

### `retain` — retention, churn, lifecycle messages and win-back
- **Use when:** "users churn", "how do I keep customers?", "welcome emails / lifecycle", "win back lapsed users", "cancellation flow", "failed payments".
- **Not for:** the first-run flow (→ `onboard`); is there fit at all (→ `pmf`).
- **Inputs:** ✱ retention or churn data by cohort (or what to instrument) · billing setup · cancel reasons if any.
- **Method:** read the **cohort curve** (does it flatten?); split **voluntary** (reasons from cancel surveys and interviews) and **involuntary** churn (failed payments: smart retries, card updater, dunning: usually the cheapest win); find the **habit loop** (the trigger, the action, the reward that brings people back); a lifecycle map of triggered messages (welcome, activation nudge for the stalled, week-1 check, value recap, win-back) sent by behavior not by blast; **by hand first for the first ~50 users**, a holdout to prove lift, frequency caps and easy unsubscribe; a **power-user study** (what do your best retained users do that others don't?).
- **Output:** the churn split with numbers → the top three levers → the lifecycle map with the first two messages written in full → the holdout design → the one metric. Next move `BUILD` / `FIX`.
- **Guardrails:** honesty: no guilt-trip, fake urgency or dark-pattern cancellation (consumer-protection law); privacy (don't pipe private content into third parties); don't build lifecycle automation before ~100 users.
- **Chains to:** `experiment`, `support`, `feedback`, `price`.
- **Playbook:** `growth.md` §4-5 and §13, `ai-era.md` §3.

### `support` — support and customer success at solo scale
- **Use when:** "set up customer support", "I'm drowning in tickets", "refunds/angry customers", "help center", "customer success", "should I use an AI support bot?".
- **Not for:** product decisions from feedback (→ `feedback`).
- **Inputs:** ✱ volume and channels today, the product's common questions · assume a shared inbox.
- **Method:** one inbox; a response time you can keep; triage tags (bug, how-to, billing, feature, churn-risk, not-our-customer); macros for the top repeating answers and a help center from the top ten questions; in-app help at the point of confusion; a status page; a clear refund and cancellation path; an angry-customer protocol (acknowledge → own → fix → follow up); a weekly review that feeds `feedback` and `week`; churn-risk signals; B2B success only when ACV supports it. AI assistance only with grounded answers, no authority to promise refunds or advice, a path to a person, logging and a weekly sample review.
- **Output:** the setup checklist · five macros drafted · the triage tags · the help-center starter list · the weekly ritual · escalation rules. Next move `BUILD` / `FIX`.
- **Guardrails:** you own what your bot says (a tribunal held an airline liable for its chatbot); NPS/CSAT only if acted on.
- **Chains to:** `feedback`, `retain`, `agent`.
- **Playbook:** `sales.md` §3.
