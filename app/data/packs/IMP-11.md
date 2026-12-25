# IMP-11 Saptak Digital Agency: client pack

Dojo, Yellow Belt (Small Migrations), core case. A service firm: no stock, but hours, dollars and monthly fees.
Everything here is fictional practice data: the company, people, GSTINs and amounts. The exchange rates are made up. The Zoho file layout is a guess: a real export has more columns.

You read this file. Don't open `imp-11-saptak-coach-notes.md`: it holds the hidden facts, curveballs and answers.

## How this case works
- **Your site:** a fresh ERPNext site on Frappe Cloud for this client only (ERPNext + India Compliance). You do all the work on the site yourself.
- **Your coach:** Sensei plays the client (Rucha, Neeraj, Devika, CA Sagar) and coaches you. Yellow Belt: no showing first.
- **Checks:** press "Check my site" in the chat. Sensei says what it wants to see: an export, a pasted report or a screenshot. Never send a password or an API key.
- **Story dates:** November and December 2026. Use the story dates on every document, not today's date. The site fills in today by itself, so watch these places:
  - Bills, receipts, payments, stock entries: change the date. On most of them you first tick "Edit Posting Date and Time".
  - Item prices: set "Valid From" to 1 Apr 2026, also as a column in an import file. Skip it, and your story bills come up with a rate of 0. The site lets you save them.
  - Reports: set the date yourself. In the dues reports, keep "Age as on" on Report Date.
- **Time:** about 10 hours, in 4 sittings.

## What is new here
They sell time. So the question is not "what is on the shelf?" but "which client makes us money?" You set up projects, timesheets and a fee that bills itself every month. Two clients pay in dollars.

## The handoff from sales
- **Client:** Saptak Digital Agency LLP, Baner, Pune. Two partners, 9 people. Websites, films, social media. GST registered.
- **Now on:** Zoho Books since 2019. Hours in a Google Sheet, sometimes.
- **Sold:** one Frappe Cloud site with ERPNext and India Compliance. No per-user fees.
- **In scope:** clients, projects, timesheets, invoices in rupees and dollars, monthly fees, vendor bills, GST and TDS.
- **Out of scope:** payroll, a client portal, any custom code.
- **Promised date:** first invoice from ERPNext on Tuesday 1 December 2026.

## Client brief
Rucha runs the creative side, Neeraj runs the money. They grow, they are busy, and in March there is less left than they thought. Devika, the project manager, says the team works too many hours for some clients. Rucha says it is worth it. Nobody has a number.

In their words:
- Neeraj: "We bill 6 lakhs a month. Where does it go?"
- Rucha: "Please, no software that makes designers fill forms all day."
- Devika: "I know which client eats our time. I can't prove it."

## People you will meet

| Person | Role | What they care about |
|---|---|---|
| Rucha Phadke | Partner, creative | Happy team, happy clients, clean-looking invoices |
| Neeraj Kamat | Partner, money. Project Champion | Profit by client, dues, dollars at the right value |
| Devika Rane | Project manager | Hours that are true |
| CA Sagar Bhide | External accountant | Exports without GST done right, TDS that matches |

## Story calendar

| Date (2026) | What happens |
|---|---|
| Thu 19 Nov | Kickoff call (M0) |
| Fri 20 to Sat 28 Nov | You set up the site and bring the masters (M1 to M4) |
| Mon 30 Nov, night | Cutover (M5) |
| Tue 1 to Sat 5 Dec | Week 1 (M6) |
| Sat 5 Dec | Training and sign-off (M7) |
| Mon 7 to Thu 17 Dec | Hypercare (M8) |

The files are the final export of 30 November. You may use them from the first day.

## What the client sent you
Download these from the case page in the Dojo app, or from the course repo. Text copies with the same names are in the project files.
1. `Zoho - Contacts.csv`
2. `Zoho - Items.csv`
3. `Zoho - Invoices.csv`
4. `Zoho - Trial Balance and lists 30 Nov.csv`: balances, open vendor bills, retainers, recurring invoices
5. `Projects and team - Devika.csv`

They are not clean. Find the problems, write them in a cleaning log, and ask the client when you need an answer.

**Reconcile against:** Neeraj's Zoho dashboard says "Total receivables Rs 6,50,800". Add up the Balance column in the invoice file. You get another number. Explain why, line by line. Then match the trial balance.

**Exchange rates in this story (made up):** 10 Nov 89.00, 24 Nov 89.50, 4 Dec 90.20, 5 Dec 90.00, 10 Dec 90.10.

## Milestones

| # | Milestone | You are done when |
|---|---|---|
| M0 | Kickoff call and requirements | One-page note with three baskets, Neeraj said OK |
| M1 | Site, wizard and account map | Company set up, dollars switched on, every Zoho account has a home |
| M2 | Users, team and rates | Right logins, and a cost and a price for an hour |
| M3 | Masters | Clients, services with SAC and GST, vendors, five projects |
| M4 | Dry run | One hour logged, billed and removed. One dollar invoice printed |
| M5 | Cutover | Books as on 30 Nov match Zoho, in rupees and dollars |
| M6 | Go-live week 1 | Every message from the client is in ERPNext, books match |
| M7 | Training and sign-off | Devika and Neeraj can do their part without you |
| M8 | Hypercare | All support requests handled |
| M9 | Retrospective | Scored, with your checklist improved |

Checkpoints: the coach checks your site after M3, M5, M6 and M8.

## Kickoff call: questions worth asking
Don't read these out like a form.
- **What you sell:** fixed price, by the hour, or every month? Which client is which?
- **The word "retainer":** what do you mean by it? What does Zoho mean by it?
- **Hours:** who writes them down? When? What does an hour cost you?
- **Dollars:** who pays in dollars? What does the bank keep?
- **GST:** what do you put on a foreign invoice? Do you have the paper for it?
- **TDS:** who cuts tax when they pay you? Whose tax do you cut?
- **Zoho:** what does it do that nobody thinks about?
- **Old clients:** anyone inactive who still owes you?
- **The number:** what would you look at every Monday?

## Scoring (100 points)
Discovery 15. Requirements and scoping 15. Configuration correctness 25. Data and reconciliation 20. Client communication and curveballs 15. Documentation and handover 10.

A critical failure caps the score at 60: an unbalanced Trial Balance, Temporary Opening not zero, or the wrong GST on an invoice.

## Retrospective (M9)
1. Your score, by area.
2. Time to first value: site created to first submitted document, in hours of your work.
3. Three things you did well. Three to do differently.
4. Add 3 lines to your onboarding checklist: one about leaving another cloud software, one about foreign currency, one about hours.
5. Teach back: explain to a new hire what happens when a dollar bill is paid at another rate, and where every rupee of the difference goes.
