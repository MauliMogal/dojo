# IMP-26 Ksharam Specialty Chemicals: client pack

Dojo, Brown Belt (Manufacturing and Complex), stretch case. A chemical plant where the laboratory has the last word. Or should have.
Everything here is fictional practice data: the company, people, tax numbers, phone numbers and amounts.

You read this file. Don't open `imp-26-ksharam-coach-notes.md`: it holds the hidden facts, curveballs and answers.

## How this case works
- **Your site:** a fresh ERPNext site on Frappe Cloud for this client only (ERPNext + India Compliance). You do all the work on the site yourself.
- **Your coach:** Sensei plays the client (Paresh, Dr Naik, Bharatbhai, and Mitali). Brown Belt: while you work, Sensei is only the client. You get his review after each milestone.
- **Checks:** press "Check my site" in the chat. Sensei says what it wants to see: an export, a pasted report or a screenshot. Never send a password or an API key.
- **Story dates:** November and December 2026. Use the story dates on every document, not today's date. The site fills in today by itself, so watch these places:
  - Bills, receipts, payments, stock entries: change the date. On most of them you first tick "Edit Posting Date and Time".
  - Item prices: set "Valid From" to 1 Apr 2026, also as a column in an import file. Skip it, and your story bills come up with a rate of 0. The site lets you save them.
  - Reports: set the date yourself. In the dues reports, keep "Age as on" on Report Date.
  - Stock typed in the wrong order: the site corrects the value in a job every hour. Wait for it before you compare.
- **Time:** about 18 hours, in 5 or 6 sittings.

## What is new here
- **A product is not finished when it is made.** It waits for the laboratory. Only a yes makes it stock you can sell.
- **Every kilo has a batch number.** If one batch is bad, you must know in five minutes where it went.
- **The reactor gives something back:** used solvent, which has a value.
- **Other people's material:** a customer sends powder, the plant blends it, the powder is never yours.

## The handoff from sales
- **Client:** Ksharam Specialty Chemicals, GIDC, Vapi. Makes a softener and a rust inhibitor for textile mills. 38 people, two reactors, one laboratory. Partnership of Paresh Lakhani's family. GSTIN 24AAGFK7718C1ZJ.
- **Now on:** Tally in the office, batch cards on paper, a laboratory book with a pen on a string.
- **Sold:** one Frappe Cloud site with ERPNext and India Compliance. No per-user fees.
- **In scope:** stock with batches, recipes and production, laboratory checks, sales, purchases, work on a customer's material, books.
- **Out of scope:** pollution board forms, safety data sheets, the laboratory's machines, payroll, any custom code.
- **Promised date:** Tuesday 1 December 2026, first production order on the site.

## Client brief
Two mills in Surat and Erode take most of the softener. The inhibitor is small, but it earns more. When something goes wrong, the mill stops a machine and sends a photo. Then four people look through paper for an hour.

In their words:
- Paresh: "I sell kilos. The van goes at five in the morning. That is the business."
- Dr Naik: "Everybody asks me when it is ready. Nobody asks me if it is good."
- Bharatbhai: "The batch card is in my pocket. It has been there since 1998."

## People you will meet

| Person | Role | What they care about |
|---|---|---|
| Paresh Lakhani | Owner. Decides | Vans that leave on time |
| Dr Gauri Naik | Laboratory | That her no means no |
| Bharatbhai Tandel | Plant and store | Full reactors |
| Mitali Desai | Accounts, Project Champion | A month end without paper piles |

## Story calendar

| Date (2026) | What happens |
|---|---|
| Fri 13 Nov | Kickoff call (M0) |
| Sat 14 to Sat 28 Nov | Way of a batch, site, recipes, one trial batch (M1 to M4) |
| Mon 30 Nov, night | Opening (M5) |
| Tue 1 to Sat 5 Dec | Week 1 (M6) |
| Sat 5 Dec | Training and sign-off (M7) |
| Mon 7 to Fri 11 Dec | Hypercare (M8) |

## What the client sent you
Download these from the case page in the Dojo app, or from the course repo. Each sheet also has a text copy (`imp-26-….csv`).
1. `Tally 30 November.xlsx`: trial balance, open bills, parties with GSTIN and address.
2. `Plant and laboratory.xlsx`: stock with batches, batch cards, the limits of the laboratory, its book for November.

They are not clean. Find the problems, write them in a cleaning log, and ask the client when you need an answer. Never change a number without asking whose number it is.

**Reconcile against:** the trial balance total, the open bills by party, and the stock value. Tally's opening stock and purchases are not the stock you have now. Ask yourself what is.

## Milestones

| # | Milestone | You are done when |
|---|---|---|
| M0 | Kickoff call and requirements | The way of one batch on paper, with every place where it can stop |
| M1 | Site and wizard | Warehouses that show at a glance what may be sold |
| M2 | Users and roles | Only the laboratory can say yes |
| M3 | Items, batches, recipes, limits | Two recipes, two sets of limits |
| M4 | Trial batch | One batch from the reactor to a bill, one that fails. Then cancelled |
| M5 | Opening | Books, bills and batches as on 30 Nov |
| M6 | Week 1 | Three batches, one job for a customer, five bills |
| M7 | Training and sign-off | Dr Naik enters a result herself. Bharatbhai closes a batch |
| M8 | Hypercare | All support requests handled |
| M9 | Retrospective | Scored, with your checklist improved |

Checkpoints: the coach checks your site after M3, M5, M6 and M8. In Brown Belt you get his review after each milestone, not during the work.

## Kickoff call: questions worth asking
Don't read these out like a form.
- **The laboratory:** how long does a result take? What happens to the material in that time?
- **A no:** when was the last bad batch? What happened to it?
- **Who can overrule** the laboratory?
- **The batch number:** who gives it, where is it written, is it on the bill?
- **Loss:** a card says 1,000 kg. How much comes out?
- **The solvent that comes back:** used again, sold, thrown away?
- **The store:** walk with me from door to door. Whose is each drum?
- **Rework:** can a bad batch be saved?

## Scoring (100 points)
Discovery 15. Requirements and scoping 15. Configuration correctness 25. Data and reconciliation 20. Client communication and curveballs 15. Documentation and handover 10.

A critical failure caps the score at 60: an unbalanced Trial Balance, Temporary Opening not zero, or bad goods sold with open eyes.

## Retrospective (M9)
1. Your score, by area.
2. Time to first value: site created to first submitted document, in hours of your work.
3. Three things you did well. Three to do differently.
4. Add 3 lines to your onboarding checklist: one about quality checks, one about finding a batch, one about material that belongs to others.
5. Teach back: explain to Paresh, in one minute, what this week cost him.
