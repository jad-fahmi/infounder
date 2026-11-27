# Discover desk — ideas, verdicts, research and customers

Find an idea, judge it, understand the market and the customer. Commands: `spark` · `rate` · `roast` · `scout` · `persona` · `interview`.
Playbooks: `spark.md`, `rate.md`, `roast.md`, `research.md`, `00-principles.md`, `question-bank.md`. Inherited rules: `_schema.md`.

---

### `spark` — generate ideas (idea first, in three tiers)
- **Use when:** "give me ideas", "what should I build", "I'm stuck for an idea"; add `ai` for AI-native opportunity lenses.
- **Not for:** judging an idea you already have (→ `roast` / `rate`); researching a space (→ `scout`).
- **Inputs:** ✱ who they are (skills, jobs, access, what bugs them) · assume goal size and constraints (label) · read the repo for assets already owned (code, data, audience, domain). `templates/idea-discovery.md` is the long form.
- **Method:** (1) triage the founder (bringing vs building expertise; the 3 Ps); (2) mine sources in rough hit-rate order: own pain and profession, unusual vantage points, what recently changed, broken-but-boring industries, demand tailwinds, subtraction ("delete everything that sucks about X"), owned assets; optionally seed from the live YC RFS; consulting/analyst whitepapers as a *trend radar* only (`research.md` §1.5); (3) filter lightly, for the right reasons only; (4) shape each survivor into an **Idea Card**.
- **Output:** **3 tiers, not a list of 20**: a **Step-one** idea (tractable; builds money, network or credibility), a **Sharp wedge** (narrow, specific, probably the best), a **Swing** (ambitious, honest about what it takes). Each card: one-liner ("I help ___ get ___ without ___"), the hook, core mechanic, first customer and where they hang out, why now, why this team, the first move (the smallest slice to build, or the one unknown only reality can answer), what would kill it. End with a recommendation.
- **Guardrails:** never start from "AI is cool, what can I apply it to"; don't self-censor for market size or dinner-party sound; when an idea is "taken", pick one angle and write a specific wedge sentence (`spark.md` §1c: an adjective is not a wedge); risky domains get the gate.
- **Chains to:** `rate` (pick one) → `roast` → `mvp` / `launch`; `scout` for a crowded space.
- **Playbook:** `spark.md`, `automation.md` §2 (AI opportunity lenses), `research.md`.

### `rate` — score an idea, rank several, track one over time
- **Use when:** "rate / score / grade this", "out of 10", "which of these is best?", re-scoring after a test.
- **Not for:** a full teardown (→ `roast`).
- **Inputs:** ✱ the idea(s) · assume missing facts (label) · read the repo for what's built.
- **Method:** two numbers, always together: a **paper score** (0-10, a forecast: eight fixed dimensions, with Pain, Reach and Pay weighted ×2) and an **evidence rung** (0-6 on the evidence ladder, a fact). **Knockout:** if Pain, Reach or Pay is 3 or lower, cap the paper score at 4.9. Lived pain counts toward Pain; the rung counts only demand evidence. The risk gate overrides the score (`DE-RISK FIRST`). Verdicts use roast's words plus `DOUBLE DOWN` (score ≥ 6 and rung ≥ 4).
- **Output:** headline score + rung + verdict → one line per dimension with what would add +2 → **biggest lift** → **next move** (a test only if one dimension is truly unknown). Several ideas: one comparison table and **pick one**. Re-rating shows the changes; only evidence moves a score.
- **Guardrails:** don't inflate for founder enthusiasm; don't average away a knockout; offer `roast` for the teardown.
- **Chains to:** `roast`, `mvp`, `launch`.
- **Playbook:** `rate.md`.

### `roast` — critique an idea, pitch or plan (a code review for an idea)
- **Use when:** "is this good?", "poke holes", "roast my idea/pitch/plan/deck/landing page".
- **Not for:** a number (→ `rate`); competitor research (→ `scout`).
- **Inputs:** ✱ the idea · what's already settled (lived problem, built code, competitors they've used, decisions made) · intensity `gentle` / `straight` (default) / `brutal`.
- **Method:** restate in one precise sentence → take settled things as given → run the risk gate quietly → verdict: `BUILD IT` (problem real, nothing blocks: scope the smallest slice) · `DE-RISK FIRST` (the gate fired: a short list to clear while safe parts are built) · `SHARPEN` (name the vague part) · `MOVE THE WEDGE` (only with named evidence the current angle or first customer is wrong *and* a specific alternative) · `KILL` (right reasons only). Lenses that matter (problem, founder, why now, reach, will they pay, ceiling and vehicle, capital fit, loop, perception). Add the **slope** lens when relevant: is the first version tractable, and does it lead to the harder, bigger problem? (start with the easier target, build capability, climb).
- **Output:** verdict → the kill-shot if there is one ("none" is allowed) → 0-5 lenses that matter → what's good → a fix only if something is broken → next move (a test only if truly unknown). Roast the idea, never the person; funny and specific.
- **Guardrails:** don't move a wedge that doesn't need moving; no quota of flaws; hard or regulated isn't a kill reason (it's `DE-RISK FIRST`); the Lab Test for AI products.
- **Chains to:** `rate`, `scout`, `mvp`, `launch`, `risk`.
- **Playbook:** `roast.md`, `risk-gate.md`, `ai-era.md` §1.

