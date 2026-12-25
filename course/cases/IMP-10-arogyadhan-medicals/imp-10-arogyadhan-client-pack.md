# IMP-10 Arogyadhan Medicals: client pack

Dojo, Yellow Belt (Small Migrations), stretch case. A pharmacy: batches, expiry dates and loose tablets.
Everything here is fictional practice data: the company, people, medicine brands, batches, GSTINs and amounts. No brand here is a real medicine. Nothing here is medical advice.

You read this file. Don't open `imp-10-arogyadhan-coach-notes.md`: it holds the hidden facts, curveballs and answers.

## How this case works
- **Your site:** a fresh ERPNext site on Frappe Cloud for this client only (ERPNext + India Compliance). You do all the work on the site yourself.
- **Your coach:** Sensei plays the client (Rohini, Amol, Suraj, CA Nikhil) and coaches you. Yellow Belt: no showing first.
- **Checks:** press "Check my site" in the chat. Sensei says what it wants to see: an export, a pasted report or a screenshot. Never send a password or an API key.
- **Story dates:** December 2026. Use the story dates on every document, not today's date. The site fills in today by itself, so watch these places:
  - Bills, receipts, payments, stock entries: change the date. On most of them you first tick "Edit Posting Date and Time".
  - Item prices: set "Valid From" to 1 Apr 2026, also as a column in an import file. Skip it, and your story bills come up with a rate of 0. The site lets you save them.
  - Reports: set the date yourself. In the dues reports, keep "Age as on" on Report Date.
  - Stock typed in the wrong order: the site corrects the value in a job every hour. Wait for it before you compare.
  - The POS screen: it always bills on the real date. See the note at the calendar.
- **Time:** about 10 hours, in 4 sittings.

## What is new here
Two strips of the same tablet are not the same. One expires in three weeks, one in a year. ERPNext must know every batch, sell the right one first, and never sell an expired one. And customers buy 4 tablets, not a strip.

The file is one shelf out of the shop: 12 products instead of 1,900. The work per row is the same.

## The handoff from sales
- **Client:** Arogyadhan Medicals, Gangapur Road, Nashik. Owner: Rohini Wagh, pharmacist. 6 people. Open since 2014. GST registered.
- **Now on:** Marg, on one old computer at the counter.
- **Sold:** one Frappe Cloud site with ERPNext and India Compliance. No per-user fees.
- **In scope:** medicines with batch and expiry, counter billing, distributor bills, credit customers, GST.
- **Out of scope:** online medicine orders, linking to doctors' software, any custom code.
- **Promised date:** billing in ERPNext from Monday 7 December 2026.

## Client brief
Rohini knows every regular by name. Her husband Amol does the distributor bills at night. Suraj has been at the counter for four years and types faster than he talks. The old computer has stopped twice this month. Rohini wants to see the shop from home, and she wants to stop throwing expired medicine away.

In their words:
- Rohini: "Last year I threw away medicines for Rs 38,000. Nobody told me they were expiring."
- Amol: "Marg shows stock at MRP. My CA shouts at me every March."
- Suraj: "Customer wants four tablets. He will not wait for your computer."

## People you will meet

| Person | Role | What they care about |
|---|---|---|
| Rohini Wagh | Owner, pharmacist. Project Champion | No wrong or expired medicine leaves the shop |
| Amol Wagh | Purchases and money, evenings | Distributor bills that match, less typing at night |
| Suraj Gaikwad | Counter, 4 years | Speed |
| CA Nikhil Kasar | External accountant | Stock at purchase rate, GST rate by product |

## Story calendar

| Date (2026) | What happens |
|---|---|
| Tue 1 Dec | Kickoff call (M0) |
| Wed 2 to Sat 5 Dec | You set up the site and the masters (M1 to M4) |
| Sun 6 Dec, night | Stock count and opening balances (M5) |
| Mon 7 to Sat 12 Dec | Week 1 (M6) |
| Sat 12 Dec | Training and sign-off (M7) |
| Mon 14 to Wed 23 Dec | Hypercare (M8) |

**About dates:** try the POS screen in M4 with a test bill, then cancel it. For the story days, make Sales Invoices with "Include Payment (POS)" and "Update Stock" ticked, and the story date. For customers on account, tick only "Update Stock".

## What the client sent you
Download these from the case page in the Dojo app, or from the course repo. Text copies are in the project files.
1. `Marg - Batch Stock 06-12-2026.xlsx` (text copy `imp-10-marg-batch-stock.csv`)
2. `Marg - Party Outstanding 06-12-2026.xlsx` (text copy `imp-10-marg-outstanding.csv`)
3. `Purchase rates from bills - Amol.csv`: only for what is still on this shelf.
4. `CA message - balances 6 Dec.txt`

They are not clean. Find the problems, write them in a cleaning log, and ask the client when you need an answer.

**Reconcile against:** Marg's own total at the bottom of the stock file, at MRP, and the two totals in the outstanding file. Then turn MRP into cost, and explain the way from one number to the other.

## Milestones

| # | Milestone | You are done when |
|---|---|---|
| M0 | Kickoff call and requirements | One-page note with three baskets, Rohini said OK |
| M1 | Site and setup wizard | Company, GSTIN and accounts ready |
| M2 | People, places and rules | Users, a place for expired stock, and "first to expire goes first" |
| M3 | Masters | Items with units, batches, MRP and GST; distributors; credit customers |
| M4 | Bill and dry run | A test bill that shows batch and expiry, all cleaned up |
| M5 | Opening stock and balances | Every batch in ERPNext, at cost, and the books as on 6 Dec |
| M6 | Go-live week 1 | Every message from the client is in ERPNext, stock and books match |
| M7 | Training and sign-off | Suraj sells and Amol enters a bill without you |
| M8 | Hypercare | All support requests handled |
| M9 | Retrospective | Scored, with your checklist improved |

Checkpoints: the coach checks your site after M3, M5, M6 and M8.

## Kickoff call: questions worth asking
Don't read these out like a form.
- **Selling:** strip or loose? How do you price 4 tablets?
- **Batches:** which one do you hand out first? When do you hold one back?
- **Expiry:** what do you do with expired medicine? Who takes it back, and until when?
- **The file:** what does "6:5" mean? Is the MRP with GST?
- **Cost:** where do we find the purchase rate?
- **Rules:** what must be on the bill? Which registers do you keep for the inspector?
- **Distributors:** free strips? Credit notes that are still open?
- **Credit:** who buys on account?
- **People:** who may change a price? Who may sell without a prescription being noted?

## Scoring (100 points)
Discovery 15. Requirements and scoping 15. Configuration correctness 25. Data and reconciliation 20. Client communication and curveballs 15. Documentation and handover 10.

A critical failure caps the score at 60: an unbalanced Trial Balance, Temporary Opening not zero, the wrong GST on a bill, or an expired batch sold.

## Retrospective (M9)
1. Your score, by area.
2. Time to first value: site created to first submitted document, in hours of your work.
3. Three things you did well. Three to do differently.
4. Add 3 lines to your onboarding checklist: one about batches, one about loose units, one about cost and MRP.
5. Teach back: explain to a new hire what happens inside ERPNext when a customer buys 4 tablets.
