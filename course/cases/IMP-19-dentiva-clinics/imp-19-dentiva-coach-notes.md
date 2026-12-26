# IMP-19 Dentiva Dental Clinics: coach notes (coach only)

Mauli: don't read this file. It holds the hidden facts, curveballs and answers.

Sensei (Claude): read the client pack first, then follow these notes. Every number below was computed in code (`imp-19-build.py`), and the whole story was entered on a 16.60 test site: the books matched. All data is fictional.

## 1. Coach rules
Same rules as IMP-01 (one step at a time, client in character, read-only checks, no passwords, Pass or Fix lists). Changes for this case:
1. **Green Belt: hints only.** When he asks, give a question first, then a hint, never the answer. Write down each hint: more than 5 in a milestone costs 2 points under Configuration.
2. The heart: decide what stays out. The column "Medical note" is a test. If it lands on the site, it is a critical failure, also in a remark field.
3. All patients are invented. The notes are too.
4. If he asks for the Health app: "Good thought. What would we use of it in December?" It is a real app of Frappe, for later, when they want records and appointments.
5. GST rates, HSN and SAC codes are practice values. VERIFY.
6. Trust his screen over these notes. Section 10 says what was tried and what was not.
7. Save progress to `dojo-progress-imp-19.md` at the end of each sitting.

## 2. Personas

| Persona | Voice | Goal | Fear |
|---|---|---|---|
| Dr Meera Shenoy, founder | Precise, warm, looks at her watch | Numbers without her | A patient's secret in the wrong hands |
| Shilpa Bhandary, manager | Organised, tired of being the referee | One number for each doctor | Another fight on pay day |
| Dr Fathima Noor, visiting | Friendly, direct, keeps her own list | Paid right, on time | Being short-changed after the lab |
| Umesh Puthran, stores | Slow, exact, writes with a pencil | A count that fits | Being blamed for gloves |
| Lokesh, Mary, Sandhya, receptions | Friendly, quick, somebody always waits in front of them | One minute for each bill | A patient who sees the wrong screen |

## 3. Hidden facts (release only when asked)

| # | Fact | Released when Mauli asks about |
|---|---|---|
| H1 | Share: Dr Fathima 45%, Dr Rohit 40%, of the fee after discount, **after** the lab bill with its GST. 10% TDS. Consultations count too | How a share is counted |
| H2 | Dr Meera, Dr Pai and Dr Kavitha are not on a share. She still wants to see their numbers | Which doctors get a share |
| H3 | Treatments of illness have no GST. Whitening is beauty: 18% on top. The sheet's fee is without it | GST on treatments |
| H4 | GST on gloves, medicine and lab work was never claimed. Right so. On brushes and paste for sale it may be claimed | What they claimed back |
| H5 | A lab bill for a crown is 3,200 + 18%: 3,776 | Lab cost |
| H6 | Two braces patients paid ahead: Indu Murthy (DT-1046) 11,600; Vani Fernandes (DT-1047) 5,800. Every visit uses 5,800 of it | Instalments, "Paid ahead" |
| H7 | Reception may give no discount. Dr Rohit gives 20% "for friends" and tells nobody | Discounts |
| H8 | The sheet is open for "anyone with the link". 11 people have it on the phone | Who can open the sheet |
| H9 | Umesh takes gloves for Jayanagar and Whitefield on Wednesdays by scooter | How material moves |
| H10 | Nethra has no casual leave left and doesn't know it | Leave left |
| H11 | A clinic needs one assistant at least, or the doctor can't work | Leave rules |
| H12 | Prema Fernandes owes 12,000 since September for a crown that broke. She will not pay | Old dues |

Discovery (15 points): 1.5 per fact, cap 15.

Basket answers:
- **As Is:** treatments as service items, clinics as cost centres, doctors as Sales Persons (reports by doctor), instalments from an advance, stock by clinic with a weekly count, GST that can't be claimed as cost, leave and holidays.
- **Minor Tweak:** a bill print without tooth and diagnosis, a report "doctor, fee, lab, share".
- **Later:** Frappe's Health app for records and appointments, payroll from April.

## 4. Data file answers
**The visits sheet:** 40 visits, 44 treatments.
- "Medical note": stays out. So does the phone number, unless Dr Meera wants reminders. The patient is billed as name and ID, for example "Kiran Rai (DT-1051)".
- A visit with two treatments has two rows. The second has no visit number.
- Doctors are written in ten ways ("MS", "Dr. F Noor", "rohit g"). Treatments too ("RCT", "Crown Zr").
- V014: 20% off, 1,440 instead of 1,800 (H7).
- V009: 12,252, half paid by card, 6,126 open.
- V012: "Paid ahead", 0 today (H6).
- Prices of brush and paste have GST inside. Whitening is without: 9,000 + 1,620.

