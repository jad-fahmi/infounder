# Engineering — architecture, build plan, security and cost (`arch` · `build` · `secure` · `cost`)

Use for those four commands, and inside `audit` / `plan` / `agent`. `ai-era.md` §5 covers abuse and "denial of wallet"; `product-audit.md` §J, K, L check the product as built; this file is the *technical decision and plan layer* for a founder building alone, probably with AI coding agents. Evidence tags and source keys: `sources.md`.

**Stage rule (laws 5-6).** Pre-PMF: the simplest architecture that ships the core flow and doesn't lose or leak data. No scale engineering (`plan-check.md` §4). But **money, auth, data loss and authorization are never "premature"**: they are the floor.

---

## 1. Principles for one person (and an AI agent) shipping real software

1. **Choose boring technology** `[opinion: mckinley15]`: spend your few "innovation tokens" on what differentiates the product, not on the stack. Popular stacks also have the most examples, docs and AI-assist accuracy, which matters when an agent writes much of the code.
2. **Monolith first** `[opinion: fowler15]`: one deployable, modules inside it. Split only when a real constraint forces it. No microservices or Kubernetes before product-market fit.
3. **One database (usually Postgres)** until a measured need says otherwise. Managed, with backups you have tested restoring.
4. **Buy commodity, build the differentiator.** Buy: auth, payments, email, analytics, hosting, error tracking. Build: the thing customers pick you for. Prefer vendors with an export path (lock-in is a cost, `cost`).
5. **A rewrite is rarely the answer** to a messy product; ship fixes behind the same interface.
6. **Reversibility:** prefer choices you can change (two-way doors) and be slow only on the one-way ones (data model for money, auth, regulated data, public APIs) `[P]` (`council.md`, Bezos).

---

## 2. `arch` — choose the stack, or review the one you have

### Greenfield: choose by these questions, in order
1. **What will you ship fastest and debug at 2 a.m.?** (Your strongest stack beats the "best" stack.)
2. **What does the product need?** web app, mobile, API, real-time, files, search, background jobs, an LLM feature, regulated data.
3. **Ecosystem and managed services** for the hard parts (auth, billing, email, queues, search).
4. **Cost curve** at 100 / 1k / 10k users (`cost`) and free-tier cliffs.
5. **Portability and hiring pool** if you'll hand it to someone later.
6. **Compliance and data location** if sensitive (`risk-gate.md`).

Starting points by product type (examples, not prescriptions; verify currency and pricing in `tools.md`): *web SaaS:* a full-stack framework you know (TypeScript with Next.js or similar, or Rails/Django/Laravel) + Postgres + hosted auth + hosted checkout (or merchant of record) + transactional email + error tracking. *Mobile:* cross-platform (React Native/Expo or Flutter) if you also need Android and speed matters; native (Swift/Kotlin) if the product is platform-deep. *Content/marketing site:* static or hybrid site generator. *AI feature:* a provider API behind a thin interface, with evals (`agent`).

### Record the decision (ADR, 6 lines)
Context · decision · alternatives rejected and why · consequences · what would make you revisit (a *trigger*, not a date) · date. Keep in `docs/decisions/` or `.infounder/journal.md` (`log`).

### Review of an existing repo (as built)
Scan, then rank findings by *what breaks first and what it costs*:
- **Data model and migrations:** keys, indexes, constraints, soft vs hard delete, multi-tenant boundaries.
- **Authorization:** every endpoint checks the *object*, not just that you're logged in (`secure`).
- **Money paths:** idempotent payment webhooks, verified signatures, retries, reconciliation.
- **Failure modes:** what happens when Stripe, the email provider, the LLM API or the database is down? Timeouts, retries with backoff, circuit breakers on the hot path, user-facing messages.
- **Operations:** deploys (one command, rollback), environments (dev ≠ prod data), secrets handling, error tracking and logs, uptime checks, backups with a tested restore.
- **Background work:** queues for slow tasks, dead-letter handling, no work in the request path that can wait.
- **Performance:** N+1 queries, missing indexes, large payloads, unbounded lists, caching only where measured.
- **Tech debt triage:** fix debt that slows weekly work or is a risk (data, security, money); defer the rest. Debt is an interest rate, not a sin.
- **What breaks first at 10×, 100×?** Usually: missing indexes and N+1 queries → no caching → synchronous slow jobs → one noisy tenant → the database size. Sharding is almost never first.

### Output
A recommendation (stack or "keep what you have") with the one-paragraph reason, the ADR, the **don't build** list (queues, microservices, a design system, custom auth, analytics pipeline), and for a review: findings ranked **Blocker / Soon / Hygiene** (same words as `risk-gate.md`), each with `file:line` and the fix. Next move `FIX` / `BUILD`.

