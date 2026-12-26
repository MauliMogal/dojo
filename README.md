# Dojo

An implementation-first course for Frappe onboarding, in one app, with Claude as your coach.

You don't read chapters. You take fictional clients live on real Frappe Cloud sites, on ERPNext, Frappe HR, Frappe CRM and Helpdesk. Each client is a different business with its own people, problems and messy files: a print shop on a paper bill book, a distributor leaving Tally, a factory with three shifts, a sales team leaving another CRM, a service desk that runs on Excel. Your coach, **Sensei**, plays the client, guides you step by step, checks your work and scores it. All of it happens in the app.

![The Dojo app. Today: your client, the next step, and one black button](docs/img/today.webp)

<sub>Pictures with a made-up learner.</sub>

## Why I built this

I work on Onboarding at Frappe. My job is to get customers live fast and keep them.

See, courses teach features. Customers don't hand you features. They hand you a Tally export with duplicate parties and a wrong GSTIN, then ask why GSTR-1 is missing an invoice. So I built a course that teaches the way the job happens: real sites, real-looking data, real curveballs.

Think of it like learning to drive. You can read the manual, but you learn on the road.

## How it works

| Word | Meaning |
|---|---|
| **Case** | One practice implementation for a fictional client, on its own Frappe Cloud site |
| **Belt** | A level: White (fresh setups), Yellow (new apps and small migrations), Green (compliance and operations), Brown (manufacturing and complex), Black (real world) |
| **Kata** | A 10-minute daily drill: a support ticket, a "where would you look?" |
| **Randori** | A 15-minute unscripted client conversation: discovery, scope creep, an angry owner |
| **Grading** | An unseen case at the end of each belt, solo and scored |
| **Library** | 161 concept stations, 125 support tickets and a practice company, Kranti Motors, for drills and lookups |

Every case runs the same way: kickoff call, requirements in three baskets (as is, minor tweak, needs code), setup, data cleaning and migration, opening balances, go-live, training, support tickets after go-live, and a scored retrospective. Every expected number is computed in code, so the checks are exact.

The full plan, with 51 cases and 5 gradings, is in [course/PLAN.md](course/PLAN.md). The research behind it is in [course/RESEARCH.md](course/RESEARCH.md).

## The app

You open Dojo in the morning and it answers one question: what do I do now?

- **Today** shows your client, the next milestone and one black button. Below it: your daily kata and randori.
- **The client room** is where the job happens. The black button opens it. Sensei plays the owner, his daughter and the accountant, each with their own voice, and coaches you in between. Beside the talk stand your steps, the client pack, the open messages and your notes. One chat lasts for the whole client, on every device.
- **Check my site.** Sensei says what it wants to see: an export, a pasted report or a screenshot. You drop it in the chat. Excel and CSV files are read cell by cell. Then every point is a Pass or a Fix.
- **Everything saves itself:** milestones, messages, facts found, the hours you spent and the score.
- **Belts** is a wall. In a real dojo, wooden name plates hang in order of rank. Here every client you take live gets a plate, and a belt gets its colour when you earn it.
- **When something goes wrong** there is a way on. A grading that you don't pass gets a second try with another client. A critical failure gets repaired, like at a real customer's. One client can start again from zero.
- **Clients** has a date for every client that counts, from the first one to the last grading. Change your start or your end, or add a wedding or a trip, and all dates move along.
- **Progress** shows where you lose marks: discovery, scoping, configuration, data, communication or handover. One button copies your week, ready for your manager or your team chat.
- **The Library** has 161 stations and 125 tickets, for the gaps you feel in your client work.

It looks like Frappe CRM and Helpdesk on purpose. The colours, type and spacing are from Frappe's own design system. It works on a phone, in light and dark, and with a keyboard. The design rules are in [docs/design.md](docs/design.md).

![The client room: the talk with the client and Sensei, and the steps beside it](docs/img/room.webp)

![Belts: a plate for every client you take live](docs/img/belts.webp)

| What the client sent you | A lesson from the Library |
|---|---|
| ![A client pack](docs/img/client.webp) | ![A session](docs/img/session.webp) |

![On a phone](docs/img/phone.webp)

### First week: for your real customers

Practice clients make you good. This part makes your customers good.

