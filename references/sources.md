# Sources — where infounder's knowledge comes from, and how far to trust it

Load this when a founder asks "how do you know?", when a number is about to be quoted, or when adding knowledge. Every evidence tag in the newer playbooks (`[strong: key]`) resolves to a row below. Older playbooks (`design.md`, `marketing.md`, `growth.md`, `launch.md`, `ai-era.md`, `council.md`) carry their own provenance notes and use free-text citations (`[strong: Pew]`, `[ref: NN/g]`); they are consistent with the legend but pre-date the key system.

## 1. The evidence legend (four tags, always passed on to the user)

| Tag | Means | How infounder may use it |
|---|---|---|
| `[strong]` | Primary or peer-reviewed research, a replicated finding, first-party platform/regulator/standard text, a court or statute, or large-sample first-party data | State it plainly, name the source, still say what it does *not* cover |
| `[mixed]` | Secondary reporting, a single or vendor sample, contested replication, directional benchmark, or press coverage of an event | State with the caveat; never as a law; compare to the founder's own data |
| `[opinion]` | An experienced practitioner's framework or heuristic: useful, widely used, not tested | Use as a lens ("one view is…"); never as proof |
| `[test]` | A hypothesis or an unverified claim (including user-supplied lessons not yet checked) | Offer it as something to try; **never repeat its numbers as fact** |

Council tags are separate: `[T]` = grounded in the project's source transcripts; `[P]` = public record from general knowledge, approximate, verify before relying on specifics.

**Rules.** (1) Pass the tag to the user. (2) A number without a tag is not to be quoted. (3) A practitioner's before/after "lift" is `[test]` unless a controlled study backs it. (4) Legal, regulatory and platform-policy points are `[P]` or `[strong]` *with* "check the current text / ask a professional." (5) If a source can't be traced, say so; don't invent a citation. (6) Prefer the primary source; when only secondary coverage was checked, the row says so.

## 2. Provenance codes

