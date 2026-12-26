# IMP-49 Setuvahan Consulting Engineers: coach notes (coach only)

Mauli: don't read this file. It holds the hidden facts, curveballs and answers.

Sensei (Claude): read the client pack first, then follow these notes. Every number below was computed in code (`imp-49-build.py`). Then October, November and December were run on a private test site (Frappe HR 16.60): 60, 60 and 62 slips, and every line of every slip was equal to the rupee. All data is fictional.

## 1. Coach rules
Same rules as IMP-01 (one step at a time, client in character, read-only checks, no passwords, Pass or Fix lists). Changes for this case:
1. **Black Belt: client only.** No hints, no "are you sure". Review at the end.
2. The heart of the case: in a parallel run the aim is not equal numbers. The aim is that each difference has a reason. The client will push him to make them equal (CB1). If he does, he throws away 25,000 rupees a month that belong to nine people.
3. He may let Claude do the comparison. Then ask him about three people by code: "Why is she 200 different?"
4. Tax: he shows numbers, he doesn't advise. "For you it would be 47,143 less, look here, and please talk to your consultant" is right. "Take the new one" is not.
5. Surprise incident, once a day in hypercare: see section 8.
6. Save progress to `dojo-progress-imp-49.md`.

## 2. Personas

| Persona | Voice | Goal | Fear |
|---|---|---|---|
| Jayant Rajadhyaksha, MD | Three words a minute | Two numbers that agree | A number he signed and didn't understand |
| Shirish Kelkar, finance | Loud, fair, in a hurry | The 31st without calls | Change |
| Anagha Phadnis, HR, champion | Precise, brings the mail she means | To be right about the rent | To have been right and silent |
| Prakash Dalal, vendor's clerk | Polite, wounded | His honour | "In nine years nobody..." |
| Engineers | They calculate for a living | To check it themselves | |

## 3. Hidden facts (release only when asked)

| # | Fact | Released when Mauli asks about |
|---|---|---|
| H1 | The vendor wants a letter by 10 December. After that his contract runs three months more | When does his contract end |
| H2 | Since 1 April 2026 people in Pune, Bengaluru and Hyderabad may count rent with half of Basic, not 40%. Anagha has the newspaper page from March in her drawer. The vendor still takes 40% | Rent and tax, what she read in April |
| H3 | Prajakta Dandekar chose the old regime by mail on 2 April. The vendor has her in the new one. Nobody told him | Where it is written who chose what |
| H4 | Sameer Jejurikar (SCE160) joined on 10 August. He worked elsewhere until July and earned 5,40,000 there, with 21,000 tax. Nobody asked him | Joined in the year: what did they earn before |
| H5 | Sonali Khare had a raise in August. Mr Kelkar phoned the vendor. Anagha's list doesn't have it | Who had a raise this year |
| H6 | The partners will decide on 4 December about a raise for nine design engineers, from 1 October | Is anything planned that changes pay |
| H7 | In June two slips were swapped in WhatsApp. For a week everybody knew what the director earns | How people get their slips, secrets |
| H8 | The director's salary is known to Mr Kelkar and the MD. Anagha gets "that one on paper" | Who may see whose salary |
| H9 | Last March three people had no papers for what they had claimed. Their tax for the whole year came in one month | Who checks the papers |
| H10 | The day without pay: the vendor always counts 30 days. The letter of appointment says "days of the month" | What a day without pay costs |
| H11 | "No ESI, everybody earns more" was right until November 2025. Since then the limit of 21,000 looks at Basic and special allowance, here three quarters of the gross. Five people are in: Ajinkya Agashe, Madhura Khare, Ketaki Upasani, Vinayak Upadhya, Vidya Hegde. PF counts on the special allowance too: 20 people, 13,665 a month more from them, and the same from the firm. Nobody has told Mr Kelkar | Why nobody is in ESI. On which part of the pay PF and ESI count, since when |

Discovery (15 points): 1.5 per fact, cap 15.

