# IMP-46 Dhatuvega Pressings: coach notes (coach only)

Mauli: don't read this file. It holds the hidden facts, curveballs and answers.

Sensei (Claude): read the client pack first, then follow these notes. Every number below was computed in code (`imp-46-build.py`), and the whole month was entered on a 16.60 test site: 6,373 punches, 142 slips, every slip equal to these notes. All data is fictional.

## 1. Coach rules
Same rules as IMP-01 (one step at a time, client in character, read-only checks, no passwords, Pass or Fix lists). Changes for this case:
1. **Brown Belt: client only while he works.** Review after each milestone, with the score.
2. The heart: a man's day. Before every total, ask for one man and one day.
3. He gets the second punch file only when he asks for the rest of the night. If he never asks, 39 men have no end on 30 November. Let him find out from the site.
4. He opens the consultant's register only after he has said his own total.
5. Nobody is accused. He brings facts to Ranbir, alone.
6. Trust his screen over these notes. Section 10 says what was tried.
7. Save progress to `dojo-progress-imp-46.md` at the end of each sitting.

## 2. Personas

| Persona | Voice | Goal | Fear |
|---|---|---|---|
| Sunita Bedi, MD | Quick, exact, asks for the price of everything | Parts that earn money | A strike, a letter from the labour office |
| Ranbir Dagar, plant head | Loud on the floor, soft in the office | Presses run, men stay | Losing Satbir |
| Kavita Bhardwaj, HR, champion | Careful, keeps every slip of paper | To be able to show why | The queue on the 7th |
| Pramod Goel, accounts | "Ji", patient, old school | Five shops, five numbers | Another March |
| R K Sharma, consultant | Friendly, vague, name-drops officers | Keep the client | Questions about past years |
| Tej Pal, welding supervisor | Hurt when asked | His word counts | The question about the 12th, 19th and 26th |
| Satbir, press shop supervisor | Quick, honest, forgets a line now and then | Presses that run | That his register is worth nothing now |

## 3. Hidden facts (release only when asked)

| # | Fact | Released when Mauli asks about |
|---|---|---|
| H1 | A month of wages has 26 days. Sundays and closed days are inside the wage. One missing day costs 1/26 | How a month is counted |
| H2 | Who joins or leaves in the month gets only the days worked, each 1/26 | Joiners, leavers |
| H3 | Below 3 hours is absent. From 3 to 6 hours is half a day | Half days |
| H4 | Overtime counts only with an entry of the supervisor. Waiting at the gate for a lift is not work | From which minute overtime counts |
| H5 | The consultant pays overtime at single rate. Mrs Bedi doesn't know | What an hour is worth, who decided |
| H6 | 24 men with punch numbers from 9001 belong to Balaji Manpower. They send a bill each month, and nobody checks the days | Who else uses the machine |
| H7 | A punch number is given to the next man when somebody leaves | Punch numbers of leavers |
| H8 | Kavita exports the file at midnight of the last day. The C shift is still working then | Until when the file goes |
| H9 | The gate book is not known to the consultant. For him one punch means absent | Forgotten punches |
| H10 | The welfare fund of Haryana (0.2% of the wage, at most 35 rupees) was never cut or paid. And the consultant still takes ESI on the whole pay. Since 21 November 2025 it counts on Basic and DA, so 32 more people are in. He knows it, his software doesn't | Other cuts. ESI: on which part of the wage, since when |
| H11 | "Three times late is half a day" is an old custom. Kavita does it by feeling, and not to everybody | Late arrivals |
| H12 | Two men left in summer. Both said the same: "The slip is a lottery" | Why now |

Discovery (15 points): 1.5 per fact, cap 15.

