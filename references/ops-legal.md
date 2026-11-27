# Operations and legal — `hire` · `ops` · `legal`

Use for those three commands, and inside `plan` / `risk` / `runway`. `plan-check.md` decides *whether* to hire, spend or scale (pre- vs post-PMF); `risk-gate.md` decides *what to clear before building* a risky product. This file is the *how*: delegating, running the company, and the legal hygiene a founder should handle by stage. Evidence tags and source keys: `sources.md`.

**Legal is not legal advice.** This file names the *kind* of rule and who to ask (a qualified lawyer or accountant in your jurisdiction), labels general knowledge `[P]` (approximate, verify), and never rules on legality (`SKILL.md` output rules). Regulated or sensitive products go through `risk-gate.md`.

---

## 1. `hire` — delete, automate, delegate or hire (and how)

### Decision order
**Delete** it (not needed) → **automate** it (`automate`) → **delegate or outsource** it (a contractor for a defined outcome) → **hire** (an employee) → **a co-founder** (only after a trial: `coach.md` §5). Pre-PMF the answer to hiring is almost always *do it yourself, by hand* (`plan-check.md` §1-2); legal, compliance and safety work for a regulated product is not premature (`risk-gate.md`).

### When delegating earns its place (post-PMF or a bounded task)
You are the bottleneck on something the business needs, the work is repeatable or well-specified, a good result is checkable, and the cost is less than the value of your freed hours. First hires are the **barrel** (a person who can own an outcome), not another pair of hands (`council.md` bench: Rabois; Hormozi's buyback ladder: buy back your lowest-value hours first).

### Procedure
1. **Write the outcome, not the task list:** "monthly bookkeeping closed by the 5th with zero reconciliation errors" beats "do bookkeeping".
2. **Scorecard:** mission (one line) · 3-5 outcomes with measures · competencies · what a great result looks like at 30/60/90 days.
3. **Source** through your network, communities where the skill is practiced, or freelance marketplaces; ask for work, not résumés.
4. **Assess with real work.** A **paid trial project** (1-2 weeks of a slice of the real job) is among the best predictors available; work-sample tests and structured interviews rank at or near the top in the selection research, though the older meta-analytic figures were revised downward `[strong: schmidt98]`. Pay fairly for trials.
5. **Paper it:** scope, deliverables, **IP assignment** (the work belongs to the company), confidentiality, payment terms, termination (`legal`).
6. **Classify correctly:** contractor vs employee is a legal test that differs by country and state; misclassification carries penalties `[P]`. Check before you rely on someone like staff.
7. **Onboard and manage:** a written brief and examples; least-privilege access; a weekly check-in with clear outcomes; document in an SOP as you go; review quality early and often.
8. **Equity:** don't hand it out pre-PMF except small, standard, vesting-based advisor grants using a recognized template; any employee equity needs vesting and legal paper `[P]`.
9. **Ending:** quickly, kindly, with paperwork; the cost of a bad fit compounds.

### Agency vs freelancer vs assistant vs AI
Agency: breadth and process, higher cost, less founder-specific care. Freelancer: one skill, flexible, depends on one person. Virtual assistant: admin and research, needs SOPs. AI agent: cheapest, needs review and guardrails (`automate`, `agent`).

### Output
The decision (delete / automate / delegate / hire / wait) with the reason, the outcome statement and scorecard, a draft job or project brief, the trial-project spec, a short structured interview list, the management rhythm, and the cost vs freed value. Next move `DECIDE` / `BUILD` (the brief).

---

## 2. `ops` — a minimum operating system for the company

A solo company breaks on boring things: a lapsed card, a missed tax date, an expired domain, no backup, a password nobody else can reset. Build the minimum, once.

### By stage
**Day 0:** business bank account and card, separate from personal · password manager with MFA everywhere · domain and email on your own domain (with SPF/DKIM/DMARC) · version control and backups · a simple books system (spreadsheet or bookkeeping app) · a business address and contact page.
**First revenue:** payments live (`legal` on tax/merchant of record) · invoicing and receipts · a **weekly 15-minute bookkeeping habit** and a monthly close (reconcile bank, categorize, review) · a tax and filing calendar (quarterly estimates, sales-tax/VAT, annual returns) · save money for taxes in a separate account · a support inbox (`support`).
**Growing (~$10k MRR or first helper):** an accountant (a CPA or local equivalent) · SOPs for recurring work · least-privilege access and an offboarding checklist · a tool inventory (below) · contractors on paper · basic insurance quotes (general liability, professional/E&O, cyber) when you sell to businesses or hold sensitive data `[opinion]`.

### The tool and spend audit (quarterly, 30 minutes)
For each subscription: owner · cost · last used · what breaks if cancelled · cheaper alternative. Cancel unused; consolidate overlap (`tools.md`).

### SOPs worth writing first
How to deploy and roll back · how to restore a backup · monthly close · refund and cancellation · onboarding a new customer · publishing a post/email · responding to a security incident (`secure`).

### Bus factor (the solo-founder risk)
"What if I'm unavailable for two weeks?" Keep an emergency document: where credentials live (the password manager's emergency access), who can pause billing or take the site to maintenance mode, the top five customer commitments, and a trusted person who knows it exists. Add status page, auto-responders, and scheduled maintenance windows.

### Calendar of things that expire
Domain and SSL renewals · API keys and certificates · annual plans · insurance and filings · app-store developer program renewal · trademark deadlines.

### Output
The checklist for their stage with done / to-do, the three SOPs to write first, the tax/filing calendar skeleton (to confirm with an accountant), the tool audit table, and the emergency doc outline. Next move `FIX`.

---

## 3. `legal` — legal hygiene by stage (not legal advice)

### Before you launch (most of it is cheap)
- **Your own IP position:** if you have or had an employer, read your employment IP-assignment and moonlighting terms; building on their time, equipment or in their field can create ownership claims over your product `[P]`. Talk to a lawyer before launching if there's any overlap.
- **Entity:** a sole proprietorship or an LLC (or your country's equivalent) is common for bootstrapped companies; a **C-corporation (often Delaware)** is the standard if you plan to raise venture capital; taxes, liability and costs differ by place, so ask an accountant and a lawyer `[P]`. Services like Stripe Atlas and Clerky bundle incorporation paperwork; compare fees and what they leave out (check current terms).
- **Vesting and the 83(b) election:** if you issue yourself or anyone stock subject to vesting, a US tax election generally must be filed within **30 days** of the grant `[strong: irc83b]` (verify with a CPA). Missing it is a known, expensive founder mistake.
- **Name and brand:** screen the trademark before launch; file when you commit (`name`).
- **Terms of service and privacy policy:** use a reputable template or a lawyer, and make sure they match what the product really does; misdescribing your data practices can itself become an enforcement issue `[P]` (FTC). Cookie and tracking consent if you have users in the EU/UK; privacy rights requests (access, delete); a list of subprocessors.
- **Children:** if your product is for, or likely used by, kids, special rules apply (e.g., under-13 data) → `risk-gate.md`.
- **Money:** take payments through a regulated processor; **don't hold or transmit customer funds yourself** without understanding money-transmission rules (`risk-gate.md`); sales tax and VAT on digital goods: either register and file where thresholds apply or use a **merchant of record** that does it for a higher fee `[mixed: mor26]`.
- **Open source and third-party content:** know the license of every dependency (strong copyleft licenses can force you to publish your code); license images, fonts, music and datasets properly.
- **AI:** read your model provider's terms on output ownership, data retention and training; **purely AI-generated material may not qualify for copyright** in some jurisdictions; if you operate in the EU, check which obligations of the EU AI Act apply to you and when (the Act's dates are phased and amendments have been proposed: confirm the current status) `[P]`.
- **Accessibility:** consumer-facing digital services in the EU have been subject to the European Accessibility Act since 28 June 2025 (with a microenterprise exemption for services you must verify), and US accessibility lawsuits are common `[strong: eaa19]` (`ux.md` §5).

### When you take on customers and people
- **Customer contracts:** for B2B, an order form plus master terms: scope, payment, term, SLAs you can keep, data protection/DPA, liability cap, IP, termination. Keep pilots in writing (`launch.md` §5).
- **Contractor agreements:** IP assignment, confidentiality, payment, termination (`hire`).
- **NDAs:** rarely needed early; don't make them a toll booth.
- **Partnership paper:** revenue share, ownership of the customer relationship, exclusivity, data, exit (`partner`).
- **Fundraising paper:** standard documents and a lawyer; securities rules apply to selling equity (`raise`).
- **Disputes and refunds:** a clear refund policy; keep records; respond fast to chargebacks.
- **Insurance:** see `ops`.

### Who to pay and who not to
Use **templates and reputable generators** for standard policies and simple agreements when stakes are low; **pay a lawyer** for entity and equity set-up if you'll raise, trademark clearance for a launch you're spending on, IP ownership questions, regulated businesses, customer contracts above a size you can afford to lose, and anything where a mistake is hard to undo `[opinion]`. Prepare a one-page brief (what you do, where your users are, what data and money you handle, who the founders are, your 3 questions) to cut their time.

### Output
A staged list: **Do now** (hours), **Soon** (before real users/money/hires), **Later** (at a milestone), with the *kind* of professional to ask and the one-page brief to send. Anything touching the risk gate is flagged with `risk-gate.md`. Label every rule `[P]` and say what to verify. Next move `DE-RISK` / `FIX`.

---

## Anti-patterns
Hiring before the outcome is written · skipping the trial project · paying a lawyer to draft what a template covers while skipping what a lawyer must see · a privacy policy that doesn't match the product · no backups tested · no tax set-aside · credentials only in your head · a launch spend before the name is screened · treating "it's just software" as an exemption from the regulation around money, health or kids.
