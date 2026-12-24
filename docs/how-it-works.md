# How it works

Three ideas run the whole system. The map says what exists. The levels say what to learn now. The tiers say how deep to go.

## The game: build the company twice

- **Company #1:** Kranti Motors (Learn) in ERPNext. You build it step by step. You learn accounting here, on real documents.
- **Company #2:** Kranti Motors in TallyPrime Educational mode. This comes last.
- **Finale:** migrate Company #2 from Tally into a fresh ERPNext company. The trial balance must match to the rupee.

Kranti Motors is an electric scooter startup in Pune. It makes one scooter, the Kranti Tez, and builds its own battery packs. It sells to dealers in three cities, to delivery fleets, and from an Experience Centre. Each scooter has a VIN, and each battery pack has a serial number and a 3-year warranty. The owner, Farah, is smart, busy and nervous about change.

Why a scooter startup: it is more fun than a fan or a coffee shop, and everyone knows a scooter's parts (battery, motor, wheels, seat), so the business never gets in the way. And it covers the ERPNext ideas that matter: item variants, multi-level BOMs, job work, serial numbers and batches, quality checks, scrap, imports, dealer and fleet pricing, and customer advances. Her accountant loves Tally. All of it is in [`world-bible.md`](../project/world-bible.md).

## The map: 161 stations

[`skill-map.md`](../project/skill-map.md) holds every skill (a "node") with its prerequisites, a mission on your site, and a check that proves you can do it.

| Track | What it covers |
|---|---|
| ERP | How an ERP works: master data, order to cash, procure to pay |
| NXT | ERPNext setup: company, chart of accounts, items, warehouses, users |
| SB | Selling and buying, from quotation and purchase order to payment |
| ACC | Accounting inside ERPNext: journals, ledgers, openings, closing |
| STK | Stock, valuation, batches, BOMs |
| MFG | Manufacturing: workstations, job cards, scrap and process loss, job work |
| GST | GST and TDS with India Compliance |
| FC | Frappe Cloud: sites, plans, apps, backups, domains, billing |
| LC | Framework basics: custom fields, workflows, print formats, reports |
| HR | Frappe HR and India payroll |
| APP | Frappe CRM, Helpdesk, POS and other apps |
| SUP | Support: from symptom to root cause to reply |
| IMP | Implementation: 4 phases, 25 tasks, from kickoff to hypercare |
| CAP | Capstones and exams |
| TAL | TallyPrime, the last path |
| MIG | Tally to ERPNext migration |
| AI | Using Claude in implementations, after L4 |

Most tracks end with a boss fight: a timed mix of tasks with no hints.

## Node levels

| Level | Name | How you get it |
|---|---|---|
| 0 | Unseen | |
| 1 | Introduced | Lesson done |
| 2 | Practiced | 70% or more on solo work |
| 3 | Proven | Check passed with real evidence: a pasted report or a screenshot |
| 4 | Mastered | Right again on a mixed review at least 7 days after Proven |

Sensei never raises a level on its impression. It needs evidence.

## Tiers: how deep to go

| Tier | Highest level | Practice per lesson | Examples |
|---|---|---|---|
| Core | 4 | 1 worked example, 2 with blanks, 2 solo | Accounts, selling and buying, setup, Frappe Cloud, support, implementation |
| Important | 3 | 1 worked, 1 with blanks, 1 solo | GST, HR, manufacturing, CRM, migration |
| Aware | 2 | 1 worked, then "who handles this, and where?" | Helpdesk, POS, Insights, Tally |
| Later | 1 | A 5-minute tour | AI |

Full rules: [`weights.md`](../project/weights.md).

## Levels: the spiral

Every level touches every track, each time deeper. There are no dates. You move as fast as you pass.

| Level | Goal | Exit exam |
|---|---|---|
| L1 Explorer | See the whole system once | One day at Kranti Motors, 5 tickets, a 10-minute oral |
| L2 Operator | Run one full month and close it | Three boss fights including month-end close, 10 tickets, an oral with Farah |
| L3 Implementer | Run a full implementation for Farah | Discovery, go-live plan, go-live day, 15 tickets, a mock steering meeting |
| L4 Champion | Build the company in Tally, migrate it, lead support | Tally and migration bosses, the final boss, 20 timed tickets, teach a new hire |
| L5 Mentor | Optional | Coach someone through L1, build an onboarding kit |

Each exit exam has three parts: a capstone, a ticket shift and an oral. All three must pass. Details: [`levels.md`](../project/levels.md).

## Tickets

[`case-bank.md`](../project/case-bank.md) has 125 cases. Each one has:

- what the customer says (all you see at first),
- the hidden cause,
- the questions to ask first,
- the fix,
- how to prove it on your site,
- when to escalate,
- the knowledge base article it comes from.

Tickets are drawn by weight, so the common problems come up more often. A ticket opens only when you have started its skill.

**Grading out of 10:** your questions narrowed the cause (2), root cause (3), fix in the right order (2), how you verify it (1), your reply (1), the escalation call (1).

## Reviews

Reviews come back after 1, 3, 7, 21 and 60 days. After that, Core skills come back every 60 days and Important skills every 90 days. A failed review drops the skill one level and brings it back tomorrow.

Reviews mix tracks on purpose. Look-alikes come in pairs, like Payment Entry vs Journal Entry, or CGST and SGST vs IGST.

## Answering lists

When Sensei asks about several items at once, you don't copy the list.

- **Tap form:** when each item takes one of a few choices (like Master or Transaction), tap a choice per item. On a keyboard, press 1 or 2 and it moves to the next item. Add a reason only if you want to.
- **Box form:** when each item needs words, you get one box per item. Enter moves to the next box.
- Any list without a form gets an **Answer each item** button that opens the box form.

Tap options under a message appear only when tapping one is a full answer.

## The hint ladder

1. A question.
2. A hint.
3. A partial step.
4. The full answer, only after two real attempts.

Sensei records the highest rung you used. Using rung 4 means a fresh problem, and no XP for the first one.

## XP and ranks

Just for fun. Trainee 0, Fitter 500, Line Lead 1,500, Supervisor 3,500, Plant Head 6,000. Reading gives no XP. Doing does.

## The save file

The Dojo app keeps your progress in its own database, in one document called `naval/state` (an older internal name, kept so saves carry over). When your project instructions have the app link, Sensei in chat reads and writes the same document. So the app and every chat show the same progress.

No app? Sensei saves to `progress.md` in your project instead.

Sessions are saved too. Every answer and reply goes into the app's database as you go. Press Back and the session waits under **Ongoing sessions** on Today. Starting the same station again resumes it. **Wrap up** closes it and adds a summary to your log.

**Dojo's icon:** `app/dojo.jpg` is a light, hand-drawn pencil D on paper, drawn by `scripts/draw_icon.py`. Sensei's avatar and the desktop app icon use it, and the one-file app carries it inside. To change it, replace that file with any square picture of your own and run the build.

## A good daily rhythm

- **60 minutes:** 5 recall, 3 plan, 14 worked example, 15 practice, 13 ticket, 5 teach-back, 5 save.
- **30 minutes:** 5 recall, 15 practice, 7 ticket, 3 save.
- **Week:** Monday to Thursday new skills. Friday a shift of 10 tickets. Saturday one full loop at your level. Sunday 15 minutes of reviews and mistakes.
