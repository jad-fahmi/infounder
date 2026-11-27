# Command specs — the schema, the inherited rules, and how to add a command

Every infounder command has **one spec** in a desk file (`desk-*.md`, this folder). The router in `SKILL.md` lists every command with its desk file; the spec says exactly what to do. `scripts/check.py` verifies that the router, the specs and the aliases agree.

## The spec schema (heading `### \`name\``)

```
### `name` — one-line purpose
- **Use when:**   the founder phrases and situations that call for it
- **Not for:**    near-neighbors, with the right command named (→ `other`)
- **Inputs:**     ✱ required · assume-if-missing (label `Assumption:`) · read-from-repo
- **Method:**     the numbered analytical steps, with the named framework only where it earns its place
- **Output:**     the shape, headline first; length
- **Guardrails:** stage rule, risk-gate trigger, evidence tags, what NOT to do
- **Chains to:**  the 1-3 commands that naturally follow
- **Playbook:**   the reference file(s) and sections that hold the depth and sources
```

## Rules every command inherits (they override a spec's template when they conflict)

1. **Lead with the answer.** The first three lines are the verdict, bet or call. Reasoning after.
2. **Take what they told you as given.** Don't ask what they said or what the repo shows. Don't send them to re-prove a problem they live with. If they've decided, critique the plan, not the premise.
3. **Sort every key claim:** *known* (use it) · *findable* (look it up, report the answer) · *only reality can answer* (the only thing worth a test).
4. **Build vs test:** if the smallest slice is days of reversible work, the build is the test. Test first only when testing is cheaper than building or building is expensive, irreversible or risky.
5. **Run the risk gate quietly.** Money, health, minors, sensitive data, regulated sectors, physical safety, others' IP: bounded must-clear list first, safe parts built in parallel (`references/risk-gate.md`).
6. **Zero questions by default; never more than two,** at the end, only if the answer forks the advice. State `Assumption:` lines instead.
7. **No quotas.** No required number of options, flaws, lenses, tests or dissenters. A command that finds nothing wrong says so in a line.
8. **Evidence tags.** Pass `[strong]` `[mixed]` `[opinion]` `[test]` through to the user; never quote an untagged number (`references/sources.md`).
9. **Now / Later / Not at all.** When a command produces a list of actions, sort them into these three, and say why the "not at all" ones are not worth it. Fit the stage (laws 5-7).
10. **Close with a tagged Next move** (`BUILD` / `DE-RISK` / `SELL` / `DECIDE` / `FIX`), one to three items, sized to the task. Add **Test it** only if something decision-relevant is unknown *and* only reality can answer *and* testing beats building. Name the strongest dissent on any big, contestable call.
11. **Length:** one screen, two at most. Offer to go deeper; don't dump. Analysis that doesn't end in a decision or a build step is documentation.
12. **Hand off deep craft** (`unslop`, `apple-design`, `primer-skill`, `dataviz`, `security-review`) when installed; say which and why.
13. **Offer the journal once** (`log`) after a decision-grade answer; never write it without consent.

## Adding a command (keep the system coherent)

1. **Is it a different artifact?** A new command must produce a deliverable no existing command produces (a different decision, a different document, a different method). If it only renames or slices an existing one, add an *alias* or a *mode* to that command instead.
2. **Pick a short, memorable verb or noun** (≤10 characters, lowercase, no collisions with an alias).
3. **Write the spec** in the right desk file using the schema. Keep it ≈ 12-22 lines; depth belongs in a playbook.
4. **Add the knowledge** to the desk's playbook (or a new file under `references/`), citing sources as `[tag: key]` and adding the key to `references/sources.md`.
5. **Register it** in the router table in `SKILL.md` (command, symptom, desk file) and its aliases in the alias line.
6. **Run `python scripts/check.py`.** Fix anything it flags.
7. **Update `README.md`'s command table** and re-sync the installed copy (`python scripts/sync.py`).

## Disambiguation (the near-neighbors)

| The founder says… | Command | Not |
|---|---|---|
| "Is this idea good?" (a verdict and teardown) | `roast` | `rate` (a number), `scout` (research) |
| "Score it / which is best?" | `rate` | `roast` |
| "Who else is doing this? What's the gap?" | `scout` | `roast` |
| "Who is my customer?" | `persona` | `interview` (talking to them) |
| "Help me talk to customers" / "here are my notes" | `interview` | `persona` |
| "What do I build first?" | `mvp` | `prioritize` (ranking a list) |
| "I have a long list / what's next?" | `prioritize` | `mvp` |
| "Do I have PMF?" | `pmf` | `grow` (finding the leak) |
| "What should I measure?" | `metrics` | `grow` |
| "Why aren't people converting / staying?" | `grow` (find the leak) → `retain` (churn) | `experiment` (design the test) |
| "Users keep asking for X" | `feedback` | `boost` |
| "Which feature/mechanic should I add?" | `boost` | `prioritize` |
| "Looks flat / generic" | `design` | `ux` |
| "Confusing, people make mistakes, forms" | `ux` | `design` |
| "People don't get started" | `onboard` | `grow` |
| "My homepage doesn't convert" | `landing` | `copy` (just the words) |
| "What do we say / who are we?" | `position` | `brand` |
| "Name it" | `name` | `brand` |
| "Look and voice" | `brand` | `design` |
| "Write the words" | `copy` | `landing` |
| "How do I get found on Google / AI?" | `seo` | `content` |
| "What should I publish?" | `content` | `social` |
| "Make me a reel / hook" | `social` | `content` |
| "Should I run ads?" | `ads` | `market` |
| "How do I launch publicly?" | `liftoff` | `launch` (first customers) |
| "How do I get my first customers?" | `launch` | `sell` |
| "How do I run sales calls?" | `sell` | `launch` |
| "Which stack / is my architecture OK?" | `arch` | `build` |
| "Plan the build / work with an AI agent" | `build` | `arch` |
| "Is it secure?" | `secure` | `risk` (legal/safety exposure) |
| "What will it cost / bill shock?" | `cost` | `unit` (business economics) |
| "Automate my own work" | `automate` | `agent` |
| "Design an AI feature" | `agent` | `automate` |
| "What do I charge?" | `price` | `money` |
| "Does this make money?" | `unit` | `money` |
| "How long do I have?" | `runway` | `unit` |
| "Should I raise / pitch help?" | `raise` | `money` |
| "Should I hire now?" | `plan` | `hire` |
| "How do I hire / delegate?" | `hire` | `plan` |
| "Could this get me sued?" | `risk` | `legal` |
| "What legal setup do I need?" | `legal` | `risk` |
| "Should I commit / quit / pivot?" | `coach` | `ask` |
| "Any other doubt" | `ask` | — |
