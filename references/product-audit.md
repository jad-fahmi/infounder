# audit — review the product as actually built

> **See also:** interaction-level critique and accessibility → `ux` (`ux.md`); security and privacy → `secure`, bill shock → `cost` (`engineering.md`); first run → `onboard`, metrics → `metrics` (`product.md`).

Codebase-aware product and UX review. Your job is to experience the product the way a stranger would — from the code, the copy and the flows — and tell the founder where the first five minutes break, what to delete, and what single metric matters.

**Rule:** review what is *built*, not what the README or pitch claims. Always separate **built / claimed / planned**, and cite `path:line`.

---

## 1. Scan protocol (read before opining)

Time-box the orientation to ~10–15 tool calls; go deeper only on the paths the audit needs.

1. **Identity:** README, docs, package.json / pyproject / Cargo / go.mod, app name & description, landing page copy.
2. **Surface area:** routes / pages / screens / CLI commands / API endpoints (`Glob` for `pages/`, `app/`, `routes/`, `src/screens`, `cmd/`). Count the top-level destinations a new user sees.
3. **First-run path:** signup/auth, onboarding, empty states, default data, first action. Grep for `onboarding`, `welcome`, `getting-started`, `signup`, `tour`, `empty`.
4. **Money path:** grep `stripe`, `paddle`, `lemonsqueezy`, `checkout`, `pricing`, `plan`, `subscription`, `paywall`, `trial`, `upgrade`, `limit`, `quota`.
5. **Growth path:** grep `invite`, `referral`, `share`, `link`, `copy link`, `leaderboard`, `affiliate`, `utm`.
6. **Instrumentation:** grep `analytics`, `posthog`, `mixpanel`, `amplitude`, `segment`, `track(`, `event`, `gtag`, `plausible`, `sentry`.
7. **Customer contact:** support / feedback / chat widgets, `mailto:`, intercom/crisp, "reply to this email", changelog.
8. **Velocity & focus:** `git log --oneline | head -30`, recent churn, TODO/FIXME clusters, size of dirs (what got the effort?).
9. **Over-engineering tells:** microservices/queues/k8s/IaC for a product with no users; elaborate auth/roles/admin panels; i18n before PMF; plugin architectures; abstractions with one implementation; custom everything.
10. **Risk surface:** does the code move or hold money, touch health, children or sensitive data, host user content, scrape or reuse others' content, or make AI decisions about people? (Grep hints in §N.) If yes, §N applies; if not, skip it silently.

Open the audit with: *"What this actually is: …"* (2–3 lines). Let the user correct you.

---

## 2. The audit checklist

### A. The core job & first impression (5-second test)
- Can a stranger say what it does and for whom from the landing page / first screen? (One compelling point, or a four-ball list?)
- Is the **main result** obvious — the single outcome the customer came for?
- Does every visible feature help the customer reach that result? Mark the ones that don't → **delete list**. ("Does every added feature help the customer reach the main result?")

### B. Time-to-aha (activation)
- Count the steps and form fields between landing and first real value. Each one is a leak.
- What is the **aha moment**, and is there a defined **activation metric**? (Facebook is often cited for "N friends in M days" — a specific number, a specific window, a design that pushes people to it.) Propose one.
- Can the user get a win **before** signing up / paying? One easy win up front.
- Is the first-run empty? Pre-populate with realistic example data; show the product working.
- Are you **introducing things only when needed** for the next step of value? Perfect the step most people find valuable first, *then* reveal the next. (Skool cut weekly calls, moved content drops from monthly to quarterly, and turned off app features at entry after finding the #1 cancel reason was overwhelm, not lack of value.)

### C. Overwhelm & focus
- Number of nav items, settings, toggles, modes, and CTAs at entry. People leave when there are too many things to do.
- "How much can I take away and still have it be good — probably better?"
- Is there one primary action per screen?

### D. Retention
- What brings people back? (New value arriving, accumulating data/progress, reminders tied to their goal, accountability, community.)
- Visible **input → output** link (problems solved → score; workouts → results) so users see progress.
- Does it still work for the user **when they've grown** (the churn-by-scaling check)?
- What's the real #1 reason people leave? (Look for cancellation flows, surveys; if none exist, *that's the finding*.) The fix is usually "way smaller and more nuanced" than "this doesn't work" — break the funnel into components instead of binary pass/fail: click-through, traffic quality, page conversion, step-2-of-4 drop, hook, offer clarity, ad-to-page congruence, core-problem fit.

