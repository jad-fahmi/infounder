# Finance — pricing, unit economics, cash and fundraising (`price` · `unit` · `runway` · `raise`)

Use for those four commands, and inside `money` / `plan` / `roast`. `monetization.md` is the one-page money model (who pays, offer, price, unit economics, vehicle, funding path); this file is the *working-level method* for each number. Evidence tags and source keys: `sources.md`. All figures in worked examples are illustrative, not benchmarks.

**Stage rule (laws 6-7).** Pick a price now and charge early; a number beats a debate. Before ~10 customers the unit-economics model is a sketch to find impossibility, not a forecast. Raise only if the business is capital-heavy and winner-take-all (`monetization.md` §7).

---

## 1. `price` — design the price and the packaging

### Order of work
1. **Value metric:** what *scales with the value the customer gets*? Seats, usage (messages, jobs, minutes), outcomes (resolved tickets, leads), projects, or a percentage of revenue. A good metric is easy to understand, grows when the customer succeeds, and tracks your own costs `[opinion: ramanujam16]`. Seat pricing remains common; usage and hybrid models are rising with AI; **outcome-based pricing is real but narrow** (strongest where an outcome is observable and attributable, like a resolved support conversation) `[mixed: bain25]`.
2. **Anchors:** what the customer does today and what it costs them (money, hours, errors), what rivals charge (`scout`), and the value of the result. Narrower niche, higher price (`SKILL.md` law 3).
3. **Evidence of willingness to pay, strongest first:** a deposit or pre-order > a live price on a real page > a quote in a sales conversation > Gabor-Granger/Van Westendorp surveys (directional; ~100 completes per segment; hypothetical bias is real: `growth.md` §8) > "what would you pay?" Ask for the price early and watch the three seconds after.
4. **Packaging:** three tiers max, reason-based names ("for solo", "for teams"), one **recommended** and pre-selected (defaults are among the best-replicated levers: `growth.md` §8). **Fence by value** (features or limits that matter to a segment), not arbitrary friction.
5. **Free and trial:** freemium only with a *real* upgrade constraint and tracked conversion; card-required trials convert far more of trialists but cost top-of-funnel (`growth.md` §3). Pick by your volume and support capacity.
6. **Cadence:** monthly plus annual prepay (commonly about two months free) improves cash and retention (`growth.md` §8).
7. **AI and usage costs:** unlimited plans on top of per-token costs are a trap. Price so that gross margin survives your heaviest users: use limits, credits or fair-use caps, and run the `cost` model first.
8. **Changing prices:** raise for new customers first; grandfather existing ones for a stated time; lead with the value added; track churn and conversion for 60-90 days.
9. **Discount policy:** time-boxed and tied to a give (annual prepay, a case study, a public review that is honest and disclosed); never a permanent coupon.
10. **International:** consider local currency and purchasing-power-adjusted prices `[opinion]`; taxes and merchant of record: `legal`.

### Fees you should model
Payment processing (a percent plus a fixed fee) and, if you use a **merchant of record** to take over sales-tax and VAT handling, a higher all-in take; fees differ by vendor and change, and the landscape shifted when Stripe acquired Lemon Squeezy: verify on each vendor's pricing page `[mixed: mor26]`. App-store commissions apply to in-app purchases; rules on linking to external payment have been in court flux in the US, so check the current status before relying on it `[strong: epic25]`.

### Common mistakes
Cost-plus pricing · copying a competitor without knowing their costs and goals · pricing so low that you can't fund support and attract the least loyal customers `[opinion]` · a free plan that costs more than it converts · per-seat pricing for a product whose value isn't per seat.

### Output
A price recommendation (the number, the metric, the tiers with the recommended one), the reasoning against anchors, the AI/usage-cost check, the script for the price conversation, and a price test **only if** the price is genuinely unknown (what to show, how many people, the number that changes the price). Next move `DECIDE` (set it today) / `SELL`.

---

## 2. `unit` — unit economics