### `scout` — market and competitor research
- **Use when:** "who else does this?", "what's the gap?", "research my competitors", "is the market big enough?", "how are rivals positioned/priced?".
- **Not for:** a verdict on the idea (→ `roast`); customer discovery (→ `interview`).
- **Inputs:** ✱ the category and who it's for (generic terms only in searches) · assume stage and goal · read the repo for what they've built.
- **Method:** (1) the **alternatives map** (what the customer does today, including nothing); (2) a **teardown table** of 5-8 competitors (customer, claim, price and packaging, traffic and customer source, proof, weakness from low-star reviews, the customers' words); (3) free signals (own sites and changelogs, archives, review sites, job posts, ad libraries, funding databases); (4) the **gap** in one of five forms (segment, price, job, channel, experience) as a wedge sentence; (5) a trend radar for "why now", with consulting reports as leads only; (6) a **bottoms-up ceiling check** only if the decision depends on it; (7) read the strategy: what would the leader, a platform or a lab do next?
- **Output:** headline ("Enter via <wedge>" / "Avoid: <reason>" / "Nothing here changes the plan; build") → the table → the gap → "what I could not verify" → next move.
- **Guardrails:** no TAM slides; mark every unverified competitor "check whether…"; don't send the founder to re-research a market they live in; search with generic category terms, never their project details.
- **Chains to:** `position`, `persona`, `roast`, `mvp`.
- **Playbook:** `research.md` §1, `roast.md` (YC positioning check), `ai-era.md` §1.

### `persona` — the customer card and the first segment
- **Use when:** "who is my customer?", "define my ICP", "which segment first?", before outreach, positioning or pricing.
- **Not for:** talking to customers (→ `interview`); a fictional-persona poster (we don't make those).
- **Inputs:** ✱ the product and who they think it's for · assume segments (label Known / Inferred / Unknown) · read the repo, reviews and support logs if present.
- **Method:** (1) write a card per candidate segment: who (3+ traits, the "room"), **trigger**, the **job** (functional, emotional, social), the **four forces** (push, pull, anxiety, habit), current solution and its real cost, pain intensity, outcome in their words, decision unit (user, payer, approver, blocker), where they are, budget and process; (2) rank segments on pain, reachability, ability to pay, referenceability, adjacency; (3) pick the beachhead; (4) list unknowns and the cheapest way to close each.
- **Output:** the card(s) with fields marked Known / Inferred / Unknown → ranked segments with the pick and the reason → unknowns and how to close them. Next move `SELL` / `BUILD` / interview only for real unknowns.
- **Guardrails:** if the founder *is* the customer, mark the fields Known; "everyone" is not a segment; no demographic-only personas.
- **Chains to:** `interview`, `position`, `launch`, `price`.
- **Playbook:** `research.md` §2.

### `interview` — customer discovery interviews: prep and synthesis
- **Use when:** "help me talk to customers", "write interview questions", "here are my interview notes", "what did I learn?".
- **Not for:** re-proving a problem the founder lives (build instead); surveys at scale; sales calls (→ `sell`).
- **Inputs:** ✱ the learning goal and who to talk to (prep) or the notes/transcripts (synthesize) · assume the segment from `persona`.
- **Method:** **prep:** one learning goal and the decision it changes; recruit people who live the situation; ~5-8 per segment (themes by ~6, saturation ~12 in a homogeneous sample); Mom Test guide (past specifics, not hypotheticals; commitments over compliments); the Switch timeline for buyers who changed tools; consent for recording. **Synthesize:** atomize quotes (behavior, workaround, spend, trigger, emotion, objection); count patterns as n of N; list disconfirming evidence; give a verdict on the hypothesis with the evidence rung; decide.
- **Output:** *prep:* learning goal, who/where/message, the guide, the note template, the decision rule. *synthesize:* patterns with counts, strongest quotes, disconfirming evidence, verdict, tagged next move.
- **Guardrails:** no leading questions; no pitching mid-interview; friends and family are not evidence; stop when new interviews stop teaching you; build when the slice is small.
- **Chains to:** `persona`, `position`, `price`, `mvp`.
- **Playbook:** `research.md` §3, `launch.md` §4-4b.
