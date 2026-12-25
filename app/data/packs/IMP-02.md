# IMP-02 Rasvanti Kitchenware Traders: client pack

Dojo, White Belt (First Live), core case. A new trading firm. No old data to migrate, but real stock from day one.
Everything here is fictional practice data: the company, people, GSTINs, phone numbers and amounts.

You read this file. Don't open `imp-02-rasvanti-coach-notes.md`: it holds the hidden facts, curveballs and answers.

## How this case works
- **Your site:** a fresh ERPNext site on Frappe Cloud for this client only (ERPNext + India Compliance). You do all the work on the site yourself.
- **Your coach:** Sensei plays the client (Devendra, Meghna, Balram, CA Vaidehi) and coaches you. White Belt: Sensei shows first, then you do it. You did setup once in IMP-01, so expect less help on M1 and M2.
- **Checks:** press "Check my site" in the chat. Sensei says what it wants to see: an export, a pasted report or a screenshot. Never send a password or an API key.
- **Story dates:** November and December 2026. Use the story dates on every document, not today's date. The site fills in today by itself, so watch these places:
  - Bills, receipts, payments, stock entries: change the date. On most of them you first tick "Edit Posting Date and Time".
  - Item prices: set "Valid From" to 1 Apr 2026, also as a column in an import file. Skip it, and your story bills come up with a rate of 0. The site lets you save them.
  - Reports: set the date yourself. In the dues reports, keep "Age as on" on Report Date.
  - Stock typed in the wrong order: the site corrects the value in a job every hour. Wait for it before you compare.
- **Time:** about 8 hours, in 3 or 4 sittings.

## What is new here, compared to Pramukh
Stock. You buy goods, keep them in two places, sell them by the box and by the piece, and the system must always know what is left and what it cost.

## The handoff from sales
- **Client:** Rasvanti Kitchenware Traders, a partnership firm in Indore. Started on 1 October 2026.
- **Sold:** one Frappe Cloud site with ERPNext and India Compliance. No per-user fees.
- **In scope:** buying, stock in two places, selling, GST invoices, payments, basic reports.
- **Out of scope:** payroll, website, point of sale hardware, any custom code.
- **Target:** first supplier delivery booked in ERPNext on Tuesday 24 November 2026.

## Client brief
Devendra Rathore sold utensils for other people for 18 years. Now he has his own firm with his sister Meghna. They buy steel, aluminium and plastic kitchenware from factories and sell to shops and hotel suppliers in Madhya Pradesh. They have a godown on Sanwer Road and a small shop in Siyaganj market. Ten people work there.

They have not sold anything yet. The first order is ready to go to the suppliers. Customers are already asking, and orders will come in on WhatsApp before the goods do.

In their words:
- Devendra: "My old boss never knew his stock. Every year he lost lakhs. I will not be like him."
- Meghna: "I want GST clean from the first bill. No jugaad."
- Devendra: "I sell by box, I sell by piece. System should not confuse my boys."

## People you will meet

| Person | Role | What they care about |
|---|---|---|
| Devendra Rathore | Partner, runs sales | Speed, margins, never running out of fast items |
| Meghna Rathore | Partner, runs office and money. Project Champion | Clean GST, every rupee explained |
| Balram Verma | Godown in-charge | Not being blamed for missing stock, less typing |
| CA Vaidehi Joshi | External accountant | Correct tax type on every bill, monthly numbers on time |

## Story calendar

| Date (2026) | What happens |
|---|---|
| Thu 19 Nov | Kickoff call (M0) |
| Fri 20 and Sat 21 Nov | You set up the site (M1 to M4) |
| Sun 22 Nov | Opening balances (M5) |
| Mon 23 Nov | Go-live: purchase orders and sales orders |
| Mon 23 to Sat 28 Nov | Week 1 (M6) |
| Sat 28 Nov | Training and sign-off (M7) |
| Mon 30 Nov to Wed 9 Dec | Hypercare (M8) |

## What the client sent you
Download these from the case page in the Dojo app, or from the course repo. Text copies are in the project files.
1. `Dhatukosh price list Nov 2026.pdf`: steel and aluminium supplier (text copy in `imp-02-price-lists.csv`).
2. `Polyvarna rate sheet.xlsx`: plastic and kettle supplier (same text copy).
3. `First order plan - Meghna.xlsx`: what they want to buy first, and their selling prices (text copy `imp-02-first-order-plan.csv`).
4. `WhatsApp orders - Rasvanti group.txt`: the group chat where orders come in.

They are not clean. Find the problems, write them in a cleaning log, and ask the client when you need an answer.

**Reconcile against:** Meghna's own total for the first order, at the bottom of her plan. Your purchase orders must match it, or you must explain the difference to the rupee.

## Milestones

| # | Milestone | You are done when |
|---|---|---|
| M0 | Kickoff call and requirements | One-page note with three baskets, Meghna said OK |
| M1 | Site and setup wizard | Company set up with GSTIN, fiscal year and chart of accounts |
| M2 | Users, roles and warehouses | Right logins, and the places where stock is kept |
| M3 | Masters | Items with units, tax and prices; suppliers; customers; payment terms |
| M4 | Invoice look and dry run | Print format checked, one full buy-and-sell test done and cleaned up |
| M5 | Opening balances | The books as on the night of 22 Nov |
| M6 | Go-live week 1 | Every message from the client is in ERPNext, stock and books match |
| M7 | Training and sign-off | Balram and Meghna can do their part without you |
| M8 | Hypercare | All support requests handled |
| M9 | Retrospective | Scored, with your checklist improved |

Checkpoints: the coach checks your site after M3, M5, M6 and M8.

## Kickoff call: questions worth asking
Don't read these out like a form.
- **Goods:** what do they sell? How is it packed? Who decides the price?
- **Places:** where does stock sit? Who moves it?
- **Buying:** from whom, from which state, on what terms?
- **Selling:** to whom, from which state? Credit?
- **Tax:** GST number? Who files?
- **Control:** when is something "running low"? Who may buy more?
- **People:** who types, who only looks, who should not see margins?
- **Money:** who put in how much? What has already been spent?
- **Wishes:** what would make them say "this was worth it"?

## Scoring (100 points)
Discovery 15. Requirements and scoping 15. Configuration correctness 25. Data and reconciliation 20. Client communication and curveballs 15. Documentation and handover 10.

A critical failure caps the score at 60: an unbalanced Trial Balance, Temporary Opening not zero, or the wrong GST type on an invoice.

## Retrospective (M9)
1. Your score, by area.
2. Time to first value: site created to first submitted document, in hours of your work.
3. Three things you did well. Three to do differently.
4. Add 3 lines to your onboarding checklist: one about units, one about warehouses, one about GST.
5. Teach back: explain to a new hire what happens to stock and money at each step, from purchase order to payment.
