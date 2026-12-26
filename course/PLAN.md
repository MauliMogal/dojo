# Dojo: the course plan

Dojo is an implementation-first course for Frappe onboarding. You learn by taking fictional clients live on real Frappe Cloud sites, with Sensei (Claude) as coach and client.

- **Runs:** Saturday 26 Dec 2026 to Wednesday 31 Mar 2027.
- **Built for:** Mauli Mogal, Onboarding at Frappe. Written so any new onboarding hire could take it.
- **Scope:** implementation only. Leadership is practised elsewhere.
- **Design rule:** there are more cases than anyone can finish. Core cases first, stretch cases when ahead. Finishing 60 to 70% of a hard course beats finishing 100% of an easy one.

## The words

| Word | Meaning |
|---|---|
| **Belt** | A level: White, Yellow, Green, Brown, Black |
| **Case** | One practice implementation for a fictional client, on its own Frappe Cloud site |
| **Kata** | A 10-minute drill: a support ticket, a "where would you look?", a quick fix. Daily |
| **Randori** | A 15-minute unscripted client conversation, no site: discovery, objections, scope creep, an angry owner, a training question |
| **Grading** | The test at the end of each belt: an unseen case, solo, scored. No grading, no belt |
| **Library** | The original 161 stations, 125 tickets and the Kranti Motors company. Used for drills and lookups |

## Phases

| Phase | Dates | Belt | Hours | Goal |
|---|---|---|---|---|
| 1 | Sat 26 to Sun 27 Dec | White | 21, in two full days | White Belt earned |
| 2 | Mon 28 Dec to Sun 24 Jan | Yellow | 61 | Yellow Belt earned |
| 3 | Mon 25 Jan to Sun 7 Feb | Green | 41 | Green Belt earned |
| 4 | Mon 8 Feb to Sun 28 Feb | Brown | 64 | Brown Belt earned |
| 5 | Mon 1 Mar to Wed 31 Mar | Black | 91 | Black Belt grading passed |

Core work: about 278 hours. Everything including stretch cases: about 570 hours. So core is a little less than half of the whole course.

278 hours in 96 days is about 20 hours a week: up to 2 hours on an office day, 5 to 7 on a weekend day. Kata and randori come on top, 10 and 15 minutes. If that is too much, take a later end date. Don't skip a grading.

## The calendar

A date for every client that counts, and for every grading. Dojo works it out from the hours: a weekend day counts for 7 hours and a weekday for 2. It shows the same dates on the page Clients. Change the start or the end under Settings, and all dates move along. A wedding, a trip or a free week goes there too, with the hours you have on those days.

<!-- calendar: written by scripts/build.py -->

