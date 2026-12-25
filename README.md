# Dojo

An implementation-first course for Frappe onboarding, with Claude as your coach.

You don't read chapters. You take fictional clients live on real ERPNext sites on Frappe Cloud. Each client is a different business with its own people, problems and messy files: a print shop on a paper bill book, a distributor leaving Tally, a pharmacy on Marg, a factory with job work. Your coach, **Sensei**, plays the client, guides you step by step and checks your site.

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
| **Belt** | A level: White (fresh setups), Yellow (small migrations), Green (compliance and operations), Brown (manufacturing and complex), Black (real world) |
| **Kata** | A 10-minute daily drill: a support ticket, a "where would you look?" |
| **Randori** | A 15-minute unscripted client conversation: discovery, scope creep, an angry owner |
| **Grading** | An unseen case at the end of each belt, solo and scored |
| **Library** | 161 concept stations, 125 support tickets and a practice company, Kranti Motors, for drills and lookups |

Every case runs the same way: kickoff call, requirements in three baskets (as is, minor tweak, needs code), setup, data cleaning and migration, opening balances, go-live, training, support tickets after go-live, and a scored retrospective. Every expected number is computed in code, so the checks are exact.

The full plan, with 39 cases and 5 gradings, is in [course/PLAN.md](course/PLAN.md). The research behind it is in [course/RESEARCH.md](course/RESEARCH.md).

## The app

You open Dojo in the morning and it answers one question: what do I do now?

- **Today** shows your client, the next milestone and one black button. The button takes you to a Claude chat with the right line for Sensei. When you come back, one tap logs your hours. Below it: your daily kata and randori.
- **A client** has its milestones, its messages and its client pack on one page, with every file it sent you in one download. Your own notes sit beside the pack while you read. What Sensei found on your site stands there until you fix it.
- **Belts** is a wall. In a real dojo, wooden name plates hang in order of rank. Here every client you take live gets a plate, and a belt gets its colour when you earn it.
- **Progress** shows where you lose marks: discovery, scoping, configuration, data, communication or handover. One button copies your week, ready for your manager or your team chat.
- **The Library** has 161 stations and 125 tickets, for the gaps you feel in your client work.

It looks like Frappe CRM and Helpdesk on purpose. The colours, type and spacing are from Frappe's own design system. It works on a phone, in light and dark, and with a keyboard. The design rules are in [docs/design.md](docs/design.md).

![Belts: a plate for every client you take live](docs/img/belts.webp)

| The client pack, inside the app | A session with Sensei |
|---|---|
| ![A client pack](docs/img/client.webp) | ![A session](docs/img/session.webp) |

![On a phone](docs/img/phone.webp)

### Learn with your team

Share your copy of the app with colleagues, as Contributors. They open the link, type their name and start. Everyone gets a private save file and their own dates. On the Team page your name plates hang on one long rail, each under the belt its owner holds. People see each other's belt, current client and clients live. Nobody sees scores, notes or messages.

![Team: who holds which belt](docs/img/team.webp)

## What is built

| Part | Status |
|---|---|
| Course plan and research | Done |
| **All five belts:** 39 cases and 5 gradings | Done. Each case with a site was entered on a private v16 test site from start to end: all checkpoints match. IMP-33 has no site: it is about scoping |
| Second check | Done for all belts: a second AI reviewer, separate from the one that built them, worked out the numbers again from the client files and read the stories. What it found is fixed |
| Real screens | Key steps of the White Belt were clicked through on real screens: ERPNext 16.64 (wizard, bill, payment, credit note, opening entry, roles), the till, Frappe CRM and Helpdesk. The menu map is in [site-facts.md](skill/dojo/references/site-facts.md). The rest was entered by script, through the same checks on the server |
| India chart of accounts | The wizard's own suggestion for India. 13 of the first 14 cases and gradings with books were run on it too: same totals. Only account names differ |
| Randori bank | Done: [120 client conversations](course/randori.md) |
| Kata bank | Done: [48 quick looks](course/kata.md), plus Library and hypercare tickets |
| Dojo app | Done: Today, Clients, Belts, Progress, Team, kata, randori and the Library. Tested in a real browser with a stand-in for Claude: about 710 checks on every page and button, on saving with a lost connection or two devices at once, on eight screen widths in light and dark, and on accessibility rules (WCAG 2.2 AA, axe-core). Plus 4,500 random clicks, with the save file failing now and then. Then tried in Claude's own artifact viewer, as the owner and as a colleague: a colleague saves in a place of their own and cannot read yours. A real colleague has not used it yet |
| dojo skill | Done: cases, gradings, kata, randori, site checks and the Library |

