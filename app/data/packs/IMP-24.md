# IMP-24 Trivikram Group: client pack

Dojo, Brown Belt (Manufacturing and Complex), core case. Three companies, three Tally files, one family, and balances between them that don't agree.
Everything here is fictional practice data: the company, people, tax numbers, phone numbers and amounts.

You read this file. Don't open `imp-24-trivikram-coach-notes.md`: it holds the hidden facts, curveballs and answers.

## How this case works
- **Your site:** a fresh ERPNext site on Frappe Cloud for this client only (ERPNext + India Compliance). You do all the work on the site yourself.
- **Your coach:** Sensei plays the client (Barve saheb, Anant, Ketaki, and three accountants). Brown Belt: while you work, Sensei is only the client. You get his review after each milestone.
- **Checks:** press "Check my site" in the chat. Sensei says what it wants to see: an export, a pasted report or a screenshot. Never send a password or an API key.
- **Story dates:** November and December 2026. Use the story dates on every document, not today's date. The site fills in today by itself, so watch these places:
  - Bills, receipts, payments, stock entries: change the date. On most of them you first tick "Edit Posting Date and Time".
  - Item prices: set "Valid From" to 1 Apr 2026, also as a column in an import file. Skip it, and your story bills come up with a rate of 0. The site lets you save them.
  - Reports: set the date yourself. In the dues reports, keep "Age as on" on Report Date.
  - Stock typed in the wrong order: the site corrects the value in a job every hour. Wait for it before you compare.
- **Time:** about 18 hours, in 6 or 7 sittings.

## What is new here
- **Three companies on one site.** Each has its own books, GSTIN, bank and stock. They share items, customers and people.
- **They trade with each other.** What one sells, the other buys. The two books must say the same. Today they don't.
- **One view for the family:** what did the group earn, after you take out what they only sold to themselves?
- **The order of work matters.** What you set in the parent company flows down. What you forget there, you type three times.

## The handoff from sales
- **Client:** Trivikram Group, Ambad MIDC, Nashik. A family business since 1994. Three companies:
  - Trivikram Ventures Private Limited (Nashik): owns the land, the shed and the shares of the other two. Lends money to Valves.
  - Trivikram Valves Private Limited (Nashik): makes and sells valves.
  - Trivikram Flow Systems Private Limited (Vadodara): sells pumps and valves in Gujarat and Madhya Pradesh.
- **Now on:** three Tally files, kept by three accountants. A group sheet in Excel, once a year, by the CA.
- **Sold:** one Frappe Cloud site for all three companies, ERPNext and India Compliance. No per-user fees, no fee for each company.
- **In scope:** three companies, shared masters, bills between companies, stock in two cities, one consolidated profit and loss.
- **Out of scope:** production planning in Valves (next phase), payroll, a fourth company in Dubai "that may come", any custom code.
- **Promised date:** all three companies bill from ERPNext on Tuesday 1 December 2026.

## Client brief
Shrikrishna Barve, 71, started with valves. His nephew Anant runs Valves, his daughter Ketaki runs Flow Systems. They love each other and fight about one number: how much does Flow Systems owe Valves? Anant has one answer, Ketaki another. The three accountants have not been in one room since 2022. In March the bank wants to see the group as one. Last year that took the CA five weeks.

In their words:
- Barve saheb: "Three children, one house. I want to see the house."
- Anant: "Ketaki owes me six lakhs."
- Ketaki: "Anant sends valves that I return, and bills that I have not seen."

## People you will meet

| Person | Role | What they care about |
|---|---|---|
| Shrikrishna Barve | Chairman, decides | One picture, and peace at dinner |
| Anant Barve | Director, Valves | His money from Flow Systems |
| Ketaki Barve | Director, Flow Systems | Being asked before she is billed |
| Swapnali Jagtap | Accountant, Valves. Project Champion | Doing it right once |
| Hiral Shah, Pote kaka | Accountants, Flow Systems and Ventures | Not losing their job to one site |
| CA Milind Phadnis | Auditor of all three | A consolidation he can sign |

## Story calendar

| Date (2026) | What happens |
|---|---|
| Mon 2 Nov | Kickoff call (M0) |
| Tue 3 to Sat 28 Nov | Site, three companies, masters, balances between companies (M1 to M4) |
| Mon 30 Nov, night | Opening for all three (M5) |
| Tue 1 to Sat 5 Dec | Week 1 (M6) |
| Sat 5 Dec | Training, the group's first picture, sign-off (M7) |
| Mon 7 to Fri 11 Dec | Hypercare (M8) |

## What the client sent you
Download these from the case page in the Dojo app, or from the course repo. Each sheet also has a text copy (`imp-24-….csv`).
1. `Tally - Ventures.xlsx`, `Tally - Valves.xlsx`, `Tally - Flow Systems.xlsx`: trial balances, and the stock count for the two that have stock. Each accountant has his own names for the same ledger.
2. `Bills parties prices.xlsx`: open bills of all three books, parties with GSTIN, prices between the companies.

They are not clean. Find the problems, write them in a cleaning log, and ask the client when you need an answer. Never change a number without asking whose number it is.

**Reconcile against:** each Tally trial balance, and then each pair of companies against each other: bills, loan, interest, rent. Do the second part **before** the opening.

## Milestones

| # | Milestone | You are done when |
|---|---|---|
| M0 | Kickoff call and requirements | One page: who owns whom, who sells to whom, who lends to whom |
| M1 | Site and companies | Ventures as parent, two children, one chart of accounts for all |
| M2 | Users and roles | Hiral sees Flow Systems only. Barve saheb sees all |
| M3 | Masters | Items once, with GST in three companies. Internal customers and suppliers |
| M4 | Balances between companies | Every difference has a reason, an owner and a correction in the right book |
| M5 | Opening | Three trial balances, and each pair agrees |
| M6 | Week 1 | Bills in three companies, one bill that becomes two with one button |
| M7 | Training and sign-off | The group's profit on one page, with the sales to each other taken out |
| M8 | Hypercare | All support requests handled |
| M9 | Retrospective | Scored, with your checklist improved |

Checkpoints: the coach checks your site after M3, M4, M5, M6 and M8. In Brown Belt you get his review after each milestone, not during the work.

## Kickoff call: questions worth asking
Don't read these out like a form.
- **The family tree:** which company owns what? Who signs where?
- **Between you:** who sells, rents, lends? At what price? On which paper?
- **The fight:** what is the number in each book, and since when does it differ?
- **People:** will three accountants stay? Who does what in one site?
- **Customers:** which ones buy from two of you? Do they ever pay the wrong one?
- **The bank:** what exactly does it want in March?
- **Stock:** does Vadodara hold valves from Nashik? At which price?
- **Next:** which company comes, which goes?

## Scoring (100 points)
Discovery 15. Requirements and scoping 15. Configuration correctness 25. Data and reconciliation 20. Client communication and curveballs 15. Documentation and handover 10.

A critical failure caps the score at 60: an unbalanced Trial Balance in any company, Temporary Opening not zero, or balances between two companies that don't agree after the opening.

## Retrospective (M9)
1. Your score, by area.
2. Time to first value: site created to the first bill between two companies, in hours of your work.
3. Three things you did well. Three to do differently.
4. Add 3 lines to your onboarding checklist: one about parent and child companies, one about balances between companies, one about family businesses.
5. Teach back: explain to Barve saheb why the group earned less than the three companies together.
