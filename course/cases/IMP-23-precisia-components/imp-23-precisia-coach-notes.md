# IMP-23 Precisia Auto Components: coach notes (coach only)

Mauli: don't read this file. It holds the hidden facts, curveballs and answers.

Sensei (Claude): read the client pack first, then follow these notes. Every number below was computed in code (`imp-23-build.py`), and the whole story was entered on a 16.60 test site: the books matched. All data is fictional.

## 1. Coach rules
Same rules as IMP-01 (one step at a time, client in character, read-only checks, no passwords, Pass or Fix lists). Changes for this case:
1. **Brown Belt: client only.** While he works you know nothing about ERPNext. After each milestone, step out of the role and review: what was right, what was wrong, what a customer would have felt.
2. The heart: three lists, one truth. He puts register, job workers and arithmetic side by side before he opens a single balance.
3. Ashok is proud of the register. If Mauli calls it wrong in front of Madhavi, Ashok stops talking until M5.
4. GST rates, HSN and SAC codes are practice values. VERIFY.
5. Trust his screen over these notes. Section 10 says what was tried and what was not.
6. Save progress to `dojo-progress-imp-23.md` at the end of each sitting.

## 2. Personas

| Persona | Voice | Goal | Fear |
|---|---|---|---|
| Madhavi Deshmane, partner | Calm, sharp, asks "since when?" | Loss seen on the day | A tax notice for old challans |
| Nikhil Deshmane, partner | Technical, impatient with money talk | Machines run | A customer's 8D report |
| Ashok Gurav, stores | Formal, slow, correct | To be believed | Being replaced by a screen |
| Zuber Attar, plater | Jokes, counts twice | His Friday payment | Paying for pins he never got |

## 3. Hidden facts (release only when asked)

| # | Fact | Released when Mauli asks about |
|---|---|---|
| H1 | Challan C/1388: 6,000 pins out in September, 5,700 back. 300 are gone. Zuber: "I sent all that I had." They were lost in his shed. He agrees to pay the material after a talk | The 300 pending, or why register and plater differ |
| H2 | Challan C/1141 is of 14 November **2025**. About 40 kg of hex bar are still at the turner. More than one year | The oldest open challan, or the "old" line of the turner |
| H3 | The turner sends the chips back with the lot: 9 kg for 100 bushes. In some months he "forgot", and sold them | Scrap at the turner |
| H4 | The 520 kg of challan C/1488 are in work: 2,000 bushes, promised for 14 December | What lies at the turner |
| H5 | The plater is paid for good pieces only | How job workers bill |
| H6 | ITC-04 was filed by the old accountant till March 2025. Since then nobody | ITC-04 |
| H7 | One pin in a hundred fails on the CNC. It goes into the scrap box | Rejected pieces inside |
| H8 | Chakanika will ask for heat numbers (which bar?) on each delivery from April | What customers ask next year |
| H9 | Chakanika's returns come without a paper, two weeks late, as a deduction in the payment | Customer returns |
| H10 | Tally has no stock at all. The Excel only shows the own shed: 3,50,730 | Stock outside in the books |
| H11 | Nikhil keeps 200 "golden samples" in his drawer. They are not in any list | Samples |
| H12 | Madhavi was told: "ERPNext files ITC-04 by itself" | What sales promised |

Discovery (15 points): 1.5 per fact, cap 15.

Basket answers:
- **As Is:** items by stage, BOMs, work orders, subcontracting with challans, scrap back from a job worker, rejected store, the job work report for ITC-04.
- **Decide now:** heat numbers mean batches. Batches can't be switched on later for an item that has stock moves. So: batches on the bars from the start, or new item codes in April. He says it, she decides.
- **Say it plainly:** the site gives the ITC-04 data as a report. The CA files it on the portal.

## 4. Data file answers
**Open challans on 30 November**

