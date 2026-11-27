# UX — heuristics, interaction laws, patterns, accessibility, design systems and landing pages (`ux` · `system` · `landing`, plus `onboard` and `design`)

Use for `ux`, `system` and `landing`, and as the interaction layer under `design` (looks), `onboard` (first run) and `audit` (whole product). `design.md` fixes *visual hierarchy*; this file covers *behavior, usability, accessibility and structure*. Evidence tags and source keys: `sources.md`.

Provenance: standards and research (NN/g, W3C, Apple HIG, Material, GOV.UK, Baymard) plus a library of short UX lessons from the user's folder (`igpack`), each cross-checked: where a lesson's number or claim was a demo, it is tagged `[test]` here and **must not be quoted as fact**. Hand deep craft to `apple-design`, `primer-skill`, `unslop` or `dataviz` when installed; say which.

**Stage rule (law 5/6).** Interaction polish before anyone wants the product is premature. Fix the broken, confusing and unsafe first; polish after activation works.

---

## 1. `ux` — how to run a usability critique

1. **Scope one flow, not the whole app** (signup, first task, checkout, settings). In a repo: read routes, components, states and copy for it; screenshots if given. Say what you saw, with `file:line`.
2. **Heuristic evaluation** against Nielsen's ten `[strong: nng-heur]`: visibility of system status · match with the real world · user control and freedom · consistency and standards · error prevention · recognition over recall · flexibility and efficiency · minimalist design · help users recover from errors · help and documentation. One evaluator finds only a minority of problems; several independent passes find far more, so recommend a second pair of eyes (a real user, or a fresh pass later).
3. **Cognitive walkthrough** for a first-time user `[mixed: wharton94]`: at each step ask (a) will they try the right thing? (b) will they notice it is available? (c) will they connect it to their goal? (d) will they see progress after acting?
4. **Rate each finding** 0-4 (cosmetic → catastrophic) by frequency × impact × persistence `[strong: nng-heur]`. Fix 3s and 4s; batch 1s and 2s.
5. **Accessibility pass** (§5). **Copy pass:** button labels say the outcome (§3).
6. **Output:** verdict line; top fixes by severity ÷ effort with the exact change; what to leave alone; the one thing only users can answer (a five-person test) *only if* the finding is a genuine unknown. Next move `FIX`.

---

## 2. Interaction laws (use as lenses; evidence varies)

| Law | Use it for | Evidence / caveat |
|---|---|---|
| **Hick-Hyman** (decision time grows with the log of options) | One primary action per screen; hide advanced options until needed; don't show what isn't relevant yet | `[mixed: lawsofux]` a lab law of choice reaction time; the UI rule "fewer options is always better" is **not** supported (choice-overload effects average near zero; `growth.md`). Say "one obvious next action", not "minimize choices" |
| **Fitts** (time depends on distance and size of target) | Big, near thumb-reach targets for frequent actions; don't put destructive and primary actions side by side | `[strong: lawsofux]` |
| **Jakob** (users expect your product to work like others) | Copy proven patterns, labels, icon meanings; novelty only where it earns its place | `[strong: nng-heur]` |
| **Response-time limits** (≈0.1 s feels instant, ≈1 s keeps flow, ≈10 s loses attention) and Doherty threshold (≈400 ms) | Latency budgets; skeletons and optimistic UI above ~1 s | `[strong: nng-latency]` classic; Doherty `[mixed]` |
| **Peak-end** | The last moment (success state) shapes memory: invest in the finish | `[strong: kahneman03]` |
| **Gestalt: proximity, common region, closure, uniform connectedness** | Group by space; join steps with a line so a flow reads as one path with a start and an end; let the next card **peek** so the cut edge says "there's more" | `[strong]` perceptual psychology. The lesson's numbers (e.g. "32% peek") are a tool demo `[test: igpack]` |
| **Figure-ground** | Dim and de-emphasize what's behind a dialog so it stands alone | `[mixed]` principle; the contrast ratios in the lesson are illustrative `[test: igpack]` |
| **Banner blindness** | A key message styled like an ad is skipped; put critical notices inline, styled like content | `[strong: benway98]` |
| **Parkinson's law (applied)** | Shrink the task: fill in what you already know (address lookup by postcode, smart defaults, autofill) so a long entry becomes a short one | `[opinion]` the "30 keys vs 7" example `[test: igpack]` |
| **Endowed progress / goal gradient** | Start progress bars partly filled; show steps remaining | `[mixed: nunes06]` |
| **Choice overload** | Show a recommended default and fewer options up front; don't assume fewer always sells more (the jam study's 3% vs 30% purchase result did not hold up on average) | `[mixed: iyengar00]` |

