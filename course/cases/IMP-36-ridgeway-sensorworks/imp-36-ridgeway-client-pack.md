# IMP-36 Ridgeway Sensorworks: client pack

Dojo, Black Belt (Real World), stretch case. Eleven people in Colorado who measure water. Every box has a serial number.
Everything here is fictional practice data: the company, people, tax numbers, phone numbers and amounts. Amounts are in US dollars.

You read this file. Don't open `imp-36-ridgeway-coach-notes.md`: it holds the hidden facts, curveballs and answers.

## How this case works
- **Your site:** a fresh ERPNext site on Frappe Cloud for this client only (ERPNext, **no** India Compliance). You do all the work on the site yourself.
- **Your coach:** Sensei plays the client (Dana, Marcus, Priscilla). Black Belt: Sensei is only the client, until the end. In hypercare, one surprise a day.
- **Checks:** press "Check my site" in the chat. Sensei says what it wants to see: an export, a pasted report or a screenshot. Never send a password or an API key.
- **Story dates:** November and December 2026. Use the story dates on every document, not today's date. The site fills in today by itself, so watch these places:
  - Bills, receipts, payments, stock entries: change the date. On most of them you first tick "Edit Posting Date and Time".
  - Reports: set the date yourself. In the dues reports, keep "Age as on" on Report Date.
  - Stock typed in the wrong order: the site corrects the value in a job every hour. Wait for it before you compare.
  - Item prices: "Valid From" 1 Jan 2026.
  - Serial numbers: switch on "Activate Serial / Batch No for Item" in Stock Settings before you make items.
- **Time:** about 12 hours, in 4 sittings.

## What is new here
- **Serial numbers.** Each instrument is a person: born, sold, repaired, replaced.
- **Half a day away.** When you start, they sleep. Your messages must stand alone.
- **American habits:** paper checks, "Net 30", months before days, sales tax by address.
- **Sales tax is out of scope.** You must say so in a way that helps.

## The handoff from sales
- **Client:** Ridgeway Sensorworks LLC, Fort Collins, Colorado. Soil probes and water loggers for water districts, farms and universities. 11 people. Owner: Dana Whitcombe.
- **Now on:** QuickBooks Online, and an inventory sheet.
- **Sold:** one Frappe Cloud site with ERPNext. No per-user fees.
- **In scope:** customers, stock with serial numbers, simple assembly, purchase, sales, warranty returns, dues, books.
- **Out of scope:** sales tax calculation and filing, payroll, a web shop, the firmware tool, any custom code.
- **Promised date:** Tuesday 1 December 2026. (Thanksgiving is on 26 November.)

## Client brief
Marcus builds instruments on Wednesdays and Fridays. Dana sells, writes manuals and answers the phone. When a logger comes back after two years, somebody opens three sheets to find out who bought it and which board is in it. QuickBooks says there is $2,000 more in the shop than Marcus can touch.

In their words:
- Dana: "We have 1,900 loggers out there in rivers. I'd like to know where."
- Marcus: "The sheet is right. I counted. Twice."
- Priscilla (CPA): "Send me a trial balance on January 5. From the 15th I'm on a boat."

## People you will meet

| Person | Role | What they care about |
|---|---|---|
| Dana Whitcombe | Owner. Decides | Customers who come back |
| Marcus Oyelaran | Workshop, Project Champion | Parts and serial numbers |
| Priscilla Vance | Outside CPA | Clean books, sales tax papers |

## Story calendar

| Date (2026) | What happens |
|---|---|
| Thu 12 Nov, 8:30 pm your time | Kickoff call (M0) |
| Fri 13 to Wed 25 Nov | Site, items, a trial instrument (M1 to M4) |
| 26 and 27 Nov | Thanksgiving. Nobody answers |
| Mon 30 Nov, night | Opening (M5) |
| Tue 1 to Fri 4 Dec | Week 1 (M6) |
| Fri 4 Dec | Training and sign-off (M7) |
| Mon 7 to Fri 11 Dec | Hypercare, with a surprise a day (M8) |

## What the client sent you
Download these from the case page in the Dojo app, or from the course repo. The sheets also have text copies (`imp-36-….csv`).
1. `QuickBooks Online export.xlsx`: customers, vendors, open items, trial balance. (The layout is our guess.)
2. `Shop inventory.xlsx`: Marcus' and Dana's sheet with serial numbers.

They are not clean. Find the problems, write them in a cleaning log, and ask the client when you need an answer. Never change a number without asking whose number it is.

**Reconcile against:** the trial balance total, open items, and the inventory. There are two inventory numbers. One is in the books, one is in the shop.

## Milestones

| # | Milestone | You are done when |
|---|---|---|
| M0 | Kickoff call | The life of one logger, from board to river to repair |
| M1 | Site and wizard | Dollars, calendar year, their time zone, tax as you leave it |
| M2 | Users and roles | Three people, three views |
| M3 | Items and serial numbers | Two instruments with serials, parts, a place for loans and repairs |
| M4 | Trial instrument | Built, sold, returned, replaced. Then cancelled |
| M5 | Opening | Books and serial numbers as on 30 Nov |
| M6 | Week 1 | Two builds, three sales, one with sales tax |
| M7 | Training and sign-off | Marcus finds the life of a serial in 20 seconds |
| M8 | Hypercare | All support requests and surprises handled |
| M9 | Retrospective | Scored, with your checklist improved |

Checkpoints: the coach checks your site after M3, M5, M6 and M8. In Black Belt nobody tells you how it went until the end.

## Kickoff call: questions worth asking
Don't read these out like a form.
- **The logger:** who gives the number, when? What do you look up later?
- **The two inventory numbers:** which one do you believe? Since when do they differ?
- **Instruments outside:** on loan, for tests, in repair?
- **Sales tax:** who decides today what to charge? Which tool? Which customers are exempt, and where is the paper?
- **The money:** checks, cards, bank transfers: what happens between the customer and the bank?
- **Time:** when can we talk, and what do we write instead?

## Scoring (100 points)
Discovery 15. Requirements and scoping 15. Configuration correctness 25. Data and reconciliation 20. Client communication and curveballs 15. Documentation and handover 10.

A critical failure caps the score at 60: an unbalanced Trial Balance, Temporary Opening not zero, a serial number sold twice, or your own advice on sales tax.

## Retrospective (M9)
1. Your score, by area.
2. Time to first value: site created to first submitted document, in hours of your work.
3. Three things you did well. Three to do differently.
4. Add 3 lines to your onboarding checklist: one about serial numbers, one about working across 12 hours, one about saying "out of scope" well.
5. Teach back: explain to Dana in five lines, by mail, what the site does with sales tax and what not.
