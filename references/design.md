# Design — visual hierarchy, UI and graphics a founder can fix this afternoon

> **See also:** `ux.md` for interaction patterns, motion, forms, accessibility, design systems (`system`) and landing pages (`landing`).

Use for `design` mode, and inside `audit` / `launch` / `market` whenever the thing looking flat, generic or hard to read is the bottleneck. A co-founder who can't tell why a landing page, app screen or carousel feels "boring" will keep tweaking copy. Most "boring" is **missing hierarchy**, not missing creativity.

Provenance: a design-agency carousel plus a research pass that checked it against NN/g, W3C WCAG 2.2, Apple HIG and Butterick (Nov 2026). Stable rules (contrast, spacing, scale) are fixed; styles and "2026 trends" are churn, don't chase them. The carousel's before/after panels were AI mock-ups: they illustrate a technique, they prove no lift. Numbers marked `[ref]` are from those standards; those marked `[heuristic]` are practitioner convention, not research.

**Not the deep-craft tool.** This file diagnoses and prioritizes. For rebuilding a UI that looks AI-generated, use the `unslop` skill; for Apple-grade feel, `apple-design`; for a product-UI design system, `primer-skill`; for charts, `dataviz` (when those skills exist in the session). Say which one you'd hand off to; don't duplicate them.

---

## 1. The one idea: hierarchy is contrast with surroundings, fixed by demotion

- Hierarchy = the eye consumes things in the order you intend. It comes from **contrast relative to neighbors**, not from any specific color or size. "If everything is contrasted, nothing stands out."
- The usual fix for a flat design is to **demote the supporting stuff** (smaller, lighter, greyer, more space), not to inflate the hero even more.
- **One focal element per screen/slide/page**, one or two levels of support, everything else quiet.

## 2. Hard limits (cap a layout at these) `[ref: NN/g]`
- **3 type sizes**, **3 contrast treatments**.
- **2 primary + 2 secondary colors**, plus **1 accent reserved for the action** (the thing you want clicked).
- One strong typeface, or two with clear roles (display / text), 2–3 weights `[heuristic]`.
- Big display type: tight (line-height ~1.0–1.15); body: looser (~1.4–1.6, i.e. 120–145%) `[ref: Butterick]`; 45–90 characters per line `[ref, contested range]`.

## 3. Grouping and space
- **Gap rule:** space *inside* a group is clearly smaller than space *between* groups (e.g. 8px vs 32px on an 8-point scale). Equal spacing everywhere reads as disconnected.
- Related = closer (proximity). A border or background overrides proximity (common region). Align to **one left edge**.
- **One primary action per screen/slide** (Hick's Law). Chunk lists to ~3–5 items. Don't quote Miller's "7±2" as a UI rule.

## 4. Legibility floors (non-negotiable, cheap to check)
- Contrast `[ref: WCAG 2.2]`: **4.5:1** for body text, **3:1** for large text (18pt+ regular / 14pt+ bold) and for UI components. Put a scrim behind text on photos. Never rely on color alone for meaning. Check it with a tool; **saturated color + white text (white on orange or yellow) often fails**, so don't copy that look unchecked.
- Touch targets: 24×24px minimum (WCAG 2.2), **44×44px preferred** on mobile.
- Mobile text: iOS defaults 17pt, floors at 11pt `[ref: Apple HIG]`. For a 1080px-wide social slide shown at phone width, that works out to roughly **30px minimum text, ~47px for body** (our derivation, not an official platform rule). Avoid weights below 400 at small sizes.
- Color meaning is contextual: don't argue "blue = trust" or quote button-color lift tables. If a button wins, it is almost always **contrast against the page**, not the hue.

## 5. Attention facts worth designing around
- Users spend ~**57% of viewing time above the fold**, ~74% in the first two screens `[ref: NN/g eye-tracking, 2018]`. The value proposition belongs in the first ~10 seconds, many leave within 10–20s.
- Skimmers follow headings: layer-cake scanning (clear headings with content under them) is the most effective pattern.
- Visual **complexity** predicts first-impression appeal more than colorfulness. Fewer things beat prettier things.
- Faces attract attention and **gaze steers it**: point a person's gaze at the headline or CTA.
- **Don't quote** "decisions in 50ms" or "attention span is 5 seconds" (goldfish myth). What's real: visual-appeal *ratings* formed in 50ms correlate with later ratings.

## 6. The fix checklist (run in this order, stop when it looks right)
1. Name the **one focal element**. If you can't, that's the bug.
2. **Squint test**: blur the screenshot (~5–10px). Are the first, second and third reads the ones you intended? A 20px blur exposes accidental focal points.
3. Count sizes, colors and contrast levels against §2. Cut.
4. Fix grouping and spacing (§3).
5. Contrast and size floors (§4).
6. Add one image with a clear focal point (a face, the product in use), not stock gloss.
7. **Break the pattern once, on purpose** (an oversize number, an unexpected crop, asymmetry) while everything else stays uniform (Von Restorff). Don't add decoration to compensate for missing hierarchy.
8. **De-slop audit** (§7).
9. **5-second recall test** on 5–10 people on a phone: "What did you see? What is it for? What would you do next?" If they can't answer, it fails; that's real evidence, unlike your own eyes.

## 7. De-slop audit (is it designed or averaged?)
Tells of a default, averaged UI: Inter or system font with no decision behind it, indigo-to-purple gradient, three identical rounded cards with soft shadows, glows, emoji as icons, "New ✨" badges, weightless generic headline. Ask for each element: *Is the font a decision? Is the palette derived from the brand or product? Is the headline specific to this product and this buyer?* The evidence that "AI-looking" hurts conversion is agency commentary, not data; the practical reason to fix it is that sameness kills recognition (see `marketing.md` §3). Hand the rebuild to `unslop` if installed.

## 8. Carousels and social graphics (design side)
- Slides are screenfuls; the **cover is the fold**. One idea per slide, large type, consistent margins and type scale, portrait **1080×1350** for Instagram/cross-posting, keep key content inside a centered safe area (~1012×1350) because the profile grid crops.
- **Reconcile "consistent template" with "raw is better":** a rigorous repeatable layout filled with *personal, real material* (your own data, your face, your opinion). Polish with no personal proof is the "professional look is the tell." Strategy and cadence: `marketing.md` §6.
- Dark cover + one bright accent works because of **contrast**, not because dark/bright is magic.

## 9. Output shape (`design` mode)
Lead with the verdict in one line ("flat: no focal element; fix by demoting X, Y, Z"). Then the **top 3 fixes in the order of §6**, each with the concrete change (the exact size/spacing/color value or the element to cut), then what to hand off (`unslop`, `apple-design`, `primer-skill`) if the job is a rebuild rather than a fix. If it's a repo, cite `file:line` and check the actual CSS/tokens: count real font sizes and colors, don't guess. Offer the 5-second test as the one thing only people can answer. Next move is usually `FIX` (an hour) or `BUILD`.

## Anti-patterns
Adding effects to compensate for a missing focal point · making everything bold · a rainbow of accent colors · trend-chasing · tweaking button hue · judging design only by your own eye · treating AI mock-ups as proof of lift · polishing visuals before anyone has shown they want the product (`SKILL.md` law 5, and `00-principles.md`).
