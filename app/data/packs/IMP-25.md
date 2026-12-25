# IMP-25 Ksheera Valley Milk Producers: client pack

Dojo, Brown Belt (Manufacturing and Complex), stretch case. A village dairy: milk that lives two days, paid by fat, sold by the pouch.
Everything here is fictional practice data: the company, people, tax numbers, phone numbers and amounts.

You read this file. Don't open `imp-25-ksheera-coach-notes.md`: it holds the hidden facts, curveballs and answers.

## How this case works
- **Your site:** a fresh ERPNext site on Frappe Cloud for this client only (ERPNext + India Compliance). You do all the work on the site yourself.
- **Your coach:** Sensei plays the client (Savitaben, Dr Solanki, Kanubhai, Imtiyaz, and Hetvi). Brown Belt: while you work, Sensei is only the client. You get his review after each milestone.
- **Checks:** press "Check my site" in the chat. Sensei says what it wants to see: an export, a pasted report or a screenshot. Never send a password or an API key.
- **Story dates:** November and December 2026. Use the story dates on every document, not today's date. The site fills in today by itself, so watch these places:
  - Bills, receipts, payments, stock entries: change the date. On most of them you first tick "Edit Posting Date and Time".
  - Item prices: set "Valid From" to 1 Apr 2026, also as a column in an import file. Skip it, and your story bills come up with a rate of 0. The site lets you save them.
  - Reports: set the date yourself. In the dues reports, keep "Age as on" on Report Date.
  - Stock typed in the wrong order: the site corrects the value in a job every hour. Wait for it before you compare.
- **Time:** about 14 hours, in 4 or 5 sittings.

## What is new here
- **The raw material has no fixed price.** Each can of milk is paid by its fat and its solids. The sheet of the morning is your purchase.
- **One process, two products:** milk becomes pouches, and cream comes out on the side. Both have a value.
- **Two days.** After that a pouch is waste. Batches are not paperwork here, they are the clock.
- **Vans, not customers:** three routes load in the evening and bring money the next day.

## The handoff from sales
- **Client:** Ksheera Valley Milk Producer Company Limited, Vithal Udyognagar, Anand. Owned by 840 farmers, most of them women. Three milk centres, one small plant, three vans. GSTIN 24AAGCK7731D1ZQ.
- **Now on:** paper sheets at the centres, Excel in the plant, Tally in the office.
- **Sold:** one Frappe Cloud site with ERPNext and India Compliance. No per-user fees.
- **In scope:** milk purchase by quality, daily production, batches with a last day, cream and ghee, van sales, dues of the routes, what the centres are owed.
- **Out of scope:** each single farmer's account (the centres keep it), the milk testing machine, van GPS, payroll, any custom code.
- **Promised date:** the evening milk of Tuesday 1 December 2026 is the first in ERPNext.

## Client brief
At five in the morning the first cans arrive. At six the plant runs. At seven in the evening the vans leave. In between, Hetvi types yesterday. Every tenth day the centres get their money, and every tenth day there is a fight about fat. In summer the plant lost 4% of the milk and could not say where.

In their words:
- Savitaben: "The money belongs to 840 kitchens. I can't say 'about'."
- Dr Solanki: "Milk doesn't wait for a computer. At ten past six the valve opens."
- Imtiyaz: "Give me pouches from today for the hotels, from yesterday for the tea stalls. No … better the other way."

## People you will meet

| Person | Role | What they care about |
|---|---|---|
| Savitaben Parmar | Chairwoman, a farmer. Decides | That each centre is paid right |
| Dr Jignesh Solanki | Chief executive | Quality, losses |
| Kanubhai Rathod | Plant | The valve at ten past six |
| Imtiyaz Vohra | Vans and routes | Empty vans at night |
| Hetvi Patel | Accounts, Project Champion | Being one day behind, not three |

## Story calendar

| Date (2026) | What happens |
|---|---|
| Fri 13 Nov | Kickoff call (M0) |
| Sat 14 to Sat 28 Nov | A day in the plant, site, recipes, one trial day (M1 to M4) |
| Mon 30 Nov, night | Opening (M5) |
| Tue 1 to Sat 5 Dec | Week 1 (M6) |
| Sat 5 Dec | Training and sign-off (M7) |
| Mon 7 to Fri 11 Dec | Hypercare (M8) |

## What the client sent you
Download these from the case page in the Dojo app, or from the course repo. Each sheet also has a text copy (`imp-25-….csv`).
1. `Opening 30 November.xlsx`: balances, stock with batches, recipes, parties.
2. `Daily sheets 1 to 5 Dec.xlsx`: milk by centre, the plant's sheet, the vans' sheet. Use each day on its day.

They are not clean. Find the problems, write them in a cleaning log, and ask the client when you need an answer. Never change a number without asking whose number it is.

**Reconcile against:** each day: litres in, litres used, litres left in the silo. And the milk sheet against the bills of the centres.

## Milestones

| # | Milestone | You are done when |
|---|---|---|
| M0 | Kickoff call and requirements | One litre on paper, from the can to the tea stall |
| M1 | Site and wizard | Silo, cold room, packing store, spoiled goods |
| M2 | Users and roles | The centre's man types litres and fat, never a price |
| M3 | Items and recipes | Three products with a last day, cream on the side |
| M4 | Trial day | One day of 100 litres from the can to the van. Then cancelled |
| M5 | Opening | Books and batches as on 30 Nov |
| M6 | Week 1 | Five days of milk, eleven production orders, three routes |
| M7 | Training and sign-off | Kanubhai closes a day on his phone before seven |
| M8 | Hypercare | All support requests handled |
| M9 | Retrospective | Scored, with your checklist improved |

Checkpoints: the coach checks your site after M3, M5, M6 and M8. In Brown Belt you get his review after each milestone, not during the work.

## Kickoff call: questions worth asking
Don't read these out like a form.
- **The can:** who measures, who writes, who checks the price?
- **The silo:** is it empty in the evening? Who knows?
- **Cream:** what happens to it? Who buys it?
- **Losses:** where do litres go? Leaks, wash, spill?
- **Yesterday's pouches:** who gets them? What about Sunday?
- **The vans:** who counts what goes in, what comes back?
- **Payment:** when do the centres get money, from which sheet?
- **Food law:** if one pouch is bad, how do you find its brothers?

## Scoring (100 points)
Discovery 15. Requirements and scoping 15. Configuration correctness 25. Data and reconciliation 20. Client communication and curveballs 15. Documentation and handover 10.

A critical failure caps the score at 60: an unbalanced Trial Balance, Temporary Opening not zero, or something sold that nobody should drink.

## Retrospective (M9)
1. Your score, by area.
2. Time to first value: site created to the first closed plant day, in hours of your work.
3. Three things you did well. Three to do differently.
4. Add 3 lines to your onboarding checklist: one about batches with a short life, one about second products, one about paying by quality.
5. Teach back: explain to Savitaben why 1,000 litres in are not 2,000 pouches out.
