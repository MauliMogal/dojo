# Contributing

Thanks for helping. Three kinds of help matter most: fixing wrong facts, adding good tickets, and turning a real onboarding into a case.

## Fix a wrong fact

ERPNext and Frappe Cloud change often. If a menu path, setting or rule is wrong:

1. Open an issue with the "Wrong fact" template, or edit the file directly in a pull request.
2. Say which version you checked on, and link the doc or knowledge base article.

If you aren't sure of a rate, limit or menu path, mark it `VERIFY` instead of guessing.

## Add or change a case

A case is a folder in `course/cases/`: client pack, coach notes, build script and `files/`. The standard is in `course/PLAN.md`. Rules:

- Every expected number comes from the build script. It uses `scripts/caselib.py`, and fails if a computed number is missing from the coach notes.
- After a change, run the case's own script, then `scripts/build.py`.
- Before a case counts as done, enter it on an empty 16.60 test site from the first item to the last ticket. Put what surprised you in `skill/dojo/references/site-facts.md`.
- New names only. Check the company name on the web first. **Never use a real customer's name, files or numbers.**

## Change the app

1. Read [docs/design.md](docs/design.md) first. It says how the app should look and feel.
2. Edit the files in `src/`. `app/index.html` is built from them, so never edit it by hand.
3. Run `python3 scripts/build.py`.
4. Run the checks: `python3 tests/test_pages.py`, `test_room.py`, `test_again.py`, `test_saving.py`, `test_week.py`, `test_look.py`, `test_packs.py`, `test_file.py` and `test_random.py`. They need Python with Playwright (`pip install playwright`, then `playwright install chromium`). For the accessibility rules, also run `npm i axe-core`.
5. Look at it: `python3 tests/shots.py out` takes a picture of every page.

## Change First week

The pages for customers' sites are in `src/week/`: what they share, and one folder for each app. Read [docs/first-week.md](docs/first-week.md) first.

- They may only read. The build stops if it finds a call that could write.
- After a change in a shared file, play all four try-outs: `python3 tests/test_week.py` does it.
- After a change in one app, play its week on an empty site, with a login that has real roles, not as Administrator. Use version 16.60, and for Frappe CRM and Helpdesk also the newest one: their screens change faster.
- Every text is in a file with `words` in its name, so that it can be translated. Names of buttons and fields go in `backticks` and stay in English.
- Give a new job a name (`j_`), and put it into a group in `src/js/7c-apps.js`.

## Add a ticket

Good tickets come from real problems. Add them to `project/case-bank.md`, under the right section, with the next free ID. Use this format:

```
### C126 · ACC-05 · Level 2 · ERPNext
**Customer says:** "The customer's words, in their voice."
**Hidden cause:** What is really wrong.
**Ask first:** The 2 or 3 questions that find the cause.
**Fix:** The steps, in order.
**Prove it:** What the learner does on their own site to show it works.
**Escalate when:** When to send it to support or a partner. "Never" for a how-to.
**Source:** KB "Article title" (article ID), or the docs page.
```

Rules:

- The second field is the node ID from `project/skill-map.md`. The node must exist.
- Level 1 has one cause. Level 2 needs 2 or 3 questions. Level 3 needs reports or logs.
- Use names from the world bible: Kranti Motors, Farah, Pune Wheels, and so on. **Never use a real customer's name or data.**
- Only include a ticket you can back with a source.

## Add or change a skill

Skills live in `project/skill-map.md`. Each row has an ID, a name, prerequisites, a mission and a check. If you add a node, also add it to the level targets in `project/levels.md` and in `targets()` in `src/js`.

## Writing rules

Plain English. Short sentences. One idea per sentence. Active voice. No em dashes. Rupees and Indian terms.

## Build and check

After any change, run:

```
python3 scripts/build.py
```

It copies `project/` into `app/data/`, builds `app/data/course.json` from the plan, the cases, the kata and the randori bank, rebuilds `dist/dojo-app.html` and `dist/dojo.skill`, and checks the content: no em dashes, unique case IDs, and every case and prerequisite points to a real node. Commit the rebuilt files with your change.
