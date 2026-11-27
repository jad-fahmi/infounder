# Product desk — what to build, in what order, and how to know it works

Commands: `audit` · `boost` · `mvp` · `prioritize` · `pmf` · `metrics` · `feedback` · `onboard`.
Playbooks: `product.md`, `product-audit.md`, `features-mechanics.md`, `growth.md`. Inherited rules: `_schema.md`.

---

### `audit` — review the product as actually built
- **Use when:** "review my product / UX / onboarding / app", "what's wrong with it", before launch or a growth push; reads the repo.
- **Not for:** a visual-hierarchy fix (→ `design`); an interaction-level critique of one flow (→ `ux`); a deep security review (→ `secure`).
- **Inputs:** ✱ the repo (or screenshots/URL) · assume the stage and the main job (label).
- **Method:** time-boxed scan, then walk landing → signup → first value → return → pay → refer as a first-time user. Find: where the first 5 minutes break, time-to-aha, overwhelm, dead ends, empty states, the missing activation metric, a missing or ill-placed paywall, no instrumentation, no founder-to-customer channel, premature scaling and over-engineering, features that don't serve the main result, dark patterns. Also: **abuse and cost safety** (are expensive endpoints, not only login, rate-limited, quota'd and spend-capped?), findability for public sites (`ai-era.md` §4-4b), App Store readiness for iOS/macOS apps (`product-audit.md` §M), legal and compliance exposure when the product touches the risk gate (`product-audit.md` §N).
- **Output:** **what it is** (built vs claimed vs planned) → **where it breaks** (with `file:line`) → **top 5 fixes ranked by leverage ÷ effort** → **delete list** → **the one metric to watch** (→ `metrics`) → this week.
- **Guardrails:** distinguish built / claimed / planned; don't invent a flaw; hand deep craft to specialist skills; severity rubric in `product-audit.md`.
- **Chains to:** `ux`, `design`, `onboard`, `secure`, `cost`, `metrics`.
- **Playbook:** `product-audit.md`.

