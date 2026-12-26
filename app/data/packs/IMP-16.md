# IMP-16 Prabal Security Services: client pack

Dojo, Green Belt (Compliance and Operations), core case. Payroll for 450 guards in two states, started in the middle of the tax year.
Everything here is fictional practice data: the company, people, tax numbers, phone numbers and amounts.

You read this file. Don't open `imp-16-prabal-coach-notes.md`: it holds the hidden facts, curveballs and answers.

## How this case works
- **Your site:** a fresh site on Frappe Cloud for this client only (ERPNext + Frappe HR + India Compliance). You do all the work on the site yourself.
- **Your coach:** Sensei plays the client (the Colonel, Sneha, Ramesh sir, Basavaraj, and guards on the phone). Green Belt: hints only, and only when you ask. Every hint is written down.
- **Checks:** press "Check my site" in the chat. Sensei says what it wants to see: an export, a pasted report or a screenshot. Never send a password or an API key.
- **Story dates:** November and December 2026. Use the story dates on every document, not today's date. The site fills in today by itself, so watch these places:
  - Bills, receipts, payments, stock entries: change the date. On most of them you first tick "Edit Posting Date and Time".
  - Reports: set the date yourself. In the dues reports, keep "Age as on" on Report Date.
- **Time:** about 12 hours, in 4 or 5 sittings.

## What is new here
Payroll is the one job where everybody checks your work, on the same morning, on their phone. Here you will meet:
- **Two states:** professional tax is a state law. One company, two answers.
- **A start in December of a tax year that began in April:** the site must know what was paid before it came.
- **450 people:** nothing is typed one by one. An import file with one wrong column is 450 mistakes.
- **A list you don't trust yet:** every name on it takes money home.
- **An app that could do a part of it:** Frappe's free India Payroll cuts PF, ESI and professional tax without a formula. Here you write the rules yourself. At the end you tell the Colonel if he should use the app from January, yes or no, with reasons.

## The handoff from sales
- **Client:** Prabal Security Services, Karvenagar, Pune. Since 2009. Guards for factories, housing societies, a hospital, a mall. Head office in Pune, branch in Belagavi.
- **Now on:** one large Excel that the labour consultant fills in. Muster rolls come on paper and WhatsApp.
- **Sold:** one Frappe Cloud site with Frappe HR. No per-user fees: every guard can have a login.
- **In scope:** staff master, attendance by exception, salary, PF, ESI and professional tax on the slip, income tax for the two people who pay it, slips on the phone, lists for the bank and the consultant.
- **Out of scope:** billing to clients, books (they stay in Tally till April), the PF and ESI portals, biometric machines, any custom code.
- **Promised date:** November's salary comes from Frappe HR. Money in the bank on Monday 7 December 2026.

## Client brief
A guard earns about 17,000 a month. If the salary is one day late, his son's school fee is late. If it is 200 less, he calls the Colonel, not HR. Sneha closes payroll in six nights each month. The consultant's Excel gives one number for each guard and nobody can explain it. Last year Belagavi's people said that Pune takes a tax that does not exist in Karnataka. Nobody checked.

In their words:
- The Colonel: "A guard who doubts his salary doesn't guard my gate."
- Sneha: "Everybody asks me why. I can only say: the Excel says so."
- Ramesh sir: "I pay one amount to the bank and four to the government. All five must match."

## People you will meet

| Person | Role | What they care about |
|---|---|---|
| Col. Hemant Rajwade (retd) | Owner, decides | His word to the guards |
| Sneha Ghatage | HR Manager, Project Champion | Going home at 7 in the first week of the month |
| Ramesh Iyengar | Finance Head | Five totals that match |
| Basavaraj Hiremath | Field officer, Belagavi | His people treated like Pune's |
| Sunil Tapkire | Field officer, Pune | "My sites are fine" |

## Story calendar

| Date (2026) | What happens |
|---|---|
| Mon 9 Nov | Kickoff call (M0) |
| Tue 10 to Sat 28 Nov | Site, people, salary rules, October as a trial (M1 to M4) |
| Mon 30 Nov | Year to date, last checks (M5) |
| Tue 1 to Sat 5 Dec | November's muster and payroll (M6) |
| Sat 5 Dec | Training and sign-off (M7). Bank file goes out |
| Mon 7 to Fri 11 Dec | Salary day and hypercare (M8) |

## What the client sent you
Download these from the case page in the Dojo app, or from the course repo. Each sheet also has a text copy (`imp-16-….csv`).
1. `Staff master and October register.xlsx`: tab "Staff" as on 31 October, tab "October" as paid, tab "Income tax" for April to October.
2. `November muster.xlsx`: absent days, extra duties, who joined and who left. It comes on Tuesday 1 December. Don't open it before.

They are not clean. Find the problems, write them in a cleaning log, and ask the client when you need an answer. Never change a number without asking whose number it is. In this case, look hard at who is on the list.

**Reconcile against:** the total row of October's register. Run October on your site as a trial, compare every column, and explain each difference by rule and by number of people.

## Milestones

| # | Milestone | You are done when |
|---|---|---|
| M0 | Kickoff call and requirements | Pay rules on one page, for both states, signed by Sneha |
| M1 | Site and payroll settings | Two branches, working days as the client counts them, attendance by exception |
| M2 | Users and roles | A guard sees his own slip. Field officers see no salary |
| M3 | People | Everybody who really works there, once. Nobody else |
| M4 | Salary rules and October trial | The trial matches the register, and each difference has a reason |
| M5 | Year to date | The two people with income tax have the right opening figures |
| M6 | November payroll | Muster in, payroll run, five totals agreed with Ramesh sir before the bank file |
| M7 | Training and sign-off | Sneha runs a month alone, and explains one slip to a guard |
| M8 | Hypercare | All support requests handled |
| M9 | Retrospective | Scored, with your checklist improved |

Checkpoints: the coach checks your site after M3, M4, M6 and M8.

## Kickoff call: questions worth asking
Don't read these out like a form.
- **A guard's month:** how many days is a month? Is the weekly off paid? What is a double duty worth?
- **Who is on the list:** who adds a guard? Who sees him before the first salary?
- **The states:** what is cut in Pune, what in Belagavi? Who told you?
- **The limits:** PF, ESI: on which part of the pay, up to what limit? When did the consultant change the Excel last?
- **Income tax:** who pays it? How much has been cut since April?
- **The muster:** who writes it, who checks it, when does it arrive?
- **Cash:** does any money go to guards outside the register?
- **Privacy:** who has this Excel today? On whose phone?

## Scoring (100 points)
Discovery 15. Requirements and scoping 15. Configuration correctness 25. Data and reconciliation 20. Client communication and curveballs 15. Documentation and handover 10.

A critical failure caps the score at 60: a salary for somebody who does not work there, payroll submitted without agreed totals, or salaries visible to people who should not see them.

## Retrospective (M9)
1. Your score, by area.
2. Time to first value: site created to the first correct trial slip, in hours of your work.
3. Three things you did well. Three to do differently.
4. Add 3 lines to your onboarding checklist: one about checking people, one about state rules, one about salary day.
5. Teach back: take one slip that changed since October, and explain it to that guard in three sentences.
