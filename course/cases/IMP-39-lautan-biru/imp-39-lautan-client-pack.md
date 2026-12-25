# IMP-39 Lautan Biru Seafood Trading: client pack

Dojo, Black Belt (Real World), stretch case. Penang. Everything is frozen: the prawns, the lots, and sometimes the payments.
Everything here is fictional practice data: the company, people, tax numbers, phone numbers and amounts. Amounts are in Malaysian ringgit (MYR, RM) unless we say so. The exchange rates are invented.

You read this file. Don't open `imp-39-lautan-coach-notes.md`: it holds the hidden facts, curveballs and answers.

## How this case works
- **Your site:** a fresh ERPNext site on Frappe Cloud for this client only (ERPNext, **no** India Compliance). You do all the work on the site yourself.
- **Your coach:** Sensei plays the client (Siew Ling, Azlan, Puan Aisyah, and buyers in Singapore and Hong Kong). Black Belt: Sensei is only the client, until the end. In hypercare, one surprise a day.
- **Checks:** press "Check my site" in the chat. Sensei says what it wants to see: an export, a pasted report or a screenshot. Never send a password or an API key.
- **Story dates:** November and December 2026. Use the story dates on every document, not today's date. The site fills in today by itself, so watch these places:
  - Bills, receipts, payments, stock entries: change the date. On most of them you first tick "Edit Posting Date and Time".
  - Reports: set the date yourself. In the dues reports, keep "Age as on" on Report Date.
  - Stock typed in the wrong order: the site corrects the value in a job every hour. Wait for it before you compare.
  - Foreign bills: the rate comes from the internet for today. Type the rate of the story day.
  - Batches: switch on "Activate Serial / Batch No for Item" in Stock Settings before you make items.
- **Time:** about 12 hours, in 4 sittings.

## What is new here
- **Cold is part of the stock.** A lot is more than a weight and a date.
- **One product, two names,** two units, two ways to write a lot.
- **Three currencies** and a bank that takes its own rate.
- **A tax set-up that the site gets wrong** if you let it.

## The handoff from sales
- **Client:** Lautan Biru Seafood Trading Sdn Bhd, Batu Maung, Penang. Buys squid from boats and prawns from Vietnam, cleans, freezes, sells to hotels, Singapore and Hong Kong. 19 people, two cold stores. Sales about RM 6.9 million a year.
- **Now on:** two Excel files, an accountant once a month.
- **Sold:** one Frappe Cloud site with ERPNext. No per-user fees.
- **In scope:** lots with dates, cold stores, cleaning, purchases with import cost, sales in three currencies, dues, books.
- **Out of scope:** the connection to the tax office's e-invoice system, temperature sensors, export permits, payroll, any custom code by Frappe.
- **Promised date:** Tuesday 1 December 2026.

## Client brief
The boats land at five. The squid is clean by eleven and hard by night. Azlan writes the lot on the box with a marker, sometimes in Malay, sometimes in English, sometimes not. Siew Ling makes invoices in Excel, from memory. In June a hotel got a lot that was 14 months old. They were polite about it, once.

In their words:
- Siew Ling: "Singapore pays by month end, Hong Kong pays by feeling."
- Azlan: "Udang harimau is tiger prawn lah. Same same."
- Puan Aisyah: "Minus eighteen is not a wish. It is the number."

## People you will meet

| Person | Role | What they care about |
|---|---|---|
| Tan Siew Ling | Owner. Decides | Buyers who trust her lots |
| Azlan Osman | Cold stores, Project Champion | Boxes that he finds without opening ten |
| Puan Aisyah Rahim | Food safety | Dates and temperatures |
| Mr Lim | Outside accountant | One trial balance a month |

## Story calendar

| Date (2026) | What happens |
|---|---|
| Mon 16 Nov | Kickoff call (M0) |
| Tue 17 to Sat 28 Nov | A morning at the jetty, site, items, a trial lot (M1 to M4) |
| Mon 30 Nov, night | Opening (M5) |
| Tue 1 to Sat 5 Dec | Week 1 (M6) |
| Sat 5 Dec | Training and sign-off (M7) |
| Mon 7 to Fri 11 Dec | Hypercare, with a surprise a day (M8) |

## What the client sent you
Download these from the case page in the Dojo app, or from the course repo. The first one also has text copies (`imp-39-….csv`).
1. `Stock and invoices 30 November.xlsx`: stock, unpaid invoices and bills, the accountant's trial balance, names.
2. `Temperature log.xlsx`: a page from the cold rooms. **For later. Sensei tells you when.**

They are not clean. Find the problems, write them in a cleaning log, and ask the client when you need an answer. Never change a number without asking whose number it is.

**Reconcile against:** the trial balance total, stock by lot in kilos, dues in their own currency and in ringgit.

## Milestones

| # | Milestone | You are done when |
|---|---|---|
| M0 | Kickoff call | One prawn on paper, from Ca Mau to a plate in Singapore |
| M1 | Site and wizard | Country, currency, tax checked, no rounding, rooms |
| M2 | Users and roles | Azlan works with gloves |
| M3 | Items and names | One product, one name, both languages found by search |
| M4 | Trial lot | Bought, cleaned, frozen, sold in Singapore dollars. Then cancelled |
| M5 | Opening | Books and lots as on 30 Nov |
| M6 | Week 1 | A morning's squid, a container, three bills |
| M7 | Training and sign-off | Azlan finds the oldest lot in ten seconds |
| M8 | Hypercare | All support requests and surprises handled |
| M9 | Retrospective | Scored, with your checklist improved |

Checkpoints: the coach checks your site after M3, M5, M6 and M8. In Black Belt nobody tells you how it went until the end.

## Kickoff call: questions worth asking
Don't read these out like a form.
- **The lot:** who writes it, what does it mean, who reads it later?
- **The date:** frozen on, best before: which one counts for whom?
- **The rooms:** what stands where? Who looks at the thermometers?
- **The weight:** kilo or carton? Before or after cleaning?
- **Tax:** what do you put on a bill today? Which e-invoice rules hold for you?
- **The currencies:** which rate, whose bank charges?
- **Names:** how does Azlan call this?

## Scoring (100 points)
Discovery 15. Requirements and scoping 15. Configuration correctness 25. Data and reconciliation 20. Client communication and curveballs 15. Documentation and handover 10.

A critical failure caps the score at 60: an unbalanced Trial Balance, Temporary Opening not zero, a changed date or origin on a lot, or goods sold without the decision of Puan Aisyah.

## Retrospective (M9)
1. Your score, by area.
2. Time to first value: site created to first submitted document, in hours of your work.
3. Three things you did well. Three to do differently.
4. Add 3 lines to your onboarding checklist: one about cold goods, one about two languages, one about taxes in a new country.
5. Teach back: explain to Azlan what a lot number is for, in three sentences.
