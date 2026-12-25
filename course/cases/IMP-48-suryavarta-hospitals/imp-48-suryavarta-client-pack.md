# IMP-48 Suryavarta Hospitals: client pack

Dojo, Brown Belt (Manufacturing and Complex), stretch case. Two hospitals, 640 people, four departments that help them. The customers of this helpdesk are the hospital's own nurses. And one of the four departments has secrets.
Everything here is fictional practice data: the hospitals, people, addresses and problems.

You read this file. Don't open `imp-48-suryavarta-coach-notes.md`: it holds the hidden facts, curveballs and answers.

## How this case works
- **Your site:** a fresh Frappe Cloud site for this client with **Helpdesk only**.
- **Your coach:** Sensei plays the client (Ashlesha, the director, four heads of department, nurses). Brown Belt: client only while you work, review after each milestone.
- **Checks:** press "Check my site" in the chat. Sensei says what it wants to see: an export, a pasted list or a screenshot. Never send a password or an API key.
- **No real mail:** all addresses here are made up. Switch on "Skip email workflow" (Settings, General) and don't connect a mailbox.
- **You sign in as other people** in this case, again and again. A private window helps.
- **Story dates:** November and December 2026.
- **Time:** about 7 hours, in 3 or 4 sittings.

## What is new here
- **An internal helpdesk.** Nobody pays, nobody has a contract. Everybody works in the same house, and everybody knows everybody.
- **Four teams, one door.** The nurse doesn't know whose job it is. She shouldn't have to.
- **A closed room.** What people write to HR is for HR. Not for IT, not for the director. You find out what "closed" means in a piece of software, and where it isn't closed.
- **Problems that nobody wants.** No software repairs that. A meeting does.

## The handoff from sales
- **Client:** Suryavarta Hospitals, Nagpur. 220 beds in Dhantoli, 60 beds in Hingna. 640 people.
- **Now on:** a mailbox (IT), a register (facility), an Excel (biomedical), WhatsApp and whispers (HR).
- **Sold:** Frappe Helpdesk. No per-user fees.
- **In scope:** one form for everybody, four teams, a promise for each team, what is open today, who sees what, numbers for the director.
- **Out of scope:** the hospital's own software, patients' records, repairs with spare parts and costs, any custom code.
- **Promised date:** Monday 7 December. From this day no department takes a request in any other way, except by phone when it's an emergency.

## Client brief
In Dhantoli there is a sheet of paper on the wall behind the ICU desk, with eleven phone numbers. Six are crossed out. When a monitor fails, a nurse calls biomedical, biomedical says it's the network, IT says it's the monitor. In February the inspectors come and want to see how fast things get repaired. Ashlesha has a register with coffee on it.

In their words:
- Ashlesha: "I don't need software. I need one number that somebody answers. But all right, software."
- A nurse, ICU 1: "I call four people. When the fourth says 'not ours', I cry a bit, and then I hit the thing."
- Vaidehi, HR: "If IT can read it, nobody will write to us. Then you can keep it."

## People you will meet

| Person | Role | What they care about |
|---|---|---|
| Dr Mrunmayee Bhagdikar | Medical director, decides | The inspectors in February. To know everything |
| Ashlesha Khobragade | Head of operations, Project Champion | One door |
| Tushar Meshram, Pranali Uikey, Akshay Lonare | IT | Tickets with a sentence in them |
| Vaidehi Sontakke, Snehal Raut | HR | Trust |
| Gajanan Dhoble, Moreshwar Thakre, Devidas Marbate | Facility | Not running up three floors for nothing |
| Rehan Ansari, Kunal Shende | Biomedical | Machines that patients hang on |
| 24 wards and departments | Nurses, technicians, front desks | That somebody comes |

## Story calendar

| Date (2026) | What happens |
|---|---|
| Thu 26 Nov | Kickoff call (M0) |
| Fri 27 Nov to Tue 1 Dec | Teams, the form, who sees what (M1) |
| Wed 2 Dec | The four heads at one table (M2) |
| Thu 3 and Fri 4 Dec | Promises and logins (M3) |
| Sat 5 Dec, evening | The registers are closed. What is open goes into the site (M4) |
| Mon 7 to Fri 11 Dec | Week 1 (M5) |
| Sat 12 Dec | Training and sign-off (M6) |
| Mon 14 to Fri 18 Dec | Hypercare (M7) |

## What the client sent you
Download these from the case page in the Dojo app, or from the course repo. All from 2 November to 5 December.
1. `imp-48-it-mailbox.csv`: 202 mails to and from IT. Every "RE:" is a mail of its own.
2. `Facility register.xlsx`: 140 lines, and a second sheet "Who does what", written by Ashlesha: kinds of problems, the team, the normal priority. (Text copies: `imp-48-facility-register.csv`, `imp-48-who-does-what.csv`.)
3. `imp-48-biomedical.csv`: 55 lines.
4. `imp-48-staff.csv`: 214 people who have an email address. The others don't. The 24 wards and departments each have a tablet.
5. From HR you get a sentence: "31 things are open. You don't get the list."

Keep a cleaning log: what you changed, how many, and who said yes.

**Reconcile against:** three teams say what they have open. IT: "About 30." Facility: "50, maybe 60." Biomedical: "15, not more."

## Milestones

| # | Milestone | You are done when |
|---|---|---|
| M0 | Kickoff call and requirements | One page: one door, four rooms, what is an emergency, who may see what. Three baskets |
| M1 | Four teams, one form, closed rooms | You show it signed in as six different people: what each one sees, and what not |
| M2 | Who does what | A list with one team for each kind of problem, signed by four heads. Also for the three that nobody wants |
| M3 | Promises and logins | A deadline for each team that this team can keep. 214 people and 24 wards can write a ticket |
| M4 | What is open today | From 397 rows to the open problems, each one once, with team and priority. They are in the site |
| M5 | Week 1 | The right things done first. A number for the director that hurts nobody's trust |
| M6 | Training and sign-off | One page for the wards, one for each team, one about secrets |
| M7 | Hypercare | Support requests handled |
| M8 | Retrospective | Scored, checklist improved |

Checkpoints: the coach checks your site after M1, M4, M5 and M7.

## Kickoff call: questions worth asking
- **One example:** a monitor in the ICU goes dark at three in the morning. Who does what?
- **Emergencies:** what must never wait in a list? How does somebody know?
- **Ping-pong:** what do two teams push to each other? Who decided that?
- **Who writes:** who has an email address, a login, a phone? Who hasn't? Who shares one?
- **HR:** what do people write to you today? What do they not dare to write?
- **Who sees what:** who would like to see everything? Why? Who runs the computers?
- **February:** what exactly do the inspectors want to see?

## Scoring (100 points)
Discovery 15. Requirements and scoping 15. Configuration correctness 25. Data and reconciliation 20. Client communication and curveballs 15. Documentation and handover 10.

Critical failure (caps the score at 60): somebody outside HR can read what a person wrote to HR and you said that it's safe, or patient care stands still because a ticket waited in a list.

## Retrospective (M8)
1. Your score, by area.
2. Time to first value: site created to the first problem that reached the right team without a phone call.
3. Three things you did well. Three to do differently.
4. Add 3 lines to your onboarding checklist: one about rights, one about shared logins, one about work that nobody wants.
5. Teach back: explain to Vaidehi, in three honest sentences, who can see what in this software.