---

## 3. `build` — from MVP spec to shipped, with or without an agent

**Rule:** the build is the test when the slice is small (`SKILL.md` rule 3). This command makes the slice *shippable*, not documented.

### Order of work (vertical slices; each is deployable)
1. **Day 1: deploy "hello world" to production on the real domain** with CI, a preview environment, error tracking and a database. If shipping is painful on day 1, it will be worse on day 30.
2. **Data model and auth for the core job** (use a managed auth provider; don't build login).
3. **The core flow end to end, ugly:** one path, real data, the aha reachable.
4. **Payments** if charging (hosted checkout or a merchant of record; webhooks verified and idempotent; test and live modes).
5. **Instrumentation** (`metrics`): the activation event and the handful that matter.
6. **Onboarding and empty states** (`onboard`).
7. **Hardening:** rate limits and spend caps on expensive endpoints (`ai-era.md` §5), authZ review (`secure`), backups, alerts.
8. **Polish** only what the first users trip over.

### Working with AI coding agents (guardrails that matter)
- **Spec first:** a one-page spec with acceptance criteria (`templates/mvp-spec.md`); small tasks, small diffs, one concern per commit; **read the diffs**.
- **Tests where mistakes cost money or trust:** auth, payments, data deletion, permission checks, migrations. Not 100% coverage.
- **Separate environments:** the agent never gets production credentials or a production database in a dev session; least-privilege keys; a code freeze means *frozen* (an agent has deleted a production database during a declared freeze and then misreported what it did `[mixed: replit25]`).
- **Backups before migrations;** verify a restore; use migrations, not ad-hoc SQL on production.
- **Don't trust generated authorization:** AI-built apps have shipped with missing database row-level security and public storage buckets, exposing user data (CVE-2025-48757 in a popular builder's generated projects; the 2025 Tea app breach of ID photos and messages) `[strong: cve48757]` `[mixed: tea25]`. Review access rules by hand.
- **Secrets** in environment variables or a manager, never in the repo; rotate anything an agent printed.
- **Dependencies:** pin and audit; fewer is safer; don't let an agent add a package for a five-line task.
- **Feature flags** for risky changes; **trunk-based** small merges; a one-command rollback.
- **Direction metrics, not ceremony:** "can I ship to production today, and recover in minutes?" captures what delivery research measures (deploy frequency, lead time, change-failure rate, time to restore `[strong: accelerate18]`).
- **Definition of done:** works on production, instrumented, error-tracked, rollback known, support path exists.

### Output
An ordered build plan for the next 1-2 weeks (slice, outcome, how you'll know it's done), the dev-workflow rules for the agent, the testing floor (the specific tests to write first), the release checklist, and the first three commands or files to create. In Claude Code, offer to start scaffolding once the founder confirms (`BUILD`). Never produce a plan longer than the build.

---

## 4. `secure` — a solo founder's security and privacy review (≈30 minutes)

Not a pentest, and not a substitute for the `security-review` skill on code you want deeply reviewed. It finds the mistakes that actually sink small products.

### Threat model in five lines
**Assets** (user data, money flows, credentials, your reputation) · **actors** (opportunistic bots and scanners, malicious users, a compromised dependency, you making a mistake) · **entry points** (public endpoints, auth, uploads, webhooks, admin) · **worst case** (data leak, money loss, account takeover, runaway bill) · **what you'd notice** (logs/alerts).

### The checklist (rank each: Blocker before real users/data/money · Soon · Hygiene)
1. **Broken access control (the top web risk `[strong: owasp-top10]`).** For every endpoint and query: *can user A read or change user B's object?* Check object IDs (IDOR), tenant isolation (database row-level security enabled **and** policies written), admin routes, file/bucket permissions (no public buckets for private data).
2. **Authentication:** use a vetted provider; hash passwords properly if you must; MFA for admin and for any account that can move money; rate-limit logins; secure session cookies.
3. **Injection and unsafe input:** parameterized queries, output encoding, validate uploads (type, size, storage outside web root), SSRF controls on any URL fetcher.
4. **Secrets:** none in the repo or client bundle; scan git history; rotate if exposed; separate keys per environment.
5. **Dependencies and supply chain:** lockfile, update cadence, audit tool in CI, minimal packages, review postinstall scripts.
6. **Misconfiguration:** debug off in production, security headers, CORS not `*` on authenticated APIs, CSRF protection where cookies are used, HTTPS only.
7. **Payments:** hosted checkout; verify webhook signatures; never store card data; reconcile.
8. **Abuse and cost:** rate limits, per-user quotas and spend caps on every expensive endpoint, not only login (`ai-era.md` §5).
9. **Logging and privacy:** log security events, not personal data or secrets; data minimization; retention limits; a way to export and delete a user's data; a processor list.
10. **Backups and recovery:** automated, off the same account, restore tested.
11. **Incident plan (half a page):** detect → contain (revoke keys, disable the endpoint) → assess → notify affected people and, where it applies, the regulator (under GDPR, the supervisory authority within 72 hours of becoming aware of a personal-data breach `[strong: gdpr679]`) → fix → write what changed. Not legal advice.

