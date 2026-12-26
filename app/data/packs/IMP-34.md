# IMP-34 Ushmak Boilers: client pack

Dojo, Black Belt (Real World), stretch case. Eleven boilers a year, no two alike. And a promise that you did not make.
Everything here is fictional practice data: the company, people, tax numbers, phone numbers and amounts.

You read this file. Don't open `imp-34-ushmak-coach-notes.md`: it holds the hidden facts, curveballs and answers.

## How this case works
- **Your site:** a fresh ERPNext site on Frappe Cloud for this client only (ERPNext + India Compliance). You do all the work on the site yourself.
- **Your coach:** Sensei plays the client (Murugesan, Kavin, Revathi, Selvi). Black Belt: Sensei is only the client, until the end. In hypercare, one surprise a day.
- **Checks:** press "Check my site" in the chat. Sensei says what it wants to see: an export, a pasted report or a screenshot. Never send a password or an API key.
- **Story dates:** November and December 2026. Use the story dates on every document, not today's date. The site fills in today by itself, so watch these places:
  - Bills, receipts, payments, stock entries: change the date. On most of them you first tick "Edit Posting Date and Time".
  - Reports: set the date yourself. In the dues reports, keep "Age as on" on Report Date.
  - Stock typed in the wrong order: the site corrects the value in a job every hour. Wait for it before you compare.
- **Time:** about 15 hours, in 4 or 5 sittings.

## What is new here
- **Engineer to order:** the parts list is born during the work. It changes after you started.
- **Each boiler is a project,** a store, and a small profit and loss.
- **Money at milestones:** 30% with the order, 40% when the material is there, 20% before dispatch, 10% after commissioning. An advance is not a sale.
- **A promise by sales:** one line, with two exclamation marks. Find out what is true for this client before you say yes, and before you say no.

## The handoff from sales
- **Client:** Ushmak Boilers, SIDCO, Coimbatore. Steam boilers for spinners, rice mills and laundries. 52 people. Family of A. Murugesan. GSTIN 33AAEFU7726M1ZR.
- **Now on:** Tally, a plan in Excel, drawings on Kavin's computer.
- **Sold:** one Frappe Cloud site with ERPNext and India Compliance. No per-user fees.
- **In scope:** orders with milestones, parts lists, stock by boiler, purchase, cost by boiler, bills, dues, books.
- **Also in the notes of sales, word for word:** "Customer very happy: drawing upload makes BOM automatically!!"
- **Out of scope:** drawing software, strength calculation, the boiler inspector's portal, payroll, any custom code.
- **Promised date:** Tuesday 1 December 2026.

## Client brief
A boiler takes four months and 40,000 decisions. In April they quoted one for 36 lakh. In November nobody knows what it cost so far. Revathi has a customer's 25 lakh on the table and doesn't know if it's income. Kavin draws until midnight, then types the parts list again in Excel, because "the computer can't read my drawing". Then somebody from Frappe told him it can.

In their words:
- Murugesan: "I build boilers for 31 years. I know if it was good when the last bill is paid. Two years later."
- Kavin: "Finally! The drawing makes the list. When do we start?"
- Revathi: "He has paid 70%. Did we sell 70% of a boiler?"

## People you will meet

| Person | Role | What they care about |
|---|---|---|
| A. Murugesan | Owner. Decides | His name on the boiler |
| Kavin Murugesan | Son, engineer | Never typing a list twice |
| Revathi Sundaram | Accounts, Project Champion | Advances that aren't income |
| Selvi Perumal | Store and purchase | Plates that are for *this* boiler |

## Story calendar

| Date (2026) | What happens |
|---|---|
| Mon 16 Nov | Kickoff call (M0) |
| Tue 17 to Sat 28 Nov | Workshop visit, site, a trial boiler (M1 to M4) |
| Mon 30 Nov, night | Opening, with a boiler half built (M5) |
| Tue 1 to Sat 5 Dec | Week 1 (M6) |
| Sat 5 Dec | Training and sign-off (M7) |
| Mon 7 to Fri 11 Dec | Hypercare, with a surprise a day (M8) |

## What the client sent you
Download these from the case page in the Dojo app, or from the course repo. Each sheet also has a text copy (`imp-34-….csv`).
1. `Tally 30 November.xlsx`: trial balance, open bills, parties.
2. `Workshop.xlsx`: the three orders, stock, the quotation of B-205, the first parts list of B-207.

They are not clean. Find the problems, write them in a cleaning log, and ask the client when you need an answer. Never change a number without asking whose number it is.

**Reconcile against:** the trial balance total, open bills, and the material that already stands in boiler B-205.

## Milestones

| # | Milestone | You are done when |
|---|---|---|
| M0 | Kickoff call | The life of one boiler on paper, with the money beside it |
| M1 | Site and wizard | A store, a bay for each boiler |
| M2 | Users and roles | The workshop sees parts, not prices |
| M3 | Orders and parts lists | Three projects, one order with four milestones, one parts list |
| M4 | Trial boiler | Advance, material to the bay, finished, billed. Then cancelled |
| M5 | Opening | Books as on 30 Nov, B-205 half built in its bay |
| M6 | Week 1 | B-205 is finished and leaves, B-207 starts |
| M7 | Training and sign-off | Kavin changes a parts list and Selvi sees what to buy |
| M8 | Hypercare | All support requests and surprises handled |
| M9 | Retrospective | Scored, with your checklist improved |

Checkpoints: the coach checks your site after M3, M5, M6 and M8. In Black Belt nobody tells you how it went until the end.

## Kickoff call: questions worth asking
Don't read these out like a form.
- **The quotation:** how do you come to 36 lakh? Who compares it afterwards?
- **The parts list:** when is it complete? Who may change it, and who hears of it?
- **The money:** what triggers each payment? What paper goes with it?
- **Delay:** what do you pay when you're late?
- **The end:** who signs that a boiler works?
- **Material:** may a plate of one boiler go into another?
- **The promise:** what exactly did Frappe tell you about the drawings? What did you see, and what do your own files look like?

## Scoring (100 points)
Discovery 15. Requirements and scoping 15. Configuration correctness 25. Data and reconciliation 20. Client communication and curveballs 15. Documentation and handover 10.

A critical failure caps the score at 60: an unbalanced Trial Balance, Temporary Opening not zero, an advance booked as a sale, or a promise about the drawings that you never tried with a file from Kavin.

## Retrospective (M9)
1. Your score, by area.
2. Time to first value: site created to first submitted document, in hours of your work.
3. Three things you did well. Three to do differently.
4. Add 3 lines to your onboarding checklist: one about work made to order, one about advances, one about promises of colleagues.
5. Teach back: explain to Revathi, in one minute, why 25 lakh in the bank are not income yet.
