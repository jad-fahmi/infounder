# AI and automation — `automate` · `agent` (and AI business opportunities)

Use for `automate` (run your own company with less manual work) and `agent` (design an AI feature, workflow or agent inside a product). `ai-era.md` covers defensibility, lifecycle engagement and abuse/cost safety; `engineering.md` covers the stack, security and cost; this file is the *design layer* for automation and AI features. Evidence tags and source keys: `sources.md`.

**Law 6 applies to automation:** do it by hand first, then systematize what you've done enough times to know it's stable. And **AI is a means, not a product**: if rules, search or a spreadsheet solve it, use them (`SKILL.md` "never start from 'AI is cool, what can I apply it to'").

---

## 1. `automate` — find the work worth automating, and the right rung

### Inventory (one to two weeks, 5 minutes a day)
Log recurring tasks: what, how long, how often, who it affects, what goes wrong when it's skipped or done badly.

### Score each task
**Frequency × minutes per run × (1 + cost of an error) × stability** (is the process settled, or still changing?). Unstable processes aren't ready: you'd automate a guess.

### The ladder (stop at the first rung that works)
1. **Delete** it (it may not be needed). 2. **Batch** it (once a week beats ten interrupts). 3. **Template or checklist** it. 4. **Integrate** with a no-code or workflow tool (Zapier-, Make-, n8n-style). 5. **Script** it (cron, a CI workflow, a small program). 6. **AI-assist** it with a human reviewing. 7. **Autonomy** (an agent that acts) only for low-stakes, reversible, well-logged work.

**Rule `[opinion]`:** don't automate a task you haven't done by hand enough times (roughly ten) to know the exceptions.

### Safe zones and human-in-the-loop zones
- **Automate freely:** reporting, data entry, research gathering, backups, monitoring and alerts, file and invoice generation, release notes, repurposing drafts for review.
- **Keep a human approving:** anything sent to customers or the public, money movement, legal or medical statements, deletions, hiring decisions.
- **Never:** automate against a platform's terms (mass LinkedIn/X actions get accounts banned), send unsolicited bulk messages without consent rules, or let a system promise things your business hasn't decided to promise (`sales.md` §3 on bots).

### Candidates that usually pay back for a solo founder
Lead research and enrichment · outreach *drafting* (not blind sending) · support triage and draft replies · content repurposing · invoicing and failed-payment dunning · weekly metrics digest · QA smoke tests on key flows · competitor and pricing change alerts · meeting notes → tasks · inbox triage · SEO page refresh reminders · release notes · onboarding emails for stuck users (`retain`).

### Build it so it doesn't rot
Idempotent steps (safe to re-run) · alerts on failure (silent failure is the real risk) · a log of what it did · least-privilege credentials · a one-paragraph SOP so you or a helper can fix it · a quarterly check that it still earns its keep. Breakeven: hours saved per month × the value of your hour vs build time + upkeep.

### Output
An automation backlog table (task · min/week · error cost · stability · rung · build effort · payback), the first three builds with a short spec each (trigger → steps → output → failure alert → approval point), and what *not* to automate yet. Next move `BUILD` (the best payback).

---

## 2. `agent` — designing an AI feature, workflow or agent

### Decide, in order
1. **Is AI needed?** If rules, regex, search or a lookup solves it reliably and cheaply, use that. AI earns its place on unstructured input, fuzzy judgment, language, or tasks too varied to script.
2. **Does it get better as models get better?** (`ai-era.md` Lab Test.) If it only patches today's weakness, it won't last.
3. **Which pattern?** Start with the simplest that works; add structure only when it measurably helps `[strong: anthropic24]`:
   - **A single well-prompted call** (with retrieval or examples) is enough far more often than expected.
   - **Workflows (code controls the path):** *prompt chaining* (steps in sequence, with checks between) · *routing* (classify, then send to a specialized path) · *parallelization* (independent subtasks or voting) · *orchestrator-workers* (a model breaks the task into subtasks it hands to workers when the subtasks can't be predicted) · *evaluator-optimizer* (one model drafts, another critiques, loop while there are clear criteria).
   - **Agents (the model decides the steps and tools):** only when the path can't be predefined, you can trust it in the environment, and mistakes are recoverable. Add stopping conditions, step limits and human checkpoints.
4. **Tools:** few, narrow, well-named, with clear parameters and error messages that tell the model what to do next; idempotent where possible; read-only by default; scoped credentials. Tool descriptions matter as much as prompts.
5. **Context:** give the model what it needs and no more; retrieve (search) only when the knowledge is large or changing; keep tenant data isolated.

### Evals before scale `[opinion: husain24]`
- Build a **golden set** of 20-50 real inputs (including ugly ones) with what "good" looks like. Read the failures (error analysis) before writing new prompts; turn recurring failure types into targeted checks.
- Use **LLM-as-judge** only after validating it against your own labels; keep a human sample.
- Run the set on **every prompt, tool or model change** (regression). This is how you can swap models when a cheaper or better one ships.
- Track in production: success rate, escalation to human, latency, cost per task, user corrections.

### Guardrails and safety (`engineering.md` §4)
Permissions and approvals for irreversible actions · spend caps, step caps, timeouts · input and output validation · prompt-injection awareness (the lethal trifecta: private data + untrusted content + external communication) `[opinion: willison25]` · no sensitive data sent to a provider without understanding its retention and training terms · logging and traces · a graceful fallback when the model or API is down.

### Product UX for AI
Show the work or sources so people can check it · make output editable and undoable · state limits plainly · design the failure message · let a human take over · don't let a chat box be the whole product (workflows beat open chat for most jobs).

### Cost and latency
Budget per task (`cost`): model routing, caching, batching, shorter context. Decide the maximum cost and latency per successful task *before* building.

### AI business opportunity lenses (for `spark`, `roast`, `rate`) `[opinion]`
- **Services-as-software:** sell the *outcome* (a processed claim, a filed return, a finished report) at a share of the work's value rather than a seat of a tool; the customer's budget is labor, not software. Evidence is early and practitioner-driven `[opinion: foundationcap24]`.
- **Vertical depth in boring, high-volume workflows** (intake, compliance paperwork, back-office reconciliation), where domain knowledge and workflow integration are the moat, not the model. Regulated ones go through `risk-gate.md`.
- **Proprietary data loops:** each customer's use improves the product for the next (and you hold the rights to use it).
- **Copilot → autopilot** in a narrow task once reliability is proven.
- **Your own company as first customer:** the best first agent automates your own repetitive work (`automate`).
- **Cautions:** "AI wrapper" with no moat (`ai-era.md`); inference cost eating margin; model providers moving into your feature; **AI-washing**: presenting humans-in-the-loop as autonomous AI has sunk companies (Builder.ai, 2025: `cases.md`). Be honest about what's automated.

### Output
Decision: no-AI / single call / workflow (which pattern) / agent, with the reason; the tool list; the context plan; the eval plan (golden-set categories and pass criteria); the guardrails; the cost/latency budget; the UX failure states; and the first thin slice to build. Next move `BUILD` (the golden set and the single-call baseline first).

---

## Anti-patterns
Automating an unstable process · silent failures · an agent loop with no step or spend cap · a tool with a vague description · no eval set, "it looked good in the demo" · prompts rewritten on vibes · swapping models with no regression test · sending sensitive data to a provider unread · a chatbot bolted onto a product that needed a workflow · presenting manual work as AI.
