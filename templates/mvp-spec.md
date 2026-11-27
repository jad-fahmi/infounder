# MVP spec (one page)

Used by `/infounder mvp` and `/infounder build`. If it doesn't fit on a page, the MVP is too big. If building the slice takes days and is reversible, **the build is the test**: skip the demand experiment and ship it to the people who live the problem.

```
## <working name> — MVP spec · <date>

**Problem, in their words:** "<a phrase a customer actually used>"
**Who gets it first (named people or a named room):** <10 names / where they are>
**The job and the aha (one sentence):** When <situation>, they <do X> and get <result>.

**Core flow (≤7 steps, ugly is fine):**
1. …
2. …

**In scope:** …
**Explicitly out (the cut list):** …
**Fake-it list (manual / hard-coded / stubbed on purpose):** …

**Risk gate (money · health · minors · sensitive data · regulated · safety · others' IP):** none | <trigger> → cleared by <who/what> before real users
**Abuse & cost caps (any endpoint that costs money per call):** quota <n>/user/day · spend cap $<n>/day · kill switch <where>

**Success threshold (set before launch):** <n of N> do <behavior> within <days> → continue.  <n or fewer> → change the segment before the product.
**Decision date:** <date>   **Ship date:** <date>

**Instrumentation:** activation event `…`; 3-5 other events (see tracking-plan.md)
**Next move:** BUILD <first slice> by <date>
```
