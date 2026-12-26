# IMP-41 Sukshmadarsh Scientific: client pack

Dojo, Yellow Belt (New Apps, Small Migrations), core case. A maker of lab instruments leaves another cloud CRM and moves to Frappe CRM, with every company, every open deal and the sales of a whole year.
Everything here is fictional practice data: the company, people, phone numbers and amounts.

You read this file. Don't open `imp-41-sukshmadarsh-coach-notes.md`: it holds the hidden facts, curveballs and answers.

## How this case works
- **Your site:** a fresh Frappe Cloud site for this client with **Frappe CRM** only.
- **Your coach:** Sensei plays the client (Harleen, Vinay and the four people in sales). Yellow Belt: Sensei coaches, but doesn't show.
- **Checks:** press "Check my site" in the chat. Sensei says what it wants to see: an export, a pasted list or a screenshot. Never send a password or an API key.
- **No real mail:** all addresses here are made up. Don't connect a mailbox to this site.
- **Story dates:** November and December 2026.
- **Time:** about 8 hours, in 4 sittings.

## What is new here
- **They have a CRM already.** It works. They don't leave because of a missing button. Find out why.
- **History has dates.** A deal that was won in March must stand in March, not on the day you import it.
- **One number that nobody believes.** You explain it, line by line, before you move it.
- **Five files that hang together.** A deal needs its company, a person needs a company, a note needs its deal.

## The handoff from sales
- **Client:** Sukshmadarsh Scientific, Ambala Cantt. They make and sell microscopes, ovens, centrifuges and balances for labs. 34 people, seven of them in sales.
- **Now on:** a cloud CRM that they pay per login. 1,900 rupees a month each.
- **Sold:** one Frappe Cloud site with Frappe CRM. No per-user fees.
- **In scope:** companies, people, open deals, deals won and lost in 2026, enquiries, notes, their own stages, who sees what, a number for Monday morning.
- **Out of scope:** quotations and invoices (they stay in the accounts program), WhatsApp, phone lines, old emails, any custom code.
- **Promised date:** live on Monday 7 December. The old tool ends on 31 December.

## Client brief
Vinay's father ground lenses by hand. Vinay sells to four kinds of customers: colleges, medicine makers, hospitals and dealers. On the wall of the sales room hangs a screen. It shows the open deals in one big number. On Monday at ten the team sits below it with tea, and nobody looks up.

In their words:
- Vinay: "The screen says one crore fifty-four. My banker asked me for that number. I told him half. Then half of the half."
- Harleen: "It is a good tool. We bought it five years ago for three people. Now every new boy costs me a form and a fee."
- Rakesh: "I update it on Sunday night. For the boss."

## People you will meet

| Person | Role | What they care about |
|---|---|---|
| Vinay Gambhir | Managing Director | One number he can say to the bank |
| Harleen Sodhi | Head of Sales, Project Champion | A Monday meeting of 30 minutes |
| Rakesh Dhiman | Sales, colleges and schools | His own list |
| Sunita Malhotra | Sales, medicine makers | No double calls |
| Tarun Bisht | Sales, hospitals and labs, new since July | Not to look stupid |
| Nafisa Qureshi | Sales, dealers and export | Her prices |
| Gurpreet Lamba | Sales coordinator | Paper that is right the first time |

## Story calendar

| Date (2026) | What happens |
|---|---|
| Thu 26 Nov | Kickoff call (M0) |
| Fri 27 Nov | Site, logins, stages (M1) |
| Mon 30 Nov | The export arrives, evening |
| Tue 1 to Thu 3 Dec | Clean lists. Harleen's answers come on Thursday (M2) |
| Fri 4 Dec | Companies and people (M3) |
| Sat 5 Dec | Deals (M4), then enquiries and notes (M5) |
| Mon 7 Dec | Go-live |
| Mon 7 to Fri 11 Dec | Week 1, messages from the team (M6) |
| Sat 12 Dec | Training and sign-off (M7) |
| Mon 14 to Fri 18 Dec | Hypercare (M8) |
| Thu 31 Dec | The old tool closes |

## What the client sent you
Download these from the case page in the Dojo app, or from the course repo.
1. The export of the old tool, 30 November, five files: `imp-41-accounts.csv`, `imp-41-contacts.csv`, `imp-41-deals.csv`, `imp-41-leads.csv`, `imp-41-notes.csv`. (The columns are a guess of what such tools give.)
2. `Answers from Harleen.xlsx`: it comes on Thursday 3 December, after your questions. Don't open it before. Each tab also has a text copy (`imp-41-….csv`).

They are not clean. Keep a cleaning log: what you changed, how many, and who said yes. Dates stand in the American order: month, day, year.

**Reconcile against:** the screen on the wall. **71 open deals, 1,54,20,600.** How many deals are really open, and what are they worth?

## Milestones

| # | Milestone | You are done when |
|---|---|---|
| M0 | Kickoff call and requirements | One page: why they move, who sees what, what comes along and what stays behind, three baskets |
| M1 | Site, logins, pipeline | Their stages with a chance each, sources, reasons for a loss. One test deal went from enquiry to won |
| M2 | Clean lists | Three clean lists and a log. The number on the wall explained, step by step, to the rupee |
| M3 | Companies and people | Every company once, every person at the right company |
| M4 | Deals | The open deals to the rupee, by stage and by person. The sales of 2026 in the right months |
| M5 | Enquiries and notes | Every enquiry once, every note on its deal, a rule for answering new ones |
| M6 | Week 1 | The team worked on the site for five days. Vinay has a number for the bank |
| M7 | Training and sign-off | Harleen runs the Monday meeting from the site, without you |
| M8 | Hypercare | Support requests handled |
| M9 | Retrospective | Scored, checklist improved |

Checkpoints: the coach checks your site after M2, M4, M6 and M8.

## Kickoff call: questions worth asking
- **Why move:** what is wrong with the tool you have? What must not get worse?
- **The number:** who uses the number on the wall, and for what? What makes a deal count?
- **The week:** what happens on Monday at ten? What does each person do on the other days?
- **People:** who joined, who left this year? Who has a login today?
- **Who sees what:** may everybody see every deal? Which price must stay between two people?
- **An order comes in:** who is told, and who writes it down where?
- **What stays behind:** what is in the old tool that no export holds? Until when can you still open it?

## Scoring (100 points)
Discovery 15. Requirements and scoping 15. Configuration correctness 25. Data and reconciliation 20. Client communication and curveballs 15. Documentation and handover 10.

Critical failure (caps the score at 60): at go-live the open deals are wrong by more than 1% and you didn't say so, the sales of the year stand on one single day, or somebody outside the company can still open the customer list on 18 December.

## Retrospective (M9)
1. Your score, by area.
2. Time to first value: site created to the first Monday number that Vinay believed.
3. Three things you did well. Three to do differently.
4. Add 3 lines to your onboarding checklist: one about old tools, one about dates, one about who sees what.
5. Teach back: explain to Rakesh, in three sentences, what he gets from writing a deal down.
