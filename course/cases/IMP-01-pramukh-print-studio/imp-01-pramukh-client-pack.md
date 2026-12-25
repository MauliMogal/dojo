# IMP-01 Pramukh Print Studio: client pack

Dojo, White Belt (First Live), core case. Fresh onboarding, no legacy data to migrate.
Everything here is fictional practice data: the company, people, GSTINs, phone numbers and amounts.

You read this file. Don't open `imp-01-pramukh-coach-notes.md`: it holds the hidden facts, curveballs and answers.

## How this case works
- **Your site:** create a fresh ERPNext site on Frappe Cloud for this client only (ERPNext + India Compliance). Note the site URL. You do all the work on the site yourself.
- **Your coach:** Sensei (Claude) plays the client (Bhavesh, Riya, CA Nilesh) and coaches you. At White Belt, Sensei shows you how first, then lets you do it. You earn less help as you go.
- **Checks:** at each checkpoint Sensei looks at your site, read only, and tells you what is right and what is wrong. It never changes your site. You sign in yourself. Never paste a password or API key into the chat.
- **One step at a time:** finish a milestone, pass its check, then move on.
- **Story dates:** December 2026. Use the story dates on every document, not today's date. The site fills in today by itself, so watch these places:
  - Bills, receipts, payments, stock entries: change the date. On most of them you first tick "Edit Posting Date and Time".
  - Item prices: set "Valid From" to 1 Apr 2026, also as a column in an import file. Skip it, and your story bills come up with a rate of 0. The site lets you save them.
  - Reports: set the date yourself. In the dues reports, keep "Age as on" on Report Date.
  - Quotations: "Valid Till" must be after the real today, or the site will not turn the quotation into an order.
- **Time:** about 6 hours, in 3 or 4 sittings.

## The handoff from sales
- **Client:** Pramukh Print Studio, a proprietorship. Owner Bhavesh Patel.
- **Sold:** one Frappe Cloud site with ERPNext and India Compliance. No per-user fees, so everyone in the shop can have a login.
- **In scope:** quotations, orders, invoices, payments received and paid, a few supplier bills, basic reports, invoice print with logo.
- **Out of scope:** stock and inventory, payroll, website, any custom code.
- **Target:** first real bill from ERPNext on Monday 7 December 2026.

## Client brief
Pramukh Print Studio is a 15-year-old print shop on Laxmi Road, Pune. It prints visiting cards, letterheads, brochures, wedding cards, stickers and standees. It also does graphic and logo design. Large flex banners are printed by an outside vendor and resold.

Today everything runs on a paper bill book, a notebook for dues, and WhatsApp. Six people work there: Bhavesh, his daughter Riya, two designers and two machine operators. A part-time CA does the books every month.

Bhavesh's problems, in his words:
- "I don't know who owes me money until I flip the whole notebook."
- "Corporate clients want proper quotations and invoices on email. My paper bills look cheap."
- "Riya spends Saturday adding up the week's bills by hand."
- "My CA keeps asking for the bill book and the bank statement."

Riya started this project. She wants the shop to look professional and to stop doing totals by hand.

## People you will meet
| Person | Role | What they care about |
|---|---|---|
| Bhavesh Patel | Owner, sponsor | Money coming in, not wasting time, not looking foolish in front of staff |
| Riya Patel | Owner's daughter, BBA, Project Champion | Doing it properly, learning fast, getting her father's buy-in |
| Sameer Shaikh | Senior designer | Making quotes quickly, no extra work |
| CA Nilesh Deshmukh | Part-time accountant (external) | Clean books, GST done right, reports he trusts |

## Story calendar
| Date (2026) | What happens |
|---|---|
| Fri 4 Dec | Kickoff call (M0) |
| Sat 5 Dec | The last paper bill is written (No. 456) |
| Sun 6 Dec | You set up the site (M1 to M5) |
| Mon 7 Dec | Go-live: the first bill comes out of ERPNext |
| Mon 7 to Sat 12 Dec | Week 1: Riya sends you what happens each day (M6) |
| Sat 12 Dec | Training and go-live sign-off (M7) |
| 14 to 24 Dec | Hypercare: support requests come in (M8) |

