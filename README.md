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
| IMP-01 Pramukh Print Studio (White Belt) | Done: [course/cases/IMP-01-pramukh-print-studio](course/cases/IMP-01-pramukh-print-studio) |
| Other cases | Being built, one belt ahead of the learner |
| Dojo app | Library views done (Today, Map, Tickets, Progress). Clients, case view and belts are being added |
| dojo skill | Library done. Case coaching is being added |

## Set it up

Full steps for the Library and the app are in **[SETUP.md](SETUP.md)**. In short:

1. Create a Claude project called **Learn** and add the five files in [`project/`](project).
2. Add the skill: [`dist/dojo-skill.zip`](dist/dojo-skill.zip).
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
- **Facts change.** Menus move between versions. Sensei trusts your screen over its memory.
- **Sensei is an AI.** It can be wrong.
- **All companies, people and figures are made up.** The research cites real public Frappe stories as background only.
- **This is not an official Frappe project.** It is my own course, shared as is.

## What is in this repo

| Path | What it is |
|---|---|
| [`course/`](course) | The plan, the research, the build prompt and the cases |
| [`project/`](project) | The Library files for your Claude project, plus the instructions to paste |
| [`skill/dojo/`](skill/dojo) | The dojo skill: how Sensei teaches, checks and saves |
| [`app/`](app) | The Dojo app source: `index.html`, the icon and the data it reads |
| [`dist/`](dist) | Ready files: `dojo-skill.zip` and the one-file app `dojo-app.html` |
| [`docs/`](docs) | How the Library works, in detail |
| [`scripts/`](scripts) | `build.py` rebuilds `dist/` and checks the content; `draw_icon.py` draws the icon |

## Help make it better

Found a wrong fact? Have a real onboarding story that would make a good case (no customer names)? Open an issue or a pull request. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Credits

Built by [Mauli Mogal](https://github.com/MauliMogal) with Claude. The Library tickets are based on Frappe's public knowledge base at [support.frappe.io/help](https://support.frappe.io/help). ERPNext, Frappe HR, Frappe CRM, Helpdesk and Frappe Cloud are open source products by Frappe Technologies.

## License

[MIT](LICENSE)
