# IMP-49 Setuvahan Consulting Engineers: client pack

Dojo, Black Belt (Real World), stretch case. A payroll that has worked for nine years moves to Frappe HR in the middle of the tax year. Sixty engineers will compare their slip with last month's slip. To the rupee.
Everything here is fictional practice data: the company, people, salaries, account numbers and papers.

You read this file. Don't open `imp-49-setuvahan-coach-notes.md`: it holds the hidden facts, curveballs and answers.

## How this case works
- **Your site:** a fresh Frappe Cloud site for this client with **ERPNext, Frappe HR and India Compliance**.
- **Your coach:** Sensei plays the client (Anagha, Mr Kelkar, the managing director, the vendor's clerk) and some engineers. Black Belt: client only, no hints, and incidents that nobody announces. Review at the end.
- **Checks:** press "Check my site" in the chat. Sensei says what it wants to see: an export, a pasted report or a screenshot. Never send a password or an API key.
- **Tax is law, not opinion.** You explain, you show numbers, you don't advise. Where you're not sure, write VERIFY and ask the client's tax consultant.
- **Story dates:** November 2026 to January 2027. Use the story dates on every document.
- **Time:** about 12 hours, in 5 sittings.

## What is new here
- **You start in month seven.** The tax year began in April. What was paid and taxed until now, somebody else has counted.
- **Two months beside the old vendor.** Same people, same days, two machines. When they differ, one of them is wrong, or both are right. You find out which.
- **Two tax regimes** in one office, rent receipts, savings, a home loan.
- **What was paid is the truth.** Also if it was wrong.
- **A last day:** slip, gratuity, leave days, one statement.

## The handoff from sales
- **Client:** Setuvahan Consulting Engineers Pvt Ltd. They design bridges. Offices in Pune, Bengaluru and Hyderabad. 60 people on the payroll.
- **Now on:** Vetanika Payroll Services. They send a register by mail, and slips as pictures. The books are in Tally.
- **Sold:** Frappe HR with payroll. No per-employee fees.
- **In scope:** people, pay structure, professional tax for three states, provident fund, income tax in both regimes, October and November beside the vendor, December for real, slips on the phone, the salary entry for the books, one full and final settlement.
- **Out of scope:** attendance machines, leave in daily use, the returns to the tax and PF offices, the books in Tally, any custom code.
- **Promised date:** December's salaries come from Frappe HR on Thursday 31 December. The vendor's contract ends that day.

## Client brief
Bridges are calculated twice, by two people who don't talk to each other. Only if both numbers agree, the drawing goes out. The managing director wants the same for the salaries. "Two months, two machines. Then I sign." The vendor's clerk has never made a mistake, he says. In nine years nobody has checked.

In their words:
- Shirish Kelkar, finance: "I don't care which software. On the 31st sixty people get their money, and nobody calls me."
- Anagha, HR: "In April I read something about rent and tax. I asked the vendor. He said: 'Not in our software, madam.'"
- An engineer: "My net salary is a number I know better than my wife's birthday."

## People you will meet

| Person | Role | What they care about |
|---|---|---|
| Jayant Rajadhyaksha | Managing Director, signs | Two numbers that agree |
| Shirish Kelkar | Head of finance | No phone calls on the 31st |
| Anagha Phadnis | HR, Project Champion | Slips that people understand |
| Prakash Dalal | Clerk at Vetanika, the vendor | The end of a contract |
| Sixty engineers | | One number |

## Story calendar

| Date | What happens |
|---|---|
| Thu 26 Nov 2026 | Kickoff call (M0) |
| Fri 27 Nov to Wed 2 Dec | People, pay structure, taxes (M1, M2) |
| Thu 3 and Fri 4 Dec | October, beside the vendor (M3) |
| Mon 7 and Tue 8 Dec | November, beside the vendor (M4) |
| Wed 9 Dec | Go or no go (M5) |
| Tue 15 Dec | A last day (M6) |
| Mon 28 Dec | December, for real (M7). Money on Thu 31 Dec |
| Mon 4 to Fri 8 Jan 2027 | Hypercare (M8) |

## What the client sent you
Download these from the case page in the Dojo app, or from the course repo. The Excel files also have text copies (`imp-49-….csv`).
1. `Staff list.xlsx`: 60 people with office, salary and bank account. From Anagha, September.
2. `Vendor registers.xlsx`: April to September in one line for each person, October and November with every column.
3. `imp-49-old-regime-papers.csv`: 14 people told HR in April that they want the old tax regime. Rent, savings, insurance, home loans.
4. `imp-49-days-without-pay.csv`: October and November.
5. `imp-49-december.csv`: comes on Friday 11 December. Open it for M6 and M7.

**How they pay:** Basic is half of the gross. House rent allowance is a quarter, special allowance is a quarter. A day without pay costs the gross by the days of the month. Provident fund: 12% of Basic, on 25,000 at most. No ESI, everybody earns more. New tax regime, if somebody said nothing.

**Reconcile against:** the vendor's register, person by person, column by column.

## Milestones

| # | Milestone | You are done when |
|---|---|---|
| M0 | Kickoff call and requirements | One page: how pay is made up, who gets what when somebody joins or leaves, what "equal" means, three baskets |
| M1 | People and pay structure | 60 people. One structure that works for three states, women and men, and for February |
| M2 | Taxes | Two regimes. Papers of 14 people. Everybody starts with what was earned and taxed until September |
| M3 | October | 60 slips beside the register. Each difference has a name, a reason and an owner |
| M4 | November | The same. The list of differences is shorter, and you can explain what is left |
| M5 | Go or no go | One page for the managing director. The trial months are off the site. The site knows what was really paid until November |
| M6 | A last day | Slip, gratuity, leave days, one statement. Paid in time |
| M7 | December | Slips, bank list, the entry for the books. Raises, new people, days without pay. Everybody has a slip on the phone |
| M8 | Hypercare | Questions about slips. Corrections without breaking a submitted slip |
| M9 | Retrospective | Scored, checklist improved |

Checkpoints: the coach checks your site after M2, M3, M5, M7 and M8.

## Kickoff call: questions worth asking
- **One slip:** take a real one. Explain each line to me.
- **Changes:** who had a raise this year? How did the vendor hear about it?
- **The pay rules:** who wrote them, and when did somebody last check them against the law?
- **Joined in the year:** what did they earn before, and who asked?
- **Tax:** who chose which regime, when, and where is it written? What do they pay for rent? Who checks the papers?
- **Differences:** what may differ, and by how much? Who decides if we and the vendor don't agree?
- **The vendor:** when does his contract end? What do we still need from him?
- **Secrets:** who may see whose salary?
- **Leaving:** how fast must the money be there?

## Scoring (100 points)
Discovery 15. Requirements and scoping 15. Configuration correctness 25. Data and reconciliation 20. Client communication and curveballs 15. Documentation and handover 10.

Critical failure (caps the score at 60): people get a wrong salary on 31 December because of a mistake you could have seen, you change a right number to make it equal to a wrong one, or somebody sees another person's salary.

## Retrospective (M9)
1. Your score, by area.
2. Time to first value: site created to the first slip that agreed with the register.
3. Three things you did well. Three to do differently.
4. Add 3 lines to your onboarding checklist: one about the middle of the year, one about running two systems, one about law that has changed.
5. Teach back: explain to Mr Kelkar, in three sentences, why your numbers were different and still right.
