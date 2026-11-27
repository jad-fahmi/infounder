# Founder journal (`.infounder/journal.md`)

Used by `/infounder log`. Plain text you own. **Never put secrets or customer personal data here.** infounder reads it before `brief`, `week`, `ask` and `premortem` so it doesn't re-litigate settled decisions, and flags items past their review date. Commit it or gitignore it; your call. Newest entry on top. Keep each entry to 3-6 lines.

## Entry types
- `decision` — what, why, the alternatives you rejected, reversible? (two-way / one-way), **review date**, **kill criteria**
- `experiment` — hypothesis, metric, threshold, decision date, result
- `learning` — what changed in your belief, and the evidence rung (opinion < compliment < usage < pre-order < money < repeat)
- `assumption` — what you're treating as true, and what would show it's wrong
- `snapshot` — monthly: the scoreboard numbers, cash/runway, the one bottleneck

---

## 2026-11-27 · decision · price the starter plan at $29/mo
- Why: three buyers named $25-$40 unprompted; competitor floor is $19; COGS per user ≈ $4 (`cost`).
- Rejected: free tier (no upgrade constraint), $9 (can't fund support).
- Reversibility: two-way (grandfather early users). Review: 2026-12-31, or after 20 paying customers.
- Kill criteria: <3 paid in 30 days of real traffic → revisit the segment before the price.

## 2026-11-20 · assumption · clinics will pay without a pilot
- Evidence rung: interviews (compliments only). Wrong if: 0 of the next 10 agree to a paid pilot.

<!-- Copy a block above; delete these examples. -->
