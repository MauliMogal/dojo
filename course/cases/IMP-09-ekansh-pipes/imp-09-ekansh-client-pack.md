# IMP-09 Ekansh Pipes and Fittings: client pack

Dojo, Yellow Belt (Small Migrations), core case. From Busy to ERPNext, with goods on the road on cutover night.
Everything here is fictional practice data: the company, people, GSTINs, phone numbers and amounts. The Busy file layout is a guess: real exports look different from one Busy version to the next.

You read this file. Don't open `imp-09-ekansh-coach-notes.md`: it holds the hidden facts, curveballs and answers.

## How this case works
- **Your site:** a fresh ERPNext site on Frappe Cloud for this client only (ERPNext + India Compliance). You do all the work on the site yourself.
- **Your coach:** Sensei plays the client (Harleen, Manoj, Balwinder, CA Ritika) and coaches you. Yellow Belt: no showing first.
- **Checks:** press "Check my site" in the chat. Sensei says what it wants to see: an export, a pasted report or a screenshot. Never send a password or an API key.
- **Story dates:** November and December 2026. Use the story dates on every document, not today's date. The site fills in today by itself, so watch these places:
  - Bills, receipts, payments, stock entries: change the date. On most of them you first tick "Edit Posting Date and Time".
  - Item prices: set "Valid From" to 1 Apr 2026, also as a column in an import file. Skip it, and your story bills come up with a rate of 0. The site lets you save them.
  - Reports: set the date yourself. In the dues reports, keep "Age as on" on Report Date.
  - Stock typed in the wrong order: the site corrects the value in a job every hour. Wait for it before you compare.
- **Time:** about 10 hours, in 4 sittings.

## What is new here
In IMP-07 the books were messy. Here the **goods** are the hard part. Ask where every item is on cutover night, and which paper exists for it. If you miss one, the stock or the profit is wrong from day one. Also new: staff who speak in codes ("give me 2 GIP15"), and two price lists.

## The handoff from sales
- **Client:** Ekansh Pipes and Fittings, Gill Road, Ludhiana. Proprietor: Harleen Kaur. 11 people. GI and plastic pipes, valves and fittings for dealers and contractors.
- **Now on:** Busy since 2017, on one computer.
- **Sold:** one Frappe Cloud site with ERPNext and India Compliance. No per-user fees.
- **In scope:** items with codes, two price lists, buying, selling, stock, dues, GST.
- **Out of scope:** a dealer portal, payroll, any custom code.
- **Promised date:** first bill in ERPNext on Tuesday 1 December 2026.

## Client brief
Harleen took over from her father in 2024. He knew every pipe by touch. She wants numbers. Manoj has run Busy for nine years and knows all the codes by heart. Balwinder runs the godown and trusts his own notebook more than any screen.

In their words:
- Harleen: "Busy says minus 30 tapes. How can I have minus 30 tapes?"
- Manoj: "The codes are in my fingers. If you change them, I am slow for a year."
- Balwinder: "Goods go first. Paper comes later. That is this business."

## People you will meet

| Person | Role | What they care about |
|---|---|---|
| Harleen Kaur | Owner. Project Champion | Real stock, real profit, who gets which price |
| Manoj Bansal | Accounts and billing, 9 years | His codes, his speed |
| Balwinder Singh | Godown in-charge | Trucks that leave on time |
| CA Ritika Jain | External accountant | GST rate on every item, stock value she can defend |

## Story calendar

| Date (2026) | What happens |
|---|---|
| Fri 20 Nov | Kickoff call (M0) |
| Sat 21 to Sat 28 Nov | You set up the site and bring the masters (M1 to M4) |
| Mon 30 Nov, night | Last entry in Busy, stock count, cutover (M5) |
| Tue 1 to Sat 5 Dec | Week 1 (M6) |
| Sat 5 Dec | Training and sign-off (M7) |
| Mon 7 to Wed 16 Dec | Hypercare (M8) |

The files are the final export of 30 November. You may use them from the first day.

## What the client sent you
Download these from the case page in the Dojo app, or from the course repo. Text copies are in the project files.
1. `Busy - Item Master.xlsx`, with stock and prices (text copy `imp-09-busy-items.csv`)
2. `Busy - Account Master.xlsx`, with balances (text copy `imp-09-busy-accounts.csv`)
3. `Busy - Outstanding.xlsx` (text copy `imp-09-busy-outstanding.csv`)
4. `Busy - Pending Challans.xlsx` (text copy `imp-09-busy-challans.csv`)

They are not clean. Find the problems, write them in a cleaning log, and ask the client when you need an answer.

**Reconcile against:** Busy's stock total, its two outstanding totals, and its profit till date. Your opening profit will differ from Busy's. Explain the difference to the rupee.

## Milestones

| # | Milestone | You are done when |
|---|---|---|
| M0 | Kickoff call and requirements | One-page note with three baskets and a cutover plan, Harleen said OK |
| M1 | Site, wizard and account map | Company set up, and every Busy account has a home |
| M2 | Users, roles and price lists | Right logins, dealer and contractor prices kept apart |
| M3 | Masters | Items, codes, units, customers and suppliers imported and clean |
| M4 | Trial run | A pipe sold by the length and by the metre, checked and cancelled |
| M5 | Cutover | Books and stock as on 30 Nov, every open paper handled, difference explained |
| M6 | Go-live week 1 | Every message from the client is in ERPNext, stock and books match |
| M7 | Training and sign-off | Manoj and Balwinder can do their part without you |
| M8 | Hypercare | All support requests handled |
| M9 | Retrospective | Scored, with your checklist improved |

Checkpoints: the coach checks your site after M3, M5, M6 and M8.

## Kickoff call: questions worth asking
Don't read these out like a form.
- **On the road:** what moves faster than its paper? Who holds the paper?
- **Codes:** who uses them? Are there two codes for one thing?
- **Pipes:** sold by the piece, by the metre, by weight? How long is a piece?
- **Prices:** who gets which price? Who may go below?
- **Stock:** who counts, and when?
- **Cheques:** do you hold cheques with a future date?
- **GST:** who keeps the rates up to date?
- **Profit:** where does the CA want this year's profit till now?
- **Dues:** who will never pay?

## Scoring (100 points)
Discovery 15. Requirements and scoping 15. Configuration correctness 25. Data and reconciliation 20. Client communication and curveballs 15. Documentation and handover 10.

A critical failure caps the score at 60: an unbalanced Trial Balance, Temporary Opening not zero, or the wrong GST on an invoice.

## Retrospective (M9)
1. Your score, by area.
2. Time to first value: site created to first submitted document, in hours of your work.
3. Three things you did well. Three to do differently.
4. Add 3 lines to your onboarding checklist: one about goods and their papers, one about codes, one about price lists.
5. Teach back: explain to a new hire what "Stock Received But Not Billed" is, with an example from this case.
