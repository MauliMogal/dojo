# IMP-17 Zestora Naturals: client pack

Dojo, Green Belt (Compliance and Operations), core case. An online brand: orders come at night, the money comes days later, and the warehouse moves to another state on Wednesday.
Everything here is fictional practice data: the company, people, tax numbers, phone numbers and amounts.

You read this file. Don't open `imp-17-zestora-coach-notes.md`: it holds the hidden facts, curveballs and answers.

## How this case works
- **Your site:** a fresh ERPNext site on Frappe Cloud for this client only (ERPNext + India Compliance). You do all the work on the site yourself.
- **Your coach:** Sensei plays the client (Nikhil, Prerna, Manjula, and the CA). Green Belt: hints only, and only when you ask. Every hint is written down.
- **Checks:** press "Check my site" in the chat. Sensei says what it wants to see: an export, a pasted report or a screenshot. Never send a password or an API key.
- **Story dates:** November and December 2026. Use the story dates on every document, not today's date. The site fills in today by itself, so watch these places:
  - Bills, receipts, payments, stock entries: change the date. On most of them you first tick "Edit Posting Date and Time".
  - Item prices: set "Valid From" to 1 Apr 2026, also as a column in an import file. Skip it, and your story bills come up with a rate of 0. The site lets you save them.
  - Reports: set the date yourself. In the dues reports, keep "Age as on" on Report Date.
  - Stock typed in the wrong order: the site corrects the value in a job every hour. Wait for it before you compare.
- **Time:** about 12 hours, in 4 or 5 sittings.

## What is new here
- **Money that travels:** a customer pays today. The gateway pays you on the second day, less a fee. The courier pays cash orders after weeks. The marketplace pays when it likes. "Sales" and "bank" never match, and that is normal.
- **A second GSTIN:** a warehouse in another state is a second tax person, inside the same company. Even your own boxes need a tax invoice to get there.
- **Returns:** one order in ten comes back. Some were never delivered.
- **The order file:** Shopify's own export, with its strange habits.

## The handoff from sales
- **Client:** Zestora Naturals Private Limited, Hosa Road, Bengaluru. Skin and hair care, made by a contract maker. Started in 2022. 9 people. GSTIN 29AAACZ7310K1Z1.
- **Now on:** Shopify for orders, Zoho Inventory for stock, a CA for the books, and nine tabs of Google Sheets.
- **Sold:** one Frappe Cloud site with ERPNext and India Compliance. No per-user fees.
- **In scope:** items, stock in two cities, website and marketplace sales from files, returns, gateway, cash on delivery and marketplace money, GST for two GSTINs.
- **Out of scope:** a live link to Shopify (step 2), ads, the website itself, payroll, any custom code.
- **Promised date:** December's orders are in ERPNext from Tuesday 1 December 2026.
- **For practice:** the real shop has about 110 orders a day. Your file has about ten a day, so that you can check every one. Build it as if there were 110.

## Client brief
Nikhil runs the brand, Prerna runs everything else. In October they sold a lot and still had no cash. Nobody could say where the money was. The CA asks for sales by state and gets a number with "approx" next to it. From this week, orders for the west go out of a new godown in Bhiwandi, two days faster.

In their words:
- Nikhil: "Sales are up 40%. My bank says the opposite. Somebody is lying."
- Prerna: "Every return is a small story. I have eleven stories on WhatsApp today."
- Manjula: "The computer says 1,240 serums. I counted twice. No."

## People you will meet

| Person | Role | What they care about |
|---|---|---|
| Nikhil Alva | Founder, brand and ads | Cash, speed, a link to Shopify |
| Prerna Kamath | Operations, Project Champion | Returns and refunds that end |
| Manjula Reddy | Godown, Bengaluru | Her count is right |
| CA Srinidhi Rao | Books and GST | Sales by state and by GSTIN, no "approx" |

## Story calendar

| Date (2026) | What happens |
|---|---|
| Tue 17 Nov | Kickoff call (M0) |
| Wed 18 to Sat 28 Nov | Site, items, channels, one order through every step (M1 to M4) |
| Mon 30 Nov, night | Count and opening (M5) |
| Tue 1 to Sat 5 Dec | Week 1. On Wednesday the second GSTIN arrives (M6) |
| Sat 5 Dec | Training and sign-off (M7) |
| Mon 7 to Fri 11 Dec | Hypercare (M8) |

## What the client sent you
Download these from the case page in the Dojo app, or from the course repo.
1. `Zoho and balances 30 Nov.xlsx`: tabs with Zoho's items and stock, Manjula's count, and the CA's balances and suppliers (text copies `imp-17-….csv`).
2. `orders_export_1_to_5_Dec.csv`: Shopify's order export. Use each day on its day.
3. `Bazarika settlement 49.xlsx`: the marketplace's statement. It comes on Friday 4 December (text copy `imp-17-bazarika-settlement.csv`).

They are not clean. Find the problems, write them in a cleaning log, and ask the client when you need an answer. Never change a number without asking whose number it is.

**Reconcile against:** Zoho's stock value against the count, the CA's balances, and for each day: the orders in the file, less what is not a sale.

## Milestones

| # | Milestone | You are done when |
|---|---|---|
| M0 | Kickoff call and requirements | A drawing: order, parcel, money, return, for each of the three channels |
| M1 | Site, wizard, GST | Company, warehouses, clearing accounts for money on its way |
| M2 | Users and roles | Prerna refunds, Manjula sees no prices |
| M3 | Items and channels | 7 items with today's GST, a way to sell to seven states without 5,000 customers |
| M4 | One order through every step | Paid online, cash on delivery, and one return. Then cancelled |
| M5 | Opening | Stock as counted, money on its way explained, books match the CA |
| M6 | Week 1 | Five days of orders, second GSTIN, transfer, marketplace statement, returns |
| M7 | Training and sign-off | Prerna closes a day alone: orders, money, returns |
| M8 | Hypercare | All support requests handled |
| M9 | Retrospective | Scored, with your checklist improved |

Checkpoints: the coach checks your site after M3, M5, M6 and M8.

## Kickoff call: questions worth asking
Don't read these out like a form.
- **An order's life:** from the click to the last rupee, what happens? And if she sends it back?
- **Money on its way:** who holds your money today? How much, since when?
- **Cash on delivery:** how many parcels come back? Who counts them?
- **The marketplace:** what does the statement look like? What do they keep?
- **Stock:** sets, gift boxes, samples: how do they leave the shelf?
- **The new godown:** whose is it? Which states? When does the GSTIN come?
- **Volume:** orders a day now, in Diwali, next year?
- **Batches:** would you need to call back one batch? Decide it now: later is hard.

## Scoring (100 points)
Discovery 15. Requirements and scoping 15. Configuration correctness 25. Data and reconciliation 20. Client communication and curveballs 15. Documentation and handover 10.

A critical failure caps the score at 60: an unbalanced Trial Balance, Temporary Opening not zero, or a sale under the wrong GSTIN.

## Retrospective (M9)
1. Your score, by area.
2. Time to first value: site created to first submitted document, in hours of your work.
3. Three things you did well. Three to do differently.
4. Add 3 lines to your onboarding checklist: one about money on its way, one about two GSTINs, one about returns.
5. Teach back: explain to Nikhil where the money of one cash order is, day by day.