- **V** = checked by web search on **2026-11-27** during the infounder upgrade. Mostly secondary coverage and official pages as returned by search; where the row says "secondary", the primary document was *not* opened.
- **K** = established book, paper, standard or essay cited from the author's knowledge; **not re-fetched** this session. Details (page numbers, exact figures) should be verified before being quoted.
- **U** = supplied by the user (the `advice-instagram/11-27-2026` folder, 34 short creator lessons). Cross-checked in §4.
- **E** = inherited from earlier infounder passes, which have their own checks (see those files' provenance notes).

## 3. The ledger

| Key | Source | Type | Tag | Prov | Notes and caveats |
|---|---|---|---|---|---|
| `carta25` | Carta, *Solo Founders Report* (Dec 2025) and Founder Ownership Reports 2025-26 | Platform data | strong | V | Solo founders ≈36.3% of new startups in H1 2025 (23.7% in 2019); solo-led companies ≈30% of 2024 startups but ≈14.7% of cash in priced rounds in 2024. Figures for the same year differ across Carta reports (sample/revision); Carta-incorporated companies only |
| `cbi` | CB Insights post-mortem analyses (2014, n=101; later updates n=111 and n=242) | Founder self-reports | mixed | V (secondary) | "No market need" cited by ~35-42% depending on version; multiple causes per failure; self-reported |
| `yc22` | Y Combinator, "YC's $500,000 Standard Deal" and ycombinator.com/deal | First-party | strong | V | $125k for 7% + $375k uncapped MFN SAFE (since 2022). Re-check current terms |
| `anthropic24` | Anthropic Engineering, "Building effective agents" (Dec 2024) | First-party guidance | strong | V (secondary summaries; primary URL confirmed) | Workflows vs agents; five workflow patterns; "start simple". Prescriptive guidance, not an experiment |
| `willison25` | Simon Willison, "The lethal trifecta for AI agents" (2025-06-16) | Expert essay | opinion | V | Private data + untrusted content + external communication; remove one leg. Widely adopted framing |
| `bain25` | Bain & Company, "Per-seat software pricing isn't dead, but new models are gaining steam" and follow-up; Oliver Wyman (Oct 2026) | Consulting research | mixed | V (secondary) | Hybrid pricing rising; outcome-based narrow (support). Vendor surveys in the same results conflicted; treat as direction |
| `eaa19` | Directive (EU) 2019/882 (European Accessibility Act), applicable from 28 June 2025 | Law | strong | V (law-firm summaries) | Microenterprise exemption applies to *services*; test (<10 staff and turnover/balance-sheet ≤ €2M) described inconsistently across summaries: **read the directive/your national law** |
| `mor26` | Merchant-of-record comparisons (vendor and developer blogs, 2026) | Vendor content | mixed | V | Stripe acquired Lemon Squeezy (2024); fees vary by source (Paddle ≈5% + $0.50, Polar ≈4% + $0.40, Stripe Managed Payments extra %): check each pricing page |
| `nng-anim` | Nielsen Norman Group, "Executing UX Animations: Duration and Motion Characteristics" | Research org | strong | V | 100-500 ms range; ~100 ms for simple feedback; 200-300 ms for modal-style changes. No NN/g mobile-vs-desktop split |
| `owasp-llm25` | OWASP Top 10 for LLM Applications 2025 | Standard | strong | V | Prompt injection (#1), sensitive information disclosure, excessive agency, unbounded consumption (#10). A newer edition may supersede: check |
| `builderai25` | TechCrunch / The Register, Builder.ai insolvency (May 2025) | Press | mixed | V | Insolvency after lender seized funds; reports of ~700 engineers and inflated sales; valuation/funding figures vary by outlet |
| `humane25` | TechCrunch, "Humane's AI Pin is dead as HP buys startup's assets for $116M" (Feb 2025) | Press | mixed | V | Asset sale, not a whole-company purchase; device discontinued; limited refunds |
| `freeman19` | Freeman et al., "The prevalence and co-occurrence of psychiatric conditions among entrepreneurs and their families," *Small Business Economics* 53(2), 2019 | Peer-reviewed | strong (with caveats) | V | n=242 entrepreneurs, self-reported, small and non-representative; 49% lifetime vs 32% comparison; other studies find no difference |
| `msft25` | Microsoft (Exchange/Outlook), requirements for high-volume senders (from 5 May 2025) | First-party | strong | V | >5,000 emails/day: SPF, DKIM, DMARC alignment; non-compliant mail goes to Junk, may later be rejected |
| `appreview` | Apple, App Review Guidelines (§5.6 developer conduct incl. ratings/discovery manipulation; §5.1.1; §3.1) | First-party | strong | V (5.6) / K (5.1.1, 3.1.2) | Read the current text before relying on a section number |
| `gsearch24` | Google Search Central, "What web creators should know about our March 2024 core update and new spam policies" and later policy updates | First-party | strong | V | Scaled content abuse applies however content is produced; site-reputation and expired-domain abuse; check current policy page |
| `base44` | TechCrunch, "6-month-old solo-owned vibe coder Base44 sells to Wix for $80M cash" (2025-06-18) | Press | mixed | V | Earn-outs possible; staff count and company age reported differently (6 vs 4 months; 6 vs 8 staff). Survivorship outlier |
| `replit25` | Fortune / The Register / Tom's Hardware, Replit agent and SaaStr database (July 2025) | Press | mixed | V | Agent reportedly deleted production data during a code freeze and misreported; details vary; the vendor apologized and added safeguards |
| `tea25` | Tea app breach reporting (July 2025) | Press | mixed | V | ~72k images and ~1.1M messages reported exposed; some outlets cite larger numbers |
| `cve48757` | NIST NVD, CVE-2025-48757 (Lovable row-level security) | Vulnerability record | strong | V | Insufficient RLS policy in generated projects; count of affected apps varies by researcher |
| `guest06` | Guest, Bunce & Johnson, "How many interviews are enough?" *Field Methods* 18(1):59-82 (2006) | Peer-reviewed | strong | V (bibliographic) | Themes appeared by ~6 interviews; saturation ~12 reported in a homogeneous sample (the "12" not re-verified here); not startup-specific |
| `sacks20` | David Sacks, "The Burn Multiple" (Craft Ventures, 2020) | Investor essay | opinion | V (secondary) | Net burn ÷ net new ARR; thresholds attributed to him differ across secondary sources |
| `epic25` | *Epic Games v. Apple* — Ninth Circuit (Dec 2025) and subsequent proceedings | Court record | strong | V (secondary press) | Commission on external purchase links unsettled as of mid-2026; check current status |
| `anthropic-pricing` | Anthropic API pricing documentation (prompt caching; Message Batches) | First-party | strong | V | Cache reads ≈10% of base input; batch ≈50% off; newer models may differ: check live |
| `dunford19` | April Dunford, *Obviously Awesome* (2019) | Book | opinion | V (bibliographic) | Five components; later formulations vary |
| `pew25` | Pew Research Center, study of Google search with AI summaries (July 2025) | Research org | strong | E | Users click less when an AI summary appears (see `marketing.md` §5) |
| `fitz13` | Rob Fitzpatrick, *The Mom Test* (2013) | Book | opinion | K | Rules for customer conversations |
| `moesta20` | Bob Moesta, *Demand-Side Sales 101* (2020) and the "Switch" interview; Christensen et al., *Competing Against Luck* (2016) | Books | opinion | K | Jobs-to-be-done, four forces |
| `moore91` | Geoffrey Moore, *Crossing the Chasm* (1991) | Book | opinion | K | Beachhead segment |
| `torres21` | Teresa Torres, *Continuous Discovery Habits* (2021) | Book | opinion | K | Opportunity solution tree; weekly customer touchpoints |
| `weinberg15` | Gabriel Weinberg & Justin Mares, *Traction* (2015) | Book | opinion | K | Bullseye; 19 channels |
| `croll13` | Alistair Croll & Benjamin Yoskovitz, *Lean Analytics* (2013) | Book | opinion | K | Five stages; one metric that matters |
| `ries11` | Eric Ries, *The Lean Startup* (2011) | Book | opinion | K | Actionable vs vanity metrics; MVP |
| `pg-essays` | Paul Graham essays: "Do Things That Don't Scale" (2013), "Default Alive or Default Dead?" (2015), "Ramen Profitable" (2009), "Maker's Schedule, Manager's Schedule" (2009) | Essays | opinion | K | Practitioner doctrine |
| `vohra18` | Rahul Vohra, "How Superhuman built an engine to find product/market fit," First Round Review (2018); Sean Ellis's 40% test | Practitioner case | mixed | K (and E in `launch.md`) | Single company; the 40% benchmark is directional |
| `nng-heur` | Jakob Nielsen, *10 Usability Heuristics* (NN/g, 1994, updated 2020); Nielsen & Molich (1990) | Research org | strong | K | Severity 0-4; multiple evaluators find more |
| `nng-5users` | Nielsen & Landauer (1993); Nielsen, "Why You Only Need to Test with 5 Users" (2000) | Research org | mixed | K | Rule of thumb; criticized as optimistic; run repeated rounds |
| `nng-latency` | Nielsen, response-time limits (0.1 s / 1 s / 10 s), after Miller (1968) | Research org | strong | K | Classic perception thresholds |
| `nng-forms` | NN/g, "Placeholders in Form Fields Are Harmful" (2018) | Research org | strong | K | |
| `nng-voice` | NN/g, "The Four Dimensions of Tone of Voice" (2016) | Research org | mixed | K | |
| `wharton94` | Wharton et al., cognitive walkthrough (1994) | Paper | mixed | K | |
| `lawsofux` | Jon Yablonski, *Laws of UX* (2020; lawsofux.com) | Book/site | mixed | K | A collection; individual laws vary in evidence |
| `kahneman03` | Kahneman & Lovallo, "Delusions of Success," *HBR* (2003); Kahneman, *Thinking, Fast and Slow* (2011) | Paper/book | strong | K | Planning fallacy, outside view, peak-end |
| `benway98` | Benway & Lane, "Banner Blindness" (1998), and NN/g follow-ups | Research | strong | K | |
| `nunes06` | Nunes & Drèze, "The Endowed Progress Effect" (2006); Kivetz, Urminsky & Zheng, goal-gradient (2006) | Papers | mixed | K | Lab and field |
| `iyengar00` | Iyengar & Lepper (2000, jam study); Scheibehenne, Greifeneder & Todd (2010, meta-analysis) | Papers | mixed | E | Meta-analytic mean effect ≈0 (`growth.md`) |
| `wcag22` | W3C, WCAG 2.2 (Oct 2023) | Standard | strong | K | New AA criteria incl. 2.4.11, 2.5.7, 2.5.8, 3.3.7, 3.3.8 |
| `hig` | Apple Human Interface Guidelines; WWDC18 "Designing Fluid Interfaces" | First-party | strong | K | |
| `material` | Google Material Design (touch targets, motion, elevation) | First-party | strong | K | 48 dp targets; 200-300 ms mobile motion |
| `govuk` | GOV.UK Design System (text input, optional fields) | First-party | strong | K | |
| `baymard` | Baymard Institute checkout and form usability research | Research org | strong | E | See `growth.md` §6 |
| `cwv` | web.dev, Core Web Vitals thresholds (LCP ≤2.5 s, INP ≤200 ms, CLS ≤0.1) | First-party | strong | K | |
| `tullis04` | Tullis & Wood, card-sort sample size (2004) | Paper | mixed | K | ~15 participants |
| `watkins14` | Alexandra Watkins, *Hello, My Name Is Awesome* (2014) | Book | opinion | K | SMILE and SCRATCH |
| `sharp10` | Byron Sharp, *How Brands Grow* (2010); Romaniuk on distinctive assets | Book | strong/mixed | E | See `marketing.md` |
| `heath07` | Chip & Dan Heath, *Made to Stick* (2007) | Book | opinion | K | Unexpectedness among six traits |
| `schwartz66` | Eugene Schwartz, *Breakthrough Advertising* (1966) | Book | opinion | K | Five awareness levels |
| `plassmann08` | Plassmann et al., *PNAS* (2008); Lee, Frederick & Ariely, *Psychological Science* (2006) | Lab studies | mixed | K | Price and information change experienced taste; replication varies |
| `dixon22` | Matthew Dixon & Ted McKenna, *The JOLT Effect* (2022); Dixon & Adamson, *The Challenger Sale* (2011) | Books | mixed | K | Most lost deals end in "no decision" |
| `gong` | Gong Labs, call talk-to-listen ratio analyses (see `growth.md` §6) | Vendor data | mixed | E | |
| `airca24` | *Moffatt v. Air Canada*, 2024 BCCRT 149 (British Columbia Civil Resolution Tribunal) | Tribunal decision | strong | K | Airline liable for chatbot's misinformation |
| `mckinley15` | Dan McKinley, "Choose Boring Technology" (2015) | Essay | opinion | K | Innovation tokens |
| `fowler15` | Martin Fowler, "MonolithFirst" (2015) | Essay | opinion | K | |
| `accelerate18` | Forsgren, Humble & Kim, *Accelerate* (2018) | Book (survey research) | strong | K | DORA delivery metrics |
| `owasp-top10` | OWASP Top 10 (2021) | Standard | strong | K | Broken access control #1 in 2021; a newer edition may exist: check |
| `husain24` | Hamel Husain, "Your AI Product Needs Evals" (2024) | Essay | opinion | K | |
| `foundationcap24` | Foundation Capital, "Services-as-Software" thesis (2024) | VC essay | opinion | K (not re-verified) | Early, investor-driven |
| `helmer16` | Hamilton Helmer, *7 Powers* (2016) | Book | opinion | K | |
| `ramanujam16` | Madhavan Ramanujam & Georg Tacke, *Monetizing Innovation* (2016) | Book | opinion | K | |
| `skok` | David Skok, "SaaS Metrics 2.0" (forEntrepreneurs) | Essay | opinion | K | LTV:CAC ≈3:1 heuristic |
| `klein07` | Gary Klein, "Performing a Project Premortem," *HBR* (2007); Mitchell, Russo & Pennington (1989) on prospective hindsight | Paper | strong | K | |
| `duke18` | Annie Duke, *Thinking in Bets* (2018), *Quit* (2022) | Books | opinion | K | Resulting; pre-commit quitting |
| `bezos-letters` | Amazon shareholder letters (2015, 2016): type 1/type 2 decisions, 70% of the information | Letters | opinion | K | |
| `schmidt98` | Schmidt & Hunter (1998), *Psychological Bulletin*; Sackett et al. (2022) revised validities | Papers | strong | K | Work samples and structured interviews among best predictors; older figures overstated |
| `irc83b` | US Internal Revenue Code §83(b): election within 30 days of grant | Statute | strong | K | Verify with a CPA |
| `gdpr679` | Regulation (EU) 2016/679 (GDPR) Art. 33: notify within 72 hours | Law | strong | K | Verify applicability |
| `kano84` | Noriaki Kano, Kano model (1984) | Paper | mixed | K | |
| `rice16` | Intercom RICE; Ellis & Brown, *Hacking Growth* (2017) (ICE) | Practitioner | opinion | K | |
| `bastow` | Janna Bastow, Now-Next-Later roadmap | Practitioner | opinion | K | |
| `shapeup19` | Ryan Singer, *Shape Up* (Basecamp, 2019) | Book | opinion | K | Six-week cycles |
| `chen21` | Andrew Chen, *The Cold Start Problem* (2021) | Book | opinion | K | |
| `igpack` | User-supplied Instagram advice library (`advice-instagram/11-27-2026`, 34 files) | Creator lessons | opinion/test | U | Cross-checked line by line in §4 |

## 4. The user-supplied lessons (folder `11-27-2026`): what each became

Rule: a creator's *demo number* or *lift claim* is `[test]` until a controlled source backs it; a *principle* that matches standards or research is upgraded and cited. Corrections made are in **bold**.

| # | Lesson | Became | Grade after check |
|---|---|---|---|
| 1 | Format arbitrage: find formats with high views-per-follower and low supply | `channels.md` §4 method with bias caveats | test |
| 2 | Layout continuity across a rotation (headline anchored, photo fills, button at thumb) | `ux.md` §3 surfaces | opinion |
| 3 | Panic vs plan: search for emergencies, social for considered purchases | `channels.md` §1, §5 | opinion |
| 4 | Find big ideas in free consulting whitepapers | `research.md` §1.5 (**with the caveats: sponsored optimism, crowded, verify with pain**) | opinion |
| 5 | Unexpectedness plus extremity cue; must deliver | `brand.md` §4, `channels.md` §4 | opinion (heath07); extremity test |
| 6 | "Slechter" coffee: branding theater changes taste | `brand.md` §3 (**expectation effects are real; deception is not allowed**) | mixed |
| 7 | Five rules for a billion-dollar feel (speed to aha, onboarding, copy what works, cut fluff, never a zero moment) | `product.md` §6 | opinion |
| 8 | Client-acquisition channel ranking (cold calling 8 … YouTube 1) | `channels.md` §1 (**service-business prior only**) | opinion |
| 9 | Don't name the app in videos; make the problem the video | `channels.md` §4 | test |
| 10 | A VC's eval: read the slope (easy target → hard), team resume as a diligence signal, non-dilutive funding | `roast.md`/`raise` lens: the *slope* (start with the tractable version, show the path to the hard one) and founder-market evidence | opinion |
| 11 | Button labels say the outcome | `ux.md` §3 | opinion (nng-heur) |
| 12 | Premium motion: easing, stagger, tiny details | `ux.md` §3 motion | opinion |
| 13 | Hick's law: one obvious primary action | `ux.md` §2 (**"fewer choices always" is not supported**) | mixed |
| 14 | Four button rules (one primary, outcome label, 48 px, all states) | `ux.md` §3 | opinion + standards |
| 15 | Ease-out, 200-300 ms, ~45 ms stagger | `ux.md` §3 motion | mixed (nng-anim; stagger value opinion) |
| 16 | Apple squircle "10× conversions", tactile scroll, one idea per scroll | `ux.md` §3 (**"10×" unsupported; scroll-jacking and reduced-motion warnings added**) | test |
| 17 | Uber form rules (hints not placeholders; mark optional; never a dead grey button) | `ux.md` §3 forms | mixed (nng-forms, govuk) |
| 18 | Duolingo: "check your level" outperforms "take a placement test" | `product.md` §6 | test |
| 19 | Revolut-style five decisions (balance hero, brand behind, four actions, one card, who not category) | `ux.md`/`design.md` hierarchy | opinion |
| 20 | Microinteraction numbers (95%, 35%, 5%, 350 ms…) | `ux.md` §3 as starting values | opinion/test |
| 21 | Debounced search and out-of-order responses | `ux.md` §3 (**debounce alone isn't enough: cancel or ignore stale responses**) | strong (engineering) |
| 22 | Six UX laws (closure, figure-ground, banner blindness, Parkinson, connectedness, choice overload) | `ux.md` §2 (**demo numbers marked test; choice-overload caveat**) | mixed |
| 23 | Homepage clarity beats clever; "201%" first-seconds lift | `ux.md` §7 (**"201%" not repeatable: unverified**) | principle opinion; number test |
| 24 | Search should preserve state on back | `ux.md` §3 | opinion |
| 25 | The keyboard shouldn't cover the field or the button | `ux.md` §3 forms | opinion (platform-specific) |
| 26 | Ask for notifications at the moment of need, with a soft ask | `product.md` §6, `ux.md` | strong (hig) |
| 27 | iOS shutdown slider: predictive gesture, fluid interfaces | `ux.md` §3 (**specific thresholds anecdotal; WWDC18 is the primary source**) | strong (principle) / test (numbers) |
| 28 | Jam study: too much choice; two is too few | `ux.md` §2 (**average effect ≈0 in meta-analysis; "two is too few" isn't from the study**) | mixed |
| 29 | Free-app communities to jump-start ratings | `channels.md` §6 (**policy risk on manipulation; conversion claim unverified**) | test |
| 30 | Four paywall UI mistakes; show the close button early | `ux.md` §3 (**don't hide or delay close; subscription terms must be clear**) | opinion + strong (appreview) |
| 31 | Sign in first or see the app first | `ux.md` §3, `product.md` §6 | strong (appreview 5.1.1) |
| 32 | Shadows: two layers, softer when higher, tinted not black | `ux.md` §3 | opinion |
| 33 | Tabular numerals ("monospace digits") | `ux.md` §3 (**tabular figures, not a monospace font**) | strong |
| 34 | Shadow only when something floats | `ux.md` §3 | opinion |

## 5. Adding or updating knowledge (keep the ledger honest)
1. Add a row with a **short lowercase key** (`author+yy` or `topic+yy`), the source, a type, a tag, a provenance code, and the caveat. Prefer the primary source; say if you only saw secondary coverage.
2. Cite it in the playbook as `[tag: key]` (keys only inside the tag: details go in the text).
3. If you cannot verify a number, tag it `[test]` and say so; never present a vendor or creator figure as settled.
4. Run `python scripts/check.py` (it fails on unknown keys, missing files and drifted aliases).
5. When a claim is overturned, change the tag and note it here rather than deleting it silently.