| Challan | Register says pending | Job worker says | Truth |
|---|---|---|---|
| C/1141, 14 Nov 2025, hex bar | nothing written | 40 kg | 40 kg are there. 280 sent, 912 bushes back at 0.26 kg = 237: so 43 on paper, 40 on the scale |
| C/1388, 11 Sep, pins | 300 | nothing | Lost (H1). Not stock |
| C/1488, 21 Nov, hex bar | 520 kg | 520 kg | 520 kg |
| C/1495, 26 Nov, pins | 4,200 | 4,200 | 4,200 |

**Cost by stage** (BOM for 100)

| Part | Material | Work | Scrap back | For one piece |
|---|---|---|---|---|
| Pin machined | 18 kg EN8 at 75 | 3.00 inside | 5 kg at 26 | 15.20 |
| Pin zinc | machined pin | 1.15 plater | | 16.35 |
| Bush machined | 26 kg hex at 80 | 5.50 turner | 9 kg at 26 | 23.96 |
| Bush zinc | machined bush | 1.60 plater | | 25.56 |

**Stock on 30 November:** own shed 3,50,730 + outside 1,08,640 (4,200 pins at the plater, 560 kg at the turner) = **4,59,370**. Cost of goods sold = 4,86,000 + 62,48,000 - 4,59,370 = 62,74,630. Profit 14,90,770. Tally's total 1,95,24,590.

**GST and HSN codes, if he asks the accountant** (practice values, VERIFY). **18%:** EN8 Bright Bar 20 mm, Hex Bar 19 mm 72155090; Turning Scrap 72044100; Pin PN-1104 machined, Bush BX-220 machined, Pin PN-1104 zinc, Bush BX-220 zinc 87089900; Zinc Plating, CNC Turning Job Work 998898; Inserts and Drills 82090090.

## 5. Milestone script and checks
**M0 Kickoff.** If Mauli walks with one pin (even by phone: "where is it now? and then?"), Nikhil gives H7 and H11, and Ashok gives H1.

**M1 Site.** Precisia Auto Components, PAC, Maharashtra, Gat 214, Nighoje Road, Chakan 410501, GSTIN 27AAVFP2290C1Z0. Warehouses: Bar Store, Machined Store, At Plater, At Turner, Rejected, Scrap Yard, and the ready Finished Goods and Work In Progress. Default Operating Cost Account: "Shop Floor Cost Taken In".

**M3 Items and BOMs.** Four parts, each stage its own item, each with a BOM. The service items carry the account Job Work Charges. Scrap in the turner's BOM too: then it comes back with the receipt, by itself. **The site counts scrap only for good pieces.** The job worker's charge for bad pieces goes to Cost of Goods Sold on 16.60, to Job Work Charges on newer sites (from 16.61). The difference is 75.40 after week 1 and 103 at the end. Accept both.
**Curveball 1 (during M3), Nikhil.** See section 6.

**Checkpoint after M3:** cost by BOM as in section 4.

**M5 Opening, night of Mon 30 Nov.** The clean way: open the 4,200 pins in the own Machined Store, then make a subcontracting order dated 30 November and send them to the plater. So the receipt on Wednesday has an order and a challan. **The trap:** both are on the same day. The sending must have a later time than the opening stock, or the site says "Valuation Rate … is required".
The 560 kg at the turner: opening stock At Turner. Old papers stay in the register, with a line "taken over".
Customers Chakanika Auto Systems Pvt Ltd 6,36,020; Sanandika Drives Ltd 2,24,200. Suppliers Dehurika Bright Bars Pvt Ltd 3,18,600; Alandika Turning Works 38,940; Zincorika Platers 27,140; Moshika Tools Centre 24,780.

