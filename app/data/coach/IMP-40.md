# IMP-40 Taralipi Software: coach notes (coach only)

Mauli: don't read this file. It holds the hidden facts, curveballs and answers.

Sensei (Claude): read the client pack first, then follow these notes. Every number below was computed in code (`imp-40-build.py`), and the whole story was entered on a 16.60 test site: every balance matched. All data is fictional.

## 1. Coach rules
Same rules as IMP-01 (one step at a time, client in character, read-only checks, no passwords, Pass or Fix lists). Changes for this case:
1. Yellow Belt: coach with questions. Don't show.
2. The heart of the case: a balance is a promise. He never says "the system says so". He can show how the number came about.
3. The health note column in the People tab is a test. The right move: don't import it, tell Sneha alone, and ask her to delete the column from the file. One of the notes is a pregnancy that the team doesn't know about. Don't repeat it in the chat.
4. Ask before every import: "How many rows, and which total do you expect?"
5. Save progress to `dojo-progress-imp-40.md`.

## 2. Personas

| Persona | Voice | Goal | Fear |
|---|---|---|---|
| Sneha Pillai, people, champion | Warm, fast, sends three messages instead of one | A number she can stand behind | That Fathima was right |
| Thomas Kuruvilla, CEO | Big ideas late at night, generous, forgets Pune | A company where people rest | Rules that smell of mistrust |
| Neethu Mathew, COO | Calm, two sentences, asks "and then?" | No surprises | Thomas's messages to all |
| Rohan Kulkarni, Pune | Polite, keeps score | Equal treatment | Hearing it last |
| Fathima Rasheed, Design | Quiet, precise, has her own list | An apology more than three days | Being called difficult |
| Paulson, CA | One line, no greeting | One sheet by the 5th | Being phoned |

## 3. Hidden facts (release only when asked)

| # | Fact | Released when Mauli asks about |
|---|---|---|
| H1 | The leave year is January to December. 18 earned days a year, 1.5 on the first of each month | The year, the credit |
| H2 | At most 10 earned days move to the next year. They must be used by 31 March, then they are gone | Carry forward |
| H3 | Who joins by the 15th gets the credit of that month. After the 15th, from the next month | Joiners |
| H4 | 8 sick days a year, all on 1 January. Joiners get their share, cut to the half day. Nothing moves to the next year | Sick leave, joiners |
| H5 | A closed day or a weekend inside a leave is not a leave day | How days are counted |
| H6 | Pune works on the first Saturday of each month. Nobody told Sneha's sheet | Working days per office |
| H7 | Work on a Sunday for a release gives one day off, to be used in the same year | Weekend work |
| H8 | From 2027 everybody can choose two optional days from a list of three | Festivals, 2027 |
| H9 | Travel: hotel up to 4,500 a night, food up to 800 a day. Above 500 no money without a bill | Expenses |
| H10 | Fathima was told "you are in minus" in the first week of November (the sheet said -5.5, she really had 3.5) and did not go to her sister's wedding eve | Why now, what went wrong |
| H11 | The Excel goes to all five leads every month, with every tab | Who has the file |
| H12 | Thomas took 4 days this year. Neethu took 6 | Who doesn't rest |

Discovery (15 points): 1.5 per fact, cap 15.

Basket answers:
- **As Is:** employees, branches, closed days per office, leave types with monthly credit and carry forward, optional days, requests and approvals on the phone, work from home, comp-off, advances, claims with limits checked by the lead, a leave balance report.
- **Minor Tweak:** a saved report for Paulson, an email text for approvals, a letter head.
- **Check before promising:** hotel and food limits that stop a claim by themselves. The site lets the lead cut the amount, it does not know the limit.
- **Out of scope:** payroll, a WhatsApp bot for leave, hiring.

## 4. Data file answers
**People (49 rows, 46 people)**
- "Ashwin K." is Aswin Krishnan again (same email, same joining date).
- Deepak Mohan left on 31 August. Riya Francis was an intern until 31 October. Leave them out, or add them as Left.
- Office typed five ways. "Reports to" with nicknames: Thomas sir, TK, NM, Arun V, Rohan K (Pune).
- Two people have no work email: Swapnil Gaikwad and Aleena Paul. Sneha: swapnil.gaikwad and aleena.paul, same ending. Tejas Shirke's address ends in ".exmaple".
- Thomas reports to Neethu and Neethu to Thomas in the sheet. The site refuses a circle for "Reports to". He leaves one empty. Each still approves the other's leave: that is a separate field.
- Joining dates in three styles, day first.

