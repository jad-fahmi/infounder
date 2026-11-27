# Design desk — looks, usability, systems and pages

Commands: `design` · `ux` · `system` · `landing`.
Playbooks: `design.md` (visual hierarchy), `ux.md` (interaction, accessibility, systems, landing). Inherited rules: `_schema.md`.
**Hand-offs:** deep rebuilds go to `unslop`, `apple-design` or `primer-skill` when installed; charts to `dataviz`.

**Which one?** *Looks flat/generic* → `design`. *Confusing, error-prone, forms, flows, accessibility* → `ux`. *Need consistent tokens and components* → `system`. *Visitors don't convert* → `landing`. *People don't get started* → `onboard` (product desk). *Don't polish before anyone wants the product* (laws 5-6).

---

### `design` — fix the hierarchy before the polish
- **Use when:** "it looks boring / flat / generic", "why does this look AI-made?", landing pages, app screens, slides, carousels.
- **Not for:** usability problems and forms (→ `ux`); conversion copy (→ `copy`, `landing`).
- **Inputs:** ✱ the screen, URL, screenshot or repo path · read the repo's CSS/tokens and **count real font sizes and colors** instead of guessing.
- **Method:** diagnose with the **squint test**, then fix in order: one focal element → demote the supporting stuff → cap type sizes (3), contrasts (3) and colors (2 + 2 + 1 accent) → grouping gaps (space inside a group smaller than between) → WCAG contrast and target floors → one image with a focal point → break the pattern once → de-slop audit (is it designed or averaged?) → a 5-second recall test on a phone.
- **Output:** one-line verdict ("flat: no focal element; fix by demoting X, Y, Z") → the top 3 fixes in order, each with the exact value or element to change → what to hand off → the 5-second test only people can answer. Next move `FIX` (an hour) or `BUILD`.
- **Guardrails:** don't polish visuals before anyone has shown they want the product; no trend-chasing; AI mock-ups prove nothing about lift; evidence tags from `design.md`.
- **Chains to:** `system`, `ux`, `landing`, `unslop`.
- **Playbook:** `design.md`.

### `ux` — a usability critique and accessibility pass
- **Use when:** "is my UX good?", "why do people make mistakes here?", a form, checkout, settings, a flow, "accessibility", "WCAG", "information architecture", "motion feels cheap".
- **Not for:** how it *looks* (→ `design`); the whole business and funnel (→ `audit`); first-run design (→ `onboard`).
- **Inputs:** ✱ one flow or screen set (a repo path, URL or screenshots) · assume the user's main job.
- **Method:** (1) scope **one flow**; read routes, components, states and copy; (2) **heuristic evaluation** against Nielsen's ten; (3) a **cognitive walkthrough** of the first-time path; (4) the interaction laws as lenses (Hick-Hyman as "one obvious next action", Fitts, Jakob, response-time limits, Gestalt, banner blindness, choice overload with the caveat); (5) the pattern checklist: button labels name the outcome, one primary action, all states, forms (labels, hints, optional-not-required, validate on blur, keyboard clears the field), search (debounce *and* cancel stale), back preserves state, permission timing, sign-in timing, paywall honesty, motion (100/200-300/≤500 ms, ease-out, reduced-motion), numbers (tabular figures), elevation; (6) the **WCAG 2.2 AA pass**; (7) information architecture when navigation is the problem; (8) rate each finding 0-4.
- **Output:** verdict → findings by severity ÷ effort with the exact change and `file:line` → what to leave alone → accessibility results (and what wasn't checked) → the one question only users can answer (a five-person test) *only if* genuinely unknown. Next move `FIX`.
- **Guardrails:** creator-demo numbers are `[test]`, never quoted as fact; polish after activation works; an automated scan finds only part of the issues.
- **Chains to:** `design`, `onboard`, `system`, `risk` (accessibility law exposure).
- **Playbook:** `ux.md` §1-5.

### `system` — a minimal design system for one person
- **Use when:** "my UI is inconsistent", "set up a design system / tokens / style guide", "which components do I need?", before a rebuild.
- **Not for:** a visual critique (→ `design`); brand strategy (→ `brand`).
- **Inputs:** ✱ the product and its stack · the brand one-pager (from `brand`) if it exists · read the repo to count real sizes, colors and components.
- **Method:** adopt a proven kit (shadcn/ui, Radix, Material, Primer or native controls) and decide only the **tokens**: color (a neutral ramp, one brand color, semantic colors, dark mapping, contrast pre-checked), type (one family or two with roles, a ~1.25 scale, ≤3 sizes per screen, tabular numerals for data), space (4/8-point), shape and depth (2-3 radii, 3 elevations with two-layer shadows), hit targets, motion (3 durations, 2 easings, reduced-motion override); the **minimum component set** ranked by what the core flow needs; a **one-page rules** sheet.
- **Output:** tokens as CSS variables (and a Tailwind/theme snippet if the repo uses one; `templates/design-tokens.css`), the component checklist ranked by the core flow, the rules page, and what to delete or merge in the existing UI. Next move `BUILD` the tokens file; migrate screen by screen starting with the core flow.
- **Guardrails:** don't build a component library; don't invent tokens you won't use; check contrast; stage rule: tokens now, system later.
- **Chains to:** `design`, `brand`, `ux`.
- **Playbook:** `ux.md` §6, `design.md` §2.

### `landing` — a page that says what it is, to whom, and why it's better
- **Use when:** "my homepage doesn't convert", "write/review my landing page", "pricing page", "hero", "website".
- **Not for:** just the words (→ `copy`); the wider marketing plan (→ `market`); the first-run app flow (→ `onboard`).
- **Inputs:** ✱ the page (URL, repo path, or the pitch) and the one action you want · assume the buyer (from `persona`) and traffic source · read the repo for the current copy with `file:line`.
- **Method:** (1) the **hero answers three questions**: what is it, who is it for, why is it better (slogan second); five strangers should say what it sells in a sentence; (2) the anatomy in order: hero (headline, sub, one outcome-labeled CTA, the product in use) → proof (real only) → how it works (3 steps) → benefits mapped to jobs → objections and FAQ → pricing (if self-serve) → final CTA and trust footer; (3) speed and mobile first (Core Web Vitals); (4) instrumentation: CTA click, scroll depth, form start/complete, by source; (5) tests: big swings (offer, headline, price, a removed section), five-second test before A/B on small traffic.
- **Output:** a section list with the copy for each (hero in three options), the proof inventory (what's real, what to collect), the CTA and the metric, what to cut. Next move `FIX` / `BUILD`.
- **Guardrails:** clarity beats clever; "201% lift from the first seven seconds" is `[test]`, never quoted; no fake logos, reviews or scarcity; legal pages present.
- **Chains to:** `copy`, `design`, `experiment`, `seo`.
- **Playbook:** `ux.md` §7, `brand.md` §4, `growth.md` §6.
