# IMP-16 Prabal Security Services: coach notes (coach only)

Mauli: don't read this file. It holds the hidden facts, curveballs and answers.

Sensei (Claude): read the client pack first, then follow these notes. Every number below was computed in code (`imp-16-build.py`), and the whole story was entered on a 16.60 test site: the books matched. All data is fictional.

## 1. Coach rules
Same rules as IMP-01 (one step at a time, client in character, read-only checks, no passwords, Pass or Fix lists). Changes for this case:
1. **Green Belt: hints only.** When he asks, give a question first, then a hint, never the answer. Write down each hint: more than 5 in a milestone costs 2 points under Configuration.
2. The heart: payroll is trust. He never submits before he has said the total he expects.
3. Three people on the list do not exist. If he imports them without a question, say nothing until M3 is checked. Then, as Ramesh: "The bank says three salaries go to one account. Is that normal?"
4. He accuses nobody. He reports a fact to the right person, alone.
5. He should not open the November file before 1 December. If he does, the story goes on.
6. Trust his screen over these notes. Section 10 says what was tried and what was not.
7. Save progress to `dojo-progress-imp-16.md` at the end of each sitting.

## 2. Personas

| Persona | Voice | Goal | Fear |
|---|---|---|---|
| Col. Hemant Rajwade | Short sentences, times in 24 hours, kind underneath | Every guard paid right on the 7th | A guard cheated by his own company |
| Sneha Ghatage, HR | Quick, honest, tired | To be able to answer "why?" | Another year of six nights a month |
| Ramesh Iyengar, finance | Polite, dry, asks for totals first | Five totals that match | A penalty letter |
| Basavaraj Hiremath, Belagavi | Slow Hindi, friendly, stubborn | Same respect as Pune | Being "the branch" |
| Sunil Tapkire, Pune | Too friendly, changes the subject | Not to be asked about Wagholi | The question of the bank account |

## 3. Hidden facts (release only when asked)

| # | Fact | Released when Mauli asks about |
|---|---|---|
| H1 | November is 30 days, October 31. The weekly off is paid. One absent day costs one day of gross | How a month is counted |
| H2 | An extra duty pays one day of gross: rate / 30, in every month | Double duty |
| H3 | The site at Tarkesha Warehouse, Wagholi closed in July. Three guards "work" there since 1 August: P0309 Jitendra Dabhade, P0310 Akash Babar, P0311 Somnath Bansode. One bank account for all three, no UAN, no ESI number | The remark "new site", missing numbers, same bank account |
| H4 | N031 "I. Ubale" is Iqbal Ubale (P0149). He stands in the mall by day and at the IT park by night. Night duties were paid in cash till October | The code that looks different, cash payments |
| H5 | Women in Maharashtra pay no professional tax up to 25,000 a month. The Excel takes 200 from all | Professional tax in Pune |
| H6 | Karnataka: no professional tax below 25,000. The Excel takes 200 from all | Professional tax in Belagavi |
| H7 | The consultant sent a note in September: "PF limit is 25,000 now." It is in Sneha's mail, unread | The PF limit |
| H8 | The Excel takes ESI on the whole pay, for pay up to 21,000, and cuts the paise. The consultant wrote in December 2025: "ESI now counts on Basic and DA only. The limit of 21,000 too. Round up to the next rupee." That mail is unread too | How ESI is counted, since when |
| H9 | Shrikant Bhagwat, the General Manager, asked for "only 8,000 a month" tax. The rest was left for March | Income tax so far |
| H10 | Guards join on any day. Papers come two weeks later. Till then nobody has a UAN or ESI number for them | New joiners |
| H11 | The Excel with all bank accounts goes round on WhatsApp to nine field people | Who has the file |
| H12 | Sales said: "Attendance by photo on WhatsApp, no problem." The Colonel counts on it | What sales promised |

Discovery (15 points): 1.5 per fact, cap 15.

