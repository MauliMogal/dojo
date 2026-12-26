# IMP-42 Pavanika Home Appliances: client pack

Dojo, Yellow Belt (New Apps, Small Migrations), stretch case. A maker of mixers and water heaters answers its customers from an Excel register. You bring the open calls into Frappe Helpdesk, in the week when it gets cold.
Everything here is fictional practice data: the company, people, phone numbers and complaints.

You read this file. Don't open `imp-42-pavanika-coach-notes.md`: it holds the hidden facts, curveballs and answers.

## How this case works
- **Your site:** a fresh Frappe Cloud site for this client with **Frappe Helpdesk** only.
- **Your coach:** Sensei plays the client (Hetal, her team, the owner) and people on the phone. Yellow Belt: Sensei coaches, but doesn't show.
- **Checks:** press "Check my site" in the chat. Sensei says what it wants to see: an export, a pasted list or a screenshot. Never send a password or an API key.
- **No real mail:** all addresses here are made up. In Helpdesk, open Settings, General, and switch on "Skip email workflow".
- **Story dates:** December 2026.
- **Time:** about 6 hours, in 3 sittings.

## What is new here
- **Customers without email.** They have a phone and a broken geyser. Helpdesk was made for people who write.
- **An old list with 418 lines.** Which calls are really open? The word in the status column doesn't tell you.
- **Extra fields:** product, serial number, bill date, warranty. Every field costs seconds on the phone.
- **What the list knows and nobody says.** Read it like a doctor, not like a clerk.

## The handoff from sales
- **Client:** Pavanika Home Appliances, Rajkot. Mixer grinders, water heaters, induction cooktops, gas stoves, table fans. Sold by dealers in Gujarat, Rajasthan and Madhya Pradesh.
- **Now on:** one Excel register, open on one computer, and a WhatsApp group with 22 technicians.
- **Sold:** one Frappe Cloud site with Frappe Helpdesk. No per-agent fees.
- **In scope:** open calls from the register, new calls from the phone, teams, a promise on time, warranty, a help page for customers.
- **Out of scope:** stock of spare parts, bills for repairs, a WhatsApp robot, an app for technicians, any custom code.
- **Promised date:** the phone desk works on the site from Monday 7 December.

## Client brief
In Rajkot winter comes in one night. The next morning 90 people call because the water is cold. Three people sit at the phones. One of them has the register open. The others write on paper, and at six she types it in. Then Bhavin, the owner, calls: "My cousin's geyser. What happened?" Nobody knows.

In their words:
- Hetal: "Customers don't shout because it is broken. They shout because they tell the story for the fourth time."
- Bhavin: "We have maybe 40 open calls. That is normal in this business."
- Raju: "I know where every technician is. It is all in my phone."

## People you will meet

| Person | Role | What they care about |
|---|---|---|
| Bhavin Kotecha | Owner | The name on the box |
| Hetal Vasani | Service Manager, Project Champion | Nobody calls twice |
| Dimple Raichura | Phone desk | Two minutes for each call |
| Jignesh Sarvaiya, Komal Bhalodia | Phone desk | Not to type twice |
| Raju Chauhan | Sends the technicians | A full day for each man |
| Mahesh Dabhi | Spare parts | Knowing today what to pack tomorrow |

## Story calendar

| Date (2026) | What happens |
|---|---|
| Wed 2 Dec | Kickoff call (M0) |
| Thu 3 and Fri 4 Dec | Site, teams, fields, the promise (M1) |
| Sat 5 Dec, evening | The register is closed. You clean it (M2) and bring it in (M3) |
| Mon 7 Dec | The phones run on the site |
| Mon 7 to Fri 11 Dec | Week 1, calls and messages (M4) |
| Sat 12 Dec | Training and sign-off (M5) |
| Mon 14 to Fri 18 Dec | Hypercare (M6) |

## What the client sent you
Download it from the case page in the Dojo app, or from the course repo.
- `Service register - Pavanika.xlsx`: the register from 1 September to 5 December, and the warranty rules. Each tab also has a text copy (`imp-42-….csv`).

It is not clean. Keep a cleaning log: what you changed, how many, and who said yes.

**Reconcile against:** Bhavin says 40. The status column says 118. How many calls are really open?

## Milestones

| # | Milestone | You are done when |
|---|---|---|
| M0 | Kickoff call and requirements | One page: how a call runs today, minute by minute, what is free and what not, three baskets |
| M1 | Site ready for the phone | Teams, types, fields, a promise with their hours and their lunch break. You wrote down one call from Sensei in less than a minute |
| M2 | The real list | Every open call once, with product, serial number and warranty. The way from 118 to your number is written down |
| M3 | The old calls are on the site | Counts by team, product, warranty and status agree with your list |
| M4 | Week 1 | The desk worked on the site for five days. Bhavin has the numbers for Friday |
| M5 | Help page, training and sign-off | Three articles that a customer can open without a login. Hetal runs the morning round alone |
| M6 | Hypercare | Support requests handled |
| M7 | Retrospective | Scored, checklist improved |

Checkpoints: the coach checks your site after M1, M3, M4 and M6.

## Kickoff call: questions worth asking
- **A call:** play one with me. What do you ask first? What do you write down?
- **Time:** how many calls a day, how long is each? When does nobody answer?
- **Free or not:** who decides? What does the customer hear before the technician comes?
- **The number:** how does a customer ask about an old call? What does he have in his hand?
- **Technicians:** how do they hear about a job, how do you hear that it is done?
- **Danger:** which sentence on the phone must make somebody jump?
- **The owner:** what do you want to see on Friday, and what will you do with it?

## Scoring (100 points)
Discovery 15. Requirements and scoping 15. Configuration correctness 25. Data and reconciliation 20. Client communication and curveballs 15. Documentation and handover 10.

Critical failure (caps the score at 60): somebody is in danger, the register says so, and it waits in the list like any other call.

## Retrospective (M7)
1. Your score, by area.
2. Time to first value: site created to the first call that a customer had to tell only once.
3. Three things you did well. Three to do differently.
4. Add 3 lines to your onboarding checklist: one about fields, one about old lists, one about danger.
5. Teach back: explain to Dimple, in three sentences, what happens after she presses "Create ticket".
