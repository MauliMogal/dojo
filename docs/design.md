# Design notes

How the Dojo app looks and why. Read this before you change a screen.

## The one question
Every screen answers one question. The answer is at the top, and it carries the only black button.

| Screen | Question it answers | Black button |
|---|---|---|
| Today | What do I do now? | Continue with Sensei |
| Clients | Who is next? | None. Rows open the client |
| A client | What is left with this client? | Continue with Sensei |
| Belts | How far am I? | Start the grading, once it is open |
| Progress | Where do I lose marks? | None |
| Stations | What should I look up or drill? | None. A station opens with its own button |
| Tickets | What would support ask me? | Take today's ticket |
| Settings | How is my Dojo set up? | None |

## Rules
1. **The work comes first.** Clients and belts lead. The Library helps, and looks like help.
2. **Frappe's look, on purpose.** Colours, type sizes, spacing, radius and shadows are the values of Espresso, the design system in frappe-ui. A learner spends the day in ERPNext and CRM. The Dojo should feel like the next tab.
3. **Colour has a meaning.** Blue: in progress. Green: done. Amber: needs you. Red: failed. Belt colours belong to belts. Nothing else is coloured.
4. **One bold thing: the wall.** In a real dojo, wooden name plates hang on the wall in order of rank. Here every client you take live gets a plate. It hangs on the Belts page, and the plate you are working on stands on Today. Keep everything around it quiet.
5. **Undo, not "Are you sure?".** Ticks, hours, messages and ended sessions can be undone from the message that confirms them. Only wiping progress asks first.
6. **Nothing gets lost.** Drafts, open sessions and the page you were on survive a reload. The save state is always visible.
7. **Say it plainly.** Buttons say what happens. Empty screens say what to do next. No made-up words without an explanation: "How it works" lists them all.

## Building blocks
- **Type:** Inter, 13 to 24 px. Regular is weight 420, titles are 500 or 600. Numbers in columns use tabular figures.
- **Grey text:** `--ink-gray-6` is the lightest grey for text that matters. It passes 4.5 to 1 on white and on dark.
- **Lists, not cards.** A box is only for one object: the client's details, a dialog, a form. Repeated things are rows.
- **Buttons:** solid (one a screen), subtle (the default), ghost (inside rows and headers). 28, 32 or 40 px high. At least 40 px on touch.
- **Status:** a dot and a word, as in Frappe CRM lists. Pills only next to a title.
- **Dialogs** are native `<dialog>` elements. On a phone they become bottom sheets.
- **Icons:** Lucide, 16 px, 1.5 px line.

## How it is built
- `src/` holds the parts: `app.html`, `css/`, `js/`. `python3 scripts/build.py` joins them into one readable page, `app/index.html`. Edit `src/`, never `app/index.html`.
- Every page is a function that returns HTML. `paint()` compares it with what is on screen and changes only what differs. So focus, scroll and half-typed text survive an update from a chat.
- Clicks go through one listener: `data-do="name"` calls `DO.name`.
- Pages have an address: `#today`, `#clients`, `#client-imp-08`, `#belts`, `#progress`, `#stations`, `#tickets`, `#preferences`, `#session`. Back works.

## Credits
Design values from [frappe-ui](https://github.com/frappe/frappe-ui) (MIT). Icons from [Lucide](https://lucide.dev) (ISC). [Inter](https://rsms.me/inter) by Rasmus Andersson (SIL Open Font License 1.1).