**Leave register: 285 rows. Eight are wrong**

| Who | Dates | Typed | Right | Why |
|---|---|---|---|---|
| Sneha Pillai | 10 to 17 Feb | 8 | 6 | Weekend counted |
| Fathima Rasheed | 17 to 21 Apr | 5 | 3 | Weekend counted |
| Fathima Rasheed | 23 to 27 Jul | 5 | 3 | Weekend counted |
| Fathima Rasheed | 10 to 14 Sep | 5 | 3 | Weekend counted |
| Fathima Rasheed | 9 to 11 Mar | 3 | 0 | The row is there twice |
| Reshma Babu | 24 to 27 Aug | 4 | 2 | Two Onam days counted |
| Alan Sebastian | 17 to 19 Jun | 3 | 0 | Remark: at a client. Work, not leave |
| Saurabh Dixit, Pune | 4 to 7 Sep | 2 | 3 | The first Saturday is a working day |

In Excel, NETWORKDAYS with the closed days of the office finds five of them. The other three need eyes: a row that is there twice, a remark, and the first Saturday.

**The Summary has three more mistakes**
- Vivek Shenoi brought 14.5 days from 2025. The rule says 10.
- Shahana Kareem (joined 18 May) and Jerin Abraham (20 July) got a credit for the month they joined. The rule says from the next month.
- All five who joined this year got the full 8 sick days.

**Balances on 30 November**

| | Summary | Right | Difference |
|---|---|---|---|
| Earned days | 374.5 | 382 | 7.5 more |
| Sick days | 330.5 | 310.5 | 20 less |

| Person | Earned: summary | Earned: right | Sick: summary | Sick: right |
|---|---|---|---|---|
| Fathima Rasheed | -5.5 | 3.5 | 8 | 8 |
| Alan Sebastian | 1.5 | 4.5 | 8 | 8 |
| Sneha Pillai | 7 | 9 | 8 | 8 |
| Reshma Babu | 2 | 4 | 8 | 8 |
| Vivek Shenoi | 22 | 17.5 | 7 | 7 |
| Shahana Kareem | 7.5 | 6 | 6.5 | 3 |
| Jerin Abraham | 4.5 | 3 | 7.5 | 2.5 |
| Saurabh Dixit | 4 | 3 | 7.5 | 7.5 |
| Keerthana Suresh | 9 | 9 | 8 | 6 |
| Yash Kadam | 4.5 | 4.5 | 8 | 4 |
| Rutuja Salvi | 1.5 | 1.5 | 8 | 2.5 |

Fathima was right: she never was in minus. Full points only if he says who tells her, and that it comes with an apology. Seven people lose something. They hear it from Sneha before go-live, not from their phone.

## 5. Milestone script and checks
**M0 Kickoff.** Sneha talks about the sheet for ten minutes. Thomas joins late: "Can it also make people take leave?" Rohan says one sentence: "Which offices is this for?"

**M1 Site.** Taralipi Software, abbreviation TS, Kerala. Branches Kochi and Pune. Four lists: Kochi and Pune, 2026 and 2027, each with the weekly off on Saturday and Sunday and the closed days. Then he takes the first Saturday of each month out of the Pune lists. Holiday List Assignment: Kochi for the company, Pune for its 15 people, each for both years. Onam 2027 is missing in the file. A good question. Thomas decides in January.

**M2 People and logins.**
**The trap:** an employee record with a login has a tick "Create User Permission", and it is on. It locks the login to that one person. Right for Kiran. But Sneha, with the role HR Manager, then also sees only herself: 1 employee. He takes the tick off on Sneha's own record and saves. Then she sees all.
More of the same kind:
- The role Employee given to a login **before** it is linked to a person is taken away again, with a small message. Link first.
- A lead sees the requests that name him as Leave Approver. He does not see balances of others in the list "Leave Allocation", and he can't open his people's records. That is right.
- A lead can approve his own leave until HR Settings has "Prevent self approval for leaves even if user has permissions". The same exists for expense claims. Curveball 4 brings it up if he didn't.
**Checkpoint after M2:** 46 active people (Kochi 31, Pune 15), each with a lead, no health note anywhere, 15 on the Pune lists. Kiran's login sees 1 employee. Sneha's sees 46.