### Definitions (write the formula in the answer; say what's included)
- **ARPA** average revenue per account per month.
- **Gross margin** = (revenue − cost of delivering it) ÷ revenue. Include hosting, support, **payment fees, store fees, LLM/API costs** (`cost`).
- **CAC** = acquisition spend ÷ new customers in the same period. State whether it includes **your time** and discounts. Blended (all new customers) vs paid (only from paid channels).
- **Payback (months)** = CAC ÷ (ARPA × gross margin).
- **Churn** (logo and revenue) and **LTV** ≈ ARPA × gross margin ÷ monthly churn. With under ~12 months of data the LTV is a guess; cap the lifetime (e.g. 3-5 years) and show a range.
- **Contribution margin per customer** and **break-even customers** = fixed monthly costs ÷ contribution per customer.
- **Rules of thumb (heuristics, not standards):** LTV:CAC around 3:1 `[opinion: skok]`; payback within ~12 months for SMB self-serve, with reported medians of ~8-12 months self-serve and longer overall (`growth.md` §1 `[mixed]`). Do not run a business on a ratio; run it on cash (`runway`).

### Variants
- **Subscription (B2B SaaS):** add net revenue retention, expansion, support cost.
- **Consumer subscription:** trial → paid conversion, refunds, **store fees** of roughly 15-30% depending on program, ad cost per install.
- **Marketplace:** take rate, cost to acquire each side, subsidies, fraud and disputes, payout timing.
- **E-commerce / physical:** unit cost, shipping, returns, inventory cash, ad cost; contribution after variable costs.
- **Services-as-software / AI:** per-task cost vs per-task price; the heavy-user tail.

### Worked pattern (illustrative)
ARPA $40, gross margin 80% → $32 contribution/month; blended CAC $160 → payback 5 months; churn 4%/month → lifetime ≈ 25 months → LTV ≈ $800 (LTV:CAC 5:1) *on paper*. **Stress it:** churn ×2 (8%) → lifetime 12.5 months, LTV $400 (LTV:CAC 2.5:1); CAC ×2 ($320) → payback 10 months (LTV:CAC 2.5:1); **both together** → LTV $400 against CAC $320, LTV:CAC ≈ 1.25:1. A model that only works on the happy path doesn't work.

### Output
The table of definitions with *their* numbers (mark each assumed or measured), three scenarios (base, bear, bull), the **sensitivity** (which variable breaks it first), the verdict ("works at X customers" / "fails unless Y changes" / "can't tell yet: here is the one number to measure"), and the lever (`price`, `cost`, channel, retention). Next move `DECIDE` / `FIX`.

---

## 3. `runway` — cash, burn and the decisions that follow

### Build the cash plan (a 12-month table; weekly if cash is tight)
**Opening cash + cash in** (revenue by month, taking payment timing and annual prepay into account; loans/investment) **− cash out** (fixed, variable, taxes, owner draw or *your own living costs*) **= closing cash.** Use **three scenarios**: base, bear (revenue −30-50%, churn up, a surprise cost), bull. A **13-week cash-flow forecast** is the standard tool when runway is short.

