# IMP-28 Kashida Handicraft Exports: client pack

Dojo, Brown Belt (Manufacturing and Complex), stretch case. Brass from Moradabad, sold in dollars and euros. The rate never stands still.
Everything here is fictional practice data: the company, people, tax numbers, phone numbers and amounts.

You read this file. Don't open `imp-28-kashida-coach-notes.md`: it holds the hidden facts, curveballs and answers.

## How this case works
- **Your site:** a fresh ERPNext site on Frappe Cloud for this client only (ERPNext + India Compliance). You do all the work on the site yourself.
- **Your coach:** Sensei plays the client (Nazia, Kashif, Irfan, and Rubina). Brown Belt: while you work, Sensei is only the client. You get his review after each milestone.
- **Checks:** press "Check my site" in the chat. Sensei says what it wants to see: an export, a pasted report or a screenshot. Never send a password or an API key.
- **Story dates:** November and December 2026. Use the story dates on every document, not today's date. The site fills in today by itself, so watch these places:
  - Bills, receipts, payments, stock entries: change the date. On most of them you first tick "Edit Posting Date and Time".
  - Reports: set the date yourself. In the dues reports, keep "Age as on" on Report Date.
  - Stock typed in the wrong order: the site corrects the value in a job every hour. Wait for it before you compare.
  - Foreign bills: the rate comes from the internet for today. Type the rate of the story day.
- **Time:** about 12 hours, in 4 sittings.

## What is new here
- **Three currencies.** A bill in dollars has a rupee value on its day. The money comes at another rate. The difference is a gain or a loss, and it has its own account.
- **Exports without GST,** under a Letter of Undertaking (LUT). The tax paid on purchases comes back as a refund.
- **Packing lists:** the customs officer counts cartons, not promises.
- **An advance** paid weeks before the bill.

## The handoff from sales
- **Client:** Kashida Handicraft Exports, Moradabad. Lanterns, candle stands, planters. Buys raw pieces from small workshops, polishes, packs, ships. 34 people. Partnership of Nazia Kashif and her husband. GSTIN 09AARFK5583D1ZV.
- **Now on:** Tally in rupees, buyers' orders by mail, packing lists in Excel.
- **Sold:** one Frappe Cloud site with ERPNext and India Compliance. No per-user fees.
- **In scope:** customers in USD and EUR, export bills, advances, packing lists, purchases, stock, books.
- **Out of scope:** customs filing (the agent does it), forward contracts, the refund application itself, a web shop, any custom code.
- **Promised date:** Tuesday 1 December 2026. The Portland order ships that week.

## Client brief
Four fairs a year, eleven good buyers, two containers a month. Rubina writes each export bill in Excel, then again in rupees in Tally. Nobody knows what a buyer owes in dollars without opening three files. Last year the bank asked for proof of old payments. That took a week.

In their words:
- Nazia: "I think in dollars, I pay in rupees, I sleep badly in both."
- Irfan: "Everything is on my list. Everybody can read it."
- Rubina: "At month end I hunt twelve rupees. Always."

## People you will meet

| Person | Role | What they care about |
|---|---|---|
| Nazia Kashif | Owner, buyers. Decides | Shipping dates, buyers who come back |
| Kashif Anwar | Owner, workshops | Paying the workshops on Friday |
| Irfan Saifi | Packing hall | Right cartons, right labels |
| Rubina Khatoon | Accounts, Project Champion | Bills that match the bank |

## Story calendar

| Date (2026) | What happens |
|---|---|
| Mon 16 Nov | Kickoff call (M0) |
| Tue 17 to Sat 28 Nov | Way of an order, site, currencies, one trial bill (M1 to M4) |
| Mon 30 Nov, night | Opening (M5) |
| Tue 1 to Sat 5 Dec | Week 1 (M6) |
| Sat 5 Dec | Training and sign-off (M7) |
| Mon 7 to Fri 11 Dec | Hypercare (M8) |

## What the client sent you
Download these from the case page in the Dojo app, or from the course repo. Each sheet also has a text copy (`imp-28-….csv`).
1. `Tally 30 November.xlsx`: trial balance, open bills in all currencies, stock, parties.
2. `Order PW-2291.xlsx`: the order from Portland, and the list of the packing hall.

They are not clean. Find the problems, write them in a cleaning log, and ask the client when you need an answer. Never change a number without asking whose number it is.

**Reconcile against:** the trial balance total, the foreign customers in rupees **and** in their own currency, the stock value.

## Milestones

| # | Milestone | You are done when |
|---|---|---|
| M0 | Kickoff call and requirements | The way of one order, from the buyer's mail to the bank |
| M1 | Site and wizard | Rupee books that also know dollars and euros |
| M2 | Users and roles | Packing sees no prices |
| M3 | Customers, items, accounts | Each buyer has a currency and an account in it |
| M4 | Trial order | Advance, bill, packing list, payment at another rate. Then cancelled |
| M5 | Opening | Books as on 30 Nov, in rupees and in dollars |
| M6 | Week 1 | The Portland order ships and is billed |
| M7 | Training and sign-off | Rubina books a foreign payment and explains the difference |
| M8 | Hypercare | All support requests handled |
| M9 | Retrospective | Scored, with your checklist improved |

Checkpoints: the coach checks your site after M3, M5, M6 and M8. In Brown Belt you get his review after each milestone, not during the work.

## Kickoff call: questions worth asking
Don't read these out like a form.
- **The order:** in which unit does the buyer order? In which do you pack?
- **The price:** what is inside it? Freight, insurance?
- **The money:** how much before, how much after, into which account?
- **The rate:** which rate do you use for a bill? Who decides?
- **Bank charges:** who pays them?
- **LUT:** do you have one for this year? Where is it?
- **Papers:** what does the agent need, what does the bank need, for each shipment?
- **Broken goods:** what happens when a buyer finds broken pieces?

## Scoring (100 points)
Discovery 15. Requirements and scoping 15. Configuration correctness 25. Data and reconciliation 20. Client communication and curveballs 15. Documentation and handover 10.

A critical failure caps the score at 60: an unbalanced Trial Balance, Temporary Opening not zero, or an untrue document.

## Retrospective (M9)
1. Your score, by area.
2. Time to first value: site created to first submitted document, in hours of your work.
3. Three things you did well. Three to do differently.
4. Add 3 lines to your onboarding checklist: one about currencies, one about export papers, one about the bank.
5. Teach back: explain to Nazia how there can be a gain that no buyer ever paid.