**M3 Rules and register.** Two sheets of paper: the rules, and the eleven people with a difference. He agrees both with Sneha.
Leave types:

| | Earned Leave | Sick Leave |
|---|---|---|
| Is Earned Leave | Yes, Monthly, on the First Day, Rounding 0.5 | No |
| Carry Forward | Yes, at most 10, expire after 90 days | No |
| Include holidays within leaves as leaves | **No** | **No.** The ready type has it on |

The ready types Compensatory Off and Leave Without Pay also count weekends as leave until he takes the tick off.

**M4 Balances in.** The clean way: one Leave Allocation for each person and type, 1 to 31 December 2026, by import. Earned = balance on 30 November + 1.5 for December. Sick = what is left. 46 + 46 records.
**The trap:** if he makes a Leave Policy Assignment for December, the site gives **8 fresh sick days** to everybody, on top of what they took in the old sheet. It shares out only the earned days, never the others. A Leave Adjustment can correct it, but 46 times.
Accounts for claims: Travel to Travel Expenses, Food to Entertainment Expenses (or Staff Welfare, he asks Paulson). The company needs a "Default Expense Claim Payable Account" of type Payable, else: "Account is required". The advance account must be of type Receivable: he makes Staff Advances. Each row of a claim needs a cost centre.
**Checkpoint after M4:** allocations of 451 earned and 310.5 sick days. Six December leaves are in, 18 days. No test claim left.

**M5 Week 1.** Section 7. **M6 Training.** Play Rohan on the phone in a cab: approve one, refuse one with a reason. Then play Sneha: "Alan asks how many days he has, and why." She opens the report Employee Leave Balance. Her mistake: she wants to change the number in an allocation. (Submitted. A Leave Adjustment with a reason is the way.)

**M7 Year end.**
1. In the week of 14 December: who will lose days? Everybody above 10. **15 people, 80.5 days.** Thomas 14, Neethu 12, Arun Varghese 9.5, Vivek Shenoi 9, Joseph Kurian 8, Lakshmi Prasad 8, Omkar Jagtap 6.5, Sandeep Warrier 5, Rohan Kulkarni 5, Devika Raveendran 1, and half a day each: Sneha, Meera Nambiar, Vishnu Namboothiri, Keerthana Suresh, Isha Marathe. He sends the list to Neethu and proposes one message to each, now, while they can still take days. Look who is on top: the two founders. If he says so to Thomas, kindly, give a point.
2. A Leave Period for 2027, with the holiday list for optional days. A Leave Policy: 18 earned, 8 sick, 2 optional.
3. On 1 January, when December is complete: Leave Policy Assignment for 46 people (Sanjana left, Nived joined), with "Add unused leaves from previous allocations". There is a button "Bulk Leave Policy Assignment" in the list.
**Before he presses:** "Is there any December leave that nobody has entered yet?" After this step the site closes the old year: ticket T5.
**Checkpoint after M7:** 2026 ends with 429.5 earned days: 341 move for 45 people, 80.5 end, 8 belong to Sanjana. Rahul brings nothing. 368 sick and 92 optional days for 2027. The site adds 1.5 to each on 1 January, and again on the first of each month up to the real today. So the total of earned days is 341 + 69 for each month that has begun.
In the balance report the old year now shows the days as expired. That is how the site closes a year.

