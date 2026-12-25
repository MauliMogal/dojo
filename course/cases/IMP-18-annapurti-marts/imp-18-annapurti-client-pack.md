# IMP-18 Annapurti Mini Marts: client pack

Dojo, Green Belt (Compliance and Operations), stretch case. Four shops, one godown, twenty closing sheets, and a cash box that is short on two evenings.
Everything here is fictional practice data: the company, people, tax numbers, phone numbers and amounts.

You read this file. Don't open `imp-18-annapurti-coach-notes.md`: it holds the hidden facts, curveballs and answers.

## How this case works
- **Your site:** a fresh ERPNext site on Frappe Cloud for this client only (ERPNext + India Compliance). You do all the work on the site yourself.
- **Your coach:** Sensei plays the client (Jaysingh, Madhura, the cashiers, and a hostel warden). Green Belt: hints only, and only when you ask. Every hint is written down.
- **Checks:** press "Check my site" in the chat. Sensei says what it wants to see: an export, a pasted report or a screenshot. Never send a password or an API key.
- **Story dates:** November and December 2026. Use the story dates on every document, not today's date. The site fills in today by itself, so watch these places:
  - Bills, receipts, payments, stock entries: change the date. On most of them you first tick "Edit Posting Date and Time".
  - Item prices: set "Valid From" to 1 Apr 2026, also as a column in an import file. Skip it, and your story bills come up with a rate of 0. The site lets you save them.
  - Reports: set the date yourself. In the dues reports, keep "Age as on" on Report Date.
  - Stock typed in the wrong order: the site corrects the value in a job every hour. Wait for it before you compare.
  - The till screen (POS) only bills on the real date. Practise it once with today's date and cancel. For the story days, make one Sales Invoice for each shop and day, with "Include Payment (POS)" and the story date.
- **Time:** about 10 hours, in 3 or 4 sittings.

## What is new here
- **Barcodes:** a cashier never types an item name. One wrong barcode sells coffee as candles, all day.
- **Shops are places and tills:** each shop has its own stock, its own cash box and its own person at the till.
- **Closing:** every night, what the site says must meet what the hand counts. The difference is a story. You find the story, not a culprit.
- **A godown that feeds four shops** every morning at seven.

## The handoff from sales
- **Client:** Annapurti Mini Marts, Kolhapur. Four neighbourhood shops: Rajarampuri, Shahupuri, Tarabai Park, Kasba Bawada. Godown in Shiroli. 31 people. GSTIN 27AATPB6604G1ZP.
- **Now on:** Busy with one computer in each shop. Files go to the head office by mail at night.
- **Sold:** one Frappe Cloud site with ERPNext. No per-user fees: every cashier gets a login of his own.
- **In scope:** items with barcodes, stock in five places, tills and closing, transfers, buying, account customers, daily report to the owner.
- **Out of scope:** weighing scales, loyalty points, home delivery app, payroll, any custom code.
- **Promised date:** all four shops open on ERPNext on Tuesday 1 December 2026.

## Client brief
Jaysingh opened the first shop in 2014 and drives between four of them now. Each night he gets four sheets on WhatsApp. He reads only one line: short or not short. By November, 38,450 rupees had gone missing since April. His sister Madhura keeps the books and says: "It is small money every day. That is why nobody looks."

In their words:
- Jaysingh: "I trust people. I count money. Both."
- Madhura: "Four shops, four Busys, four truths."
- Imran, cashier: "The queue is ten people long. Whatever you give me must beep."

## People you will meet

| Person | Role | What they care about |
|---|---|---|
| Jaysingh Bhosale | Owner, decides | Cash, and no scenes in the shop |
| Madhura Bhosale | Accounts and buying, Project Champion | One truth for four shops |
| Imran Bagwan | Cashier, Shahupuri | Speed |
| Nitin and Shubhangi | Cashiers, Rajarampuri | To be treated fairly |
| Mrs Desai | Warden, Vidyadevi Girls Hostel | One bill a month |

## Story calendar

| Date (2026) | What happens |
|---|---|
| Wed 18 Nov | Kickoff call (M0) |
| Thu 19 to Sat 28 Nov | Site, items, tills (M1 to M4) |
| Mon 30 Nov, night | Count in five places, opening (M5) |
| Tue 1 to Sat 5 Dec | Week 1 (M6) |
| Sat 5 Dec | Training and sign-off (M7) |
| Mon 7 to Fri 11 Dec | Hypercare (M8) |

## What the client sent you
Download these from the case page in the Dojo app, or from the course repo.
1. `Busy items and balances.xlsx`: tab "Items" with barcodes, prices and stock in five places, tab "Balances", tab "Parties" (text copies `imp-18-….csv`).
2. `Closing sheets 1 to 5 Dec.xlsx`: one block for each shop and day (text copy `imp-18-closing-sheets.csv`). Use each day on its day.

They are not clean. Find the problems, write them in a cleaning log, and ask the client when you need an answer. Never change a number without asking whose number it is.

**Reconcile against:** the stock value of each place at the bottom of the item list, the CA's balances, and each night the cash that was counted.

## Milestones

| # | Milestone | You are done when |
|---|---|---|
| M0 | Kickoff call and requirements | One day in a shop on paper, from the morning van to the closing |
| M1 | Site and wizard | Five warehouses, a cash account for each till, GST |
| M2 | Users and roles | Each cashier has his own login and sees his own shop |
| M3 | Items and barcodes | Every packet beeps, with the right name, price and GST |
| M4 | A till, tried out | One shop's till opened, three bills, closed with a difference, on today's date |
| M5 | Opening | Stock in five places, books as on 30 Nov |
| M6 | Week 1 | 20 closings, transfers, purchases, one bill for a company |
| M7 | Training and sign-off | Imran serves three customers in two minutes, and closes |
| M8 | Hypercare | All support requests handled |
| M9 | Retrospective | Scored, with your checklist improved |

Checkpoints: the coach checks your site after M3, M5, M6 and M8.

## Kickoff call: questions worth asking
Don't read these out like a form.
- **A shop's day:** who opens, who brings milk, who closes, who counts?
- **The till:** how many people use one till? What else is paid out of it?
- **Barcodes:** which items have none? What is weighed?
- **Prices:** same in all shops? Who changes them, how fast?
- **Cash:** where does it sleep? When does it go to the bank?
- **No internet:** what do you do when the line is down at 7 pm?
- **Credit:** who buys now and pays later?
- **The short cash:** since when, where, when? Who has asked the cashiers?

## Scoring (100 points)
Discovery 15. Requirements and scoping 15. Configuration correctness 25. Data and reconciliation 20. Client communication and curveballs 15. Documentation and handover 10.

A critical failure caps the score at 60: an unbalanced Trial Balance, Temporary Opening not zero, or an accusation in writing without proof.

## Retrospective (M9)
1. Your score, by area.
2. Time to first value: site created to the first beep, in hours of your work.
3. Three things you did well. Three to do differently.
4. Add 3 lines to your onboarding checklist: one about barcodes, one about closing a till, one about talking to people.
5. Teach back: explain to Imran why he counts his cash before he sees what the site expects.
