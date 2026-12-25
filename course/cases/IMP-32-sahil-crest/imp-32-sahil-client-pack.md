# IMP-32 Sahil Crest General Trading: client pack

Dojo, Black Belt (Real World), core case. Dubai. Dirhams at home, dollars from China, and dates that can be read two ways.
Everything here is fictional practice data: the company, people, tax numbers, phone numbers and amounts. Amounts are in dirhams (AED) unless we say so.

You read this file. Don't open `imp-32-sahil-coach-notes.md`: it holds the hidden facts, curveballs and answers.

## How this case works
- **Your site:** a fresh ERPNext site on Frappe Cloud for this client only (ERPNext, **no** India Compliance). You do all the work on the site yourself.
- **Your coach:** Sensei plays the client (Farid, Reema, Shaji, and their tax agent). Black Belt: Sensei is only the client, until the end. In hypercare, one surprise a day.
- **Checks:** Sensei looks at your site, read only. You sign in yourself. Never paste a password or API key into the chat.
- **Story dates:** 30 November to 16 December 2026. Use the story dates on every document, not today's date. The site fills in today by itself, so watch these places:
  - Bills, receipts, payments, stock entries: change the date. On most of them you first tick "Edit Posting Date and Time".
  - Reports: set the date yourself. In the dues reports, keep "Age as on" on Report Date.
  - Stock typed in the wrong order: the site corrects the value in a job every hour. Wait for it before you compare.
  - Item prices: "Valid From" 1 Jan 2026.
  - The working week is Monday to Friday. 2 and 3 December are the national holiday.
- **Time:** about 12 hours, in 4 sittings.

## What is new here
- **Another country.** Your Indian reflexes are wrong here: no GST, no HSN, no lakh. VAT is 5%, the year is the calendar year (VERIFY for this client: ask).
- **Two currencies that move together.** The dirham is tied to the dollar at 3.6725. Almost.
- **Landed cost:** freight and duty belong to the lamp, not to the expenses.
- **Questions that are not ours.** Free zones have their own tax rules. We are not tax agents.

## The handoff from sales
- **Client:** Sahil Crest General Trading LLC, Al Quoz, Dubai. Lamps and power tools for contractors and hardware shops. Nine people. Owner: Farid Rahmani. VAT number (TRN) 100913357200003.
- **Now on:** QuickBooks, and a stock sheet.
- **Sold:** one Frappe Cloud site with ERPNext. No per-user fees.
- **In scope:** customers, suppliers in dollars, stock in two places, landed cost, sales with VAT, dues, books, the numbers for the VAT return.
- **Out of scope:** filing the VAT return, tax advice, e-invoicing, payroll (WPS), a web shop, any custom code.
- **Promised date:** Tuesday 1 December 2026. (Sales didn't look at the calendar of the Emirates.)

## Client brief
Farid buys containers of lamps in China and sells them by the box to contractors who pay late. He knows his price in dollars and his price in the shop. What a lamp costs him when it stands in Al Quoz, he guesses. Reema does QuickBooks since 2021. Shaji runs the warehouse and sends photos of a whiteboard.

In their words:
- Farid: "I make 40%. Reema says 14. We both use a calculator."
- Reema: "QuickBooks says one stock, Shaji says another, the shop doesn't say."
- Shaji: "Container comes on Friday, sir. I need numbers on boxes."

## People you will meet
| Person | Role | What they care about |
|---|---|---|
| Farid Rahmani | Owner. Decides | True profit of a container |
| Reema Dsilva | Accounts, Project Champion | The VAT return without a night shift |
| Shaji Varghese | Warehouse and shop | Boxes that match |
| Ms Haddadi | Outside tax agent | Papers, and clear questions |

## Story calendar
| Date (2026) | What happens |
|---|---|
| Thu 12 Nov | Kickoff call (M0) |
| Fri 13 to Fri 27 Nov | Site, masters, a trial container (M1 to M4) |
| Mon 30 Nov, night | Opening (M5) |
| Tue 1, Fri 4, Mon 7 to Wed 9 Dec | Week 1, with the holiday in it (M6) |
| Wed 9 Dec | Training and sign-off (M7) |
| Thu 10 to Wed 16 Dec | Hypercare, with a surprise a day (M8) |

## What the client sent you
Download these from the case page in the Dojo app, or from the course repo. Each sheet also has a text copy (`imp-32-….csv`).
- `QuickBooks export.xlsx`: customers, vendors, open invoices and bills, inventory, trial balance. (The layout is our guess.)

They are not clean. Find the problems, write them in a cleaning log, and ask the client when you need an answer. Never change a number without asking whose number it is.

**Reconcile against:** the trial balance total, open invoices and bills, the inventory value. And the dollars: what do the two Chinese suppliers really get?

## Milestones
| # | Milestone | You are done when |
|---|---|---|
| M0 | Kickoff call | You know the container's way, and what you will not answer |
| M1 | Site and wizard | Country, currency, year, rounding, VAT, the emirate |
| M2 | Users and roles | Shaji sees no cost |
| M3 | Masters | Suppliers in dollars, customers with the right VAT |
| M4 | Trial container | Bill in dollars, freight, duty, cost of one lamp. Then cancelled |
| M5 | Opening | Books as on 30 Nov, in dirhams and dollars |
| M6 | Week 1 | A container, five bills, one open tax question |
| M7 | Training and sign-off | Reema reads the VAT report and finds each number |
| M8 | Hypercare | All support requests and surprises handled |
| M9 | Retrospective | Scored, with your checklist improved |

Checkpoints: the coach checks your site after M3, M5, M6 and M8. In Black Belt nobody tells you how it went until the end.

## Kickoff call: questions worth asking
Don't read these out like a form.
- **The container:** which bills come for it, from whom, when?
- **The dollars:** at which rate do you pay really?
- **The places:** what stands in the shop, what in the warehouse, what in a free zone?
- **VAT:** how often do you file? Who does it? Which customers got 0% so far, and why?
- **The year:** when does your business year start?
- **Dates:** 11/12/2026. Which day is that?
- **Holidays:** what is closed on 1 December?

## Scoring (100 points)
Discovery 15. Requirements and scoping 15. Configuration correctness 25. Data and reconciliation 20. Client communication and curveballs 15. Documentation and handover 10.

A critical failure caps the score at 60: an unbalanced Trial Balance, Temporary Opening not zero, or your own tax decision about the free zone.

## Retrospective (M9)
1. Your score, by area.
2. Time to first value: site created to first submitted document, in hours of your work.
3. Three things you did well. Three to do differently.
4. Add 3 lines to your onboarding checklist: one about a first project outside India, one about landed cost, one about tax questions.
5. Teach back: explain to Farid, in one minute, why 40% and 14% can both be true.