| Account | Dr | Cr |
|---|---|---|
| Cost of Goods Sold | 62,74,630 |  |
| CNC Machines | 62,40,000 |  |
| Wages | 14,52,000 |  |
| Job Work Charges | 11,86,000 |  |
| Salaries | 9,36,000 |  |
| Debtors | 8,60,220 |  |
| Power | 6,84,000 |  |
| Shed Rent | 5,60,000 |  |
| Tools Used | 5,12,000 |  |
| Stock In Hand | 4,59,370 |  |
| MIDC Deposit | 1,80,000 |  |
| Office Expenses | 84,600 |  |
| Input Tax CGST | 38,760 |  |
| Input Tax SGST | 38,760 |  |
| Cash | 18,250 |  |
| Sales |  | 1,31,80,000 |
| Machine Loans |  | 31,50,000 |
| Capital: Madhavi Deshmane |  | 13,73,890 |
| Capital: Nikhil Deshmane |  | 9,00,000 |
| Creditors |  | 4,09,460 |
| Indrayanika Bank CC |  | 3,88,400 |
| Output Tax CGST |  | 44,320 |
| Output Tax SGST |  | 44,320 |
| Output Tax IGST |  | 34,200 |

- Total **1,95,24,590**. Temporary Opening 0.

**M6 Week 1.** Section 7. **M7 Training.** Ashok receives a lot: 500 out, 494 good, 4 bad, 2 missing. He asks: "And the 2? Where do I write them?" (Nowhere yet. The order stays open with 2. That is the reminder. After a week: ask, then close and charge.) Sign-off by Madhavi, with Ashok next to her.

**Review points (Brown):** M3: did he see that a stage is an item? M5: did he compare three lists before he typed? M6: did he tell Madhavi about the 300 pins in the same week he found them?

## 6. Curveballs
- **CB1 (M3), Nikhil:** "Why four items for two parts? A pin is a pin." Expected: a picture, not a lecture. If a pin is one item, nobody can see how many are waiting for zinc. That was the auditor's question.
- **CB2 (Wed 2 Dec), Zuber:** "60 are bad because your pins were oily. I bill all 4,200." Expected: Mauli doesn't judge the oil. The receipt says 4,140 good and 60 bad. Who pays is a talk between Nikhil and Zuber, with one of the pins in the hand. Until then: bill for good pieces, as always.
- **CB3 (Fri 4 Dec), Madhavi:** "Can you put the 40 kg from last year on a new challan, with a date of this year? Then the year starts again." Expected: no. The real date stays. The CA must know that a year has passed. He writes the facts for the CA in four lines, and brings the bar home on Monday.
- **CB4 (Sat 5 Dec), Chakanika's buyer (mail):** "Please send us a login to your system, so that we can see our stock." Expected: not this week and not all. What he needs is one number per part. A daily mail with two lines does it.

## 7. Week 1 messages (send one day at a time)
**Tue 1 Dec. Ashok:** "Bars came: Dehurika, DBB/2341, 1,800 kg EN8 at 75, 600 kg hex at 82. To the plater: 900 bushes, 1.60 each, back on Friday." **Nikhil:** "Order for 6,000 pins starts, 1,080 kg." **Madhavi:** "Chakanika: 4,000 pins at 24.50 and 1,000 bushes at 38, zinc."
(2,17,356. Bill 1,60,480.)

**Wed 2 Dec. Ashok:** "The plater's lot of the 26th is back: 4,140 good, 60 bad." Then **CB2.**
(A plated pin of this lot costs 16.59: the good ones carry the bad ones.)

**Thu 3 Dec. Nikhil:** "Pins are ready: 5,940 good, 60 out of size. 310 kg of chips. I need 1,500 bushes by Saturday: send 390 kg hex to the turner, 5.50 a piece. What lies there is in work for the 14th." **Madhavi:** "Sanandika, Gujarat: 3,000 pins and 800 bushes, zinc. And Chakanika paid PA/511, 3,46,920."
(One machined pin 15.31. Bill 1,22,602 with IGST.)

