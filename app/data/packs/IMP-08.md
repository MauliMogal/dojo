# IMP-08 Tantuvika Handloom Boutique: client pack

Dojo, Yellow Belt (Small Migrations), core case. Clothes: one design, many sizes and colours.
Everything here is fictional practice data: the company, people, GSTINs, phone numbers and amounts.

You read this file. Don't open `imp-08-tantuvika-coach-notes.md`: it holds the hidden facts, curveballs and answers.

## How this case works
- **Your site:** a fresh ERPNext site on Frappe Cloud for this client only (ERPNext + India Compliance). You do all the work on the site yourself.
- **Your coach:** Sensei plays the client (Vasudha, Kailash, Payal, CA Dinesh) and coaches you. Yellow Belt: no showing first.
- **Checks:** press "Check my site" in the chat. Sensei says what it wants to see: an export, a pasted report or a screenshot. Never send a password or an API key.
- **Story dates:** December 2026. Use the story dates on every document, not today's date. The site fills in today by itself, so watch these places:
  - Bills, receipts, payments, stock entries: change the date. On most of them you first tick "Edit Posting Date and Time".
  - Item prices: set "Valid From" to 1 Apr 2026, also as a column in an import file. Skip it, and your story bills come up with a rate of 0. The site lets you save them.
  - Reports: set the date yourself. In the dues reports, keep "Age as on" on Report Date.
  - Stock typed in the wrong order: the site corrects the value in a job every hour. Wait for it before you compare.
  - The POS screen: it always bills on the real date. See the note at the calendar.
- **Time:** about 8 hours, in 3 or 4 sittings.

## What is new here
Variants. A "Cotton Kurta" is not one thing on the shelf. It is Indigo in M, Maroon in XL, and so on. And the old stock is in a Google Sheet that four hands have typed in, with colours spelt three ways.

## The handoff from sales
- **Client:** Tantuvika Handloom Boutique, C-Scheme, Jaipur. Owner: Vasudha Rathi. 5 people. GST registered.
- **Now on:** one Google Sheet for stock, a bill book at the counter, and the CA's own books.
- **Sold:** one Frappe Cloud site with ERPNext and India Compliance. No per-user fees.
- **In scope:** items with sizes and colours, stock in more than one place, counter billing, purchases, GST.
- **Out of scope:** an online store, Instagram orders in ERPNext on their own, any custom code.
- **Promised date:** counter billing in ERPNext from Monday 7 December 2026.

## Client brief
Vasudha designs, weavers in Chanderi and block printers in Sanganer make, and the shop sells. December is the best month: weddings, tourists and a craft fair. Every evening Kailash updates the sheet. Every morning Vasudha opens it and something is broken.

In their words:
- Vasudha: "A bride asked for the maroon jacket in M. The sheet said 2. We looked for an hour. There was none."
- Kailash: "Madam's sister types, madam types, Payal types. Then they ask me why it is wrong."
- Payal: "Can I just do it from my phone?"

## People you will meet

| Person | Role | What they care about |
|---|---|---|
| Vasudha Rathi | Owner and designer | Which size and colour is left, and where. Clean brand, clean bill |
| Kailash Saini | Shop in-charge, 8 years | Less typing, fewer arguments |
| Payal Mathur | Part-time: Instagram and the fair | Speed, phone, no training |
| CA Dinesh Khandal | External accountant | Right GST rate on every piece |

## Story calendar

| Date (2026) | What happens |
|---|---|
| Tue 1 Dec | Kickoff call (M0) |
| Wed 2 to Fri 4 Dec | You set up the site and the masters (M1 to M4) |
| Sat 5 Dec, night | Stock count and opening balances (M5) |
| Mon 7 to Sat 12 Dec | Week 1, with the craft fair from Friday (M6) |
| Sat 12 Dec | Training and sign-off (M7) |
| Mon 14 to Tue 22 Dec | Hypercare (M8) |

**About dates:** try the POS screen in M4 with a test bill, open and close the till once, then cancel it. For the story days, make normal Sales Invoices with "Include Payment (POS)" and "Update Stock" ticked, and the story date, so that the books fall on the right day.

## What the client sent you
Download these from the case page in the Dojo app, or from the course repo. A text copy is in the project files.
1. `Tantuvika stock - Google Sheet export.xlsx`: four tabs (text copy `imp-08-stock-sheet.csv`).
2. `CA mail - balances 5 Dec.txt`: the opening balances.

They are not clean. Find the problems, write them in a cleaning log, and ask the client when you need an answer.

**Reconcile against:** the total of the sheet is broken. Vasudha has last week's total in her head: "Rs 2,32,840 for shop and store room together. Nothing has changed since then." Your stock value must match it, or you explain the difference to the rupee.

## Milestones

| # | Milestone | You are done when |
|---|---|---|
| M0 | Kickoff call and requirements | One-page note with three baskets, Vasudha said OK |
| M1 | Site and setup wizard | Company, GSTIN and accounts ready |
| M2 | People, places and tills | Users, warehouses, payment modes, and a till for each selling place |
| M3 | Items and variants | Every design, size and colour is one clear item, with price and GST |
| M4 | Bill, labels and dry run | A test bill on the POS screen, a barcode label, all cleaned up |
| M5 | Opening stock and balances | Stock by place and the books as on 5 Dec |
| M6 | Go-live week 1 | Every message from the client is in ERPNext, stock and books match |
| M7 | Training and sign-off | Kailash and Payal can sell without you |
| M8 | Hypercare | All support requests handled |
| M9 | Retrospective | Scored, with your checklist improved |

Checkpoints: the coach checks your site after M3, M5, M6 and M8.

## Kickoff call: questions worth asking
Don't read these out like a form.
- **The product:** what makes two pieces different for you? Size, colour, print? What does a new collection change?
- **Names:** what do you call this colour? Who else calls it something else?
- **Places:** where does stock sit? What leaves the shop, and comes back?
- **Selling:** who gives a discount? What about exchange and return?
- **Price:** is the tag price with GST or without?
- **The sheet:** who types in it? What do the notes mean? What is each tab for?
- **People:** who should not see the cost?
- **The fair:** when, where, who, how do people pay?
- **Wishes:** what would you look at every Sunday?

## Scoring (100 points)
Discovery 15. Requirements and scoping 15. Configuration correctness 25. Data and reconciliation 20. Client communication and curveballs 15. Documentation and handover 10.

A critical failure caps the score at 60: an unbalanced Trial Balance, Temporary Opening not zero, or the wrong GST on a bill.

## Retrospective (M9)
1. Your score, by area.
2. Time to first value: site created to first submitted document, in hours of your work.
3. Three things you did well. Three to do differently.
4. Add 3 lines to your onboarding checklist: one about variants, one about shared sheets, one about selling away from the shop.
5. Teach back: explain to a new hire when to make a variant, when to make a new item, and when to use neither.