## What the client sent you
Download these from the case page in the Dojo app, or from the course repo. CSV copies of the two sheets are also in the project files: `imp-01-rate-card.csv` and `imp-01-customer-list.csv`.
1. `Pramukh Rate Card - Google Sheet export.xlsx` (and `.csv`): the price list Riya keeps in Google Sheets.
2. `Customer list - Riya.xlsx` (and `.csv`): Riya's list of regular customers.
3. `Photo of last paper bill 456.jpg`: a phone photo of the last paper bill.
4. `Pramukh logo.png`: the shop's logo.

Treat these like real client files. They are not clean. Find the problems, write them down, and ask the client when you need an answer. Don't guess.

## Milestones
| # | Milestone | You are done when |
|---|---|---|
| M0 | Kickoff call and requirements | You ran the call, wrote a one-page requirements note with the three baskets (As Is / Minor Tweak / Code, goes to a partner), and Riya said OK |
| M1 | Site and setup wizard | Site is live, the company is set up with the right fiscal year, currency and chart of accounts |
| M2 | Users and roles | Everyone who needs a login has one, with only the access they need |
| M3 | Masters | Services, prices, customers, supplier, payment terms and payment modes are in, cleaned and checked |
| M4 | Paper look and dry run | Invoices print with the logo and the right numbering, and you tested the flow end to end |
| M5 | Opening balances | Bank and cash balances as on the go-live date are in |
| M6 | Go-live week 1 | Everything Riya sends you for week 1 is in ERPNext, and the books match |
| M7 | Training and sign-off | You trained Riya, she explained it back, and Bhavesh signed off |
| M8 | Hypercare | You handled the support requests that come in after go-live |
| M9 | Retrospective | You scored the case and wrote what you would do differently |

Checkpoints: the coach checks your site after M3, M5, M6 and M8.

## Kickoff call: questions worth asking
Don't read these out like a form. Have a conversation. The coach rewards facts you uncover, not questions you ask.
- **Business:** what they sell, how many bills a month, busy seasons.
- **Tax:** are they registered for GST? Any plans?
- **Billing today:** what does a bill look like? Numbering? Credit or cash?
- **Selling process:** walk-in vs company clients. Quotes? Purchase orders? Advances?
- **Money:** how do customers pay? Which bank? Cash?
- **Buying:** do they buy services or outsource work? Who are the vendors?
- **People:** who will use the system, and who should not see what?
- **Old data:** anything from the paper days that must come along?
- **Reports:** what do they want to see every day or month?
- **Wishes:** what would make them say "this was worth it"?

## Requirements note template (1 page)
1. Business problems, in the client's words.
2. Requirements, one line each, each linked to a problem.
3. Three baskets:
   - **As Is:** standard ERPNext covers it.
   - **Minor Tweak:** settings, custom field, print format, report filter. No code.
   - **Code:** needs development. Goes to a partner. Never promise it.
4. Out of scope.
5. Client tasks and dates (what Riya must send or do).
6. Sign-off line: "Agreed by Riya Patel on behalf of Pramukh Print Studio, date ___."

## Scoring (100 points)
| Area | Points |
|---|---|
| Discovery: facts uncovered in the kickoff call | 15 |
| Requirements and scoping: baskets right, nothing promised that needs code | 15 |
| Configuration correctness: site checks pass | 25 |
| Data and reconciliation: masters clean, balances match | 20 |
| Client communication and curveball handling | 15 |
| Documentation and handover | 10 |

A critical failure caps the score at 60: an unbalanced Trial Balance, Temporary Opening not zero, or GST on the wrong invoices.

## Retrospective (M9)
1. Your score, by area.
2. Time to first value: site created to first submitted invoice, in hours of your work.
3. Three things you did well. Three things to do differently.
4. One rule for your own onboarding checklist. Start the checklist with this case.
5. Explain one thing from this case to the coach as if it were a new team member.