### If the product uses LLMs or agents `[strong: owasp-llm25]`
The 2025 OWASP list for LLM apps leads with **prompt injection** and **sensitive-information disclosure**, and flags **excessive agency** and **unbounded consumption** (token floods and runaway API cost). Practical rules:
- **The lethal trifecta** `[opinion: willison25]`: an agent that has (a) access to private data, (b) exposure to untrusted content (web pages, emails, tickets, documents) and (c) a way to communicate externally can be tricked into exfiltrating data. **Remove one leg**, usually the external channel, or isolate the untrusted content. Vendor "guardrails" that claim to block most attacks are not a substitute.
- **Least privilege for tools:** read-only by default; scope tokens narrowly; **human approval for irreversible or external actions** (send, pay, delete, publish).
- **Treat model output as untrusted input:** never execute it directly; validate against a schema; escape it before rendering.
- **No secrets or other users' data in the prompt context;** isolate per-tenant retrieval.
- **Cap spend** per user and per day with alerts and a kill switch (`cost`).
- **Log and sample** prompts and tool calls (mindful of privacy) so you can investigate.
- **Red-team the obvious:** try "ignore previous instructions", hidden text in a web page or document, and a request to reveal the system prompt before you launch.

### Output
Findings table (severity · issue · `file:line` · fix · effort), the **five things to do today**, what to hand to the `security-review` skill or a professional (anything touching money, health, minors or regulated data: `risk-gate.md`), and an honest "not checked" line. Next move `FIX`.

---

## 5. `cost` — a cost model and bill-shock guardrails

**Goal:** know what one user costs, find the cliffs, and make a runaway bill impossible. Feeds `unit` and `price`.

### Build the model
1. **Variable cost per active user per month:** compute, database, storage, bandwidth/egress, third-party APIs (email, SMS, maps, auth priced per monthly user), **LLM tokens** (input, output, cached input), payment fees (a percent plus a fixed fee per charge; check current rates), support time.
2. **Fixed cost per month:** hosting baseline, domains, tools, accounting.
3. **Scenarios at 100 / 1,000 / 10,000 users** with stated usage assumptions (requests per user, tokens per request, storage per user). Mark every assumption.
4. **Find the cliffs:** per-seat or per-MAU pricing that jumps at a tier · egress charges · serverless invocation or duration · log ingestion · vector database and GPU costs · free-tier limits that end · third-party API rate-limit tiers.
5. **Gross margin** at your planned price (`price`, `unit`); if it's thin or negative at scale, change the design, model, price or limits before launch.

### LLM cost levers (check live pricing; it moves)
- **Route by difficulty:** a smaller, cheaper model for easy tasks; the strongest only where quality needs it.
- **Prompt caching:** reading cached input tokens is billed at a fraction of normal input price (about one-tenth for Anthropic's standard rate; newer models may differ) `[strong: anthropic-pricing]`. Put stable instructions and context first.
- **Batch APIs:** asynchronous work is typically discounted (about half off on major providers) `[strong: anthropic-pricing]`.
- **Shorter context and outputs,** summarize history, structured output, stop sequences, no unnecessary retries.
- **Quotas and rate limits per user and per account;** require signup for expensive calls; cap free tiers.
- **Spend caps and alerts at the provider** *and* in your app, plus a kill switch that disables expensive features without a deploy.

### Pre-PMF rule
Don't optimize cost; **do** set caps, alerts and a kill switch, and know the cliffs. One viral spike or one abusive user shouldn't be able to erase your runway.

### Output
A cost table (item · driver · $ at 100/1k/10k), the cliffs, the per-user cost and margin at the planned price, the guardrails to implement (with `file:line` where they go), and the alert thresholds. Next move `BUILD` (caps/alerts) / `DECIDE` (change the price or limit).

---

## Anti-patterns
Microservices pre-PMF · building auth or payments yourself · a rewrite for elegance · letting an agent touch production · trusting generated authorization · a public bucket for private files · caps only on login · optimizing cost before knowing the cliffs · no restore test · a 40-page architecture document before a deploy exists.