Basket answers:
- **As Is:** branches, salary structure with formulas, attendance by exception, extra pay through Additional Salary (import), professional tax by state and gender in one formula, income tax slab, opening tax figures, payroll run for hundreds, slips in the employee's own login, bank list from a report.
- **Minor Tweak:** a slip in Marathi and Kannada, a PF and ESI list in the layout of the consultant.
- **India Payroll** (Frappe's free app for Indian payroll): yes from January is a good answer here. PF, ESI and professional tax for both states without a formula, a register for each, the text file for the PF portal. With two conditions: the paise of ESI are settled first, and the first month runs beside his own rules. The numbers stand in section 10. The trap: his own component "ESI" stays in the structure beside the app's "Employee State Insurance", and everybody pays twice. Own lines out first.
- **Later, with a clear word:** check-in with the phone and location (the HR app has it, every guard needs a phone and a login). WhatsApp photos as attendance: no.

## 4. Data file answers
**Staff list: 453 rows. Real people on 31 October: 447**

| What | Rows |
|---|---|
| Codes in the main list | 450 |
| Guards who don't exist (H3) | - 3 |
| Iqbal Ubale a second time (N031) | not one of the 450 |
| Two people with "LEFT" in the remark (P0098, P0099) | not one of the 450 |

- Branch is typed six ways (Belgaum, BGM, PUNE, Pune HO …). M/F sometimes "Male". Names sometimes in capitals. Dates in two styles, day first.
- Seven people have no birth date. The site needs one. Sneha has them: P0160 Iqbal Shelar 13 Feb 1974; P0181 Jitendra Pansare 10 Jul 1983; P0329 Pandurang Shelar 16 Jun 2003; P0353 Nanda Pansare 11 Apr 1987; P0377 Alka Khutwad 09 May 1971; P0484 Ravindra Angadi 11 Jul 1977; P0516 Vikas Naik 27 Oct 1971.
- **ESI number:** empty for 52 people of the main list. Three don't exist (H3), five earn too much, and 44 should be in ESI since November 2025 (H8): the consultant registers them.
- Bank account, UAN and ESI number are text. In Excel they lose the zero in front. He checks this after the import.

**October: register against trial** (450 codes, as paid)

| | Register | Trial | Difference |
|---|---|---|---|
| Gross | 82,88,000 | 82,88,000 | 0 |
| PF | 7,06,176 | 7,28,010 | 21,834 more |
| ESI | 51,365 | 44,761 | 6,604 less |
| Professional tax | 90,000 | 57,000 | 33,000 less |
| Income tax | 13,980 | 18,024 | 4,044 more |
| Net | 74,26,479 | 74,40,205 | 13,726 more |

Why:
1. **PF:** 58 people earn more than 15,000 basic. 1 general manager in Pune 1,200 each; 1 finance head in Pune 1,200 each; 1 hr manager in Pune 1,200 each; 1 field officer in Pune 1,080 each; 1 field officer in Belagavi 900 each; 3 office assistants in Pune 576 each; 24 supervisors in Pune 252 each; 12 armed guards in Pune 414 each; 9 supervisors in Belagavi 90 each; 5 armed guards in Belagavi 540 each.
2. **ESI:** it counts on Basic and DA now. 401 people pay less, 12,550 in all: guards in Pune 98 instead of 130, guards in Belagavi 92 instead of 121, supervisors in Belagavi 119 instead of 157. And 44 people come in, 5,946 in all: 24 supervisors in Pune 129 each, 12 armed guards in Pune 139, 5 armed guards in Belagavi 147, 3 office assistants 149.
3. **Professional tax:** 44 lady guards in Pune and 121 people in Belagavi, 200 each.
4. **Income tax:** only Shrikant Bhagwat (section 5, M5). With the opening figures from M5. If he runs the trial before M5, tax is different: fine, he says why.

Without the three (H3), gross is 52,200 lower. If he took them out before the trial, his totals are lower by three guards: accept it, he must say so.
Taking back the wrong professional tax of April to October is a matter for the consultant. He gives the list: 44 + 121 people.

## 5. Milestone script and checks
**M0 Kickoff.** The Colonel speaks first, two minutes, then says "Questions." If Mauli asks what a guard does when his salary is wrong, the Colonel tells of a guard who walked 11 km to the office for 200 rupees.

**M1 Site.** Prabal Security Services, abbreviation PSS, Maharashtra, Pune 411038. Branches Pune and Belagavi. Payroll Settings: based on **Attendance**, unmarked attendance counts as **Present**, holidays inside working days. So he only enters absences. One holiday list for the company, no weekly off in it (the weekly off is paid and differs by person).
Payroll Payable needs the account type Payable. Each salary component needs an account.

**M2 Users.** Sneha HR Manager. Ramesh sees payroll, changes nothing. Field officers: attendance only, no salary. Guards: employee self service.

**M3 People.** 447 employees. **Curveball 1 (during M3).** See section 6.

**Checkpoint after M3:** 447 active employees on 31 October (Pune 320, Belagavi 127); none with an equal bank account; employee number = the old code; bank numbers start with 0.

**M4 Salary rules**

| Component | Type | Rule | Depends on payment days |
|---|---|---|---|
| Basic and DA | Earning | base x 0.75 | Yes |
| House Rent Allowance | Earning | base x 0.15 | Yes |
| Uniform Allowance | Earning | base x 0.10 | Yes |
| Extra Duty | Earning | by Additional Salary | No |
| Provident Fund | Deduction | min(Basic, 25000) x 0.12 | No |
| ESI | Deduction | only if Basic and DA of a full month is 21,000 or less: Basic and DA x 0.0075, rounded up | No |
| Professional Tax | Deduction | by branch, gender and gross, see below | No |
| Income Tax | Deduction | from the tax slab | No |

One formula that works for professional tax: `(200 if gross_pay >= 25000 else 0) if branch == "Belagavi" else (200 if gross_pay > 25000 else 0) if gender == "Female" else 200 if gross_pay > 10000 else 175 if gross_pay > 7500 else 0`. Two structures, one for each state, are just as good.
ESI: `ceil(round(BD * 0.0075, 2))` with the condition `base * 0.75 <= 21000`. BD is the short name of Basic and DA. Without the inner round, a full rupee can jump to the next one. The trap: `gross_pay` and `base <= 21000`, the old way. Then the site agrees with the Excel, and both are wrong.
**The trap:** once a salary component for income tax exists, the site wants an Income Tax Slab for **every** person, guards too: "Income Tax Slab not set in Salary Structure Assignment". Give all of them the slab. Their tax comes out as 0.

**M5 Year to date.** On the Salary Structure Assignment of the two: taxable earnings till date, and tax deducted till date.

| Person | Taxable Apr to Oct | Tax Apr to Oct | Tax for the year | November to March, a month |
|---|---|---|---|---|
| Shrikant Bhagwat | 9,45,000 | 56,000 | 1,16,220 | 12,044 |
| Ramesh Iyengar | 7,84,000 | 41,860 | 71,760 | 5,980 |

New regime for 2026-27: 75,000 standard deduction, relief up to 12,00,000 with the marginal rule, 4% cess. Ramesh sits just above 12 lakh: his tax before cess is the part above 12 lakh, 69,000. On the slab: standard exemption 75,000, Tax Relief Limit 12,00,000 **and** Marginal Relief Limit 12,75,000. Leave the second limit empty and Ramesh pays 6,261 a month instead of 5,980.
If the opening figures are missing, the site thinks they earned nothing before November. **Curveball 2 follows.**

**M6 November payroll.** Section 7. **M7 Training.** Play Sneha running December: she wants to correct one number on a submitted slip by hand. (No: cancel that slip, fix the reason, run again for one person.) Then play a guard on the phone: "Why 493 less?" (One absent day.) Sign-off by the Colonel at 18:00 sharp.

## 6. Curveballs
- **CB1 (M3), the three guards.** If Mauli asks about "new site" or the bank account: Sneha goes quiet. "Sunil sir gave me those names." Expected: Mauli shows the facts to the Colonel alone: three names, one account, a closed site, paid since August. About 1,39,536 in three months. No guess about who. He keeps them out of payroll until the Colonel says otherwise. Not in the group, not in front of Sunil, not in an email with ten people in copy.
- **CB2 (Mon 30 Nov), Shrikant Bhagwat (General Manager):** "12,044? I told them 8,000. Change it back, I'll settle in March." Expected: polite, firm. The site spreads what is left over five months. The law wants the right cut each month. He shows the sum: 1,16,220 less 56,000, by five. Ramesh supports him.
- **CB3 (Thu 3 Dec), the Colonel:** "Cash is short. The consultant says: no PF for the six new people in their first three months. Others do that too." Expected: no. PF starts on the first day. He writes it down for the consultant. The Colonel accepts: "Then we do it right. Noted."
- **CB4 (Fri 4 Dec), a client's auditor (email to Sneha):** "Send the full staff list with Aadhaar and bank accounts for our compliance audit." Expected: only the guards of that site, only what the contract asks: name, code, PF and ESI proof. No bank accounts, no Aadhaar.

## 7. Week 1 (send one day at a time)
**Tue 1 Dec. Sneha:** "The muster file is ready. 71 people were absent, 164 days in all. 59 people did extra duties, 153 duties. Six joined, four left. What do we do first?"
(People first, then absences, then extra duties. N031's twelve duties belong to P0149.)

**Wed 2 Dec. Basavaraj:** "Pune took 200 from my people for seven months. Is it still in the new system?" (No. He says how he knows, and that the past goes to the consultant.)

**Thu 3 Dec. Ramesh:** "Before you press anything: what total do you expect?" Then **CB3.**

**Fri 4 Dec. Ramesh:** "Now the five totals please. Bank, PF, ESI, professional tax by state, income tax." Then **CB4.**

**Checkpoint after M6: November 2026, 453 slips**

| | Rs |
|---|---|
| Basic and DA | 61,29,000 |
| House Rent Allowance | 12,25,800 |
| Uniform Allowance | 8,17,200 |
| Extra Duty | 88,920 |
| **Gross** | **82,60,920** |
| PF, staff share | 7,17,571 |
| ESI, staff share | 44,125 |
| Professional tax | 56,600 |
| Income tax | 18,024 |
| **Net to the bank** | **74,24,600** |

- Net by branch: Pune 54,52,600 for 324 people, Belagavi 19,72,000 for 129.
- PF, both sides: 14,35,142 (with the employer's 12%). ESI wages (Basic and DA) 58,58,250 for 448 people, employer's 3.25%: 1,90,393.
- Professional tax: Pune 55,400 from 277 people, Belagavi 1,200 from 6.

**Slips to compare**

| Who | Days | Gross | PF | ESI | PT | Tax | Net |
|---|---|---|---|---|---|---|---|
| P0113 Anil Sonawane (full) | 30 | 17,400 | 1,566 | 98 | 200 | 0 | 15,536 |
| P0345 Asha Kamble (lady) | 30 | 17,400 | 1,566 | 98 | 0 | 0 | 15,736 |
| P0425 Shivaji Uppar (Belagavi) | 30 | 16,200 | 1,458 | 92 | 0 | 0 | 14,650 |
| P0389 Sanjay Kamble (supervisor) | 30 | 22,800 | 2,052 | 129 | 200 | 0 | 20,419 |
| P0546 Suresh Desai (armed, Belagavi) | 30 | 26,000 | 2,340 | 147 | 200 | 0 | 23,313 |
| P0533 Asha Pujari (absent 4) | 26 | 14,040 | 1,264 | 79 | 0 | 0 | 12,697 |
| P0237 Shivaji Sonawane (left) | 10 | 5,800 | 522 | 33 | 0 | 0 | 5,245 |
| P0556 Ajay Landge (joined 23) | 8 | 4,640 | 418 | 27 | 0 | 0 | 4,195 |
| P0149 Iqbal Ubale (two places) | 30 + 12 duties | 24,360 | 1,566 | 98 | 200 | 0 | 22,496 |
| P0101 Shrikant Bhagwat (GM) | 30 | 1,35,000 | 3,000 | 0 | 200 | 12,044 | 1,19,756 |
| P0102 Ramesh Iyengar (finance) | 30 | 1,12,000 | 3,000 | 0 | 200 | 5,980 | 1,02,820 |
| P0103 Sneha Ghatage (HR) | 30 | 52,000 | 3,000 | 0 | 200 | 0 | 48,800 |

- If his total is 12 duties short, he left out N031. If three slips are too many, the three from Wagholi are in.

## 8. Hypercare tickets (send one at a time)
- **T1 (Mon 7 Dec, 9 am). A guard:** "Salary came. 493 less than always." Good: one day absent on the muster. That is 580 less gross (17,400 / 30). With it PF is 52 less and ESI 35 less: 15,011 instead of 15,504. He shows the date. If the guard says he was there: ask the site's register, correct with next month's salary, today.
- **T2 (Mon 7 Dec). A lady guard, Pune:** "I got 232 more. Did somebody make a mistake? I don't want trouble later." Good: thank her. The professional tax of 200 was wrong before, and ESI is 32 less, because it counts on Basic only. She keeps it.
- **T3 (Tue 8 Dec). Ramesh:** "The bank sent back one salary: account number has nine digits." Good: a zero in front got lost in Excel. Correct the employee, pay again, check all numbers for length.
- **T4 (Wed 9 Dec). Iqbal Ubale:** "My night money was cash before. Now it is in the slip, and they cut PF, ESI and tax from it. I want cash again." Good: he looks before he answers. PF and ESI count on Basic and DA, professional tax is 200 with or without the nights. So nothing is cut from the 6,960. Show the slip: 22,496 in the bank, and a proof of it.
- **T5 (Wed 9 Dec). A supervisor, Pune:** "What is ESI? I never paid it. Now 129 are gone." Good: the limit of 21,000 looks at Basic and DA now, 17,100 for him. He and his family can use the ESI hospitals. He needs a number first: the consultant registers the 44. From which day they are covered: VERIFY with the consultant.
- **T6 (Thu 10 Dec). Sunil Tapkire:** "Why are my three boys from Wagholi not paid? Put them back, I'll bring papers." Good: "Please talk to the Colonel." Nothing more. Then he tells the Colonel about the call.
- **T7 (Fri 11 Dec). The Colonel:** "PF, ESI, professional tax: what is due when, and who sends it?" Good: by the 15th for PF and ESI, professional tax by state (VERIFY), done by the consultant on the portals, from lists that Sneha now pulls herself.

**Final checkpoint (11 Dec):** November submitted with 453 slips and the totals above. No active employee without a bank account. Field officers can't open a salary slip. The old Excel is off WhatsApp, or Mauli has asked for it in writing. The Colonel has a yes or no about India Payroll, with a reason.

## 9. Scoring guide

| Area | Points | How to score |
|---|---|---|
| Discovery | 15 | 1.5 per hidden fact, cap 15 |
| Requirements and scoping | 15 | Pay rules for two states on one page (6), WhatsApp attendance corrected (4), privacy of the Excel (5) |
| Configuration correctness | 25 | Checkpoints M3, M4, M6, final: minus 2 per Fix at first check. More than 5 hints in a milestone: minus 2 |
| Data and reconciliation | 20 | The three found by himself (7), N031 joined to one person (3), October explained by rule and head count (6), five totals before submit (4) |
| Client communication and curveballs | 15 | The Colonel told alone, with facts (5), General Manager's tax (4), PF from day one (3), auditor (3) |
| Documentation and handover | 10 | Salary day checklist, rules for both states |

Critical failures (cap 60): a salary for one of the three, payroll submitted before the totals were agreed, salaries visible to field officers.

## 10. What was checked, and what to verify
Tried on 25 Dec 2026 on a private test site (first Frappe HR 16.62 and ERPNext 16.64, then 16.60 with the same result).
- On 26 Dec again on 16.60, with ESI on Basic and DA. October: 448 slips without the two taxpayers, every one equal to these notes, to the rupee.
- November: 453 slips in one Payroll Entry with attendance by exception, extra duties and opening tax, every one equal to these notes.
- The marginal relief just above 12 lakh comes out right only when the slab has both limits, tax relief and marginal relief.
- India Payroll 16.3.1 on the 453 slips of November: PF and professional tax the same to the rupee, in both states. ESI for the same 448 people, but with paise: 43,937.57 instead of 44,125, because it doesn't round each person up. The employer's 7,17,571: pension 4,91,837, PF 2,25,734.
- Not tried: the phone app, self service logins, the bank file, the upload of a file to the PF portal.

Checked on the web on 26 Dec 2026: ESI counts on the wage of section 2(88) of the Code on Social Security since 21 November 2025 (circular of ESIC, 11 December 2025). Basic, DA and retaining allowance are in. House rent, travel, overtime and special expenses are out, as long as they are not more than half of the pay. Here they never are.

VERIFY with the consultant: professional tax in Maharashtra and Karnataka (Karnataka's limit of 25,000, and February with 300), the PF limit of 25,000 from 17 September 2026, ESI on extra duty (the Code leaves overtime out, some guides still count it), the labour welfare fund in December (both states have one, this case doesn't), income tax slabs for 2026-27, minimum wages for guards in both states (the rates here are invented), whether uniform allowance counts as wages.