| Done by | Client | App | Hours | Belt |
|---|---|---|---|---|
| Sat 26 Dec | IMP-01 Pramukh Print Studio | ERPNext | 6 | White |
| Sun 27 Dec | IMP-02 Rasvanti Kitchenware Traders | ERPNext | 8 | White |
| Sun 27 Dec | IMP-03 Mitravan Interiors | CRM | 5 | White |
| Sun 27 Dec | **White Belt grading** | ERPNext | 2 | White |
| Thu 31 Dec | IMP-04 Zaltrix Cloudware | Helpdesk | 5 | Yellow |
| Sun 3 Jan | IMP-05 Tarangini Day Care | HR | 7 | Yellow |
| Sat 9 Jan | IMP-07 Bhavyam Electricals Distributors | ERPNext | 10 | Yellow |
| Sun 10 Jan | IMP-08 Tantuvika Handloom Boutique | ERPNext | 8 | Yellow |
| Sat 16 Jan | IMP-09 Ekansh Pipes and Fittings | ERPNext | 10 | Yellow |
| Thu 21 Jan | IMP-11 Saptak Digital Agency | ERPNext | 10 | Yellow |
| Sun 24 Jan | IMP-41 Sukshmadarsh Scientific | CRM | 8 | Yellow |
| Sun 24 Jan | **Yellow Belt grading** | ERPNext | 3 | Yellow |
| Sat 30 Jan | IMP-15 Dhanvarsha Agro Inputs | ERPNext | 14 | Green |
| Thu 4 Feb | IMP-16 Prabal Security Services | HR | 12 | Green |
| Sun 7 Feb | IMP-17 Zestora Naturals | ERPNext | 12 | Green |
| Sun 7 Feb | **Green Belt grading** | ERPNext | 3 | Green |
| Sat 13 Feb | IMP-21 Kinetik Fabricators | ERPNext | 15 | Brown |
| Fri 19 Feb | IMP-23 Precisia Auto Components | ERPNext | 15 | Brown |
| Wed 24 Feb | IMP-24 Trivikram Group | ERPNext | 18 | Brown |
| Sun 28 Feb | IMP-46 Dhatuvega Pressings | HR | 12 | Brown |
| Sun 28 Feb | **Brown Belt grading** | ERPNext | 4 | Brown |
| Sat 6 Mar | IMP-29 Nirmiti Ceramics | ERPNext | 15 | Black |
| Sat 13 Mar | IMP-30 Aushadhalaya Pharma Distributors | ERPNext | 18 | Black |
| Wed 17 Mar | IMP-31 Vistarak Packaging | ERPNext | 18 | Black |
| Sun 21 Mar | IMP-32 Sahil Crest General Trading | ERPNext | 12 | Black |
| Wed 24 Mar | IMP-33 Suvarnabhoomi Foods | ERPNext | 10 | Black |
| Sat 27 Mar | IMP-50 Urdhvagati Elevators | CRM | 8 | Black |
| Sun 28 Mar | **Black Belt grading** | ERPNext | 10 | Black |

<!-- /calendar -->

- The White Belt grading only tests ERPNext, so it comes after three clients.
- A grading is always on a Sunday. The last one is on 28 March. The three days after it are free, for whatever slipped.
- Faster than the plan? Go on with the next client. Slower? Leave out stretch clients first, never the grading.

**Four apps.** ERPNext is the main road. Frappe HR is part of it: from Yellow on, every belt has an HR client. The first Frappe CRM client is in White, the first Helpdesk client in Yellow, and every later belt has one of each. The column App says which one. In Dojo you can filter by app.

## Daily rhythm
- **Full day** (holidays, weekends): kata in the morning; two case blocks of 3 to 4 hours; a randori in the evening; a 10-minute note on what you learned.
- **Office day:** 1.5 to 2.5 hours: kata, then one milestone or the day's client messages; randori every other day.
- **Days with family or on the road:** kata, randori, or an hour of cleaning a client's files. The first two work on a phone. A day without practice is fine too.

## Rules
- **Belt gates:** all core cases of the belt scored, average 75 or more, no critical failure, then pass the grading with 75 or more. If time runs short, skip stretch cases, never the grading.
- **When something goes wrong:** a grading that is not passed gets a second try: another unseen client of the same belt, alone and without hints (the plan names it below each belt). A critical failure is repaired: fix it on the site, prove it, and explain it. Then the score counts without the cap. An average under 75 goes up with a stretch case: a better score there takes the place of the weakest core score.
- **Coach fading:** White: Sensei shows, then coaches. Yellow: coaches. Green: hints only. Brown: client only, review after. Black: client only, plus surprise incidents. The first client in a new app is always shown first, whatever the belt.
- **Every case has:** at least 3 curveballs, 5 to 8 hypercare tickets after go-live, a retrospective and a score.
- **Scoring:** 100 points: Discovery 15, Requirements and scoping 15, Configuration correctness 25, Data and reconciliation 20, Client communication and curveballs 15, Documentation and handover 10. A critical failure (unbalanced Trial Balance, Temporary Opening not zero, wrong GST) caps the score at 60.
- **Real feeds the sim:** after a real onboarding, describe it. Sensei builds a case like it with new names and no customer data. It replaces a stretch case of the same kind.
- **Score your real onboardings** with the same rubric from January. No customer data stored, only the score and one lesson.