Don't quote 7±2 or "attention span is 8 seconds" as UI facts (`design.md` §5).

---

## 3. Patterns that pay rent

### Buttons and labels
- **One primary action per screen;** the rest secondary or ghost. Two equally loud buttons next to each other split the decision `[opinion]`.
- **Label the outcome, not the mechanism:** "Create account", "Send invoice", "Build my plan" beat "Submit" and "Continue" (the user knows what happens next) `[opinion: igpack, nng-heur]`.
- **Size for thumbs:** ≥44 pt (Apple) / 48 dp (Material); WCAG 2.2 AA floor is 24×24 CSS px `[strong: hig, material, wcag22]`. Spacing counts as much as the target.
- **Design every state:** default, hover, focus, pressed, loading, disabled, error, success. A button with no loading state invites double-submits.
- **Don't leave a dead grey button with no explanation.** Keep it active; on tap, point at what's missing right under that field `[opinion: igpack]`.

### Forms
- **Labels above fields, hints below; never put the rule only in the placeholder** (it vanishes when typing) `[strong: nng-forms]`.
- **Mark the optional fields, not every required one,** when most fields are required `[mixed: govuk]`.
- **Validate when the user leaves the field,** not on every keystroke; say what is wrong and how to fix it; keep what they typed `[mixed: baymard]`.
- **Right input types and autofill** (`autocomplete` tokens, email/tel/number input modes), one column, minimum fields (and see `growth.md` §6 on lead quality).
- **Keyboard never hides the field or the button** (mobile): lift the field above it, scroll so it stays in view, keep the primary button above the keys. On the web use the visual viewport and `interactive-widget`/scroll-into-view; on iOS the keyboard layout guide; on Android window insets `[opinion: igpack]` (implementation is platform-specific; test on a real device).
- **Preserve input** on error, on back, on refresh where possible.

### State, navigation and search
- **Going back should feel like coming back:** keep the typed query, results and scroll position; clear only when the user clears `[opinion: igpack, nng-heur]`.
- **Search-as-you-type:** debounce (wait a short beat after the last keystroke; ~150-300 ms is a common starting point `[opinion]`) **and** cancel in-flight requests or ignore stale responses (an `AbortController` or a request sequence id). Debounce alone does not guarantee ordering: a slow earlier response can still land last and replace the right results `[strong]` (an engineering fact; the lesson shows the symptom). Keep old results visible while the new ones load.

### Permissions, sign-in and paywalls
- **Notification and location permissions:** ask in context with a soft pre-ask (§`onboard`); never at launch with no context `[strong: hig]`.
- **Sign-in timing:** show the app first unless it's account-based; offer guest checkout `[strong: appreview]` (guideline 5.1.1).
- **Paywall UI** `[opinion: igpack]`: one icon style and size · one title style and one description style · show price per month *and* the saving on annual · one accent color for what matters. **Don't hide or delay the close button to trap users:** it is a dark pattern, and store rules require clear subscription terms (price, period, trial, restore purchases) `[strong: appreview]` (guideline 3.1.2). Keep the paywall honest; test the *offer* before the icons (`price`).

### Motion
- **Purpose first:** feedback (it registered), continuity (where it went), hierarchy (what changed). Delight is last.
- **Durations:** ~100 ms for simple feedback, ~200-300 ms for transitions and modals, up to ~500 ms for complex or large movements `[strong: nng-anim]`; Material suggests 200-300 ms on mobile `[strong: material]`. Beyond ~500 ms it feels like waiting.
- **Easing:** ease-out for things entering (fast start, soft landing), ease-in for exits; springs for direct manipulation; linear only for progress and loops `[opinion; consistent with nng-anim]`.
- **Stagger** items by a small beat (≈30-50 ms) and cap the total so the last item arrives within ~300-400 ms `[opinion: igpack]`.
- **Microinteraction starting values** `[opinion: igpack]` (tune by feel): button press scales to ~0.95-0.97 then springs back · pull-to-refresh moves the list a fraction of the finger (rubber-band resistance) · reorder lifts the row ~3-5% and others slide aside · totals roll digits · success draws the circle then the tick · card expand ≈350 ms ease-out.
- **Predict, don't just detect** in gestures: decide dismiss/confirm by **where the motion is going** (position + velocity × a short lookahead, ~0.2-0.3 s) rather than only where it stopped, so a quick flick works as well as a full drag. Apple's "Designing Fluid Interfaces" (WWDC 2018) is the primary source `[strong: hig]`; the lesson's specific thresholds (85%, 0.3 s) are anecdotal `[test: igpack]`. Make gestures interruptible and reversible.
- **Respect `prefers-reduced-motion`.** Animate `transform` and `opacity` (cheap on the compositor), not layout. Scroll-driven "one idea per scroll" storytelling can be tactile and lets each point land, but avoid scroll-jacking, test on mid-range phones, and don't claim "10× conversions" (`[test: igpack]`, unsupported).

