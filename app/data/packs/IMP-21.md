# IMP-21 Kinetik Fabricators: client pack

Dojo, Brown Belt (Manufacturing and Complex), core case. Sheet metal: bills of material that live in one man's head, kilos that become pieces, and scrap nobody counts.
Everything here is fictional practice data: the company, people, tax numbers, phone numbers and amounts.

You read this file. Don't open `imp-21-kinetik-coach-notes.md`: it holds the hidden facts, curveballs and answers.

## How this case works
- **Your site:** a fresh ERPNext site on Frappe Cloud for this client only (ERPNext + India Compliance). You do all the work on the site yourself.
- **Your coach:** Sensei plays the client (Abhijit, Suhas, Neeta, Ganpat, and a customer's buyer). Brown Belt: while you work, Sensei is only the client. You get his review after each milestone.
- **Checks:** press "Check my site" in the chat. Sensei says what it wants to see: an export, a pasted report or a screenshot. Never send a password or an API key.
- **Story dates:** November and December 2026. Use the story dates on every document, not today's date. The site fills in today by itself, so watch these places:
  - Bills, receipts, payments, stock entries: change the date. On most of them you first tick "Edit Posting Date and Time".
  - Item prices: set "Valid From" to 1 Apr 2026, also as a column in an import file. Skip it, and your story bills come up with a rate of 0. The site lets you save them.
  - Reports: set the date yourself. In the dues reports, keep "Age as on" on Report Date.
  - Stock typed in the wrong order: the site corrects the value in a job every hour. Wait for it before you compare.
- **Time:** about 15 hours, in 5 or 6 sittings.

## What is new here
- **You make things now.** Steel goes in, panels come out. The site must know what one panel eats and what it costs. That is the BOM (bill of materials).
- **Two units for one thing:** steel is bought in kilos, cut from sheets, sold in pieces.
- **The shop floor is a place:** material there is no longer in the store and not yet a product.
- **Scrap:** the part that is cut off has a value. So has the piece that fails.
- **The paper is wrong.** The drawing, the Excel and the floor each tell another truth. You decide with the people who bend the metal.

## The handoff from sales
- **Client:** Kinetik Fabricators, Bhosari MIDC, Pimpri Chinchwad. Partnership. Panels, brackets, trays and tool trolleys for machine makers. 34 people, one laser, three press brakes, a small powder coating line. GSTIN 27AAKFK5519M1ZT.
- **Now on:** Tally for accounts and stock. One Excel file with BOMs. A whiteboard for the week.
- **Sold:** one Frappe Cloud site with ERPNext and India Compliance. No per-user fees: the floor gets logins too.
- **In scope:** items, BOMs, work orders, material issue, scrap, sales, purchase, stock in five places, cost for each product.
- **Out of scope:** machine capacity planning, drawings, quality lab, payroll, any custom code.
- **Promised date:** the first work order of December runs on ERPNext on Tuesday 1 December 2026.

## Client brief
Abhijit quotes prices from memory. He won an order for 2,000 brackets in June and does not know if he earned on it. Suhas, who runs the floor, knows each product by hand. "The Excel is from two years ago," he says, "but don't worry, I know." In March the stock count was off by 11%. Nobody knows in which direction the kilos went.

In their words:
- Abhijit: "Tell me what one bracket costs me. Not what we think. What it costs."
- Suhas: "A BOM is what the drawing says. A bracket is what comes off the press."
- Neeta: "Tally says 46 kilos of bolts. The floor asks me for 480 pieces."

## People you will meet

| Person | Role | What they care about |
|---|---|---|
| Abhijit Kalbhor | Partner, sales and prices. Decides | True cost, happy buyers |
| Suhas Pisal | Head of production | The week's plan, no paper on the floor |
| Neeta Oswal | Accounts, Project Champion | Stock that matches, for once |
| Ganpat Londhe | Store | Nobody takes steel without a word |
| Mr D'Costa | Buyer at Shaktidharika Compressors | His parts on Tuesday |

## Story calendar

| Date (2026) | What happens |
|---|---|
| Thu 12 Nov | Kickoff call (M0) |
| Fri 13 to Sat 28 Nov | A day on the floor, site, items, BOMs, one trial order (M1 to M4) |
| Mon 30 Nov, night | Count in five places, opening (M5) |
| Tue 1 to Sat 5 Dec | Week 1 (M6) |
| Sat 5 Dec | Training and sign-off (M7) |
| Mon 7 to Fri 11 Dec | Hypercare (M8) |

## What the client sent you
Download these from the case page in the Dojo app, or from the course repo. Each sheet also has a text copy (`imp-21-….csv`).
1. `Tally 30 November.xlsx`: trial balance, stock summary, open bills, parties with GSTIN.
2. `BOM and orders.xlsx`: Suhas's BOMs, Abhijit's cost of work and scrap for each piece, orders in hand.

They are not clean. Find the problems, write them in a cleaning log, and ask the client when you need an answer. Never change a number without asking whose number it is.

**Reconcile against:** Tally's trial balance and stock total. If your stock is not Tally's, explain the difference to the rupee.

## Milestones

| # | Milestone | You are done when |
|---|---|---|
| M0 | Kickoff call and requirements | One product on paper, from the sheet to the truck, with kilos |
| M1 | Site and wizard | Five places for stock, accounts for the shop floor, units |
| M2 | Users and roles | Suhas starts and finishes orders, sees no prices |
| M3 | Items and BOMs | Five BOMs that the floor signs, with scrap and cost of work |
| M4 | Trial order | One small work order from issue to finished goods, the cost explained, then cancelled |
| M5 | Opening | Store, floor, finished goods and scrap yard, books as on 30 Nov |
| M6 | Week 1 | Five work orders, three deliveries, a scrap sale |
| M7 | Training and sign-off | Suhas closes an order with a rejected piece, alone |
| M8 | Hypercare | All support requests handled |
| M9 | Retrospective | Scored, with your checklist improved |

Checkpoints: the coach checks your site after M3, M5, M6 and M8. In Brown Belt you get his review after each milestone, not during the work.

## Kickoff call: questions worth asking
Don't read these out like a form.
- **One bracket:** show me how it is made. What do you weigh, what do you count?
- **The BOM:** who changes it? When was the last time the floor and the paper agreed?
- **Scrap:** how much, where does it lie, who buys it, who is paid?
- **Bad pieces:** what happens to them? Who writes it down?
- **The floor:** walk with me. What is lying here tonight, and whose is it?
- **Cost of work:** how do you price a bend, a weld, a coat?
- **Buying:** how is steel billed, how is it handed out?
- **The March count:** what was off, and what did you find out?

## Scoring (100 points)
Discovery 15. Requirements and scoping 15. Configuration correctness 25. Data and reconciliation 20. Client communication and curveballs 15. Documentation and handover 10.

A critical failure caps the score at 60: an unbalanced Trial Balance, Temporary Opening not zero, or finished goods booked without a production entry.

## Retrospective (M9)
1. Your score, by area.
2. Time to first value: site created to the first closed work order, in hours of your work.
3. Three things you did well. Three to do differently.
4. Add 3 lines to your onboarding checklist: one about BOMs, one about the shop floor, one about scrap.
5. Teach back: explain to Abhijit why this week's bracket cost him more than the BOM says.
