# Tech desk — architecture, build, security, cost, automation and AI

Commands: `arch` · `build` · `secure` · `cost` · `automate` · `agent`.
Playbooks: `engineering.md`, `automation.md`, `ai-era.md` §5, `tools.md`. Inherited rules: `_schema.md`.
**Stage rule:** the simplest architecture that ships the core flow and never loses or leaks data. No scale engineering pre-PMF. **Money, auth, data loss and authorization are never premature.** Deep code security review → hand to `security-review`.

---

### `arch` — choose the stack, or review the one you have
- **Use when:** "which stack?", "is my architecture OK?", "monolith or microservices?", "build vs buy", "will this scale?", "should I rewrite?", "tech debt".
- **Not for:** the build plan and AI-agent workflow (→ `build`); a security review (→ `secure`); the bill (→ `cost`).
- **Inputs:** ✱ what the product must do and who builds it (you ± an AI agent) · read the repo, `package.json`/lockfiles, infra config.
- **Method:** *greenfield:* choose in order: what you ship fastest and can debug at 2 a.m. → what the product needs → ecosystem and managed services → cost curve → portability → compliance; boring tech, monolith first, one Postgres, buy commodity and build the differentiator. *Review as built:* data model, authorization by object, money paths (idempotent, verified webhooks), failure modes of every third party, operations (deploy, rollback, environments, secrets, errors, backups with a tested restore), background work, performance (N+1, indexes), **what breaks first at 10×/100×**, tech debt triage (fix what slows weekly work or is a risk).
- **Output:** recommendation (or "keep what you have") with the reason → the **ADR** (context, decision, alternatives, consequences, revisit trigger) → the **don't-build list** → for a review: findings ranked Blocker / Soon / Hygiene with `file:line` and fixes. Next move `FIX` / `BUILD`.
- **Guardrails:** don't recommend a trendy stack the founder can't debug; no microservices or Kubernetes before PMF; a rewrite is rarely the answer; regulated data goes through the risk gate.
- **Chains to:** `build`, `secure`, `cost`.
- **Playbook:** `engineering.md` §1-2, `tools.md`.

### `build` — from MVP spec to shipped, with or without an AI agent
- **Use when:** "plan the build", "how do I build this with Claude Code / Cursor?", "development workflow", "what order do I build in?", "testing and deploy".
- **Not for:** deciding *what* to build (→ `mvp`); choosing the stack (→ `arch`).
- **Inputs:** ✱ the MVP spec (or run `mvp`) · the stack · read the repo for what exists.
- **Method:** vertical slices, each deployable: **day 1 deploy "hello world" to production** with CI, preview, error tracking and a database → data model and auth for the core job → the core flow end to end, ugly → payments if charging → instrumentation → onboarding and empty states → hardening (rate limits, spend caps, authorization review, backups, alerts) → polish only what first users trip over. **Agent guardrails:** spec first, small diffs, read them; tests where mistakes cost money or trust (auth, payments, deletion, permissions, migrations); separate environments and no production credentials for the agent; backups before migrations; review generated authorization by hand; secrets out of the repo; pin and audit dependencies; feature flags and a one-command rollback.
- **Output:** an ordered 1-2 week build plan (slice · outcome · how you'll know it's done) · agent workflow rules · the testing floor (the specific first tests) · the release checklist · the first three commands or files. In Claude Code, offer to start scaffolding once the founder confirms (`BUILD`).
- **Guardrails:** never produce a plan longer than the build; the build is the test when the slice is small; risky products run the gate first.
- **Chains to:** `secure`, `metrics`, `onboard`, `liftoff`.
- **Playbook:** `engineering.md` §3, `product.md` §1, `templates/mvp-spec.md`.

### `secure` — a solo founder's security and privacy review
- **Use when:** "is it secure?", "security review", "threat model", "I vibe-coded this: what could go wrong?", "GDPR/data handling", "my agent has access to X".
- **Not for:** legal exposure of the product category (→ `risk`); a deep code audit (→ the `security-review` skill).
- **Inputs:** ✱ the repo and what data/money it handles · assume the stack.
- **Method:** a five-line threat model (assets, actors, entry points, worst case, what you'd notice) → the checklist ranked **Blocker / Soon / Hygiene**: **broken access control** (every endpoint and query: can user A read or change user B's object? tenant isolation, row-level security *enabled and policies written*, no public buckets), authentication (a vetted provider, MFA for admin and money), injection and unsafe input, secrets, dependencies and supply chain, misconfiguration (debug, headers, CORS, CSRF), payments (hosted checkout, verified webhooks), abuse and cost caps, logging without personal data, backups with a tested restore, a half-page incident plan (detect, contain, assess, notify where required, fix, write down). **LLM apps:** prompt injection, sensitive-information disclosure, excessive agency, unbounded consumption; the **lethal trifecta** (private data + untrusted content + external communication: remove one leg); least-privilege tools; human approval for irreversible actions; model output is untrusted input; spend caps and a kill switch; try "ignore previous instructions" and hidden text before launch.
- **Output:** findings table (severity · issue · `file:line` · fix · effort) → the **five things to do today** → what to hand to `security-review` or a professional → an honest "not checked" line. Next move `FIX`.
- **Guardrails:** not a pentest; anything touching money, health, minors or regulated data also goes through `risk-gate.md`; don't invent vulnerabilities; breach-notification rules are `[P]` (verify with counsel).
- **Chains to:** `risk`, `build`, `cost`.
- **Playbook:** `engineering.md` §4, `ai-era.md` §5.