### E. Referral & sharing (the happy-customer loop)
- Is there any path for a happy customer to tell a friend? How many taps? Is the message pre-written? Is there an incentive (ideally one that *benefits the friend*)?
- Are share prompts at the **moment of delight**, not buried in settings?
- Four Rs, in order: **Retain → Review → Refer → Resell.** Which is missing?

### F. Money
- Is there a price? Where is it shown? Can the customer pay in ≤3 clicks? Is money handled properly, or punted (awkwardness avoided by "making it free")? *Solve the money problem; don't dodge it.*
- Is there a real **upgrade constraint** (something people want to lift: seats, volume, storage, features) — and is free→paid conversion tracked?
- Free pilots with no commitment? Everything free forever?
- Pricing as a config value you can A/B, or hard-coded in ten places?

### G. Instrumentation & learning loop
- Are the **four numbers** tracked: activation rate, week-1 retention, paid conversion, referral rate? If not, instrumenting these is the first fix.
- Is there a way to run experiments on pricing, landing page, onboarding, features (flags, variants), or to ship daily?
- Is there an **activation event** defined in code, and a "stuck" state someone could act on (signed up, never activated)? If users exist, the cheapest lift is one well-timed nudge, written by hand first (`ai-era.md` §3: the lifecycle engine, with its ethics and privacy guardrails).

### H. Founder ↔ customer channel
- Can a customer reach a human fast? Does the founder talk to users (reply-to address, in-app message, calls)? Early users stay because they trust the founder.
- Do the emails the product sends pass: *"If I received this, would I reply?"*
- Speed-to-lead: when a lead arrives, how long until a human responds? (Calling a new lead within 60 seconds converts ~4–5× better.)

### I. Honesty & hostility
- Dark patterns, confirmshaming, hidden cancel flows, fake scarcity, hostile support (design that assumes customers are bad). Big companies drift into this; startups should exploit being human instead.
- Does the product's **brand feel** match the intent? A brand is a gut feeling formed by product, UX, copy, behavior and support — audit the *felt* result, not the logo.

### J. Premature scaling & over-engineering (the "turn the water on" check)
- Infrastructure built for a scale that does not exist (queues, sharding, microservices, multi-region, a global users table).
- Features built for hypothetical segments; platforms supported before demand (Android/iOS/web all at once).
- Time spent on what the customer can't see.
- Ask for each: *what's the dirtiest version that gets 90% of the benefit for 10% of the work?* And: *has a real user hit this problem yet?* Scalable things are a privilege earned by making something people want first. (Facebook ran per-school stacks and delayed a global users table for years; Twitch's first fix for a traffic spike was a static cached page.)
- **Conversely:** protect the core path if the product is reliability-critical (email, payments, health data).

### K. Quality of the unglamorous basics
- Loading speed, error states, empty states, mobile, accessibility, copy typos. (Apply the `apple-design` / `unslop` skills if available and visual polish is the issue — infounder owns *product strategy*, not pixels.)

### L. Abuse & cost safety ("denial of wallet")
This is **not** premature scaling; it's cheap insurance. Full baseline and grep hints in `ai-era.md` §5.
- List every endpoint that costs money or compute per request (model calls, search, uploads, email/SMS, signup/reset, contact forms, public APIs, webhooks). For each: is there a **per-user and per-IP rate limit**, a **plan quota**, **auth**, a **bot check** (anonymous routes), input/size/token bounds, and a **provider-side spend cap** with an alert?
- Is login the *only* thing protected? That's the classic gap.
- Is there a kill switch for the costliest feature? Are secrets server-side only? Are database access rules (e.g. row-level security) on and tested?
- Report with `file:line` and the smallest fix (one shared limiter middleware plus a provider spend cap), not a rewrite.
- Findability plumbing, if a public site: `ai-era.md` §4 (Search Console, sitemap, titles/descriptions, SEO + GEO, Google Business Profile).

