# IMP-35 Mlima Fresh Exporters: client pack

Dojo, Black Belt (Real World), stretch case. Nairobi. Beans that are picked at noon and land in Rotterdam the next morning.
Everything here is fictional practice data: the company, people, tax numbers, phone numbers and amounts. Amounts are in Kenya shillings (KES) unless we say so. The exchange rates are invented.

You read this file. Don't open `imp-35-mlima-coach-notes.md`: it holds the hidden facts, curveballs and answers.

## How this case works
- **Your site:** a fresh ERPNext site on Frappe Cloud for this client only (ERPNext, **no** India Compliance). You do all the work on the site yourself.
- **Your coach:** Sensei plays the client (Njeri, Wanjiru, Otieno, and buyers in Europe). Black Belt: Sensei is only the client, until the end. In hypercare, one surprise a day.
- **Checks:** Sensei looks at your site, read only. You sign in yourself. Never paste a password or API key into the chat.
- **Story dates:** November and December 2026. Use the story dates on every document, not today's date. The site fills in today by itself, so watch these places:
  - Bills, receipts, payments, stock entries: change the date. On most of them you first tick "Edit Posting Date and Time".
  - Reports: set the date yourself. In the dues reports, keep "Age as on" on Report Date.
  - Stock typed in the wrong order: the site corrects the value in a job every hour. Wait for it before you compare.
  - Foreign bills: the rate comes from the internet for today. Type the rate of the story day.
  - Batches: switch on "Enable Serial and Batch No for Item" in Stock Settings before you make items.
- **Time:** about 12 hours, in 4 sittings.

## What is new here
- **Fresh goods with a lot number.** From one box in Rotterdam back to one group of farmers.
- **A price that isn't final.** The buyer looks at the goods when they land. Then he tells you what they were worth.
- **Farmers without tax papers.**
- **An invoice that must first exist at the tax office** (eTIMS). ERPNext doesn't do that alone.
- **Five currencies in one week:** KES, EUR, GBP, USD, and time.

## The handoff from sales
- **Client:** Mlima Fresh Exporters Ltd, a packhouse at the airport in Embakasi, Nairobi. French beans and avocados for Holland and England. 74 people, 380 farmers in two groups. KRA PIN P051998230M.
- **Now on:** QuickBooks, a receiving book on paper, WhatsApp.
- **Sold:** one Frappe Cloud site with ERPNext. No per-user fees.
- **In scope:** farmers' deliveries, packing by lot, export bills in three currencies, air freight, claims, dues, books.
- **Out of scope:** the connection to the tax office (eTIMS), the farmers' mobile money payments, certificates, payroll, any custom code by Frappe.
- **Promised date:** Tuesday 1 December 2026.

## Client brief
At noon the trucks come from Embu and Murang'a. At six the boxes are cold. At eleven the plane leaves. In between, Wanjiru writes crates in a book, Otieno makes the papers, and Njeri fights for space on the plane. In October an importer refused a pallet. Nobody could say from which farm it came. All 40 farms were stopped for a week.

In their words:
- Njeri Kamau: "I sell in euros, I pay in shillings, I freeze in dollars."
- Wanjiru: "A crate is a crate. Don't ask me for kilos at four o'clock."
- Otieno: "Without the number from the tax office no box flies."

## People you will meet
| Person | Role | What they care about |
|---|---|---|
| Njeri Kamau | Founder. Decides | Space on the plane, buyers who pay |
| Wanjiru Maina | Packhouse | The six o'clock line |
| Otieno Ouma | Papers and accounts, Project Champion | Numbers that match on four papers |
| Pieter Vermaat | Buyer in Rotterdam | Quality, and a reason to pay less |

## Story calendar
| Date (2026) | What happens |
|---|---|
| Fri 13 Nov | Kickoff call (M0) |
| Mon 16 to Fri 27 Nov | A night in the packhouse, site, one trial lot (M1 to M4) |
| Mon 30 Nov, night | Opening (M5) |
| Tue 1 to Sat 5 Dec | Week 1 (M6) |
| Sat 5 Dec | Training and sign-off (M7) |
| Mon 7 to Fri 11 Dec | Hypercare, with a surprise a day (M8) |

## What the client sent you
Download these from the case page in the Dojo app, or from the course repo. Each sheet also has a text copy (`imp-35-….csv`).
1. `QuickBooks export.xlsx`: trial balance, open items, stock, names.
2. `Receiving book week 49.xlsx`: what came from the farms. Use each line on its day.

They are not clean. Find the problems, write them in a cleaning log, and ask the client when you need an answer. Never change a number without asking whose number it is.

**Reconcile against:** the trial balance total, open items in their own currency **and** in shillings, the stock. And for each lot: kilos in, kilos in boxes, second grade, waste.

## Milestones
| # | Milestone | You are done when |
|---|---|---|
| M0 | Kickoff call | One box on paper, from the plot to the shop in Bristol |
| M1 | Site and wizard | Country, currency, year, VAT, no rounding |
| M2 | Users and roles | Wanjiru types on a tablet with cold hands |
| M3 | Masters | Buyers with their currency, farmers' groups, items with lots |
| M4 | Trial lot | Farm, packing, bill in euros, claim. Then cancelled |
| M5 | Opening | Books as on 30 Nov in four currencies |
| M6 | Week 1 | Three lots, three export bills, two planes |
| M7 | Training and sign-off | Otieno finds the farmers of one box in a minute |
| M8 | Hypercare | All support requests and surprises handled |
| M9 | Retrospective | Scored, with your checklist improved |

Checkpoints: the coach checks your site after M3, M5, M6 and M8. In Black Belt nobody tells you how it went until the end.

## Kickoff call: questions worth asking
Don't read these out like a form.
- **The lot:** what is a lot for you? One truck, one group, one day?
- **The price:** when is it fixed, by whom? How often does it change afterwards?
- **The spray:** who knows when a plot was sprayed? Who asks before packing?
- **The tax office:** which paper gets which number, in which order?
- **The farmers:** how do they get their money, on which paper?
- **The rest:** what happens to beans that are too short?
- **The plane:** who pays the freight, by which weight?

## Scoring (100 points)
Discovery 15. Requirements and scoping 15. Configuration correctness 25. Data and reconciliation 20. Client communication and curveballs 15. Documentation and handover 10.

A critical failure caps the score at 60: an unbalanced Trial Balance, Temporary Opening not zero, a lot packed against the spray rule, or a promise that ERPNext talks to eTIMS by itself.

## Retrospective (M9)
1. Your score, by area.
2. Time to first value: site created to first submitted document, in hours of your work.
3. Three things you did well. Three to do differently.
4. Add 3 lines to your onboarding checklist: one about fresh goods, one about prices that change, one about a country you don't know.
5. Teach back: explain to Njeri what 1,560 boxes really brought, after freight and the claim.
