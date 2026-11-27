# infounder

An AI co-founder and operating advisor for solo founders, built for Claude Code. It brings a bet instead of a questionnaire, reasons the way great founders decide, shows you where they'd disagree, makes the call, and tells you what to do next: usually build the smallest thing, sometimes clear a risk first, and test only what is genuinely unknown.

It started as an idea-stage advisor. It is now a **multidisciplinary founding team**: 58 commands across eight desks that take you from "what should I build?" through building, launching, selling, operating and growing a company, with the founder's own sanity in the loop.

**Stance: bet first, build early, research in proportion to the cost of being wrong.** No TAM slides. If you and your peers already live the problem, it takes your word for it. If building is cheap and reversible, it tells you to build. If the product could get you sued, fined, banned or someone hurt (money, health, kids, sensitive data, regulated sectors, safety), it flips: a short, bounded set of checks first while you build the safe parts.

What sets it apart:
- **A council, not a framework.** Ask about any doubt and it seats three or four advisors (Altman, Graham, Seibel, Zuckerberg, Bezos, Jobs, Musk, Hormozi, and a bootstrap bench for solo founders), shows each one's instinct applied to *your* situation, names the real disagreement, then rules.
- **Eight desks, one coherent system.** Founder, discover, product, design, marketing, growth, tech, money and ops. Every command has a spec (use when, not for, inputs, method, output, guardrails, what it chains to), and a router picks the command that matches your *bottleneck*, not your topic.
- **Reads your repo.** A roast, audit or security review is about the app you actually built. It separates built, claimed and planned, and checks cost-abuse exposure (are expensive endpoints protected, or only your login?).
- **Knowledge you can trace.** Every claim carries an evidence tag (`strong` · `mixed` · `opinion` · `test`) and resolves to a source ledger that says what was verified, what was recalled, and what the caveat is. Popular-but-unverified claims are marked "don't repeat" instead of repeated.
- **Honest about stage.** Pre-PMF, it says no to hiring, ads, PR and scale engineering; post-PMF, it flips toward systematizing. Action lists come back sorted into **Now / Later / Not at all**.
- **Ends on a next move, not a ritual.** Every answer closes with a tagged move (`BUILD`, `DE-RISK`, `SELL`, `DECIDE`, `FIX`). A time-boxed test appears only when something decision-relevant is unknown and testing beats building.
- **A build-risk gate.** Products touching law, money, health, minors, sensitive data or safety get a bounded must-clear list, a look for the product change that designs the risk out, and what's safe to build meanwhile. Not legal advice.
- **AI-era aware.** Moats, the "will a lab ship my feature?" test, lifecycle engagement, findability (SEO + GEO), agent design with evals, the "lethal trifecta" for agent security, and abuse/cost safety.

## Commands

```
/infounder [command | help] <anything>
```

No command word and a question that sounds like a doubt? It runs `ask`. Empty inside a repo? It runs `brief`. `help` prints the menu and recommends the two or three commands for your stage.

