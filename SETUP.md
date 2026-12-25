# Setup

**Did a colleague share Dojo with you?** Then skip this page. Open the link, type your name, and start.

Everything below is for your own copy. It takes about five minutes.

## Step 1: Make your copy of the app

1. Download [`dist/dojo-app.html`](dist/dojo-app.html). It is one file with the whole course in it.
2. Start a chat in Claude and attach the file.
3. Send this:

   > Make this file an artifact called Dojo. Publish the file as it is, with no changes. Give it these capabilities: a database (db), AI inside the page (sample, with images), file uploads (assets), dictation, desktop, user with the scope "profile", and ui with claims "all". Give the database these rules: `dojo` read owner, write owner. `naval` read owner, write owner. `team` read view, write owner. `team/{self}` write interact. Then give me the link.

4. Open the link and type your name.

**Done when:** you see your first client, Pramukh Print Studio.

## Step 2: Take your first client live

1. Read the client pack. Write down what you want to ask.
2. Press **Start with Sensei**. Claude asks once if Dojo may use it. Choose **Allow**.
3. Sensei plays the client and hands you one step at a time. You do every step yourself, on a fresh practice site.
4. For the site: go to [frappecloud.com](https://frappecloud.com) and create one for this client only. The client pack says which apps it needs. The course is made for version 16.60.
5. After a step, press **Check my site**. Sensei says what it wants to see. In a report: the three dots, **Export**. In a list: tick the rows, **Actions**, **Export**. Drop the file into the chat. For settings, a screenshot is enough.

You can leave at any time. The chat, your milestones and your hours are saved. Go on later, on any device.

**Done when:** the client's plate hangs on your wall.

## Step 3: The Library (optional)

Stations and tickets need an ERPNext site you can break. One site is enough for all of them.

1. Create a site with ERPNext. Add India Compliance and Frappe HR if you want the GST and HR stations.
2. Run the setup wizard. Create the company **Kranti Motors (Learn)**, with the details in [`world-bible.md`](project/world-bible.md).
3. In Dojo, open **Settings** and write the site's address under Library practice site.

If a colleague shares a site with you, create your own company and work only in it. Turn on "Other people use this site too" in Settings.

## Learn with colleagues

1. Open **Team** in the app and press **Share Dojo**. Give people Contributor access. As a Viewer they can look, but nothing they do is saved.
2. Press **Copy an invite** and send it to them. (Your copy needs its own address for that: ask Claude to put the link of your artifact into `data/app.json`, as `{"url": "your link"}`.)
3. They open the link and type their name. That is all.

Everyone has their own chats, save file and dates. On the Team page people see each other's belt, current client and clients live. Nobody sees scores, notes, messages or chats.

Two things to know. Every answer from Sensei counts toward the Claude usage of the person who asks. And people who can open the app can also open its data files, the coach notes too: tell them not to look.

## Updating

Attach the new `dist/dojo-app.html` in a chat and ask Claude to update your Dojo artifact with it. Your progress stays: it lives in the app's save file, not in the files. If an update needs a new capability, it stands in step 1.

## Problems

- **"Sensei needs Claude".** You opened the file outside Claude. Open the artifact.
- **The app says "Saved in this browser only".** It has no database yet. Ask Claude to add the database (db) capability to your artifact.
- **A colleague's work is not saved.** They have Viewer access. Give them Contributor access.
- **"Claude can't answer right now".** Your usage limit is reached, or too many questions ran at once. Your chat is safe. Go on later.
- **A screenshot is hard to read.** Zoom in on the part that matters, or send the export.
- **Sensei lost the thread.** Ask "Where were we?". If that does not help, open the client, the three dots, **Start a new chat**. Your milestones, checks and Sensei's own notes stay.
- **The mic button does not type.** Voice typing works when Dojo is open in the main Claude window or a Chrome tab. In the installed app, use your computer's own dictation. On a phone, use the mic key on your keyboard.
- **A fact looks wrong.** Trust your screen. Then open an issue, so it gets fixed for everyone.

## If you like a normal Claude chat better

The app is all you need. But Sensei also exists as a skill, for a chat in a Claude project. It can then look at your site itself, read only, through Chrome or a site connector.

1. In Claude, open **Plugins**, press **Add**, and upload [`dist/dojo.skill`](dist/dojo.skill). (If you see Customize in place of Plugins, add it there under Skills.)
2. Create a project called **Learn**. Add the five `.md` files from [`project/`](project), without `INSTRUCTIONS.md`.
3. Paste the text of [`project/INSTRUCTIONS.md`](project/INSTRUCTIONS.md) into the project's instructions and fill in the lines in square brackets.
4. For a client, add its client pack, its coach notes and the text files from `files/` to the project. Then type `Start IMP-01 Pramukh Print Studio.`

With the link of your app in the instructions, chat and app write the same save file. Milestones, messages, checks and scores match. The talk itself does not move over.

| Command | What it does |
|---|---|
| `Start IMP-01` | Start a client. `Continue IMP-01 from M3` picks it up again |
| `check my site` | Check the current milestone, read only |
| `kata`, `randori` | The daily drill, and a client conversation |
| `log 2 hours` | Add hours to the plan |
| `Start the White Belt grading` | The unseen client that earns the belt |
| `start`, `teach me X`, `ticket`, `shift 10` | The Library: a session, any topic, one support ticket, ten in a row |
| `boss ACC`, `exam`, `implement`, `farah` | A boss fight, the level exam, the long project, a call with the owner |
| `status`, `wrap up`, `help` | Where you stand, save and end, every command |
