# IMP-30 Aushadhalaya Pharma Distributors: client pack

Dojo, Black Belt (Real World), core case. Medicines for 12 shops: free strips, dates that end, licences that end, and batch numbers that are not alone.
Everything here is fictional practice data: the company, people, tax numbers, phone numbers and amounts.

You read this file. Don't open `imp-30-aushadhalaya-coach-notes.md`: it holds the hidden facts, curveballs and answers.

## How this case works
- **Your site:** a fresh ERPNext site on Frappe Cloud for this client only (ERPNext + India Compliance). You do all the work on the site yourself.
- **Your coach:** Sensei plays the client (Hemlata, Vinod, Mukesh, Suresh, and the shops). Black Belt: Sensei is only the client, until the end. In hypercare, one surprise a day.
- **Checks:** Sensei looks at your site, read only. You sign in yourself. Never paste a password or API key into the chat.
- **Story dates:** November and December 2026. Use the story dates on every document, not today's date. The site fills in today by itself, so watch these places:
  - Bills, receipts, payments, stock entries: change the date. On most of them you first tick "Edit Posting Date and Time".
  - Item prices: set "Valid From" to 1 Apr 2026, also as a column in an import file. Skip it, and your story bills come up with a rate of 0. The site lets you save them.
  - Reports: set the date yourself. In the dues reports, keep "Age as on" on Report Date.
  - Stock typed in the wrong order: the site corrects the value in a job every hour. Wait for it before you compare.
  - Batches: switch on "Enable Serial and Batch No for Item" in Stock Settings before you make items. Set "Pick Serial / Batch Based On" to Expiry.
- **Time:** about 18 hours, in 5 or 6 sittings.

## What is new here
- **Each strip has a batch, each batch has a last day.** A distributor who sends an expired strip is in the newspaper.
- **Schemes:** buy ten, get one free. The free strip leaves the godown, but not the bill.
- **Goods travel back:** shops return expired strips, the maker takes them back, with paper on each step.
- **A licence to buy:** a shop without a valid drug licence gets nothing.
- **No help.** Sensei is only the client. In hypercare something happens each day.

## The handoff from sales
- **Client:** Aushadhalaya Pharma Distributors, Dawa Bazar, Indore. Five companies, 22 products and 12 shops in this practice file (a real distributor has hundreds). 21 people, three salesmen, a cold room. Partnership of Hemlata and Vinod Nagar. GSTIN 23AAFFA6680B1ZV.
- **Now on:** Marg, since 2011.
- **Sold:** one Frappe Cloud site with ERPNext and India Compliance. No per-user fees.
- **In scope:** items with batches, shops with licence, schemes, sales, purchase, expired goods, claims to the makers, dues, books.
- **Out of scope:** an app for the shops, the narcotics register, delivery routes, payroll, any custom code.
- **Promised date:** Tuesday 1 December 2026. From that day, no more bills in Marg.

## Client brief
Dawa Bazar opens at ten. By noon the three salesmen have sent 60 orders by WhatsApp. By four the scooters leave. Suresh picks from memory. He knows each shelf, but not each date. Twice a year a cupboard of expired strips is counted, and half of the claims are refused, because the paper is missing.

In their words:
- Hemlata: "Margin in this trade is eight rupees in a hundred. The expired cupboard eats two of them."
- Mukesh: "The shop asks for the scheme before it asks for the price."
- Suresh: "I know my racks. Don't make me type."

## People you will meet
| Person | Role | What they care about |
|---|---|---|
| Hemlata Nagar | Owner, money. Decides | Claims that get paid |
| Vinod Nagar | Owner, companies | His five companies and their targets |
| Mukesh Yadav | First salesman | His shops, his schemes |
| Suresh Malviya | Godown | His racks |
| Kirti Joshi | Pharmacist and accounts, Project Champion | Licences, batches, the inspector |

## Story calendar
| Date (2026) | What happens |
|---|---|
| Thu 12 Nov | Kickoff call (M0) |
| Fri 13 to Sat 28 Nov | A day in the godown, site, items, shops, a trial bill (M1 to M4) |
| Mon 30 Nov, night | Opening (M5) |
| Tue 1 to Sat 5 Dec | Week 1 (M6) |
| Sat 5 Dec | Training and sign-off (M7) |
| Mon 7 to Fri 11 Dec | Hypercare, with a surprise a day (M8) |

## What the client sent you
Download these from the case page in the Dojo app, or from the course repo. Each sheet also has a text copy (`imp-30-….csv`).
- `Marg export 30 November.xlsx`: items, stock by batch, shops with licence, companies with their schemes, open bills, trial balance. (The layout is our guess at a Marg export.)

They are not clean. Find the problems, write them in a cleaning log, and ask the client when you need an answer. Never change a number without asking whose number it is.

**Reconcile against:** the trial balance total, both totals of the open bills, the stock value. And the count of batches: how many are in Marg, how many on the site, and why not the same.

## Milestones
| # | Milestone | You are done when |
|---|---|---|
| M0 | Kickoff call | The life of one strip on paper, also the sad one |
| M1 | Site and wizard | Places for good, cold and expired goods |
| M2 | Users and roles | Suresh sees batches and no money. Salesmen see their shops |
| M3 | Items, batches, shops, schemes | Every batch has one name. Every shop has a licence with a date |
| M4 | Trial bill | 25 strips with a scheme, picked by date, printed with batch and expiry. Then cancelled |
| M5 | Opening | Books, dues and batches as on 30 Nov |
| M6 | Week 1 | Five bills, a purchase with free goods, expired strips back |
| M7 | Training and sign-off | Suresh finds the right batch without his memory |
| M8 | Hypercare | All support requests and surprises handled |
| M9 | Retrospective | Scored, with your checklist improved |

Checkpoints: the coach checks your site after M3, M5, M6 and M8. In Black Belt nobody tells you how it went until the end.

## Kickoff call: questions worth asking
Don't read these out like a form.
- **A strip that ends:** what happens on that day? And 60 days before?
- **The scheme:** who pays for the free strip? Which items? Does a salesman give his own?
- **The batch number:** is it unique? Who gives it?
- **The licence:** what do you check, when, and who remembers the date?
- **Expired from a shop:** at what price do you take it back? Until when?
- **The maker:** what does he want to see before he pays a claim?
- **The cold room:** what lives there, what if the power fails?
- **The inspector:** what does he ask for when he comes?

## Scoring (100 points)
Discovery 15. Requirements and scoping 15. Configuration correctness 25. Data and reconciliation 20. Client communication and curveballs 15. Documentation and handover 10.

A critical failure caps the score at 60: an unbalanced Trial Balance, Temporary Opening not zero, an expired batch on a bill, or a bill to a shop without a valid licence.

## Retrospective (M9)
1. Your score, by area.
2. Time to first value: site created to first submitted document, in hours of your work.
3. Three things you did well. Three to do differently.
4. Add 3 lines to your onboarding checklist: one about batches, one about schemes, one about goods that come back.
5. Teach back: explain to Mukesh what a free strip costs, and who pays it.
