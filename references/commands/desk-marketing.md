# Brand and marketing desk — what you say, how you look, where you show up

Commands: `market` · `position` · `name` · `brand` · `copy` · `seo` · `content` · `social` · `ads` · `liftoff`.
Playbooks: `marketing.md` (evidence), `brand.md`, `channels.md`, `ai-era.md` §4-4b. Inherited rules: `_schema.md`.
**Stage rule:** pre-first-paying-customers, "brand" is the one-liner, the name and your behavior; do `position` and a quick `name`, and run channels one at a time. Brand campaigns come after one channel works (`launch.md` §7b).

---

### `market` — the marketing plan on one page
- **Use when:** "how should I market this?", "nobody understands or remembers us", "which channel?", "marketing strategy".
- **Not for:** the first 10 customers by hand (→ `launch`); one specific asset (→ `copy`, `social`, `seo`, `ads`).
- **Inputs:** ✱ the product, who buys, what exists today · assume the stage (label) · read the site/repo copy.
- **Method:** the order is **who** (`persona`) → **what you say** (`position`, `copy`) → **one channel** → **one experiment with a number** → review. Pick the channel with the Bullseye (brainstorm one idea for each of 19 channels, rank to ~3, test cheaply, focus on the one that works) and the filters: channel-model fit, panic-vs-plan intent, your constraint (time or cash), time-to-signal. Brand evidence is nuanced: broad reach, emotion and ownable assets beat polarization; narrow to find fit, broad to build the brand; brand work comes after the first paying customers.
- **Output:** the positioning line · the one channel and why · the first experiment (what, how long, what number decides it, what you'll stop) · assets needed · **what to ignore**. Next move `BUILD` (an asset) / `SELL`.
- **Guardrails:** never recite a 12-month plan; mark unverified stats; no unverified algorithm weights; no brand project before 10 customers.
- **Chains to:** `position`, `copy`, `seo`, `content`, `social`, `ads`.
- **Playbook:** `channels.md` §1, `marketing.md`.

### `position` — what you are, for whom, instead of what
- **Use when:** "how do we differentiate?", "what's our category?", "our messaging is muddy", a pitch that gets blank stares, before writing a site.
- **Not for:** the look and voice (→ `brand`); a name (→ `name`); the words on a page (→ `copy`, `landing`).
- **Inputs:** ✱ the product and the best-fit customer · alternatives (read from `scout`/reviews) · assume (label).
- **Method:** the five components in order: **competitive alternatives** → **unique attributes** → **value** → **best-fit customers** → **market category** (head-to-head, a sub-category, or a new one) → the internal statement ("For [who] who [situation], [name] is a [category] that [value]. Unlike [alternative], we [attribute]."). Test: five target buyers repeat it back; on ten recent wins buyers cite the claimed attribute.
- **Output:** alternatives → attributes → value → best-fit → category (with the reason) → the statement → one-line and 10-word versions → words to avoid → the cheapest test (change the hero; do five people repeat it?). Next move `FIX` (copy).
- **Guardrails:** a tagline is not positioning; there's no controlled evidence that a rewrite alone raises win rates, so call it clarity, not growth; use real customer words.
- **Chains to:** `copy`, `landing`, `brand`, `name`.
- **Playbook:** `brand.md` §1, `marketing.md` §1.

### `name` — naming a company or product
- **Use when:** "name my startup/product", "is this a good name?", "rename", "domain".
- **Not for:** identity beyond the name (→ `brand`); legal clearance (→ `legal`, a lawyer).
- **Inputs:** ✱ what it does, for whom, tone · assume the budget for explaining a name (little → suggestive).
- **Method:** time-box it. Generate 50-100 across types (descriptive, suggestive, coined, real-word, compound, founder, acronym) → cut to ~10 with **SMILE** (suggestive, memorable, imagery, legs, emotional) and **SCRATCH** (spelling-challenged, copycat, restrictive, annoying, tame, curse of knowledge, hard to pronounce) → filters: say it aloud and spell it from hearing, pivot-proof, searchable, domain, trademark *screening*, app stores and handles, meanings in other languages → a recall test 24 hours later.
- **Output:** a table (name · type · SMILE/SCRATCH · domain / handle / mark status marked *unverified* unless checked · risk) → one recommendation and a backup. Next move `DECIDE` today.
- **Guardrails:** a free domain is not trademark clearance; screening is not clearance; no more than a couple of hours; never claim availability you didn't check.
- **Chains to:** `brand`, `legal`, `landing`.
- **Playbook:** `brand.md` §2.

### `brand` — the minimum viable identity
- **Use when:** "build my brand", "voice and tone", "logo", "colors and fonts", "brand guidelines", "we look inconsistent".
- **Not for:** a positioning statement (→ `position`); tokens and components (→ `system`).
- **Inputs:** ✱ positioning (or run `position`) and the audience · assume category codes · read existing assets.
- **Method:** the one-pager: positioning line and promise; **voice** on four dimensions (funny↔serious, formal↔casual, respectful↔irreverent, enthusiastic↔matter-of-fact) with do/don't examples and a banned-words list; **visual direction** (follow category codes where trust is the buying criterion, break them where the category is bland; one brand color plus neutrals with contrast checked; one or two licensed typefaces; a wordmark first); **one distinctive asset** kept for years; consistency checks. Presentation changes perception: make real quality legible, never disguise a weak or unsafe product.
- **Output:** the filled one-pager (`brand.md` template), token values for `system`, the distinctive-asset recommendation, what to ignore for now. Next move `BUILD`/`FIX` (apply to the site and one template).
- **Guardrails:** not a strategy deck; don't rebrand away recognizable cues; AI-generated marks need a similarity and licensing check; deceptive claims are a risk-gate issue.
- **Chains to:** `system`, `copy`, `landing`, `social`.
- **Playbook:** `brand.md` §3, `marketing.md` §2-3, `design.md` §7.

### `copy` — writing that gets understood and acted on
- **Use when:** "rewrite my headline / email / ad / subject line / microcopy", "write my launch post", "this copy sounds like AI".
- **Not for:** the page structure (→ `landing`); the strategy (→ `position`).
- **Inputs:** ✱ the asset, the audience and the one action · customer words (reviews, interviews, support) · read the current text with `file:line`.
- **Method:** mine customer phrases into a swipe table → match the buyer's **awareness level** (unaware → problem-aware → solution-aware → product-aware → most aware) → pick a scaffold (problem-agitate-solve, before-after-bridge, proof-promise-plan) → write the specific version (numbers, scenes, outcomes) → a hook that uses unexpectedness and, optionally, an extremity cue **only if you deliver** → microcopy rules (buttons name the outcome; errors say what happened and how to fix it) → cut.
- **Output:** 3-5 variants per asset with the awareness level, angle and the metric that picks the winner, plus the swipe table. Next move `FIX`.
- **Guardrails:** no invented testimonials or stats; substantiate health/finance/"guaranteed" claims; disclose endorsements; avoid AI-sounding filler; over-promised hooks are clickbait.
- **Chains to:** `landing`, `experiment`, `social`.
- **Playbook:** `brand.md` §4, `marketing.md` §4.

### `seo` — a search, answer-engine and AI-citation plan
- **Use when:** "how do I get found on Google / ChatGPT / AI search?", "SEO plan", "keywords", "will programmatic SEO work?".
- **Not for:** the content calendar (→ `content`); a quick checklist sweep of a repo (→ `audit`, `ai-era.md` §4b).
- **Inputs:** ✱ the product, the buyer's queries or problems · read the site/repo for the technical floor · assume time horizon (months).
- **Method:** (1) intent map; start with **bottom-funnel and comparison pages**; (2) keyword research on a budget (Search Console, autocomplete, competitor sitemaps, forums); (3) topical depth over page count; (4) page briefs with a unique angle (first-party data, examples, an opinion with evidence); (5) programmatic only with unique data per page (scaled content abuse is spam however it's made); (6) the technical floor; (7) links and branded mentions earned (not schemes); (8) answer-first passages for AI answers; `llms.txt` shows no measurable effect; (9) measure.
- **Output:** intent map → the first 10 pages in order with briefs → technical fixes (`file:line`) → the link/mention plan → a 90-day timeline → one leading indicator. Next move `BUILD` (page 1) / `FIX`.
- **Guardrails:** SEO takes months: if you need customers this month, add outbound or partners in parallel; no thin templated pages; no link schemes.
- **Chains to:** `content`, `landing`, `copy`.
- **Playbook:** `channels.md` §2, `ai-era.md` §4-4b, `marketing.md` §5.

### `content` — an engine, not a calendar
- **Use when:** "what should I publish?", "content strategy", "start a newsletter/blog/YouTube", "I post but nothing happens".
- **Not for:** one short-form post or hook (→ `social`); search strategy (→ `seo`).
- **Inputs:** ✱ the buyer and their jobs · your capacity (hours/week) · assume one medium.
- **Method:** pick the medium that compounds and fits how the buyer learns → **three pillars** with a point of view → a cadence you can sustain 6 months → one-to-many *with transformation* → every piece points to something you own → teach, leave the method for the follow → proof content → a distribution plan per piece → measure what pays.
- **Output:** pillars with POV · a 4-week calendar (format, hook, CTA, distribution) · briefs for the first five pieces · one measurement table · a stop rule. Next move `BUILD` (piece #1).
- **Guardrails:** quality consistency beats volume; no unedited reposts; views aren't customers; build-in-public is demand evidence only if people give time, intros or money.
- **Chains to:** `social`, `seo`, `retain` (the list).
- **Playbook:** `channels.md` §3, `marketing.md` §5-6.

### `social` — platform-native posts, hooks and formats
- **Use when:** "make me a reel / carousel / thread", "hooks for my app", "which format should I make?", "how do I market on TikTok/Instagram/LinkedIn/X".
- **Not for:** a content calendar (→ `content`); paid distribution (→ `ads`).
- **Inputs:** ✱ the product, the platform and the audience · assume the problem moment (when would someone need this?).
- **Method:** **problem first, product second**: make the video about the viewer's problem, show it going away, let the product be part of how; hooks (curiosity gap, number, myth-bust, loss, identity, before/after, a face) with unexpectedness and, optionally, an extremity cue that you then deliver; **format arbitrage** when asked (small accounts with outsized views per follower → label formats → chart demand vs supply → fill high-demand, low-supply formats with your own substance; beware survivorship and "views aren't customers"); platform signals (watch time and reshares; saves and sends; searchable captions); comment-to-DM only through official APIs.
- **Output:** 10 hooks · 3 scripts (15-30 s: problem on screen → fix → result → pinned CTA) · the format map if arbitrage was run · a one-week schedule · the numbers to watch. Next move `BUILD` (record post #1).
- **Guardrails:** `[test]` claims stay tests; disclose paid or incentivized promotion; no unverified algorithm weights; repurposing must transform.
- **Chains to:** `content`, `experiment`, `copy`.
- **Playbook:** `channels.md` §4, `marketing.md` §5-6, `features-mechanics.md` §5.

### `ads` — paid acquisition (earn the right first)
- **Use when:** "should I run ads?", "Facebook/Google/Meta/TikTok ads", "my ads aren't working", "what's my CAC ceiling?".
- **Not for:** organic channel choice (→ `market`); landing page fixes (→ `landing`).
- **Inputs:** ✱ the offer, price and margin, the landing page · current conversion with organic/warm traffic · budget.
- **Method:** preconditions (all four): the offer converts without ads; a CAC ceiling from unit economics; tracking you trust (server-side for purchases); a matching landing page. Then **channel by intent** (search for panic and high-intent jobs, social for planned or latent-need purchases); a **small time-boxed test with a kill rule set in advance**; test angles before variations; measure blended CAC/MER and payback, not just platform dashboards; scale in steps; policy and special-category checks.
- **Output:** test plan table (hypothesis · audience/keywords · creative angles · budget · duration · success threshold · kill rule · tracking) → the tracking checklist → or a "not yet" with the cheaper thing to do. Next move `BUILD` / `DECIDE`.
- **Guardrails:** ads before the offer converts buy a leaky bucket; never fake reviews, urgency or testimonials; regulated categories run the risk gate; before ~product-market fit usually *no*.
- **Chains to:** `landing`, `unit`, `experiment`.
- **Playbook:** `channels.md` §5, `growth.md` §1, §8.

### `liftoff` — the public launch (and the week after)
- **Use when:** "how do I launch?", "Product Hunt / Show HN / Reddit launch", "launch checklist", "post-launch analysis", "what do I do after the spike?".
- **Not for:** getting the first 10 customers by hand (→ `launch`).
- **Inputs:** ✱ what's launching, the audience, the date · read the repo for readiness gates.
- **Method:** (1) **is there something worth announcing?** (2) **readiness gates** (signup and core flow, payments in test and live, analytics and activation event, error tracking and uptime, **rate limits and spend caps**, legal pages, support inbox, rollback, risk gate); (3) the T-14 → T+14 timeline with one primary channel and one or two supporting; native drafts per channel; (4) launch-day conduct (reply to everyone; no vote rings; follow each community's rules); (5) the week after: convert, follow up personally, publish the story; (6) the **readout**: traffic and signups by source → activation → paid → week-1/4 retention → qualitative themes → incidents → cost → decision (double down / iterate / stop / change segment) → next 30 days.
- **Output:** readiness pass/fail, the timeline with assets, per-channel drafts, the readout template and the decision rule. Next move `BUILD` (assets) / `FIX` (a gate).
- **Guardrails:** spikes decay: judge by activation and week-4 retention; don't manipulate ratings or rankings (store rules); never launch with unmetered expensive endpoints.
- **Chains to:** `grow`, `retain`, `feedback`, `week`.
- **Playbook:** `channels.md` §6, `launch.md` §3, `ai-era.md` §5.
