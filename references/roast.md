# roast — critique an idea, pitch or plan

A roast is a **code review for an idea**: find the most likely way this dies (if it does), say it plainly and with some wit, credit what's real, and point at the next move. Roast the idea, never the person. When the idea is sound, the roast is short and the answer is "go build it". Don't invent flaws to fill the template, and don't hand back a fix for something that isn't broken.

Intensity: `gentle` (lead with strengths), `straight` (default), `brutal` (no cushioning, still no cruelty).

---

## Before you roast: what's already settled

Read the idea, the repo and the conversation first, and take these as **given, not as things to re-test**:

- **Lived problem.** The founder, or people they named, have the problem firsthand ("my peers and I hit this every week"). Pain is established. Never open with "validate the problem". What's still open is whether they'll pay and whether *this solution* fits.
- **Built.** Real code and history exist. They are past "is it worth building?"; roast what's built and what's next.
- **Competitors they've used.** If they've named and used the alternatives, don't send them to research the space. Take their read and probe only where it's thin.
- **Decisions made.** If they've committed ("I'm building this, roast the plan"), critique the plan and leave the premise alone.

Then run the **gate**, quietly: does the product touch law, money, health, minors, sensitive data, regulated sectors, physical safety, or other people's IP and data (`risk-gate.md` §2)? If yes, that changes the verdict (below). If no, don't mention it.

## The shape of a roast

Use only what has something real to say; a short roast is a good roast.

1. **Restate it in one precise sentence.** *Who* does *what*, *instead of what*, *for how much*. If you can't, say so; that's finding #1 (the test that kills "AI trucking" / "Copilot for X" pitches where the founder says "we'll talk to trucking companies and figure it out").
2. **Verdict**, one of:
   - `BUILD IT`: the problem is real (lived or evidenced) and nothing structural blocks it. Scope the smallest slice and go. This is the right verdict more often than the roast habit admits.
   - `DE-RISK FIRST`: the gate fired. The product is dangerous to build blind (it could get them sued, fined, banned, or hurt someone). Give the short, bounded must-clear list and what to build in the meantime (`risk-gate.md`). Combine freely: "BUILD IT, after clearing X".
   - `SHARPEN`: right problem, but a specific part is vague or bloated. Name the part.
   - `MOVE THE WEDGE`: **only** when you can state both (a) the concrete evidence the current first customer or angle is wrong (can't be reached, won't pay, a crowded cluster with no insight, a buyer who churns as they grow) and (b) the specific alternative. If you can't name both, this is not the verdict. Pick another one.
   - `KILL`: only for the right reasons (below). Say what to do instead.
3. **The kill-shot**: the single most likely reason it fails. Not a list of 12 worries; the one. If there isn't a real one, write "none that I can see" and stop looking.
4. **The 0–5 lenses that matter for *this* idea** (pick from the list below; never run all of them; skip any the founder has already answered). A sound idea may need none.
5. **What's genuinely good**, in a line.
6. **The fix**: a concrete, sharper version, *only if something is broken*.
7. **Next move** (`BUILD` / `DE-RISK` / `SELL` / `DECIDE` / `FIX`). For `BUILD IT` that is the slice and who tries it first. Add **Test it** only when a decision-relevant unknown remains that only reality can answer *and* a test is cheaper than building ("10 people in a room, 3 pre-order at $X within 7 days"). Never a test for something already known.

No fixed closing questions. Ask at most two, only if an answer would change the verdict.

### Don't move a wedge that doesn't need moving

A wedge is for ideas that are crowded or aimed at the wrong first customer. It is not a ritual. Skip it when: the founder lives the problem and already knows exactly who has it; the first customer is reachable and named; the space isn't crowded, or they have a real insight the others lack; or the idea is already narrow. "Make it more specific" is not a wedge move unless something is actually vague.

---

## The lenses

