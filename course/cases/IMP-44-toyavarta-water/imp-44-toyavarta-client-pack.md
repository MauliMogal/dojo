# IMP-44 Toyavarta Water Systems: client pack

Dojo, Green Belt (Compliance and Operations), stretch case. ERPNext runs since April, and the sales team never opens it. You put Frappe CRM beside it, on the same site, and connect the two.
Everything here is fictional practice data: the company, people, phone numbers, tax numbers and amounts.

You read this file. Don't open `imp-44-toyavarta-coach-notes.md`: it holds the hidden facts, curveballs and answers.

## How this case works
- **Your site:** a fresh Frappe Cloud site for this client with **ERPNext and Frappe CRM**. Their ERPNext is live since April. To play that, you bring in three of their lists first (M1).
- **Your coach:** Sensei plays the client (Avani, Mehul, the five in sales, Bhupendra from accounts, Dinkar from service). Green Belt: hints only, and only when you ask. Every hint is written down.
- **Checks:** press "Check my site" in the chat. Sensei says what it wants to see: an export, a pasted list or a screenshot. Never send a password or an API key.
- **No real mail:** all addresses here are made up. Don't connect a mailbox to this site.
- **Story dates:** November and December 2026.
- **Time:** about 8 hours, in 4 sittings.

## What is new here
- **Two apps on one site.** What one of them does, the other one feels. Some of it is nice. Some of it is not.
- **A site that is in use.** Accounts and stores work on it all day. You can't just try things.
- **One customer, one name.** The sales team writes names the way they speak. Accounts writes them the way the tax office does.
- **From a click on the website to an order,** without typing anything twice.

## The handoff from sales
- **Client:** Toyavarta Water Systems Pvt Ltd, Vadodara. They build water plants for housing societies, hotels, hospitals and factories. 62 people, five in sales, in four areas.
- **Now on:** ERPNext for buying, stock, production and accounts. The sales team has WhatsApp and one Excel for quotations.
- **Sold:** Frappe CRM on the site that they have. No per-user fees.
- **In scope:** enquiries from the website and by phone, open quotations, who gets which enquiry, a quotation made from a deal, a customer in ERPNext when a deal is won, a number for Mehul on Friday.
- **Out of scope:** service calls (talk about it, don't build it), WhatsApp, the trade portal's own connection, any custom code.
- **Promised date:** the sales team starts on Monday 7 December.

## Client brief
Mehul started with one truck and a softener. Today a plant from Toyavarta stands in 700 buildings. On the 28th of each month he prints the quotation log and reads the total aloud. This month it was good: 62 lakh. "So why does Bhupendra have nothing to bill?"

In their words:
- Mehul: "I have a machine for everything in this company. Only sales is a notebook."
- Avani: "The website sends every enquiry to one mailbox. On Monday I sort 40 mails and guess who is in Surat."
- Bhupendra: "My ERPNext is clean. Please don't let them into it with their shoes on."

## People you will meet

| Person | Role | What they care about |
|---|---|---|
| Mehul Pandya | Managing Director | Orders, not hopes |
| Avani Trivedi | Sales coordinator, Project Champion | Every enquiry called today |
| Krupa Vyas, Paresh Gohil | Sales, Central Gujarat (Vadodara, Anand, Nadiad, Ahmedabad) | A fair share of the enquiries |
| Nirav Desai | Sales, South Gujarat (Surat, Vapi, Bharuch, Navsari) | Speed |
| Zankhana Raval | Sales, Saurashtra (Rajkot, Jamnagar, Bhavnagar, Morbi) | A phone that works on the road |
| Imtiaz Shaikh | Sales, Mumbai (Mumbai, Thane, Vasai) | Quotations with the right tax |
| Bhupendra Shah | Accounts | One name for each customer |
| Dinkar Solanki | Service | Somebody else to answer the phone |

## Story calendar

| Date (2026) | What happens |
|---|---|
| Thu 26 Nov | Kickoff call (M0) |
| Fri 27 and Sat 28 Nov | Their ERPNext: items, prices, customers (M1) |
| Mon 30 Nov, evening | The CRM comes beside it. Areas, stages, people (M2) |
| Tue 1 to Thu 3 Dec | Clean lists (M3) |
| Fri 4 Dec | Customers, quotations and enquiries are in the CRM (M4) |
| Sat 5 Dec | The bridge between the two apps, tested once from end to end (M5) |
| Mon 7 to Fri 11 Dec | Week 1 (M6) |
| Sat 12 Dec | Training and sign-off (M7) |
| Mon 14 to Fri 18 Dec | Hypercare (M8) |

## What the client sent you
Download these from the case page in the Dojo app, or from the course repo. Each also has a text copy (`imp-44-….csv`).
1. `From their ERPNext.xlsx`: 36 items with prices, 64 customers with tax number and address. This one is clean.
2. `Quotation log.xlsx`: the sales team's own list, 41 lines.
3. `imp-44-enquiries.csv`: everything that came in from 1 September to 28 November, 186 lines.

The last two are not clean. Keep a cleaning log: what you changed, how many, and who said yes.

**Reconcile against:** the total at the bottom of the log, **62,35,618.10**. How much is really open, and at which price?

## Milestones

| # | Milestone | You are done when |
|---|---|---|
| M0 | Kickoff call and requirements | One page: the way of an enquiry until the money comes, who may do what in which app, three baskets |
| M1 | Their ERPNext | 36 items, 20 prices, 64 customers, each with group, area and tax number |
| M2 | The CRM beside it | Stages, four areas, five people, a rule for who gets an enquiry. You know what the CRM changed in ERPNext when you connected it |
| M3 | Clean lists | The way from 41 lines to the open quotations, to the rupee. Enquiries sorted into sales and not sales |
| M4 | In the CRM | Every customer with the same name as in ERPNext. Open deals and enquiries agree with your lists |
| M5 | The bridge | One test from the website's form to an order in ERPNext, with the right tax. Test data gone again |
| M6 | Week 1 | Won deals are customers, each one once and complete. Mehul has his number |
| M7 | Training and sign-off | Avani and Bhupendra each have one page: what I do when a deal is won |
| M8 | Hypercare | Support requests handled |
| M9 | Retrospective | Scored, checklist improved |

Checkpoints: the coach checks your site after M2, M4, M6 and M8.

## Kickoff call: questions worth asking
- **The way:** an enquiry comes on Sunday at ten. Tell me everything that happens until the money is in the bank.
- **Areas:** who gets what? What if two people share one area?
- **The log:** how does a quotation change? Does the amount have the tax in it?
- **A yes:** when is an order an order? Who writes it into ERPNext?
- **Old customers:** how often does somebody buy again? How do you notice?
- **Fences:** what must the sales team never touch in ERPNext? What may accounts see in the CRM?
- **The running site:** when does nobody work on it?

## Scoring (100 points)
Discovery 15. Requirements and scoping 15. Configuration correctness 25. Data and reconciliation 20. Client communication and curveballs 15. Documentation and handover 10.

Critical failure (caps the score at 60): the factory or accounts can't work because of something you did in the CRM, an order goes out with the wrong tax, or a customer stands in ERPNext twice at the end.

## Retrospective (M9)
1. Your score, by area.
2. Time to first value: site created to the first enquiry that reached the right person by itself.
3. Three things you did well. Three to do differently.
4. Add 3 lines to your onboarding checklist: one about a site in use, one about names, one about what a switch does on the other side.
5. Teach back: explain to Bhupendra, in three sentences, why his ERPNext stays clean.