## The catalogue: 51 cases and 5 gradings
Names are fictional. Every name gets a web search before its case is built. Hours are estimates.

### White Belt: First Live (fresh, no legacy data). Phase 1

| ID | Client | What it teaches | Client's data | Type | Hours | App |
|---|---|---|---|---|---|---|
| IMP-01 | Pramukh Print Studio, Pune print shop | Setup wizard, service items, quotation to invoice to payment, advances, numbering from paper, credit note, TDS deduction, GST | Google Sheet rate card, customer list, photo of paper bill | Core (built) | 6 | ERPNext |
| IMP-02 | Rasvanti Kitchenware Traders, Indore | Stock items, 2 warehouses, box and piece, purchase to sale, IGST for an out-of-state customer, reorder levels | Supplier price list PDF-style sheet, WhatsApp orders | Core (built) | 8 | ERPNext |
| IMP-03 | Mitravan Interiors, Mumbai | Frappe CRM only: lead sources, deal stages, email templates, assignment | Instagram lead export | Core (built) | 5 | CRM |
| IMP-06 | Kesarvan Cafe and Bakery, Kochi | POS, simple BOMs for bakes, restaurant GST | Menu card photo, recipe notes | Stretch (built) | 7 | ERPNext |
| GR-W | White Belt grading | Unseen fresh setup, solo | | Grading (built) | 2 | ERPNext |

**Second try, if the grading is not passed:** IMP-06 Kesarvan Cafe and Bakery, alone and without hints.

### Yellow Belt: New Apps, Small Migrations (masters and opening balances). Phase 2

| ID | Client | What it teaches | Client's data | Type | Hours | App |
|---|---|---|---|---|---|---|
| IMP-04 | Zaltrix Cloudware, Hyderabad | Helpdesk only: email account, teams, SLAs with holidays, canned replies, knowledge base | Old support mailbox sample | Core (built) | 5 | Helpdesk |
| IMP-05 | Tarangini Day Care, Ahmedabad | Frappe HR basics: holidays, leave, attendance, simple payroll, PF and Gujarat PT | Staff register in Excel | Core (built) | 7 | HR |
| IMP-07 | Bhavyam Electricals Distributors, Nagpur | Tally to ERPNext with Data Import: ledgers, bill-wise opening, trial balance, stock; mid-year cutover | Tally List of Ledgers, Bills Receivable and Payable, Trial Balance, Stock Summary | Core (built) | 10 | ERPNext |
| IMP-08 | Tantuvika Handloom Boutique, Jaipur | Item variants, POS, cleaning size and colour names | Multi-tab Google Sheet of stock | Core (built) | 8 | ERPNext |
| IMP-09 | Ekansh Pipes and Fittings, Ludhiana | Busy to ERPNext: codes that live in one man's fingers, negative stock | Busy item, account and outstanding exports (layout guessed) | Core (built) | 10 | ERPNext |
| IMP-10 | Arogyadhan Medicals, Nashik | Batches and expiry, POS for a pharmacy, missing purchase rates | Marg batch stock and party list | Stretch (built) | 10 | ERPNext |
| IMP-11 | Saptak Digital Agency, Pune | Zoho Books to ERPNext, projects and timesheets, USD invoices, retainers | Zoho customer, invoice and item CSVs (layout guessed) | Core (built) | 10 | ERPNext |
| IMP-12 | Vajrabandh Hardware, Aurangabad | Tally Migrator app with a Masters XML; compare with IMP-07 | Tally Masters XML plus reports | Stretch (built) | 8 | ERPNext |
| IMP-13 | Prakashpath Education Trust, Pune | NGO: donors, cost centres per project, FCRA bank, 80G receipts | Excel donor list | Stretch (built) | 8 | ERPNext |
| IMP-14 | Vidyankur Public School, Satara | Fee structures, instalments, late fees, sibling discount | Excel fee register | Stretch (built) | 8 | ERPNext |
| IMP-40 | Taralipi Software, Kochi and Pune | Frappe HR without payroll: leave rules, balances in mid-year, closed days in two states, work from home, expenses and advances, the year end | Leave tracker in Excel, chat messages | Stretch (built) | 8 | HR |
| IMP-41 | Sukshmadarsh Scientific, Ambala | A move from another cloud CRM: companies, people, 194 deals of a year with the right dates, enquiries, notes, who sees what, a forecast that holds | Five CSV files from the old tool | Core (built) | 8 | CRM |
| IMP-42 | Pavanika Home Appliances, Rajkot | Helpdesk for customers who only have a phone: 418 register lines, which calls are really open, extra fields, warranty, a promise with a lunch break, a help page | Excel service register | Stretch (built) | 6 | Helpdesk |
| GR-Y | Yellow Belt grading | Unseen small migration, solo | | Grading (built) | 3 | ERPNext |

