# Learn ERPNext with Claude

A hands-on, gamified way to learn ERPNext, the Frappe apps and Frappe Cloud with Claude.

Your coach is **Naval**, a Frappe coach built as a Claude skill. You don't read chapters. You build a fictional company, **Kranti Motors**, an electric scooter startup, on a real ERPNext site. Everyone knows a scooter and its parts, so the business is easy, and only the ERPNext ideas are new. Then you fix support tickets like the ones real customers send.

![The Naval app: Today view](docs/screenshot.png)

## Why I built this

I work on Onboarding at Frappe. My job is to get customers live fast, so I need to know ERPNext deeply.

See, docs and courses teach features. Customers don't ask about features. They ask "why won't this invoice submit?" So I built a coach that teaches the way the work happens: do it on a real site, then solve real-style problems.

Think of it like learning to drive. You can read the manual, but you learn on the road.

## What you get

- **147 skills and 14 boss fights** in 17 tracks: ERP basics, setup, selling and buying, accounting, stock, manufacturing, GST, Frappe Cloud, Framework basics, Frappe HR and payroll, CRM and other apps, support, implementation, and a Tally path at the end.
- **125 support tickets.** Each is a real problem type from Frappe's public knowledge base. Naval plays the customer. You ask questions, find the root cause, fix it and write the reply.
- **5 levels.** L1 Explorer touches everything once. L2 Operator runs a full month. L3 Implementer runs a full implementation for the owner, Farah. L4 Champion builds the company again in Tally and migrates it. L5 Mentor is optional.
- **Depth that matches importance.** Core skills go deep. Rare ones stay short. You don't spend a week on a module nobody uses.
- **Learning that sticks.** Spaced reviews, a hint ladder, teach-backs and mixed practice. XP and ranks, from Trainee to Plant Head, just for fun.
- **Less typing.** When Naval asks about a list, you tap a choice for each item or fill one box per item. No copying the list.
- **The Naval app (optional).** A clean, Frappe-style app for your sessions. It saves your progress in one place, and your Claude chats read the same save. Leave a session halfway and pick it up later from **Ongoing sessions**, on any device. Add your name and photo so sessions feel like a real chat.

## How a session works

1. **Reviews first.** 5 minutes of quick recall on what is due.
2. **One skill.** Worked example, practice with blanks, then a solo task on your site.
3. **One ticket.** A customer problem from the case bank.
4. **Save.** Your progress updates.

When you hit every target in a level, the exit exam opens: a capstone task, a ticket shift and a short oral.

More detail: [docs/how-it-works.md](docs/how-it-works.md).

## Set it up

It takes about 15 minutes. Full steps are in **[SETUP.md](SETUP.md)**.

1. Get a practice ERPNext site. A Frappe Cloud trial site works.
2. Create a Claude project called **Learn** and add the five files in [`project/`](project).
3. Add the skill: [`dist/naval-skill.zip`](dist/naval-skill.zip).
4. Paste [`project/INSTRUCTIONS.md`](project/INSTRUCTIONS.md) into the project instructions.
5. Optional: turn [`dist/naval-app.html`](dist/naval-app.html) into your own Naval app.
6. Type **start**.

## What you need

- A Claude account with Projects and skills.
- For the app: Claude artifacts that can keep data and use AI inside the page. If you don't have these, learn in chat only. Everything still works.
- A practice ERPNext site on v16. Use a site you can break. Never practise on a live company.

## Be aware

- **It is built for India.** GST, TDS, Tally and rupees are part of the path. If you are outside India, tell Naval to skip the GST and Tally tracks.
- **Facts change.** Menu names and limits move between versions. Naval marks anything it is unsure of as VERIFY. Check [docs.frappe.io](https://docs.frappe.io) when it does.
- **Naval is an AI.** It can be wrong. Trust your screen over its memory.
- **All company data is made up.** Tax rates in the world bible are placeholders.
- **This is not an official Frappe project.** It is my own learning system, shared as is.

## What is in this repo

| Path | What it is |
|---|---|
| [`project/`](project) | The five files for your Claude project, plus the instructions to paste |
| [`skill/naval/`](skill/naval) | The Naval skill: how lessons, tickets, levels and saves work |
| [`app/`](app) | The Naval app source: `index.html` and the data it reads |
| [`dist/`](dist) | Ready files: `naval-skill.zip` and the one-file app `naval-app.html` |
| [`docs/`](docs) | How it works, in detail |
| [`scripts/build.py`](scripts/build.py) | Rebuilds `dist/` and checks the content |

## Help make it better

Found a wrong fact? Have a real problem that would make a good ticket? Open an issue or a pull request. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Credits

Built by [Mauli Mogal](https://github.com/MauliMogal) with Claude. The tickets are based on Frappe's public knowledge base at [support.frappe.io/help](https://support.frappe.io/help). ERPNext, Frappe HR, Frappe CRM, Helpdesk and Frappe Cloud are open source products by Frappe Technologies.

## License

[MIT](LICENSE)