Before go-live, the customer's champion plays their first week once, on a practice copy of their own site. People write to them, as they will next week. They do the work in the real app. One page beside it looks at what they save and says in plain words what is not right yet. At the end you know what they can do alone, and what the setup still makes hard.

There is a week for **ERPNext**, one for **Frappe HR**, one for **Frappe CRM** and one for **Helpdesk**. You make the page in Dojo and paste it on their practice site. They need no Claude account. It uses their own items, people and customers, and it only reads.

| ERPNext | Frappe CRM |
|---|---|
| ![First week: a customer writes on WhatsApp, the steps tick themselves, and ERPNext stands beside it](docs/img/week.webp) | ![The same page beside Frappe CRM: somebody wants to be called again](docs/img/week-crm.webp) |

Press **Try it** in the app to play it with a made-up company. The guide is in [docs/first-week.md](docs/first-week.md).

### Learn with your team

Share your copy of the app with colleagues, as Contributors. They open the link, type their name and start. Everyone gets their own private chats and save file, and their own dates. There is nothing to install or set up. On the Team page your name plates hang on one long rail, each under the belt its owner holds. People see each other's belt, current client and clients live. Nobody sees scores, notes or messages.

![Team: who holds which belt](docs/img/team.webp)

## What is built

| Part | Status |
|---|---|
| Course plan and research | Done |
| **All five belts:** 51 cases and 5 gradings | Done. IMP-33 has no site: it is about scoping |
| **Version 16.60** | The menus, forms, messages and roles were compared on a private 16.60 site. Then the clients and all 5 gradings were entered there by script, from the first item to the last ticket: every total matches the coach notes. The clients for Frappe CRM and Helpdesk ran on the versions of the same weeks (16.1 and 16.2), and again on the newest ones. Five things behave differently from newer versions. The notes carry the numbers of 16.60 and name the newer ones. Tried only on their own, newer app versions: the Tally Migrator (IMP-12) and Education (IMP-14) |
| Second check | For the first 44, a second AI reviewer, separate from the one that built them, worked out the numbers again from the client files and read the stories. For the clients from IMP-40 on, the key numbers were worked out a second time from the client files alone, with separate scripts. On 26 December 2026 all 56 stories were read once more, day by day, with a calendar and a calculator. About twenty places did not fit (a message before the thing it talks about, one person too many) and are fixed. Then the claims about the product and the law were compared with the source again. Four were out of date and are corrected: the wage that ESI counts on, a parts list from a design file, blocking a customer, automations in the CRM. Both payrolls ran again on 16.60. All of this was done by AI. Do you run payrolls or build boilers, and something looks wrong? Please open an issue |
| Real screens | Key steps of the White Belt were clicked through on real screens (wizard, bill, payment, credit note, opening entry, roles), and so were the till, Frappe CRM and Helpdesk. The menu map is in [site-facts.md](skill/dojo/references/site-facts.md). The rest was entered by script, through the same checks on the server |
| India chart of accounts | The wizard's own suggestion for India. 13 of the first 14 cases and gradings with books were run on it too: same totals. Only account names differ |
| Randori bank | Done: [120 client conversations](course/randori.md) |
| Kata bank | Done: [52 quick looks](course/kata.md), plus Library and hypercare tickets |
| Dojo app | Done: Today, the client room, Clients, Belts, Progress, Team, kata, randori and the Library. Tested in a real browser with a stand-in for Claude: about 1,400 checks on every page and button, on the client room (voices, files, checks, scores, two devices, a very long talk), on First week, on saving with a lost connection, on ten screen sizes in light and dark, and on accessibility rules (WCAG 2.2 AA, axe-core). Plus thousands of random clicks, with the save file failing now and then. Then tried in Claude's own artifact viewer, as the owner and as a colleague |
| **First week**, for real customers | Built for four apps, and played from Monday to Friday on private sites. ERPNext 16.60: for goods, for services, with delivery notes, and for a trader in Dubai. Frappe HR 16.60. Frappe CRM 16.1 and 16.10. Helpdesk 16.2 and 16.4. No real champion has played it yet |
| dojo skill | Done, and optional: for people who want to work in a normal Claude chat |

<!-- clients: scripts/build.py writes this part -->
<details>
<summary><b>All 51 cases and 5 gradings</b></summary>

**White Belt**

