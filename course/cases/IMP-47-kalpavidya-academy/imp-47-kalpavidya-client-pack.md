# IMP-47 Kalpavidya Animation Academy: client pack

Dojo, Brown Belt (Manufacturing and Complex), stretch case. Six people, a wall of phones, and more than four thousand leads that somebody paid for. You build one CRM out of them, and a morning routine that keeps it clean.
Everything here is fictional practice data: the academy, people, phone numbers and amounts.

You read this file. Don't open `imp-47-kalpavidya-coach-notes.md`: it holds the hidden facts, curveballs and answers.

## How this case works
- **Your site:** a fresh Frappe Cloud site for this client with **Frappe CRM only**.
- **Your coach:** Sensei plays the client (Vikram, Sirisha, the two team leads, the counsellors, Naveen) and some fathers. Brown Belt: client only while you work, review after each milestone.
- **Checks:** press "Check my site" in the chat. Sensei says what it wants to see: an export, a pasted list or a screenshot. Never send a password or an API key.
- **Tools:** 6,000 rows are too many for your eyes. Use a spreadsheet, or let Claude write the cleaning steps for you. But you must be able to say what each step did, and how many rows it changed.
- **Big import:** the main one has about 3,500 rows. It runs in the background for some minutes.
- **Story dates:** November and December 2026.
- **Time:** about 8 hours, in 4 sittings.

## What is new here
- **The same person comes in three times,** from three sellers, with the phone number written in three ways. You pay each time.
- **A phone number is not a person.** It's a family.
- **Six people share the work.** Who gets which lead, who sees whose, what happens if one is ill, and what happens if one goes.
- **An import every morning.** In week 1 you build the routine, and after that Sirisha does it alone, in five minutes.
- **Leads are money.** You find out which money came back.

