# Idea discovery template

Fill this in and paste it after `/infounder spark`. Every field maps to something `spark` uses: who you are, what you already have, what you want, and the raw material good ideas come from. You get three Idea Cards back (Step-one, Sharp wedge, Swing), a pick, and a first move for each (usually the smallest thing to build; a test only where something is truly unknown).

**Rules for filling it in**
- **Specific beats impressive.** "Dentists' front desks re-key insurance details from faxes" beats "healthcare is inefficient".
- **Blanks are fine.** Skip what you don't know. infounder fills gaps with a labeled `Assumption:` instead of quizzing you.
- **Don't pre-filter.** Boring, weird, small or "already taken" is fine. Those are often where the opportunity is.
- **Raw material matters most.** If you only have 5 minutes, fill in *Me*, *What I want* and *Raw material*.

---

## The quick version (60 seconds)

```
/infounder spark I'm a <role> who knows <domain> and can do <skills>. I can reach <who, how many> this month. I want <income | cash flow | a sellable asset | something huge>, with <hours/week> and <$> to spend before revenue. What's bugged me most lately: <a specific annoyance>. Hard no: <thing you won't do>.
```

---

## The full version (10 minutes, much better ideas)

```
/infounder spark

## Me
- Bringing or building expertise: <bringing: I know ___ cold | building: I want to learn ___>
- Every job, internship, side gig or life chapter, one line each. Role, then a problem you saw that outsiders don't:
  - <role, years> → <problem I saw>
  - <role, years> → <problem I saw>
  - <role, years> → <problem I saw>
- Skills I'd bet on (hard and soft): <e.g. Python, cold calls, Spanish, video editing, running a team>
- Pain I overcame: <a problem I solved for myself, with a system others would want>
- Profession: <a skill a job taught me that others pay for>
- Passion: <what I consume or do voluntarily, for hours>

## What I have
- People I can reach this month (who, about how many, through which channel): <...>
- Audience or following (platform, size, who they are): <...>
- Code, data, integrations or domains I already own: <... or "look at this repo">
- Money I can put in before revenue: <$>
- Hours per week: <...>
- Co-founder(s) and what each is unusually good at: <... or "solo">

## What I want
- Goal (pick one): income | cash flow | a sellable asset | something huge
- First dollar within: <2 weeks | 3 months | I can wait a year>
- Hard no's: <e.g. no VC, no cold calling, not quitting my job yet, no crypto, no hardware>

## Raw material
- 3 annoyances from the last 2 weeks (what happened, when, what I did instead):
  1. <...>
  2. <...>
  3. <...>
- Something that changed recently in a world I know (tech, price, rule, behavior): <...>
- An industry I know from the inside that still runs on phone, fax, paper or spreadsheets: <...>
- Something people around me already pay for and complain about: <...>
- Ideas I already have, half-baked is fine (they get shaped, not judged): <...>
- Spaces I'm curious about but don't know yet: <...>

## How to run it
- Seeds: my material only | also pull the live YC Requests for Startups
- Bias the pick toward: step-one (money fast) | balanced | the big swing
```

---

## What you get back

1. **Three Idea Cards**, each with a one-liner ("I help ___ get ___ without ___"), the hook, the core mechanic, the first customer and where to find ten of them, why now, why you, how it makes money, a first move (the slice to build, a must-clear risk item, or the one real unknown to test), and what kills it. Any card that touches law, money, health, minors or safety is tagged so you choose it with eyes open.
2. **The pick:** which one infounder would build, and what to do tomorrow.
3. **At most two questions** at the end, and only ones whose answers would change the advice.

## After the cards: the discovery chain

```
/infounder rate <paste the three one-liners>      # score and rank them, then pick one
/infounder roast <the pick>                       # verdict, kill-shot if any, what to build or clear first
/infounder launch <the pick>                      # first 10 customers, script, 14-day pass/fail
/infounder rate <the pick> — result: <what happened>   # re-score; only evidence moves it
```

It's a menu, not a pipeline. If you already live the problem and know who has it, skip straight to building the small version for those people. If the idea touches money, health, kids, sensitive data or safety, run `/infounder risk <the pick>` before you build anything real.

If someone tells you the idea is taken: `/infounder spark <idea> is taken, find me a wedge`.

---

## Example (filled in, fictional)

```
/infounder spark

## Me
- Bringing expertise: 6 years running the front desk of two dental clinics
- Jobs:
  - Dental office manager, 2019–2025 → we lost about 1 in 5 hygiene recalls because reminders went out once and nobody followed up
  - Receptionist at a physio clinic, 2017–2019 → insurance pre-approvals were faxed and chased by phone
- Skills: scheduling software power user, calm on the phone, basic no-code (Airtable, Zapier)
- Pain I overcame: built a spreadsheet + SMS routine that cut our no-shows roughly in half
- Profession: front-desk operations for small clinics
- Passion: trail running

## What I have
- People I can reach this month: about 40 office managers from an old Facebook group and a regional dental conference
- Audience: none
- Code/data: none
- Money: $500
- Hours per week: 15 (I still work part-time)
- Co-founder: solo

## What I want
- Goal: cash flow
- First dollar within: 3 months
- Hard no's: no VC, no building a full practice-management system

## Raw material
- Annoyances: (1) patients ignore the one reminder text; (2) re-keying insurance details from scanned cards; (3) the schedule has holes every Monday morning
- What changed: patients now expect to book and reschedule by text, not calls
- Old-school industry: dental and physio front desks
- People pay and complain: practice-management software add-ons for reminders
- Half-baked idea: "Uber for dental hygienists"
- Curious about: nothing yet

## How to run it
- Seeds: my material only
- Bias the pick toward: step-one
```
