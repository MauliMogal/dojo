# Design notes

How the Dojo app looks and why. Read this before you change a screen.

## The one question
Every screen answers one question. The answer is at the top, and it carries the only black button.

| Screen | Question it answers | Black button |
|---|---|---|
| Today | What do I do now? | Start or continue with Sensei |
| Clients | Who is next? | None. Rows open the client |
| A client | What is left with this client? | Start or continue with Sensei |
| The client room | What do I say or do now? | Send, once there is something to send |
| Belts | How far am I? | Start the grading, once it is open |
| Progress | Where do I lose marks? | None |
| Team | Who practises with me, and where are they? | Share Dojo |
| First week | Is my customer ready for go-live? | Add a customer |
| A customer: their week, on their site, result | What do I choose, what do I do there, what do I fix before go-live? | Let Claude set it up, Copy the page, Plan the last call |
| Stations | What should I look up or drill? | None. A station opens with its own button |
| Tickets | What would support ask me? | Take today's ticket |
| A Library session | What do I answer? | Send, once there is something to send |
| Settings | How is my Dojo set up? | None |

## One place
The first version had two halves: this app, and a Claude chat for the real work. The learner had to carry a line from one to the other. That was wrong, so now the client room holds the whole job.

- The black button opens the room. Nothing to copy, nothing to paste, no project, no skill.
- One chat lasts for the whole client. It never "ends". You leave and come back.
- The talk is the page. Steps, pack, messages and notes stand beside it, because you need them while you talk.
- People have voices. A client's words sit in a grey bubble with a name and a channel. Sensei speaks without a bubble. You always know who is talking.
- Proof goes in where the talk is: drop a file, paste a picture. Sensei says first what it wants to see.
- A site check reads like a list: a green Pass or an amber Fix in front of each line.
- The app keeps the books. Sensei's hidden tags tick milestones, file messages, save checks, facts and scores. What changed is said in one quiet line under the message, never the tag itself.
- The coach notes hold the answers. No screen ever shows them.
- Time counts by itself. Leaving logs it, with an undo.

## Rules
1. **The work comes first.** Clients and belts lead. The Library helps, and looks like help.
2. **Frappe's look, on purpose.** Colours, type sizes, spacing, radius and shadows are the values of Espresso, the design system in frappe-ui. A learner spends the day in ERPNext and CRM. The Dojo should feel like the next tab.
3. **Colour has a meaning.** Blue: in progress, or next. Green: done. Amber: needs you. Red: failed. Belt colours belong to belts. Nothing else is coloured.
4. **One bold thing: the wall.** In a real dojo, wooden name plates hang on the wall in order of rank. Here every client you take live gets a plate. The plate you are working on stands on Today and on the client's page, and the wood rises with every milestone. A belt's rail stays pale until you earn the belt. On the Team page people hang where they stand. Keep everything around it quiet.
5. **Motion shows a change.** A new plate swings into place, once. The wood rises when you tick a milestone. The day you earn a belt, all its plates swing in. Nothing moves for decoration, and nothing moves at all when the system asks for less motion.
6. **Undo, not "Are you sure?".** Ticks, hours, messages and ended sessions can be undone from the message that confirms them. Only wiping progress asks first.
7. **Nothing gets lost.** Drafts, open sessions, opened sections and the page you were on survive a reload or a change made on another device. The save state is always visible.
8. **Quiet lists.** A row that has nothing to report shows no status. "Not started" 35 times is noise. "In progress" twice is news.
9. **Say it plainly.** Buttons say what happens. Empty places say what will show up there and what to do. No made-up words without an explanation: "How it works" lists them all.

## First week, the page for customers
This page doesn't live in Dojo. It lives on the customer's site, and it is used by people who have never heard of Dojo.

- **The app is the main thing.** ERPNext, Frappe HR, Frappe CRM or Helpdesk gets the wide side of the screen. The messages get 400 px, and one click hides them.
- **It speaks like people do.** A supplier writes, a customer writes, the owner asks. The page itself says only what it sees: "I see your bill. Look again before you submit it."
- **It says what, not how bad.** "The message says 48. You have 49." No red, no score, no points while they work.
- **Help comes when asked.** Steps are closed until the person presses "Show me how". Then they tick themselves.
- **The same values as Dojo,** in one file, inside a shadow root, so that the site's own styles can't reach it. It follows the app's light or dark.
- **Three rules for the code:** it only reads, it calls no other site, and it holds no two curly brackets in a row. The build checks all three.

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
- Every page is a function that returns HTML. `paint()` compares it with what is on screen and changes only what differs. So focus, scroll and half-typed text survive a change from another device. While a session is open, the page behind it is empty.
- Clicks go through one listener: `data-do="name"` calls `DO.name`.
- Pages have an address: `#today`, `#clients`, `#client-imp-08`, `#client-imp-08-messages`, `#client-imp-08-pack`, `#client-imp-08-notes`, `#belts`, `#progress`, `#team`, `#week`, `#stations`, `#tickets`, `#preferences`, `#session`. Back works.
- The client room: `4b-case.js` holds Sensei's rules, the state it gets with every message, the voices and the tags. `9b-room.js` holds the screen, the side panel and the file reader (an Excel file is read in the page, without a library).
- First week: `7c-week.js` is the part in Dojo, and `7c-apps.js` is what it says about each app. `src/week/` holds the pages for the customer's site, one for each app, built into `dist/first-week*.html`. Dojo writes the settings into the page and copies it.
- `tests/` drives the real page in a real browser. `test_room.py` plays whole client talks. `test_week.py` plays the week of every app. `test_look.py` checks every page on ten screen sizes, in light and dark, against axe-core.

## Credits
Design values from [frappe-ui](https://github.com/frappe/frappe-ui) (MIT). Icons from [Lucide](https://lucide.dev) (ISC). [Inter](https://rsms.me/inter) by Rasmus Andersson (SIL Open Font License 1.1).
