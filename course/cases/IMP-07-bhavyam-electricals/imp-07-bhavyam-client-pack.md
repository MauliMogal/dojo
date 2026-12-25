# IMP-07 Bhavyam Electricals Distributors: client pack

Dojo, Yellow Belt (Small Migrations), core case. Your first Tally migration, in the middle of the year.
Everything here is fictional practice data: the company, people, GSTINs, phone numbers and amounts.

You read this file. Don't open `imp-07-bhavyam-coach-notes.md`: it holds the hidden facts, curveballs and answers.

## How this case works
- **Your site:** a fresh ERPNext site on Frappe Cloud for this client only (ERPNext + India Compliance). You do all the work on the site yourself.
- **Your coach:** Sensei plays the client (Nitin, Aditya, Sushma, Prakash, CA Pradnya) and coaches you. Yellow Belt: Sensei no longer shows first. You try, he asks questions.
- **Checks:** press "Check my site" in the chat. Sensei says what it wants to see: an export, a pasted report or a screenshot. Never send a password or an API key.
- **Story dates:** November and December 2026. Use the story dates on every document, not today's date. The site fills in today by itself, so watch these places:
  - Bills, receipts, payments, stock entries: change the date. On most of them you first tick "Edit Posting Date and Time".
  - Item prices: set "Valid From" to 1 Apr 2026, also as a column in an import file. Skip it, and your story bills come up with a rate of 0. The site lets you save them.
  - Reports: set the date yourself. In the dues reports, keep "Age as on" on Report Date.
  - Stock typed in the wrong order: the site corrects the value in a job every hour. Wait for it before you compare.
- **Time:** about 10 hours, in 4 or 5 sittings.

## What is new here
You move a running business. The old books don't stop at a clean year end. They stop on the night of Mon 30 November, with 8 months of sales, unpaid bills and stock inside. On Tuesday morning they bill in ERPNext, and every rupee must be where it was.

You do the move by hand this once: Data Import, opening invoices, opening stock, one journal. There is also a free Tally Migrator app by Frappe that does much of this from a Tally export. Use it with real clients when it fits. First learn what it has to get right.

## The handoff from sales
- **Client:** Bhavyam Electricals Distributors, Wadi, Nagpur. A family firm (proprietor: Nitin Bhagat). 15 people. Wires, switches, MCBs, lights and fans, sold to dealers in Vidarbha and nearby.
- **Now on:** TallyPrime since 2021, plus Excel for dealer dues.
- **Sold:** one Frappe Cloud site with ERPNext and India Compliance. No per-user fees.
- **In scope:** masters, opening balances, buying, selling, stock, GST invoices, payments, dealer dues.
- **Out of scope:** payroll, website, any custom code.
- **Promised date:** first bill in ERPNext on Tuesday 1 December 2026.

## Client brief
Nitin started with one shutter in 2009. Now three salesmen drive around Vidarbha, and the phone does not stop. His son Aditya came back from Pune and wants to see stock and dues on his phone. Sushma has kept the books for 14 years. She is fast in Tally and does not hide that she likes it.

In their words:
- Nitin: "In 2022 we tried one software. Three weeks. Dealers were shouting. I came back to Tally. This is the last time I try."
- Aditya: "Papa calls the godown ten times a day to ask what is there. That is our software."
- Sushma: "Tally never made a mistake. People made mistakes."

## People you will meet

| Person | Role | What they care about |
|---|---|---|
| Nitin Bhagat | Owner | Dealers' balances must be right. No repeat of 2022 |
| Aditya Bhagat | Son, runs operations. Project Champion | Live stock, dues by dealer, less calling |
| Sushma Nagdeve | Accounts, 14 years | Not losing her history, not being blamed |
| Prakash Meshram | Godown in-charge | Fewer calls, clear lists |
| CA Pradnya Kale | External accountant | One clean set of books in March, GST on time |

## Story calendar