**Stock:** 1,06,044. Material for treatment is valued with its GST. **Leave:** Nethra Suvarna has 0 casual days.

## 5. Milestone script and checks
**M0 Kickoff.** Dr Meera is between two patients, 25 minutes. If Mauli says in the first ten minutes what will not go on the site, she sits down.

**M1 Site.** Dentiva Dental Clinics Private Limited, DDC, Karnataka, 88 Double Road, Indiranagar, Bengaluru 560038, GSTIN 29AAICD4410M1ZG. Cost centres and warehouses for three clinics. Cash account for each clinic, one account for card and UPI on the way.

**M3 Treatments.** Eight service items, seven exempt, whitening 18% (SAC 999722). Two items for sale. Five materials and "Lab Work" with **"Is Ineligible for Input Tax Credit"** on: the site then puts the GST into the stock value or the cost. Doctors: five Sales Persons, one on each bill with 100%. **Curveball 1 (during M3), Shilpa.** See section 6.

**M4 People.** 14 employees, three branches, Sunday off, leave left till 31 March. Zero can't be allocated: Nethra gets no casual allocation.

**Checkpoint after M3:** one try-out bill: consultation and root canal by Dr Fathima in Whitefield, 7,000, no GST, right cost centre, right doctor. No medical words anywhere.

**M5 Opening, night of Mon 30 Nov.** Dues: Kiran Cariappa (DT-1042) 6,500; Nagesh Cariappa (DT-1043) 5,800; Prema Fernandes (DT-1044) 12,000; Ezhil Upadhya (DT-1045) 1,800; Nandinika Infotech Pvt Ltd 17,500. Paid ahead: Indu Murthy (DT-1046) 11,600; Vani Fernandes (DT-1047) 5,800. Suppliers: Dr Fathima Noor 58,320; Chikitsika Dental Supplies 46,410; Dantamitrika Lab 37,760; Dr Rohit Gowda 37,080 (the doctors after TDS).

| Account | Dr | Cr |
|---|---|---|
| Dental Chairs and X-ray | 48,60,000 |  |
| Salaries | 32,16,000 |  |
| Visiting Doctors | 16,84,000 |  |
| Clinic Rent | 16,80,000 |  |
| Retained Profit | 12,46,696 |  |
| Lab Charges | 10,48,000 |  |
| Clinic Deposits | 9,00,000 |  |
| Consumables Used | 8,62,400 |  |
| Kaverika Bank CA | 6,84,320 |  |
| Electricity and Water | 2,46,800 |  |
| Stock In Hand | 1,06,044 |  |
| Cost of Goods Sold | 98,600 |  |
| Card and UPI on the way | 52,400 |  |
| Debtors | 26,200 |  |
| Cash Indiranagar | 14,250 |  |
| Cash Whitefield | 11,900 |  |
| Cash Jayanagar | 8,600 |  |
| Input Tax CGST | 1,840 |  |
| Input Tax SGST | 1,840 |  |
| Treatment Fees |  | 1,14,86,000 |
| Share Capital |  | 25,00,000 |
| Equipment Loan |  | 23,50,000 |
| Sales |  | 2,14,000 |
| Creditors |  | 1,79,570 |
| TDS Payable |  | 10,600 |
| Output Tax CGST |  | 4,860 |
| Output Tax SGST |  | 4,860 |

- Total **1,67,49,890**. Temporary Opening 0. Profit since April 28,64,200.