### The numbers
- **Net burn** = cash out − cash in per month; **runway** = cash ÷ net burn.
- **Default alive or default dead** `[opinion: pg-essays]`: at your current growth and spending, do you reach profitability before the money runs out? If not, the question is what changes (price, costs, growth) before you depend on a raise.
- **Founder personal runway:** for a solo founder it is the company's real runway: months of living costs covered by savings, a partner's income, or revenue. When it drops below about six months, decisions get worse; make the trigger a date (`premortem`).
- **Ramen profitability** (revenue that covers the founders' minimal living costs) `[opinion: pg-essays]` is a milestone that buys time and negotiating power.
- **Burn multiple** (net burn ÷ net new ARR; lower is better) is an investor-side efficiency lens for venture-backed companies `[opinion: sacks20]`; thresholds quoted by different sources vary, so don't recite them. For a bootstrapped solo company, watch cash and payback instead.

### Decisions the model should force
- **Triggers set in advance:** "if runway < N months, do X (cut Y, raise prices, pause hiring, take contract work)". Write them in `log`.
- **Spending policy:** earn the right to every spend (`plan-check.md` §3): hires and ads come after pull and payback.
- **Cash levers (cheapest first):** raise price or collect annual prepay; cut unused tools (`ops`); reduce COGS (`cost`); fix failed-payment recovery (`growth.md` §4); negotiate terms; services or consulting revenue to bridge (the `[P]` Mailchimp path funded a product with an agency: `cases.md`); then external money (`raise`).
- **Taxes and obligations are not profit:** set aside sales-tax/VAT collected, payroll taxes, and estimated income tax (`ops`, `legal`).
- **Non-dilutive money** (grants, revenue-based financing, customer prepayment) has conditions; read terms; a lender can seize cash (`cases.md`, Builder.ai).

### Output
The 12-month table with three scenarios, the runway in months (company and personal), the default-alive verdict, the top three levers with their cash effect, and the tripwires with dates. Next move `DECIDE` / `FIX`.

---

## 4. `raise` — whether to raise, and how to do it well

### Gate first: should you raise at all?
Most businesses shouldn't raise venture capital: it is a business transaction that needs a credible 100× story *and* real capital need (`SKILL.md` toolkit; `monetization.md` §7). Bootstrap to ~10 paying customers first; customers validate your model, investors validate theirs. **Solo founders face a gap:** on Carta, solo founders were about 36% of new startups in early 2025, up from about 24% in 2019, yet solo-led companies received about 15% of the cash in priced equity rounds in 2024 `[strong: carta25]`. Plan for fewer, harder rounds: show evidence rungs (`rate.md`) rather than a pitch. That is not a reason to add a co-founder to please investors (`00-principles.md` §5).

Verdicts: `DON'T RAISE` (not capital-heavy, or fundable by revenue) · `RAISE LATER` (the evidence isn't there yet: say which rung) · `RAISE NOW` (capital converts to growth you can already demonstrate).

### Instruments, in plain terms
- **SAFE** (simple agreement for future equity): converts at the next priced round; the post-money SAFE states your ownership directly: ownership sold ≈ investment ÷ post-money valuation cap (e.g., $250k on a $5M post-money cap sells ~5%).
- **Convertible note:** debt that converts; adds interest and a maturity date.
- **Priced round:** a set valuation, a board, and heavier terms; usually from a Series A.
- **YC's standard deal:** $500,000 total: $125,000 for 7% plus $375,000 on an uncapped MFN SAFE `[strong: yc22]`. Check the current terms before relying on this.
- **Terms that matter more than the headline valuation:** liquidation preference, board seats, protective provisions, pro-rata rights, option pool size, vesting.
- **Alternatives:** customer prepayment, pre-sales, revenue-based financing, grants (e.g., small-business innovation programs), angels, accelerators, a services bridge.

### Materials
- **One-liner and a 10-12 slide deck:** problem (in customers' words) · solution with a live demo · why now · how you get customers (the channel you've run) · traction as evidence rungs, not adjectives · business model and unit economics (`unit`) · market (bottom-up, `research.md` §1.6) · competition and moat (Lab Test) · team and founder-market fit · the ask, the use of funds and the milestones the money buys.
- **A metrics one-pager** (MRR, growth, retention, payback, cash) and a **data room** (cap table, contracts, financials, product security summary).
- **Target list:** investors matched on stage, check size, thesis and recent deals; **warm introductions** beat cold outreach `[opinion]`.

### Process
Compress the meetings into a few weeks to create honest momentum; keep a log; never invent competing term sheets or traction; prepare for the hard questions ("why you, why now, why not an incumbent or a lab, how do you win distribution, what if growth stalls, what's your cash if this round doesn't close?"). Use standard documents and a lawyer for the paper; securities rules apply (`legal`; not legal advice). **YC applications** are short: founders, what you're building, why now, traction, how you'll make money, competitors; clarity and evidence beat polish.

### Output
Verdict with the reason, what evidence to get first if it's "later", the materials list with the content drafted for their business, the target-investor profile, the dilution math for the amount, the process calendar, and the Q&A rehearsal list. Next move `DECIDE` / `BUILD` (the one-pager).

---

## Anti-patterns
Pricing from cost alone · a model with no stress test · LTV from three months of data · counting founder time as free in CAC · ignoring payment/LLM fees in margin · "we'll raise before we run out" · optimizing a ratio instead of cash · raising because it feels like progress · a deck without evidence · fake momentum with investors · giving up control for a headline valuation.
