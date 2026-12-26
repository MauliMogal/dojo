# IMP-06 Kesarvan Cafe and Bakery: client pack

Dojo, White Belt (First Live), stretch case. Point of sale, simple recipes and restaurant GST.
Everything here is fictional practice data: the company, people, GSTINs, phone numbers and amounts.

You read this file. Don't open `imp-06-kesarvan-coach-notes.md`: it holds the hidden facts, curveballs and answers.

## How this case works
- **Your site:** a fresh ERPNext site on Frappe Cloud for this client only (ERPNext + India Compliance).
- **Your coach:** Sensei plays the client (Anitha, Joseph, Fathima, CA Suresh) and coaches you. This is a stretch case: expect fewer hints than in IMP-02.
- **Checks:** press "Check my site" in the chat. Sensei says what it wants to see: an export, a pasted report or a screenshot. Never send a password or an API key.
- **Story dates:** 30 November to 16 December 2026. Use the story dates on every document, not today's date. The site fills in today by itself, so watch these places:
  - Bills, receipts, payments, stock entries: change the date. On most of them you first tick "Edit Posting Date and Time".
  - Item prices: set "Valid From" to 1 Apr 2026, also as a column in an import file. Skip it, and your story bills come up with a rate of 0. The site lets you save them.
  - Reports: set the date yourself. In the dues reports, keep "Age as on" on Report Date.
  - Stock typed in the wrong order: the site corrects the value in a job every hour. Wait for it before you compare.
  - The POS screen: it always bills on the real date. See "Dates in POS" below.
- **Time:** about 7 hours, in 3 sittings.

## What is new here
Speed and small money. A cashier has 20 seconds per bill. And for the first time you make something: flour, butter and bananas become 20 slices of banana bread, with a cost you can defend.

## The handoff from sales
- **Client:** Kesarvan Cafe and Bakery, Fort Kochi. A proprietorship. Owner Anitha Paulose.
- **Sold:** one Frappe Cloud site with ERPNext and India Compliance. No per-user fees.
- **In scope:** billing at the counter, three payment modes, day closing, recipes and cost for the three bakery items, ingredient stock, buying, GST.
- **Out of scope:** online ordering, table booking, payroll, any custom code.
- **Target:** first bill from ERPNext on Saturday 5 December 2026.

## Client brief
Anitha quit a bank job to open Kesarvan in 2024. Eight tables, one counter, and a bakery kitchen that starts at 5 in the morning. Everyone loves the banana bread. She has no idea if it makes money. Bills are written on a pad. At night the cash never matches.

In their words:
- Anitha: "I sell out every weekend and my bank balance does not move. Where is it going?"
- Joseph, cashier: "On Sunday there are 15 people in the line. If the computer is slow, I go back to the pad."
- Fathima, baker: "I know my recipes. Don't ask me to weigh salt."

## People you will meet

| Person | Role | What they care about |
|---|---|---|
| Anitha Paulose | Owner, Project Champion | Knowing what makes money, cash that matches |
| Joseph Lopez | Cashier | Speed, not being blamed for short cash |
| Fathima Beevi | Head baker | Her recipes, no paperwork with dough on her hands |
| CA Suresh Menon | External accountant | Restaurant GST done right |

## Story calendar

| Date (2026) | What happens |
|---|---|
| Mon 30 Nov | Kickoff call (M0) |
| Tue 1 to Thu 3 Dec | Site, menu, recipes, POS (M1 to M4), opening balances (M5) |
| Fri 4 Dec | Supplies arrive. First bake |
| Sat 5, Sun 6 and Tue 8 Dec | Selling days (M6). The cafe is closed on Mondays |
| Tue 8 Dec | Training and sign-off (M7) |
| Wed 9 to Wed 16 Dec | Hypercare (M8) |

## Dates in POS
The POS screen bills with the real date, so do two things. First, a practice round: open the day on the POS screen, ring up two bills, close the day, then cancel those bills. Second, the story: enter every bill from Joseph as a Sales Invoice with "Include Payment (POS)" and "Update Stock" ticked, and the story date. For the story days, close each day with a short cash note: what should be in the drawer, what is there, and why. A story day has five or six bills, to save you typing. A real Sunday at Kesarvan has eighty.

## What the client sent you
Download these from the case page in the Dojo app, or from the course repo.
1. `Menu card photo.jpg` (text copy `imp-06-menu.csv`)
2. `Recipe notes - Anitha.txt`
3. `imp-06-supplier-bill.csv`: the first supplies bill, 4 December

Keep a cleaning log.

**Reconcile against:** the cash in Joseph's drawer each night, and the supplier's own total.

## Milestones

| # | Milestone | You are done when |
|---|---|---|
| M0 | Kickoff call and requirements | One-page note with three baskets, Anitha said OK |
| M1 | Site and setup | Company with GSTIN, accounts, one warehouse |
| M2 | Menu and tax | 10 items with the right price, and GST worked out from inside the price |
| M3 | Ingredients and recipes | Ingredients as stock items, three recipes (BOM). The cost comes after the first supplies are in |
| M4 | POS | POS Profile, payment modes, cashier login, receipt print, dry run |
| M5 | Opening and first bake | Opening balances, supplies in, three batches baked, a cost for each bakery item |
| M6 | Three selling days | All bills in, each day closed, cash explained |
| M7 | Training and sign-off | Joseph can open and close a day. Fathima can record a bake |
| M8 | Hypercare | Support requests handled |
| M9 | Retrospective | Scored, checklist improved |

Checkpoints: the coach checks your site after M3, M5, M6 and M8.

## Kickoff call: questions worth asking
- **Menu:** are prices with tax or without? Do they change?
- **Tax:** GST number? What does the CA say about claiming tax on supplies?
- **Kitchen:** what do you make yourself, what do you buy ready? How much does one batch make?
- **Waste:** what happens to burnt or unsold things?
- **Counter:** who takes money, how, and who counts it at night?
- **Orders:** how does the kitchen know what table 4 wants?
- **Bad days:** what if the internet goes?
- **Numbers:** what would make Anitha sleep better?

## Scoring (100 points)
Discovery 15. Requirements and scoping 15. Configuration correctness 25. Data and reconciliation 20. Client communication and curveballs 15. Documentation and handover 10.

Critical failure (caps the score at 60): GST charged on top of a price that already has it, tax on supplies claimed back, or an unbalanced Trial Balance.

## Retrospective (M9)
1. Your score, by area.
2. Time to first value: site created to first bill.
3. Three things you did well. Three to do differently.
4. Add 2 lines to your onboarding checklist about counters and cash.
5. Teach back: explain to Anitha, in one minute, what one slice of banana bread costs and earns.
