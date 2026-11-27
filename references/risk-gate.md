# risk — the build-risk gate (homework first, but only where being wrong is expensive)

Most of infounder says *build and learn*. This file is the exception, and it is narrow on purpose. Some products are dangerous to build blind: they hold other people's money, health data or children's data, give advice people act on, or can hurt someone. There, "launch to find out" is how you get sued, fined, banned or frozen. The answer is not a research project. It is **a short, bounded list of things to clear first, while the safe parts get built in parallel.**

Not legal advice. Rules vary by country and state and change; every rule named here is a pointer to ask about, never a conclusion. Label anything from memory `[P]` (approximate).

---

## 1. When the gate fires (and when it doesn't)

It fires when the product, as pitched or as built, does at least one of the things in §2. Name the *specific feature* that triggers it ("you hold buyer funds until delivery", "you store patients' notes"), not the industry.

It does **not** fire for ordinary software: email login, a Stripe checkout, a normal privacy policy and terms from a template. That is *hygiene* (do it once, move on), not a gate. If nothing fires, say nothing or one line: "Gate not triggered." Never run it as a ritual, and never re-run it after the founder says it is handled (a lawyer reviewed it, a licensed partner carries it). Take that as done.

## 2. What triggers it

| Touches… | Why it bites | Check first | Who decides |
|---|---|---|---|
| **Money**: holding or moving funds, payouts, lending, investing or trading advice, crypto, escrow, marketplaces | Money-transmission and licensing rules, securities and advice rules, KYC/AML; processors freeze funds | Can a licensed partner (payments platform, bank partner) carry the regulated part so you never hold funds? | Payments / fintech counsel; the partner's terms |
| **Health**: medical, mental health, diagnosis, treatment, supplements, fitness claims | Health-data rules (e.g. HIPAA if you handle protected data for covered entities), software-as-medical-device rules, health-claim advertising rules; a disclaimer does not cure a medical claim | Do you handle patient data, or claim to diagnose, treat or prevent anything? | Regulatory counsel; the regulator's current guidance |
| **Children and minors**, education | Children's privacy law (e.g. COPPA for under-13s in the US), age-appropriate design codes, school-data rules | Do you knowingly serve minors? Age gate, parental consent, what you collect | Privacy counsel |
| **Sensitive or personal data**: location, biometrics, voice or video, call recording, tracking, employee or student data | GDPR/CCPA-style rules, biometric laws (e.g. Illinois BIPA), recording-consent laws, breach-notification duties | What you collect, why, how long, which vendors see it, how users delete it | Privacy counsel / DPO |
| **User-generated content, messaging, dating, social, marketplaces** | Takedown and illegal-content duties (e.g. DMCA safe-harbor needs a registered agent), harassment, minors, scams, store UGC rules | Report/block/moderation path, takedown process, terms | Counsel; platform policy |
| **Other people's IP or data**: scraping, music, fonts, images, datasets, a name, open-source code | Terms-of-service breaches, copyright, trademark, copyleft licenses (GPL/AGPL) that can force you to publish your source; platforms can cut your API access | Licenses for everything you ship; can you use an official API instead; is the name clear | IP counsel; each source's license and terms |
| **AI output people act on**: medical, legal, financial advice; automated decisions about people (hiring, credit, housing); likeness or voice cloning | Liability for bad advice, anti-discrimination rules, risk-tiered AI rules (e.g. the EU AI Act) | Use-case classification, human review, disclosure, logging | Counsel; the rule text for your region |
| **Regulated sectors**: alcohol, cannabis, gambling or sweepstakes, firearms, insurance, securities offerings, real-estate or lending, legal or tax services, gig-worker classification | Licensing, age limits, state-by-state rules | Whether you need a license or can partner with a licensed operator | Sector counsel |
| **Physical safety**: hardware, vehicles, drones, batteries, anything that can injure | Product liability, certifications (e.g. FCC/CE/UL-type regimes), insurance | Safety case, certification path, insurance quote | Engineer plus counsel |
| **Outbound messages**: email, SMS, calls | Consent and opt-out rules (CAN-SPAM, TCPA, GDPR/ePrivacy) | Opt-in capture, unsubscribe, sender identity, SMS carrier rules | Counsel; provider policy |
| **Holding secrets**: credentials, card data, private documents | Breach liability; card-data standards (use a processor so card numbers never touch your servers) | `ai-era.md` §5 | Security review |

Also check **platform and processor policy**: app-store rules (`product-audit.md` §M) and payment-processor or ad-network prohibited-business lists. Being banned there ends the business regardless of the law.

## 3. How to run it (bounded: one screen)

1. **Name the trigger**: which row, which specific feature. If none, stop.
2. **Grade each item.** *Blocker*: clear before real users, real money, real data or public claims. *Soon*: before launch or scale. *Hygiene*: template terms, privacy policy, cookie or consent banner; do it and move on. Grade by worst realistic outcome (lawsuit, fine, ban, frozen funds, someone hurt) and reversibility.
3. **Design it out first.** The cheapest de-risk is often changing the product so the exposure disappears: let the payments partner hold the funds, don't store the health data, exclude minors, use the official API instead of scraping, keep a human in the loop, drop the medical claim. Do this before paying anyone.
4. **For each Blocker write three things:** what to check, **who can actually answer** (a qualified lawyer, the regulator's own guidance, the platform's current policy, a licensed partner) and **done when** (a written answer, a partner in place, a design change that removes it).
5. **Build in parallel.** List what is safe to build now (core logic, UI, internal tools, sandbox or test-mode money, mock or synthetic data, a private demo) and what waits (real users, real money, real data, public launch, marketing claims). Planning must never replace building: time-box the homework (default: one week, one owner per item) and set the date building resumes.
6. **Buy help once, scoped.** One consult on the specific blocker beats weeks of reading. Bring a one-page brief: what the product does, what money and data it touches, which countries, your three questions. Ask for a quote or spec up front (`plan-check.md` §3).
7. **Scale the homework to the stakes.** A prototype in test mode with ten known users needs far less than a public launch taking real payments. Risk grows with real users, real money, real data and public claims. Keep a short risk log in the repo (`docs/RISKS.md`: item, decision, date, who advised).

## 4. Output shape

```
**Gate:** TRIGGERED: <specific feature> (<category>)   |   Not triggered
**Blockers (clear before real users / money / data):**
1. <item>: check <what> · who decides <lawyer / regulator / platform / partner> · done when <…>
**Design it out first:** <the product change that removes the exposure, if one exists>
**Build now (safe):** <slices>   **Hold until cleared:** <real users / money / data / public claims>
**Time-box:** <N days>, then building resumes on <date>.
```

Verdict word when this fires: **`DE-RISK FIRST`**. It sits next to the idea's verdict ("BUILD IT, after clearing X"); it never replaces a `KILL` that has other grounds.

## 5. Anti-patterns

Researching or documenting in place of building · running the gate on ordinary software · treating a disclaimer as a fix · "move fast" on an irreversible exposure (money, health, children, safety) · copying another company's terms of service wholesale · assuming small means exempt · an open-ended compliance project with no end date · presenting any of this as legal advice · re-opening a risk the founder has already handled.