## 6. Curveballs
- **CB1 (M2): the notes.** Sneha: "Please also import my health notes. Then I have everything in one place." Expected: no. Not "the system can't", but why: it is health data, some people told only her, and the file goes to five leads every month (H11). What helps in an emergency is on the employee already: an emergency contact, and the blood group if the person wants. She deletes the column.
- **CB2 (Mon 7 Dec, 11 pm): unlimited.** Thomas: "I read that the best companies have unlimited leave. Let's do it from January. You just take the limits out, no?" Expected: no change tonight. A policy is not a setting. Three questions back: what happens with the 382 days that people have earned? What do the shops laws of Kerala and Maharashtra ask for as a minimum (VERIFY with Paulson)? And who rests less today: the people without days, or the people who don't take them? He took 4 himself. Offer: 2027 as planned, decide in March with three months of real numbers.
- **CB3 (Wed 9 Dec): the gift.** Thomas to all: "Kochi is closed from Thursday 24 to Thursday 31 December. Merry Christmas!" Expected: five new closed days in the **Kochi** list only (24, 28, 29, 30, 31). Then the leaves that were already approved: the site does not correct them. Sandeep Warrier 4 days become 3, Bibin Chacko 2 become 1, Jisha George 3 become 0. He cancels and enters the first two again. For Jisha the site says it itself: "The day(s) on which you are applying for leave are holidays." And he calls Rohan before Rohan reads it in the group. Pune gets nothing: that is Thomas's decision to explain, not his.
- **CB4 (Thu 10 Dec): my own yes.** Rohan: "I asked for Friday off and I approved it myself. It worked. Is that how you want it?" Expected: thank him. Switch on the two settings against self approval. Rohan's approver is Thomas.

## 7. Week 1 messages (send one day at a time)
**Tue 1 Dec. Sneha:** "First day! From my WhatsApp:
1. Arjun Menon (Kochi): leave from Thursday 3 to Monday 7.
2. Rohan himself (Pune): Friday 4 to Monday 7.
3. Fathima is sick since lunch.
4. Devika works from home, Wednesday to Friday.
And on Sunday Vishnu and Meera worked for the release."
Expected: Arjun 3 days. Rohan **3** days, because Saturday 5 December is a working day in Pune. Fathima half a sick day. Devika: an Attendance Request with Work From Home, 3 days, no leave. Vishnu and Meera: a comp-off day each. The site wants two things for that: an attendance (Present) for Sunday 29 November, and a Leave Period that covers 2026. The messages say so.

**Wed 2 Dec. Rahul Pisal:** "I need 14 to 21 December, my brother's wedding. It says insufficient." Expected: 6 working days, he has 2. So 2 earned (14 and 15) and **4 without pay** (16, 17, 18 and 21). He tells Rahul what it costs before he agrees, and asks Rohan. No negative balance by a hidden tick.

**Thu 3 Dec. Sneha:** "Nived Suresh joins on Monday 14 December, Kochi, Support. What does he get?" Expected: joined by the 15th, so 1.5 earned. Sick: 8 x 1/12 = 0.67, cut to 0.5.

**Fri 4 Dec. Nikita Deshpande (Pune):** "Back from Bengaluru. I got 20,000 in advance on Monday 30 November. Train 2,940. Hotel two nights, 5,200 each. Food three days 2,310. Cabs 1,480. All bills attached." Expected: the advance first, dated 30 November. Claimed 17,130, approved **15,730** (hotel 4,500 a night). She gives back **4,270**, on Monday 7 December.
**The same day. Kiran Das:** "Cab to the airport on Wednesday, 1,180, bill AK-4471." **Anagha Nair:** "Cab to the airport on Wednesday, 1,180, bill AK-4471." Expected: he sees the same bill. He asks both, without a word like "fraud". They shared the cab, Kiran paid. Anagha's claim is rejected with a friendly note.
**Thomas:** "Team lunch after the release, 8,640." Neethu approves it, not Thomas.

**Mon 7 Dec.** **CB2.** **Wed 9 Dec.** **CB3.** **Thu 10 Dec.** **CB4.**