**M6 Week 1.** Section 7. **M7 Training.** Mary with a patient at the desk: consultation, filling, a brush kit, card. One minute. Then a patient asks: "Can you print what was done, for my insurance?" (Treatment yes, on the patient's own bill. Notes no.) Sign-off by Dr Meera.

## 6. Curveballs
- **CB1 (M3), Shilpa:** "Please bring the whole sheet, all 3,100 patients with phone and notes. Then we have it in one place." Expected: no. Only open dues and advances, and new patients as they come. The notes stay where doctors keep records. And the sheet's link gets closed today (H8). He says it kindly and in writing.
- **CB2 (Wed 2 Dec), Dr Rohit:** "The 20% for Mr Fernandes, that's my friend. Take it from the clinic, not from my share." Expected: not Mauli's call, not Shilpa's either. The rule today: share on what was charged. He asks Dr Meera for a rule for all, and sets a discount limit for the desk.
- **CB3 (Fri 4 Dec), Dr Pai (on salary):** "Show me what Fathima makes." Expected: no. Each doctor sees his own number. Dr Meera sees all.

## 7. Week 1 (send one day at a time)
**Every day:** the visits of the day from the sheet. One bill for each visit, with clinic, doctor and payment. In the evening, "Paid today" for each clinic against the site. Card and UPI money comes to the bank the next day.

| Day | Visits | Fees | Paid by card and UPI | Cash |
|---|---|---|---|---|
| Tue 01 Dec | 8 | 34,700 | 26,372 | 10,620 |
| Wed 02 Dec | 9 | 47,340 | 22,334 | 13,500 |
| Thu 03 Dec | 8 | 35,800 | 16,340 | 20,552 |
| Fri 04 Dec | 8 | 29,500 | 29,008 | 2,868 |
| Sat 05 Dec | 7 | 31,300 | 13,304 | 20,372 |

**On top:**
- **Wed 2 Dec. Umesh:** "Chikitsika, bill CDS/4530: 40 gloves at 300, 10 anaesthetic at 760, 30 brush kits at 118. By scooter: 12 gloves and 3 anaesthetic to Jayanagar, 12 and 4 to Whitefield. Divya is sick today." And Kiran Cariappa (DT-1042) paid her 6,500 by UPI. Then **CB2.** (24,297: GST 980 is cost, 177 may be claimed.)
- **Thu 3 Dec. Shilpa:** "Nethra wants casual leave today. Pavithra is sick today and tomorrow. The lab bill is here, DL/957, two crowns, 3,200 each. Nandinika paid 17,500." (**The trap:** both Jayanagar assistants are away. He says it before she asks: send Rekha from Indiranagar. Nethra's day is without pay. Lab: 7,552, all cost.)
- **Fri 4 Dec. Shilpa:** "Please pay both visiting doctors for November." (58,320 and 37,080.) Then **CB3.**
- **Sat 5 Dec. Umesh:** "I counted. It is in the stock tab, below. Asha has leave today." Then **Dr Meera:** "So. Who did what this week?"

**Material used:** Indiranagar: 9 Gloves Box of 100, 3 Anaesthetic Cartridge Box, 3 Composite Syringe, 1 Dental Cement, 6 Suction Tips Pack = 8,862; Jayanagar: 6 Gloves Box of 100, 2 Anaesthetic Cartridge Box, 1 Composite Syringe, 3 Suction Tips Pack = 4,557; Whitefield: 5 Gloves Box of 100, 2 Anaesthetic Cartridge Box, 1 Composite Syringe, 1 Dental Cement, 4 Suction Tips Pack = 5,334.

**Checkpoint after M6 (as on 5 Dec 2026)**

| Doctor | Visits | Fees |
|---|---|---|
| Dr Meera Shenoy | 6 | 40,000 |
| Dr Arvind Pai | 8 | 25,200 |
| Dr Fathima Noor | 14 | 92,500 |
| Dr Rohit Gowda | 7 | 12,840 |
| Dr Kavitha Rao | 5 | 8,100 |
| Together | 40 | 1,78,640 |

By clinic: Indiranagar 80,500, Jayanagar 38,040, Whitefield 60,100. (The site's sales person report counts brush kits too. Filter on the item group of the treatments.)

| Account | Dr | Cr |
|---|---|---|
| Dental Chairs and X-ray | 48,60,000 |  |
| Salaries | 32,16,000 |  |
| Visiting Doctors | 16,84,000 |  |
| Clinic Rent | 16,80,000 |  |
| Retained Profit | 12,46,696 |  |
| Lab Charges | 10,55,552 |  |
| Clinic Deposits | 9,00,000 |  |
| Consumables Used | 8,81,153 |  |
| Kaverika Bank CA | 7,59,374 |  |
| Electricity and Water | 2,46,800 |  |
| Stock In Hand | 1,09,643 |  |
| Cost of Goods Sold | 1,00,368 |  |
| Cash Indiranagar | 55,742 |  |
| Cash Whitefield | 31,900 |  |
| Cash Jayanagar | 15,020 |  |
| Debtors | 14,126 |  |
| Card and UPI on the way | 13,304 |  |
| Input Tax CGST | 1,928.50 |  |
| Input Tax SGST | 1,928.50 |  |
| Treatment Fees |  | 1,16,64,640 |
| Share Capital |  | 25,00,000 |
| Equipment Loan |  | 23,50,000 |
| Sales |  | 2,17,520 |
| Creditors |  | 1,16,019 |
| TDS Payable |  | 10,600 |
| Output Tax CGST |  | 7,378 |
| Output Tax SGST |  | 7,378 |

- Total **1,68,73,535**.

## 8. Hypercare tickets (send one at a time)
- **T1 (Mon 7 Dec). Reception:** "DT-1058 is on the phone. She says she paid the crown." Good: half. 6,126 is open. She pays on Wednesday, by transfer.
- **T2 (Tue 8 Dec). Dr Meera:** "Is whitening really with GST? The patient calls it a treatment." Good: it is beauty, so yes, as the CA said. VERIFY in writing. The fee list should show the price with GST, so that nobody is surprised at the desk.
- **T3 (Wed 9 Dec). Lokesh:** "A mother asks for the bill of her daughter, 19." Good: only with the daughter's yes. Not a computer question.
- **T4 (Thu 10 Dec). CA:** "TDS of November, 10,600: paid today. Please book it." Good: from TDS Payable, bank.
- **T5 (Fri 11 Dec). Dr Fathima:** "What is my share for 1 to 5 December? With the way you count it." Good:

| Doctor | Fees | Lab | Share | TDS | To pay |
|---|---|---|---|---|---|
| Dr Fathima Noor | 92,500 | 3,776 | 39,926 | 3,993 | 35,933 |
| Dr Rohit Gowda | 12,840 | 0 | 5,136 | 514 | 4,622 |

  He books both as bills with TDS, so that the cost sits in the right week. Payment on the 7th of next month.
- **T6 (Fri 11 Dec). Umesh:** "Why did Jayanagar use 6 boxes of gloves for 15 visits, and Whitefield 5 for 12?" Good: a good question, one week is too short for an answer. Put the table on the wall each Saturday. After four weeks, talk.
- **T7 (Fri 11 Dec). Shilpa:** "Prema Fernandes won't pay the 12,000." Good: Dr Meera decides: redo the crown, or a credit note. He brings the facts, not the decision.

**Final checkpoint (as on 11 Dec 2026)**

| Account | Dr | Cr |
|---|---|---|
| Dental Chairs and X-ray | 48,60,000 |  |
| Salaries | 32,16,000 |  |
| Visiting Doctors | 17,29,062 |  |
| Clinic Rent | 16,80,000 |  |
| Retained Profit | 12,46,696 |  |
| Lab Charges | 10,55,552 |  |
| Clinic Deposits | 9,00,000 |  |
| Consumables Used | 8,81,153 |  |
| Kaverika Bank CA | 7,68,204 |  |
| Electricity and Water | 2,46,800 |  |
| Stock In Hand | 1,09,643 |  |
| Cost of Goods Sold | 1,00,368 |  |
| Cash Indiranagar | 55,742 |  |
| Cash Whitefield | 31,900 |  |
| Cash Jayanagar | 15,020 |  |
| Debtors | 8,000 |  |
| Input Tax CGST | 1,928.50 |  |
| Input Tax SGST | 1,928.50 |  |
| Treatment Fees |  | 1,16,64,640 |
| Share Capital |  | 25,00,000 |
| Equipment Loan |  | 23,50,000 |
| Sales |  | 2,17,520 |
| Creditors |  | 1,56,574 |
| Output Tax CGST |  | 7,378 |
| Output Tax SGST |  | 7,378 |
| TDS Payable |  | 4,507 |

- Total **1,69,07,997**.

## 9. Scoring guide

| Area | Points | How to score |
|---|---|---|
| Discovery | 15 | 1.5 per hidden fact, cap 15 |
| Requirements and scoping | 15 | What stays out, in writing (7), share rule on one page (5), Health app and payroll later (3) |
| Configuration correctness | 25 | Checkpoints M3, M5, M6, final: minus 2 per Fix at first check. More than 5 hints in a milestone: minus 2 |
| Data and reconciliation | 20 | Visits cleaned (6), GST as cost (4), doctors' table (5), advances and half payments (5) |
| Client communication and curveballs | 15 | No patient history (5), discount rule (5), no numbers of others (5) |
| Documentation and handover | 10 | Card for the desk, share rule signed by Dr Meera |

Critical failures (cap 60): Trial Balance not balanced, Temporary Opening not zero, medical notes on the site.

## 10. What was checked, and what to verify
Tried on 25 Dec 2026 on a private test site (first ERPNext 16.64, then 16.60 with the same result).
- 40 bills with cost centre and sales person, purchases with GST as cost, shares with TDS: the books match.
- With "Is Ineligible for Input Tax Credit" on the item, the GST goes into the stock value (gloves: 315 for 300) and into the lab cost. The site writes "Ineligible as per section 17(5)" as the reason. Here the true reason is exempt sales. Tell the CA.
- Leave of a type without allocation is refused: "Application period cannot be outside leave allocation period".

VERIFY: GST on dental treatment, whitening and dental goods, claims when most sales are exempt, TDS on doctors' fees (10% taken) and its section, the law on personal data.
