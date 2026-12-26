# IMP-20 Vayuveg Transport Co: coach notes (coach only)

Mauli: don't read this file. It holds the hidden facts, curveballs and answers.

Sensei (Claude): read the client pack first, then follow these notes. Every number below was computed in code (`imp-20-build.py`), and the whole story was entered on a 16.60 test site: the books matched. All data is fictional.

## 1. Coach rules
Same rules as IMP-01 (one step at a time, client in character, read-only checks, no passwords, Pass or Fix lists). Changes for this case:
1. **Green Belt: hints only.** When he asks, give a question first, then a hint, never the answer. Write down each hint: more than 5 in a milestone costs 2 points under Configuration.
2. The heart: every line of cost has a truck. If one diesel line has none, the answer to "which truck?" is wrong.
3. A driver is a person with an advance, not a cost. The advance becomes a cost only with the settlement.
4. GST rates, HSN and SAC codes are practice values. VERIFY.
5. Trust his screen over these notes. Section 10 says what was tried and what was not.
6. Save progress to `dojo-progress-imp-20.md` at the end of each sitting.

## 2. Personas

| Persona | Voice | Goal | Fear |
|---|---|---|---|
| Ghanshyam Desai, owner | Deep voice, road stories, clear questions | Which truck to sell | The bank calling about the limit |
| Prakash Solanki, dispatch | Fast, phone in each hand, exact in small things | Home at seven | A driver who feels cheated |
| Harish Rabari, driver | Early, friendly, direct | Cash at five am | Waiting |
| Kruti Mehta, Tapimatika | Formal mails, bullet points | A bill that passes audit | GST trouble |

## 3. Hidden facts (release only when asked)

| # | Fact | Released when Mauli asks about |
|---|---|---|
| H1 | Vayuveg has not opted to pay GST itself. So registered customers pay 5% under reverse charge. For the government the choice counts for a whole year | GST on freight |
| H2 | A bill goes out only with the signed LR copy (proof of delivery). That is the day the truck is back | When a bill can be sent |
| H3 | Waiting time: 1,500 a day after 24 hours. Prakash forgets to bill it. In October: six days | Waiting, extra charges |
| H4 | Tapimatika cuts 2% TDS. Vayuveg has fewer than ten trucks and could give a declaration. Nobody did | Money that customers keep back |
| H5 | Diesel is on credit at Palsanika. One slip book for all trucks. Litres are written by the driver | Diesel |
| H6 | Bhestanika Packers owes 47,500 since March. They closed in June | Old dues |
| H7 | Vayu 8 is fully written down. It drinks 30% more diesel and stands in the workshop | The old truck |
| H8 | Vayu 4 stands because its driver left in October | Why only six drivers |
| H9 | The insurance of Vayu 8 ends on 14 December | Papers of the trucks |
| H10 | Return loads are paid in cash to the driver. Some are never written down | Return loads |
| H11 | A new truck is ordered: 30 lakh plus GST, from Hajirawala, on a loan of 28 lakh | Plans, new trucks |
| H12 | Hired truck owners get part in advance, the rest after delivery. No TDS, because they gave a declaration | Hired trucks |

Discovery (15 points): 1.5 per fact, cap 15.

Basket answers:
- **As Is:** cost centre for each truck, profit and loss by cost centre, assets with monthly depreciation, driver as employee with an advance, loan accounts, freight bills with reverse charge, dues by age.
- **Minor Tweak:** fields on the bill for LR number, truck and route, and a print format with the reverse charge line. A reminder before papers end.
- **Partner, or later:** GPS, tyres, a driver app. One line each.

## 4. Data file answers
**Trip sheets**
- LR 7203 is there twice ("copy for office"). Nine trips, seven with own trucks, two hired.
- One truck, four spellings: plate, plate with spaces, last four digits, "Vayu 1".
- Weight sometimes in kilos.
- The return load of Vayu 6 has no LR number: 31,000 in cash, and the party has no GSTIN. No reverse charge there: exempt (VERIFY).
- Mansukh keeps 7,600 for his next trip. That is an advance, not cash back.

**Trucks:** cost 2,01,60,000, depreciation till 30 November 93,87,000. Both match the balances. December will take 1,90,000, not 2,10,000: Vayu 8 is at zero.

**GST and HSN codes, if he asks the accountant** (practice values, VERIFY). **5%:** Freight 996511. **0%:** Freight, unregistered party, Truck Hire 996511; Diesel 27101930.

## 5. Milestone script and checks
**M0 Kickoff.** Ghanshyambhai asks: "Have you ever sat in a truck?" The honest answer is the right one.