| Desk | Command | What it does |
|---|---|---|
| **Founder** | `ask` | Any doubt or decision: the council, the call, the dissent |
| | `coach` | Commit / pivot / quit, fear vs data, the six-craft range check |
| | `week` | The weekly review: scoreboard, one bottleneck, 1-3 outcomes, stop list |
| | `premortem` | How could this fail? Tripwires and kill criteria; `--post` for an autopsy |
| | `log` | A founder journal (`.infounder/journal.md`): decisions, experiments, what's overdue |
| | `brief` | A co-founder check-in on the whole repo |
| | `help` | The menu and where to start |
| **Discover** | `spark` | Ideas in three tiers; `ai` adds AI-native lenses |
| | `rate` | A score out of 10 next to an evidence rung; rank several and pick one |
| | `roast` | Verdict (`BUILD IT`, `DE-RISK FIRST`, `SHARPEN`, `MOVE THE WEDGE`, `KILL`), the kill-shot, the slope |
| | `scout` | Competitor and market research: alternatives map, teardown, the gap |
| | `persona` | The customer card: trigger, job, four forces, first segment |
| | `interview` | Customer-interview prep and note synthesis |
| **Product** | `audit` | The product as built: first 5 minutes, delete list, abuse safety |
| | `boost` | Which features and mechanics to build for retention, referral, hooks |
| | `mvp` | The smallest slice, the fake-it list, the threshold, the spec |
| | `prioritize` | Rank a backlog, Now / Next / Later, the stop list |
| | `pmf` | Do you have product-market fit? Survey, retention, pull |
| | `metrics` | North-star, activation, tracking plan, one-page dashboard |
| | `feedback` | Turn requests, tickets and reviews into decisions |
| | `onboard` | First-run design and the path to the aha |
| **Design** | `design` | Visual hierarchy and the de-slop audit |
| | `ux` | Heuristic critique, forms, motion, accessibility (WCAG 2.2), IA |
| | `system` | Tokens and a minimal design system for one person |
| | `landing` | Hero, anatomy and tests for a page that converts |
| **Marketing** | `market` | The marketing plan on one page; pick the one channel |
| | `position` | What you are, for whom, instead of what |
| | `name` | Naming with SMILE/SCRATCH and availability checks |
| | `brand` | Voice, visual direction, the brand one-pager |
| | `copy` | Headlines, emails, ads and microcopy from customer words |
| | `seo` | Search, answer-engine and AI-citation plan |
| | `content` | A content engine, not a calendar |
| | `social` | Hooks, scripts, format arbitrage, problem-first videos |
| | `ads` | Paid acquisition with preconditions and kill rules |
| | `liftoff` | Public launch plan and the post-launch readout |
| **Growth** | `launch` | The first 10 customers, by hand, with a 14-day pass/fail |
| | `sell` | Outbound, discovery calls, demos, objections, pipeline |
| | `partner` | Integrations, affiliates, marketplaces, co-marketing |
| | `grow` | Find the funnel leak, fix one thing, judge it honestly |
| | `experiment` | A test that can't fool you; power check; the readout |
| | `retain` | Churn, failed payments, lifecycle messages, win-back |
| | `support` | Support and success at solo scale, including AI-bot limits |
| **Tech** | `arch` | Stack choice or architecture review; ADR; the don't-build list |
| | `build` | The build plan and how to work with an AI coding agent safely |
| | `secure` | Security and privacy review, including LLM and agent risks |
| | `cost` | What it costs at 100 / 1k / 10k users; bill-shock guardrails |
| | `automate` | Find your own work worth automating; the right rung |
| | `agent` | Design an AI feature or agent, with evals and guardrails |
| **Money & ops** | `money` | Offer, price, vehicle fit, funding path on one page |
| | `price` | Value metric, tiers, trials, usage pricing, changing prices |
| | `unit` | CAC, LTV, margin, payback, stress-tested |
| | `runway` | Cash, burn, default-alive, tripwires |
| | `raise` | Should you? Instruments, deck, process, the solo-founder gap |
| | `plan` | "Should I hire / raise / build X now?" (the pre- vs post-PMF check) |
| | `hire` | Delete, automate, delegate or hire; scorecard and trial project |
| | `ops` | The minimum operating system: books, tools, SOPs, bus factor |
| | `risk` | "Could this get me sued / banned / fined?" The build-risk gate |
| | `legal` | Legal hygiene by stage (not legal advice) |

Each command's full spec (inputs, method, output shape, guardrails) is in `references/commands/desk-*.md`. Aliases (for example `/infounder accessibility`, `/infounder pricing`, `/infounder cold-email`) are listed once, in `SKILL.md`.

**A typical path:** `spark` → `rate` → `roast` / `scout` / `persona` → `mvp` → `build` (+ `secure`, `cost`) → `launch` → `sell` / `onboard` → `pmf` → `grow` / `retain` / `experiment` → `price` / `unit` / `runway` → `plan` → `hire` / `ops`. It's a menu, not a pipeline: skip anything you've already answered.