| Date (2026) | What happens |
|---|---|
| Wed 18 Nov | Kickoff call (M0) |
| Thu 19 to Thu 26 Nov | You set up the site and bring the masters (M1 to M3) |
| Fri 27 and Sat 28 Nov | Trial run (M4) |
| Mon 30 Nov, night | Last entry in Tally. Cutover (M5) |
| Tue 1 to Sat 5 Dec | Week 1 in ERPNext (M6) |
| Sat 5 Dec | Training and sign-off (M7) |
| Mon 7 to Thu 17 Dec | Hypercare (M8) |

The files below are the final export from the night of 30 November. You may use them from the first day: the parties and items are the same.

## What the client sent you
Download these from the case page in the Dojo app, or from the course repo. Text copies are in the project files.
1. `Tally - List of Ledgers.xlsx` (text copy `imp-07-tally-ledgers.csv`)
2. `Tally - Bills Receivable.xlsx` (text copy `imp-07-tally-bills-receivable.csv`)
3. `Tally - Bills Payable.xlsx` (text copy `imp-07-tally-bills-payable.csv`)
4. `Tally - Trial Balance.xlsx` (text copy `imp-07-tally-trial-balance.csv`)
5. `Tally - Stock Summary.xlsx`, two sheets (text copies `imp-07-tally-stock-summary.csv` and `imp-07-tally-stock-items.csv`)

They are not clean. Find the problems, write them in a cleaning log, and ask the client when you need an answer. Never change a number without asking whose number it is.

**Reconcile against:** Tally's own Trial Balance, the Bills Receivable total, the Bills Payable total and the Stock Summary total. Where ERPNext differs from Tally, you explain the difference to the rupee.

## Milestones

| # | Milestone | You are done when |
|---|---|---|
| M0 | Kickoff call and requirements | One-page note with three baskets and a cutover plan, Aditya said OK |
| M1 | Site, wizard and account map | Company set up, and every Tally ledger has a home in ERPNext |
| M2 | Users and roles | Right logins, right limits |
| M3 | Masters | Customers, suppliers, addresses and items imported and clean |
| M4 | Trial run | Three opening bills, one stock item and one journal tried with test numbers, checked and cancelled |
| M5 | Cutover | Books as on the night of 30 Nov match Tally, and every difference is explained |
| M6 | Go-live week 1 | Every message from the client is in ERPNext, stock and books match |
| M7 | Training and sign-off | Sushma and Prakash can do their part without you |
| M8 | Hypercare | All support requests handled |
| M9 | Retrospective | Scored, with your checklist improved |

Checkpoints: the coach checks your site after M3, M5, M6 and M8.

## Kickoff call: questions worth asking
Don't read these out like a form.
- **The last time:** what went wrong in 2022?
- **Cutover:** up to which night do we trust Tally? What is still not entered?
- **Dues:** who owes what, bill by bill? Who paid without saying for which bill?
- **GST:** who files, from which data, and for which month?
- **Stock:** when did you last count? Does Tally ever show minus?
- **Year:** does the CA want this year's profit and loss in one place?
- **Control:** who may sell on credit, and how much? What should salesmen not see?
- **Reports:** what does Sushma make by hand every week?
- **History:** what do you look up in old years, and how often?

## Scoring (100 points)
Discovery 15. Requirements and scoping 15. Configuration correctness 25. Data and reconciliation 20. Client communication and curveballs 15. Documentation and handover 10.

A critical failure caps the score at 60: an unbalanced Trial Balance, Temporary Opening not zero, or the wrong GST type on an invoice.

## Retrospective (M9)
1. Your score, by area.
2. Time to first value: site created to first submitted document, in hours of your work.
3. Three things you did well. Three to do differently.
4. Add 3 lines to your onboarding checklist: one about cutover, one about bill-wise dues, one about stock in Tally.
5. Teach back: explain to a new hire why the Trial Balance in ERPNext has a different total from Tally, and why that is fine.