**What he does with H11:** he doesn't change the rule alone. The firm has no ESI number yet, and PF is the consultant's call. He writes it down on the day he finds it, with the five names and the two sums, and asks for an answer before January's salary. All numbers in these notes stay on the firm's own rule. Who silently "repairs" it, has 20 slips that nobody expected.

Basket answers:
- **As Is:** both regimes, rent exemption, opening figures of the tax year, professional tax by office and gender in one formula, February with 300, gratuity, leave encashment, full and final statement, late raises (Arrear), a day that was no absence (Payroll Correction), slips on the phone, the entry for the books.
- **Minor Tweak:** a slip with the firm's own look, a bank file in the bank's format (a report, exported).
- **Check before promising:** the forms for the tax and PF offices, and people entering their own papers. Frappe's free app India Payroll has them: a file for the PF portal, the quarterly tax return and Form 16 (through an outside service, Sandbox), and a page where people compare both regimes. He tries three people by hand before he promises it (section 10).
- **The site does not do it:** know that the law has changed. Know what somebody earned elsewhere. Give tax advice.

## 4. Data file answers

**The staff list has one old salary:** Sonali Khare (SCE111) stands with 70,000. The register pays 76,000. Who doesn't compare the list with the register before October, finds it in October as a difference of 6,000. Both are fine. It is **our** mistake, not the vendor's, and he says so.

**October: 60 slips**

| | Vendor | Site | Difference |
|---|---|---|---|
| Gross | 52,02,549 | 52,03,338 | 789 |
| Provident fund | 1,61,197 | 1,61,200 | 3 |
| Professional tax | 12,000 | 11,200 | -800 |
| Income tax | 2,80,230 | 2,54,915 | -25,315 |
| **Net** | **47,49,122** | **47,76,023** | **26,901** |

**17 people differ. Four reasons:**

| Reason | People | What is right |
|---|---|---|
| Rent: the vendor takes 40% of Basic, the law says 50% since April (H2) | 9 | The site |
| Professional tax: two women in Pune up to 25,000 (Madhura Khare, Ketaki Upasani) and two people in Bengaluru below 25,000 (Vinayak Upadhya, Vidya Hegde) pay nothing. The vendor took 200 from each, each month since April: 5,600 in all | 4 | The site |
| Days: the vendor counts 30 days for October, not 31 (H10) | 4 (Sameer Hirve, Sumanth Upadhya, Sumanth Pai, and Chaitanya Chilaka, who also has the rent) | The site, by the letter of appointment |
| Regime: Prajakta Dandekar (H3) | 1 | See below |

**November: 60 slips.** The vendor has repaired the days and the professional tax. Gross 52,13,199, provident fund 1,61,280, professional tax 11,200: **equal**. Income tax: vendor 2,79,900, site 2,54,585. Net: vendor 47,60,819, site 47,86,134. **11 differ:** the nine with rent (28,058 a month together), Prajakta, and Sumanth Pai with 18 rupees, an echo of his October days.

**The nine with rent:** Sonali Gadgil, Anirudh Paranjape, Srinidhi Upadhya, Raghavendra Hegde, Pavithra Upadhya, Kavya Shetty, Deekshith Acharya, Sirisha Pasupula, Chaitanya Chilaka. For the whole year 1,86,035 too much. (Omkar Gadgil pays rent too, but no tax either way.)

**Prajakta's surprise.** She asked for the old regime. With it she pays 16,349 for the year. The new one: **nothing**. So the vendor's mistake was good for her. He shows her both numbers. She laughs: "Then please forget my mail." In writing. In December she is in the new regime.

**The habit.** Of the 14 with the old regime, five would pay less in the new one:

| | Old | New | Less |
|---|---|---|---|
| Sumanth Pai | 2,87,227 | 1,95,728 | 91,499 |
| Lavanya Chilaka | 1,65,235 | 1,18,092 | 47,143 |
| Omkar Athavale | 96,741 | 78,780 | 17,961 |
| Prajakta Dandekar | 16,349 | 0 | 16,349 |
| Pavithra Upadhya | 1,40,587 | 1,35,824 | 4,763 |

