# IMP-05 Tarangini Day Care: client pack

Dojo, Yellow Belt (New Apps, Small Migrations), core case. Frappe HR basics: staff, holidays, leave, attendance and a simple payroll.
Everything here is fictional practice data: the company, people, phone numbers and salaries.

You read this file. Don't open `imp-05-tarangini-coach-notes.md`: it holds the hidden facts, curveballs and answers.

## How this case works
- **Your site:** a fresh Frappe Cloud site for this client with **Frappe HR** (it needs ERPNext, so both are installed).
- **Your coach:** Sensei plays the client (Ranjanben, Darshan, Hemal and some staff) and coaches you. It is your first HR client, so Sensei shows first, then you do it.
- **Checks:** press "Check my site" in the chat. Sensei says what it wants to see: an export, a pasted report or a screenshot. Never send a password or an API key.
- **Story dates:** 16 November to 9 December 2026. Use the story dates on leave, attendance and payroll.
- **Time:** about 7 hours, in 3 sittings.

## What is new here
Salary is the one place where people check your work to the rupee, on their phone, the same evening. You will run one old month as a trial, compare it with what was really paid, and explain every rupee of difference before you run a real month.

Frappe also has a free app for Indian payroll, **India Payroll**. It cuts PF, ESI, professional tax and the welfare fund without a formula. Here you write the two rules yourself once. Then you can check what any app does, this one too.

## The handoff from sales
- **Client:** Tarangini Day Care, Ahmedabad. Three centres, 30 staff.
- **Sold:** one Frappe Cloud site with Frappe HR. No per-employee fees.
- **In scope:** staff records, holiday lists, leave, attendance for one centre as a start, monthly payroll with PF and professional tax, salary slips on email.
- **Out of scope:** fee collection from parents, income tax on salary (no one is above the limit, says their consultant), biometric machines, ESI (ask about it), any custom code.
- **Target:** November salary from Frappe HR on Monday 30 November 2026.

## Client brief
Ranjanben Trivedi started Tarangini in one room in 2019. Now it has three centres: Satellite, Bopal and Maninagar. Darshan runs the office. On the last day of each month he makes the salary in Excel, prints it, and people line up to ask why their money is short. A payroll consultant, Hemal, files PF and professional tax.

In their words:
- Ranjanben: "My staff are women who trust me. One wrong salary and I lose a caregiver, and the parents lose her too."
- Darshan: "Last Diwali I worked till 2 at night on salary. I made one mistake and heard about it for a month."
- Hemal: "I need the PF file on time. How you make it is your business."

## People you will meet

| Person | Role | What they care about |
|---|---|---|
| Ranjanben Trivedi | Founder | Fairness, staff staying, no shouting on salary day |
| Darshan Makwana | Admin manager, Project Champion | Finishing salary in one hour, no mistakes |
| Hemal Trivedi | Payroll consultant (external) | Correct PF and professional tax, on time |
| Parul Solanki | Head of the Bopal centre | Her centre is different, and nobody remembers |

## Story calendar

| Date (2026) | What happens |
|---|---|
| Mon 16 Nov | Kickoff call (M0) |
| Tue 17 to Fri 20 Nov | Site, staff, calendars, leave (M1 to M3) |
| Sat 21 Nov | Trial payroll for October (M4) |
| Mon 23 Nov | Go-live |
| Mon 23 to Mon 30 Nov | Week 1 and the November payroll (M5, M6) |
| Tue 1 Dec | Training and sign-off (M7) |
| Wed 2 to Wed 9 Dec | Hypercare (M8) |

## What the client sent you
Download these from the case page in the Dojo app, or from the course repo.
1. `Staff register - Tarangini.xlsx` (text copy `imp-05-staff-register.csv`)
2. `Salary October 2026 - paid.xlsx` (text copy `imp-05-october-salary.csv`)

They are not clean. Keep a cleaning log.

**Reconcile against:** Darshan's October totals at the bottom of the salary sheet. Your trial payroll for October must match them, or you explain the difference person by person.

## Milestones

| # | Milestone | You are done when |
|---|---|---|
| M0 | Kickoff call and requirements | One-page note with three baskets, Darshan said OK |
| M1 | Site, company, centres | Company, branches or departments, the right users |
| M2 | Staff and calendars | Staff imported and clean, each centre on the right holiday list |
| M3 | Leave | Leave types, rules, and today's balances |
| M4 | Payroll setup and October trial | Trial matches October as paid, or every rupee is explained |
| M5 | Go-live week 1 | Every message from the client is in the system |
| M6 | November payroll | One salary slip for everyone who must be paid, checked, submitted |
| M7 | Training and sign-off | Darshan can run December alone |
| M8 | Hypercare | Support requests handled |
| M9 | Retrospective | Scored, checklist improved |

Checkpoints: the coach checks your site after M2, M3, M4, M6 and M8.

## Kickoff call: questions worth asking
- **People:** how many, where, who joins and leaves in a normal month?
- **Time:** working days and hours in each centre? Which holidays?
- **Leave:** what is allowed, what happens when it runs out, half days?
- **Pay:** how is one salary built? What is cut? When is it paid, and how?
- **Law:** PF, professional tax, ESI, income tax: who decides, who files?
- **Extra:** advances, loans, overtime, festival bonus?
- **Privacy:** who may see salaries?
- **Pain:** what went wrong last time?

## Scoring (100 points)
Discovery 15. Requirements and scoping 15. Configuration correctness 25. Data and reconciliation 20. Client communication and curveballs 15. Documentation and handover 10.

Critical failure (caps the score at 60): a wrong net salary submitted for November, or one employee can see another's salary.

## Retrospective (M9)
1. Your score, by area.
2. Time to first value: site created to the first correct salary slip.
3. Three things you did well. Three to do differently.
4. Add 3 lines to your onboarding checklist about payroll.
5. Teach back: explain one salary slip, line by line, to a caregiver who has never seen one.