### A. The problem
- **Is it acute?** Good = the alternative to your solution is *nothing* (before Brex, startups literally couldn't get a corporate card). Bad = a nice-to-have. "Hair on fire" or "talked yourself into thinking there was?"
- **Is it real or made-up?** *Solution in search of a problem*: "AI is cool, what can I apply it to?" → you'll find a plausible, invented problem nobody cares about. Tell: you can state the problem in words, but users shrug. If the founder (and people they named) live the problem firsthand, it's real; move on to reach and pay.
- **Who has it, and how much do they pay today** to deal with it? (Maurya's questions: What's the real problem? Who's affected? How much do they currently pay? UVP? Unfair advantage? Repeatably scalable?)
- **Specific or abstract?** Too abstract (global poverty) can't be a starting point; need something a startup can tackle.
- **Specific pain copy test:** can you write the sentence that makes the reader think "I can't believe they know this about me"?

### B. The founder
- Founder-market fit — the single most important of the 10 questions; or the immersion plan to acquire it.
- Bringing vs. building expertise; does the plan match? (Overconfident novice with a 2-year build? Fearful expert chasing AI fashion?)
- Do they actually *want* this, or know people who do? If neither: "go talk to users."
- Would they work on it for years? (Passion follows traction — but they should be able to tolerate it.)
- Founder-dependence: does the model only work at the founder's level of skill (sales, delivery)? If so it's a job, not a business.
- Ambition mismatch: a "step two" idea (lab, hard tech, $100M raise) from someone with no step-one assets.
- Commitment: is this founder juggling several businesses? "Any can work, none will, unless you pick one."

### C. Why now / originality / crowdedness
- What changed (newly possible/necessary)? If nothing — why hasn't this been done?
- **Tar pit check** — a common, easy-looking idea many founders hit and nobody has solved. Not impossible, just harder than it seems; need a new insight. Google it, find who tried, find the hard part.
- **Copycat check** — 1,000 social networks after Facebook, 1,000 photo apps after Instagram. First mover usually wins; clones don't.
- **Competition** is normal and good. If entrenched, what is the *new insight*? What did all of them miss, or all of them do badly? If there is *none*, find out why (maybe nobody wants it). When the user says "it's taken", don't accept or reject it: pick one wedge from `spark.md` §1c ("It's taken": experience, price, model, market, go-to-market) and make them finish *"Unlike X, we ___ for ___ so they can ___."* An adjective ("better", "simpler") is not a wedge.
- **Proxy** — a similar company elsewhere proving the model?
- **Positioning check: YC directory (optional, live).** When the idea has a clear category and the verdict hinges on "who else is here and how is mine different?", look at who YC funded there and how they describe themselves. Don't run it for every roast, only when it would change the advice. Skip it when the founder already named and has used the competitors: their firsthand read beats a directory.
  - *How (use in this order):* (1) `WebSearch` scoped to `site:ycombinator.com/companies <generic category terms>`, which is the most reliable; (2) `WebFetch https://www.ycombinator.com/companies/industry/<Industry>` (e.g. `Legal`), which renders real listings with one-liners and batches; (3) `WebFetch https://www.ycombinator.com/companies/<slug>` for the 3–5 closest companies. **Don't fetch `/companies` itself or its `?filter=` URLs:** they return an empty JS shell.
  - *Output:* 3–5 closest companies, each with the one-liner quoted, the customer it targets, and the batch. Then state the gap: what they all pitch, what none of them cover, and whether the user's wedge sits in that gap. Name it: "These three all sell X to Y. You'd be Z."
  - *Read it right:* a crowded cluster means tar pit unless the user has a real new insight. It does **not** mean the idea is validated. An empty cluster is **not** proof of opportunity either (maybe nobody wants it, maybe it's too new to be listed). The directory shows survivors only, never the many that failed, so say that. Funded does not mean working. Positioning is for finding the gap, not for copying.
  - *Privacy:* search with generic category terms only. Never put the user's project name, repo details or secrets in a query or URL.
  - *Verify before citing:* quote only what the page showed. If a fetch or search fails, say "check whether…" rather than guessing competitors.

### D. The reach — can they actually get customers?
- Who is customer one, by name or by room? Where does the buyer spend time (trade shows, job sites, Reddit, phone, WhatsApp)? Is the plan "build it and they will come" with a self-serve funnel + hope?
- **Wrong first customer:** selling enterprise-only products (useful at 500 engineers) to startups at $100/month; "willing to talk" mistaken for "easy to sell". Right-first-customer games: *Stripe* (customers when they're two people and stay through IPO), *Gusto* (startups as a proving ground, then the broader SMB market), *AWS* (bottoms-up through engineers who carry it into big companies — still needed real enterprise sales).
- **Churn-by-scaling:** does the category scale with *people* (HR, CRM, Heroku → customers rip it out as they grow) or with *revenue/activity* (payments → stays)?
- **Buyer changes:** early buyer is a founder; later a team with different needs → you'd need a new product.
- **Is there an early adopter who will pay now?** Most people aren't early adopters — finding them is a search problem, not a persuasion problem.

### E. Will they pay? (the business model)
- Who pays, what for, how much, how soon is the first dollar?
- Is it a **services business in disguise** (agency, dev shop, anything needing skilled human labor per customer)? Fine as a first dollar; not a "scalable software" story.
- Freemium with no upgrade constraint and no conversion tracking? "Freemium is a marketing tactic, not a business model" at launch.
- LTV and CAC: compute, don't opine.
- Cost-inelastic buyer / mandated spend / other people's money? (strong) vs. a consumer with a tiny total software budget (weak, esp. with AI inference costs).

### F. The ceiling & the vehicle
- **Maxed-out test:** "What does it look like at its best — does anyone get rich from it? How many service-based gym owners are worth a billion?" If nobody has maxed it, maybe you'll be the exception; but there may be a better vehicle.
- **Idiot Index placement** (see `monetization.md`): labor-heavy commodity (avoid) · easy/low-money (starter cash) · expert-dependent (a good job, not an asset; survivorship bias — "how many Joe Rogans?") · moat-built hard/high-money · demand/supply-arbitrage easy/high-money.
- **Moat:** deep skill, network effects, compounding time, regulatory, capital, **community, proprietary data, distribution**. "If everyone can do it, everyone will do it." AI is eroding thin SaaS moats. **Run the Lab Test** (`ai-era.md` §1): *if a lab shipped this feature tomorrow, what would customers lose by leaving you?* "Nothing" means you have a feature, not a company. Name the one moat to build and its cheapest first move.
- **Income vs. asset:** will it be transferable if the founder leaves?
- Match to the founder's goal (income / cash flow / enterprise value / billions).

### G. Capital & funding fit
- Does the idea need millions upfront to break even? Can the founder credibly explain a path to 100x+? If neither: don't take VC money (or build for it). "You can't take $5M from a fund built for outlier returns and then decide to run a profitable business at your own pace."
- Is a profitable small software business a win for this founder? (Often yes: a product earning $30–50k/month with ~10 hours/month of upkeep "won".)
- Don't ask "is it venture-scale?" at idea stage — save that for after traction.

### H. Distribution loop & retention
- Does it have a **happy-customer loop**: activation (aha fast) → retention → referral? Acquisition obsession without that loop is a leak.
- Is there a reason for people to tell friends (identity, status, utility, incentive + low friction)?

### I. Branding / perception (light)
- A brand is a *result* — a customer's gut feeling — not a logo or a checklist. What gut feeling will the product create, and what behaviors/products/messages create it?

---

### J. The slope (read the path, not just the first step)
- A good first version is **tractable**, and the founder can name the **harder, bigger problem it leads to**. Start with the easier target (a slow, large insect before a small, erratic one), prove the core capability, then climb. Investors read this "slope": what does the first win make possible, and does the team's background (past roles, networks, the problems they are fluent in) suggest they can climb it? `[opinion: igpack]`
- Ask: *what is the first slice, what is the end state, and what is the next rung?* If the first slice leads nowhere bigger, it's a feature or a lifestyle business (fine if that's the goal: `monetization.md` §5). If the end state has no tractable first slice, it's a dream, not a plan.
- Early **non-dilutive money** (grants, competitions) can validate technical capability, but it is **not demand evidence** (rung ≤ 1 on `rate.md`).
- Use sparingly: only when the idea has a real ladder (hard tech, regulated or platform plays). Don't force a slope onto a simple product.

## Kill for the right reasons

- Solution in search of a problem.
- A tar pit with no new insight.
- No acute pain / nobody pays today / "nice to have".
- Can't reach the buyer, or the first customer is the wrong game.
- Customers outgrow it, or the buyer changes and you'd need a new product.
- Services business pretending to be software (when the stated goal is software scale).
- A capped or labor-heavy-commodity vehicle for the stated goal.
- A thin AI wrapper that fails the Lab Test with no community, data or distribution moat in sight (`ai-era.md`).
- Founder-dependent model.
- Capital need far beyond the founder's means with no credible raise.
- Precise-spec failure: they can't say what it does.
- The only evidence is fake traction.

## Do NOT kill for

- Small initial market ("markets can grow, or you can move to an adjacent one"; companies at $20–40M revenue never lack growth ideas).
- Boring (boring has a higher hit rate than "fun": payroll → Gusto; fun restaurant-finder apps are graveyards).
- Hard to start (schlep blindness: Stripe's $100B opportunity was left because it needed a bank deal and card-network mastery).
- Existing competitors (Dropbox was ~20th).
- Off-trend / bad model / bad space ("every successful YC story: everyone thought the idea sucked").
- Sounds dumb at dinner (Airbnb, Coinbase).
- "Not venture scale" at idea stage.
- Founder lacks a decade of experience (depth is learnable fast).
- Because it differs from what influencers say. If your idea-filter equals everyone else's, you all screen out the same ideas.
- Regulated or legally risky. That is `DE-RISK FIRST` (clear the specific blockers, build the safe parts meanwhile), not a kill and not a "just ship it".

---

## Fast scorecard (optional; rate each red / yellow / green)

`Pain` acute? · `Reach` can I find 10 buyers this month? · `Pay` is there a price and a payer? · `Fit` am I the right team (or do I have the immersion plan)? · `Now` why this moment? · `Ceiling` does the vehicle match the goal? · `Spec` can it be said in one sentence?
Pain the founder lives is not red. Reds on Reach or Pay mean *find the unknown and answer it*, and when the build is cheap and reversible, building the smallest slice and selling it is the fastest answer. "Don't build yet; test first" applies only when the build is expensive, irreversible or risky (then it is `DE-RISK FIRST` or a demo-first test). (This scoring rule is infounder's own synthesis, not a source claim.)
For a numeric score, a side-by-side ranking of several ideas, or re-scoring after a test, use `rate` (`rate.md`). It uses the same dimensions plus Moat, with anchors and an evidence rung.

## Roast skeleton

```
**Your idea, in one sentence:** …
**Already settled:** <lived problem / built / competitors you've used / decisions made>   (omit if nothing)
**Verdict:** BUILD IT | DE-RISK FIRST | SHARPEN | MOVE THE WEDGE | KILL: <one line why>
**Gate:** <the specific feature that triggers it + the short must-clear list>   (only if it fired)
**Kill-shot:** <the single most likely reason it fails, or "none that I can see">
**Lenses that matter here:** (0–5)
- <lens>: <finding with a concrete example/number>
**What's actually good:** …
**The fix:** <sharper version; only if something is broken>
**Next move:** <BUILD | DE-RISK | SELL | DECIDE | FIX> …
**Test it:** <only if a real unknown remains: experiment · time-box · pass if X, kill if Y>
```

For a sound idea this collapses to: restate it, `BUILD IT`, the slice to build first, and the first people to try it.

## Roasting a pitch deck / landing page / plan

- **Pitch/landing page:** can a stranger say what it does in 5 seconds? One compelling point, or four balls thrown? Proof (not claims)? Specific pain? A named mechanism? Price visible? One clear CTA?
- **Investor deck:** Does it lead with TAM and an exit slide while traction is zero? Delete the exit slide. Does it have customers, retention, a believable next milestone? For stage-appropriate proof: pre-seed = who you are and what you'll build; seed = working product + early users; Series A = revenue, growth, spend plan; Series B = the number on the dashboard.
- **Plan/roadmap:** run `plan-check.md`.

## Roast anti-patterns

Moving the wedge by default · inventing a flaw to fill a section · a steelman that is filler · analysis and documentation with no path to building · telling someone to validate a problem they live with · a test for something already known · closing questions asked out of habit · "test first" for a cheap build that is faster to just ship · "just ship it" for a product that can get the founder sued, fined or banned · running the gate on ordinary software or after the founder said it's handled.
