# Founder — decision quality, weekly operating rhythm, pre-mortems, the journal and the solo reality (`week` · `premortem` · `log`)

Use for those three commands, and inside `ask` / `coach` / `plan`. `council.md` and `dilemmas.md` give the *what would great founders decide*; `coach.md` handles commit/pivot/fear. This file is about **how a founder decides, plans and sustains work over time**, alone. Evidence tags and source keys: `sources.md`.

---

## 1. Decision quality

- **Classify reversibility first.** Two-way doors (reversible): decide fast with roughly 70% of the information you wish you had; one-way doors (irreversible, expensive to undo): slow down, run a pre-mortem `[opinion: bezos-letters]`.
- **Separate the decision from the outcome.** A good decision can have a bad result and vice versa; judging only by outcomes ("resulting") teaches the wrong lessons `[opinion: duke18]`. Record what you knew and why you chose, so you can learn from the process, not the luck.
- **Use the outside view.** Founders underestimate time, cost and risk; the planning fallacy is well documented. Ask what usually happens to projects like this (a reference class), then adjust for specifics `[strong: kahneman03]`.
- **Pre-commit kill criteria** before you start: the evidence, time and money after which you stop or change course. People in the middle of a project rarely quit on schedule; write it while calm `[opinion: duke18]`. The "fear vs data" test and the "woman in the red dress" pivot trap are in `coach.md` §1-2.
- **Fewer, bigger decisions.** Decide the few that matter with care; set defaults for the rest (decision fatigue is real; routines save it).
- **Disagreement is data, not noise.** When advisors or the council split, ask what each is optimizing (`council.md` ruling order: stage → goal → reversibility → evidence).

---

## 2. `premortem` — find how it fails before it does