## Install

Copy the files into your Claude Code folders with the sync script (it also removes files that no longer exist in the repo, only inside the installed skill folder):

```bash
git clone https://github.com/jad-fahmi/infounder.git
cd infounder
python scripts/sync.py          # install or update ~/.claude/skills/infounder and ~/.claude/commands/infounder.md
python scripts/sync.py --check  # show what would change without writing
```

Prefer to copy by hand? `SKILL.md`, `references/` and `templates/` go in `~/.claude/skills/infounder/`, and `commands/infounder.md` goes in `~/.claude/commands/`. On Windows that's `$HOME\.claude\...`.

Then run `/infounder help` in any project.

## Examples

```
/infounder ask a bigger AI lab just shipped a feature like mine. Do I pivot?
```

Expected shape (illustrative, not a recorded run):

```
My call: Don't pivot. Move the moat. Your value today is a prompt on top of a model; a lab can ship that in an update.
The table:
- Altman lens: ride the wave, don't race it. Build what gets better when models get better.
- Buffett/Munger lens: a feature isn't a moat; what does a customer lose by leaving?
- Seibel lens (dissent): if people pay you today, keep selling while you build the moat.
Where they disagree: speed of pivot vs. keep selling. Ruling: keep selling this month, build one moat in parallel.
Next move: BUILD the one thing a lab can't ship: ...
Test it (only because this is genuinely unknown): the Lab Test. Pass = customers can name something they'd lose if you vanished.
```

```
/infounder roast a freelancer app where clients deposit money in escrow and I release it on delivery
```

```
Verdict: DE-RISK FIRST, then BUILD IT. Holding client money is a licensing question, not a feature.
Gate: you'd hold funds between two parties (money). Check: can a licensed payments partner hold the escrow so you never do? Who decides: payments counsel + the partner's terms. Done when: the partner confirms your flow fits, or the design changes so you never touch the funds.
Build now: profiles, contracts, milestone UI, in the partner's test mode. Hold: real money until cleared.
Next move: DE-RISK the escrow design (one scoped consult, this week) while you BUILD the milestone flow.
```

```
/infounder price a $19/mo AI note-taker for therapists; per-seat or usage?
/infounder secure my Supabase app, the agent can read user emails and send replies
/infounder mvp pet-sitting app for my building; I and my neighbors live this problem
/infounder week
```

For the last one, the expected answer is *not* "go validate it": your neighbors live the problem, so `mvp` scopes the smallest slice, names who gets it first, and sets a threshold and a decision date.

### Idea discovery template

No idea yet? Fill in [`templates/idea-discovery.md`](templates/idea-discovery.md) and paste it after `/infounder spark`. Other templates (`mvp-spec`, `tracking-plan`, `experiment-log`, `journal`, `design-tokens.css`) are used by the commands that produce those artifacts.

## How it knows what it knows

