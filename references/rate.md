# rate — score an idea, compare several, track one over time

`roast` finds the kill-shot and hands back a fix. `rate` puts a **number** on it, so ideas can be compared side by side and re-scored after each test. Use it when the user says "rate", "score", "grade", "out of 10", "which of these is best", "rank my ideas", or right after `spark` to pick one.

A rating is two numbers, always shown together:

- **Paper score (0–10):** how strong the idea looks on paper, across eight fixed dimensions. It's a *forecast*.
- **Evidence rung (0–6):** how far reality has confirmed it, using the evidence ladder (law 2). It's a *fact*.

A high paper score with a low rung means the idea looks promising and is ready to be *built and put in front of people*. It isn't proof of demand. Say so once when the paper score is 7 or higher and the rung is 2 or lower; don't repeat it as a warning on every rating.

*The rubric, weights and bands are infounder's own synthesis, not a source claim.*

---

## The eight dimensions

Score each 0–10 against the anchors. Use whole numbers. If you're unsure between two anchors, take the lower one.

| Dim | Weight | Question | 2 looks like | 5 looks like | 8 looks like |
|---|---|---|---|---|---|
| **Pain** | ×2 | Is the problem acute? | Nice-to-have; users shrug | Real annoyance, workarounds exist, people tolerate it | Hair on fire; the alternative is *nothing* or an expensive hack they already pay for |
| **Reach** | ×2 | Can they find 10 buyers this month? | "Build it and they'll come"; no named room | Knows the room but has no access yet | Names 10 buyers, or a room they're already in |
| **Pay** | ×2 | Is there a payer and a price? | Consumer with no budget; "we'll monetize later" | Someone would plausibly pay but no price set | A known payer who already spends on this problem, and a price set tonight |
| **Fit** | ×1 | Right founder? | No expertise, no immersion plan, no personal pull | Building expertise with a credible immersion plan | Lived the problem or worked in the industry; unfair access |
| **Spec** | ×1 | Can it be said in one sentence? | A category ("AI for X") | Clear who/what, fuzzy "instead of what" | Who · does what · instead of what · for how much |
| **Now** | ×1 | Why this moment? | Nothing changed; a tar pit with no new insight | Plausible tailwind, others are moving too | A specific change made it newly possible or necessary, and incumbents haven't moved |
| **Moat** | ×1 | Lab Test: what do customers lose by leaving? (`ai-era.md` §1) | Nothing; a prompt on a model | A workflow or habit, still easy to copy | A compounding asset: data, community, distribution or trust |
| **Ceiling** | ×1 | Does the vehicle match the goal? (`monetization.md`) | Capped or labor-heavy for the stated goal | Fits a smaller goal than the founder wants | Vehicle and goal match; someone has maxed this out and got rich |

**Paper score** = (2·Pain + 2·Reach + 2·Pay + Fit + Spec + Now + Moat + Ceiling) ÷ 11, rounded to one decimal.

**Knockout rule:** if Pain, Reach or Pay is **3 or lower**, cap the paper score at **4.9** and mark it `capped`. A great idea nobody can reach or pay for isn't a great idea yet.

**Stage adjustment:** at the idea stage, don't let a low Ceiling or Moat sink the score (law 8, "never kill for small initial market"). Score them honestly, but name the step that would raise them instead of treating them as a verdict.

**Lived experience counts.** If the founder and people they named suffer the problem firsthand, score **Pain** from that (and **Fit** from their position); don't cap it for lack of a survey. Lived pain proves the *problem*. It does not prove Reach or Pay, which need their own evidence. The rung below counts demand evidence only.

**The gate overrides the score.** If the product touches law, money, health, minors, sensitive data, regulated sectors or physical safety (`risk-gate.md` §2), show the score as usual and set the verdict to `DE-RISK FIRST` with the short must-clear list. A 9 doesn't make it safe to build blind.

## The evidence rung

| Rung | Means | Typical signal |
|---|---|---|
| 0 | Nothing | Just the idea |
| 1 | Opinions | "I'd use that"; friends, founders, investors nodding |
| 2 | Compliments | Enthusiasm from target users, waitlist sign-ups |
| 3 | Usage | Strangers use it without being chased |
| 4 | Pre-orders | Deposits, signed paid pilots, prepayment |
| 5 | Money | Paying customers at a real price |
| 6 | Repeat / referral | They renew, buy again, or bring others |

Free pilots, LOIs and testimonials from free users count no higher than rung 2. If the user doesn't say, check the repo for usage or payment evidence; if there is none, assume rung 0 and state that assumption. Rung 0 with a lived problem and a cheap build is *not* a reason to stall: it means the next rung comes from building and putting it in front of the people who live the problem.