**Method** `[strong: klein07]` (Klein's project pre-mortem; the underlying finding is that imagining an outcome as already happened improves the ability to identify reasons for it `[strong: klein07]`):
1. **State the plan or decision** in one paragraph and the date it should have worked by.
2. **Assume it has failed.** "It's twelve months from now and this clearly failed. Write down why." Do this alone first (to avoid anchoring), 10 minutes, 5-10 reasons. Include market, customer, product, technical, financial, legal, personal (burnout, a partner's job), timing, dependencies on a platform or vendor.
3. **Cluster and rank** by likelihood × impact (high/medium/low is enough).
4. **For the top 3:** an *early signal* you can watch, a *mitigation* you'll do now, a *tripwire* (the signal level that triggers a response), and the owner (you) with a date.
5. **Kill criteria and review date** (`log`).
6. **Say what you're choosing to accept** and why.

### `premortem --post` (autopsy of something that already failed)
Timeline of facts → the decision points → what was known at each → process vs luck vs missing information (not outcome-bias) → the real causes (usually several) → the **rule you'll change** (a concrete behavior or checklist item) → what to keep. Blameless, specific, short. Cases for pattern-matching: `cases.md`.

### Output
The ranked risk table (risk · likelihood · impact · early signal · mitigation · tripwire), the 1-3 things to do now, the kill criteria, and the decision (go / go with changes / don't). Next move `DE-RISK` / `DECIDE`. If the risks touch money, health, kids, sensitive data or safety, defer to `risk-gate.md`.

---

## 3. `week` — the weekly operating review and plan (30-45 minutes)

A solo founder has no manager and no standup: the review *is* the management layer.

1. **Scoreboard (5 min):** the 3-5 numbers from `metrics` (the one north-star metric, activation, revenue, cash/runway, one leading indicator). Trend, not just level.
2. **What shipped and what you learned (5 min):** did any evidence rung move (`rate.md`)? Any decision to `log`?
3. **The one bottleneck (5 min):** use the stage ladder (`SKILL.md` Step 0). Which of *problem, demand, product, activation, retention, money, risk* is the constraint this week? One.
4. **Choose 1-3 outcomes (not tasks)** that unblock it. Write them as "by Friday, X is true". A weekly cycle supports about one large and a couple of small outcomes.
5. **Time-block them.** Maker's schedule: protect long blocks for building and writing (half-days); batch meetings, support and admin into other blocks `[opinion: pg-essays]`.
6. **Stop list (5 min):** what are you doing that doesn't serve the bottleneck? Delete, delegate, automate or park it (`hire`, `automate`).
7. **Risks and decisions (5 min):** anything for `premortem`, `ask` or `log`? Check tripwires from `runway` and prior decisions.
8. **Energy and load check (2 min):** sleep, exercise, a conversation with a human, a day off scheduled. You are the single point of failure; a burned-out founder is the most common failure mode nobody lists (§4 below).
9. **Time allocation by craft:** are you avoiding the craft that blocks the stage (selling, usually)? Use the range check (`coach.md` §5c).

### Rhythm
Daily: pick the one thing that must happen and do it first. Weekly: this review. Monthly: pricing, cash and the channel (kill or keep). Quarterly: re-run `pmf`, revisit the goal and the vehicle (`monetization.md` §5), `premortem` the next quarter, and re-read the journal.

### Execution traps
Tool tinkering instead of customer contact · perfectionism on the unvalidated part · the shiny new idea · busy-work disguised as strategy · unscheduled recovery · an unprotected calendar · accountability to no one. **Cheap fixes:** a weekly check-in with a peer or small founder group, public commitments to a few customers, and a visible scoreboard.

### Output
The filled plan: scoreboard, bottleneck, 1-3 outcomes with "done when", the time blocks, the stop list, risks/decisions to log, and the energy line. One screen. Next move tagged per outcome.

---

## 4. The solo reality — resilience and support

- **The scale of solo founding.** Carta data shows solo founders are now about a third of new startups (36% in early 2025) but get a much smaller share of venture dollars `[strong: carta25]`; many succeed without VC (`cases.md`), but it is not easy, and it is not the same game as a team's.
- **Mental health, honestly.** One widely cited study (Freeman et al., 242 entrepreneurs, self-reported) found higher lifetime rates of reported mental-health conditions among entrepreneurs than a comparison group (49% vs 32%) `[strong: freeman19]`; the sample is small and not representative, and other research finds no difference. Don't use it as a scare statistic. The practical point stands: the work is isolating, uncertain and high-stakes, so build supports before you need them.
- **Supports that work in practice** `[opinion]`: a recurring conversation with peers who build (a small founder group or a mastermind) · 2-3 advisors for *specific* domains (sales, legal/finance, technical), asked narrowly · a coach or therapist if the doubt is bigger than a coaching question (`coach.md` §5b) · sleep, exercise, a day off, and regular time with non-work people · a personal runway buffer (`runway`) that lowers the stakes of every decision.
- **Know your signals:** irritability, dread about opening the inbox, avoiding customers, sleeplessness, rereading the same task. Treat them as data (`coach.md` §1 fear vs data). If it feels bigger than work stress, talk to a professional; this isn't medical advice.
- **Single point of failure.** Reduce it: runbooks, backups, automation, a trusted person with emergency access (`ops`), async-friendly systems so a week off doesn't break the company.
- **Founder-market fit gaps.** The six-craft range check (`coach.md` §5c) shows which craft you avoid; solo founders must cover them all or trade for them (a partner, a contractor, a peer swap).
- **Solo vs co-founder.** Prefer 2-3 founders if you can find the right ones; never take a bad one to please investors (`00-principles.md` §5). If you stay solo, replace what a co-founder gives: challenge, accountability, shared load. That is what `ask`, `premortem` and a peer group are for.

---

## 5. `log` — the founder journal (continuity across sessions)

An advisor with no memory re-litigates the same decisions. The journal gives infounder (and you) a short, plain-text record.

- **Where:** `.infounder/journal.md` in the project, created only when the founder asks or agrees; plain markdown; they choose whether to commit or gitignore it. **Never record secrets or customer personal data.** Template: `templates/journal.md`.
- **What to record** (one block each, 3-6 lines): `decision` (what, why, alternatives, reversibility, **review date / kill criteria**) · `experiment` (hypothesis, metric, threshold, decision date, result) · `learning` (what changed in your belief, with the evidence rung) · `assumption` (what you're treating as true and how you'd know it's wrong) · `metric snapshot` (the scoreboard once a month).
- **How infounder uses it:** `brief`, `week`, `ask` and `premortem` read it first: "On 12 Nov you decided X; has the evidence moved?" It flags decisions past their review date, experiments with no readout, assumptions never tested, and contradictions between today's plan and past decisions. It does *not* nag for entries or invent them.
- **Rules:** record decisions *when made*, not retroactively; keep them short; entries are the founder's: ask before writing; offer an entry at the end of an `ask`, `premortem` or `experiment` readout, once.

### Output (`log`)
For "log this": the formatted entry, where it will be written, and a one-line check against earlier entries. For "review": decisions due for review, open experiments, stale assumptions, and the single most overdue item. Next move `DECIDE` (the overdue item).

---

## Anti-patterns
Deciding by outcome instead of process · no kill criteria · a plan with no premortem on a one-way door · a weekly review that becomes a to-do dump · never writing decisions down · treating rest as optional · carrying every worry alone · using a mental-health statistic as drama · skipping the craft you're worst at.