| Case | App | You learn | Type | Hours |
|---|---|---|---|---|
| [IMP-01 Pramukh Print Studio, Pune print shop](course/cases/IMP-01-pramukh-print-studio) | ERPNext | Setup wizard, service items, quotation to invoice to payment, advances, numbering from paper, credit note, TDS deduction, GST | Core | 6 |
| [IMP-02 Rasvanti Kitchenware Traders, Indore](course/cases/IMP-02-rasvanti-kitchenware) | ERPNext | Stock items, 2 warehouses, box and piece, purchase to sale, IGST for an out-of-state customer, reorder levels | Core | 8 |
| [IMP-03 Mitravan Interiors, Mumbai](course/cases/IMP-03-mitravan-interiors) | CRM | Frappe CRM only: lead sources, deal stages, email templates, assignment | Core | 5 |
| [IMP-06 Kesarvan Cafe and Bakery, Kochi](course/cases/IMP-06-kesarvan-cafe) | ERPNext | POS, simple BOMs for bakes, restaurant GST | Stretch | 7 |
| [GR-W White Belt grading](course/cases/GR-W-white-belt-grading) | ERPNext | Unseen fresh setup, solo | Grading | 2 |

**Yellow Belt**

| Case | App | You learn | Type | Hours |
|---|---|---|---|---|
| [IMP-04 Zaltrix Cloudware, Hyderabad](course/cases/IMP-04-zaltrix-cloudware) | Helpdesk | Helpdesk only: email account, teams, SLAs with holidays, canned replies, knowledge base | Core | 5 |
| [IMP-05 Tarangini Day Care, Ahmedabad](course/cases/IMP-05-tarangini-day-care) | HR | Frappe HR basics: holidays, leave, attendance, simple payroll, PF and Gujarat PT | Core | 7 |
| [IMP-07 Bhavyam Electricals Distributors, Nagpur](course/cases/IMP-07-bhavyam-electricals) | ERPNext | Tally to ERPNext with Data Import: ledgers, bill-wise opening, trial balance, stock; mid-year cutover | Core | 10 |
| [IMP-08 Tantuvika Handloom Boutique, Jaipur](course/cases/IMP-08-tantuvika-handloom) | ERPNext | Item variants, POS, cleaning size and colour names | Core | 8 |
| [IMP-09 Ekansh Pipes and Fittings, Ludhiana](course/cases/IMP-09-ekansh-pipes) | ERPNext | Busy to ERPNext: codes that live in one man's fingers, negative stock | Core | 10 |
| [IMP-10 Arogyadhan Medicals, Nashik](course/cases/IMP-10-arogyadhan-medicals) | ERPNext | Batches and expiry, POS for a pharmacy, missing purchase rates | Stretch | 10 |
| [IMP-11 Saptak Digital Agency, Pune](course/cases/IMP-11-saptak-digital) | ERPNext | Zoho Books to ERPNext, projects and timesheets, USD invoices, retainers | Core | 10 |
| [IMP-12 Vajrabandh Hardware, Aurangabad](course/cases/IMP-12-vajrabandh-hardware) | ERPNext | Tally Migrator app with a Masters XML; compare with IMP-07 | Stretch | 8 |
| [IMP-13 Prakashpath Education Trust, Pune](course/cases/IMP-13-prakashpath-trust) | ERPNext | NGO: donors, cost centres per project, FCRA bank, 80G receipts | Stretch | 8 |
| [IMP-14 Vidyankur Public School, Satara](course/cases/IMP-14-vidyankur-school) | ERPNext | Fee structures, instalments, late fees, sibling discount | Stretch | 8 |
| [IMP-40 Taralipi Software, Kochi and Pune](course/cases/IMP-40-taralipi-software) | HR | Frappe HR without payroll: leave rules, balances in mid-year, closed days in two states, work from home, expenses and advances, the year end | Stretch | 8 |
| [IMP-41 Sukshmadarsh Scientific, Ambala](course/cases/IMP-41-sukshmadarsh-scientific) | CRM | A move from another cloud CRM: companies, people, 194 deals of a year with the right dates, enquiries, notes, who sees what, a forecast that holds | Core | 8 |
| [IMP-42 Pavanika Home Appliances, Rajkot](course/cases/IMP-42-pavanika-appliances) | Helpdesk | Helpdesk for customers who only have a phone: 418 register lines, which calls are really open, extra fields, warranty, a promise with a lunch break, a help page | Stretch | 6 |
| [GR-Y Yellow Belt grading](course/cases/GR-Y-yellow-belt-grading) | ERPNext | Unseen small migration, solo | Grading | 3 |