**Second try, if the grading is not passed:** IMP-10 Arogyadhan Medicals, alone and without hints. After that: IMP-13, IMP-14.

### Green Belt: Compliance and Operations. Phase 3

| ID | Client | What it teaches | Client's data | Type | Hours | App |
|---|---|---|---|---|---|---|
| IMP-15 | Dhanvarsha Agro Inputs, Rajkot | Full Tally migration, e-invoice and e-way bill in sandbox, batches, invalid GSTINs | Full Tally export set | Core (built) | 14 | ERPNext |
| IMP-16 | Prabal Security Services, Pune | Frappe HR and India payroll for 450 staff, mid-year start with YTD figures, two PT states | Excel payroll register | Core (built) | 12 | HR |
| IMP-17 | Zestora Naturals, Bengaluru | D2C: Shopify orders, marketplace returns, second GSTIN mid-project | Zoho Inventory export, Shopify order CSV | Core (built) | 12 | ERPNext |
| IMP-18 | Annapurti Mini Marts, Kolhapur | 4 stores on POS, central warehouse, barcodes, cash shortages | Busy POS export | Stretch (built) | 10 | ERPNext |
| IMP-19 | Dentiva Dental Clinics, Bengaluru | Clinic billing, consumables stock, HR, per-doctor revenue | Excel appointment and billing sheet | Stretch (built) | 12 | ERPNext |
| IMP-20 | Vayuveg Transport Co., Surat | Trip sheets, vehicles as assets, freight billing, GTA GST (verify) | Trip-sheet Excel | Stretch (built) | 10 | ERPNext |
| IMP-43 | Sagarvela Resort, Alibag | Hiring for an opening: 62 people in five weeks, openings, a careers page, interviews, offers, onboarding tasks, from applicant to employee | Applicants from three sources, hiring plan | Stretch (built) | 8 | HR |
| IMP-44 | Toyavarta Water Systems, Vadodara | Frappe CRM beside a running ERPNext: items as products, a won deal becomes a customer, a quotation with the right tax, a form for the website, areas, rights in two apps | Lists from their ERPNext, quotation log, enquiries | Stretch (built) | 8 | CRM |
| IMP-45 | Shvasadhara Medical Systems, Chennai | Helpdesk beside a running ERPNext: contracts with three promises, nights and holidays, machines by serial number, the hospital's own page, a call at night | Contract list, service book with 239 calls, people of 38 hospitals | Stretch (built) | 8 | Helpdesk |
| GR-G | Green Belt grading | Unseen compliance case, solo | | Grading (built) | 3 | ERPNext |

**Second try, if the grading is not passed:** IMP-20 Vayuveg Transport Co., alone and without hints. After that: IMP-18, IMP-19.

### Brown Belt: Manufacturing and Complex. Phase 4

