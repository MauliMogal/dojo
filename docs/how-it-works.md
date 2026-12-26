# How it works

There are three parts. The **course** is where you spend most of your time: real implementations for fictional clients. The **Library** is for drills and lookups. **First week** is for your real customers: their champion plays the first week before go-live. It has [its own guide](first-week.md).

Everything happens in the **Dojo app**. The one thing you do elsewhere is the work itself, on the client's practice site.

# The course

## A case, start to finish

Every case has a client pack (you read it), coach notes (only Sensei reads them), client files (messy on purpose) and a build script that computes every expected number.

| Step | What you do | What Sensei does |
|---|---|---|
| Kickoff | Run the call. Find the hidden facts | Plays the client |
| Requirements | Sort every ask: as is, minor tweak, needs code | Pushes back like a client |
| Setup and data | Build the site. Clean and import the files | Coaches, by belt |
| Checks | Send an export, a pasted report or a screenshot. Fix what is wrong | Says what it wants to see, then Pass or Fix for every point, without giving the answer |
| Go-live | First real documents | Sends curveballs |
| Hypercare | Answer 5 to 8 support tickets | Sends one at a time |
| Teach-back and retro | Explain one thing. Write what you would change | Scores you out of 100 |

## The client room

One chat per client, from the first call to the score. It waits for you on every device.

- **Voices.** Every person has a name, and a line that says how they reach you: call, WhatsApp, email. What you must act on is also filed under **Messages**, with its story date, until it is handled. That is the date for your documents.
- **Beside the talk:** Steps, Pack, Messages, Notes. On a phone they sit behind the **Client** button.
- **Hint** (White to Green), **Done**, and **Check my site** are one tap away.
- **Files.** Sensei reads screenshots, Excel, CSV and text files. Drop them anywhere in the room. In ERPNext you export a report with the three dots, and a list with Actions, after you tick the rows.
- **Time.** The app counts the time you spend in the room and adds it to your hours when you leave. A gap longer than an hour counts as one hour.
- **What Sensei knows.** The rules, the facts about a 16.60 site, the client pack and the coach notes. With every message it also gets what is saved about the client, your notes, and its own private notes. A very long talk is folded into a short memory, and the old parts stay one tap away.
- **What Sensei does not see:** your site. It judges only what you send.

## Help fades by belt

White: Sensei shows one example, then coaches. Yellow: coaches only. Green: hints when you ask. Brown: only the client while you work, review after each milestone. Black: only the client, plus surprise incidents.

## The score

Discovery 15, requirements 15, configuration 25, data 20, communication 15, documentation 10. A critical failure (a Trial Balance that doesn't balance, a Temporary Opening that isn't zero, wrong GST) caps the score at 60.

## Earning a belt

Score every core case, average 75 or more, no critical failure, then pass the grading with 75 or more. The grading is an unseen case, solo and timed.

When something goes wrong, there is a way on:

- **The grading is not passed.** You get a second try with another client of the same belt that you haven't seen, alone and without hints. The app opens it on Today. Which one it is stands in the plan, below each belt.
- **A critical failure.** You repair it: fix it on the site, send Sensei the proof, and say how it happened. Then the score counts without the cap.
- **An average under 75.** Take a stretch client. A better score there takes the place of your weakest core score.
- **A client went wrong, or you had a long break.** The menu of the client has **Start again from zero**. Your hours and notes stay.

## Kata and randori

One 10-minute kata a day: five quick looks, a Library ticket, or a ticket from a case you finished. One 15-minute randori a day: a client conversation with no site. Kata builds "where do I look?". Randori builds "what do I say?".

# The Library

Three ideas run the Library. The map says what exists. The levels say what to learn now. The tiers say how deep to go.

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
- Any list without a form gets an **Answer item by item** button that opens the box form.

Choices under a question appear only when tapping one is a full answer.

## The hint ladder

1. A question.
2. A hint.
3. A partial step.
4. The full answer, only after two real attempts.

Sensei records the highest rung you used. Using rung 4 means a fresh problem, and no XP for the first one.

## XP and ranks

Just for fun. Trainee 0, Fitter 500, Line Lead 1,500, Supervisor 3,500, Plant Head 6,000. Reading gives no XP. Doing does.

## The save file

The Dojo app keeps your progress in its own database, in two documents: `dojo/course` (clients, belts, hours, kata, randori) and `dojo/state` (the Library). A colleague who learns in your copy of the app gets the same two documents in a private place of their own. Before each save the app reads the newest copy and joins the two, so a phone and a laptop can work on the same day without losing anything. The dojo skill, in a normal Claude chat, can read and write the same documents.

**The chats** with your clients are documents too: `dojo/live/items/c-<ID>`, and older parts in `dojo/talk/items/`. Pictures are never stored, only their names.

One document holds 256 KB at most, and one question to Claude too. The app stays below both by itself. A long chat moves its old part to a document of its own. The messages of finished clients get shorter in the course document, oldest first: the chat keeps them whole. When you send big files, the oldest words of the talk stay out of that one question.

Older saves lived under `naval/`. The app copies them once to `dojo/` and leaves them as a backup.

**Your notes** on a client are small documents of their own, `dojo/notes/items/<ID>`. Sensei reads them. It never writes them. **First week** keeps one document for each customer, `dojo/weeks/items/<id>`: the settings and the results, never a real name. The address of a practice site stays in your browser only.

**A backup.** In Settings, **Copy a backup** gives you one text with your clients, belts, hours, notes and Library in it: a part you can read, and one line for the app. The chats are not in it. Paste it under **Restore a backup** in any other copy of the app. Restoring only adds: levels, scores and hours never go down.

Library sessions are saved too. Every answer and reply goes into the app's database as you go. Press Back and the session waits on Today, under **Pick up where you stopped**. Starting the same station again resumes it. **Wrap up** closes it and adds a summary to your log.

**Dojo's icon:** `app/dojo.jpg` is a light, hand-drawn pencil D on paper, drawn by `scripts/draw_icon.py`. The desktop app uses it as its icon in the dock, and the one-file app carries it inside. To change it, replace that file with any square picture of your own and run the build.

## A good daily rhythm

- **60 minutes:** 5 recall, 3 plan, 14 worked example, 15 practice, 13 ticket, 5 teach-back, 5 save.
- **30 minutes:** 5 recall, 15 practice, 7 ticket, 3 save.
- **Week:** Monday to Thursday new skills. Friday a shift of 10 tickets. Saturday one full loop at your level. Sunday 15 minutes of reviews and mistakes.
