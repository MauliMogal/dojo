# IMP-04 Zaltrix Cloudware: client pack

Dojo, Yellow Belt (New Apps, Small Migrations), core case. Frappe Helpdesk only.
Everything here is fictional practice data: the company, people, emails and messages.

You read this file. Don't open `imp-04-zaltrix-coach-notes.md`: it holds the hidden facts, curveballs and answers.

## How this case works
- **Your site:** a fresh Frappe Cloud site for this client with **Frappe Helpdesk** only.
- **Your coach:** Sensei plays the client (Raghav, Lavanya, Arif, Joel) and the angry customers of the client. It is your first Helpdesk client, so Sensei shows first, then you do it.
- **Checks:** press "Check my site" in the chat. Sensei says what it wants to see: an export, a pasted report or a screenshot. Never send a password or an API key.
- **Email:** don't connect a real mailbox to this practice site. Create tickets by hand in the name of the customer's contact. Explain in words how you would connect the mailbox for a real client.
- **Story dates:** 2 to 18 December 2026. Helpdesk stamps the real time on new tickets. That is fine.
- **No real mail:** all addresses here are made up, so your practice site must not send mail. In Helpdesk, open Settings, General, and switch on "Skip email workflow". Without it, a reply or a merge stops with "Please setup default outgoing email account".
- **Time:** about 5 hours, in 2 or 3 sittings.

## What is new here
Time. A Helpdesk promises: "we will reply by this time". You will set those promises, and you must be able to work out a deadline by hand, across evenings, weekends and holidays.

## The handoff from sales
- **Client:** Zaltrix Cloudware, Hyderabad. 25 people. They sell an app for staff shifts and attendance to restaurants, gyms, clinics and hotels.
- **Sold:** one Frappe Cloud site with Frappe Helpdesk. No per-agent fees.
- **In scope:** tickets, teams, promises on reply time, saved replies, a public help centre, basic reports.
- **Out of scope:** phone system, chat bot, connecting to their own app, any custom code.
- **Target:** all support in Helpdesk from Monday 7 December 2026.

## Client brief
Support runs from one Gmail inbox, support@zaltrix.example. Three people share the password. Some mails get two answers, some get none. Last month their second biggest customer waited two days for a reply.

In their words:
- Raghav (CEO): "We get 45 tickets a week and only three people. Either I hire or this tool saves us."
- Lavanya: "Half my day is the same three questions."
- Arif: "I answer from my phone at night because I am scared something is missed."

## People you will meet

| Person | Role | What they care about |
|---|---|---|
| Raghav Tummala | CEO and founder | Big customers, hiring less, numbers |
| Lavanya Peddi | Support lead, Project Champion | Fair load, no missed mails, sleep |
| Arif Baig | Support engineer | Clear rules, not being blamed |
| Joel Kurian | Accounts, answers billing mails | Being left alone except for billing |

## Story calendar

| Date (2026) | What happens |
|---|---|
| Wed 2 Dec | Kickoff call (M0) |
| Thu 3 and Fri 4 Dec | Study the mailbox, set up teams and rules (M1 to M3) |
| Sat 5 Dec | Saved replies, help centre, dry run (M4, M5) |
| Mon 7 to Fri 11 Dec | Go-live and week 1 (M6) |
| Fri 11 Dec | Training and sign-off (M7) |
| Mon 14 to Fri 18 Dec | Hypercare (M8) |

## What the client sent you
Download these from the case page in the Dojo app, or from the course repo.
1. `Support mailbox 23 to 28 Nov.csv`: every mail that reached the inbox in one week, with the time of their first reply.
2. `imp-04-customers.csv`: their customer list.

**Reconcile against:** Raghav's own number, "45 tickets a week". Count the real tickets. Explain every mail that is not one.

## Milestones

| # | Milestone | You are done when |
|---|---|---|
| M0 | Kickoff call and requirements | One-page note with three baskets, Lavanya said OK |
| M1 | Mailbox study | A table: real tickets by type, by team, by priority, and the questions that repeat |
| M2 | Teams, agents, customers | People see the right tickets. Customers and contacts are clean |
| M3 | Promises (SLA) | Working hours, holidays, targets. You solved the deadline exercise by hand |
| M4 | Saved replies and help centre | The repeated questions have an answer ready |
| M5 | Email plan and dry run | A one-page plan for connecting the mailbox; five test tickets run and removed |
| M6 | Go-live week 1 | Every message handled in Helpdesk |
| M7 | Training and sign-off | Lavanya can change a rule herself. Arif can work a ticket end to end |
| M8 | Hypercare | Support requests handled |
| M9 | Retrospective | Scored, checklist improved |

Checkpoints: the coach checks your site after M3, M5, M6 and M8.

## The deadline exercise (M3)
Agree the working hours, holidays and targets with Lavanya first. Then work out two deadlines, first reply and solution, for each:

| | Customer | Priority | Mail arrived |
|---|---|---|---|
| A | Tandoriva Grills | High | Mon 23 Nov, 18:45 |
| B | Orchivane Stays | High | Tue 24 Nov, 11:10 |
| C | Medzeal Labs | High | Fri 27 Nov, 18:30 |
| D | Kavrika Kitchens | High | Sat 28 Nov, 13:30 |
| E | Boltara Gyms | Medium | Sat 28 Nov, 21:10 |
| F | Dosavita Outlets | Low | Wed 25 Nov, 18:55 |

Do A, D, E and F now. Do B and C after the customers' rules are final.

## Kickoff call: questions worth asking
- **Volume:** how many mails, how many are the same thing?
- **Who:** who answers what? Who decides priority?
- **Promises:** what have you promised customers, in writing? What are your hours? Holidays?
- **Big customers:** do some get better treatment? Is it in their contract?
- **Bugs:** what happens when support can't solve it? How do developers get to know?
- **Self-help:** what do customers ask again and again?
- **Email:** how does mail reach the inbox today? Any forwarding?
- **Numbers:** what would Raghav look at every Monday?

## Scoring (100 points)
Discovery 15. Requirements and scoping 15. Configuration correctness 25. Data and reconciliation 20 (here: the mailbox study and the deadline exercise). Client communication and curveballs 15. Documentation and handover 10.

Critical failure (caps the score at 60): one customer can see another customer's ticket, or a promise to customers that the team can't keep.

## Retrospective (M9)
1. Your score, by area.
2. Time to first value: site created to the first ticket answered by the client's own agent.
3. Three things you did well. Three to do differently.
4. Add 2 lines to your onboarding checklist about email.
5. Teach back: explain to a new hire how a deadline is worked out for a mail that comes on Saturday night.