<details>
<summary><b>All 39 cases and 5 gradings</b></summary>

**White Belt**

| Case | You learn | Type | Hours |
|---|---|---|---|
| [IMP-01 Pramukh Print Studio, Pune print shop](course/cases/IMP-01-pramukh-print-studio) | Setup wizard, service items, quotation to invoice to payment, advances, numbering from paper, GST registration mid-case, credit note, TDS deduction | Core | 6 |
| [IMP-02 Rasvanti Kitchenware Traders, Indore](course/cases/IMP-02-rasvanti-kitchenware) | Stock items, 2 warehouses, box and piece, purchase to sale, IGST for an out-of-state customer, reorder levels | Core | 8 |
| [IMP-03 Mitravan Interiors, Mumbai](course/cases/IMP-03-mitravan-interiors) | Frappe CRM only: lead sources, deal stages, email templates, assignment | Core | 5 |
| [IMP-04 Zaltrix Cloudware, Hyderabad](course/cases/IMP-04-zaltrix-cloudware) | Helpdesk only: email account, teams, SLAs with holidays, canned replies, knowledge base | Core | 5 |
| [IMP-05 Tarangini Day Care, Ahmedabad](course/cases/IMP-05-tarangini-day-care) | Frappe HR basics: holidays, leave, attendance, simple payroll, PF and Gujarat PT | Core | 7 |
| [IMP-06 Kesarvan Cafe and Bakery, Kochi](course/cases/IMP-06-kesarvan-cafe) | POS, simple BOMs for bakes, restaurant GST | Stretch | 7 |
| [GR-W White Belt grading](course/cases/GR-W-white-belt-grading) | Unseen fresh setup, solo | Grading | 2 |

**Yellow Belt**

| Case | You learn | Type | Hours |
|---|---|---|---|
| [IMP-07 Bhavyam Electricals Distributors, Nagpur](course/cases/IMP-07-bhavyam-electricals) | Tally to ERPNext with Data Import: ledgers, bill-wise opening, trial balance, stock; mid-year cutover | Core | 10 |
| [IMP-08 Tantuvika Handloom Boutique, Jaipur](course/cases/IMP-08-tantuvika-handloom) | Item variants, POS, cleaning size and colour names | Core | 8 |
| [IMP-09 Ekansh Pipes and Fittings, Ludhiana](course/cases/IMP-09-ekansh-pipes) | Busy to ERPNext, HSN gaps, negative stock, alias codes | Core | 10 |
| [IMP-10 Arogyadhan Medicals, Nashik](course/cases/IMP-10-arogyadhan-medicals) | Batches and expiry, POS for a pharmacy, missing purchase rates | Core | 10 |
| [IMP-11 Saptak Digital Agency, Pune](course/cases/IMP-11-saptak-digital) | Zoho Books to ERPNext, projects and timesheets, USD invoices, retainers | Core | 10 |
| [IMP-12 Vajrabandh Hardware, Aurangabad](course/cases/IMP-12-vajrabandh-hardware) | Tally Migrator app with a Masters XML; compare with IMP-07 | Stretch | 8 |
| [IMP-13 Prakashpath Education Trust, Pune](course/cases/IMP-13-prakashpath-trust) | NGO: donors, cost centres per project, FCRA bank, 80G receipts | Stretch | 8 |
| [IMP-14 Vidyankur Public School, Satara](course/cases/IMP-14-vidyankur-school) | Fee structures, instalments, late fees, sibling discount | Stretch | 8 |
| [GR-Y Yellow Belt grading](course/cases/GR-Y-yellow-belt-grading) | Unseen small migration, solo | Grading | 3 |

**Green Belt**