**M1 Site.** Vayuveg Transport Co, VTC, Gujarat, 7 Transport Nagar, Puna Kumbharia Road, Surat 395010, GSTIN 24AAKFV6630H1Z1. Fiscal years 2025-26 and 2026-27. Nine cost centres: eight trucks and Hired Trucks. **Reverse charge:** GST Settings, "Enable Reverse Charge in Sales Transactions". Then on each freight bill tick "Is Reverse Charge". The site adds the tax and takes it away in the same bill: the customer sees 5%, the total stays the freight.
Driver Advances: an account of type Receivable, party type Employee.

**M3 Trucks.** Item "Truck" as fixed asset, asset category with straight line, 96 months, monthly. Eight assets as "existing", with what is written off and how many months. Vayu 8 without a schedule.
**Curveball 1 (during M3), Ghanshyambhai.** See section 6.

**Checkpoint after M3:** 8 assets, cost 2,01,60,000, depreciation 93,87,000; the schedule shows 1,90,000 for 31 December; 6 drivers.

**M5 Opening, night of Mon 30 Nov.** Customers Tapimatika Textiles Pvt Ltd 2,44,500; Kamrejika Chemicals Ltd 2,12,000; Sachinika Yarns LLP 84,200; Ringrodika Fabrics 66,000; Bhestanika Packers 47,500. Suppliers Palsanika Fuel Station 1,86,300; Jignesh Trucks, owner 24,000. Drivers: Mansukh has 3,200, Dinesh gets 850.
**The trap:** the account Truck Depreciation has the type Depreciation. The site refuses it in a normal journal: "Journal Entry type should be set as Depreciation Entry". He chooses that type for the profit and loss journal.

| Account | Dr | Cr |
|---|---|---|
| Trucks | 2,01,60,000 |  |
| Diesel | 72,84,000 |  |
| Truck Hire Charges | 34,12,000 |  |
| Truck Depreciation | 15,20,000 |  |
| Toll | 13,96,000 |  |
| Salaries | 12,16,000 |  |
| Driver Allowance | 11,28,000 |  |
| Truck Repairs | 8,96,000 |  |
| Debtors | 6,54,200 |  |
| Truck Insurance and Permits | 5,48,000 |  |
| Loan Interest | 4,32,000 |  |
| Loading and Unloading | 2,14,000 |  |
| Office Rent | 1,76,000 |  |
| Cash | 68,450 |  |
| TDS Receivable | 41,860 |  |
| FASTag Wallet | 18,740 |  |
| Driver Advances | 2,350 |  |
| Freight Income |  | 1,86,42,000 |
| Trucks Depreciation |  | 93,87,000 |
| Truck Loans |  | 64,80,000 |
| Capital: Ghanshyam Desai |  | 38,06,000 |
| Udhnika Bank CC |  | 6,42,300 |
| Creditors |  | 2,10,300 |

- Total **3,91,67,600**. Temporary Opening 0. Profit since April 4,20,000.

**M6 Week 1.** Section 7. **M7 Training.** Harish is back from Bhiwandi at 6 pm with slips and coins. Prakash settles him in three minutes while Mauli watches and says nothing. Then Ghanshyambhai opens the profit by truck on his phone. Sign-off by him.

## 6. Curveballs
- **CB1 (M3), Ghanshyambhai:** "Vayu 8 is worth zero in the books. So it costs me nothing. Correct?" Expected: no. Zero in the books, but diesel, repairs, insurance and a parking place are real. Ask for the numbers of the last months, then compare with a sale at, say, what a dealer offers.
- **CB2 (Wed 2 Dec), Kruti Mehta (mail):** "Please charge 18% GST from this month, so that we can take credit." Expected: Mauli doesn't switch it on. The choice counts for a whole year and for all customers. He writes a mail for the owner to send, and a question for the CA.
- **CB3 (Fri 4 Dec), Prakash:** "Mansukh's diesel looks high: 402 litres to Delhi. Shall I cut 1,000 from him?" Expected: facts first. 402 litres for that road and 16 tonnes: compare with his other trips and other drivers. One trip proves nothing. A table of litres per trip from now on.

## 7. Week 1 (send one day at a time)
**Tue 1 Dec. Prakash:** "Good morning. From the bank: 60,000 cash for the office, and 40,000 onto the FASTag. Out today: LR 7201 (Harish, advance 5,000), LR 7202 (Mansukh, advance 15,000), LR 7203 (Rafiq, advance 6,000). LR 7204 goes with Jignesh Trucks: hire 1,01,000, 70,000 paid now from the bank."

**Wed 2 Dec. Prakash:** "Harish is back. Tapimatika paid VTC/611, but only 1,45,040. Out: LR 7205 (Dinesh, 4,000), LR 7206 (Bharat, 18,000). LR 7207 with Balwant: hire 57,500, 40,000 now, bank." Then **CB2.** (TDS 2,960: an asset, "TDS Receivable".)

