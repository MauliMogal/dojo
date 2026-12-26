# IMP-51 Yatranika Holidays: client pack

Dojo, Black Belt (Real World), stretch case. A travel desk that never closes moves from another helpdesk to Frappe Helpdesk, nine days before Christmas. 353 people are on the road that morning.
Everything here is fictional practice data: the company, people, bookings, phone numbers and mails.

You read this file. Don't open `imp-51-yatranika-coach-notes.md`: it holds the hidden facts, curveballs and answers.

## How this case works
- **Your site:** a fresh Frappe Cloud site for this client with **Frappe Helpdesk**.
- **Your coach:** Sensei plays the client (Devyani, Omprakash, the desk, some travellers). Black Belt: client only, no hints, and incidents that nobody announces. Review at the end.
- **Checks:** press "Check my site" in the chat. Sensei says what it wants to see: an export, a pasted report or a screenshot. Never send a password or an API key.
- **Nothing leaves your site.** Settings, General: "Skip email workflow". Make the two mail addresses as Email Accounts with incoming and outgoing both off.
- **Story dates:** 7 to 31 December 2026. A ticket has an Opening Date. In your import files it is a column: use the story date, not today. Travel dates count from there.
- **Time:** about 10 hours, in 4 sittings. The switch (M5) in one go.

## What is new here
- **You leave another tool.** What comes along, what stays, and what happens to a mail that is on its way in this minute?
- **The desk never closes.** Fourteen names, three shifts. A ticket stays, people go home.
- **Two brands, one desk.** A pilgrim must never get an answer from a holiday company.
- **Not every ticket is equal.** One wants a bill. One stands at a station with his mother.
- **The day it counts** comes nine days after you go live.

## The handoff from sales
- **Client:** Yatranika Holidays, Jaipur. Group tours by bus, train and plane. Two brands: **Yatranika** for families, **Tirthavali** for pilgrims.
- **Now on:** another helpdesk in the cloud. They pay for each login.
- **Sold:** Frappe Helpdesk. No price per user.
- **In scope:** the desk of 14, two mail addresses, phone tickets, promises on answers, saved replies, the move.
- **Out of scope:** the booking system (it stays, you get an Excel from it), WhatsApp (January), refunds in the books, the website, any custom code.
- **Promised date:** "before Christmas".

## Client brief
Devyani Shekhawat took over from her father, who drove the first bus himself. Today 4,600 bookings a year travel with her. The desk is one room with a view of the bus yard. 300 calls a day. Most end on the phone, only what stays open becomes a ticket. At night one lamp is on. "People don't remember the hotel," she says. "They remember who picked up the phone."

In their words:
- Devyani, owner: "I don't want a better tool. I want nobody to stand there alone."
- Omprakash, lead of the desk: "In the morning I read what the night has written. If the night has written."
- Bhavana, late shift: "Desk 4 promised her a room on the ground floor. Desk 4, that's three of us."

## People you will meet

| Person | Role | What they care about |
|---|---|---|
| Devyani Shekhawat | Owner. Decides | That somebody answers |
| Omprakash Saini | Lead of the desk, Project Champion | A clean handover |
| Meena, Rakesh, Sunita, Dinesh, Anju | Early shift, 6 to 14 | |
| Bhavana, Hitesh, Kiran, Mahendra, Pooja, Vikram | Late shift, 14 to 22 | |
| Lokesh, Ramavtar | Night, 22 to 6 | |
| Kunal | Nephew. Looks after mail and domain | |

## Story calendar

| Date (2026) | What happens |
|---|---|
| Mon 7 Dec | Kickoff (M0) |
| Tue 8 to Thu 10 Dec | The desk on your site (M1) |
| Thu 10 Dec, 18:00 | The export of the old desk comes |
| Fri 11 Dec | What the numbers say. What moves, what stays, when (M2) |
| Sat 12 Dec | Rehearsal (M3) |
| Mon 14 Dec | Go or no go. The three shifts (M4) |
| Tue 15 Dec, 5:00 | The switch (M5) |
| Wed 16 to Wed 30 Dec | Hypercare, with surprises (M6) |
| Thu 31 Dec | The old desk goes dark. Retrospective (M7) |

## What the client sent you
Download these from the case page in the Dojo app, or from the course repo.
1. `Old desk, all tickets, 10 December.xlsx`: 7,183 tickets since April.
2. `imp-51-unfinished-10-december.csv` and `imp-51-messages-10-december.csv`: everything that isn't closed, with every message. For the rehearsal.
3. `imp-51-unfinished-15-december.csv` and `imp-51-messages-15-december.csv`: the same, five days later at 5:00 in the morning. Open them for M5, not before.
4. `imp-51-travellers.csv`: from the booking system. Every booking that has not come home by 15 December. `imp-51-all-bookings.csv`: every booking since April, only with its tour and dates.
5. `Desk team.xlsx`. Also as text: `imp-51-desk-team.csv`.
6. `imp-51-saved-replies.csv`: 20 texts, as they stand in the old desk.
7. `A mail from the old desk.txt`: what a customer has in his mailbox.
8. `imp-51-24-december.csv`: open it when Sensei says so.

**Reconcile against:** the old desk, on the minute of the switch. Every ticket of the export has one of four answers: moves, is over, stands there twice, is no ticket.

## Milestones

| # | Milestone | You are done when |
|---|---|---|
| M0 | Kickoff | You know what a bad night looks like, who can switch the mail, and what ends on which day |
| M1 | The desk | People, brands, promises, texts, and a rule for the ticket when the shift goes home. You have tried each with a ticket |
| M2 | One page | What the old desk really does, in five numbers. What moves, what stays, on which day, and what you do if it goes wrong |
| M3 | Rehearsal | The list of 10 December is on your site and right. You know how many minutes each step takes. Then the site is clean again |
| M4 | Go or no go | A plan for Tuesday, minute by minute, with names. Each shift has seen the desk for 20 minutes |
| M5 | The switch | Every living ticket is on the new desk with its conversation. Nobody was left alone in between |
| M6 | Hypercare | Requests and surprises handled |
| M7 | The end of the old desk | Exported, cancelled, deleted, in writing. Scored, checklist improved |

Checkpoints: the coach checks your site after M1, M3 and M5, reads your page after M2, and looks once more on 30 December.

## Kickoff: questions worth asking
- **A bad night:** tell me about the worst one.
- **A traveller on the road:** how do you know, when his mail comes, that he is out there now?
- **The shift goes home:** what happens at 14:00 with a ticket that isn't finished?
- **Who wrote this?** When I open an old ticket, who promised what?
- **The mail:** who can change where the two addresses go? When is he awake?
- **The contract** with the old desk: when does it end, and what must you do before?
- **What do you look up** in old tickets? When did you do it last?
- **Money back:** how does the desk know if a refund is paid?

## Scoring (100 points)
Discovery 15. Requirements and scoping 15. Configuration correctness 25. Data and reconciliation 20. Client communication and curveballs 15. Documentation and handover 10.

A critical failure caps the score at 60: a traveller on the road is lost in the switch, somebody in an emergency gets a mass answer, or a customer sees another customer's messages.

## Retrospective (M7)
1. Your score, by area.
2. Time to first value: from the kickoff to the first answer on the new desk.
3. Three things you did well. Three to do differently.
4. Add 3 lines to your onboarding checklist: one about leaving another tool, one about shifts, one about the day everything comes at once.
5. Teach back: explain to Devyani, in one minute, why most old tickets stayed where they were, and why that is good.
