# IMP-12 Vajrabandh Hardware: client pack

Dojo, Yellow Belt (New Apps, Small Migrations), stretch case. The Tally Migrator app: let it carry the boxes, then check every box.
Everything here is fictional practice data: the company, people, tax numbers, phone numbers and amounts.

You read this file. Don't open `imp-12-vajrabandh-coach-notes.md`: it holds the hidden facts, curveballs and answers.

## How this case works
- **Your site:** a fresh ERPNext site on Frappe Cloud for this client only (ERPNext + India Compliance). You do all the work on the site yourself.
- **Your coach:** Sensei plays the client (Eknath, Yash, Rukhsana, CA Omkar). Yellow Belt: Sensei does not show first. You try, he asks questions.
- **Checks:** press "Check my site" in the chat. Sensei says what it wants to see: an export, a pasted report or a screenshot. Never send a password or an API key.
- **Story dates:** November and December 2026. Use the story dates on every document, not today's date. The site fills in today by itself, so watch these places:
  - Bills, receipts, payments, stock entries: change the date. On most of them you first tick "Edit Posting Date and Time".
  - Item prices: set "Valid From" to 1 Apr 2026, also as a column in an import file. Skip it, and your story bills come up with a rate of 0. The site lets you save them.
  - Reports: set the date yourself. In the dues reports, keep "Age as on" on Report Date.
  - Stock typed in the wrong order: the site corrects the value in a job every hour. Wait for it before you compare.
- **The app:** Tally Migrator, by Frappe, free and open source (`github.com/frappe/tally_migrator`). Ask Frappe Cloud first how to get it on your site: from the Marketplace, or on a private bench. VERIFY what your plan allows, and write the answer down for real customers. If you cannot install it, do this case by hand like IMP-07, and use the notes to compare.
- **Time:** about 8 hours, in 3 or 4 sittings.

## What is new here
In IMP-07 you moved Tally by hand: ledgers, bills, stock, one journal. It took hours, and you know now what every number means. Here an app does most of it in minutes. Your job changes: choose the right export, set the right date, read the warnings, and find what the app did not do.

## The handoff from sales
- **Client:** Vajrabandh Hardware, Gulmandi, Chhatrapati Sambhajinagar (Aurangabad). Proprietor: Eknath Dabhade. 7 people. Hinges, locks, screws, nails, wire and tools for carpenters and builders.
- **Now on:** TallyPrime since 2019, bill by bill, with two godowns and two price levels.
- **Sold:** one Frappe Cloud site with ERPNext and India Compliance. No per-user fees.
- **In scope:** masters, opening balances, buying, selling, stock in the shop and the godown, dues, GST invoices.
- **Out of scope:** old vouchers, payroll, any custom code.
- **Promised date:** first bill in ERPNext on Tuesday 1 December 2026. The salesman said: "We have a tool. It is one click."

## Client brief
Eknath sits at the counter from nine to nine. He knows 400 items by touch. His nephew Yash has seen ERPNext on YouTube and also saw the Tally Migrator video. Rukhsana has kept the books in Tally for 7 years. She is careful, and she has already sent an export.

In their words:
- Yash: "One click, na? Then why do you need a week?"
- Rukhsana: "I exported everything. The file is with you. Please don't ask me to do it five times."
- Eknath: "Kailaspati owes me since February. If your computer forgets that, I remember."

## People you will meet

| Person | Role | What they care about |
|---|---|---|
| Eknath Dabhade | Owner | Who owes him, and since when |
| Yash Dabhade | Nephew, Project Champion | Speed. He wants to press the button himself |
| Rukhsana Shaikh | Accounts, 7 years | That ERPNext and Tally agree |
| CA Omkar Jadhav | External accountant | Profit and loss for the full year in one place, GST ledgers that match |

## Story calendar

| Date (2026) | What happens |
|---|---|
| Fri 20 Nov | Kickoff call (M0) |
| Sat 21 to Sat 28 Nov | Site, first export, a trial run on a second company or site (M1 to M4) |
| Mon 30 Nov, night | Last entry in Tally, final export, the real run (M5) |
| Tue 1 to Sat 5 Dec | Week 1 (M6) |
| Sat 5 Dec | Training and sign-off (M7) |
| Mon 7 to Fri 11 Dec | Hypercare (M8) |

## What the client sent you
Download these from the case page in the Dojo app, or from the course repo.
1. `Master.xml`: Rukhsana's export from Tally.
2. `Master 30 Nov.xml`: a second export. **Don't open it before Sensei gives it to you.**
3. `Tally reports 30 Nov.xlsx`: Trial Balance, Bills Receivable, Stock Summary (text copy `imp-12-tally-reports.csv`).

The XML has the tags that the app reads. A real export has many more, and they don't matter here.

**Reconcile against:** Tally's own Trial Balance, the Bills Receivable with its days, and the godown-wise Stock Summary. Not against the app's green ticks.

## Milestones

| # | Milestone | You are done when |
|---|---|---|
| M0 | Kickoff call and requirements | One-page note with three baskets and a cutover plan, Yash said OK |
| M1 | Site, wizard, app | Company set up, the app is on the site or you know why not |
| M2 | Users and roles | Right logins, two price lists explained |
| M3 | The right export | You can say, with two numbers, whether a file is the right one |
| M4 | Trial run | The app has run once on a throw-away company or site. You have a list of what it does and what it leaves |
| M5 | Cutover | Books as on 30 Nov match Tally, Temporary Opening is zero, every difference is explained |
| M6 | Go-live week 1 | Every message from the client is in ERPNext, stock and books match |
| M7 | Training and sign-off | Rukhsana finds dues, stock and a bill without you |
| M8 | Hypercare | All support requests handled |
| M9 | Retrospective | Scored, with your checklist improved |

Checkpoints: the coach checks your site after M4, M5, M6 and M8.

## Kickoff call: questions worth asking
Don't read these out like a form.
- **The export:** what did you set on the export screen? As on which date are the balances?
- **The year:** when does your Tally year start? Does the CA want the full year's profit and loss here?
- **Dues:** do you keep bills one by one? For everyone?
- **Godowns:** is the stock per godown right in Tally? Any minus?
- **Names:** who is in there twice?
- **Expectation:** what did the salesman tell you about the tool?
- **Going back:** if the first run is wrong, what do we do?

## Scoring (100 points)
Discovery 15. Requirements and scoping 15. Configuration correctness 25. Data and reconciliation 20. Client communication and curveballs 15. Documentation and handover 10.

A critical failure caps the score at 60: an unbalanced Trial Balance, Temporary Opening not zero, or the wrong GST type on an invoice.

## Retrospective (M9)
1. Your score, by area.
2. Time to first value: site created to first submitted document, in hours of your work.
3. Three things you did well. Three to do differently.
4. Add 3 lines to your onboarding checklist: one about the Tally export screen, one about dates, one about what a migration tool does not do.
5. Teach back: explain to a new hire when to use the Tally Migrator, when to do it by hand, and what to check after it says "Completed".
