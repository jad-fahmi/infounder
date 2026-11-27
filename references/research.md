# Research — customers, competitors and markets (`scout` · `persona` · `interview`)

Use for `scout`, `persona` and `interview`, and inside `roast` / `rate` / `launch` when the unknown is *who the customer is, what they do today, or who else is here*. Evidence tags and source keys are defined in `sources.md`.

**Proportion first (common-sense rule 2).** Research is for what is *findable* (competitors, prices, reviews, how buyers talk) and for the narrow set of things only customers can tell you (how they decide, what they'd switch from, what they pay). It is not for re-proving a problem the founder and their peers already live, and it is never a TAM slide. If a day of building would answer the question, build.

---

## 1. `scout` — market and competitor research

**Goal:** know what the customer does today, who else is selling to them, how they position, where the gap is, and whether the ceiling fits the founder's goal. The output is a decision (enter / wedge / avoid / go build), not a report.

### Method (in this order; stop when the decision is clear)
1. **Alternatives map.** List what the customer does *instead* today, including a spreadsheet, a friend, an agency, doing nothing, or a rival's product. This is the real competition `[opinion: dunford19]`. If "nothing" is the alternative, the problem may not be acute (`SKILL.md` kill list).
2. **Competitor teardown (one row each, 5-8 rows, direct and indirect).** Columns: who they sell to · the job they claim · their headline (copy it verbatim) · price and packaging · where their traffic and customers come from (SEO, ads, communities, partners, outbound) · proof (reviews, named customers, funding, headcount) · weakness (themes in 1-2 star reviews) · what customers call it in their own words.
3. **Free signal sources** (use generic category terms in searches, never the user's project details): the competitor's own site, pricing page and changelog; the Internet Archive for old pricing; app-store, G2, Capterra, Trustpilot and Reddit reviews; job posts (what they are hiring for shows where they are going); the Meta Ad Library and Google Ads Transparency Center (public ad libraries); LinkedIn headcount; Crunchbase and the YC directory for funding and positioning (`roast.md`); free tiers of traffic estimators (directional only). **A rival's ad that has run for months suggests it earns its keep** `[opinion]`; treat as a lead, not proof.
4. **Gap, in one of five forms:** a segment they ignore · a price point they can't serve · a job they do badly · a channel they don't use · an experience they make painful. Turn it into a wedge sentence (`spark.md` §1c). An adjective ("simpler") is not a gap.
5. **Trend radar (the "why now").** Use consulting and analyst whitepapers as a *free list of disruptions and regulatory shifts to look into*, not as market truth: they are free because their authors sell consulting to large firms (a user-supplied lesson `[opinion: igpack]`), their market sizes run optimistic, and everyone can read them, so the idea may be crowded. Then verify against real customer pain (reviews, forums, interviews) before building. Also useful: Google Trends, regulation changes, platform or API changes, the cost curve of a technology.
6. **Ceiling check (only if the decision depends on it).** Bottoms-up, three lines: *reachable customers × realistic price × plausible penetration*. Compare to the founder's goal (income, cash flow, asset, billions: `monetization.md` §5 vehicle fit). Top-down "1% of a $50B market" is not research. A small ceiling is a reason to pick a different goal or vehicle, never alone a reason to kill (`SKILL.md` never-kill list).
7. **Read the strategy, not just the features.** What would have to be true for the leader to ignore you? (Counter-positioning and switching costs: `[opinion: helmer16]`.) What would a lab, platform or incumbent do next (`ai-era.md` Lab Test)?

### Output shape
Headline first: **"Enter via <wedge>"**, **"Avoid: <reason>"**, or **"Nothing here changes the plan; build."** Then the teardown table, the alternatives map, the gap as a wedge sentence, a "what I could not verify" line, and **Next move** (`BUILD` / `SELL` / `DE-RISK` / `DECIDE`). No market-size theatre. Use web search for specific facts that change the advice; mark every unverified competitor "check whether..." (`SKILL.md` no-fabrication rule).

---

## 2. `persona` — the customer card (jobs, forces, reach)

**Skip fictional personas** (a stock photo, a hobby list, a name like "Marketing Mary"): they feel like research and predict nothing. Describe a **situation and a job**, backed by what real customers said or did `[opinion: moesta20]`.

### The customer card (one per segment; mark every field Known / Inferred / Unknown)
| Field | What to write |
|---|---|
| **Who (the "room")** | 3+ traits that make a list you could actually find (role + size + context + pain). If you can't name where 100 of them are, it isn't a segment yet (`launch.md` §1, step a) |
| **Trigger** | What changed the day they went looking (new boss, failed audit, price hike, a lost deal)? Triggers are your best outreach timing and your ad targeting |
| **Job** | Functional ("get invoices paid"), emotional ("not feel stupid"), social ("look competent to my boss") |
| **Four forces** `[opinion: moesta20]` | **Push** (what's wrong now) · **Pull** (what they hope for) · **Anxiety** (what scares them about switching) · **Habit** (what keeps them where they are). Switching happens when push + pull beat anxiety + habit; most positioning and onboarding work is reducing anxiety |
| **Current solution and its real cost** | What they use, pay, and tolerate: money, hours, errors |
| **Pain intensity** | Frequency × severity × what they already pay to ease it. Spend today is the strongest signal |
| **Outcome in their words** | Verbatim phrases (copy these into `copy`) |
| **Decision unit** | User vs payer vs approver vs blocker. In B2B the user is often not the buyer |
| **Where they are** | Communities, newsletters, conferences, subreddits, search terms |
| **Budget and buying process** | Who signs, how long, what paperwork |

### Choosing the first segment (the beachhead)
Rank candidate segments on: **pain intensity**, **reachability** (can you contact 100 this month?), **ability to pay**, **referenceability** (will a win here convince the next segment?), **adjacency** (does winning here open the next?) `[opinion: moore91]`. Pick one. Narrowing the persona was what moved Superhuman's PMF score from 22% to 33% before roadmap work (`marketing.md` §1). "Everyone" is not a persona.

### Output
The card, the ranked segment list with the pick and the reason, the unknowns, and the cheapest way to close each unknown (usually an `interview` or just launching to the first room). If the founder *is* the customer, mark those fields Known and do not send them to re-research themselves.

---

## 3. `interview` — discovery interviews, prep and synthesis

**When interviews are worth it:** you are *not* the customer; you need to learn how people decide, what they switch from, what they pay, or why they churned. **When they are not:** the problem is lived by you and your peers and the slice is a few days of work: build it and let use and payment be the test (`SKILL.md` rule 3). The question bank and the first-customer script are in `launch.md` §4; demand tests in §4b. This section adds the *method and the synthesis*.

### Prep
1. **One learning goal** per round (e.g., "how do clinics choose a scheduling tool, and what do they pay?"). Write the decision it will change.
2. **Recruit people who live the situation**, not people who are polite: warm intros, communities where the pain is public, customers who just bought or just churned. Offer something small and real (a gift card or a useful artifact, not a pitch). Recording needs consent.
3. **How many:** about 5-8 per segment per round; in a homogeneous sample, basic themes surfaced by about six interviews and saturation was reached around twelve `[strong: guest06]` (general qualitative research, not startup-specific; heterogeneous segments need more). Stop when new interviews stop teaching you.
4. **Question guide (rules from the Mom Test `[opinion: fitz13]`):** ask about *their life and specific past behavior*, not your idea. "Walk me through the last time you ___." "What was the hardest part?" "What have you tried? What did that cost?" "Why that one?" "Who else was involved?" "What happened next?" "If it disappeared tomorrow, what would you do?" Never "would you use / pay for this?". Compliments, generic claims and hypotheticals are **fluff**; **time, reputation (an intro) and money** are commitments.
5. **Switch timeline** for buyers who changed tools `[opinion: moesta20]`: first thought → passive looking → active looking → deciding → first use → ongoing. Ask what triggered each step and what nearly stopped them.

### Run it
Talk 20%, listen 80%. Don't pitch; if they ask what you're building, answer in one sentence and return to their life. End with the commitment ask that fits the stage (a follow-up, an intro, a deposit) and "who else should I talk to?".

### Synthesis (paste notes or transcripts; this is the high-value half)
1. **Atomize:** per interview, pull verbatim quotes tagged *behavior*, *workaround*, *spend*, *trigger*, *emotion*, *objection*.
2. **Count patterns across people**, as n of N (e.g., "6 of 8 keep this in a spreadsheet"); one vivid story is an anecdote.
3. **Look for disconfirming evidence on purpose** and list it.
4. **Verdict on the hypothesis** in one line, with the evidence rung (`rate.md`), and what you will now do differently. Typical decisions: reposition, change the first segment, change the price, build X not Y, or stop.
5. **Pitfalls to name:** leading questions, pitching mid-interview, interviewing only friends, mistaking politeness for demand, over-generalizing from the loudest person, collecting forever without deciding.

### Surveys and usability tests
Surveys quantify what interviews found; they don't discover. Stated willingness to pay is hypothetical (`growth.md` §8). **Usability tests:** about five users per round finds most of the severe problems in a design, but it's an approximation and critics note the rule of thumb is optimistic `[mixed: nng-5users]`: run several small rounds, fixing between them, rather than one big one.

### Output
For `prep`: learning goal, who to recruit and the message, the guide, the note template, and the decision rule ("if ≥X of N say Y, we do Z"). For `synthesize`: patterns with counts, the strongest quotes, disconfirming evidence, the verdict, and a tagged **Next move**.

---

## Anti-patterns
Researching a problem you already live · interviewing friends and calling it validation · asking "would you buy this?" · fiction personas · a TAM slide as strategy · treating a consulting whitepaper as demand · collecting 40 interviews with no decision attached · letting research replace a build that takes a week.