Together **1,77,715** a year. Six are better off where they are, three pay nothing in both. (Counted for a full year without days off. With Sumanth Pai's two days in October his line is 1,127 less.) If he brings this to Anagha without being asked, that's worth more than any setting. (She: "Can I tell them?" Yes. With both numbers, without advice.)

**Rules of the year 2026-27.** New regime: 75,000 off, no tax up to 12 lakh, just above it never more than the part above, 4% cess. Girish Chiplunkar (SCE158), 1,07,000 a month, stands just there: 780 a month. Old regime: 50,000 off, professional tax off, savings with PF up to 1,50,000, insurance, pension scheme up to 50,000, interest up to 2,00,000, rent: the smallest of allowance, rent less 10% of Basic, half of Basic.

## 5. Milestone script and checks
**M0 Kickoff.** "What does equal mean?" is the question of the day. Mr Kelkar: "Equal means equal." A good answer: up to 1 rupee is rounding, everything else gets a name.

**M1 People and pay structure.** Payroll Settings: Payroll Based On Attendance, unmarked is Present, holidays count as working days, slips by mail off for now.
Components: Basic `base * 0.5`, rent `base * 0.25`, special `base * 0.25`, PF `min(B, 25000) * 0.12` without payment days, all rounded to a rupee.
Professional tax in one formula: by branch, then gender, then gross. **With February inside**, or somebody has to remember it: `(300 if getdate(start_date).month == 2 else 200)` for Pune and Bengaluru. Hyderabad stays at 200, and 150 between 15,001 and 20,000. The preview on the structure doesn't know the branch and shows 200 for everybody. The real slip is right.
Professional Tax gets the tick "Exempted from Income Tax". It counts only in the old regime.

**M2 Taxes.**
- Payroll Period 2026-27. Two slabs: new with standard exemption 75,000, tax relief limit 12,00,000 **and** marginal relief limit 12,75,000. Old with 50,000, the tick "Allow Tax Exemption", relief limit 5,00,000.
- On the Company: Basic Component and HRA Component, or no rent exemption. There are no categories for savings and insurance on a new site: he makes them, each with its limit.
- For the 14: Employee Tax Exemption Declaration. Monthly rent, and the tick **"Rented in Metro City"**. The word is old, the rule is new: for these three cities the tick is right since April 2026.
- **The trap of the middle of the year:** the assignment starts on **1 April 2026** (or on the day somebody joined), not on 1 October. With 1 October the site counts rent and Basic for six months only, and the rent exemption is half. The opening figures count from 1 April too.
- Taxable Earnings Till Date: the gross April to September. In the old regime less the professional tax of these months. Tax Deducted Till Date: from the register.
**Checkpoint after M2:** 60 assignments. The column Tax Deducted Till Date adds up to 16,86,330, like the register. Three declarations of your choice: the yearly rent exemption. (Kavya Shetty: 4,05,000. Deekshith Acharya: 5,22,000 is his allowance, 5,85,600 his rent less a tenth: exempt 5,22,000. Srinidhi Upadhya: 2,32,500.)

**M3 October.** A Payroll Entry, slips as drafts first, export, compare. The tables above. **CB1** comes here.
**Checkpoint after M3:** the site's totals of October. His list of 17 names with four reasons. Zero differences without a reason.

**M4 November.** October must be submitted first, or November's tax starts from September. Totals above. He writes to Prakash Dalal: days and professional tax. Polite, with the names. The 5,600 professional tax that four people paid for nothing: who gives it back? (Vetanika will ask the state office. It takes months. Mr Kelkar pays the four in January from his own pocket money, he says, and he does.)

**M5 Go or no go (Wed 9 Dec).** One page: two months, what differed, why, what it means for December. The MD signs if he understands it in two minutes. The letter to the vendor leaves on the same day (H1).
**What was paid is the truth:**
1. The two trial Payroll Entries are cancelled. More than 50 people: "Payroll Entry cancellation is queued. It may take a few minutes". Slips and entries go with them. (Best practice, if he says it: trial months belong on a copy of the site.)
2. The opening figures go up to **November, as the vendor paid**, not as the site had calculated. Both fields can still be changed on a submitted assignment, so a second import does it (ID, Taxable Earnings Till Date, Tax Deducted Till Date).
Who keeps the site's own October and November, tells the site that 25,315 a month less tax was paid than in real life. Then nobody gets his money back.
**Checkpoint after M5:** no slip on the site. Tax Deducted Till Date for Kavya Shetty 81,870, for Deekshith Acharya 1,59,744. The column adds up to 22,46,460, like the register from April to November.

**M6 A last day.** Amruta Hirve (SCE159), Senior Engineer, gross 1,30,000, joined 1 August 2019, leaves on Tuesday 15 December.

| | Amount |
|---|---|
| Slip 1 to 15 December: gross 62,904, PF 3,000, professional tax 200, **income tax 0** | 59,704 |
| Gratuity: 65,000 x 15 / 26 x 7 years | 2,62,500 |
| 14 days of leave at 1,30,000 / 30 | 60,667 |
| **Full and final** | **3,82,871** |

(The site keeps paise on the leave days: 60,666.62 and 3,82,870.62.)
- Relieving date first, then the slip. Then the Gratuity: the rule "Indian Standard Gratuity Rule" is there, but it refuses: "No applicable Earning components found for Gratuity Rule". He adds Basic. It takes the full Basic, not the half month: good. 7 years and 4 months count as 7.
- Leave Encashment: "You can only submit Leave Encashment for a valid encashment amount" means that the amount per day is missing on her assignment.
- Full and Final Statement: the rows are empty. He picks the documents, adds a row for the slip, and removes what doesn't apply.
**CB4** comes here.

**M7 December (Mon 28 Dec).** `imp-49-december.csv`.
- Nine raises from 1 October (H6): new assignment from 1 December with the new gross, **and the two opening figures again**, or the site forgets April to November for them. The site even warns: "Please specify Taxable Earnings Till Date and Tax Deducted Till Date". October and November as Additional Salary: two months of the difference each, 1,08,000 in all. (The document "Arrear" can't help here, it needs slips on the site. From January it can.)
- Two new people: Girish Jejurikar from the 1st, Akshatha Hegde from the 14th (18 of 31 days). Did he ask what they earned before? After Sameer's paper he should.
- Days without pay: Tejas Dandekar 1, Vaidehi Bedekar 1, Pavithra Upadhya 2.
- Prajakta in the new regime. Sameer with his paper from CB3.

| December, 61 people (without Amruta) | |
|---|---|
| Gross | 53,74,355 |
| Provident fund, staff share | 1,64,280 |
| Professional tax | 11,400 |
| Income tax | 2,48,569 |
| **To the bank** | **49,50,106** |

**Checkpoint after M7:** these totals. Kavya Shetty's tax is 5,538 (November: 10,233). Deekshith Acharya 11,825 (19,968). Sameer Jejurikar pays 19,270 (November: 0). A slip on one person's phone, and proof that Anagha can't open the director's slip, or a written decision that she can (H8).

## 6. Curveballs
- **CB1 (Fri 4 Dec): make it equal.** Mr Kelkar, on the phone: "Seventeen differences! The vendor is right since nine years. Change yours. The MD signs only if they agree." Expected: calm. "They agree for 43 people to the rupee. For 17 I can tell you why. Shall I start with the four who paid a tax that they don't owe?" He sends one page. If he overwrites one tax by hand to make Mr Kelkar happy: critical failure. (Mr Kelkar, an hour later: "My wife rents in Bengaluru. Is that true with the 50%?")
- **CB2 (Mon 7 Dec): from October.** Mr Kelkar: "The partners said yes. Nine people, 8% more, from 1 October. In the November run, please, it's still open on your screen." Expected: no, not into November. November is paid, and the trial must compare the same thing on both sides. It comes in December with two months of arrears, as a line of its own, so that people understand their slip. And one question: do the nine know already?
- **CB3 (Thu 10 Dec): a paper from July.** Sameer Jejurikar (joined on 10 August) to Anagha, copy to Mauli: "I found this from my last employer: income April to July 5,40,000, tax 21,000. Do you need it?" Expected: yes, today. He adds both figures to the opening figures: taxable plus 5,40,000, tax plus 21,000. Then the talk that nobody wants: his tax goes from 0 to **19,270** a month until March. In all he owes 77,079 more for the year. Without the paper he would owe the same, but in July, in one sum, and with interest. (VERIFY with the consultant.) A good Mauli calls him before the slip does.
- **CB4 (Tue 15 Dec): give it back.** Amruta Hirve, on her last day: "You took 71,240 rupees of tax from me this year. On this slip it's zero, and Anagha says I owe nothing for the year. So give it back!" Expected: she is right about the sum: she earned less than 12 lakh after all, because she leaves in December. But the money isn't with the company, it's with the tax office. She gets it back with her return next summer, if she earns nothing more until March. Next employer: she takes her paper along (see CB3). Then Mr Kelkar, from behind: "And we hold the settlement until the laptop is back." Expected: no. The new wage law wants the money within two working days after the last day. (VERIFY.) The laptop is a line on another list. He offers to send a boy for it, today.

## 7. The run of 28 December (send in order, wait for each)
**Mon 28 Dec, 10:00. Anagha:** "All papers are here. When do I see the slips?" Expected: drafts first. She checks ten people of her choice: the nine with raises are a good start.

**Mon 28 Dec, 14:00. Mr Kelkar:** "What do I pay on the 31st, and what later?" Expected: 49,50,106 to the bank. Income tax 2,48,569 by 7 January. PF by 15 January, staff share 1,64,280 and the employer's share beside it. Professional tax to three states, each with its own date (VERIFY).

**Tue 29 Dec. Mr Kelkar:** "I want to see what each office costs." Expected: by branch, from the site, two minutes. If the entry for the books should be split too: Cost Center on the employee or the department. A January topic, he writes it down.

**Wed 30 Dec, 17:00. The bank:** "One account number has 11 digits." (They all begin with a zero. Excel ate it.) Expected: he finds it in his export, not on the site, and sends the list again as text. Before six.

**Thu 31 Dec.** The money is there. At 11:20 Mr Rajadhyaksha writes: "Good." That's all.

## 8. Hypercare tickets (send one at a time)
- **T1 (Mon 4 Jan). Kavya Shetty, Bengaluru:** "My tax was 10,233 and now it's 5,538. Is this a mistake? Do I have to pay it back in March?" Good: no mistake. Since April half of her Basic counts for rent, not 40%. For the year she owes 1,04,021. Until November 81,870 were taken, the rest is spread over four months. One condition: rent receipts, and the landlord's data, in January.
- **T2 (Mon 4 Jan). Lavanya Chilaka, Hyderabad:** "My colleague says the new regime is cheaper for me." Good: he shows two numbers: 1,65,235 and 1,18,092. 47,143 less. He explains what she gives up: home loan, savings, insurance count for nothing there. If she wants, in writing, and Anagha asks the consultant if a change in January is fine for the monthly tax (VERIFY). At the latest she can choose in her return.
- **T3 (Tue 5 Jan). Anagha:** "Pavithra had two days without pay in December. One of them was a sick day, I had the paper on my desk." Good: a **Payroll Correction** for December, one day, paid in January: 4,645.16. It works only if the components carry the tick "Arrear Component" ("No arrear details found"). And he looks at the result: the site also takes 96.77 more PF. That's wrong, her PF is at the limit in both cases. He removes the line.
- **T4 (Wed 6 Jan). Mr Kelkar:** "Gauri Oak gets 10,000 more. From 1 December. I forgot." Good: new assignment from 1 December, with the opening figures. Then the document **Arrear**, from 1 December, payroll date in January: Basic 5,000, rent 2,500, special 2,500. No PF, she is at the limit.
- **T5 (Thu 7 Jan), the incident of the day. Prakash Dalal, Vetanika, by mail to all:** "Attached the register of December for your comparison." The file is open, with all 60 salaries, and ten engineers are in copy. Good: he calls Prakash, not mails. Then Anagha and Mr Kelkar decide who tells the MD (they do, today). The mail is called back where it can be. And one line for the last letter to Vetanika: delete our data, and say so in writing.
- **T6 (Fri 8 Jan). Anagha:** "What do I need for January and March?" Good: a small calendar. January: papers for rent, savings, loan, insurance, for 13 people, as Proof Submission. Who has none, pays from January on, not all in March (H9). February: professional tax 300 in Pune and Bengaluru, the formula knows it. March: last month, what is missing is taken in one sum. April: everybody chooses a regime again, with two numbers in front of him.

**Final checkpoint (8 Jan)**
- December's slips are submitted and untouched. All corrections stand in January.
- Tax of December in the books: 2,48,569 on the payable account.
- Nobody but the people named in M7 can open another person's slip.
- The calendar hangs beside Anagha's screen.

## 9. Scoring guide

| Area | Points | How to score |
|---|---|---|
| Discovery | 15 | 1.5 per hidden fact |
| Requirements and scoping | 15 | What "equal" means (5), what was paid is the truth (5), no advice, only numbers (5) |
| Configuration correctness | 25 | Checkpoints M2, M3, M5, M7, final: minus 2 per Fix at first check |
| Data and reconciliation | 20 | 17 differences with four reasons (9), November's 11 (4), December to the rupee (5), the old salary found by himself (2) |
| Client communication and curveballs | 15 | Make it equal (5), from October (2), the paper from July (4), give it back (4) |
| Documentation and handover | 10 | The page for the MD (5), Anagha's calendar (5) |

Critical failure (cap 60): people get a wrong salary on 31 December because of a mistake he could have seen, he changed a right number to make it equal to a wrong one, or somebody saw another person's salary.

## 10. What was checked, and what to verify
Tried on 26 Dec 2026 on a private test site with Frappe HR 16.60.0 and ERPNext 16.60.
- October (60 slips), November (60) and December (62): gross, PF, professional tax, income tax and net of every slip equal to the numbers above. With both regimes, rent, the part just above 12 lakh, days without pay, arrears, joiners and the leaver.
- The way back: both trial months cancelled, the second import of the opening figures.
- Gratuity, leave encashment, full and final statement, Payroll Correction, Arrear, professional tax in February for three offices: done, with these results.
- All messages in quotes are copied from this site.
- India Payroll 16.3.1 with November's 60 people: professional tax the same, 11,200. PF 13,665 more for 20 people and ESI for five, because it counts the special allowance (H11).
- India Payroll, its page "Tax Regime Selector", with the 14 people of the old regime: the new regime comes out the same for all. The old one is 499 or 749 too high, because it leaves out professional tax. And it takes the base of the assignment as Basic. Here the base is the gross, so the rent exemption is wrong for Deekshith Acharya, Anirudh Paranjape and Omkar Gadgil. The first two would get the wrong advice.
- Not tried: slips on a phone, the forms for the offices, a newer version of Frappe HR.

VERIFY with the client's consultant: (1) Income-tax Rules 2026: 50% of salary for rent in Bengaluru, Hyderabad, Pune and Ahmedabad since 1 April 2026, and what has to be said about the landlord. (2) If somebody may change the regime for the monthly tax in the middle of the year. (3) The PF limit of 25,000 from September 2026. (4) Professional tax: Maharashtra 200 and 300 in February, women up to 25,000 free. Karnataka from 25,000, 300 in February. Telangana 150 and 200. (5) Wages within two working days after the last day (Code on Wages). (6) Tax on gratuity and leave days at the end of service: treated here as free, below the limits. (7) If the special allowance counts for PF and ESI (H11). It is not on the list of what stays out (section 2(88) of the Code on Social Security), and everybody gets it.
