# Sales and customer success — `sell` · `partner` · `support`

Use for those three commands, and inside `launch` / `grow` / `retain`. `launch.md` is how to land the first 10 customers by hand; `sell` is the repeatable sales process once you know who buys. `growth.md` covers funnels and experiments; `partner` is distribution through someone else's trust; `support` is the customer-facing half of retention. Evidence tags and source keys: `sources.md`.

**Stage rule (laws 6-7).** Founder-led sales until the process is written down and repeatable; don't hire a salesperson to discover your sales process. Charge from the first conversation; the three seconds after you say the price are the best feedback you will get (`SKILL.md` law 7).

---

## 1. `sell` — a sales process a solo founder can run

### Stages with exit criteria (so a deal never sits "in progress")
`Lead` (fits the room) → `Qualified` (real pain, a person who can decide, a reason to act this quarter) → `Discovery done` (their situation and cost of the problem written down) → `Demo or proposal` (their problem solved, their numbers) → `Negotiation` → `Won / Lost / No decision` (record the reason). Track every deal in a spreadsheet, then a light CRM when volume demands it; log everything.

### Qualification (light)
Pain they feel and can cost · who decides and who else is involved · budget or ability to pay · timing or trigger event. Use a short list, not a form (BANT-style questions are a starting point; heavier frameworks like MEDDICC suit large enterprise deals `[opinion]`). **Disqualify early and politely**: a no is cheaper than a long "maybe".

### Outbound (when you've earned it: `launch.md` §3)
1. **List:** build from the customer card (`persona`): 50-100 named people in the room, plus a *trigger* where possible (hiring for X, a new funding round, a product launch, a regulation deadline).
2. **Message (4 lines):** a specific observation about them → why it matters to their job → one small ask → an easy out. No attachments, no wall of text, no "just circling back".
3. **Sequence:** 3-5 touches over ~2 weeks, across email and one other channel; change the angle each touch; stop after the break-up note.
4. **Deliverability is a hard constraint:** authenticate SPF/DKIM/DMARC; use a separate sending domain for cold mail, warm up and ramp volume; one-click unsubscribe; keep complaints well below 0.3% (target <0.1%). Gmail and Yahoo enforce this for bulk senders and Microsoft Outlook added requirements for high-volume senders from May 2025 `[strong: msft25]` (see `growth.md` §5).
5. **Volume math from your own funnel:** contacts → replies → meetings → proposals → wins gives contacts per customer. Public benchmarks for cold-email reply rates conflict wildly because of denominators; don't plan on a number (`growth.md` §6).
6. **Rules:** B2B cold email is regulated differently by region (CAN-SPAM, GDPR/PECR); automating LinkedIn or X actions often breaks platform terms and gets accounts banned. Not legal advice.

### The discovery call (the call that makes or breaks the sale)
1. **Open with permission and an agenda** (10 seconds): "I'd like to understand how you handle X today and see if we can help; if not, I'll say so. OK?"
2. **Their situation, in specifics from the past:** "Walk me through the last time you did X." (Same rules as `interview`.)
3. **Pain and cost:** how often, how long, who else is affected, what it cost, what happens if nothing changes.
4. **Alternatives and decision process:** what they've tried, who decides, what happens next.
5. **Only then** match what you do to what they said; show the product on *their* problem.
6. **Agree the next step before hanging up** (a date, a person, a document).
Aim to listen more than you talk: a roughly 40/60 talk/listen split is the best-supported figure `[mixed: gong]` (`growth.md` §6).

### The demo
Start from the outcome they care about, not your navigation. Show their data or a faithful sample. 2-3 moments where it clearly solves the pain; skip the rest of the feature tour. End with the next step (trial, pilot, proposal) and the price. Keep it under ~30 minutes.

### Objections (classify first, then answer)
| Type | What it really means | Response pattern |
|---|---|---|
| **Price** | Value not yet clear, or budget | Return to their cost of the problem; show payback; offer a smaller scope, pilot, or annual prepay (`price`) |
| **Timing** | No trigger, or fear of change | Find what would make it urgent; set a date-bound decision |
| **Authority** | Not the decider | Ask to include them; give a one-page summary for them |
| **Trust / risk** | Anxiety about switching | Reduce risk: pilot, refund, references, migration help (`research.md` four forces) |
| **Status quo / no decision** | The real competitor | Make the cost of inaction concrete; shrink the first step |
Most lost deals end in **no decision** rather than in a competitor's win `[mixed: dixon22]`: a clear, low-risk next step beats a better pitch.

