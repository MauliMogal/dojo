# Design notes

How the Dojo app looks and why. Read this before you change a screen.

## The one question
Every screen answers one question. The answer is at the top, and it carries the only black button.

| Screen | Question it answers | Black button |
|---|---|---|
| Today | What do I do now? | Start or continue with Sensei |
| Clients | Who is next? | None. Rows open the client |
| A client | What is left with this client? | Start or continue with Sensei |
| Belts | How far am I? | Start the grading, once it is open |
| Progress | Where do I lose marks? | None |
| Team | Who practises with me, and where are they? | Share Dojo |
| Stations | What should I look up or drill? | None. A station opens with its own button |
| Tickets | What would support ask me? | Take today's ticket |
| A session | What do I answer? | Send, once there is something to send |
| Settings | How is my Dojo set up? | None |

## The loop
The app has two halves, and the learner moves between them all day. Here they see what is next. In a Claude chat they do the work with Sensei. The result comes back here by itself.

The step from one half to the other must cost nothing:
- The black button copies the line Sensei understands and opens the Learn project. Without a project it opens a new chat with the line already in it.
- The sentence under the button explains this three times. Then it moves into the button's tip.
- The button starts a quiet clock. Back on Today, one tap logs the time.
- News from the chat (a message, a milestone, a score) shows up as one short message with a way to see it.
- What a site check found stands on Today until it is fixed. "Check again" copies the line for a new check.

## Rules
1. **The work comes first.** Clients and belts lead. The Library helps, and looks like help.
2. **Frappe's look, on purpose.** Colours, type sizes, spacing, radius and shadows are the values of Espresso, the design system in frappe-ui. A learner spends the day in ERPNext and CRM. The Dojo should feel like the next tab.
3. **Colour has a meaning.** Blue: in progress, or next. Green: done. Amber: needs you. Red: failed. Belt colours belong to belts. Nothing else is coloured.
4. **One bold thing: the wall.** In a real dojo, wooden name plates hang on the wall in order of rank. Here every client you take live gets a plate. The plate you are working on stands on Today and on the client's page, and the wood rises with every milestone. A belt's rail stays pale until you earn the belt. On the Team page people hang where they stand. Keep everything around it quiet.
5. **Motion shows a change.** A new plate swings into place, once. The wood rises when you tick a milestone. The day you earn a belt, all its plates swing in. Nothing moves for decoration, and nothing moves at all when the system asks for less motion.
6. **Undo, not "Are you sure?".** Ticks, hours, messages and ended sessions can be undone from the message that confirms them. Only wiping progress asks first.
7. **Nothing gets lost.** Drafts, open sessions, opened sections and the page you were on survive a reload or an update from a chat. The save state is always visible.
8. **Quiet lists.** A row that has nothing to report shows no status. "Not started" 35 times is noise. "In progress" twice is news.
9. **Say it plainly.** Buttons say what happens. Empty places say what will show up there and what to do. No made-up words without an explanation: "How it works" lists them all.

## Building blocks
- **Type:** Inter, 13 to 24 px. Regular is weight 420, titles are 500 or 600. Numbers in columns use tabular figures.
- **Grey text:** `--ink-gray-6` is the lightest grey for text that matters. It passes 4.5 to 1 on white and on dark.
- **Lists, not cards.** A box is only for one object: a dialog, a form, the wall. Repeated things are rows.
- **Buttons:** solid (one a screen), subtle (the default), ghost (inside rows and headers). 28, 32 or 40 px high. At least 40 px on touch.
- **Status:** a dot and a word, as in Frappe CRM lists. Pills only for counts.
- **The head of a client** is the same everywhere: big plate, belt, name, status, what is next, black button. On a phone the plate floats, and the button gets the full width.
- **Read and note.** On a wide screen your notes, the list of sections and the client's files stay beside the client pack while you scroll. On a phone the notes have their own tab.
- **Pages inside a page** (a client) show the way back in the header, then their short name: Clients / IMP-08. The full name is the title below.
- **Dialogs** are native `<dialog>` elements. The main button has the focus, so Enter goes on. On a phone they become bottom sheets.
- **Icons:** Lucide, 16 px, 1.5 px line.

## How it is built
- `src/` holds the parts: `app.html`, `css/`, `js/`. `python3 scripts/build.py` joins them into one readable page, `app/index.html`. Edit `src/`, never `app/index.html`.
- Every page is a function that returns HTML. `paint()` compares it with what is on screen and changes only what differs. So focus, scroll and half-typed text survive an update from a chat.
- Clicks go through one listener: `data-do="name"` calls `DO.name`.
- Pages have an address: `#today`, `#clients`, `#client-imp-08`, `#client-imp-08-messages`, `#client-imp-08-pack`, `#client-imp-08-notes`, `#belts`, `#progress`, `#team`, `#stations`, `#tickets`, `#preferences`, `#session`. Back works.
- `tests/` drives the real page in a real browser. `test_look.py` checks every page at eight widths, in light and dark, against axe-core.

## Credits
Design values from [frappe-ui](https://github.com/frappe/frappe-ui) (MIT). Icons from [Lucide](https://lucide.dev) (ISC). [Inter](https://rsms.me/inter) by Rasmus Andersson (SIL Open Font License 1.1).