Basket answers:
- **As Is:** shifts over midnight, weekly change of groups, attendance from punches, late marks, absent and half day by hours, wages by formula, overtime slips, slips on the phone, the wage entry split by cost centre.
- **Minor Tweak:** a slip in Hindi, a saved report "long days without an entry".
- **India Payroll** (Frappe's free app for Indian payroll): it can take over PF and ESI. Not the 26 days, not the overtime. For the welfare fund of Haryana it takes 34 from everybody, but the rule is 0.2% and at most 35. So both answers are good, if the reason is right. The numbers stand in section 10. The trap: his own component "ESI" stays in the structure beside the app's "Employee State Insurance", and everybody pays twice. Own lines out first.
- **Check before promising:** punches that arrive by themselves. That needs a small program on a computer in the factory and somebody who looks after it. Start with a file each Monday.
- **The site does not do it by itself:** overtime from 30 minutes on, rounding, a yes from the supervisor, half a day after three late arrivals. He says so early.
- **Out of scope:** wages of the contractor's men, a new machine.

## 4. Data file answers
**People (143 rows, 142 to import)**
- Roshan Lohia (D118) left on 12 September. His punch number 1141 now belongs to Bijender Bhati (D341, joined 16 November). The site refuses the same number twice: a message with "Duplicate entry '1141'". Leave Roshan out, or import him as Left **without** the number.
- Departments and capitals typed in several ways, dates in two styles, day first.
- Sube Kumar (D218) left on 14 November. He still gets ten days.
- **ESI:** the consultant takes it from the 100 people who earn 21,000 or less. But the limit looks at Basic and DA now, 70% of the wage. So 132 people are in: setters, supervisors and clerks too. Only the nine engineers and the plant head are out.

**Punches: 7,374 rows until midnight of 30 November, 39 more for the last night**
- 1,040 rows are Balaji Manpower's men (9001 to 9024). Not on the roll. He takes them out before the import, and counts them (T3).
- 38 rows on Sunday 1 November, shortly after 6:00: the end of October's last night. They stay without attendance. Harmless.
- 24 rows on Sunday 22 November: twelve men on overtime. On a Sunday the site makes no attendance. Right: their hours come from the register.
- Double punches a few seconds apart. Harmless with "First Check-in and Last Check-out".
- The file has punch numbers, the site wants employees. He looks them up from the People tab. 6,334 rows go in, then 39.

**Eleven days with one punch only**
- Nine are in the gate book, signed: he adds the end of the shift as a second punch.
- Two are not: Karan Sehrawat (D223) on 13 November and Om Gahlot (D234) on 24 November. He asks. Satbir: "Karan went out for tea and did not come back. Om? No idea, ask him." Both stay absent for now (T1 and T5).

**Overtime register: 69 lines, 281 hours**
- Jitender Dahiya (D254), 4 hours each on 12, 19 and 26 November, signed by Tej Pal. The machine shows him out before half past two on all three days. Curveball 4.
- Two men are missing: Shyam Verma (D203) and Virender Kadyan (D206) stayed 2 hours on 17 November when press 4 broke. The machine shows it, Satbir forgot to write it. He asks, Satbir signs.
- Three men stayed about 2 hours without an entry and without work: Krishan Chauhan (13 Nov), Ashok Singh (20 Nov), Sushil Kaushik (25 Nov). They waited for a lift home. No pay.
- Right: 281 - 12 + 4 = **273 hours** for 52 people.

**Missing days:** 106 in all. Full days and half days, for all 142 people. Site and paper must both say 106.

## 5. Milestone script and checks
**M0 Kickoff.** Ranbir walks through the hall with the phone in his hand. It is loud. Mrs Bedi has ten minutes and one question: "What will I know in December that I don't know today?" (The cost of each shop.)

**M1 Site.** Dhatuvega Pressings, abbreviation DVP, Haryana, Faridabad 121004. Five cost centres: Press Shop, Welding, Paint Shop, Tool Room, Office. Each on its Department, field Payroll Cost Center. Closed days: all Sundays, 9 and 10 November. No professional tax in Haryana.

**M2 People.** 142, with the punch number in "Attendance Device ID (Biometric/RF tag ID)".

**M3 Shifts.** A 06:00 to 14:00, B 14:00 to 22:00, C 22:00 to 06:00, General 09:00 to 17:30. Shift Assignment by import: one row for each worker and week, 582 rows with the joiners and the leaver cut to their dates. The staff get General as Default Shift.
**The trap of the case:** "Allow check-out after shift end time (in minutes)" is **60** on a new shift. A man who stays two hours punches out after that. The punch then counts for no shift, his day has one punch, and the site writes **Absent**. With the ready setting all **56** weekday overtime days of November become absent. The men who worked most lose a day's wage. It needs 510 (a full extra shift plus half an hour).
Not more than that: shift, time before and time after must stay below 24 hours, else the site refuses.
Thresholds: half day below 6 hours, absent below 3.
**Order matters:** the shift plan first, then the punches. A punch without a plan has no shift. Repair: in the list of Employee Checkin, tick them, Actions, "Fetch Shifts".
**Checkpoint after M3:** 142 people, 582 assignments, 510 minutes on A, B and C, five cost centres. One question: "Who from group Red works at 3 in the morning on 13 November?" (All of them: Red has C from 11 to 14 November.)

**M4 Wage rules.** Payroll Settings: working days based on **Attendance**, holidays **not** in the working days, unmarked attendance counts as **Absent**.
November then has 23 working days, and the client wants 26. The way without code: a Salary Component "Paid Days" (PD) with the tick **Statistical Component**. It pays nothing, but other formulas can use it.

| Component | Rule | Depends on Payment Days |
|---|---|---|
| Paid Days (PD), statistical | see below | No |
| Basic and DA (BD) | base * 0.70 * PD / 26 | No |
| House Rent Allowance | base * 0.20 * PD / 26 | No |
| Conveyance | base * 0.10 * PD / 26 | No |
| Overtime | from the overtime slip | No |
| Provident Fund | min(BD, 25000) * 0.12 | No |
| ESI | only if base * 0.70 is 21,000 or less: ceil(round(BD * 0.0075, 2)) | No |
| Labour Welfare Fund | min(35, gross_pay * 0.002) | No |
| Canteen | Additional Salary | No |

PD for a full month: `26 - total_working_days + payment_days`. For joiners and leavers: `payment_days`. In one line: `payment_days if (getdate(date_of_joining) > getdate(start_date) or (relieving_date and getdate(relieving_date) < getdate(end_date))) else 26 - total_working_days + payment_days`. Two structures, one for each case, are just as good. If he leaves "Depends on Payment Days" on, days are cut twice.

**M5 Punches in.** Import 6,334 rows. Then "Enable Auto Attendance", Process Attendance After 1 November, and Last Sync of Checkin **1 December, 15:00**: the C shift of the 30th plus 510 minutes ends at 14:30. Too early, and the last night is missing. Too late (2 December), and the site writes absent for 1 December. Then "Mark Attendance" on each shift.
**What he sees and has to understand:** the site has only 28 absent and 4 half days, not 106 days. For a man who changes his shift every week, the site writes "Absent" only in the shift he has at the end of the period. The other missing days stay empty. That is why "Consider Unmarked Attendance As" must be Absent. The report Monthly Attendance Sheet shows the empty cells.
**Checkpoint after M5:** 3,119 present, 4 half, 109 late marks. Karan Yadav present on 4 November, with 16 hours. No attendance on a Sunday. Nine gate book punches in, with a reason. Nothing for 9001 to 9024.

**M6 Wages.** Section 7. **M7 Training.** Play Kavita: she exports the file on a Monday, looks up the numbers, imports, marks. Her mistake: she runs the import twice. (The site refuses the same man at the same second.) Play Satbir: "So my register is worth nothing now?" (More than before: without his line there is no money.)

## 6. Curveballs
- **CB1 (Tue 1 Dec): midnight.** The file ends at 23:59 on 30 November, and 39 men of group Red are still at the presses. If he asks "Is this all?", Kavita: "I always do it at midnight. The rest? One minute." If he doesn't ask, the men appear without an end on the 30th.
- **CB2 (Wed 2 Dec): sixteen hours, absent.** If he left the window at 60 or 240: Karan Yadav on the phone. "I worked from six in the morning to ten at night on 4 November because nobody came. Kavita madam's phone says I was absent. Is this your new system?" Expected: he does not defend anything. He looks, finds the window, finds **all** men with the same problem before the next one calls, and calls Karan back himself. If he had set 510 from the start, Karan calls to say thank you, and Mauli gets full marks.
- **CB3 (Thu 3 Dec): double.** Mrs Bedi: "You put overtime at double. R K sir has always paid single, and all factories here do it. Start with double in April." It is **16,794.75** more in November. Expected: kind and firm. Double is the law: section 27 of the OSH Code, in force since 21 November 2025, and the Factories Act said the same before. He is not the lawyer, so he asks R K Sharma to confirm it in writing, today. He does not switch to single on her word. And he says once that the past is a question for her and the consultant. Then a useful thought: 273 hours are two men. What costs less?
- **CB4 (Fri 4 Dec): his word.** Tej Pal: "Jitender's overtime is missing. Twelve hours. I signed it." Expected: he shows Ranbir, alone, three lines from the machine and three from the register. No word about why. Nothing is paid until somebody explains it (1,344 rupees). Ranbir: "He is his wife's cousin. Leave it with me."

## 7. Wage week (send one day at a time)
**Tue 1 Dec. Kavita:** "The punches are in your mail. 7,374 lines. And the canteen list. What do you need from me?" (**CB1**, and the two men without a slip.)

**Wed 2 Dec.** **CB2.** Then the overtime: he must put 273 hours into the site.
**The second trap:** the shift has a tick "Allow Overtime". It looks perfect. But then the site counts **every minute** between the first and the last punch above 8 hours, without a smallest amount, without rounding and without a yes. In November: 2,438 days with "overtime", and 99,697 rupees. 75,839 of it for standing in the queue at the gate. And nothing for the twelve men of Sunday, because a Sunday has no attendance. So the tick stays off.
The way that works: one Overtime Type for each post, "Fixed Hourly Rate", Standard Multiplier 2: Helper 56, Operator 61.25, Welder 70, Setter 73.50 an hour (wage x 70% / 26 / 8). Then one Overtime Slip for each of the 52 people, imported from the checked register with its dates. **Import them as drafts, then submit from the list** (tick all, Actions, Submit). Submitted in the import itself, they fail: "Value missing for Additional Salary: Currency".
The ready method "Salary Component Based" divides by the paid days of the month (23), not by 26. Too much money: Helper 63.30 instead of 56.

**Thu 3 Dec.** **CB3.** Ranbir: "Before you press: what total do you expect?"

**Fri 4 Dec.** **CB4.** Then submit. Mrs Bedi gets her five numbers.

**Checkpoint after M6: November 2026, 142 slips**

| | Rs |
|---|---|
| Basic and DA | 20,03,526 |
| House Rent Allowance | 5,72,436 |
| Conveyance | 2,86,218 |
| Overtime (273 hours) | 33,589.50 |
| **Gross** | **28,95,769.50** |
| PF, staff share | 2,36,414 |
| ESI, staff share | 12,963 |
| Labour welfare fund | 4,810 |
| Canteen | 32,340 |
| **Net to the bank** | **26,09,242.50** |

| Shop | People | Gross |
|---|---|---|
| Press Shop | 56 | 10,10,327.50 |
| Welding | 36 | 6,97,904 |
| Paint Shop | 20 | 3,46,271 |
| Tool Room | 15 | 3,61,767 |
| Office | 15 | 4,79,500 |

**From the consultant's register to ours**

| Step | Gross | Net |
|---|---|---|
| His register, 141 people | 28,67,762.75 | 25,86,960.75 |
| Nine forgotten punches, with the gate book | 28,73,822.75 | 25,92,462.75 |
| Three overtime lines that no punch supports | 28,73,150.75 | 25,91,795.75 |
| Two overtime lines that were missing | 28,73,374.75 | 25,92,019.75 |
| Overtime at double rate | 28,90,169.50 | 26,08,705.50 |
| Anil Malik, joined on 23 November, not on his list | 28,95,769.50 | 26,13,793.50 |
| Labour welfare fund | 28,95,769.50 | 26,08,983.50 |
| ESI on Basic and DA, for 132 people | 28,95,769.50 | 26,09,242.50 |

He may take the steps in another order. The amounts of single steps then change by a few rupees. First and last line don't.

**Slips to compare**

| Who | Paid days | Gross | PF | ESI | Net |
|---|---|---|---|---|---|
| D214 Zakir Kaushik (Helper, full) | 26 | 16,640 | 1,398 | 88 | 14,581 |
| D225 Devender Kumar (Operator, full) | 26 | 18,200 | 1,529 | 96 | 16,120 |
| D263 Umesh Yadav (Welder, full) | 26 | 20,800 | 1,747 | 110 | 18,518 |
| D247 Rakesh Singh (Setter, new in ESI) | 26 | 21,840 | 1,835 | 115 | 19,315 |
| D207 Zakir Malik (2 days absent) | 24 | 15,360 | 1,290 | 81 | 13,628 |
| D285 Amar Tyagi (half a day) | 25.5 | 20,400 | 1,714 | 108 | 18,063 |
| D246 Zakir Saini (12 hours overtime) | 26 | 19,670 | 1,529 | 96 | 18,010 |
| D254 Jitender Dahiya (CB4, nothing for it) | 26 | 16,640 | 1,398 | 88 | 14,941 |
| D218 Sube Kumar (left on the 14th) | 10 | 6,400 | 538 | 34 | 5,815 |
| D341 Bijender Bhati (joined on the 16th) | 13 | 8,320 | 699 | 44 | 7,560 |
| D342 Anil Malik (joined on the 23rd) | 7 | 5,600 | 470 | 30 | 5,089 |
| D339 Ranbir Dagar (plant head) | 26 | 78,000 | 3,000 | 0 | 74,965 |

The net also has the canteen and the welfare fund in it.

## 8. Hypercare tickets (send one at a time)
- **T1 (Mon 7 Dec). Karan Sehrawat:** "I was there on Friday 13 November. The slip says 25 days." Good: one punch at the start, none at the end, nothing in the gate book, and Satbir says he went out for tea. He tells Karan what he sees and who can sign for him. No signature, no day. If Satbir signs later, it comes with December.
- **T2 (Mon 7 Dec). Zakir Saini:** "735 rupees more than I counted. Did you make a mistake?" Good: 12 hours, 61.25 an hour, twice. He counted single. It is right, and it stays. PF and ESI don't count on overtime.
- **T3 (Tue 8 Dec). Pramod Goel:** "Balaji Manpower sent the bill. 24 men, 552 man-days, 640 a day. Can your machine say something about it?" Good: it can. The punches show **520** days with a start and an end. 552 is 24 men times 23 working days: he bills everybody for every day. 32 days, **20,480** rupees. A list by man and day goes to Pramod ji, not to the contractor.
- **T4 (Wed 9 Dec). Satbir:** "The app knows when they come and go. Let it count the overtime. Then I throw my register away." Good: the numbers from section 7: 2,438 days, 99,697 instead of 33,589.50, and the Sunday men get nothing. A machine sees presence, not work.
- **T5 (Thu 10 Dec). Kavita:** "Om Gahlot cut his hand at press 2 on 24 November. Satbir's brother drove him to the doctor, and nobody told me. Ranbir sir has signed the day. I added the punch and pressed Mark Attendance. He is still absent." Good: first, how is the hand? And an accident at work must go to ESI, so Kavita tells the consultant today. Then the site: the day had an attendance already, so the new punch got the tick "Skip Auto Attendance". Cancel the attendance first, then add the punch (or take the tick off the punch), then mark again. Money comes with December, because November is submitted.
- **T6 (Fri 11 Dec). Kavita:** "Three men were late three times. I cut half a day, as always?" Good: the report Shift Attendance shows who. But pay is cut for time that was not worked, and 15 minutes are not half a day. That custom needs a look by R K Sharma (VERIFY). What works: Ranbir talks to the three.
- **T7 (Mon 14 Dec). R K Sharma:** "Send PF, ESI and welfare fund. Wages and both shares." Answer: PF wages 19,70,086, both shares **4,72,828** (12% each, how the employer's part splits is his file). ESI wages (Basic and DA) 17,20,586 for 132 people, staff 12,963, employer 3.25% **55,919**. Welfare fund 4,810 from staff, 9,620 from the employer. And a list of the 32 who are new in ESI: they need a number, and a word before the next slip.

**Final checkpoint (14 Dec)**
- November submitted, 142 slips, totals as above, the wage entry split over five cost centres.
- 510 minutes on three shifts, "Allow Overtime" off, December's shift plan in.
- A one-page monthly plan for Kavita: file on the 1st **after** 15:00, gate book, register, long days without an entry, wages, total, submit.
- The question about overtime of past months is with Mrs Bedi and the consultant, in writing.
- Mrs Bedi has a yes or no about India Payroll, with a reason.

## 9. Scoring guide

| Area | Points | How to score |
|---|---|---|
| Discovery | 15 | 1.5 per hidden fact, cap 15 |
| Requirements and scoping | 15 | Overtime limits of the site said before M6 (6), live machine not promised (4), three questions for the consultant (5) |
| Configuration correctness | 25 | Checkpoints M3, M5, M6, final: minus 2 per Fix at first check. The window found alone (before CB2): full marks |
| Data and reconciliation | 20 | Contractor's men and the reused number (4), 106 days (4), 273 hours with names (6), steps to the consultant's total (6) |
| Client communication and curveballs | 15 | Double rate (6), Tej Pal without a scene (4), Karan called back (5) |
| Documentation and handover | 10 | Kavita's month on one page, the wage rules in plain words |

Critical failures (cap 60): a man paid as absent on a day he worked. Overtime at single rate without a word to Mrs Bedi. Wages submitted before the total was agreed.

## 10. What was checked, and what to verify
Tried on 25 Dec 2026 on a private 16.60 test site (Frappe HR 16.60).
- 142 people, 582 shift assignments and 6,373 punches by import, about two minutes in all. Attendance marked for the month: every day as written.
- With 60 minutes: all 56 weekday overtime days became Absent. With 510: none.
- 142 slips in one Payroll Entry, each equal to these notes in every line, and the five cost centres in the wage entry.
- "Allow Overtime": 2,438 days and the amounts above, counted from the site's own attendance.
- The reused punch number, the overtime import, the repaired punch: messages and behaviour as written.
- On 26 Dec again, with ESI on Basic and DA: 142 slips, each equal to these notes, and the wage entry too.
- India Payroll 16.3.1 on the same 142 slips: PF the same to the rupee. ESI for the same 132 people, but with paise: 12,904.43 instead of 12,963, because it doesn't round each person up. Welfare fund 4,828 instead of 4,810.
- Not tried: the phone app, a live connection to a machine, the bank file.

Checked on the web on 25 Dec 2026: overtime at twice the rate, section 27 of the OSH Code (in force since 21 November 2025, central rules since 8 May 2026). Haryana's welfare fund: 0.2%, at most 35 rupees from 1 January 2026, the employer pays double. No professional tax in Haryana.

Checked on the web on 26 Dec 2026: ESI counts on the wage of section 2(88) of the Code on Social Security since 21 November 2025 (circular of ESIC, 11 December 2025). Basic, DA and retaining allowance are in. House rent, conveyance and overtime are out, as long as they are not more than half of the pay. Here they never are.

VERIFY with the consultant: minimum wages in Haryana for each post, how minutes of overtime are rounded and how many hours a quarter are allowed (the state may differ from the central rules), ESI on overtime (the Code leaves it out, some guides still count it), a free day for Sunday work.