| Case | You learn | Type | Hours |
|---|---|---|---|
| [IMP-15 Dhanvarsha Agro Inputs, Rajkot](course/cases/IMP-15-dhanvarsha-agro) | Full Tally migration, e-invoice and e-way bill in sandbox, batches, invalid GSTINs | Core | 14 |
| [IMP-16 Prabal Security Services, Pune](course/cases/IMP-16-prabal-security) | Frappe HR and India payroll for 450 staff, mid-year start with YTD figures, two PT states | Core | 12 |
| [IMP-17 Zestora Naturals, Bengaluru](course/cases/IMP-17-zestora-naturals) | D2C: Shopify orders, marketplace returns, second GSTIN mid-project | Core | 12 |
| [IMP-18 Annapurti Mini Marts, Kolhapur](course/cases/IMP-18-annapurti-marts) | 4 stores on POS, central warehouse, barcodes, cash shortages | Stretch | 10 |
| [IMP-19 Dentiva Dental Clinics, Bengaluru](course/cases/IMP-19-dentiva-clinics) | Clinic billing, consumables stock, HR, per-doctor revenue | Stretch | 12 |
| [IMP-20 Vayuveg Transport Co., Surat](course/cases/IMP-20-vayuveg-transport) | Trip sheets, vehicles as assets, freight billing, GTA GST (verify) | Stretch | 10 |
| [GR-G Green Belt grading](course/cases/GR-G-green-belt-grading) | Unseen compliance case, solo | Grading | 3 |

**Brown Belt**

| Case | You learn | Type | Hours |
|---|---|---|---|
| [IMP-21 Kinetik Fabricators, Pune](course/cases/IMP-21-kinetik-fabricators) | BOMs, work orders, scrap, kg vs pieces | Core | 15 |
| [IMP-22 Rangreza Apparels, Tiruppur](course/cases/IMP-22-rangreza-apparels) | Variant explosion (2,000 SKUs), stitching job work, short returns | Core | 15 |
| [IMP-23 Precisia Auto Components, Chakan](course/cases/IMP-23-precisia-components) | Subcontracting (plating), ITC-04, scrap returned | Core | 15 |
| [IMP-24 Trivikram Group, Nashik](course/cases/IMP-24-trivikram-group) | 3 companies, 3 Tally companies, inter-company balances, consolidation | Core | 18 |
| [IMP-25 Ksheera Valley Milk Producers, Anand](course/cases/IMP-25-ksheera-valley) | Process manufacturing, batches, short shelf life, route deliveries | Stretch | 14 |
| [IMP-26 Ksharam Specialty Chemicals, Vapi](course/cases/IMP-26-ksharam-chemicals) | Quality inspection, by-products, job work inward, a failed batch already shipped | Stretch | 18 |
| [IMP-27 Shilpanjali Infra Builders, Nashik](course/cases/IMP-27-shilpanjali-infra) | Projects, cost centres, material requests, RA bills, retention | Stretch | 14 |
| [IMP-28 Kashida Handicraft Exports, Moradabad](course/cases/IMP-28-kashida-exports) | USD and EUR, LUT exports, packing list, exchange gain or loss | Stretch | 12 |
| [GR-B Brown Belt grading](course/cases/GR-B-brown-belt-grading) | Unseen manufacturing case, solo | Grading | 4 |

**Black Belt**

| Case | You learn | Type | Hours |
|---|---|---|---|
| [IMP-29 Nirmiti Ceramics, Morbi](course/cases/IMP-29-nirmiti-ceramics) | Rescue a half-built site: undocumented custom fields, wrong valuation | Core | 15 |
| [IMP-30 Aushadhalaya Pharma Distributors, Indore](course/cases/IMP-30-aushadhalaya-pharma) | Marg distributor: schemes, near-expiry returns, drug licence fields, reused batch IDs | Core | 18 |
| [IMP-31 Vistarak Packaging, Daman](course/cases/IMP-31-vistarak-packaging) | SAP Business One to ERPNext, 200 users, "we want 8 years of history", a power user blocks UAT | Core | 18 |
| [IMP-32 Sahil Crest General Trading, Dubai](course/cases/IMP-32-sahil-crest) | UAE VAT, AED and USD, QuickBooks export, a designated-zone question for a partner | Core | 12 |
| [IMP-33 Suvarnabhoomi Foods, 6 plants](course/cases/IMP-33-suvarnabhoomi-foods) | Enterprise scoping: fit-gap in three baskets and a partner handoff document | Core | 10 |
| [IMP-34 Ushmak Boilers, Coimbatore](course/cases/IMP-34-ushmak-boilers) | Engineer-to-order, milestone billing, a feature sales promised that needs code | Stretch | 15 |
| [IMP-35 Mlima Fresh Exporters, Nairobi](course/cases/IMP-35-mlima-fresh) | Horticulture exports, QuickBooks, Kenya e-invoicing needs a partner app (verify) | Stretch | 12 |
| [IMP-36 Ridgeway Sensorworks, Colorado](course/cases/IMP-36-ridgeway-sensorworks) | QuickBooks Online plus inventory sheet, US sales tax out of scope | Stretch | 12 |
| [IMP-37 Haritkranti Farmer Producer Co., Latur](course/cases/IMP-37-haritkranti-fpc) | Farmer procurement, crop batches, purchases from unregistered farmers (verify reverse charge) | Stretch | 10 |
| [IMP-38 Suryadhara Solar EPC, Jaipur](course/cases/IMP-38-suryadhara-solar) | Projects, installation service, subsidy tracking, disputed receivables | Stretch | 10 |
| [IMP-39 Lautan Biru Seafood Trading, Penang](course/cases/IMP-39-lautan-biru) | Multi-currency, batches, cold-chain stock | Stretch | 12 |
| [GR-K Black Belt grading (final)](course/cases/GR-K-black-belt-final) | Unseen mixed case, solo, timed, client only | Grading | 10 |

