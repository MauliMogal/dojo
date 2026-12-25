# Dojo

An implementation-first course for Frappe onboarding, with Claude as your coach.

You don't read chapters. You take fictional clients live on real ERPNext sites on Frappe Cloud. Each client is a different business with its own people, problems and messy files: a print shop on a paper bill book, a distributor leaving Tally, a pharmacy on Marg, a factory with job work. Your coach, **Sensei**, plays the client, guides you step by step and checks your site.

![The Dojo app: Today view](docs/screenshot.png)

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

## What is built

| Part | Status |
|---|---|
| Course plan and research | Done |
| **White Belt** (IMP-01 to IMP-06 and the grading) | Done. Every case was entered on a v16 test site from start to end: all checkpoints match to the rupee |
| **Yellow Belt** (IMP-07 to IMP-11 and the grading) | Done. Tried on the same test site: all checkpoints match to the rupee |
| Green, Brown and Black Belts | Being built, one belt ahead of the learner. 13 of 44 done |
| Randori bank | Done: [120 client conversations](course/randori.md) |
| Kata bank | Done: [48 quick looks](course/kata.md), plus Library and hypercare tickets |
| Dojo app | Done: Today, Clients, case pages, Belts, kata, randori, and the Library |
| dojo skill | Done: cases, gradings, kata, randori, site checks and the Library |

The White Belt cases:

| Case | The client | You learn |
|---|---|---|
| [IMP-01 Pramukh Print Studio](course/cases/IMP-01-pramukh-print-studio) | Print shop, Pune | Services, invoicing, a rate card |
| [IMP-02 Rasvanti Kitchenware](course/cases/IMP-02-rasvanti-kitchenware) | Kitchenware trader | Buying, stock, price lists, first orders |
| [IMP-03 Mitravan Interiors](course/cases/IMP-03-mitravan-interiors) | Interiors studio | Frappe CRM, leads, pipeline |
| [IMP-04 Zaltrix Cloudware](course/cases/IMP-04-zaltrix-cloudware) | Software company | Helpdesk, SLAs, a messy mailbox |
| [IMP-05 Tarangini Day Care](course/cases/IMP-05-tarangini-day-care) | Day care | Frappe HR, leave, payroll |
| [IMP-06 Kesarvan Cafe](course/cases/IMP-06-kesarvan-cafe) | Cafe | POS, recipes, daily closing (stretch) |
| [White Belt grading](course/cases/GR-W-white-belt-grading) | Unseen | Solo, timed, scored |

The Yellow Belt cases:

| Case | The client | You learn |
|---|---|---|
| [IMP-07 Bhavyam Electricals](course/cases/IMP-07-bhavyam-electricals) | Distributor on Tally | A move in the middle of the year, bill by bill |
| [IMP-08 Tantuvika Handloom](course/cases/IMP-08-tantuvika-handloom) | Boutique on a Google Sheet | Sizes and colours, a shop and a fair |
| [IMP-09 Ekansh Pipes](course/cases/IMP-09-ekansh-pipes) | Pipe trader on Busy | Codes, two price lists, goods and their papers |
| [IMP-10 Arogyadhan Medicals](course/cases/IMP-10-arogyadhan-medicals) | Pharmacy on Marg | Batches, expiry, loose tablets, a recall |
| [IMP-11 Saptak Digital](course/cases/IMP-11-saptak-digital) | Agency on Zoho Books | Projects, hours, dollars, monthly fees |
| [Yellow Belt grading](course/cases/GR-Y-yellow-belt-grading) | Unseen | Old books, solo, scored |

## Set it up

Full steps are in **[SETUP.md](SETUP.md)**. In short:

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
- **Sensei is an AI.** It can be wrong.
- **All companies, people and figures are made up.** The research cites real public Frappe stories as background only.
- **This is not an official Frappe project.** It is my own course, shared as is.

## What is in this repo

| Path | What it is |
|---|---|
| [`course/`](course) | The plan, the research, the build prompt, the cases, the kata and the randori bank |
| [`project/`](project) | The Library files for your Claude project, plus the instructions to paste |
| [`skill/dojo/`](skill/dojo) | The dojo skill: how Sensei teaches, checks and saves |
| [`app/`](app) | The Dojo app source: `index.html`, the icon and the data it reads |
| [`dist/`](dist) | Ready files: `dojo.skill` and the one-file app `dojo-app.html` |
| [`docs/`](docs) | How the course and the Library work, in detail |
| [`scripts/`](scripts) | `build.py` rebuilds `dist/` and checks the content; `draw_icon.py` draws the icon |

## Help make it better

Found a wrong fact? Have a real onboarding story that would make a good case (no customer names)? Open an issue or a pull request. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Credits

Built by [Mauli Mogal](https://github.com/MauliMogal) with Claude. The Library tickets are based on Frappe's public knowledge base at [support.frappe.io/help](https://support.frappe.io/help). ERPNext, Frappe HR, Frappe CRM, Helpdesk and Frappe Cloud are open source products by Frappe Technologies.

## License

[MIT](LICENSE)