### Surfaces, depth and numbers
- **Elevation means "floats above the page".** A shadow on something that sits flat on the page says nothing; a floating action button, menu or modal over scrolling content earns one `[opinion: igpack]`. Use **two shadows** (a tight one for the edge, a soft one for height); higher means *softer and lower*, not darker; tint with the background hue instead of pure black (black shadows look dirty). In dark mode, shadows barely show: use lighter surfaces for height `[opinion; material]`.
- **Use tabular (fixed-width) figures for numbers that change or align:** live prices, totals in columns, counters. In CSS `font-variant-numeric: tabular-nums`; in Figma the OpenType *tabular numbers* option. The lesson says "monospace"; you don't need a monospace *font*, you need fonts whose digits are equal width `[strong]` (a typographic standard).
- **Squircle (continuous) corners** read as more polished on Apple platforms; it is a subtle craft detail, not a conversion lever `[opinion]`. Browser support for CSS corner shapes is recent; check before relying on it.
- **Layout continuity:** when a layout changes (rotation, breakpoint, route), keep the headline anchored and let the same elements move rather than vanish, so the eye never has to search again `[opinion: igpack]`.

---

## 4. Information architecture (the sitemap and the labels)
1. List the user's **top 5 jobs** in their words; each gets a plain top-level destination. Top-level nav of roughly 5-7 items, plain labels, no jargon `[opinion]`.
2. **Label by what people call it** (use review and interview language), not your internal name. Test with a **first-click test** (give five people a task, see where they click first).
3. **Card sorting** (open, then closed) when the content is large: around 15 participants gives stable groupings `[mixed: tullis04]`; for a small product, five people and a sketch is enough.
4. Depth over breadth is not a rule; *findability* is. Add search when the content is big. One page, one job. Stable URLs (also good for SEO, `channels.md`).

---

## 5. Accessibility pass (WCAG 2.2 AA; ~30 minutes, mostly checks)
`[strong: wcag22]` unless marked.
1. **Keyboard only:** tab through the whole flow; order is logical; focus is always visible and never hidden behind sticky UI (2.4.7, 2.4.11); no traps.
2. **Contrast:** text 4.5:1 (3:1 for large text); UI components and icons 3:1. Saturated brand color with white text often fails: check it (`design.md` §4).
3. **Names and labels:** every control has an accessible name; images have useful alt (empty if decorative); headings in order; landmarks; link text makes sense out of context.
4. **Forms:** programmatic labels; errors identified in text and linked to the field; no color-only meaning; **allow paste and password managers** and don't force a cognitive-function test to log in (3.3.8); don't make users re-enter what they already gave (3.3.7).
5. **Targets and gestures:** ≥24×24 CSS px (2.5.8) and, for any drag interaction, a non-drag alternative (2.5.7).
6. **Zoom and reflow:** works at 200% zoom and ~320 px width without horizontal scroll.
7. **Motion and media:** honor reduced-motion; captions for video; no content that flashes more than three times a second.
8. **Quick tools:** an automated scan (axe, Lighthouse, WAVE) catches only part of the problems; one pass with VoiceOver or NVDA on the core flow catches more. Say what you ran and what you did not.
9. **Why it's also business:** accessible forms and contrast convert better and widen the market (`growth.md` §6). **Legal exposure** is real but jurisdiction-specific: US web-accessibility lawsuits are common for consumer sites, and the EU Accessibility Act has applied since 28 June 2025 to many consumer-facing digital services and products, with a microenterprise exemption for services whose exact scope you must check `[strong: eaa19]`. Not legal advice; if you sell to consumers in the EU or handle regulated users, name it and run `risk-gate.md`.

---

## 6. `system` — a design system for one person