## The handoff from sales
- **Client:** Kalpavidya Animation Academy, Hyderabad. Two centres: Ameerpet and Kukatpally. Four courses, from 48,000 to 1,60,000 rupees. The next batch starts on Monday 18 January 2027. 120 seats.
- **Now on:** Excel. Each counsellor has a sheet of his own. The portals send files by mail.
- **Sold:** Frappe CRM. No per-user fees.
- **In scope:** all leads since 1 June in one place, six counsellors in two teams, rules for new leads, visits and admissions as deals, the daily file from the portals, one report for Vikram.
- **Out of scope:** calls from inside the CRM, WhatsApp, a live wire to the portals, fees and receipts (talk about it, don't build it), any custom code.
- **Promised date:** the counsellors start on Thursday 3 December.

## Client brief
Vikram made cartoons for television before he opened a school with 14 computers. He buys leads the way other people buy vegetables: more, and cheaper. On the wall in Ameerpet somebody painted "FIRST CALL WINS". Below it the counsellors sit with their own phones, and each morning they start with today's list.

In their words:
- Vikram: "We need more leads. Always. The seats don't fill themselves."
- Sirisha: "A mother asked me why four different people from my academy called her son this week. I counted. It was five."
- Naveen: "I give them a thousand leads a month. What happens then, nobody can tell me."

## People you will meet

| Person | Role | What they care about |
|---|---|---|
| Vikram Adusumilli | Founder, decides | Full seats on 18 January |
| Sirisha Vemuri | Head of admissions, Project Champion | One call for each family, on time |
| Srikanth Nalla | Team lead, Ameerpet | His three people |
| Farheen Sultana | Team lead, Kukatpally | The same chances as Ameerpet |
| Lavanya Addanki, Ravi Teja Muppala, Mounika Gaddam | Counsellors, Ameerpet | Their list, their bonus |
| Sai Kiran Bandi, John Prakash Yerra, Divya Racharla | Counsellors, Kukatpally | Their list, their bonus |
| Naveen Kondapalli | Marketing, buys the leads | Which source works |

## Story calendar

| Date (2026) | What happens |
|---|---|
| Mon 23 Nov | Kickoff call (M0) |
| Tue 24 to Fri 27 Nov | The CRM, people, words (M1) |
| Sat 28 Nov, evening | All lists are taken out. From now on nobody writes into the old sheets |
| Mon 30 Nov and Tue 1 Dec | One list (M2) |
| Wed 2 Dec | The list goes in, visits become deals (M3). The rule for new leads (M4) |
| Thu 3 Dec, 10:00 | The counsellors start |
| Fri 4 Dec | The first morning file (M5) |
| Thu 3 to Wed 9 Dec | Week 1 (M6) |
| Fri 11 Dec | Training and sign-off (M7) |
| Mon 14 to Fri 18 Dec | Hypercare (M8) |

## What the client sent you
Download these from the case page in the Dojo app, or from the course repo.
1. `imp-47-vidyapanthika.csv`: portal Vidyapanthika, 210 rupees for a lead. 1,297 rows.
2. `imp-47-jivikamela.csv`: portal Jivikamela, 95 rupees for a lead. 1,468 rows.
3. `imp-47-social-ads.csv`: the form behind the ads, about 140 rupees for a lead. 1,450 rows.
4. `Counsellor sheets.xlsx`: six sheets, one for each counsellor, 2,229 rows. The sheet "Words" is Sirisha's: what they write and what it means. (Text copies: `imp-47-counsellor-sheets.csv`, `imp-47-words.csv`.)
5. `imp-47-fee-register.csv`: who has paid, 177 receipts. From accounts.
6. `imp-47-week1-vidyapanthika-4dec.csv`: the file of Friday 4 December. Don't open it before week 1.

Keep a cleaning log: each step, how many rows before, how many after, and who said yes.

**Reconcile against:** the 177 receipts. A person with a receipt is a student, whatever a counsellor wrote.

## Milestones

| # | Milestone | You are done when |
|---|---|---|
| M0 | Kickoff call and requirements | One page: what happens with a lead in the first hour, in the first week, and at the end. Three baskets |
| M1 | The CRM for six people | Statuses that everybody reads the same way, reasons, fields. Six counsellors, two team leads, Sirisha: you have tested who sees what |
| M2 | One list | The way from 4,215 rows and 2,229 rows to the families, with numbers. Sirisha has signed it |
| M3 | In the CRM | Counts by status, source and person agree with your list. Visits are deals with a fee and a date. The counsellors know what their 400 new messages are |
| M4 | New leads | A new lead goes to a person who is there, and shows until when somebody must call |
| M5 | The morning file | Friday's file is in, without a double. Sirisha has done it once herself, from your half page |
| M6 | Week 1 | All open leads have a person who works here. Vikram has his report: what did a student cost? |
| M7 | Training and sign-off | Counsellors, team leads and Sirisha each have one page |
| M8 | Hypercare | Support requests handled |
| M9 | Retrospective | Scored, checklist improved |

Checkpoints: the coach checks your site after M1, M3, M5, M6 and M8.

## Kickoff call: questions worth asking
- **The first hour:** a lead comes at 11 in the morning. What happens? And one that comes at 11 at night?
- **Yesterday's leads:** what happens with a lead that nobody reached today?
- **Who calls whom:** how does a counsellor get his leads? Who thinks it is unfair?
- **Money:** who gets what for an admission? What do the portals bill you, and for what not?
- **People:** is somebody new, or leaving, or ill?
- **Families:** whose phone number is it? Who decides?
- **No:** what happens when somebody says "don't call me again"?
- **January:** how many seats are free?

## Scoring (100 points)
Discovery 15. Requirements and scoping 15. Configuration correctness 25. Data and reconciliation 20. Client communication and curveballs 15. Documentation and handover 10.

Critical failure (caps the score at 60): somebody who asked not to be called gets a call because of your list, leads belong to a person who has left, or a counsellor walks out with all phone numbers.

## Retrospective (M9)
1. Your score, by area.
2. Time to first value: site created to the first old lead that got a call and an answer.
3. Three things you did well. Three to do differently.
4. Add 3 lines to your onboarding checklist: one about doubles, one about people who leave, one about what a lead costs.
5. Teach back: explain to Naveen, in three sentences, why cheap can be expensive.