| ID | Client | What it teaches | Client's data | Type | Hours | App |
|---|---|---|---|---|---|---|
| IMP-21 | Kinetik Fabricators, Pune | BOMs, work orders, scrap, kg vs pieces | Tally plus Excel BOMs | Core (built) | 15 | ERPNext |
| IMP-22 | Rangreza Apparels, Tiruppur | Variant explosion (2,000 SKUs), stitching job work, short returns | Tally plus size-colour sheet | Stretch (built) | 15 | ERPNext |
| IMP-23 | Precisia Auto Components, Chakan | Subcontracting (plating), ITC-04, scrap returned | Tally plus job-work register | Core (built) | 15 | ERPNext |
| IMP-24 | Trivikram Group, Nashik | 3 companies, 3 Tally companies, inter-company balances, consolidation | 3 Tally export sets | Core (built) | 18 | ERPNext |
| IMP-25 | Ksheera Valley Milk Producers, Anand | Process manufacturing, batches, short shelf life, route deliveries | Daily collection sheets | Stretch (built) | 14 | ERPNext |
| IMP-26 | Ksharam Specialty Chemicals, Vapi | Quality inspection, by-products, job work inward, every kilo found again by its batch | Tally plus QC register | Stretch (built) | 18 | ERPNext |
| IMP-27 | Shilpanjali Infra Builders, Nashik | Projects, cost centres, material requests, RA bills, retention | Site stock sheets | Stretch (built) | 14 | ERPNext |
| IMP-28 | Kashida Handicraft Exports, Moradabad | USD and EUR, LUT exports, packing list, exchange gain or loss | Tally plus buyer POs | Stretch (built) | 12 | ERPNext |
| IMP-46 | Dhatuvega Pressings, Faridabad | Shifts that rotate, punches from the gate, overtime, a daily wage on 26 days, payroll for 142 workers | Punch file from the machine, overtime register, wage sheet | Core (built) | 12 | HR |
| IMP-47 | Kalpavidya Animation Academy, Hyderabad | A CRM for six counsellors: 6,444 rows become 3,480 families, one phone number only once, leads in turn, who is away, who leaves, a file every morning, what a student costs | Three portal files, six sheets, fee register | Stretch (built) | 8 | CRM |
| IMP-48 | Suryavarta Hospitals, Nagpur | An internal helpdesk: IT, HR, facility and biomedical behind one form, closed teams, ward logins, the team filled in by a flow, problems that nobody wants, honesty about who can see what | Mailbox, register, Excel, 214 people | Stretch (built) | 7 | Helpdesk |
| GR-B | Brown Belt grading | Unseen manufacturing case, solo | | Grading (built) | 4 | ERPNext |

**Second try, if the grading is not passed:** IMP-25 Ksheera Valley Milk Producers, alone and without hints. After that: IMP-22, IMP-28.

### Black Belt: Real World. Phase 5

