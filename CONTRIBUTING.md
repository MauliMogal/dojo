# Contributing

Thanks for helping. Two kinds of help matter most: fixing wrong facts, and adding good tickets.

## Fix a wrong fact

ERPNext and Frappe Cloud change often. If a menu path, setting or rule is wrong:

1. Open an issue with the "Wrong fact" template, or edit the file directly in a pull request.
2. Say which version you checked on, and link the doc or knowledge base article.

If you aren't sure of a rate, limit or menu path, mark it `VERIFY` instead of guessing.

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
- Use names from the world bible: The Coffee Company, Farah, Brew Lane Cafe, and so on. **Never use a real customer's name or data.**
- Only include a ticket you can back with a source.

## Add or change a skill

Skills live in `project/skill-map.md`. Each row has an ID, a name, prerequisites, a mission and a check. If you add a node, also add it to the level targets in `project/levels.md` and in `targets()` in `app/index.html`.

## Writing rules

Plain English. Short sentences. One idea per sentence. Active voice. No em dashes. Rupees and Indian terms.

## Build and check

After any change, run:

```
python3 scripts/build.py
```

It copies `project/` into `app/data/`, rebuilds `dist/naval-app.html` and `dist/naval-skill.zip`, and checks the content: no em dashes, unique case IDs, and every case and prerequisite points to a real node. Commit the rebuilt files with your change.
