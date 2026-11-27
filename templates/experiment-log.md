# Experiment brief and log

Used by `/infounder experiment`. **Decide before you test:** metric, sample, duration, success threshold and decision date are written *first*. Most tests lose; log the losers too. With small traffic, test big things (offer, headline, price, a removed step), not button colors. If the traffic can't power a test, do five conversations instead.

```
## EXP-<n> · <short name>   status: planned | running | done

**Hypothesis:** If we <change>, then <metric> will <direction> by <amount>, because <reason from evidence>.
**Why this one (leverage ÷ effort):** <what it unblocks>
**Population:** <who, how many visitors/users, from which source>
**Variants:** control = <…>; variant = <… one variable>
**Primary metric:** <…>   **Guardrails (must not get worse):** <refund rate, support load, activation, lead quality>
**Sample / duration (fixed up front):** <n per variant> over <days> (stop at the end, not at the first significant look)
**Success threshold:** <≥ X% relative lift and the lower bound > 0>   **Decision date:** <date>
**Decision rule:** scale | persevere (iterate) | pivot the segment | kill
**Risks (legal/ethical):** <fake urgency? consent? regulated claim?>   (none → delete this line)

### Readout
Result: <control vs variant, with n and interval>
Sanity: <sample-ratio mismatch checked? outlier/Twyman check? novelty effect?>
Segments (looked at *before* declaring failure): <…>
Decision: <…>   What we learned (one line): <…>   Next: <…>
```

## Log
| ID | Date | Hypothesis | Result | Decision | Lesson |
|---|---|---|---|---|---|