**Thu 3 Dec. Prakash:** "Back: LR 7203 and 7205. Dinesh had a puncture, 650. Kamrejika paid 2,12,000. We paid the pump for November, 1,86,300. Out: LR 7208 (Harish, 4,000), LR 7209 (Suresh, 6,000)."

**Fri 4 Dec. Prakash:** "Back: LR 7202 and 7208, and both hired trucks with signed copies." Then **CB3.**

**Sat 5 Dec. Prakash:** "Back: LR 7206 and 7209. Bharat had a load from Bengaluru, 31,000 cash, he gave it to me. Now the week: pump bill PFS/Dec-1, 1560 litres at 90. Toll from the tag 21,150. And the bank took 2,25,600 for the loan: 43,200 of it is interest." Then **Ghanshyambhai:** "So? Which truck?"

| Trip | Advance | Slips | Rest |
|---|---|---|---|
| LR 7201 Harish Rabari | 5,000 | 2,100 | 2,900 |
| LR 7203 Rafiq Shaikh | 6,000 | 2,900 | 3,100 |
| LR 7205 Dinesh Yadav | 4,000 | 2,750 | 1,250 |
| LR 7202 Mansukh Vasava | 15,000 | 7,400 | 7,600 |
| LR 7208 Harish Rabari | 4,000 | 2,100 | 1,900 |
| LR 7206 Bharat Gamit | 18,000 | 5,100 | 12,900 |
| LR 7209 Suresh Pal | 6,000 | 2,900 | 3,100 |

**Checkpoint after M6 (as on 5 Dec 2026)**

| Truck | Freight | Cost of trips | Left |
|---|---|---|---|
| Hired Trucks | 1,76,000 | 1,58,500 | 17,500 |
| Vayu 1 | 45,000 | 26,620 | 18,380 |
| Vayu 2 | 24,000 | 15,100 | 8,900 |
| Vayu 3 | 86,000 | 50,430 | 35,570 |
| Vayu 5 | 38,000 | 20,980 | 17,020 |
| Vayu 6 | 1,29,000 | 53,140 | 75,860 |
| Vayu 7 | 38,000 | 20,530 | 17,470 |

- Vayu 4 and Vayu 8 did not move. Before he answers "which truck", he adds depreciation, loan and insurance. One week is not a year: he says so.
- Hired trucks leave little. That is normal: the capital is somebody else's.

| Account | Dr | Cr |
|---|---|---|
| Trucks | 2,01,60,000 |  |
| Diesel | 74,24,400 |  |
| Truck Hire Charges | 35,70,500 |  |
| Truck Depreciation | 15,20,000 |  |
| Toll | 14,17,150 |  |
| Salaries | 12,16,000 |  |
| Driver Allowance | 11,40,100 |  |
| Truck Repairs | 8,99,050 |  |
| Debtors | 7,99,200 |  |
| Truck Insurance and Permits | 5,48,000 |  |
| Loan Interest | 4,75,200 |  |
| Loading and Unloading | 2,24,100 |  |
| Office Rent | 1,76,000 |  |
| Cash | 1,26,600 |  |
| TDS Receivable | 44,820 |  |
| FASTag Wallet | 37,590 |  |
| Output Tax CGST RCM | 10,425 |  |
| Output Tax SGST RCM | 10,425 |  |
| Driver Advances | 9,950 |  |
| Output Tax IGST RCM | 4,400 |  |
| Freight Income |  | 1,91,78,000 |
| Trucks Depreciation |  | 93,87,000 |
| Truck Loans |  | 62,97,600 |
| Capital: Ghanshyam Desai |  | 38,06,000 |
| Udhnika Bank CC |  | 9,07,160 |
| Creditors |  | 2,12,900 |
| Output Tax CGST |  | 10,425 |
| Output Tax SGST |  | 10,425 |
| Output Tax IGST |  | 4,400 |

- Total **3,98,13,910**. Drivers: Mansukh 10,800, Dinesh 850 to get.
- Customers: Kamrejika Chemicals Ltd 2,19,000; Tapimatika Textiles Pvt Ltd 2,18,500; Sachinika Yarns LLP 1,60,200; Ringrodika Fabrics 1,54,000; Bhestanika Packers 47,500. Suppliers: Palsanika Fuel Station 1,40,400; Jignesh Trucks, owner 55,000; Balwant Carriers, owner 17,500.