### Proposals and the price conversation
State the price plainly and stop talking. Offer 2-3 options (good/better/best) with one recommended. Tie price to the value delta. Put pilot terms in writing (`launch.md` §5). Contracts and terms: `legal`.

### Output
The pipeline stage sheet, the list recipe and 4-line message with sequence, the call script, the objection table filled for their product, the volume math and the weekly target, and the first five names to contact. Next move `SELL`.

---

## 2. `partner` — distribution through someone else's trust

**Why:** a partner who already has your buyer's attention can deliver customers more cheaply than any channel you build, if the fit is real and the arrangement is simple.

### Types
- **Integration or marketplace listing** (an app store of a platform your buyers already use: Shopify, Slack, HubSpot, Zapier, Chrome Web Store): discovery inside their ecosystem. *Platform risk:* rules, fees and APIs change; never depend on one entirely `[opinion]`.
- **Affiliate or referral** (revenue share on customers they send; commonly a recurring or first-year percentage; check what's normal in your category `[opinion]`).
- **Reseller / agency / consultant channel:** they sell or implement for their clients; needs margin and enablement.
- **Co-marketing:** joint webinars, content swaps, bundles, shared research.
- **Complementary products:** who sells to your buyer right before or right after you? That is your natural partner.
- **Communities, newsletters and creators** with your audience (sponsorships and partnerships, disclosed).

### Process
1. Map the buyer's journey and the tools and advisors around it; list 20 candidate partners.
2. Score each: audience overlap × willingness × ease of working together. Pick 3.
3. **The ask is small, specific and mutual:** "Would you try X with five of your customers? I'll handle setup, here's what's in it for you." Offer a *pilot* with a measurable outcome and a tracking link.
4. **Paper lightly:** a one-page agreement for revenue share, who owns the customer, data handling, exclusivity (avoid giving it early) and termination (`legal`).
5. **Measure:** referred signups → activation → revenue, by partner; keep the ones that produce, drop the rest.

### Output
The shortlist with scores, the outreach message, the pilot terms and tracking, the risk (platform, brand, dependency), and the metric that ends or extends each partnership. Next move `SELL`.

---

## 3. `support` — support and customer success at solo scale

**Support is research and retention, not a cost center.** Every ticket is a free interview (`feedback`), and fast, human replies are a moat early (`ai-era.md` §2 "speed + founder proximity").

### The minimum system
1. **One inbox** (a shared address, not scattered DMs); a response time you can actually keep (e.g., within one business day) published in the footer or help page `[opinion]`.
2. **Triage tags:** bug · how-to · billing · feature request · churn-risk · not-our-customer.
3. **Macros for the top repeating answers** (start with five) and a **help center built from the top ten questions** (also good SEO: `seo`).
4. **In-app help at the point of confusion** (`ux`, `onboard`), a status page for outages, a clear refund and cancellation path (easier cancellation lowers chargebacks and complaints).
5. **Bug handling:** reproduce → log with steps → fix or workaround → tell the customer.
6. **Angry customer protocol:** acknowledge the cost to them → own what's yours → fix or offer the next best thing → follow up. Do not argue.
7. **Weekly review (30 min):** top tags, repeated confusion → product fix; feed `feedback` and `week`.
8. **Churn-risk signals:** usage drop, a billing failure, an unhappy ticket, a champion who left → reach out personally (`retain`).
9. **Customer success for B2B (only when ACV supports it):** a kickoff, a first-value check at ~day 7 and ~day 30, a review for larger accounts. Survey (NPS/CSAT) only if you will act on the answers.

### AI in support: automate carefully
An AI assistant can draft replies and answer routine questions, but **a business can be held to what its bot says**: in *Moffatt v. Air Canada* (a 2024 Canadian tribunal decision) the airline was held liable for wrong policy information its chatbot gave `[strong: airca24]`. So: ground answers in your real policy docs; give the bot no ability to promise refunds, discounts or legal/medical advice without human approval; always offer a path to a person; log conversations; review a sample weekly. Not legal advice (`risk-gate.md`).

### Output
The setup checklist, the five macros drafted for their product, the triage tags, the help-center starter list, the weekly review ritual, and escalation rules. Next move `BUILD` / `FIX`.

---

## Anti-patterns
Hiring a salesperson to find the process · discounting before pricing is understood · pitching in the first minute · a 10-slide demo before understanding the problem · cold email from your main domain · automating LinkedIn · a partner program with no tracking · building your whole distribution on one platform's API · support through scattered DMs · a bot allowed to promise refunds.