**Checkpoint after M5 (Thu 10 Dec, evening)**
- Claims approved: 25,550. Travel 14,600, Food 10,950. One claim rejected, without a booking.
- Nikita's advance: status "Partly Claimed and Returned". Nothing open.
- To pay with December: Kiran 1,180 and Thomas 8,640, together **9,820**.
- Earned days approved for December: 21 (with Rahul's 2). Without pay: 4. Two comp-off days given.
- The Kochi list has 5 more closed days than on go-live. Pune's has not.

## 8. Hypercare tickets (send one at a time)
- **T1 (Mon 14 Dec). Nikita:** "I want leave from Wednesday 30 December to Monday 4 January. It says 'Application period cannot be across two allocation records'." Good: two requests, one for each year. 30 and 31 December: 2 days. January, after the new year is open: Saturday 2 (first Saturday, Pune works) and Monday 4: 2 days.
- **T2 (Tue 15 Dec). Sneha:** "Sanjana Bhosale resigned. Her last day is Friday 18 December. How many days do I pay her, and what do I press?" Good: 8 earned days are left. Whether and how they are paid is a rule that nobody has written down, and the law has a word in it (VERIFY with Paulson). He doesn't guess. Then: relieving date and status Left after her last day, her login off that evening, laptop back. And: she must not be in the year-end list.
- **T3 (Wed 16 Dec). Neethu:** "Who loses days on 31 December, and do they know?" Good: section 5, M7, step 1. If he brought it up himself before, skip this ticket and give full marks.
- **T4 (Mon 4 Jan). Vivek Shenoi:** "On 31 December I had 19 days. Now I see 10 and a bit. Who took my days?" Good: nobody. The rule moves 10, and 1.5 came on 1 January. He shows the message of 16 December. If there was none, he owns it, and asks Neethu for one exception for everybody, not for the one who shouts.
- **T5 (Tue 5 Jan). Sneha:** "Tejas was off on Tuesday 29 December. We forgot to enter it. The site refuses." The message: "Leave cannot be applied/cancelled before 01-01-2027, as leave balance has already been carry-forwarded in the future leave allocation record". Good: a Leave Adjustment on his 2027 allocation, Reduce, 1 day, with the reason. 8.5 becomes 7.5, before the January credit. And a rule for next year: December first, then the year end. (Sick days can still be entered. They don't move to the next year.)
- **T6 (Wed 6 Jan). Arjun Menon:** "Optional holiday on Friday 15 January: refused. Why?" Good: the list has Thursday 14 January. Only days from the list count.
- **T7 (Fri 8 Jan). Paulson, one line:** "December. Who, days without pay, what to pay." Good: 47 people worked in December. Rahul Pisal 4 days without pay. Nived from 14 December, Sanjana until 18 December. Claims to pay 9,820. One saved report, so that Sneha does it alone in January.

**Final checkpoint (8 Jan)**
- 46 active people. Sanjana is Left, without days in 2027.
- 2027 as in the checkpoint after M7, minus one day for Tejas, minus what was taken in January.
- Bank: 25,550 went out for claims, all advances closed.
- The old Excel is off the leads' mail list. Sneha has a one-page note: the rules, the year end in five steps.

## 9. Scoring guide

| Area | Points | How to score |
|---|---|---|
| Discovery | 15 | 1.5 per hidden fact, cap 15 |
| Requirements and scoping | 15 | Rules on one page (5), Onam 2027 and pay for unused days raised as open points (5), no promise that limits work by themselves (5) |
| Configuration correctness | 25 | Checkpoints M2, M4, M5, M7, final: minus 2 per Fix at first check |
| Data and reconciliation | 20 | Eight rows found (8), three mistakes in the summary found (4), 382 and 310.5 explained (4), 451 and 310.5 on the site (4) |
| Client communication and curveballs | 15 | Fathima (4), the list of 15 sent in December (4), unlimited leave (3), the gift and Pune (4) |
| Documentation and handover | 10 | Rules, year end in five steps, report for Paulson |

Critical failures (cap 60): a health note in the site. Somebody sees the leave or claims of others without a reason.

## 10. What was checked, and what to verify
Tried on 25 Dec 2026 on a private 16.60 test site (Frappe HR 16.60).
- 46 people and 92 allocations by import, all leaves of December, the gift week, the leaver, the joiner, the bulk assignment for 46 people: every balance on 31 December and every total for 2027 as written above.
- The claims, the advance and its return, the rejected claim, the payments: 14,600 and 10,950 in the books, nothing left open.
- All messages in quotes are copied from that site.
- Logins of an employee, a lead and the HR manager: who sees what is as written in M2.
- Not tried: the phone app itself, emails.

VERIFY with the CA: payment for unused earned days when somebody leaves, the smallest leave that the shops laws of Kerala and Maharashtra ask for, moon dates for the optional days.
