# Product — MVP, prioritization, product-market fit, metrics, feedback and onboarding (`mvp` · `prioritize` · `pmf` · `metrics` · `feedback` · `onboard`)

Use for those six commands, and inside `audit` / `boost` / `plan`. `product-audit.md` reviews the product as built; `features-mechanics.md` is the library of mechanics. This file is the *product-management* layer: what to build, in what order, how to know it works, and how to listen. Evidence tags and source keys: `sources.md`.

**Stage rule.** Pre-PMF the goal is one thing: a version a specific group uses repeatedly and would miss. Post-PMF the goal shifts to widening the fit without breaking it. Stage metrics follow Lean Analytics `[opinion: croll13]`: **Empathy** (is the problem real and acute?) → **Stickiness** (do they come back?) → **Virality** (do they bring others?) → **Revenue** (does the unit economics work?) → **Scale**. Pick the one metric that matters for the *current* stage and ignore the rest.

---

## 1. `mvp` — the smallest slice that answers the real question

**The question an MVP answers is not "can we build it?"; it is the one thing that must be true.** Name it first: *will this group use it twice? will they pay? does the core step work at all?* Then build the least that tests it. Law 5 (subtract) and rule 3 (build vs test) govern.

### Choose the MVP type by cost and risk
| Type | Use when | Example |
|---|---|---|
| **Build it (the build is the test)** | The slice is days of reversible work and the founder's peers live the problem | A script plus a page, handed to ten peers |
| **Concierge / manual** | The value is the outcome, and you can deliver it by hand to 5-10 customers | Do the task yourself, in a spreadsheet and email `[P]` (DoorDash began as a phone number and PDF menus) |
| **Wizard of Oz** | The UI should feel automated but a human is behind it | Humans fulfil behind a real front end (`cases.md`) |
| **Smoke test / pre-sell** | Building is expensive or slow; demand is the real unknown (`launch.md` §4b) | A page with a price and a deposit; a demo video `[P]` (Dropbox's 2007 demo video) |
| **Piecemeal** | Existing tools can be glued together | Forms + payments + email + spreadsheet |

Do not run a demand test for something a founder could ship by Friday. Do not ship a long build to find out something a pre-order would have told you.

### The one-page MVP spec (template: `templates/mvp-spec.md`)
1. **Problem in the customer's words** (their phrase, not yours) and **who gets it first** (named people or a named room).
2. **The job** and the single success moment (the "aha").
3. **The core flow in ≤7 steps**, ugly is fine.
4. **In scope / explicitly out** (the cut list is half the document).
5. **Fake-it list:** what is manual, hard-coded or stubbed on purpose.
6. **Risks:** run the risk gate if it touches money, health, minors, sensitive data, safety or others' IP (`risk-gate.md`); legal and safety work is *in scope*, not "premature".
7. **Success threshold and decision date, set before launch:** e.g. "7 of 10 use it twice in 14 days" → continue; "<3" → rethink the segment before the product (`growth.md` §7).
8. **Ship date.** Rule of thumb: if the solo build is much over two weeks, shrink it or sell first `[opinion: pg-essays]`.

### Output
Spec on one page, the cut list, the fake-it list, the first-user list, the threshold, and **Next move: `BUILD`** with the first slice named. Hand the engineering plan to `build`.

---

## 2. `prioritize` — rank what to do, cut the rest

Backlogs fail by listing everything with equal weight. Use the lightest method that forces a ranking.

- **Leverage ÷ effort** is the default (`features-mechanics.md`). For comparing many items use **ICE** (impact × confidence × ease) `[opinion: rice16]` or **RICE** (reach × impact × confidence ÷ effort). Scores are *conversation aids*, not truth: confidence inputs are guesses. Use at most three criteria; never average ten.
- **Risk-first ordering:** when cheap, do the item that tests the riskiest assumption before the polish. Dependencies and irreversibility change the order.
- **Opportunity Solution Tree** `[opinion: torres21]`: desired outcome → customer opportunities (needs, pains) → solutions → assumption tests. Use when you keep building features that do not move the outcome.
- **Kano** `[mixed: kano84]`: must-haves (absence hurts), performance (more is better), delighters. Don't polish delighters while must-haves are broken.
- **Now / Next / Later** roadmaps (outcomes by horizon, not dates) `[opinion: bastow]` are better than a dated feature list pre-PMF. Solo capacity guide: one big bet plus a couple of small fixes per cycle; six-week cycles with a cooldown work for some teams `[opinion: shapeup19]`.
- **Weight by who asked:** target-segment fit, revenue at stake, churn risk. The loudest voice is not the strongest signal (`feedback`).
- **Always produce a Stop list:** the things being worked on that should not be, and the things you will say no to.

### Output
Ranked top 3 with the reason each beats the next, a Now / Next / Later view, the **Stop list**, and what would change the order. Next move is `BUILD` the first item or `DECIDE` a trade-off.

---

## 3. `pmf` — do you have product-market fit?

**Fit is a pattern of behavior, not a feeling or a revenue number.** Revenue from ads, signups and press are not it.

### The tests (use the ones your stage supports)
1. **The disappointment survey** `[mixed: vohra18]`: ask people who used the product recently, "How would you feel if you could no longer use it?" (very / somewhat / not disappointed). **≥40% "very disappointed"** is the working benchmark (Sean Ellis; directional, from ~40+ respondents; meaningless before real active users). Segment the answers: the benchmark is for your *best-fit* group, and Superhuman improved by focusing on the high-expectation segment and building for the "somewhat" group's blockers (`launch.md` §4b).
2. **Retention curves flatten.** Plot cohort retention; fit looks like a curve that levels off above zero instead of decaying to nothing. Judge by cohort, not blended averages. Benchmarks by category vary widely; compare to your own earlier cohorts.
3. **Pull:** unprompted inbound, word-of-mouth share, customers asking when a feature ships, users complaining when it breaks.
4. **Payment with little push:** customers pay without heavy sales or discounting; B2B: net revenue retention above 100% and a payback you can fund (`unit`).
5. **Qualitative:** the "I would be really upset" interviews, and customers who built workflows around you.
Marc Andreessen's description is the felt version: you can feel when it is missing or arrived `[P]`.

### Verdicts
`NOT YET` (no recurring use; fix the segment or the core step) · `SIGNS` (a subgroup retains and pays; narrow to them and double down) · `FIT` (retention flattens, pull is real, economics work; shift to systematizing: `plan-check.md` §6). A segment can have fit while the whole market does not: **segment before you declare failure.** Don't scale paid acquisition into a leaky retention curve.

### Output
Verdict + evidence rung (`rate.md`), the one cohort or survey table that decided it, the one lever (segment / core step / pricing / onboarding), and the next move. If there are fewer than ~40 active users, say so and use the commitment ladder instead of the survey.

---

## 4. `metrics` — what to measure and how to instrument it

**Pre-PMF: a few numbers, read weekly.** A founder with a spreadsheet and ~100 users does not need a data stack (`ai-era.md` §3).

1. **North-star and inputs:** one metric that reflects delivered value (not signups): e.g. weekly active teams that completed X. Break it into 3-4 input metrics you can move (activation rate, frequency, retention, referral).
2. **Define activation** as a time-bound milestone that predicts retention (`growth.md` §1). Everything downstream needs this.
3. **Tracking plan (template: `templates/tracking-plan.md`):** 10-15 events pre-PMF, named *object_action* in past tense (`project_created`, `invoice_sent`, `subscription_started`), each with who/when/properties and *why it exists* (the decision it informs). Identify users consistently (anonymous → known); capture acquisition source (UTM) at signup.
4. **Weekly one-page dashboard:** acquisition by channel · signups → activation → week-1 and week-4 retention · revenue (MRR, new, churned) · cost (`cost`) · support load · the current experiment's number.
5. **Metric hygiene:** prefer *actionable* (cohorts, conversion, per-user) over *vanity* (cumulative signups, page views) `[opinion: ries11]`; check that the number can change a decision.
6. **Privacy by design:** no personal data in event properties; consent where required; retention limits; know whether your tool stores IPs; EU users may need consent for non-essential tracking (`legal`; not legal advice). Server-side event capture for money events (never trust the browser for revenue).
7. **Tools by criteria, not brand** (`tools.md`): cost at your volume, self-serve setup, consent handling, export, warehouse-free.

### Output
Chosen north-star + inputs, the event table (with the decision each informs), the dashboard sketch, the instrumentation code locations (`file:line` in a repo), and the first thing to look at next week. Next move: `BUILD` (instrument) or `DECIDE`.

---

## 5. `feedback` — turning requests, tickets and reviews into decisions

A feature request is a *symptom*; the job underneath is the requirement `[opinion: torres21]`. Triage like this:
1. **Collect** from support, DMs, calls, reviews, cancellation reasons, sales objections, community threads. Keep the *verbatim*, the person and the context.
2. **Classify:** bug · usability confusion · missing capability · pricing/packaging · not-our-customer. (Not-our-customer feedback is the most dangerous to obey.)
3. **Cluster by job** (what were they trying to do?) and **count by segment and revenue**, not by volume of noise. A rule of thumb: three independent mentions from the target segment, or one from a key account with a clear job, earns a look `[opinion]`.
4. **Decide per cluster:** fix now · build (→ `prioritize`) · explain (docs/onboarding) · decline (and say why) · park. Record the reason; declined ideas return.
5. **Close the loop:** tell the people who asked what you did. Cheapest retention and referral move there is (`retain`).
6. **Weekly cadence:** 30 minutes, same day each week, feeding `week`.

### Output
Theme table (theme · n by segment · jobs · decision), the top 3 decisions, a "stop obeying" list, reply templates for decline and ship, and the metric to confirm it worked. Never build the loudest request on reflex.

---

## 6. `onboard` — first-run design and the path to the aha

Onboarding is where retention starts: it primes the user and sets the first impression of the product's value `[opinion: igpack]`. Principles first, then patterns.

1. **Define the aha** (the activation event) and measure time-to-value. **Front-load it:** let a new user get a real result in the first minutes, before asking for anything (account, profile, permissions, payment) unless the product literally cannot work without it ("speed to dopamine" `[opinion: igpack]`; time-to-value benchmarks in `growth.md` §4).
2. **Value before sign-in** unless the product is account-based. Apple's review guidelines say apps without significant account-based features should let people in without a login `[strong: appreview]`; guest checkout wins in e-commerce (`growth.md` §6). Accounts-first is right when there is nothing to show without one (a bank).
3. **Reframe skipped steps by benefit.** Duolingo reportedly doubled the take rate of a placement step by renaming "take a placement test" to "check your English level", because "test" sounds like something you can fail `[test: igpack]`. Pattern: for a step people skip, name the benefit ("Build my plan" rather than "Complete questionnaire").
4. **Ask for permissions at the moment of need, with the reason.** System prompts for notifications and location are often one-shot (an iOS denial can't be re-asked; the user must go to Settings), so first show your own *soft ask* card explaining the gain and only fire the system prompt on yes `[strong: hig]`. Never ask on first launch before the user has seen value.
5. **Never a zero moment.** Empty feeds, "no results" and blank dashboards on day one kill trust: seed content, sample data, templates, a guided first action, or route to something that has content (cold-start problem: `[opinion: chen21]`). A marketplace with no supply should not show "0 results" (`igpack` lesson 7).
6. **Short, skippable, progressive.** Checklists average low completion (`growth.md` §4); use endowed progress (start the bar partly filled, which raises completion in lab and field studies `[mixed: nunes06]`); progressive profiling over a long form; one primary action per screen (`ux.md`).
7. **Cut what nobody uses.** If an onboarding step or feature has barely any use, remove it (`igpack` lesson 7; law 5).
8. **Copy what works.** Borrow established patterns and components from great products rather than inventing (Jakob's law, `ux.md`).
9. **Ask for the rating only after a win**, never during onboarding (store guidelines prohibit manipulating ratings; stores reject early prompts in practice `[mixed: appreview]`).

### Output
The first-run flow as numbered steps (screen, action, reason), the aha and its target time, copy for the 3 key screens, the permission soft-ask copy, the empty/zero states, events to instrument (`metrics`), and the first test: watch five new users do it unprompted on screen share (`design.md` §6 step 9). Next move `FIX`/`BUILD`.

---

## Anti-patterns
A 3-month MVP · building the roadmap a competitor has · averaging ten scores · "we have PMF" because revenue exists · tracking forty events and acting on none · treating every request as a requirement · a mandatory tour before any value · an empty state on day one · polishing delighters while must-haves are broken.
