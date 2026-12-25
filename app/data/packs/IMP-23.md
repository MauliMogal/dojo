# IMP-23 Precisia Auto Components: client pack

Dojo, Brown Belt (Manufacturing and Complex), core case. Turned parts for the car industry: half of the stock is always in somebody else's shed.
Everything here is fictional practice data: the company, people, tax numbers, phone numbers and amounts.

You read this file. Don't open `imp-23-precisia-coach-notes.md`: it holds the hidden facts, curveballs and answers.

## How this case works
- **Your site:** a fresh ERPNext site on Frappe Cloud for this client only (ERPNext + India Compliance). You do all the work on the site yourself.
- **Your coach:** Sensei plays the client (Nikhil, Madhavi, Ashok, and a plater who counts). Brown Belt: while you work, Sensei is only the client. You get his review after each milestone.
- **Checks:** press "Check my site" in the chat. Sensei says what it wants to see: an export, a pasted report or a screenshot. Never send a password or an API key.
- **Story dates:** November and December 2026. Use the story dates on every document, not today's date. The site fills in today by itself, so watch these places:
  - Bills, receipts, payments, stock entries: change the date. On most of them you first tick "Edit Posting Date and Time".
  - Item prices: set "Valid From" to 1 Apr 2026, also as a column in an import file. Skip it, and your story bills come up with a rate of 0. The site lets you save them.
  - Reports: set the date yourself. In the dues reports, keep "Age as on" on Report Date.
  - Stock typed in the wrong order: the site corrects the value in a job every hour. Wait for it before you compare.
- **Time:** about 15 hours, in 5 sittings.

## What is new here
- **A part has stages:** bar, machined, plated. Each stage is an item with its own cost. Each stage may happen in another shed.
- **Challans:** when your material leaves for work, the law wants a paper trail out and back. Twice a year the tax office asks for it (ITC-04).
- **Scrap comes back too:** when a turner cuts your bar, the chips are still yours.
- **Three lists of the same stock:** the books, the storekeeper's register, and what the job worker says. They never agree. You make them agree.

## The handoff from sales
- **Client:** Precisia Auto Components, Nighoje Road, Chakan. Brother and sister, since 2014. Pins and bushes for car part makers. 4 CNC machines, 22 people. GSTIN 27AAVFP2290C1Z0.
- **Now on:** Tally for accounts. Excel for stock. A register for challans, kept by hand by Ashok.
- **Sold:** one Frappe Cloud site with ERPNext and India Compliance. No per-user fees.
- **In scope:** items by stage, production in the house, job work with two partners, scrap, rejections, deliveries to two customers, data for ITC-04.
- **Out of scope:** machine monitoring, drawings, the customers' supplier portals, payroll, any custom code.
- **Promised date:** the first challan from ERPNext goes out on Tuesday 1 December 2026.

## Client brief
The customers pay 24 rupees for a pin and send mail about a hundredth of a millimetre. Nikhil runs the machines and lives in that world. Madhavi runs the money and lives in another. In between lies the stock outside: at the plater, at the turner. In September the auditor asked how many pins were at the plater. Nikhil said 4,000. Ashok's register said 4,500. The plater laughed.

In their words:
- Nikhil: "I can tell you the size of each pin. I can't tell you where they are."
- Madhavi: "If pins are gone, I want to know on that day. Not in March."
- Ashok: "Register is register. If it is not written, it did not come."

## People you will meet

| Person | Role | What they care about |
|---|---|---|
| Madhavi Deshmane | Partner, money and customers. Decides | Losses seen on the day |
| Nikhil Deshmane | Partner, production | Machines that run, parts that pass |
| Ashok Gurav | Stores and challans, Project Champion | A register that is believed |
| Zuber Attar | Owner of Zincorika Platers | His count, his bill |

## Story calendar

| Date (2026) | What happens |
|---|---|
| Wed 11 Nov | Kickoff call (M0) |
| Thu 12 to Sat 28 Nov | A walk with the parts, site, items, BOMs, one trial lot (M1 to M4) |
| Mon 30 Nov, night | Count in the shed and at both job workers, opening (M5) |
| Tue 1 to Sat 5 Dec | Week 1 (M6) |
| Sat 5 Dec | Training and sign-off (M7) |
| Mon 7 to Fri 11 Dec | Hypercare (M8) |

## What the client sent you
Download these from the case page in the Dojo app, or from the course repo. Each sheet also has a text copy (`imp-23-….csv`).
1. `Tally 30 November.xlsx`: trial balance, open bills, parties with GSTIN.
2. `Stock parts and challans.xlsx`: the count in the own shed, parts with material and cost of work, Ashok's challan register, and a tab with what the two job workers wrote.

They are not clean. Find the problems, write them in a cleaning log, and ask the client when you need an answer. Never change a number without asking whose number it is.

**Reconcile against:** Tally's trial balance, and three lists for the stock outside: register, job workers, and what the parts tell you (260 grams of bar make one bush).

## Milestones

| # | Milestone | You are done when |
|---|---|---|
| M0 | Kickoff call and requirements | A map: each part, each stage, each shed |
| M1 | Site and wizard | Seven places for stock, accounts for work inside and outside |
| M2 | Users and roles | Ashok sends and receives. He sees no prices |
| M3 | Items and BOMs | Two parts in two stages, work in the house and outside, scrap |
| M4 | Trial lot | 100 pins through machine and plater, then cancelled |
| M5 | Opening | Stock in the own shed and outside, books as on 30 Nov, every open challan explained |
| M6 | Week 1 | One production order, four job work orders, three deliveries |
| M7 | Training and sign-off | Ashok sends a lot and receives it with bad pieces, alone |
| M8 | Hypercare | All support requests handled |
| M9 | Retrospective | Scored, with your checklist improved |

Checkpoints: the coach checks your site after M3, M5, M6 and M8. In Brown Belt you get his review after each milestone, not during the work.

## Kickoff call: questions worth asking
Don't read these out like a form.
- **One pin:** where does it go, from bar to box? How many days in each place?
- **The register:** what does a line look like when the lot comes back? And when it doesn't come back complete?
- **Bad pieces:** who decides, who pays: you, the plater, the customer?
- **Scrap:** what does the turner do with the chips?
- **The oldest challan:** which one is still open?
- **ITC-04:** who files it? From what?
- **Customers:** what do they ask for on each delivery? What will they ask next year?
- **The count in September:** what was the real number?

## Scoring (100 points)
Discovery 15. Requirements and scoping 15. Configuration correctness 25. Data and reconciliation 20. Client communication and curveballs 15. Documentation and handover 10.

A critical failure caps the score at 60: an unbalanced Trial Balance, Temporary Opening not zero, or material at a job worker without any paper.

## Retrospective (M9)
1. Your score, by area.
2. Time to first value: site created to the first challan, in hours of your work.
3. Three things you did well. Three to do differently.
4. Add 3 lines to your onboarding checklist: one about stages, one about challans, one about losses.
5. Teach back: explain to Ashok why the site is a better register than his, without hurting him.
