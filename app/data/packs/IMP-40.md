# IMP-40 Taralipi Software: client pack

Dojo, Yellow Belt (New Apps, Small Migrations), stretch case. Leave, closed days, work from home and expenses for 46 people. No payroll.
Everything here is fictional practice data: the company, people, email addresses and amounts.

You read this file. Don't open `imp-40-taralipi-coach-notes.md`: it holds the hidden facts, curveballs and answers.

## How this case works
- **Your site:** a fresh Frappe Cloud site for this client with **Frappe HR** (it needs ERPNext, so both are installed).
- **Your coach:** Sensei plays the client (Sneha, Thomas, Rohan and some staff) and coaches you. Yellow Belt: coaching, no showing.
- **Checks:** press "Check my site" in the chat. Sensei says what it wants to see: an export, a pasted report or a screenshot. Never send a password or an API key.
- **Story dates:** 16 November 2026 to 8 January 2027. Use the story dates on leave and claims. The site credits leave up to the real today, so a balance can be higher than in the story. Count the months before you worry.
- **Time:** about 8 hours, in 3 sittings.

## What is new here
- **HR without payroll.** Many customers start like this. The proof of quality is not a salary slip. It is one number that each person knows by heart: how many days do I have left?
- **A start in the last month of the leave year.** You bring balances in, and four weeks later you close the year.
- **Two offices.** The same Friday to Monday is not the same number of days in Kochi and in Pune.
- **Money without payroll:** advances, claims, and who pays whom.

## The handoff from sales
- **Client:** Taralipi Software, Infopark, Kochi. 46 people: 31 in Kochi, 15 in Pune. They build booking software for ferries and buses.
- **Now on:** one Excel that Sneha keeps, plus WhatsApp for asking.
- **Sold:** one Frappe Cloud site with Frappe HR. No per-employee fees, so everybody gets a login.
- **In scope:** people, reporting lines, closed days, leave, work from home, comp-off, advances and expense claims, the phone app for asking and approving, the new leave year.
- **Out of scope:** payroll and tax (their CA does it), the books (Tally, at the CA), hiring, appraisals, any custom code.
- **Target:** from Tuesday 1 December 2026 nobody asks for leave on WhatsApp.

## Client brief
Thomas and Neethu started Taralipi in 2014 in a rented flat. Sneha came as office manager when they were nine. Now she keeps the leave of 46 people in a sheet that she opens forty times a day, because the question is always the same: "Sneha, how many days do I have?" In the first week of November a design lead wanted three days for her sister's wedding. The sheet said she was in minus. She stayed at work. Last week she counted herself, and she thinks the sheet is wrong.

In their words:
- Sneha: "I know the sheet has mistakes. I just don't know where. That is worse."
- Thomas: "I don't want a police. I want people to rest, and nobody to feel cheated."
- Rohan, Pune: "Kochi forgets that we work on the first Saturday. And that we have our own festivals."

## People you will meet

| Person | Role | What they care about |
|---|---|---|
| Sneha Pillai | Office and People Manager, Project Champion | Never again "let me check the sheet" |
| Thomas Kuruvilla | Chief Executive, decides | Trust, simple rules, good ideas at 11 pm |
| Neethu Mathew | Chief Operating Officer | No surprises for the team |
| Rohan Kulkarni | Pune Lead | Pune treated like Kochi |
| Fathima Rasheed | Design Lead | Her three days |
| Paulson | The CA (external) | One clean sheet each month |

## Story calendar

| Date | What happens |
|---|---|
| Mon 16 Nov | Kickoff call (M0) |
| Tue 17 to Fri 27 Nov | Site, people, rules, the register (M1 to M3) |
| Mon 30 Nov | Balances agreed (M4). An advance is paid |
| Tue 1 Dec | Go-live |
| Tue 1 to Thu 10 Dec | Week 1 (M5) |
| Fri 11 Dec | Training and sign-off (M6) |
| Mon 14 to Wed 16 Dec | Hypercare, first part |
| Thu 31 Dec and Fri 1 Jan | The leave year ends (M7) |
| Mon 4 to Fri 8 Jan | Hypercare, second part (M8) |

## What the client sent you
Download it from the case page in the Dojo app, or from the course repo. Each tab also has a text copy (`imp-40-….csv`).

`People and leave - Taralipi.xlsx`:
- **People:** everybody Sneha has in her list.
- **Leave register:** each leave from January to November. The office typed the days by hand.
- **Summary:** Sneha's balances on 30 November. This is what people see today.
- **December:** leave already agreed for December.
- **Closed days:** both offices, 2026 and 2027.

They are not clean. Keep a cleaning log. Never change a number without asking whose number it is.

**Reconcile against:** the total row of the Summary. Your balances will be different. Explain the difference to the half day, person by person.

## Milestones

| # | Milestone | You are done when |
|---|---|---|
| M0 | Kickoff call and requirements | The leave rules on one page and three baskets. Sneha said OK |
| M1 | Site, offices, closed days | Two offices, lists for 2026 and 2027, the right list for each person |
| M2 | People and logins | 46 people, each with a lead. Everybody sees what they should, and no more |
| M3 | Leave rules and the register | Balances on 30 November, worked out from the register. Every difference explained |
| M4 | Balances in the site, claims ready | The site's totals match yours. One test claim went to the right accounts, and is deleted |
| M5 | Go-live week 1 | Every message from the client is in the system |
| M6 | Training and sign-off | The leads approve on their phone. Sneha answers "how many days?" without a sheet |
| M7 | Year end | 2027 runs. Everybody who loses days knew it in time |
| M8 | Hypercare | Support requests handled |
| M9 | Retrospective | Scored, checklist improved |

Checkpoints: the coach checks your site after M2, M4, M5, M7 and M8.

## Kickoff call: questions worth asking
- **The year:** when does it start? What moves to the next year, and until when can it be used?
- **Credit:** how many days, when do they arrive, what about somebody who joins in the middle?
- **Counting:** is a Sunday inside a leave a leave day? What is a half day?
- **Offices:** same working days, same festivals?
- **Asking:** who says yes? Who says yes to the lead?
- **Home and weekends:** how do you write work from home? What does somebody get who works on a Sunday?
- **Money:** who may spend what? What needs a bill? When is it paid back?
- **Privacy:** who has this Excel today?

## Scoring (100 points)
Discovery 15. Requirements and scoping 15. Configuration correctness 25. Data and reconciliation 20. Client communication and curveballs 15. Documentation and handover 10.

Critical failure (caps the score at 60): a health note imported into the site, or one person can see another person's leave or claims without a reason.

## Retrospective (M9)
1. Your score, by area.
2. Time to first value: site created to the first leave that a lead approved.
3. Three things you did well. Three to do differently.
4. Add 3 lines to your onboarding checklist about leave.
5. Teach back: explain to a new colleague why 19 days became 10 on 1 January, in three kind sentences.