| ID | Client | What it teaches | Client's data | Type | Hours | App |
|---|---|---|---|---|---|---|
| IMP-29 | Nirmiti Ceramics, Morbi | Rescue a half-built site: find out what is wrong, then decide: repair it or start again | An existing messy site (built from a script) | Core (built) | 15 | ERPNext |
| IMP-30 | Aushadhalaya Pharma Distributors, Indore | Marg distributor: schemes, near-expiry returns, drug licences, batches | Marg exports | Core (built) | 18 | ERPNext |
| IMP-31 | Vistarak Packaging, Daman | SAP Business One to ERPNext, 200 users, "we want 8 years of history", user tests with a power user | SAP B1 exports | Core (built) | 18 | ERPNext |
| IMP-32 | Sahil Crest General Trading, Dubai | UAE VAT, AED and USD, QuickBooks export, goods in a free zone | QuickBooks exports (layout guessed) | Core (built) | 12 | ERPNext |
| IMP-33 | Suvarnabhoomi Foods, 6 plants | Enterprise scoping: fit-gap in three baskets and a partner handoff document | Requirement workshops (role-play) | Core (built) | 10 | ERPNext |
| IMP-34 | Ushmak Boilers, Coimbatore | Engineer-to-order, milestone billing, a promise that sales made | Excel project plan | Stretch (built) | 15 | ERPNext |
| IMP-35 | Mlima Fresh Exporters, Nairobi | Horticulture exports, QuickBooks, Kenya e-invoicing (verify) | QuickBooks exports | Stretch (built) | 12 | ERPNext |
| IMP-36 | Ridgeway Sensorworks, Colorado | QuickBooks Online plus inventory sheet, US sales tax out of scope | QuickBooks plus Excel | Stretch (built) | 12 | ERPNext |
| IMP-37 | Haritkranti Farmer Producer Co., Latur | Farmer procurement, crop batches, purchases from farmers without a GST number (verify) | Procurement registers | Stretch (built) | 10 | ERPNext |
| IMP-38 | Suryadhara Solar EPC, Jaipur | Projects, installation service, subsidy tracking, disputed receivables | Project sheets | Stretch (built) | 10 | ERPNext |
| IMP-39 | Lautan Biru Seafood Trading, Penang | Multi-currency, batches, cold-chain stock | Excel stock and invoices | Stretch (built) | 12 | ERPNext |
| IMP-49 | Setuvahan Consulting Engineers, Pune | Payroll that changes hands in month seven: two months beside the old vendor, two tax regimes with rent, three states, raises, a full and final settlement, to the rupee | Vendor registers, staff list, tax papers | Stretch (built) | 12 | HR |
| IMP-50 | Urdhvagati Elevators, Ahmedabad | A CRM that nobody opens: find out why, take away what is in the way, find the deals that are true, move the Monday meeting into it. The owner decides if he renews | An existing messy CRM (built from a script), the Monday Excel, the team's answers | Core (built) | 8 | CRM |
| IMP-51 | Yatranika Holidays, Jaipur | Leaving another helpdesk while the desk runs day and night: what moves and what stays, conversations, two brands, three shifts, the switch at five in the morning | Export of the old desk, messages, travellers, texts | Stretch (built) | 10 | Helpdesk |
| GR-K | Black Belt grading (final) | Unseen mixed case, solo, timed, client only | | Grading (built) | 10 | ERPNext |

**Second try, if the grading is not passed:** IMP-37 Haritkranti Farmer Producer Co., alone and without hints. After that: IMP-38, IMP-35.

## Scenario banks
- **Randori bank:** at least 120 cards, 10 for each of 12 kinds: discovery, scope creep, messy data, GST questions, pricing and Frappe Cloud questions (no per-user pricing), an angry owner, training and adoption, go-live incidents, partner handoff, change requests, international clients, and "Can ERPNext do this?" fit-gap.
- **Kata bank:** the 125 Library tickets, every hypercare ticket from built cases, and quick "where would you look?" questions.

## Case standard
Every case follows IMP-01:
- `client-pack.md` the learner reads; `coach-notes.md` the learner doesn't; data files; `build.py` that makes the files and computes every expected number.
- Every number computed in code with assertions (trial balances balance, the client's own totals match). A second pass re-derives the totals from the files.
- Real-looking files per `RESEARCH.md` section C, with 3 to 6 planted problems each and a "client's own total" to reconcile against. Busy, Zoho and QuickBooks layouts are guesses; say so.
- Before a case counts as built, it is entered on an empty v16 test site from start to end. Every checkpoint must match. Surprises go into `skill/dojo/references/site-facts.md`.
- GSTINs with valid check digits, except planted errors. Fictional PANs, phones and addresses.
- Story dates are real weekdays in the past (ERPNext doesn't accept future-dated stock transactions; verify on the site).
- Tax rates, codes and legal limits are practice values unless checked against a primary source: mark VERIFY.
- Plain words, no em dashes.
