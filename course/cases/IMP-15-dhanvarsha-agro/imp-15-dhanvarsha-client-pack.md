# IMP-15 Dhanvarsha Agro Inputs: client pack

Dojo, Green Belt (Compliance and Operations), core case. A real Tally move under time pressure: batches that expire, GSTINs that fail, and invoices the government reads first.
Everything here is fictional practice data: the company, people, tax numbers, phone numbers and amounts.

You read this file. Don't open `imp-15-dhanvarsha-coach-notes.md`: it holds the hidden facts, curveballs and answers.

## How this case works
- **Your site:** a fresh ERPNext site on Frappe Cloud for this client only (ERPNext + India Compliance). You do all the work on the site yourself.
- **Your coach:** Sensei plays the client (Bhavin, Komal, Raju, Kiritbhai, and a truck driver). Green Belt: hints only, and only when you ask. Every hint is written down.
- **Checks:** press "Check my site" in the chat. Sensei says what it wants to see: an export, a pasted report or a screenshot. Never send a password or an API key.
- **Story dates:** November and December 2026. Use the story dates on every document, not today's date. The site fills in today by itself, so watch these places:
  - Bills, receipts, payments, stock entries: change the date. On most of them you first tick "Edit Posting Date and Time".
  - Item prices: set "Valid From" to 1 Apr 2026, also as a column in an import file. Skip it, and your story bills come up with a rate of 0. The site lets you save them.
  - Reports: set the date yourself. In the dues reports, keep "Age as on" on Report Date.
  - Stock typed in the wrong order: the site corrects the value in a job every hour. Wait for it before you compare.
- **Time:** about 14 hours, in 5 or 6 sittings.
- **E-invoice and e-way bill:** no live login in this case. If you have an India Compliance account, you may use sandbox mode: you type the API secret on the site yourself, never in the chat. The site then swaps in test GSTINs. No account? Set it all up as below, and use "Download JSON" for the e-way bill. The e-invoice button only shows when the API is on.

## What is new here
- **Batches:** a seed packet has a last date. After that day, selling it is an offence. The site must stop it, not the salesman.
- **GSTINs that fail:** Tally takes any 15 letters. ERPNext checks them. You will find out at 9 pm, on import.
- **E-invoice:** for a firm this size, a bill to a dealer is not a bill until the portal gives it a number.
- **A full Tally export:** ledgers, bills, items, batches and a trial balance that hides three traps.

## The handoff from sales
- **Client:** Dhanvarsha Agro Inputs, Gondal Road, Rajkot. Partnership of two brothers, since 1998. Seeds, fertiliser, crop protection, sprayers. 16 dealers, and farmers at the counter. 11 people. GSTIN 24AAQFD4417K1Z9.
- **Now on:** Tally Prime. A separate small program for e-invoices. A diary for expiry dates.
- **Sold:** one Frappe Cloud site with ERPNext and India Compliance. No per-user fees: the godown gets logins too.
- **In scope:** masters, opening bills, batch stock in three places, selling, buying, returns, e-invoice and e-way bill set up and tested, training.
- **Out of scope:** 2 years of old Tally vouchers, payroll, a dealer app, SMS to farmers, any custom code.
- **Promised date:** the first dealer truck leaves with an ERPNext bill on Tuesday 1 December 2026.

## Client brief
In November and December farmers sow wheat, cumin and gram. Dealers call at 7 in the morning and want the truck by noon. Bhavin sells on the phone. Raju loads whatever stands in front. Komal makes the bill in Tally, types it again in the e-invoice program, and types the e-way bill a third time. In October a dealer sent back 40 packets that had expired on his shelf. They had been sold with 12 days left.

In their words:
- Bhavin: "The truck can't wait for a computer. Three weeks of season pay for the year."
- Komal: "I type every bill three times. The mistakes are in the third one."
- Raju: "Batch number? It is on the box. Why do you want it?"

## People you will meet