**Don't build a design system; adopt one and set tokens.** A solo founder needs consistency and speed, not a component library project. Start from a proven kit (shadcn/ui, Radix, Material, Primer, or the platform's native controls) and decide only the tokens `[opinion: igpack]`.

**Tokens to decide (template: `templates/design-tokens.css`):**
- **Color:** one neutral ramp (9-11 steps) + one brand color + semantic colors (success, warning, danger, info) + a dark-mode mapping. Pre-check contrast pairs. Keep to the limits in `design.md` §2.
- **Type:** one family (or two with clear roles), a scale with a ratio of ~1.2-1.25, ≤3 sizes used per screen, line height tight for display and 1.4-1.6 for body, tabular figures for data.
- **Space:** 4/8-point scale; the gap rule (`design.md` §3).
- **Shape and depth:** 2-3 radii; 3 elevation levels (two-layer shadows); one focus ring style.
- **Motion:** 3 durations (fast 100-150, base 200-300, slow 400-500 ms) and 2 easings; a reduced-motion override.
- **Components, minimum set:** button (primary/secondary/ghost/destructive + all states), input/select/checkbox/radio/switch, card, modal/sheet, toast, list/table, tabs, nav, empty state, skeleton, badge, tooltip, avatar.
- **Rules page (one page):** one primary action, outcome labels, spacing scale, where shadows are allowed, how errors read, writing style (`brand.md`).

**Output:** the tokens as CSS variables (and a Tailwind or theme snippet if the repo uses one), the component checklist ranked by what the core flow needs first, the one-page rules, and what to delete or merge from the existing UI (count real font sizes and colors in the repo; don't guess). Next move `BUILD` the tokens file and replace values screen by screen starting with the core flow.

---

## 7. `landing` — a page that says what it is, to whom, and why it's better

**Clarity beats clever.** A homepage is not a billboard: visitors decide in seconds whether the page is for them. Marketing Experiments (MECLABS) has reported large lifts from changing only the first-seconds message, with figures like "201%" circulating; the number is unverified and **must not be quoted** `[test: igpack]`, but the principle (state the value proposition plainly in the first screen, above persuasion) is consistent with eye-tracking research (`design.md` §5).

### The hero answers three questions
1. **What is it?** ("Waterproof Bluetooth speaker for life outdoors.")
2. **Who is it for?** (the room, `research.md` §2)
3. **Why is it better than what they do today?** (the one attribute they can't get elsewhere; `brand.md` §1)
Keep the brand line or slogan, but **put it second**. Test your headline with five strangers: "What does this sell and who is it for?" If they can't say it in a sentence, it fails.

### Anatomy (order matters; drop sections you can't fill honestly)
1. **Hero:** headline, one-line sub, one primary CTA (outcome-labeled), and a visual of the product *in use* (screenshot, short loop, or demo), not stock gloss.
2. **Proof:** real logos, numbers, testimonials, or a count of users; none if you have none, rather than invented. (Fake reviews and fabricated logos are legal exposure: `growth.md` §8.)
3. **How it works:** three steps. Make the first step easy and specific.
4. **Benefits mapped to jobs:** outcomes before features.
5. **Objections and risks:** FAQ answers on price, cancellation, data, switching, refunds.
6. **Pricing** (if self-serve): anchored, three tiers max, one recommended (`price`).
7. **Final CTA** repeating the hero action; **footer** with the legal, contact and trust basics.

### Performance, measurement and tests
- Speed matters: aim for good Core Web Vitals (≈2.5 s largest paint, ≈200 ms interaction, ≈0.1 layout shift) `[strong: cwv]`; compress images; avoid autoplay bloat.
- Instrument: CTA click, scroll depth, form start/complete, source. The conversion denominator is *visitors from a given source* (median benchmarks in `growth.md` §6; compare to your own history).
- **Test big things** (offer, headline, price, a removed section), not button color; with small traffic use qualitative tests (five-second test, `design.md` §6) before A/B (`growth.md` §7, `experiment`).

### Output
A section list with the copy for each (hero in 3 options), the proof inventory (what's real, what to collect), the CTA and the metric, and a short list of what to cut. Hand deep copy to `copy` and visual rebuild to `design` / `unslop`. Next move `FIX` or `BUILD`.

---

## Anti-patterns
Polishing motion before activation works · fewer-options-always as a doctrine · dead buttons with no reason · placeholders as the only labels · hiding the paywall close button · permission prompts on first launch · a headline that's a mood · quoting a creator's demo numbers as research · animating layout properties · scroll-jacking · copying a famous site's animation without its performance budget.