</details>

## Set it up

**Did a colleague share the app with you?** Open the link, type your name, and follow the short list on the screen. You need nothing from this repo.

**Do you want your own copy?** Full steps are in **[SETUP.md](SETUP.md)**. In short:

1. Create a Claude project called **Learn** and add the five files in [`project/`](project).
2. Add the skill: [`dist/dojo.skill`](dist/dojo.skill).
3. Paste [`project/INSTRUCTIONS.md`](project/INSTRUCTIONS.md) into the project instructions.
4. Optional: turn [`dist/dojo-app.html`](dist/dojo-app.html) into your own Dojo app.
5. For a case: add its client pack and coach notes to the project, create a fresh Frappe Cloud site, and ask Sensei to start the case. Don't read the coach notes yourself.

## What you need

- A Claude account with Projects and skills.
- A fresh practice site on Frappe Cloud for each case. Never practise on a live company.
- For the app: Claude artifacts that can keep data and use AI inside the page. Without them, everything still works in chat.

## Be aware

- **Built for India first.** GST, TDS, Tally, Busy and Marg are part of the path. A few cases are international.
- **Practice values.** Tax rates, codes and legal limits in the cases are marked VERIFY where they were not checked against a primary source. Check them before advising a real client.
- **Facts change.** The cases were tried on ERPNext 16.64, Frappe HR 16.62, Frappe CRM 1.92 and Helpdesk 1.32 on 25 December 2026. What a fresh site really does stands in [site-facts.md](skill/dojo/references/site-facts.md). Menus move between versions. Sensei trusts your screen over its memory.
- **Not proven yet:** Frappe Cloud itself was not part of the test (sign-up, plans, restoring the IMP-29 site there). The first learner who does it should write down what differs.
- **Sensei is an AI.** It can be wrong.
- **All companies, people and figures are made up.** The research cites real public Frappe stories as background only.
- **This is not an official Frappe project.** It is my own course, shared as is.

## What is in this repo

| Path | What it is |
|---|---|
| [`course/`](course) | The plan, the research, the build prompt, the cases, the kata and the randori bank |
| [`project/`](project) | The Library files for your Claude project, plus the instructions to paste |
| [`skill/dojo/`](skill/dojo) | The dojo skill: how Sensei teaches, checks and saves |
| [`src/`](src) | The Dojo app source: page, styles, code and icons |
| [`app/`](app) | The built app: `index.html`, the font, the icon and the data it reads |
| [`dist/`](dist) | Ready files: `dojo.skill`, the one-file app `dojo-app.html` and one zip of files per client |
| [`tests/`](tests) | The checks for the app. `python3 tests/test_pages.py` and friends, with Playwright |
| [`docs/`](docs) | How the course and the Library work, and the design notes |
| [`scripts/`](scripts) | `build.py` rebuilds `app/` and `dist/` and checks the content; `draw_icon.py` draws the icon |

## Help make it better

Found a wrong fact? Have a real onboarding story that would make a good case (no customer names)? Open an issue or a pull request. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Credits

Built by [Mauli Mogal](https://github.com/MauliMogal) with Claude. The Library tickets are based on Frappe's public knowledge base at [support.frappe.io/help](https://support.frappe.io/help). ERPNext, Frappe HR, Frappe CRM, Helpdesk and Frappe Cloud are open source products by Frappe Technologies. The app uses design values from [frappe-ui](https://github.com/frappe/frappe-ui) (MIT), icons from [Lucide](https://lucide.dev) (ISC) and the typeface [Inter](https://rsms.me/inter) (SIL Open Font License).

## License

[MIT](LICENSE)