| Person | Role | What they care about |
|---|---|---|
| Bhavin Vekariya | Partner, sales. Decides | Trucks on the road, dealers happy |
| Kiritbhai Vekariya | Elder partner, money | Old dues, the bank, what is stuck in the godown |
| Komal Ranpariya | Accounts, Project Champion | Typing once. Her GST return on the 11th |
| Raju Makwana | Godown | Loading fast, no paper |

## Story calendar

| Date (2026) | What happens |
|---|---|
| Mon 16 Nov | Kickoff call (M0) |
| Tue 17 to Sat 28 Nov | Site, users, masters, one trial of everything (M1 to M4) |
| Mon 30 Nov, night | Stock count and opening (M5) |
| Tue 1 to Sat 5 Dec | Week 1 (M6) |
| Sat 5 Dec | Training and sign-off (M7) |
| Mon 7 to Fri 11 Dec | Hypercare (M8) |

## What the client sent you
Download these from the case page in the Dojo app, or from the course repo. Each sheet also has a text copy (`imp-15-tally-….csv`).
1. `Tally - List of Ledgers.xlsx`: every ledger with address, GSTIN, PAN, closing balance.
2. `Tally - Bills.xlsx`: open bills, tabs Receivable and Payable.
3. `Tally - Stock Items and Batches.xlsx`: tab Items with HSN and rates, tab Batches with dates, godown, quantity, value.
4. `Tally - Trial Balance.xlsx`: 1 April to 30 November.

They are not clean. Find the problems, write them in a cleaning log, and ask the client when you need an answer. Never change a number without asking whose number it is.

**Reconcile against:** the trial balance (debtors, creditors, every other ledger), the two bill totals, the total of the batch sheet. Tally's trial balance shows opening stock and purchases. Yours will show closing stock and cost of goods sold. Explain the difference on one page.

## Milestones

| # | Milestone | You are done when |
|---|---|---|
| M0 | Kickoff call and requirements | Requirements note with three baskets, and a cutover plan by the hour |
| M1 | Site, wizard, GST | Company, three warehouses, batches switched on, e-invoice from 1 December, e-way bill limit |
| M2 | Users and roles | Raju sees stock, not prices. Komal can't change a posted bill |
| M3 | Masters | Items with batch and right GST, dealers clean, every GSTIN passes |
| M4 | Dry run | One bill with batch, one return, one e-way bill file, then cancelled. The cutover plan is timed |
| M5 | Opening | Bill by bill, batch by batch, as on 30 Nov, reconciled to Tally |
| M6 | Week 1 | Every message is in ERPNext, every dealer bill has the data for an e-invoice |
| M7 | Training and sign-off | Komal bills a truck in 5 minutes. Raju finds a batch by its date |
| M8 | Hypercare | All support requests handled |
| M9 | Retrospective | Scored, with your checklist improved |

Checkpoints: the coach checks your site after M3, M5, M6 and M8.

## Kickoff call: questions worth asking
Don't read these out like a form.
- **The truck:** what happens between the dealer's call and the truck leaving? Who writes what?
- **E-invoice:** since when? Who has the login? What do you do when the portal is down?
- **Batches:** who looks at the date? What happens with a batch near its end? Who takes it back?
- **Prices:** dealer, farmer, special? Who may go lower?
- **Dues:** which dealer worries you? Any bill he does not accept?
- **GSTINs:** when were they last checked? Has anybody moved or closed?
- **Tally:** which ledgers do you know are wrong?
- **Cutover:** what is the quietest evening? What do we do if we are not ready by Tuesday 6 am?

## Scoring (100 points)
Discovery 15. Requirements and scoping 15. Configuration correctness 25. Data and reconciliation 20. Client communication and curveballs 15. Documentation and handover 10.

A critical failure caps the score at 60: an unbalanced Trial Balance, Temporary Opening not zero, an expired batch sold, or a bill with a wrong GSTIN.

## Retrospective (M9)
1. Your score, by area.
2. Time to first value: site created to first submitted document, in hours of your work.
3. Three things you did well. Three to do differently.
4. Add 3 lines to your onboarding checklist: one about GSTIN checks, one about batches, one about the night of the move.
5. Teach back: explain to Kiritbhai why ERPNext shows another trial balance than Tally on the same day, and why both are right.