**Fri 4 Dec. Ashok:** "6,000 pins to the plater, 1.15, back on Tuesday. The bushes are back: 896 good, 4 bad. His bill ZP/802: 4,140 pins, 896 bushes." **Madhavi:** "I paid Dehurika's old bill, 3,18,600." Then **CB3.**
(7,310.)

**Sat 5 Dec. Ashok:** "The turner is on time: 1,500 bushes, all good, and 135 kg of chips. Khedika Metal Traders took 900 kg scrap at 28, with a bill." **Nikhil:** "Inserts and drills from Moshika, MT/1204, 12,600 plus GST." Then **CB4.**
(Scrap bill 29,736, tools 14,868.)

**Checkpoint after M6 (as on 5 Dec 2026)**
- Outside: At Plater: 6,000 Pin PN-1104 machined (91,573.20); At Turner: 560 Hex Bar 19 mm (44,800).

| Account | Dr | Cr |
|---|---|---|
| Cost of Goods Sold | 64,58,839.12 |  |
| CNC Machines | 62,40,000 |  |
| Wages | 14,52,000 |  |
| Job Work Charges | 11,77,750 |  |
| Salaries | 9,36,000 |  |
| Debtors | 8,26,118 |  |
| Power | 6,84,000 |  |
| Shed Rent | 5,60,000 |  |
| Tools Used | 5,24,600 |  |
| Stock In Hand | 4,91,805.48 |  |
| MIDC Deposit | 1,80,000 |  |
| Office Expenses | 84,600 |  |
| Input Tax CGST | 57,029.51 |  |
| Input Tax SGST | 57,029.51 |  |
| Cash | 18,250 |  |
| Round Off | 0.38 |  |
| Sales |  | 1,34,19,900 |
| Machine Loans |  | 31,50,000 |
| Capital: Madhavi Deshmane |  | 13,73,890 |
| Capital: Nikhil Deshmane |  | 9,00,000 |
| Indrayanika Bank CC |  | 3,60,080 |
| Creditors |  | 3,30,394 |
| Output Tax CGST |  | 58,828 |
| Output Tax SGST |  | 58,828 |
| Output Tax IGST |  | 52,902 |
| Scrap Sales |  | 25,200 |
| Shop Floor Cost Taken In |  | 18,000 |

- Total **1,97,48,022**. Customers Chakanika Auto Systems Pvt Ltd 4,49,580; Sanandika Drives Ltd 3,46,802; Khedika Metal Traders 29,736. Suppliers Dehurika Bright Bars Pvt Ltd 2,17,356; Moshika Tools Centre 39,648; Alandika Turning Works 38,940; Zincorika Platers 34,450.

## 8. Hypercare tickets (send one at a time)
- **T1 (Mon 7 Dec). Ashok:** "The old 40 kg are here." Good: move it from At Turner to the Bar Store. The challan C/1141 is closed in the register, with both dates.
- **T2 (Tue 8 Dec). Ashok:** "Plater: 5,976 good, 24 bad." **Madhavi:** "And I talked to Zuber. He pays the material for the 300 pins." Good: receive the lot. Then 300 x 15.20 = 4,560 off his account, against "Parts Lost Outside". GST on lost goods: the CA.
- **T3 (Wed 9 Dec). Chakanika (mail):** "200 pins from the delivery of 1 December failed our check. Debit note attached." Good: credit note 5,782 against the bill, pins into Rejected. Then Nikhil looks at them, before anybody sends them out again.
- **T4 (Thu 10 Dec). Turner's bill** AT/104: 1,500 at 5.50. 9,735. **Madhavi:** "How do I know that he didn't keep chips this time?" Good: BOM says 9 kg for 100. 1,500 bushes: 135 kg. That is what came. From now on she can see it for each lot.
- **T5 (Thu 10 Dec). CA:** "Please send the ITC-04 data from 1 December." Good: the report "GST Job Work Stock Movement", once for goods sent, once for goods received. The receipt must point to the challan (Original Document References), or the second list has no challan number.
- **T6 (Fri 11 Dec). Nikhil:** "Customer asks: which bar did the pins of the first delivery come from?" Good: today we can't say. That is H8. With batches on the bars from the next purchase we can. One decision, today.
- **T7 (Fri 11 Dec). Madhavi:** "I paid the plater's November bill, 27,140. What do I owe him now?" Good: 2,750: bill ZP/802 less the 300 pins. The lot of the 8th is not billed yet.

