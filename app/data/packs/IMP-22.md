# IMP-22 Rangreza Apparels: client pack

Dojo, Brown Belt (Manufacturing and Complex), stretch case. Knitwear: 28 styles, 12 colours, 6 sizes, one stitcher who returns less than he got.
Everything here is fictional practice data: the company, people, tax numbers, phone numbers and amounts.

You read this file. Don't open `imp-22-rangreza-coach-notes.md`: it holds the hidden facts, curveballs and answers.

## How this case works
- **Your site:** a fresh ERPNext site on Frappe Cloud for this client only (ERPNext + India Compliance). You do all the work on the site yourself.
- **Your coach:** Sensei plays the client (Ilango, Revathi, Karthika, and a stitching unit). Brown Belt: while you work, Sensei is only the client. You get his review after each milestone.
- **Checks:** press "Check my site" in the chat. Sensei says what it wants to see: an export, a pasted report or a screenshot. Never send a password or an API key.
- **Story dates:** November and December 2026. Use the story dates on every document, not today's date. The site fills in today by itself, so watch these places:
  - Bills, receipts, payments, stock entries: change the date. On most of them you first tick "Edit Posting Date and Time".
  - Item prices: set "Valid From" to 1 Apr 2026, also as a column in an import file. Skip it, and your story bills come up with a rate of 0. The site lets you save them.
  - Reports: set the date yourself. In the dues reports, keep "Age as on" on Report Date.
  - Stock typed in the wrong order: the site corrects the value in a job every hour. Wait for it before you compare.
- **Time:** about 15 hours, in 5 sittings.

## What is new here
- **Variants:** one T-shirt is 72 items. 28 styles are 2,016. You decide how many of them live on the site.
- **Job work:** you own the cloth, somebody else sews it. For three days your stock lies in another man's shed.
- **Short returns:** 1,200 go out. Fewer come back. Some are bad, some are gone. Each piece is a question.
- **GST that depends on the price:** the same jacket can carry two rates, before and after a discount.

## The handoff from sales
- **Client:** Rangreza Apparels, Kangeyam Road, Tiruppur. Partnership of a couple, since 2012. Knitwear for brands and wholesalers. Knitting and dyeing are bought, cutting is in the house, stitching goes to two units. 26 people. GSTIN 33AAXFR4470H1ZR.
- **Now on:** Tally for accounts. One large Excel for stock by size and colour. A diary for the stitchers.
- **Sold:** one Frappe Cloud site with ERPNext and India Compliance. No per-user fees.
- **In scope:** styles with variants, stock by size and colour, job work, sales in size sets, returns, GST by price.
- **Out of scope:** a B2B order website, patterns and grading, wages per piece, exports, any custom code.
- **Promised date:** the first lot of December goes to the stitcher from ERPNext on Tuesday 1 December 2026.

## Client brief
In October a brand ordered 400 navy polos in L. The Excel said yes. The shelf had 60. Karthika keeps the Excel alone, and it takes her two hours each evening. The stitchers bring back "about" what they got. Ilango settles it on the phone, over tea. Revathi adds it up in March and doesn't like what she sees.

In their words:
- Ilango: "The buyer asks one thing: how many L in navy? I need the answer while he is on the phone."
- Revathi: "Cloth is money. A hundred shirts a month disappear, and nobody is surprised."
- Karthika: "Please, no more cells."

## People you will meet

| Person | Role | What they care about |
|---|---|---|
| Ilango Subramaniam | Partner, sales and production. Decides | Fast answers, long friendships with stitchers |
| Revathi Ilango | Partner, money | Where the cloth goes |
| Karthika Selvam | Stock and orders, Project Champion | An evening without Excel |
| Palanivel | Owner of the stitching unit | His bill paid on Friday |

## Story calendar

| Date (2026) | What happens |
|---|---|
| Thu 12 Nov | Kickoff call (M0) |
| Fri 13 to Sat 28 Nov | Site, styles, variants, one trial lot (M1 to M4) |
| Mon 30 Nov, night | Opening (M5) |
| Tue 1 to Sat 5 Dec | Week 1 (M6) |
| Sat 5 Dec | Training and sign-off (M7) |
| Mon 7 to Fri 11 Dec | Hypercare (M8) |

## What the client sent you
Download these from the case page in the Dojo app, or from the course repo. Each sheet also has a text copy (`imp-22-….csv`).
1. `Size colour stock.xlsx`: Karthika's sheet for all styles, and a tab with cloth, use of cloth by size, and stitching rates.
2. `Tally 30 November.xlsx`: trial balance, open bills, parties with GSTIN.

They are not clean. Find the problems, write them in a cleaning log, and ask the client when you need an answer. Never change a number without asking whose number it is.

**Reconcile against:** the total of pieces at the bottom of the size sheet, and Tally's trial balance.

## Milestones

| # | Milestone | You are done when |
|---|---|---|
| M0 | Kickoff call and requirements | One lot on paper: cloth out, shirts in, money out, with the losses |
| M1 | Site and wizard | Company, five places for stock, GST by price |
| M2 | Users and roles | Karthika sees stock by size, not the accounts |
| M3 | Styles and variants | A code that people can read, colours and sizes once, and only the variants you need |
| M4 | Trial lot | 20 pieces to a stitcher and back, with one missing. Then cancelled |
| M5 | Opening | Pieces match, books as on 30 Nov |
| M6 | Week 1 | Two lots out, one back, four deliveries |
| M7 | Training and sign-off | Karthika answers "how many L in navy?" in ten seconds |
| M8 | Hypercare | All support requests handled |
| M9 | Retrospective | Scored, with your checklist improved |

Checkpoints: the coach checks your site after M3, M5, M6 and M8. In Brown Belt you get his review after each milestone, not during the work.

## Kickoff call: questions worth asking
Don't read these out like a form.
- **The answer on the phone:** what does a buyer ask? What do you look at today?
- **Alive or dead:** which styles and colours did you sell in the last season?
- **A lot:** who counts when it goes out, who when it comes back? Who signs?
- **Missing pieces:** who pays? Is it written somewhere?
- **Second quality:** what happens to the bad ones?
- **Cloth by size:** how much for an S, how much for an XXL?
- **Prices:** same for all sizes? Discounts at the end of the season?
- **Names:** how many ways do you write "navy"?

## Scoring (100 points)
Discovery 15. Requirements and scoping 15. Configuration correctness 25. Data and reconciliation 20. Client communication and curveballs 15. Documentation and handover 10.

A critical failure caps the score at 60: an unbalanced Trial Balance, Temporary Opening not zero, or cloth at the stitcher that the books don't show.

## Retrospective (M9)
1. Your score, by area.
2. Time to first value: site created to the first lot at the stitcher, in hours of your work.
3. Three things you did well. Three to do differently.
4. Add 3 lines to your onboarding checklist: one about variants, one about job work, one about losses.
5. Teach back: explain to Karthika, in one minute, how you chose the items that live on the site.