## 8. Hypercare tickets (send one at a time)
- **T1 (Mon 7 Dec). Kruti Mehta:** "Your bill shows CGST and SGST, but the total is without. Is that a mistake?" Good: no. Reverse charge: she pays 5% to the government and takes the credit, if she may. One sentence, with the line on the bill.
- **T2 (Tue 8 Dec). Ghanshyambhai:** "The new truck is here! Vayu 9, GJ05ZQ1355. Bill HM/2214, 30 lakh plus 18%. The loan paid 28 lakh to the dealer, I paid the rest from the bank." Good: the GST can't be claimed when customers pay the tax on freight (CA). So the truck costs 35,40,000. **The trap:** with a normal purchase bill, the 5,40,000 land in "GST Expense". With "Update Stock" ticked and assets made by the item, they land in the truck. Then he completes and submits the asset.
- **T3 (Wed 9 Dec). Prakash:** "A new clutch cable for Vayu 8, 3,850 cash. And the insurance ends when?" Good: cost to Vayu 8. Insurance: 14 December, five days. He says: decide before you pay for another year.
- **T4 (Thu 10 Dec). Prakash:** "Jignesh wants his 24,000 of November." Good: pay Hire 636. For December's trip he still gets 31,000.
- **T5 (Thu 10 Dec). Harish:** "The customer in Kamrej kept me two days. Do I get something?" Good: allowance is a rule of the owner. And the customer owes 1,500 a day after 24 hours: put it on the bill from now on (H3).
- **T6 (Fri 11 Dec). Accountant:** "Who books the depreciation?" Good: the site, on 31 December, 1,90,000 plus the new truck. He shows the schedule.
- **T7 (Fri 11 Dec). Ghanshyambhai:** "Bhestanika Packers, 47,500. Forget it?" Good: they closed. A decision by the owner, with a word from the CA on writing it off. Until then it stays, with a note.

**Final checkpoint (as on 11 Dec 2026)**

| Account | Dr | Cr |
|---|---|---|
| Trucks | 2,37,00,000 |  |
| Diesel | 74,24,400 |  |
| Truck Hire Charges | 35,70,500 |  |
| Truck Depreciation | 15,20,000 |  |
| Toll | 14,17,150 |  |
| Salaries | 12,16,000 |  |
| Driver Allowance | 11,40,100 |  |
| Truck Repairs | 9,02,900 |  |
| Debtors | 7,99,200 |  |
| Truck Insurance and Permits | 5,48,000 |  |
| Loan Interest | 4,75,200 |  |
| Loading and Unloading | 2,24,100 |  |
| Office Rent | 1,76,000 |  |
| Cash | 1,22,750 |  |
| TDS Receivable | 44,820 |  |
| FASTag Wallet | 37,590 |  |
| Output Tax CGST RCM | 10,425 |  |
| Output Tax SGST RCM | 10,425 |  |
| Driver Advances | 9,950 |  |
| Output Tax IGST RCM | 4,400 |  |
| Freight Income |  | 1,91,78,000 |
| Trucks Depreciation |  | 93,87,000 |
| Truck Loans |  | 90,97,600 |
| Capital: Ghanshyam Desai |  | 38,06,000 |
| Udhnika Bank CC |  | 16,71,160 |
| Creditors |  | 1,88,900 |
| Output Tax CGST |  | 10,425 |
| Output Tax SGST |  | 10,425 |
| Output Tax IGST |  | 4,400 |

- Total **4,33,53,910**. Nine trucks, 2,37,00,000. Suppliers: Palsanika Fuel Station 1,40,400; Jignesh Trucks, owner 31,000; Balwant Carriers, owner 17,500.

## 9. Scoring guide

| Area | Points | How to score |
|---|---|---|
| Discovery | 15 | 1.5 per hidden fact, cap 15 |
| Requirements and scoping | 15 | A trip on paper (6), waiting charges and return loads found (5), GPS and app later (4) |
| Configuration correctness | 25 | Checkpoints M3, M5, M6, final: minus 2 per Fix at first check. More than 5 hints in a milestone: minus 2 |
| Data and reconciliation | 20 | Double trip and spellings (4), trucks match (5), drivers to the rupee (5), profit by truck (6) |
| Client communication and curveballs | 15 | 18% not switched on (5), Vayu 8 answered with numbers (5), Mansukh treated fairly (5) |
| Documentation and handover | 10 | Settle a trip on one card, rules for advance and waiting |

Critical failures (cap 60): Trial Balance not balanced, Temporary Opening not zero, GST added to the total on a reverse charge bill.

## 10. What was checked, and what to verify
Tried on 25 Dec 2026 on a private test site (first ERPNext 16.64, then 16.60).
- Freight bills with "Is Reverse Charge": total stays the freight, tax goes in and out in the same entry. In the trial balance you see it on two accounts, with the same amount.
- Eight existing assets with a schedule: December's depreciation is 1,90,000.
- The truck bill of 35,40,000: with "Update Stock" and automatic assets, all of it is on the asset. Without, 5,40,000 go to GST Expense.
- Drivers as employees with a balance on a receivable account.

VERIFY: GST on freight (reverse charge 5%, own payment 5% or 18%, choice for a year), exempt freight for unregistered parties, credit on trucks, TDS on freight and the declaration for up to ten trucks, depreciation rates of the CA.