**Green Belt**

| Case | App | You learn | Type | Hours |
|---|---|---|---|---|
| [IMP-15 Dhanvarsha Agro Inputs, Rajkot](course/cases/IMP-15-dhanvarsha-agro) | ERPNext | Full Tally migration, e-invoice and e-way bill in sandbox, batches, invalid GSTINs | Core | 14 |
| [IMP-16 Prabal Security Services, Pune](course/cases/IMP-16-prabal-security) | HR | Frappe HR and India payroll for 450 staff, mid-year start with YTD figures, two PT states | Core | 12 |
| [IMP-17 Zestora Naturals, Bengaluru](course/cases/IMP-17-zestora-naturals) | ERPNext | D2C: Shopify orders, marketplace returns, second GSTIN mid-project | Core | 12 |
| [IMP-18 Annapurti Mini Marts, Kolhapur](course/cases/IMP-18-annapurti-marts) | ERPNext | 4 stores on POS, central warehouse, barcodes, cash shortages | Stretch | 10 |
| [IMP-19 Dentiva Dental Clinics, Bengaluru](course/cases/IMP-19-dentiva-clinics) | ERPNext | Clinic billing, consumables stock, HR, per-doctor revenue | Stretch | 12 |
| [IMP-20 Vayuveg Transport Co., Surat](course/cases/IMP-20-vayuveg-transport) | ERPNext | Trip sheets, vehicles as assets, freight billing, GTA GST (verify) | Stretch | 10 |
| [IMP-43 Sagarvela Resort, Alibag](course/cases/IMP-43-sagarvela-resort) | HR | Hiring for an opening: 62 people in five weeks, openings, a careers page, interviews, offers, onboarding tasks, from applicant to employee | Stretch | 8 |
| [IMP-44 Toyavarta Water Systems, Vadodara](course/cases/IMP-44-toyavarta-water) | CRM | Frappe CRM beside a running ERPNext: items as products, a won deal becomes a customer, a quotation with the right tax, a form for the website, areas, rights in two apps | Stretch | 8 |
| [IMP-45 Shvasadhara Medical Systems, Chennai](course/cases/IMP-45-shvasadhara-medical) | Helpdesk | Helpdesk beside a running ERPNext: contracts with three promises, nights and holidays, machines by serial number, the hospital's own page, a call at night | Stretch | 8 |
| [GR-G Green Belt grading](course/cases/GR-G-green-belt-grading) | ERPNext | Unseen compliance case, solo | Grading | 3 |

**Brown Belt**

| Case | App | You learn | Type | Hours |
|---|---|---|---|---|
| [IMP-21 Kinetik Fabricators, Pune](course/cases/IMP-21-kinetik-fabricators) | ERPNext | BOMs, work orders, scrap, kg vs pieces | Core | 15 |
| [IMP-22 Rangreza Apparels, Tiruppur](course/cases/IMP-22-rangreza-apparels) | ERPNext | Variant explosion (2,000 SKUs), stitching job work, short returns | Stretch | 15 |
| [IMP-23 Precisia Auto Components, Chakan](course/cases/IMP-23-precisia-components) | ERPNext | Subcontracting (plating), ITC-04, scrap returned | Core | 15 |
| [IMP-24 Trivikram Group, Nashik](course/cases/IMP-24-trivikram-group) | ERPNext | 3 companies, 3 Tally companies, inter-company balances, consolidation | Core | 18 |
| [IMP-25 Ksheera Valley Milk Producers, Anand](course/cases/IMP-25-ksheera-valley) | ERPNext | Process manufacturing, batches, short shelf life, route deliveries | Stretch | 14 |
| [IMP-26 Ksharam Specialty Chemicals, Vapi](course/cases/IMP-26-ksharam-chemicals) | ERPNext | Quality inspection, by-products, job work inward, every kilo found again by its batch | Stretch | 18 |
| [IMP-27 Shilpanjali Infra Builders, Nashik](course/cases/IMP-27-shilpanjali-infra) | ERPNext | Projects, cost centres, material requests, RA bills, retention | Stretch | 14 |
| [IMP-28 Kashida Handicraft Exports, Moradabad](course/cases/IMP-28-kashida-exports) | ERPNext | USD and EUR, LUT exports, packing list, exchange gain or loss | Stretch | 12 |
| [IMP-46 Dhatuvega Pressings, Faridabad](course/cases/IMP-46-dhatuvega-pressings) | HR | Shifts that rotate, punches from the gate, overtime, a daily wage on 26 days, payroll for 142 workers | Core | 12 |
| [IMP-47 Kalpavidya Animation Academy, Hyderabad](course/cases/IMP-47-kalpavidya-academy) | CRM | A CRM for six counsellors: 6,444 rows become 3,480 families, one phone number only once, leads in turn, who is away, who leaves, a file every morning, what a student costs | Stretch | 8 |
| [IMP-48 Suryavarta Hospitals, Nagpur](course/cases/IMP-48-suryavarta-hospitals) | Helpdesk | An internal helpdesk: IT, HR, facility and biomedical behind one form, closed teams, ward logins, the team filled in by a flow, problems that nobody wants, honesty about who can see what | Stretch | 7 |
| [GR-B Brown Belt grading](course/cases/GR-B-brown-belt-grading) | ERPNext | Unseen manufacturing case, solo | Grading | 4 |

