# IMP-27 Shilpanjali Infra Builders: client pack

Dojo, Brown Belt (Manufacturing and Complex), stretch case. A builder with three sites. Each one has its own store, its own bills and its own truth.
Everything here is fictional practice data: the company, people, tax numbers, phone numbers and amounts.

You read this file. Don't open `imp-27-shilpanjali-coach-notes.md`: it holds the hidden facts, curveballs and answers.

## How this case works
- **Your site:** a fresh ERPNext site on Frappe Cloud for this client only (ERPNext + India Compliance). You do all the work on the site yourself.
- **Your coach:** Sensei plays the client (Vilas, Rohit, Mangala, and the storekeepers). Brown Belt: while you work, Sensei is only the client. You get his review after each milestone.
- **Checks:** press "Check my site" in the chat. Sensei says what it wants to see: an export, a pasted report or a screenshot. Never send a password or an API key.
- **Story dates:** November and December 2026. Use the story dates on every document, not today's date. The site fills in today by itself, so watch these places:
  - Bills, receipts, payments, stock entries: change the date. On most of them you first tick "Edit Posting Date and Time".
  - Reports: set the date yourself. In the dues reports, keep "Age as on" on Report Date.
  - Stock typed in the wrong order: the site corrects the value in a job every hour. Wait for it before you compare.
- **Time:** about 14 hours, in 4 or 5 sittings.

## What is new here
- **A project is a small company.** Income and cost of each site must stand alone.
- **Running bills (RA bills):** the engineer measures the total work so far. You bill only what is new since the last bill.
- **Money that comes late:** customers keep back 5% until the guarantee ends. It is yours, but not now.
- **An advance** from a customer that is worked off, bill by bill.
- **Three far stores** where people count in rods, brass and tonnes.

## The handoff from sales
- **Client:** Shilpanjali Infra Builders, Nashik. Builds school blocks, godowns and small roads. 46 people, plus labour gangs. Partnership of Vilas Aherrao and his sister. GSTIN 27AAPFS2261J1ZT.
- **Now on:** Tally in the office, a store sheet at each site, a measurement book, WhatsApp photos.
- **Sold:** one Frappe Cloud site with ERPNext and India Compliance. No per-user fees.
- **In scope:** three projects with their orders, material requests, stock at the sites, running bills, money kept back, labour and sub-contractor bills, profit by site.
- **Out of scope:** drawings, tenders, payroll of the gangs, the planning software of the engineer, any custom code.
- **Promised date:** Tuesday 1 December 2026, first cement moves on the site.

## Client brief
The school is on time. The godown waits for sheets. The road waits for the council's money. Vilas drives 180 km a day between them. Every evening three storekeepers send photos of a notebook. Mangala types what she can read. In October a site stood still for two days because of 40 bags of cement, and 260 bags were in the yard.

In their words:
- Vilas: "I know what I earn when a site is over. Then it is too late."
- Rohit: "I measure. Others argue."
- Mangala: "Three stores, three handwritings. One of them writes in brass."

## People you will meet

| Person | Role | What they care about |
|---|---|---|
| Vilas Aherrao | Owner. Decides | Which site earns, which one eats |
| Rohit Kshatriya | Site engineer | His measurements, his work order |
| Mangala Aherrao | Office and accounts, Project Champion | No more photos of notebooks |
| Raju, Sopan, Bhika | Storekeepers at the three sites | A phone that works without signal |

## Story calendar

| Date (2026) | What happens |
|---|---|
| Mon 16 Nov | Kickoff call (M0) |
| Tue 17 to Sat 28 Nov | One site visit, setup, orders, a trial bill (M1 to M4) |
| Mon 30 Nov, night | Opening (M5) |
| Tue 1 to Sat 5 Dec | Week 1 (M6) |
| Sat 5 Dec | Training and sign-off (M7) |
| Mon 7 to Fri 11 Dec | Hypercare (M8) |

## What the client sent you
Download these from the case page in the Dojo app, or from the course repo. Each sheet also has a text copy (`imp-27-….csv`).
1. `Tally 30 November.xlsx`: trial balance, open bills, income and cost by site, parties.
2. `Work orders and site stores.xlsx`: the three orders with rates and work measured so far, and the store sheets.

They are not clean. Find the problems, write them in a cleaning log, and ask the client when you need an answer. Never change a number without asking whose number it is.

**Reconcile against:** the trial balance total, the stock value in Tally, and income and cost by site. The three sites together must give the trial balance.

## Milestones

| # | Milestone | You are done when |
|---|---|---|
| M0 | Kickoff call and requirements | The way of one bag of cement and one cubic meter of concrete on paper |
| M1 | Site and wizard | A yard and three site stores |
| M2 | Users and roles | A storekeeper sees his store and no price |
| M3 | Projects, orders, items | Three projects, each with its order and rates |
| M4 | Trial bill | Request, transfer, use, measure, bill. Then cancelled |
| M5 | Opening | Books, bills, stock and history by site as on 30 Nov |
| M6 | Week 1 | Two running bills, one payment with many deductions |
| M7 | Training and sign-off | A storekeeper asks for cement on his phone |
| M8 | Hypercare | All support requests handled |
| M9 | Retrospective | Scored, with your checklist improved |

Checkpoints: the coach checks your site after M3, M5, M6 and M8. In Brown Belt you get his review after each milestone, not during the work.

## Kickoff call: questions worth asking
Don't read these out like a form.
- **A bill:** who measures, who signs, how long until the money comes?
- **The payment:** what does each customer keep back, and why? When does it come?
- **Advances:** which customer paid something at the start?
- **Extra work:** what happens if somebody asks for a wall that isn't in the order?
- **The stores:** what do they count in? Who may take from another site?
- **Labour:** how is a gang paid, by day or by work? What do you keep back?
- **Cash at the site:** who holds it, for what?
- **Profit:** which costs belong to a site, which to the office?

## Scoring (100 points)
Discovery 15. Requirements and scoping 15. Configuration correctness 25. Data and reconciliation 20. Client communication and curveballs 15. Documentation and handover 10.

A critical failure caps the score at 60: an unbalanced Trial Balance, Temporary Opening not zero, or a bill for work that nobody did.

## Retrospective (M9)
1. Your score, by area.
2. Time to first value: site created to the first material request from a phone at a site, in hours of your work.
3. Three things you did well. Three to do differently.
4. Add 3 lines to your onboarding checklist: one about projects, one about money kept back, one about people at far sites.
5. Teach back: explain to Mangala why a customer pays less than the bill, and is still right.
