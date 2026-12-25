# IMP-31 Vistarak Packaging: client pack

Dojo, Black Belt (Real World), core case. From SAP Business One, with 200 people, eight years of history and one man who doesn't want you there.
Everything here is fictional practice data: the company, people, tax numbers, phone numbers and amounts.

You read this file. Don't open `imp-31-vistarak-coach-notes.md`: it holds the hidden facts, curveballs and answers.

## How this case works
- **Your site:** a fresh ERPNext site on Frappe Cloud for this client only (ERPNext + India Compliance). You do all the work on the site yourself.
- **Your coach:** Sensei plays the client (Rustom, Prakash, Neeta, Sandip, and many others). Black Belt: Sensei is only the client, until the end. In hypercare, one surprise a day.
- **Checks:** Sensei looks at your site, read only. You sign in yourself. Never paste a password or API key into the chat.
- **Story dates:** November and December 2026. Use the story dates on every document, not today's date. The site fills in today by itself, so watch these places:
  - Bills, receipts, payments, stock entries: change the date. On most of them you first tick "Edit Posting Date and Time".
  - Item prices: set "Valid From" to 1 Apr 2026, also as a column in an import file. Skip it, and your story bills come up with a rate of 0. The site lets you save them.
  - Reports: set the date yourself. In the dues reports, keep "Age as on" on Report Date.
  - Stock typed in the wrong order: the site corrects the value in a job every hour. Wait for it before you compare.
- **Time:** about 18 hours, in 5 or 6 sittings.

## What is new here
- **A big system leaves.** SAP Business One works. Nobody hates it. You must be better, not just cheaper.
- **200 people with a login.** Roles, shared logins, people who left years ago.
- **"We want eight years of history."** What do they really need, and where should it live?
- **Open orders** move too, half delivered.
- **A test phase that is blocked** by the man who knows most.

## The handoff from sales
- **Client:** Vistarak Packaging Ltd, Somnath, Daman. Corrugated boxes for food, medicine and tiles. Two plants, 640 people, 200 of them with a login. Turnover about 125 crore a year is what sales wrote down. (Check it.) GSTIN 26AACCV7105B1ZR.
- **Now on:** SAP Business One since 2018, plus 60 Excel files.
- **Sold:** one Frappe Cloud site with ERPNext and India Compliance. Frappe onboards them itself. No per-user fees: that is why they called.
- **In scope:** masters, opening, open orders, both plants' stock, sales, purchase, one production entry a day per plant, dues, roles for all, tests with users, cutover.
- **Out of scope:** the corrugator machine, payroll, a transport planning tool, exact copies of old reports, any custom code.
- **Promised date:** Tuesday 1 December 2026. SAP's yearly support ends on 31 December. Nobody told you that. We do.

## Client brief
Each morning at 8:30 Prakash prints his report and carries it to the owner. He built it in 2018. It has seven colours. Rustom reads two of its 40 lines. Prakash has a password for everything, and an answer for everybody. In the user tests of 23 November six of 16 scripts failed, and one wasn't done.

In their words:
- Rustom Daruwala: "SAP costs me 14 lakh a year. Each new person costs more. I have 640 people."
- Prakash: "It is not like SAP. I am only saying what I see."
- Neeta: "I want to close the month on the third, not on the fifteenth."

## People you will meet
| Person | Role | What they care about |
|---|---|---|
| Rustom Daruwala | Managing director. Decides | Cost, and no stop in the plants |
| Prakash Rana | "System in charge", 17 years here | His place |
| Neeta Kapadia | Finance head, Project Champion | Books that close |
| Sandip Halpati | Plants and stores | Trucks |
| Alpa Tandel | HR | Who is who, who left |

## Story calendar
| Date (2026) | What happens |
|---|---|
| Mon 2 Nov | Kickoff call (M0) |
| Tue 3 to Fri 20 Nov | Setup, masters, roles, first tests (M1 to M3) |
| Mon 23 Nov | User tests, day one. It goes badly (M4) |
| Tue 24 to Sat 28 Nov | You repair the tests, and the mood |
| Mon 30 Nov, night | Cutover: SAP stops at 18:00 (M5) |
| Tue 1 to Sat 5 Dec | Week 1 (M6) |
| Sat 5 Dec | Training and sign-off (M7) |
| Mon 7 to Fri 11 Dec | Hypercare, with a surprise a day (M8) |

## What the client sent you
Download these from the case page in the Dojo app, or from the course repo. The sheets also have text copies (`imp-31-….csv`).
1. `SAP B1 export 30 November.xlsx`: items, partners, open documents, stock, trial balance, open orders, users. (The layout is our guess at SAP Business One. Dates look like 20261114.)
2. `User tests 23 November.xlsx`: 16 scripts, with Prakash's words.

They are not clean. Find the problems, write them in a cleaning log, and ask the client when you need an answer. Never change a number without asking whose number it is.

**Reconcile against:** SAP's trial balance total, open documents by partner, stock by warehouse, value of the open orders.

## Milestones
| # | Milestone | You are done when |
|---|---|---|
| M0 | Kickoff call | You know what must not stop, and who can stop you |
| M1 | Site, plan, history | Two plants, a cutover plan by the hour, a written answer on eight years |
| M2 | Roles and people | A table: who sees what. Clean list of users |
| M3 | Masters | Items, partners, limits, account map |
| M4 | User tests | Each failed script sorted: real, habit, or wish. Signed by Rustom |
| M5 | Cutover | Books, stock, dues, open orders as in SAP on 30 Nov |
| M6 | Week 1 | Trucks leave, bills are right |
| M7 | Training and sign-off | Seven people train the others |
| M8 | Hypercare | All support requests and surprises handled |
| M9 | Retrospective | Scored, with your checklist improved |

Checkpoints: the coach checks your site after M3, M5, M6 and M8. In Black Belt nobody tells you how it went until the end.

## Kickoff call: questions worth asking
Don't read these out like a form.
- **The two lines:** which numbers do you look at every morning?
- **History:** who opened a bill from 2019 last time, and why?
- **People:** who uses the system every day? Who shares a login?
- **Power:** who can block this project? Who gains, who loses?
- **Reports:** who built them, who reads them?
- **Stop:** how long can the plants go without a system?
- **Contract:** when does SAP end, what happens to the data then?
- **Approvals:** who says yes to what amount?

## Scoring (100 points)
Discovery 15. Requirements and scoping 15. Configuration correctness 25. Data and reconciliation 20. Client communication and curveballs 15. Documentation and handover 10.

A critical failure caps the score at 60: an unbalanced Trial Balance, Temporary Opening not zero, a shared or an old login still open after the cutover, or a promise of eight years of entries.

## Retrospective (M9)
1. Your score, by area.
2. Time to first value: site created to the first script passed by a real user, in hours of your work.
3. Three things you did well. Three to do differently.
4. Add 3 lines to your onboarding checklist: one about people who block, one about old data, one about roles.
5. Teach back: explain to Rustom, in one minute, what he can still see from 2019, and where.