**Black Belt**

| Case | App | You learn | Type | Hours |
|---|---|---|---|---|
| [IMP-29 Nirmiti Ceramics, Morbi](course/cases/IMP-29-nirmiti-ceramics) | ERPNext | Rescue a half-built site: find out what is wrong, then decide: repair it or start again | Core | 15 |
| [IMP-30 Aushadhalaya Pharma Distributors, Indore](course/cases/IMP-30-aushadhalaya-pharma) | ERPNext | Marg distributor: schemes, near-expiry returns, drug licences, batches | Core | 18 |
| [IMP-31 Vistarak Packaging, Daman](course/cases/IMP-31-vistarak-packaging) | ERPNext | SAP Business One to ERPNext, 200 users, "we want 8 years of history", user tests with a power user | Core | 18 |
| [IMP-32 Sahil Crest General Trading, Dubai](course/cases/IMP-32-sahil-crest) | ERPNext | UAE VAT, AED and USD, QuickBooks export, goods in a free zone | Core | 12 |
| [IMP-33 Suvarnabhoomi Foods, 6 plants](course/cases/IMP-33-suvarnabhoomi-foods) | ERPNext | Enterprise scoping: fit-gap in three baskets and a partner handoff document | Core | 10 |
| [IMP-34 Ushmak Boilers, Coimbatore](course/cases/IMP-34-ushmak-boilers) | ERPNext | Engineer-to-order, milestone billing, a promise that sales made | Stretch | 15 |
| [IMP-35 Mlima Fresh Exporters, Nairobi](course/cases/IMP-35-mlima-fresh) | ERPNext | Horticulture exports, QuickBooks, Kenya e-invoicing (verify) | Stretch | 12 |
| [IMP-36 Ridgeway Sensorworks, Colorado](course/cases/IMP-36-ridgeway-sensorworks) | ERPNext | QuickBooks Online plus inventory sheet, US sales tax out of scope | Stretch | 12 |
| [IMP-37 Haritkranti Farmer Producer Co., Latur](course/cases/IMP-37-haritkranti-fpc) | ERPNext | Farmer procurement, crop batches, purchases from farmers without a GST number (verify) | Stretch | 10 |
| [IMP-38 Suryadhara Solar EPC, Jaipur](course/cases/IMP-38-suryadhara-solar) | ERPNext | Projects, installation service, subsidy tracking, disputed receivables | Stretch | 10 |
| [IMP-39 Lautan Biru Seafood Trading, Penang](course/cases/IMP-39-lautan-biru) | ERPNext | Multi-currency, batches, cold-chain stock | Stretch | 12 |
| [IMP-49 Setuvahan Consulting Engineers, Pune](course/cases/IMP-49-setuvahan-engineers) | HR | Payroll that changes hands in month seven: two months beside the old vendor, two tax regimes with rent, three states, raises, a full and final settlement, to the rupee | Stretch | 12 |
| [IMP-50 Urdhvagati Elevators, Ahmedabad](course/cases/IMP-50-urdhvagati-elevators) | CRM | A CRM that nobody opens: find out why, take away what is in the way, find the deals that are true, move the Monday meeting into it. The owner decides if he renews | Core | 8 |
| [IMP-51 Yatranika Holidays, Jaipur](course/cases/IMP-51-yatranika-holidays) | Helpdesk | Leaving another helpdesk while the desk runs day and night: what moves and what stays, conversations, two brands, three shifts, the switch at five in the morning | Stretch | 10 |
| [GR-K Black Belt grading (final)](course/cases/GR-K-black-belt-final) | ERPNext | Unseen mixed case, solo, timed, client only | Grading | 10 |

