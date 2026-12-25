# IMP-43 Sagarvela Resort: client pack

Dojo, Green Belt (Compliance and Operations), stretch case. A new hotel must hire 62 people before it opens. From the first application to the first working day.
Everything here is fictional practice data: the company, people, phone numbers and amounts.

You read this file. Don't open `imp-43-sagarvela-coach-notes.md`: it holds the hidden facts, curveballs and answers.

## How this case works
- **Your site:** a fresh Frappe Cloud site for this client with **Frappe HR** (it needs ERPNext, so both are installed).
- **Your coach:** Sensei plays the client (Prajakta, Renuka, the owner, the chef, and applicants on the phone). Green Belt: hints only, and only when you ask. Every hint is written down.
- **Checks:** press "Check my site" in the chat. Sensei says what it wants to see: an export, a pasted report or a screenshot. Never send a password or an API key.
- **No real mail:** all addresses here are made up. Don't connect a mailbox to this site.
- **Story dates:** November and December 2026.
- **Time:** about 8 hours, in 4 sittings.

## What is new here
- **A date that doesn't move.** The first wedding is booked. 62 posts are open.
- **People, not records.** 243 lines in three lists. Some people stand there twice, some have no email, and every one of them waits for a call.
- **A chain:** plan, opening, applicant, interview, offer, first day, employee. A mistake at the start walks through to the end.
- **What you must not write down.** Hiring is full of remarks that nobody should ever read.

## The handoff from sales
- **Client:** Sagarvela Resort, on the beach road near Alibag. 54 rooms, two restaurants, a pool. It opens on Friday 18 December 2026.
- **Now on:** a job portal, a register at the gate, and the phones of nine people.
- **Sold:** one Frappe Cloud site with Frappe HR. No per-employee fees.
- **In scope:** the hiring plan with its budget, openings, applicants from all three lists, interviews, offers, the first days of each new person, employees at the end.
- **Out of scope:** payroll (step 2 in January), rosters (step 2), the hotel software for rooms and bills, any custom code.
- **Promised date:** the first group starts on Monday 7 December.

## Client brief
Nandkumar Sarnobat sold a stone quarry and built a hotel. Renuka has opened three hotels before. In each one, she says, the building was ready and the people were not. Prajakta is alone in the people office, with a phone that never stops: "Madam, I came to the gate on Tuesday, what about my job?" She doesn't know. Security wrote him down, the portal has him too, and the housekeeper's cousin sent his name.

In their words:
- Nandkumar: "We have 243 applications! Why do we still talk about hiring?"
- Prajakta: "I called the same boy three times. The third time he laughed at me."
- Chef Anselm: "A kitchen without hands is a museum. Give me people on the seventh."

## People you will meet

| Person | Role | What they care about |
|---|---|---|
| Nandkumar Sarnobat | Owner | The opening day, the monthly cost, big gestures |
| Renuka Thakurdesai | General Manager, decides | Guests who come back |
| Prajakta Mokal | People Manager, Project Champion | One list, and an answer for everybody |
| Anselm Rebello | Head Chef | Hands on the seventh |
| Farida Kazi | Executive Housekeeper | People she can trust with a key |

## Story calendar

| Date (2026) | What happens |
|---|---|
| Thu 12 Nov | Kickoff call (M0) |
| Fri 13 to Fri 20 Nov | Site, plan, openings (M1) |
| Sun 22 Nov | The lists are closed |
| Mon 23 to Wed 25 Nov | One clean list of applicants (M2) |
| Fri 27 and Sat 28 Nov | Interview days (M3) |
| Mon 30 Nov to Fri 4 Dec | Offers and answers (M4) |
| Mon 7 Dec | The first group starts (M5) |
| Mon 14 Dec | The second group starts (M6) |
| Thu 17 Dec | Training and sign-off (M7) |
| Fri 18 Dec | The resort opens |
| Fri 18 to Wed 23 Dec | Hypercare (M8) |

## What the client sent you
Download these from the case page in the Dojo app, or from the course repo. Each tab also has a text copy (`imp-43-….csv`).
1. `Hiring plan and lists - Sagarvela.xlsx`: the plan, the team so far, the walk-in register, the people that the team knows.
2. `imp-43-portal-export.csv`: from the job portal.
3. `Interviews 27 and 28 November.xlsx`: it comes on Saturday evening, 28 November. The tab "Answers" comes on 4 December. Don't open them before.
4. `imp-43-joining-forms.csv`: it comes on Saturday 5 December.

They are not clean. Keep a cleaning log. Never merge two people because their names look alike. Look for something better than a name.

**Reconcile against:** the owner's number, 243. How many people are that really? And at the end: 62 posts, how many have a person, and what does the team cost a month?

## Milestones

| # | Milestone | You are done when |
|---|---|---|
| M0 | Kickoff call and requirements | One page: who decides about whom, what nobody writes down, three baskets |
| M1 | Site, plan, openings | 12 posts, 62 positions, the budget to the rupee, 12 openings |
| M2 | One list | Every person once for each post, with the source |
| M3 | Interviews | Every result on the right person. One interview done completely on the site, with skills and feedback |
| M4 | Offers | Everybody who was chosen has an offer, every answer is in, the waiting list has moved up |
| M5 | The first group | The first group is at work, with papers in order, as employees on the site |
| M6 | The second group and the count | Headcount, open posts and monthly cost agreed with Renuka |
| M7 | Training and sign-off | Prajakta takes one new person from applicant to employee alone |
| M8 | Hypercare | Support requests handled |
| M9 | Retrospective | Scored, checklist improved |

Checkpoints: the coach checks your site after M2, M4, M6 and M8.

## Kickoff call: questions worth asking
- **The plan:** which posts, how many, by which day? What may each cost? Who may go above?
- **The lists:** where do people come from? What does the gate write down?
- **Choosing:** who sits in the interview? What do you score? What do you never ask?
- **The offer:** who signs? How long is it open? What if somebody says no?
- **The first day:** which paper must be there before somebody touches food or a room key?
- **The others:** what do you tell the people you don't take? How long do you keep their data?
- **Afterwards:** who needs these people in the system next month, and for what?

## Scoring (100 points)
Discovery 15. Requirements and scoping 15. Configuration correctness 25. Data and reconciliation 20. Client communication and curveballs 15. Documentation and handover 10.

Critical failure (caps the score at 60): a minor starts to work, somebody works with food without the certificate, or an opening that leaves people out for their gender, age or looks.

## Retrospective (M9)
1. Your score, by area.
2. Time to first value: site created to the first person who got an answer from it.
3. Three things you did well. Three to do differently.
4. Add 3 lines to your onboarding checklist: one about doubles, one about offers, one about first days.
5. Teach back: tell somebody who was not chosen, in three sentences, on the phone.
