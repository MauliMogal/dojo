# IMP-13 Prakashpath Education Trust: client pack

Dojo, Yellow Belt (New Apps, Small Migrations), stretch case. An NGO: many donors, few projects, and money that must never mix.
Everything here is fictional practice data: the company, people, tax numbers, phone numbers and amounts.

You read this file. Don't open `imp-13-prakashpath-coach-notes.md`: it holds the hidden facts, curveballs and answers.

## How this case works
- **Your site:** a fresh ERPNext site on Frappe Cloud for this client only (ERPNext + India Compliance). You do all the work on the site yourself.
- **Your coach:** Sensei plays the client (Shalini, Vrunda, Faisal, CA Girish). Yellow Belt: Sensei does not show first. You try, he asks questions.
- **Checks:** press "Check my site" in the chat. Sensei says what it wants to see: an export, a pasted report or a screenshot. Never send a password or an API key.
- **Story dates:** November and December 2026. Use the story dates on every document, not today's date. The site fills in today by itself, so watch these places:
  - Bills, receipts, payments, stock entries: change the date. On most of them you first tick "Edit Posting Date and Time".
  - Reports: set the date yourself. In the dues reports, keep "Age as on" on Report Date.
- **Time:** about 8 hours, in 3 or 4 sittings.

## What is new here
A shop asks: did we make profit? A trust asks: **whose money is this, and what may we spend it on?** Every rupee belongs to a project. Some rupees come from abroad and live under their own law. You will use cost centres on every line, and three bank balances that must agree with four projects.

## The handoff from sales
- **Client:** Prakashpath Education Trust, Sadashiv Peth, Pune. A public trust since 2011. 14 people, 60 volunteers. Not registered for GST.
- **Now on:** Excel for donors, a cash book in a second Excel, receipts typed in Word.
- **Sold:** one Frappe Cloud site with ERPNext. No per-user fees, so volunteers can have logins.
- **In scope:** donors, receipts, bank and cash, spending by project, reports for donors and the auditor.
- **Out of scope:** the website's payment page, student records, payroll, any custom code.
- **Promised date:** first receipt from ERPNext on Tuesday 1 December 2026.

## Client brief
The trust runs three things. A night school for working teenagers. A science van that visits village schools. Scholarships for girls after class 10. Shalini started it after she retired from a bank. Vrunda, a volunteer, keeps the accounts on two evenings a week. In March the auditor asks for four sheets that nobody has.

In their words:
- Shalini: "Donors ask one question: where did my money go? I want to answer in one minute."
- Vrunda: "I type one receipt in Word and then again in Excel. Then I find I typed it twice."
- Faisal: "The van needs diesel at 6 in the morning. Not a form."

## People you will meet

| Person | Role | What they care about |
|---|---|---|
| Shalini Gokhale | Managing trustee | Trust. No donor ever gets a wrong answer |
| Vrunda Patwardhan | Volunteer accountant, Project Champion | Typing things once |
| Faisal Inamdar | Runs the van and the night school | Cash for diesel, no paperwork at dawn |
| CA Girish Limaye | Auditor's office | 80G list, foreign money apart, one trial balance |

## Story calendar

| Date (2026) | What happens |
|---|---|
| Wed 18 Nov | Kickoff call (M0) |
| Thu 19 to Sat 28 Nov | Site, funds, projects, donors (M1 to M4) |
| Mon 30 Nov, night | Opening balances (M5) |
| Tue 1 to Sat 5 Dec | Week 1 (M6) |
| Sat 5 Dec | Training and sign-off (M7) |
| Mon 7 to Fri 11 Dec | Hypercare (M8) |

## What the client sent you
Download these from the case page in the Dojo app, or from the course repo.
1. `Donor register 2026-27.xlsx`: gifts from individuals, April to November (text copy `imp-13-donor-register.csv`).
2. `Balances and projects 30 Nov.xlsx`: balances, and income and spending by project (text copy `imp-13-balances-and-projects.csv`).

They are not clean. Find the problems, write them in a cleaning log, and ask the client when you need an answer. Never change a number without asking whose number it is.

**Reconcile against:** the total at the bottom of the donor register, the two donation lines in the project sheet, and the FCRA bank account against what is left of the science van's grant.

## Milestones

| # | Milestone | You are done when |
|---|---|---|
| M0 | Kickoff call and requirements | One-page note with three baskets, Shalini said OK |
| M1 | Site and wizard | Trust set up, accounts for funds, donations and grants |
| M2 | Users and roles | Volunteers can enter, not delete. Nobody shares a login |
| M3 | Projects and donors | One cost centre for each project, donors clean, with PAN where it exists |
| M4 | Receipt | A receipt that prints right for a donor, tried once and cancelled |
| M5 | Opening | Books by project as on 30 Nov, and the foreign money explained |
| M6 | Week 1 | Every message is in ERPNext, every line has a project |
| M7 | Training and sign-off | Vrunda issues a receipt, Faisal hands in his bills |
| M8 | Hypercare | All support requests handled |
| M9 | Retrospective | Scored, with your checklist improved |

Checkpoints: the coach checks your site after M3, M5, M6 and M8.

## Kickoff call: questions worth asking
Don't read these out like a form.
- **The money:** how many kinds of money do you get? What may each kind be used for?
- **Foreign money:** does any come from abroad? Into which account?
- **Receipts:** who gets which receipt? What does the tax office want to see?
- **Projects:** who decides that a bill belongs to a project? What about rent for all?
- **Reports:** what does each big donor ask for, and when?
- **Cash:** who carries cash, and how does it come back?
- **Gifts that are not money:** laptops, books, time?
- **Last March:** what was the worst question of the auditor?

## Scoring (100 points)
Discovery 15. Requirements and scoping 15. Configuration correctness 25. Data and reconciliation 20. Client communication and curveballs 15. Documentation and handover 10.

A critical failure caps the score at 60: an unbalanced Trial Balance, Temporary Opening not zero, or foreign money and Indian money mixed in one bank account in your entries.

## Retrospective (M9)
1. Your score, by area.
2. Time to first value: site created to first receipt printed, in hours of your work.
3. Three things you did well. Three to do differently.
4. Add 3 lines to your onboarding checklist: one about funds, one about receipts, one about volunteers.
5. Teach back: explain to a new volunteer why a trust with 13 lakhs left over may still have no money to pay the electricity bill.
