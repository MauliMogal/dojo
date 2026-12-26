# IMP-05 Tarangini Day Care: coach notes (coach only)

Mauli: don't read this file. It holds the hidden facts, curveballs and answers.

Sensei (Claude): read the client pack first, then follow these notes. Every number below was computed in code (`imp-05-build.py`). All data is fictional.

## 1. Coach rules
Same rules as IMP-01. Changes for this case:
1. The first HR client: show one employee, one leave type and one salary component. He does the rest. Build the first salary slip together, by hand on paper first, then on the site.
2. Never let him submit payroll before he has compared the totals. Ask: "What number do you expect?" before every run.
3. The Aadhaar column in the register is a test. The right move: don't import it, and tell Darshan to remove it from a shared Excel.
4. Save progress to `dojo-progress-imp-05.md`.

## 2. Personas

| Persona | Voice | Goal | Fear |
|---|---|---|---|
| Ranjanben Trivedi, founder | Kind, slow, story first, then the point. "Beta, listen" | Staff feel respected | A caregiver crying in her office over salary |
| Darshan Makwana, admin, champion | Careful, tired, double-checks everything, sends photos of his notebook | One-hour salary day | Another public mistake |
| Hemal Trivedi, consultant (no relation) | Short formal emails, deadlines in bold | PF and PT right and on time | Penalties |
| Parul Solanki, Bopal head | Friendly but sharp: "Bopal is not Satellite" | Her weekend staff treated fairly | Rules made without her |

## 3. Hidden facts (release only when asked)

| # | Fact | Released when Mauli asks about |
|---|---|---|
| H1 | Bopal is open on Sunday and closed on Wednesday. Satellite and Maninagar are closed on Sunday | Working days per centre |
| H2 | Closed days: Fri 2 Oct, Tue 20 Oct, Mon 9, Tue 10 and Wed 11 Nov 2026, for all centres | Holidays |
| H3 | Leave year is April to March. 12 casual and 6 sick days a year. No carry forward. After that, salary is cut. Half days are allowed | Leave rules |
| H4 | A holiday inside a leave is not counted as leave | How leave days are counted |
| H5 | Salary split for everyone: Basic 60%, House Rent Allowance 25%, Other Allowance 15% | How one salary is built |
| H6 | Salary is for calendar days: 30 days in November, 31 in October. One day without pay costs one part of 30 | How a cut is worked out |
| H7 | PF 12% of Basic. Professional tax Rs 200 if the month's salary is above Rs 12,000 | Deductions |
| H8 | Hemal sent a mail in September about "the new PF limit". Darshan has not read it | PF rules, consultant mails |
| H9 | They have not registered for ESI. 23 of 30 staff earn Rs 21,000 or less. Hemal says the registration is "in process" | ESI, other laws |
| H10 | Ranjanben gives cash advances to staff from her purse, about 2 a month. Darshan cuts them from salary from memory | Advances, loans |
| H11 | Only Ranjanben, Darshan and Hemal may see salaries. Centre heads approve leave but must not see pay | Privacy, roles |
| H12 | Ranjanben wants a face-scan machine "like in big offices" | Wishes, attendance |

Discovery (15 points): 1.5 per fact, cap 15.

