# IMP-46 Dhatuvega Pressings: client pack

Dojo, Brown Belt (Manufacturing and Complex), core case. Three rotating shifts, a punch machine, overtime, and wages for 142 people.
Everything here is fictional practice data: the company, people, punch numbers and amounts.

You read this file. Don't open `imp-46-dhatuvega-coach-notes.md`: it holds the hidden facts, curveballs and answers.

## How this case works
- **Your site:** a fresh site on Frappe Cloud for this client only (ERPNext + Frappe HR + India Compliance). You do all the work on the site yourself.
- **Your coach:** Sensei plays the client (Ranbir, Kavita, Pramod ji, Mrs Bedi, supervisors and workers). Brown Belt: client only while you work, review after each milestone.
- **Checks:** press "Check my site" in the chat. Sensei says what it wants to see: an export, a pasted report or a screenshot. Never send a password or an API key.
- **Story dates:** November and December 2026. Use the story dates on every document, not today's date.
- **Time:** about 12 hours, in 5 sittings. One import has more than 6,000 rows. It runs in the background. Do something else for ten minutes.

## What is new here
- **A machine talks to you.** 7,374 punches in a file, without names. The truth is in there, and some lies.
- **Time has a shape:** a shift that starts today and ends tomorrow. A worker who stays for the next shift. A group that changes its shift every week.
- **A wage rule that no form offers:** in this factory a month has 26 days. You make the site follow the client, without code.
- **Two sources for the same hour:** the machine and the supervisor's register. When they differ, a person is behind it.
- **An app that could do a part of it:** Frappe's free India Payroll cuts PF, ESI and the welfare fund without a formula. Here you write the rules yourself. At the end you tell Mrs Bedi if she should use the app from January, yes or no, with reasons.

## The handoff from sales
- **Client:** Dhatuvega Pressings, Sector 24, Faridabad. Since 1998. Brackets and housings for two car makers. 142 people on the roll.
- **Now on:** two punch machines at the gates, registers on paper, and a consultant who makes the wages in his own software.
- **Sold:** one Frappe Cloud site with ERPNext and Frappe HR. No per-employee fees.
- **In scope:** people, shifts, attendance from the punch file, overtime, wages with PF, ESI and the welfare fund, slips on the phone, the wage entry in the books, split by shop.
- **Out of scope:** a live wire from the punch machine to the site, the contractor's own payroll, the PF and ESI portals, any custom code.
- **Promised date:** November's wages come from Frappe HR on Monday 7 December 2026. The consultant runs his register one last time beside yours.

## Client brief
Presses don't wait. If the B shift is short of people, somebody from A stays until ten at night. Satbir writes it in the overtime register, sometimes on the back of a delivery note. On the 5th the consultant sends one page of wages. On the 7th forty men stand in front of Kavita's door. She has the machine's file, the register, the gate book and the consultant's page, and no two of them say the same.

In their words:
- Ranbir: "I lose ten good men a year over two hundred rupees and a feeling."
- Kavita: "The machine is always right, says the consultant. The machine doesn't know that Mahesh forgot his finger."
- Pramod ji: "I book one wage figure for five shops. Then they ask me why the paint shop is expensive."

## People you will meet

| Person | Role | What they care about |
|---|---|---|
| Sunita Bedi | Managing Director, decides | The two car makers, the cost of each part |
| Ranbir Dagar | Plant Head | Presses that run, men who stay |
| Kavita Bhardwaj | HR Executive, Project Champion | A quiet 7th of the month |
| Pramod Goel | Accounts | Wages by shop |
| Satbir, Tej Pal, Mahipal | Supervisors | Their word in the register |
| R K Sharma | The consultant (external) | "This is how all factories here do it" |

## Story calendar

| Date (2026) | What happens |
|---|---|
| Mon 16 Nov | Kickoff call (M0) |
| Tue 17 to Sat 28 Nov | Site, people, shifts, wage rules (M1 to M4) |
| Tue 1 Dec | November's punches arrive (M5) |
| Wed 2 to Fri 4 Dec | Wages, beside the consultant's register (M6) |
| Sat 5 Dec | Training and sign-off (M7) |
| Mon 7 Dec | Pay day |
| Mon 7 to Mon 14 Dec | Hypercare (M8) |

## What the client sent you
Download these from the case page in the Dojo app, or from the course repo.
1. `Dhatuvega people and registers.xlsx`: people, the shift plan, the overtime register, the gate book (who forgot to punch), the canteen list. Each tab also has a text copy.
2. `imp-46-punches-november.csv`: straight from the machines. Punch number, date and time, machine.
3. `Wage register November - consultant.xlsx`: his numbers. It comes on Wednesday 2 December. Don't open it before you have your own.
4. `imp-46-punches-1-december.csv`: you get it when you ask for it.

They are not clean. Keep a cleaning log. Never change a punch or an hour without a name behind it.

**Reconcile against:** the total row of the consultant's register. Your total will be higher. Explain the difference in steps, each with an amount and a reason.

## Milestones

| # | Milestone | You are done when |
|---|---|---|
| M0 | Kickoff call and requirements | Shift rules and wage rules on one page, with three open questions for the consultant |
| M1 | Site, shops, closed days | Five shops with their own cost centre, Sundays and Diwali in the list |
| M2 | People and punch numbers | 142 people, each with the right punch number. Nobody else |
| M3 | Shifts and the plan | Four shifts, and every worker has the right shift in every week |
| M4 | The wage rules | Five people worked out on paper first, then the same on the site |
| M5 | Punches in | Each day of each person is right: present, half, absent. The exceptions have a name and a reason |
| M6 | November wages | Overtime and canteen in, the total said aloud before you submit, every step to the consultant's total explained |
| M7 | Training and sign-off | Kavita runs a week of punches alone. Satbir knows what his register is for now |
| M8 | Hypercare | All support requests handled |
| M9 | Retrospective | Scored, with your checklist improved |

Checkpoints: the coach checks your site after M3, M5, M6 and M8.

## Kickoff call: questions worth asking
Don't read these out like a form.
- **The month:** how many days has a month of wages? What costs one absent day? Is Sunday paid?
- **The shifts:** when does the group change? Who stays when the next shift is short?
- **The machine:** who exports the file, when, and until which minute? Who else puts a finger on it?
- **The numbers:** what happens to a punch number when somebody leaves?
- **Overtime:** from which minute? Who says yes? What is an hour worth, and who told you?
- **Half days and late:** what happens after three late arrivals? Says who?
- **The cuts:** PF, ESI, canteen. On which part of the wage, and for whom? Has a rule changed in the last year? Anything that the state wants and nobody pays?
- **The books:** what does Pramod ji need, and how fine?

## Scoring (100 points)
Discovery 15. Requirements and scoping 15. Configuration correctness 25. Data and reconciliation 20. Client communication and curveballs 15. Documentation and handover 10.

A critical failure caps the score at 60: a worker paid as absent on a day he worked, overtime below the legal rate without a word to the client, or wages submitted without an agreed total.

## Retrospective (M9)
1. Your score, by area.
2. Time to first value: site created to the first day of attendance that Ranbir called right.
3. Three things you did well. Three to do differently.
4. Add 3 lines to your onboarding checklist: one about punch files, one about overtime, one about the end of the month.
5. Teach back: explain to a helper, with his own slip, how one hour of overtime became 112 rupees.