### `cost` — a cost model and bill-shock guardrails
- **Use when:** "what will this cost at 1,000 users?", "my cloud/AI bill exploded", "how do I cap spend?", "is my margin OK?", "token costs".
- **Not for:** business unit economics (→ `unit`); pricing (→ `price`).
- **Inputs:** ✱ the architecture and expected usage per user · read the repo for expensive calls (LLM, email/SMS, maps, storage, egress).
- **Method:** variable cost per active user (compute, database, storage, egress, third-party APIs, **LLM tokens**: input, output, cached; payment fees; support) + fixed monthly cost → scenarios at 100 / 1,000 / 10,000 users with stated usage assumptions → **find the cliffs** (per-seat or per-MAU tiers, egress, serverless duration, log ingestion, vector DB/GPU, free-tier ends, API rate tiers) → gross margin at the planned price → **LLM levers** (route by difficulty; prompt caching: cached input is billed at a fraction; batch APIs at about half price; shorter context and outputs; quotas per user) → **guardrails** (provider and in-app spend caps and alerts; a kill switch that disables expensive features without a deploy).
- **Output:** cost table (item · driver · $ at 100/1k/10k) → the cliffs → per-user cost and margin at the planned price → the guardrails to implement (with `file:line`) and alert thresholds. Next move `BUILD` (caps and alerts) / `DECIDE` (change the price or limit).
- **Guardrails:** pre-PMF don't optimize cost, **do** set caps, alerts and a kill switch; check live provider pricing (it moves); mark every assumption.
- **Chains to:** `unit`, `price`, `secure`.
- **Playbook:** `engineering.md` §5, `ai-era.md` §5.

### `automate` — find the work worth automating, and the right rung
- **Use when:** "automate my workflow", "I spend hours on X", "what should I automate first?", "n8n/Zapier/script/agent?", "run my business with AI".
- **Not for:** an AI feature inside the product (→ `agent`); delegating to a person (→ `hire`).
- **Inputs:** ✱ a task list or a week of how time went · assume the founder's hourly value.
- **Method:** inventory recurring work (what, minutes, frequency, error cost, stability) → score **frequency × minutes × (1 + error cost) × stability** → climb the ladder and stop at the first rung that works: delete → batch → template/checklist → no-code integration → script → AI-assisted with human review → autonomous (low-stakes, reversible, logged only) → keep a human approving anything customer-facing, monetary, legal or medical → build it to not rot (idempotent, failure alerts, logs, least privilege, an SOP, a quarterly check).
- **Output:** the backlog table (task · min/week · error cost · stability · rung · build effort · payback) → the first three builds with a short spec each (trigger → steps → output → failure alert → approval point) → what not to automate yet. Next move `BUILD`.
- **Guardrails:** don't automate a task you haven't done by hand enough to know the exceptions; never against platform terms; silent failure is the real risk.
- **Chains to:** `hire`, `agent`, `ops`.
- **Playbook:** `automation.md` §1, `tools.md`.

### `agent` — design an AI feature, workflow or agent
- **Use when:** "add AI to my product", "design an agent", "LLM workflow", "evals", "which model?", "RAG or not?", "AI product idea check".
- **Not for:** automating your own admin (→ `automate`); safety review of an existing agent (→ `secure`).
- **Inputs:** ✱ the job the AI must do and the user's tolerance for errors · assume data sensitivity, volume and latency (label).
- **Method:** (1) **is AI needed**, or would rules, search or a lookup do? (2) does it improve as models improve (Lab Test)? (3) pick the simplest pattern: a single well-prompted call → a workflow (prompt chaining, routing, parallelization, orchestrator-workers, evaluator-optimizer) → an autonomous agent only when the path can't be predefined, mistakes are recoverable and you've set step limits and checkpoints; (4) tools: few, narrow, well-described, read-only by default; (5) context: only what's needed, retrieval only if the knowledge is large or changing; (6) **evals first**: a golden set of 20-50 real inputs, error analysis, regression on every prompt/tool/model change; (7) guardrails (permissions, approvals, caps, validation, injection awareness, data terms); (8) UX (show sources, editable, undoable, failure copy, human takeover); (9) a cost and latency budget per successful task (`cost`).
- **Output:** the decision (no-AI / single call / which workflow / agent) with the reason → tools, context, eval plan with pass criteria → guardrails → cost/latency budget → failure UX → the first thin slice. Next move `BUILD` (golden set and a single-call baseline first).
- **Guardrails:** no agent loop without caps; no eval, no scale; don't present humans-in-the-loop as autonomous AI; regulated or sensitive domains run the gate.
- **Chains to:** `secure`, `cost`, `build`, `roast` (Lab Test).
- **Playbook:** `automation.md` §2, `ai-era.md`, `engineering.md` §4.