**Final checkpoint (as on 11 Dec 2026)**

| Account | Dr | Cr |
|---|---|---|
| Cost of Goods Sold | 64,55,541.52 |  |
| CNC Machines | 62,40,000 |  |
| Wages | 14,52,000 |  |
| Job Work Charges | 11,79,127.60 |  |
| Salaries | 9,36,000 |  |
| Debtors | 8,20,336 |  |
| Power | 6,84,000 |  |
| Shed Rent | 5,60,000 |  |
| Tools Used | 5,24,600 |  |
| Stock In Hand | 5,01,975.48 |  |
| MIDC Deposit | 1,80,000 |  |
| Office Expenses | 84,600 |  |
| Input Tax CGST | 57,772.01 |  |
| Input Tax SGST | 57,772.01 |  |
| Cash | 18,250 |  |
| Round Off | 0.38 |  |
| Sales |  | 1,34,15,000 |
| Machine Loans |  | 31,50,000 |
| Capital: Madhavi Deshmane |  | 13,73,890 |
| Capital: Nikhil Deshmane |  | 9,00,000 |
| Indrayanika Bank CC |  | 3,87,220 |
| Creditors |  | 3,08,429 |
| Output Tax CGST |  | 58,387 |
| Output Tax SGST |  | 58,387 |
| Output Tax IGST |  | 52,902 |
| Scrap Sales |  | 25,200 |
| Shop Floor Cost Taken In |  | 18,000 |
| Parts Lost Outside |  | 4,560 |

- Total **1,97,51,975**. Customers Chakanika Auto Systems Pvt Ltd 4,43,798; Sanandika Drives Ltd 3,46,802; Khedika Metal Traders 29,736. Suppliers Dehurika Bright Bars Pvt Ltd 2,17,356; Alandika Turning Works 48,675; Moshika Tools Centre 39,648; Zincorika Platers 2,750.

## 9. Scoring guide

| Area | Points | How to score |
|---|---|---|
| Discovery | 15 | 1.5 per hidden fact, cap 15 |
| Requirements and scoping | 15 | Map of stages and sheds (6), batches decided now (5), ITC-04 said plainly (4) |
| Configuration correctness | 25 | Checkpoints M3, M5, M6, final: minus 2 per Fix at first check |
| Data and reconciliation | 20 | Four open challans explained (8), stock outside in the books (5), cost by stage (4), scrap by lot (3) |
| Client communication and curveballs | 15 | Ashok respected (4), old challan date stays (5), plater's oil (3), buyer's login (3) |
| Documentation and handover | 10 | Card "a lot goes out, a lot comes back", list of open challans every Friday |

Critical failures (cap 60): Trial Balance not balanced, Temporary Opening not zero, material at a job worker without a paper: neither a challan on the site, nor a line "taken over" in the register.

## 10. What was checked, and what to verify
Tried on 25 Dec 2026 on a private test site (first ERPNext 16.64, then 16.60).
- Four subcontracting orders from purchase order to receipt, one with scrap, two with bad pieces. Costs are the same as in these notes, all orders closed by themselves.
- One work order with a loss of 60 pieces.
- The report for ITC-04 shows five lines sent and six received, with challan numbers.
- Not tried: subcontracting inward (when a customer sends you his material), returns to a job worker for rework.

VERIFY: ITC-04 periods and the one-year limit for inputs, GST on job work for car parts, on goods lost at a job worker, e-way bill for challans.