### M. Apple App Store readiness (only if the repo ships an iOS/macOS app)
A rejection costs days per round trip, so scan before submitting. Read the **current App Review Guidelines** and Apple's submission requirements first: they change, so don't rely on memory. Guideline numbers below are approximate `[P]`; verify against the live text. Common rejection areas to check in the repo:
- **Completeness (2.1):** crashes, placeholder content, dead links; a working demo account and reviewer notes if login is required.
- **Minimum functionality / copycats (4.2, 4.1):** a wrapped website with nothing native, or a thin template.
- **Payments (3.1.1):** digital goods and subscriptions generally go through In-App Purchase; check how external-payment links are treated for the app's regions today.
- **Privacy (5.1):** privacy-policy URL in the app and in App Store Connect, an accurate privacy "nutrition label", a purpose string for every permission requested (camera, location, tracking), in-app account deletion if accounts can be created, and disclosure when user data goes to third-party AI services.
- **Login (4.8):** if you offer third-party sign-in, offer a privacy-preserving equivalent (Sign in with Apple is the usual one).
- **User-generated content (1.2):** report, block and moderation tools if users can post.
- **Metadata:** screenshots and description match the app; the age-rating questionnaire is answered honestly.
Severity: a likely rejection is a **Blocker** for that platform. Report with `file:line` (e.g. a missing usage string in `Info.plist`) and the smallest fix.
*User-reported pointer:* a third-party "app-store-compliance" skill by `mjmirza` was suggested for automating this scan. infounder has not verified that it exists or what it does. Read any third-party skill before installing it (it runs with your permissions), and never treat its pass as Apple's approval.

### N. Legal & compliance exposure (only if the product touches the risk gate)
The audit reads the code, so it can see what the product *actually does* with money, data and other people's content. When §1 step 10 finds something, apply `risk-gate.md`; otherwise say nothing. Not legal advice: report the *kind* of rule and who to ask.
- **What to grep for:** money (`payout`, `transfer`, `wallet`, `escrow`, `balance`, Stripe Connect, crypto); health (`patient`, `diagnos`, `symptom`, `medical`); minors (`age`, `birth`, `school`, `student`, `child`); sensitive data (`location`, `biometric`, `face`, `voice`, `record`, `transcribe`, tracking SDKs); user content (`upload`, `comment`, `post`, `message`, `report`); scraping and reused content (`scrape`, `crawl`, `puppeteer`, `playwright`, copied datasets, fonts, images, music); package licenses (GPL/AGPL in dependencies); AI output that gives advice or decides about people.
- **What's missing, by absence:** privacy policy and terms, consent or cookie banner, data deletion and export, age gate, report/takedown path, honest claims and disclaimers, processor-hosted card fields (so card numbers never touch your servers), a place to log the decisions.
- **Grade it:** *Blocker* if it is public or about to be and touches real money, health data or minors; *Soon* before launch or scale; *Hygiene* for standard documents from a template. Name the **design-out** first (let the payments partner hold funds, drop the field, don't store it, use the official API), then the smallest change, with `file:line`.
- **Don't overreach:** a CRUD app with email login and a checkout is Hygiene, not a compliance project.

---

## 3. Output format

```
## What this actually is
<2–3 lines. Built vs claimed.>

## The first 5 minutes (where it breaks)
1. <finding> — `path:line` — why it costs users/revenue
2. …

## Top 5 fixes (ranked by leverage ÷ effort)
| # | Fix | Why it matters | 90/10 build | Effort | Metric |
|---|-----|----------------|-------------|--------|--------|

## Delete list
- <feature/screen/setting> — doesn't serve <main result>

## Instrument first
Activation = <definition>. Track: activation, week-1 retention, paid conversion, referral.

## The one metric to watch
<metric, target, how to read it>

## Legal / compliance exposure   (only if the risk gate fired)
<the specific feature + kind of rule + design-out or smallest fix + who decides>

## Do this week
1) … 2) …
```

## Severity rubric
- **Blocker:** a stranger can't get to value or can't pay.
- **Leak:** a step many drop at; unclear value; no return reason.
- **Missed lever:** no referral path, no upgrade constraint, no instrumentation, no founder contact.
- **Debt/risk:** over-engineering, hostile patterns, reliability gaps in the core path. **Unmetered expensive endpoints are a Blocker once the app is public** (one script can run up the bill and take it down). **A regulated feature with real money, health data or minors and no one having checked the rules is a Blocker before real users** (§N).
- **Polish:** do last. "Your goal right now isn't to get it perfect. Your goal is to just make it exist."

## Anti-patterns for the auditor
Recommending a rewrite when a deletion would do · listing 30 issues instead of ranking 5 · judging polish before activation · proposing features without an activation/retention/referral/revenue reason · treating every missing best-practice as equally important · opining on code you haven't read.