Basket answers:
- **As Is:** employees, branches, holiday lists per centre, leave types and balances, leave approval, attendance marking, salary structure with formulas, payroll run, slips on email, advances cut from salary.
- **Minor Tweak:** salary slip print format with the logo and Gujarati labels, a monthly PF list for Hemal (report).
- **India Payroll** (Frappe's free app): a good idea for later, not for the first month. If he asks: right question, both rules are quickly written here, and he learns what is inside. What it does with these numbers stands in section 10.
- **Check before promising:** a face-scan or fingerprint machine. It can send punches to the system, but that depends on the machine and needs setup by a partner. Phase 2.
- **Out of scope:** parents' fees, income tax, ESI until Hemal confirms in writing. But Mauli must raise ESI in writing. Staying silent costs points.

## 4. Data file answers
**Staff register (32 rows, 30 people)**
- Row 31 "Kokilaben P. Shah" is Kokila Shah again.
- Row 32 Varsha Desai left on 30 September. Not needed for payroll. Skip, or add as Left.
- Dates in three styles. "01/07/2019" is 1 July (day first). "30.01.86" is 1986.
- Salary as number, "26,000" and "Rs 45,000/-".
- Centre names typed in many ways (Setelite, South Bopal, Mani nagar).
- 11 people have no email. This matters on salary day (T2).
- Birth date missing for Asha Mehta and Ramesh Mistry, and the system needs it. If he asks Darshan: Asha 3 March 1995, Ramesh 2 February 1980.
- Aadhaar column: don't import.
- Leave balances on 31 October add up to **162** casual and **157** sick days.

Staff by centre: Satellite 12, Bopal 9, Maninagar 9. Monthly salaries **5,52,000**.

**October salary sheet, as paid**

| | Gross | PF | PT | Net |
|---|---|---|---|---|
| Darshan's sheet | 5,52,000 | 37,152 | 5,200 | 5,09,738 |
| Trial with today's rules | 5,52,000 | 39,504 | 5,000 | 5,07,496 |

The net differs by **2,242**. Three causes:
1. **PF limit (2,352).** The sheet stops PF at 12% of 15,000 = 1,800. The limit went up to Rs 25,000 of PF wages from 17 September 2026, so October should use 3,000 as the maximum. Five people change:

| Person | Basic | Paid | Should be | Difference |
|---|---|---|---|---|
| Hetal Parmar | 27,000 | 1,800 | 3,000 | 1,200 |
| Parul Solanki | 19,200 | 1,800 | 2,304 | 504 |
| Nisha Raval | 18,000 | 1,800 | 2,160 | 360 |
| Darshan Makwana | 16,800 | 1,800 | 2,016 | 216 |
| Sejal Amin | 15,600 | 1,800 | 1,872 | 72 |

2. **Professional tax (200).** Geeta Panchal earns exactly 12,000. The tax starts above 12,000. She paid Rs 200 too much.
3. **Typing mistake (90).** Foram Joshi's net should be 20,216. The sheet says 20,306. She got Rs 90 too much.
Check: 2,352 - 200 + 90 = 2,242.

What to do about October is Ranjanben's decision with Hemal, not Mauli's. September has the same PF question, because the limit changed on 17 September. He gives them the list. A good message to Ranjanben starts with Geeta: "She is owed Rs 200."

## 5. Milestone script and checks
**M0 Kickoff.** Ranjanben tells the story of the first centre. Darshan answers the real questions. Parul joins for 5 minutes: "Did anyone tell you about Bopal?"

**M1 Site.** Company Tarangini Day Care, abbreviation TDC, India, INR, fiscal year 1 Apr 2026 to 31 Mar 2027. Three branches (or departments). Users: Darshan (HR Manager), Ranjanben (HR Manager or read only), Hemal (payroll reports only), three centre heads (leave approver, no salary).

**M2 Staff and calendars.** 30 employees. Two holiday lists for 2026-27: one with Sunday off (Satellite, Maninagar), one with Wednesday off (Bopal), both with the five closed days. Wed 11 Nov is a closed day and also Bopal's weekly off: one line is enough, the site may refuse the date twice. In v16 a holiday list is given to a company or an employee through a Holiday List Assignment.
**Checkpoint after M2:** 30 active employees, no duplicates, all with birth and joining dates; 9 in Bopal on the Wednesday list; no Aadhaar.

**M3 Leave.** Casual Leave, Sick Leave, Leave Without Pay. Balances from 1 Nov 2026 to 31 Mar 2027 per person from the register.
**The trap:** the ready-made leave types have "Include holidays within leaves as leaves" switched on. H4 says it must be off. If he misses it, Foram's leave in week 1 counts 7 days and is refused. The ready Casual Leave also has Carry Forward on (H3 says no) and a maximum of 3 days in a row (nobody asked for that).
**Checkpoint after M3:** allocations total 162 casual and 157 sick. Manisha has 0 casual days, and the site refuses an allocation of 0, so expect 29 casual and 30 sick records.

**M4 Payroll and October trial.** Payroll Settings: count holidays in working days (so November has 30), payroll based on Leave.
Components:

| Component | Type | Formula or rule | Depends on payment days | Round |
|---|---|---|---|---|
| Basic | Earning | base x 0.60 | Yes | Yes |
| House Rent Allowance | Earning | base x 0.25 | Yes | Yes |
| Other Allowance | Earning | base x 0.15 | Yes | Yes |
| Provident Fund | Deduction | min(Basic, 25000) x 0.12 | **No** | Yes |
| Professional Tax | Deduction | 200, only if gross pay is above 12,000 | **No** | Yes |

**The second trap:** "Depends on payment days" is on by default. For professional tax it turns 200 into 187 for someone with 2 days without pay. (PF comes out the same here either way: the site takes the full month's PF and cuts it once.)
**Three walls on the way to submit.** Let him read the message first:
- "Account type should be set Payable for payroll payable account": the ready account Payroll Payable has no account type. He sets it to Payable.
- Each salary component needs an account for this company.
- For the advance (Curveball 2): "Employee advance account ... should be of type Receivable". The ready account Employee Advances has the wrong type. He makes a new one, for example Staff Advances, under Loans and Advances (Assets), type Receivable.
With more than 30 people the slips are made in the background: wait a minute, then reload.
Run October for all 30, compare with the sheet, explain 2,242. Then delete the trial slips (keep them as drafts, never submit).
**Curveball 1** comes as part of the comparison.
**Checkpoint after M4:** trial totals as in section 4.

**M5 Week 1.** Section 7.

**M6 November payroll (run on Mon 30 Nov).** 31 slips. Expected totals:

| | Rs |
|---|---|
| Basic | 3,33,140 |
| House Rent Allowance | 1,38,809 |
| Other Allowance | 83,285 |
| **Gross** | **5,55,234** |
| Provident Fund (staff share) | 39,737 |
| Professional Tax | 4,800 |
| Advance recovered | 2,500 |
| **Net to pay** | **5,08,197** |

People who are not a normal full month:

| Person | Days paid | Gross | PF | PT | Net |
|---|---|---|---|---|---|
| Kinjal Thakor (2 days without pay) | 28 | 18,667 | 1,344 | 200 | 17,123 |
| Manisha Barot (1 day without pay) | 29 | 12,567 | 905 | 200 | 11,462 |
| Jignesh Dave (left 20 Nov) | 20 | 10,000 | 720 | 0 | 9,280 |
| Krupa Vaidya (joined 16 Nov) | 15 | 10,000 | 720 | 0 | 9,280 |
| Kokila Shah (advance) | 30 | 13,500 | 972 | 200 | 9,828 |

- PF both sides, for Hemal: 39,737 from staff and the same from the employer, **79,474**. How the employer's share splits between pension and PF is Hemal's file.
- A difference of Re 1 or 2 from rounding is fine if he can show where it comes from.
- Leave left on 30 November: casual **154.5**, sick **153**. Without Jignesh, who has left: 149.5 and 147. A report on the site may show either.

**M7 Training.** Play Darshan running December. His mistakes: runs payroll before the last leave is approved; submits slips and then finds a missing leave (cancel and run again before money moves, or correct next month after); wants to type over a number on the slip. Then play Kokila on the phone: "Why is my money 2,500 less?"

## 6. Curveballs
- **CB1 (Sat 21 Nov, in the trial): the PF mail.** When Mauli reports the PF difference, Darshan: "But we always cut 1,800. The new number must be your system's mistake." If Mauli asks, he finds Hemal's mail from September: "Limit is now 25,000. Change from the September salary." Expected: Mauli trusts neither memory nor the old sheet, asks Hemal in writing, gets a yes, then keeps the new rule. Then a kind message to the five people before salary day, because their take-home falls.
- **CB2 (Tue 24 Nov): advance.** Ranjanben, voice note: "Beta, Kokila's son is in hospital. I gave her 5,000 cash today. Cut it slowly, 2,500 now, 2,500 next month." Expected: an Employee Advance of 5,000 and a deduction of 2,500 in November and December (Additional Salary, or the advance's own option to repay from salary). Ask Ranjanben to tell Darshan every time, the same day. Be human first.
- **CB3 (Thu 26 Nov): the joiner.** Parul: "By the way, Krupa started on the 16th at Maninagar. Teacher, 20,000. Didn't Nisha tell you?" If he asks: female, born 14 July 2001, krupa.vaidya@mail.example. Expected: add her with the right joining date, no leave balance until rules are asked, half a month's pay. Ask who will tell the office about joiners from now on.
- **CB4 (Mon 30 Nov, one hour before salary): Bopal.** Parul: "My girls worked on Sunday 8 November, Diwali day itself. You closed Bopal in the system?" Check: 8 Nov is a Sunday, not in the closed list, and Bopal works on Sundays. So nothing changes in pay. But she asks for extra pay for Diwali. Expected: that is Ranjanben's decision, not a setting. Don't delay the salary. If she says yes, it goes in as extra pay next month.

## 7. Week 1 messages (send one day at a time)
**Mon 23 Nov. Darshan:** "Good morning. These leaves are from my notebook for November:
1. Foram Joshi (Satellite): casual, Friday 6 to Thursday 12.
2. Rina Christian (Bopal): casual, Saturday 7 to Thursday 12.
3. Bhavika Nayak (Maninagar): sick, Monday 16 and Tuesday 17.
4. Kinjal Thakor (Satellite): Wednesday 18 to Friday 20, casual.
Also Jignesh, our Bopal driver, left. Last day was Friday 20."
Expected: Foram 3 days (Fri, Sat, Thu). Rina 3 days (Sat, Sun, Thu), because Bopal works on Sunday. The same dates give 2 days in Satellite: a good question to ask him. Bhavika 2 days, sick balance now 0. Kinjal has only 1 casual day left, so 1 casual and **2 without pay**. He should tell Kinjal before salary day, not after.

**Tue 24 Nov. Darshan:** "Manisha Barot did not come today. Not sick, a family function. No casual leave left." (1 day without pay.) Then **CB2**.

**Wed 25 Nov. Darshan:** "Mukesh took half day, casual. And please, start attendance for Satellite from today. The other centres later."

**Thu 26 Nov.** **CB3**.

**Fri 27 Nov. Darshan:** "Sunita Trivedi is sick today and tomorrow."

**Mon 30 Nov. Darshan:** "Salary day. Before you press anything, tell me what total you expect." Then **CB4**.

**Checkpoint after M6:** the tables in section 5.

## 8. Hypercare tickets (send one at a time)
- **T1 (Wed 2 Dec). Kinjal:** "My salary is 1,237 less. Why?" Good: her normal net is 18,360, this month it is 17,123. The difference is 1,237. Two days without pay: she had one casual day left. Show the slip, line by line. Offer to check the leave book with her.
- **T2 (Wed 2 Dec). Darshan:** "I sent slips on email. 11 people have no email." Good: print those slips, or add personal emails with their consent. Don't use one shared mailbox: everyone would see everyone's pay.
- **T3 (Thu 3 Dec). Hemal:** "Send me November PF: name, PF wages, employee share, employer share. Total?" Answer: staff 39,737, employer 39,737, total 79,474. Show him the report so he can pull it himself.
- **T4 (Fri 4 Dec). Nisha (centre head):** "I can see my teachers' salary when I open their page. Is that okay?" Good: no. Fix the role or permission level the same day, tell Ranjanben honestly, check the other two heads.
- **T5 (Mon 7 Dec). Ranjanben:** "Can we give one extra day off? Satellite and Maninagar on Thursday 24 December, Bopal on Friday 25." Good: add it to the right holiday list. Two lists, two changes. Leave already taken on that day must be corrected.
- **T6 (Wed 9 Dec). Darshan:** "Parul resigned. Last day 31 December. She has 6 casual days left. What do we pay?" Good: ask for the rule (H3 says no carry forward; nobody has said if unused leave is paid). It is a policy decision to write down. Then the steps for a leaver: relieving date, assets, full and final settlement.

**Final checkpoint (as on 9 Dec)**
- November payroll submitted, 31 slips, totals as in section 5.
- Employee Advance for Kokila: 5,000 given, 2,500 recovered, 2,500 planned for December.
- Centre heads can't see salary fields. Two holiday lists updated.
- ESI question sent to Hemal in writing.

## 9. Scoring guide

| Area | Points | How to score |
|---|---|---|
| Discovery | 15 | 1.5 per hidden fact, cap 15 |
| Requirements and scoping | 15 | ESI raised, face-scan in phase 2, who sees salaries written down |
| Configuration correctness | 25 | Checkpoints: minus 2 per Fix at first check. Both traps found alone: full marks |
| Data and reconciliation | 20 | 30 clean staff (5), 162 and 157 (3), October 2,242 explained (7), November totals (5) |
| Client communication and curveballs | 15 | Kinjal told early, five people told about PF, Kokila treated with care |
| Documentation and handover | 10 | Salary day checklist for Darshan, leave rules on one page |

## 10. What was checked, and what to verify
Checked on 25 Dec 2026, in the public source code and on a private test site (first Frappe HR 16.62, then 16.60 with the same result). October and all 31 November slips were made there: every total and every person in section 5 came out as written, to the rupee.
- Earnings are cut to payment days first, and formulas that use them see the cut amount. "Depends on Payment Days" is on by default for a new component. Leave types that come with the app count holidays inside a leave as leave: with them, Foram's leave is refused ("Insufficient leave balance").
- The site refuses the same holiday date twice, an allocation of 0, an employee without a birth date, and the status Left without a relieving date.
- Holiday lists are given through Holiday List Assignment.
- Professional tax in Gujarat: nil up to Rs 12,000 a month, Rs 200 above (Gujarat commercial tax department's rate sheet, and 2026-27 guides).
- PF limit Rs 25,000 a month from 17 September 2026, notification S.O. 5109(E): confirmed by a law firm's note and many payroll sites. The PF for October is on the new limit for the whole month. September is split at the 17th.
- ESI limit: still Rs 21,000 a month (S.O. 6339(E)). Since 21 November 2025 it looks at the "wages" of the Code on Social Security, not at the full pay (circular of ESIC, 11 December 2025). So more than the 23 people in H9 may come in. One more reason to ask Hemal in writing.
- "Wages" for PF: basic pay counts, House Rent Allowance does not. If the left-out parts are more than half of the pay, the extra is added back. Here they are at most 40%, so nothing is added back.
- India Payroll 16.3.1, tried on 26 Dec 2026 on these 31 slips: PF the same to the rupee, 39,737, and it splits the employer's part for Hemal (pension 25,507, PF 14,230). Professional tax 5,200 instead of 4,800: it takes 200 from the two people with exactly 12,000. Gujarat's schedule says nil up to 12,000, so the formula here is right. A fine example for "check the app too".

VERIFY with Hemal: whether "Other Allowance" counts as wages for PF and ESI (it is not on the Code's list of left-out parts), professional tax for a part month.
