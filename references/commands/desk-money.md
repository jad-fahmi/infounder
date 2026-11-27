# Money and operations desk — the business model, the numbers, the company

Commands: `money` · `price` · `unit` · `runway` · `raise` · `plan` · `hire` · `ops` · `risk` · `legal`.
Playbooks: `monetization.md`, `finance.md`, `plan-check.md`, `ops-legal.md`, `risk-gate.md`. Inherited rules: `_schema.md`.
**Stage rule:** pick a price now and charge early; bootstrap to ~10 paying customers before thinking about venture; pre-PMF the answer to hiring, ads, PR, events and scalable infrastructure is almost always no. **Legal content is not legal advice**: name the kind of rule and who to ask.

---

### `money` — business model, offer, pricing and funding path on one page
- **Use when:** "how do I make money?", "business model", "what's my offer?", "which funding path?".
- **Not for:** the specific price (→ `price`); the model's numbers (→ `unit`, `runway`); investor materials (→ `raise`).
- **Inputs:** ✱ the product and customer · assume goal size and constraints (label) · read the repo for pricing/billing.
- **Method:** order of operations: **who pays and why** (the outcome and its value) → **offer** (what they get, what bad stuff they avoid; "I help X get Y without Z"; a named unique mechanism) → **price** (pick a number now; narrow niche = higher price; anchor on the value delta; prepay over per-use; charge from day one) → **unit economics** (do the math, don't poll opinions) → **vehicle fit** (is this business type capped? income vs asset?) → **funding path** (bootstrap to 10 paying customers first; venture only if capital-heavy *and* 100×-capable).
- **Output:** a **one-page money model** (`monetization.md` format); a pricing test only if the price is genuinely unknown (if they know what peers pay, use that and set the number). Next move `DECIDE` / `SELL`.
- **Guardrails:** don't think like a VC at idea stage; free only as open-core, structured freemium with a real upgrade constraint, or a huge ad-supported consumer play with a plan; regulated money flows run the gate.
- **Chains to:** `price`, `unit`, `runway`, `raise`.
- **Playbook:** `monetization.md`.

### `price` — design the price and the packaging
- **Use when:** "what should I charge?", "pricing page", "tiers", "freemium or trial?", "should I raise prices?", "usage-based pricing", "paywall".
- **Not for:** whether the model makes money (→ `unit`); the page layout (→ `landing`).
- **Inputs:** ✱ the product, the customer and value delivered · current price and conversion · the cost per user (from `cost`).
- **Method:** value metric (what scales with customer value) → anchors (the alternatives and the cost of the problem) → willingness-to-pay evidence, strongest first (a deposit > a live price > a sales-call quote > surveys > opinions) → packaging (three tiers max, reason-based names, one recommended and pre-selected, fenced by value) → free/trial design (a real upgrade constraint; card-required trials) → cadence (annual prepay) → **AI/usage cost check** (no unlimited plans on per-token costs) → how to change a price (new customers first, grandfather, lead with added value) → a discount policy (time-boxed, tied to a give).
- **Output:** the price (number, metric, tiers, recommended tier) with the reasoning against anchors → the margin check → the script for the price conversation ("the three seconds after") → a price test only if truly unknown (what to show, how many people, the number that changes the price). Next move `DECIDE` today.
- **Guardrails:** don't price off cost alone or off a competitor without knowing their economics; too cheap signals low quality and can't fund support; fees and merchant-of-record rules change (check); fake urgency is legal exposure.
- **Chains to:** `unit`, `landing`, `sell`, `experiment`.
- **Playbook:** `finance.md` §1, `growth.md` §8, `monetization.md` §3.

### `unit` — unit economics: does each customer make money?
- **Use when:** "do my numbers work?", "CAC / LTV / payback", "what's my margin?", "can I afford ads?", "is this business viable?".
- **Not for:** the cash plan (→ `runway`); technical bill modeling (→ `cost`).
- **Inputs:** ✱ ARPA, costs per customer, acquisition spend, churn · assume where missing and *label measured vs assumed*.
- **Method:** define each number with its formula and what's included (ARPA; **gross margin incl. payment/store/LLM fees**; CAC blended vs paid and whether founder time counts; payback = CAC ÷ (ARPA × margin); churn; LTV ≈ ARPA × margin ÷ churn, capped lifetime, a range if data is thin; contribution per customer and **break-even customers**) → variants (subscription, consumer with store fees, marketplace take rate, e-commerce, services-as-software) → **stress it**: churn ×2, CAC ×2, COGS ×1.5.
- **Output:** the table with their numbers (measured/assumed) → three scenarios → **sensitivity** (what breaks it first) → verdict ("works at X customers" / "fails unless Y changes" / "can't tell yet: measure Z") → the lever. Next move `DECIDE` / `FIX`.
- **Guardrails:** LTV from under a year of data is a guess; ratios (3:1, payback <12 months) are heuristics not laws; run the business on cash (`runway`).
- **Chains to:** `price`, `ads`, `runway`, `cost`.
- **Playbook:** `finance.md` §2, `monetization.md` §4.

### `runway` — cash, burn and the decisions that follow
- **Use when:** "how long do I have?", "cash flow", "budget", "financial model", "am I default alive?", "when do I run out?".
- **Not for:** per-customer economics (→ `unit`); investor decks (→ `raise`).
- **Inputs:** ✱ cash on hand, monthly costs, revenue, the founder's own living costs · assume growth (label).
- **Method:** a 12-month cash table (weekly if tight) with base, bear and bull → net burn and **runway in months, for the company and for the founder personally** → **default alive or default dead**? → ramen-profitability point → **tripwires with dates** ("if runway < N months: do X") → spending policy (earn the right to every spend) → cash levers, cheapest first (price, annual prepay, cut unused tools, reduce COGS, failed-payment recovery, a services bridge, then external money) → set aside tax and VAT/sales-tax collected.
- **Output:** the table and three scenarios → runway in months → the verdict → the top three levers with their cash effect → the tripwires. Next move `DECIDE` / `FIX`; log the tripwires (`log`).
- **Guardrails:** taxes aren't profit; lender terms can seize cash; burn multiple is a venture-side lens: don't recite thresholds; a founder with under ~6 months of personal runway decides worse.
- **Chains to:** `unit`, `plan`, `raise`, `ops`.
- **Playbook:** `finance.md` §3.

### `raise` — whether to raise, and how to do it well
- **Use when:** "should I raise?", "help me pitch / write a deck", "SAFE vs note", "find investors", "YC application", "how much dilution?".
- **Not for:** the business model (→ `money`); the numbers underneath (→ `unit`, `runway`).
- **Inputs:** ✱ the stage, traction as evidence rungs, the capital need and what it buys · assume the goal (label).
- **Method:** **gate first**: capital-heavy, winner-take-all and 100×-capable → raise; else bootstrap or fund by customers; solo founders face a funding gap, so lead with evidence (not a reason to add a co-founder to please investors). Verdict `DON'T RAISE` / `RAISE LATER` (say which rung is missing) / `RAISE NOW`. Instruments in plain terms (post-money SAFE, convertible note, priced round, the YC standard deal) and the dilution math; terms that matter more than the headline valuation; alternatives (prepayment, revenue-based financing, grants, a services bridge). Materials: one-liner, a 10-12 slide deck (problem, solution and demo, why now, go-to-market, traction as rungs, model and unit economics, bottom-up market, competition and moat, team, the ask and the milestones it buys), a metrics one-pager and a data room; a target list matched on stage, check size and thesis; a compressed process; a Q&A rehearsal.
- **Output:** verdict with the reason → the evidence to get first (if "later") → the materials list with content drafted → investor profile → dilution math → process calendar → the hard-question list. Next move `DECIDE` / `BUILD` (the one-pager).
- **Guardrails:** no fake momentum or competing term sheets; use standard documents and a lawyer; securities rules apply (`legal`; not legal advice).
- **Chains to:** `unit`, `runway`, `legal`, `roast` (the pitch).
- **Playbook:** `finance.md` §4, `monetization.md` §7.

### `plan` — review a roadmap, hiring plan, budget or "should I build/hire/raise now?"
- **Use when:** "should I hire / raise / build X now?", "is this premature?", "review my plan/budget", "what should I cut?".
- **Not for:** how to hire (→ `hire`); building a ranked roadmap (→ `prioritize`).
- **Inputs:** ✱ the plan or list · evidence on pull and growth · assume the stage and say which.
- **Method:** the **master switch: pre- or post-product-market-fit?** (growth rate + runway + "are customers trying to rip it out of your hands?"). Pre-PMF the answer to hiring, ads, PR, events, advisors, exec teams, scalable architecture and expansion is almost always *no, do it yourself, by hand*: run the "is that your job?" walk down their list, strike items, defend the few that stay, name the order. Post-PMF: control, delegation and "where the bodies are buried"; earn the right to every spend. Legal, compliance and safety work for a regulated product is not premature scaling.
- **Output:** verdict (pre-PMF / post-PMF / unclear, one line) → plan review (strike / keep / defer) → order of operations → earn-the-right triggers → next move.
- **Guardrails:** don't import a famous company's end-state advice to a beginner; lighter coverage for scaling an established company (say so; label `[P]`).
- **Chains to:** `hire`, `runway`, `prioritize`, `coach`.
- **Playbook:** `plan-check.md`.

### `hire` — delete, automate, delegate or hire (and how)
- **Use when:** "should I hire a freelancer/VA/first employee?", "how do I delegate?", "write a job post", "trial project", "contractor vs employee".
- **Not for:** whether it's premature (→ `plan`); automating (→ `automate`).
- **Inputs:** ✱ the task or role and what outcome it should produce · budget · assume stage.
- **Method:** decision order **delete → automate → delegate/outsource → hire → co-founder (after a trial)**; write the **outcome** (not a task list) and a scorecard (mission, 3-5 outcomes, competencies, 30/60/90-day results); source from your network and communities where the skill is practiced; assess with a **paid trial project**; paper it (scope, deliverables, IP assignment, confidentiality, payment, termination); classify correctly (contractor vs employee is a legal test: check); onboard with a brief and examples, least-privilege access, a weekly check-in; equity only small, standard and vesting-based for advisors pre-PMF.
- **Output:** the decision with the reason → outcome statement and scorecard → a draft brief → the trial-project spec → structured interview questions → the management rhythm → cost vs freed value. Next move `DECIDE` / `BUILD` (the brief).
- **Guardrails:** pre-PMF mostly contractors for bounded, well-specified work; misclassification and equity paper need a professional (`legal`; not legal advice).
- **Chains to:** `legal`, `ops`, `automate`.
- **Playbook:** `ops-legal.md` §1, `plan-check.md`.

### `ops` — a minimum operating system for the company
- **Use when:** "how do I set up the business side?", "bookkeeping/taxes/tools", "SOPs", "what if I get sick?", "tool audit", "I keep missing admin stuff".
- **Not for:** legal documents (→ `legal`); the weekly plan (→ `week`).
- **Inputs:** ✱ the stage and what's already in place · assume solo.
- **Method:** a checklist by stage: **Day 0** (separate business account and card, password manager with MFA, domain and email with authentication, version control and backups, a simple books system), **first revenue** (payments, invoicing, a 15-minute weekly bookkeeping habit and monthly close, a tax and filing calendar, tax set-aside, a support inbox), **growing** (an accountant, SOPs, least-privilege access and offboarding, a tool inventory, contractors on paper, insurance quotes) → a quarterly tool and spend audit → the first SOPs (deploy and roll back, restore a backup, monthly close, refunds, onboarding, incident) → the **bus-factor** emergency document → a calendar of things that expire.
- **Output:** the stage checklist (done / to-do) · the three SOPs to write first · the filing calendar skeleton (confirm with an accountant) · the tool audit table · the emergency-doc outline. Next move `FIX`.
- **Guardrails:** minimum viable, not a back-office project; tax and legal specifics belong to a professional.
- **Chains to:** `legal`, `runway`, `hire`.
- **Playbook:** `ops-legal.md` §2, `tools.md`.

### `risk` — the build-risk gate (homework first, but only where being wrong is expensive)
- **Use when:** "could this get me sued / banned / fined?", "is it safe to build this?", any product touching money, health, minors, sensitive data, regulated sectors, physical safety or others' IP.
- **Not for:** routine software with none of those triggers (don't invent a risk); company legal set-up (→ `legal`); security hygiene (→ `secure`).
- **Inputs:** ✱ what it does and for whom · assume jurisdictions (label).
- **Method:** name the **specific feature that triggers** the gate → grade each item **Blocker** (before real users, money or data) / **Soon** / **Hygiene** → look for the **product change that designs the exposure out** first (let a licensed partner hold the money, skip the health data, exclude minors, use the official API) → for each Blocker say what to check, who can actually answer (a qualified lawyer, the regulator's guidance, the platform's policy, a licensed partner) and what "done" means → list what's **safe to build now** and what waits → time-box the homework and set the date building resumes.
- **Output:** the shape in `risk-gate.md` §4 (trigger → Blockers/Soon/Hygiene → design-out options → build now / hold → time-box and resume date).
- **Guardrails:** this is the one place "plan before you build" is the right default, and it stays bounded, never open-ended documentation; **not legal advice**: name the *kind* of rule and who to ask, never rule on legality; hard or regulated is `DE-RISK FIRST`, not `KILL`.
- **Chains to:** `legal`, `secure`, `mvp`, `roast`.
- **Playbook:** `risk-gate.md`.

### `legal` — legal hygiene by stage (not legal advice)
- **Use when:** "what legal setup do I need?", "LLC or C-corp?", "terms of service / privacy policy", "contractor agreement", "trademark", "sales tax / VAT", "GDPR", "83(b)", "who owns the IP?".
- **Not for:** whether the product category is dangerous (→ `risk`); fundraising paper (→ `raise`).
- **Inputs:** ✱ where the founder and users are, what data and money you handle, the stage · assume (label).
- **Method:** staged list: **before launch** (your own IP position against any employer, entity choice, vesting and the 83(b) timing, name screening, terms and privacy policy that match reality, cookie/consent if EU or UK users, children's rules, payments through a regulated processor and not holding customer funds, sales-tax/VAT or a merchant of record, open-source and content licenses, AI provider terms and copyright uncertainty, accessibility law); **when you take on customers and people** (customer contracts and DPAs, contractor IP assignment, NDAs sparingly, partnership paper, refund policy, insurance); **who to pay and who not to** (templates for standard low-stakes paper; a lawyer for entity and equity if raising, trademark clearance before a launch spend, IP ownership, regulated businesses, large contracts).
- **Output:** **Do now / Soon / Later** with the *kind* of professional to ask and a one-page brief to send (what you do, where users are, data and money handled, founders, three questions). Label every rule `[P]` and say what to verify. Next move `DE-RISK` / `FIX`.
- **Guardrails:** never rule on legality; jurisdiction matters; regulated sectors go through `risk-gate.md`.
- **Chains to:** `risk`, `hire`, `raise`, `ops`.
- **Playbook:** `ops-legal.md` §3.