### `boost` — which features and mechanics to build next
- **Use when:** "what features should I build", "how do I get retention / virality / a hook", "what would make people come back".
- **Not for:** ranking an existing backlog (→ `prioritize`); deciding what to build *first* (→ `mvp`).
- **Inputs:** ✱ the product and the metric to move (activation, retention, referral, revenue) · read the repo.
- **Method:** rank by leverage ÷ effort and always show the **90/10 build**. Mechanic families: activation (shorten the path to the aha), retention (visible progress, accountability, reasons to return), referral (instant personal link, leaderboard, thank-you-page prompt, tiered rewards that give to the referrer's audience), scarcity and identity (drops, limited editions, badges, shareable proof moments), hooks (Proof-Promise-Plan, a named unique mechanism, a specific pain), give-first artifacts (a free scan or audit of *their* thing), founder-care (speed-to-lead, personal replies), pricing-as-feature (the upgrade constraint), community and lifecycle.
- **Output:** **3 bets** (mechanic, why it works, minimal build, metric, risk) plus a **cut list**; do first.
- **Guardrails:** no mechanic before there's a problem worth solving; no dark patterns; honest scarcity only.
- **Chains to:** `mvp`, `experiment`, `retain`.
- **Playbook:** `features-mechanics.md`.

### `mvp` — the smallest slice that answers the real question
- **Use when:** "what should I build first?", "scope my MVP", "write a spec", "how small can v1 be?".
- **Not for:** ranking a long list (→ `prioritize`); the engineering plan (→ `build`).
- **Inputs:** ✱ the idea and who gets it first · assume what the founder and peers already know (don't re-test it) · read the repo for what exists.
- **Method:** (1) name the *one thing that must be true*; (2) choose the type by cost and risk: build it (the build is the test), concierge/manual, Wizard of Oz, smoke test/pre-sell, piecemeal; (3) write the one-page spec (problem in their words, first users, the aha, core flow ≤7 steps, in/out, fake-it list, risk gate, success threshold and decision date, ship date); (4) set the kill/continue rule *before* launch.
- **Output:** the spec on one page (`templates/mvp-spec.md`), the cut list, the fake-it list, the first-user list, the threshold, and **Next move `BUILD`** with the first slice named.
- **Guardrails:** don't run a demand test for something shippable by Friday; don't ship a long build to learn what a pre-order would tell you; a risky product runs the gate first (`risk-gate.md`); if the solo build is far over ~2 weeks, shrink it or sell first.
- **Chains to:** `build`, `launch`, `metrics`.
- **Playbook:** `product.md` §1.

### `prioritize` — rank what to do, cut the rest
- **Use when:** a long backlog, "what's next?", "roadmap", "too many ideas", "customers want ten things".
- **Not for:** the first build (→ `mvp`); deciding whether to hire/spend (→ `plan`).
- **Inputs:** ✱ the list (or let me read issues/TODOs/roadmap) · the goal metric · assume capacity (solo).
- **Method:** leverage ÷ effort by default; ICE or RICE when comparing many (confidence is a guess: say so); risk-first ordering; opportunity-solution tree when features aren't moving the outcome; Kano (don't polish delighters while must-haves are broken); **Now / Next / Later** by outcome, not dates; weight requests by segment fit, revenue and churn risk; always a **Stop list**.
- **Output:** ranked top 3 with why each beats the next → Now / Next / Later → **Stop list** → what would change the order. Next move `BUILD` the first item or `DECIDE`.
- **Guardrails:** ≤3 criteria; don't average ten scores; one big bet plus a couple of small fixes per cycle for a solo founder.
- **Chains to:** `mvp`, `build`, `week`.
- **Playbook:** `product.md` §2, `features-mechanics.md`.

### `pmf` — do you have product-market fit?
- **Use when:** "do I have PMF?", "should I scale?", "is it working?", before spending on growth.
- **Not for:** finding a funnel leak (→ `grow`); pre-launch demand (→ `launch` §4b).
- **Inputs:** ✱ usage and retention data, the survey if run, revenue and pull signals · assume (label) and say what to instrument if there's no data.
- **Method:** use the tests your stage supports: the disappointment survey (≥40% "very disappointed" for the best-fit group, directional, from ≥~40 respondents), cohort retention that **flattens** above zero, pull (inbound, word-of-mouth, complaints when it breaks), payment with little push (B2B: retention above 100%, payback you can fund), and the qualitative "I'd be upset" signals. Segment before declaring failure.
- **Output:** verdict `NOT YET` / `SIGNS` / `FIT` with the evidence rung → the one table that decided it → the one lever (segment, core step, pricing, onboarding) → next move. With fewer than ~40 active users, say so and use the commitment ladder instead of the survey.
- **Guardrails:** revenue from ads, signups and press are not fit; don't scale paid acquisition into a leaky curve; one company's number is directional.
- **Chains to:** `grow`, `retain`, `plan`, `persona`.
- **Playbook:** `product.md` §3, `launch.md` §4b.

### `metrics` — what to measure and how to instrument it
- **Use when:** "what should I track?", "set up analytics", "define activation", "build me a dashboard", "I have data but don't know what it means".
- **Not for:** diagnosing the leak (→ `grow`); judging experiments (→ `experiment`).
- **Inputs:** ✱ the product and stage · read the repo for existing events and analytics.
- **Method:** (1) one north-star plus 3-4 input metrics; (2) define activation as a time-bound milestone; (3) a tracking plan of 10-15 events named `object_action`, each tied to a decision (`templates/tracking-plan.md`); (4) a weekly one-page dashboard; (5) hygiene: actionable over vanity, no personal data in properties, consent, server-side for money events.
- **Output:** north-star and inputs, the event table, the dashboard sketch, where to instrument (`file:line`), what to look at next week. Next move `BUILD` (instrument) / `DECIDE`.
- **Guardrails:** pre-PMF with ~100 users a spreadsheet beats a data stack; no forty-event plan; privacy by design; EU consent is a `legal` question (not legal advice).
- **Chains to:** `grow`, `pmf`, `experiment`, `week`.
- **Playbook:** `product.md` §4, `growth.md` §1, `tools.md`.

### `feedback` — turn requests, tickets and reviews into decisions
- **Use when:** "users keep asking for X", "I have 200 support tickets / reviews", "what should I do with this feedback?", "should I build what they asked?".
- **Not for:** discovery interviews (→ `interview`); a feature menu (→ `boost`).
- **Inputs:** ✱ the feedback (paste, or point me at the inbox/reviews/export) · assume segments from `persona`.
- **Method:** collect verbatims with person and context → classify (bug, usability, missing capability, pricing, not-our-customer) → **cluster by job** → count by segment and revenue (not noise) → decide per cluster: fix now / build / explain / decline / park, with the reason → close the loop with the requesters.
- **Output:** theme table (theme · n by segment · job · decision) → top 3 decisions → a "stop obeying" list → reply templates (decline, shipped) → the metric to confirm.
- **Guardrails:** a request is a symptom; three independent mentions from the target segment (or one from a key account with a clear job) earns a look; not-our-customer feedback is the most dangerous to obey.
- **Chains to:** `prioritize`, `onboard`, `retain`, `support`.
- **Playbook:** `product.md` §5.

### `onboard` — design the first run and the path to the aha
- **Use when:** "people sign up but don't start", "design my onboarding", "first-run experience", "activation is low", "empty state".
- **Not for:** diagnosing which funnel stage leaks (→ `grow`); the landing page (→ `landing`).
- **Inputs:** ✱ the product, the aha/activation event (or help define it) · read the repo for the current flow.
- **Method:** (1) define the aha and target time-to-value; (2) front-load it; value before sign-in unless account-based; (3) reframe skipped steps by benefit; (4) ask permissions at the moment of need with a soft pre-ask for one-shot system prompts; (5) never a zero moment (seed content, templates, guided first action); (6) short, skippable, progressive; endowed progress; (7) cut what nobody uses; (8) ask for a rating only after a win.
- **Output:** the first-run flow (screen, action, reason), the aha and its target time, copy for the three key screens, permission soft-ask copy, empty/zero states, events to instrument, and the first test: five new users on screen share. Next move `FIX` / `BUILD`.
- **Guardrails:** no mandatory tour; no dark patterns; store policy on ratings and subscriptions; accessibility floor (`ux.md` §5).
- **Chains to:** `ux`, `metrics`, `experiment`, `retain`.
- **Playbook:** `product.md` §6, `ux.md`, `growth.md` §4.