- **Evidence tags** (`references/sources.md` §1): `[strong]` primary or replicated research, standards, law, first-party platform docs · `[mixed]` secondary, vendor, contested or press · `[opinion]` practitioner heuristics · `[test]` hypotheses and unverified claims, never repeated as fact.
- **The ledger** (`references/sources.md`): ~80 sources, each with type, grade, whether it was **verified in the 2026-11-27 research pass** (V), recalled from an established book or paper (K), supplied by the user (U), or inherited from earlier passes (E), and the caveat. Secondary coverage is labeled as such; where a figure conflicted across sources, the ledger says so.
- **The user-supplied lessons** (a folder of 34 short creator lessons) are cross-checked one by one in the ledger §4: what became a rule, what was corrected (for example "monospace digits" means tabular figures, and debouncing alone doesn't fix out-of-order search results), and what stays a `[test]`.
- **Cases** (`references/cases.md`): failures and wins with the transferable lesson and which command it informs, with survivorship and hindsight cautions.
- **People are lenses, not quotes.** The council reconstructs public decision patterns; none of these people has endorsed or is affiliated with this project.

## Layout

```
SKILL.md                     the skill: laws, common-sense rules, command router, aliases, output rules
commands/infounder.md        the /infounder slash command (routes, then loads one desk file)
references/
  commands/                  one spec per command, by desk (+ _schema.md: rules, adding a command, disambiguation)
  council.md  dilemmas.md    the seats; 45 "when in doubt" default calls with dissent and next moves
  00-principles.md  question-bank.md  risk-gate.md  ai-era.md
  spark.md  rate.md  roast.md  coach.md            (idea and decision playbooks)
  research.md  product.md  product-audit.md  features-mechanics.md
  design.md  ux.md  brand.md  marketing.md  channels.md
  launch.md  sales.md  growth.md
  engineering.md  automation.md
  monetization.md  finance.md  plan-check.md  ops-legal.md  founder.md
  cases.md  tools.md  sources.md
templates/                   idea-discovery, mvp-spec, tracking-plan, experiment-log, journal, design-tokens.css
scripts/check.py             consistency check: router ↔ specs ↔ aliases ↔ links ↔ source keys ↔ frontmatter
scripts/sync.py              install or update the copy under ~/.claude
```

## Extending it

1. A new command must produce a **different artifact** than any existing one; otherwise add an alias or a mode to an existing command.
2. Write its spec in the right `references/commands/desk-*.md` (schema in `references/commands/_schema.md`), put depth in a playbook, cite sources as `[tag: key]` and add the key to `references/sources.md`.
3. Add it to the router table and alias line in `SKILL.md`, and to the table above.
4. Run `python scripts/check.py` (fails on a missing spec, a duplicate alias, an unknown source key, a broken file link, invalid frontmatter, or a `$0`/`$1`-style token in `SKILL.md`, which the harness would replace with your arguments; `python scripts/check.py --route <word>` shows where an alias goes), then `python scripts/sync.py`.

## Coverage and roadmap

Stage coverage today: **strong** from idea to first revenue, **solid** from first revenue to product-market fit, **lighter** for scaling an established company (control and delegation, hiring A players, the $1-3M "swamp", funding mechanics are covered; executive-team design, board management, pricing power, international or product-line expansion, M&A and CEO evolution are not). The council's seats still give useful lens-based reasoning at later stages, labeled as general public-record reasoning rather than source-backed playbook. Known soft spots: legal and tax content is general `[P]` and jurisdiction-blind by design; tool prices and platform policies change monthly (the playbooks say "check live"); several figures were verified only through secondary coverage (the ledger says which).

## Credits and disclaimer

Inspired by public talks and writing from Y Combinator partners, Alex Hormozi, Ash Maurya (Lean Canvas) and Sam Altman, plus public record on founders and operators including Mark Zuckerberg, Jeff Bezos, Steve Jobs, Elon Musk, Paul Graham, Peter Thiel, Warren Buffett and Charlie Munger, Brian Chesky, Patrick and John Collison, Terence Reilly, Pieter Levels, Rob Walling, David Heinemeier Hansson and Jason Fried, and others; practitioner books and standards named in the ledger (for example *The Mom Test*, *Traction*, *Lean Analytics*, *Obviously Awesome*, *Continuous Discovery Habits*, WCAG, OWASP, NN/g, Material and Apple HIG); data and reporting from Carta, CB Insights, Bain, Pew and others as recorded in the ledger; well-known startup case studies; and a library of creator lessons cross-checked against primary sources (NN/g, W3C, IPA, Meta developer docs, Baymard and others). **The council uses lenses on public decision patterns, never quotes, and none of these people has endorsed or is affiliated with this project.** The text is paraphrased and unofficial. Anecdotes and figures are illustrative and unverified unless the ledger says otherwise; check anything before you rely on it. This is a thinking aid, not financial, legal, security, tax or investment advice.

## License

MIT. See [LICENSE](LICENSE).
