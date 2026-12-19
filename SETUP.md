# Setup

About 15 minutes. Do the steps in order. Each step says how you know it is done.

## Before you start

Download the repo. On GitHub, select **Code**, then **Download ZIP**, and unzip it. You need these files:

- `project/skill-map.md`, `project/levels.md`, `project/weights.md`, `project/world-bible.md`, `project/case-bank.md`
- `project/INSTRUCTIONS.md`
- `dist/naval-skill.zip`
- `dist/naval-app.html` (only for the app; Naval's portrait is inside it)

## Step 1: Get a practice site

You need an ERPNext v16 site you can break.

1. Go to [frappecloud.com](https://frappecloud.com) and create a site with ERPNext. Add India Compliance and Frappe HR if you want the GST and HR tracks.
2. Run the setup wizard. Create the company **The Coffee Company (Learn)**. Use the details in `world-bible.md`.

If a colleague shares the site with you, create your own company and work only in it.

**Done when:** you can log in to your site and see your company.

## Step 2: Create the Learn project

1. In Claude, create a new project. Call it **Learn**.
2. Add the five files from `project/` to the project's files: `skill-map.md`, `levels.md`, `weights.md`, `world-bible.md` and `case-bank.md`.

Don't add `INSTRUCTIONS.md` as a file. You paste it in step 4.

**Done when:** the project shows five files.

## Step 3: Add the Naval skill

1. In Claude, open **Plugins** in the sidebar ([claude.ai/plugins](https://claude.ai/plugins)).
2. Select **Add**, then **Upload plugin**, and pick `naval-skill.zip`. The upload takes skill ZIP files too.
3. Make sure the skill is turned on.

Some accounts still show **Customize** instead of Plugins. There, add it under Skills. On Team and Enterprise plans, your organization must allow skills.

**Done when:** you see "naval" in your list of skills.

## Step 4: Paste the project instructions

1. Open `project/INSTRUCTIONS.md`.
2. Copy everything below the line into the Learn project's instructions.
3. Fill in your name, your site, and whether the site is shared. For "My Naval app", write `none` for now. Step 5 gives you the link.

**Done when:** the instructions show your name and site.

## Step 5: Build your Naval app (optional, recommended)

The app gives you buttons, a skill map and a ticket list instead of plain chat. It keeps your progress in its own save file, and your Learn chats use the same file.

1. Start a chat in Claude. Attach `dist/naval-app.html`.
2. Send this:

   > Make this file an artifact called Naval. Publish the file as it is, with no changes. Give it these capabilities: a database (db), file uploads (assets), AI inside the page (sample, with images), dictation, desktop, and ui with claims "all". Then give me the link.

3. Open the link Claude gives you. You should see the Today screen with **L1 Explorer**.
4. Copy the link. Put it in your project instructions: `My Naval app: <your link>`.
5. In the app, open **Settings**. Add your first name and a photo. Your photo shows next to your answers.
6. Optional: in Settings, select **Install as app** to use it as a desktop app. On your phone, open it from your artifacts in the Claude app.

If Claude can't add a database or AI to artifacts on your account, skip the app. Naval in chat saves to a `progress.md` file instead.

**Done when:** the app opens, and your instructions have its link.

## Step 6: Start

In the Learn project, start a chat and type **start**. Or press **Start session** in the app.

The first session asks a few questions and offers a 10-question placement check. Then you start with ERP-01, "What an ERP is".

Type **help** at any time to see every command.

## Commands

| Command | What it does |
|---|---|
| `start` | Reviews, one skill, one ticket |
| `teach me X` | Teach any topic. Naval finds it on the map or adds it |
| `ticket` | One support ticket. `ticket ACC` picks a track. `ticket C42` picks a case |
| `shift 10` | 10 tickets in a row, timed, no hints |
| `boss ACC` | A boss fight for a track |
| `implement` | L3 implementation role-play with Farah and Kiran |
| `exam` | The exit exam for your level |
| `farah` | Talk to Farah, the anxious owner |
| `check` | Grade your work. Paste a report or attach a screenshot |
| `status` | Where you stand |
| `wrap up` | Save and end the session |

## Updating

When this repo changes, download it again and replace the five files in your Learn project. Upload the new skill zip.

If an update adds a capability (this one added file uploads, for photos), include it when you ask Claude to update the artifact.

For the app, attach the new `dist/naval-app.html` in a chat and ask Claude to update your Naval artifact with it. Your progress stays: it lives in the app's save file, not in the files.

## Problems

- **Naval doesn't follow the method.** Check that the naval skill is on, and that you are chatting inside the Learn project.
- **Chat and app show different progress.** Check the app link in your project instructions. Then type `status` in chat and compare it with the app's Today screen.
- **The app says "This device only".** The app has no database yet. Ask Claude to add the database (db) capability to your Naval artifact.
- **The Mic button doesn't type.** Claude's voice typing works when Naval is open in the main Claude window or a Chrome tab. In the installed desktop app, use your Mac's dictation instead: press the Fn (globe) key twice. On a phone, use the mic key on your keyboard. The app shows the right tip when you press Mic.
- **I left a session halfway.** Press Back any time. The session is saved under **Ongoing sessions** on Today, on every device. Resume it, or End it.
- **A fact looks wrong.** Trust your screen. Then open an issue so it gets fixed for everyone.
