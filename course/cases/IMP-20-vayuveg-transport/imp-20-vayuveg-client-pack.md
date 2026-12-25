# IMP-20 Vayuveg Transport Co: client pack

Dojo, Green Belt (Compliance and Operations), stretch case. Eight trucks, six drivers, and one question nobody can answer: which truck earns money?
Everything here is fictional practice data: the company, people, tax numbers, phone numbers and amounts.

You read this file. Don't open `imp-20-vayuveg-coach-notes.md`: it holds the hidden facts, curveballs and answers.

## How this case works
- **Your site:** a fresh ERPNext site on Frappe Cloud for this client only (ERPNext + India Compliance). You do all the work on the site yourself.
- **Your coach:** Sensei plays the client (Ghanshyambhai, Prakash, the drivers, and a customer's purchase office). Green Belt: hints only, and only when you ask. Every hint is written down.
- **Checks:** press "Check my site" in the chat. Sensei says what it wants to see: an export, a pasted report or a screenshot. Never send a password or an API key.
- **Story dates:** November and December 2026. Use the story dates on every document, not today's date. The site fills in today by itself, so watch these places:
  - Bills, receipts, payments, stock entries: change the date. On most of them you first tick "Edit Posting Date and Time".
  - Reports: set the date yourself. In the dues reports, keep "Age as on" on Report Date.
- **Time:** about 10 hours, in 3 or 4 sittings.

## What is new here
- **A trip is a small company:** freight comes in, diesel, toll, allowance and repairs go out. In three days it is over, and somebody has to count.
- **Money in a driver's pocket:** he leaves with 15,000 in cash. He comes back with slips, or with a story.
- **Trucks as assets:** two crores on wheels. They lose value each month, and the books must show it.
- **GST the other way round:** for freight, the customer often pays the tax to the government himself. Your bill must say so.

## The handoff from sales
- **Client:** Vayuveg Transport Co, Transport Nagar, Surat. Partnership since 2009. 8 own trucks, hired trucks on busy days. Contract customers in textiles and chemicals. GSTIN 24AAKFV6630H1Z1.
- **Now on:** a trip-sheet book, copied into Excel by Prakash. An accountant with Tally, one month late.
- **Sold:** one Frappe Cloud site with ERPNext and India Compliance. No per-user fees.
- **In scope:** freight bills, dues, driver advances, diesel on credit, toll, hired trucks, profit by truck, trucks as assets, loans.
- **Out of scope:** GPS tracking, tyre management, a driver app, payroll, e-way bills by API, any custom code.
- **Promised date:** the first trip runs on ERPNext on Tuesday 1 December 2026.

## Client brief
Ghanshyam Desai drove a truck himself till 2008. He knows each road and each toll gate. What he doesn't know is money: "Eight trucks run, and the bank limit is full." Prakash writes trip sheets till ten at night. The accountant puts all diesel in one line. So truck 1 and truck 8 look the same.

In their words:
- Ghanshyambhai: "Tell me which truck I should sell. With a number, not with a feeling."
- Prakash: "The driver says diesel 420 litres. I say 400. We settle at 410. Every day."
- Harish, driver: "I need the advance at five in the morning. Not a password."

## People you will meet

| Person | Role | What they care about |
|---|---|---|
| Ghanshyam Desai | Owner, decides | Profit for each truck |
| Prakash Solanki | Dispatch and accounts, Project Champion | Finishing at seven, not at ten |
| The drivers | Harish, Mansukh, Rafiq, Dinesh, Bharat, Suresh | Advance on time, fair settlement |
| Ms Kruti Mehta | Accounts at Tapimatika Textiles, a customer | A bill she can pay without a phone call |

## Story calendar

| Date (2026) | What happens |
|---|---|
| Tue 17 Nov | Kickoff call (M0) |
| Wed 18 to Sat 28 Nov | Site, parties, trucks (M1 to M4) |
| Mon 30 Nov, night | Opening (M5) |
| Tue 1 to Sat 5 Dec | Week 1 (M6) |
| Sat 5 Dec | Training and sign-off (M7) |
| Mon 7 to Fri 11 Dec | Hypercare (M8) |

## What the client sent you
Download these from the case page in the Dojo app, or from the course repo. Each sheet also has a text copy (`imp-20-….csv`).
1. `Trucks and balances.xlsx`: eight trucks with cost and depreciation, balances of 30 November, parties with GSTIN.
2. `Trip sheets 1 to 5 Dec.xlsx`: Prakash's sheet for week 1. A trip is billed on the day the truck is back.

They are not clean. Find the problems, write them in a cleaning log, and ask the client when you need an answer. Never change a number without asking whose number it is.

**Reconcile against:** the trucks' cost and depreciation in both tabs, and each evening the cash that drivers brought back.

## Milestones

| # | Milestone | You are done when |
|---|---|---|
| M0 | Kickoff call and requirements | One trip on paper, with every rupee and who carries it |
| M1 | Site and wizard | Accounts, a cost centre for each truck, reverse charge for freight |
| M2 | Users and roles | Prakash enters, the owner reads. Drivers don't need a login |
| M3 | Parties and trucks | Customers, pump, drivers, eight trucks as assets |
| M4 | One trip through every step | Advance, settlement, diesel, bill. Then cancelled |
| M5 | Opening | Books as on 30 Nov, trucks match, drivers match |
| M6 | Week 1 | Every trip of the week, profit by truck |
| M7 | Training and sign-off | Prakash settles a driver in three minutes |
| M8 | Hypercare | All support requests handled |
| M9 | Retrospective | Scored, with your checklist improved |

Checkpoints: the coach checks your site after M3, M5, M6 and M8.

## Kickoff call: questions worth asking
Don't read these out like a form.
- **A trip:** from the phone call to the money in the bank, what happens?
- **The driver:** what does he get, what does he pay, how do you settle?
- **Diesel:** where, on whose name, who checks the litres?
- **The bill:** when can you send it? What does the customer want to see with it?
- **GST:** who pays it on your freight? What have you told the government?
- **Hired trucks:** what do you pay, when, with what paper?
- **The trucks:** bought when, on which loan? Which one is old?
- **Waiting:** what if the customer keeps the truck for two days?

## Scoring (100 points)
Discovery 15. Requirements and scoping 15. Configuration correctness 25. Data and reconciliation 20. Client communication and curveballs 15. Documentation and handover 10.

A critical failure caps the score at 60: an unbalanced Trial Balance, Temporary Opening not zero, or GST charged on a bill where the customer pays it.

## Retrospective (M9)
1. Your score, by area.
2. Time to first value: site created to the first settled trip, in hours of your work.
3. Three things you did well. Three to do differently.
4. Add 3 lines to your onboarding checklist: one about driver money, one about assets, one about reverse charge.
5. Teach back: explain to Ghanshyambhai what a truck costs him on a day when it stands still.