## Verdict bands (same words as `roast`)

Check the rows top to bottom; the first match wins. If the risk gate fired, append `DE-RISK FIRST` to whichever band matches ("BUILD IT, after clearing X"); it never turns a `KILL` into a pass.

| Band | Rule |
|---|---|
| `KILL` | Paper < 4.0, or a knockout with no plausible fix. Say what to do instead. |
| `MOVE THE WEDGE` | Paper 4.0–5.9, Pain ≥ 6, Reach or Fit is the weakest dimension, **and you can name the specific alternative first customer or angle** and the evidence the current one is wrong. If you can't, use `SHARPEN`. |
| `SHARPEN` | 4.0–5.9 otherwise; name the weakest dimension and the concrete change |
| `BUILD IT` | ≥ 6.0 and rung ≤ 3: scope the smallest slice and build it |
| `DOUBLE DOWN` | ≥ 6.0 and rung ≥ 4: reality agrees, so commit (hand off to `money` / `launch` / `plan`) |

**Calibration:** most ideas land between 4 and 6. A 9 on any dimension needs evidence behind it, not just a well-argued case. If everything scores 7 or higher, you're grading the pitch, not the idea: re-score the weakest-looking dimension as if you were a skeptic.

---

## Output — one idea

```
**Rating:** 5.8 / 10 on paper · Evidence: rung 1 of 6 (opinions) · SHARPEN
**In one line:** <why this score, plainly>

| Dim | Score | Why | +2 if… |
|---|---|---|---|
| Pain ×2 | 7 | <concrete reason> | <what would raise it> |
| Reach ×2 | 4 | … | … |
| Pay ×2 | 5 | … | … |
| Fit | 6 | … | … |
| Spec | 5 | … | … |
| Now | 6 | … | … |
| Moat | 3 | … | … |
| Ceiling | 7 | … | … |

**Gate:** <triggered by X; the short must-clear list> | not triggered   (omit if not triggered)
**Biggest lift:** <the single dimension whose +2 moves the total most, usually a ×2 one, and how>
**Next move:** <BUILD | DE-RISK | SELL | DECIDE | FIX> …
**Test it:** <only if a scored dimension is truly unknown and a test is cheaper than building: the experiment that climbs one rung · time-box · the number that decides>
```

Keep each "Why" to one line with a concrete detail (a number, a name, a file path in a repo). If one finding deserves a fuller teardown, offer `roast`.

## Output — several ideas (rank)

Score each idea on the same rubric, then show a compact table and pick one:

```
| # | Idea | Pain | Reach | Pay | Fit | Spec | Now | Moat | Ceil | Paper | Rung |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | … | 7 | 4 | 5 | 6 | 5 | 6 | 3 | 7 | 5.5 | 0 |
| 2 | … | … |

**My bet: #2.** <one line why it beats the others>
**Runner-up and when it wins:** #1, if <condition>.
**Start with #2:** <the slice to build first, or the one real unknown to answer · pass/fail only if it is a test>
```

Tiebreakers in order: higher **rung**, then higher **Fit**, then the **cheaper to build and put in front of people**. Don't average away a knockout: a capped idea ranks below every uncapped one.

## Re-rating (tracking over time)

When a previous rating is in the conversation or the user pastes one, show the change: `Pay 5 → 7 (+2): 3 of 10 pre-ordered at $49`. Only **evidence** should move a score. A better argument with no new contact with reality moves nothing, so say so. A rung climb is the headline. A paper score that rises while the rung stays flat is a warning sign.

## Rating a page, pitch or deck

When the input is a landing page, pitch or deck rather than an idea, use these six instead (0–10 each, equal weight). Read the actual copy in the repo if there is one.

**Clarity** (could a stranger say what it does in 5 seconds?) · **Pain** (specific enough to feel personal) · **Proof** (evidence, not claims) · **Mechanism** (a named, believable "how") · **Price** (visible, anchored on value) · **CTA** (one clear next step).
Report the average, the lowest dimension, and a rewrite of the single line that would lift it most.

## Don'ts

- Don't give a number without the evidence rung next to it.
- Don't inflate scores to be kind, or drag them down to sound tough. The anchors decide.
- Don't let a number replace the next move, and don't invent a test to have one: every rating ends with a next move, and a test only when something is truly unknown.
- Don't score lived pain as zero because there's no survey, and don't use a high score to skip the risk gate.
- Don't rate the person. Fit scores the founder's *position* (access, experience, immersion plan), not their worth.