</details>
<!-- /clients -->

## Set it up

**Did a colleague share the app with you?** Open the link and type your name. That is all. Your first client is waiting.

**Do you want your own copy?** Five minutes, in [SETUP.md](SETUP.md). In short: give Claude the one file [`dist/dojo-app.html`](dist/dojo-app.html), ask it to make an artifact of it, open the link and type your name.

Don't read the coach notes in `course/cases/`. They hold the answers. Sensei reads them for you.

## What you need

- A Claude account with artifacts that can keep data and use AI inside the page. Every answer from Sensei counts toward your own Claude usage.
- A fresh practice site on Frappe Cloud for each client. On the new Frappe Cloud, one server can hold all of them. Never practise on a live company.

## Be aware

- **Built for India first.** GST, TDS, Tally, Busy and Marg are part of the path. A few cases are international.
- **Practice values.** Tax rates, codes and legal limits in the cases are marked VERIFY where they were not checked against a primary source. Check them before advising a real client.
- **Facts change.** The course is made for version **16.60** of Frappe and ERPNext. What a fresh 16.60 site really does, and what newer versions do differently, stands in [site-facts.md](skill/dojo/references/site-facts.md). Frappe CRM and Helpdesk have version numbers of their own (16.1 and 16.2 at the time). Sensei trusts your screen over its memory.
- **Not proven yet:** Frappe Cloud itself was not part of the test (sign-up, plans, restoring the IMP-29 site there). What the course says about it comes from Frappe's docs, for Classic and for the new Frappe Cloud. And nobody has taken a client from kickoff to score in the client room yet, or used First week with a real customer. The first one who does it should write down what differs.
- **Sensei is an AI.** It can be wrong. It sees only what you send it, never your site.
- **All companies, people and figures are made up.** The research cites real public Frappe stories as background only.
- **This is not an official Frappe project.** It is my own course, shared as is.

## What is in this repo

| Path | What it is |
|---|---|
| [`course/`](course) | The plan, the research, the build prompt, the cases, the kata and the randori bank |
| [`project/`](project) | The Library: stations, levels, tickets and the practice company |
| [`skill/dojo/`](skill/dojo) | The dojo skill, for a normal Claude chat, and the [facts about a 16.60 site](skill/dojo/references/site-facts.md) that Sensei uses everywhere |
| [`src/`](src) | The Dojo app source: page, styles, code and icons. `src/week/` holds the First week pages for customers' sites |
| [`app/`](app) | The built app: `index.html`, the font, the icon and the data it reads |
| [`dist/`](dist) | Ready files: the one-file app `dojo-app.html`, the four `first-week` pages, `dojo.skill` and one zip of files per client |
| [`tests/`](tests) | The checks for the app. `python3 tests/test_pages.py` and friends, with Playwright |
| [`docs/`](docs) | How the course and the Library work, the guide to First week, and the design notes |
| [`scripts/`](scripts) | `build.py` rebuilds `app/` and `dist/` and checks the content; `draw_icon.py` draws the icon |

## Help make it better

Found a wrong fact? Have a real onboarding story that would make a good case (no customer names)? Open an issue or a pull request. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Credits

Built by [Mauli Mogal](https://github.com/MauliMogal) with Claude. The Library tickets are based on Frappe's public knowledge base at [support.frappe.io/help](https://support.frappe.io/help). ERPNext, Frappe HR, Frappe CRM, Helpdesk and Frappe Cloud are open source products by Frappe Technologies. The app uses design values from [frappe-ui](https://github.com/frappe/frappe-ui) (MIT), icons from [Lucide](https://lucide.dev) (ISC) and the typeface [Inter](https://rsms.me/inter) (SIL Open Font License).

## License

[MIT](LICENSE)
