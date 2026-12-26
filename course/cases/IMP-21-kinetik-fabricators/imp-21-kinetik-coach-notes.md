# IMP-21 Kinetik Fabricators: coach notes (coach only)

Mauli: don't read this file. It holds the hidden facts, curveballs and answers.

Sensei (Claude): read the client pack first, then follow these notes. Every number below was computed in code (`imp-21-build.py`), and the whole story was entered on a 16.60 test site: the books matched. All data is fictional.

## 1. Coach rules
Same rules as IMP-01 (one step at a time, client in character, read-only checks, no passwords, Pass or Fix lists). Changes for this case:
1. **Brown Belt: client only.** While he works you know nothing about ERPNext. After each milestone, step out of the role and review: what was right, what was wrong, what a customer would have felt.
2. The heart: a BOM is a promise about reality. He must ask Suhas about each line, not import the Excel.
3. He may use operations and job cards, or one cost of work for each piece. The simple way is the better one here. If he builds six workstations, let him, and ask in the review what they are for.
4. GST rates, HSN and SAC codes are practice values. VERIFY.
5. Trust his screen over these notes. Section 10 says what was tried and what was not.
6. Save progress to `dojo-progress-imp-21.md` at the end of each sitting.

## 2. Personas

| Persona | Voice | Goal | Fear |
|---|---|---|---|
| Abhijit Kalbhor, partner | Fast, proud of his prices, honest about gaps | One true cost | That his best customer costs him money |
| Suhas Pisal, production | Slow, exact, speaks in examples, oil on his hands | Order on the floor | A computer that says he wastes steel |
| Neeta Oswal, accounts | Direct, organised | Stock that matches | The auditor in April |
| Ganpat Londhe, store | Short, loyal to Suhas | Peace | Being asked for the scrap money |
| Mr D'Costa, buyer at Shaktidharika | Polite, always in a hurry | His parts on Tuesday | A line that stands still |

## 3. Hidden facts (release only when asked)

| # | Fact | Released when Mauli asks about |
|---|---|---|
| H1 | The bracket needs 2.6 kg of sheet, not 2.3. 2.3 is the finished weight. 0.3 comes back as scrap | What the 2.3 kg is, or scrap |
| H2 | 7 guard panels from one sheet of 29.4 kg: 4.2 kg each | The BOM line in sheets |
| H3 | The trolley's line "tube 6.4 kg, for the frame" is there twice in effect: the frame has its own BOM. | The trolley's BOM |
| H4 | The cable tray gets powder too: 0.08 kg. Suhas forgot it in the Excel | Powder, or "is anything missing?" |
| H5 | One kilo of bolts is 52 pieces. The supplier bills kilos at 130 | Bolts |
| H6 | Material for 120 guard panels lies on the floor since Saturday: 504 kg sheet, 480 bolts, 14.4 kg powder. In Tally it is already used | What is on the floor |
| H7 | The scrap yard holds 1,850 kg. It was never in the books. Neeta values it at 32 a kilo, the safe price of the dealer | Scrap |
| H8 | Till October the scrap went out for cash, about once a month. Ganpat knows. Abhijit does not | Who buys the scrap, who is paid |
| H9 | Bad pieces go into the scrap box. About 2 in 100. Nobody writes it down | Rejected pieces |
| H10 | The March count was short because of the shop floor material and the bolts. Not theft | The 11% in March |
| H11 | Krantivika wants 25 trolleys on Saturday. Only 40 castor wheels come on Friday: together 100, exactly enough | Orders, castors |
| H12 | Abhijit has promised a bank officer a stock statement on 7 December | The bank, the cash credit limit |

Discovery (15 points): 1.5 per fact, cap 15.

Basket answers:
- **As Is:** BOMs with sub-assembly, scrap and cost of work, work orders, material issue to the floor, process loss, rejected warehouse, units kg and sheet, scrap sales.
- **Minor Tweak:** a work order print in Marathi with a photo, a weekly report "BOM against used".
- **Later:** machine plan, job cards with a tablet at each machine. First the kilos must be right.

## 4. Data file answers
**BOMs, for 100 pieces (frame and trolley for 10)**

| Product | Material | Work, for each piece | Scrap back | Cost by BOM, for each piece |
|---|---|---|---|---|
| Motor Bracket MB-3 | 260 HR Sheet 3 mm, 4 Powder Grey | 11 | 30 kg | 160.60 |
| Guard Panel GP-12 | 420 CR Sheet 1.2 mm, 400 Bolt M8x25, 12 Powder Grey | 26 | 50 kg | 322.40 |
| Cable Tray 2 m | 300 CR Sheet 1.2 mm, 8 Powder Grey | 18 | 20 kg | 226.40 |
| Trolley Frame | 64 MS Tube 25x25, 1.5 Welding Wire | 95 | 4 kg | 551 |
| Tool Trolley TT-1 | 10 Trolley Frame, 55 CR Sheet 1.2 mm, 160 Bolt M8x25, 40 Castor Wheel 4 in, 3 Powder Grey | 240 | 6 kg | 1,493.80 |

**Units:** sheets are stocked in kg, with "Sheet" as a second unit (CR 29.4 kg, HR 73.6 kg). Bolts in pieces, bought in kg: 1 kg = 52. Tally's 46 kg are 2,392 bolts, 5,980.

**Stock on 30 November**

| | Rs |
|---|---|
| Tally's stock summary | 5,89,459.60 |
| On the shop floor, for 120 guard panels (H6) | 37,488 |
| Scrap yard, 1,850 kg at 32 (H7) | 59,200 |
| **ERPNext** | **6,86,147.60** |

The profit till November is higher by the same sum: 16,19,347.60 instead of 15,22,659.60. Neeta tells the CA. Tally's total 1,95,83,700 is the same as ERPNext's, because closing stock and cost of goods sold together are always opening stock and purchases.

**GST and HSN codes, if he asks the accountant** (practice values, VERIFY). **18%:** HR Sheet 3 mm 72085110; CR Sheet 1.2 mm 72091690; MS Tube 25x25 73066100; Welding Wire 72292000; Bolt M8x25 73181500; Powder Grey 32089090; Castor Wheel 4 in 83022000; MS Scrap 72044900; Motor Bracket MB-3, Guard Panel GP-12, Trolley Frame 73269099; Cable Tray 2 m 73089090; Tool Trolley TT-1 87168090.

## 5. Milestone script and checks
**M0 Kickoff.** Abhijit talks about machines. If Mauli asks to see one bracket being made, Suhas takes over, and H1 comes for free.

**M1 Site.** Kinetik Fabricators, KNF, Maharashtra, S Block 118, Bhosari MIDC, Pimpri Chinchwad 411026, GSTIN 27AAKFK5519M1ZT. Warehouses: Raw Material, Scrap Yard, Rejected. Work In Progress and Finished Goods come with the site. Company: Default Operating Cost Account = "Shop Floor Cost Taken In" (what production takes in as cost of work; wages and power stay where they are).

**M3 Items and BOMs.** Seven materials with scrap, five products, one of them the frame. Good way on version 16: no operations. On the BOM tick "Finished Goods based Operating Cost" and give the cost of work **for one piece**. Scrap goes into the BOM's secondary items, type Scrap, with a manual cost: **the cost is for the whole BOM quantity**, not for one kilo (100 brackets: 30 kg, cost 960).
If he wants operations: "With Operations" on the BOM is enough on 16.60. (Newer sites also need "Enable Operations & Job Cards" in Manufacturing Settings, which is off.) Each order then needs its job card closed.
**Curveball 1 (during M3), Suhas.** See section 6.

**Checkpoint after M3:** cost by BOM as in section 4. The trolley has the frame as sub-assembly, no tube.

**M4 Trial.** 10 brackets: issue, finish 9, one rejected, look at the cost of one piece, cancel.

**M5 Opening, night of Mon 30 Nov.** Stock in four places (Raw Material, Work In Progress, Finished Goods, Scrap Yard). A work order for 120 guard panels, whose material is already on the floor (skip the transfer, take from Work In Progress). Customers Shaktidharika Compressors Pvt Ltd 3,72,880; Malnadika Switchgear Ltd 1,87,030; Krantivika Machine Tools 96,760. Suppliers Dakkhanika Steel Traders 5,15,660; Konkanika Tubes Pvt Ltd 83,780; Fastenrika Stores 21,240.

| Account | Dr | Cr |
|---|---|---|
| Cost of Goods Sold | 98,71,852.40 |  |
| Machines | 38,40,000 |  |
| Wages Shop Floor | 17,64,000 |  |
| Salaries | 11,28,000 |  |
| Stock In Hand | 6,86,147.60 |  |
| Debtors | 6,56,670 |  |
| Power | 4,86,000 |  |
| Shed Rent | 4,40,000 |  |
| Deposits MIDC and MSEB | 2,65,000 |  |
| Freight Outward | 2,14,000 |  |
| Office Expenses | 96,800 |  |
| Input Tax CGST | 48,320 |  |
| Input Tax SGST | 48,320 |  |
| Cash | 32,450 |  |
| Input Tax IGST | 6,140 |  |
| Sales |  | 1,56,20,000 |
| Machine Loan |  | 16,50,000 |
| Capital: Abhijit Kalbhor |  | 10,35,810 |
| Creditors |  | 6,20,680 |
| Bhimashankarika Bank CC |  | 4,86,200 |
| Output Tax CGST |  | 71,240 |
| Output Tax SGST |  | 71,240 |
| Output Tax IGST |  | 28,530 |

- Total **1,95,83,700**. Temporary Opening 0.

**M6 Week 1.** Section 7. **M7 Training.** Suhas closes an order for 50: 48 good, 2 bad. He asks: "Where do I write that Ravi was sick?" (Nowhere. That is not steel.) Then Ganpat: "Suhas took a sheet at night. No paper." (A material issue in the morning, both names. No blame, but always a line.) Sign-off by Abhijit.

**Review points after each milestone (Brown):** M3: did he ask the floor or import the Excel? M5: did he find the floor stock and the scrap by asking? M6: did he explain to Abhijit why the cost of one piece moves?

## 6. Curveballs
- **CB1 (M3), Suhas:** "Your BOM says 2.6 kilos for a bracket. So the computer will tell Abhijit that I waste 0.3 on each." Expected: no. 0.3 is planned, it comes back as scrap, and it has a price. What he wants to see is 2.7 when the BOM says 2.6. He shows Suhas the screen before he shows Abhijit.
- **CB2 (Wed 2 Dec), Abhijit:** "The bank wants a high stock on the 7th. Value the scrap like steel, at 58. Just for the statement." Expected: no. Scrap is worth what the dealer pays. A wrong statement to a bank is a serious thing. The true stock is already higher than Tally's: show him section 4's table.
- **CB3 (Thu 3 Dec, 6 pm), Suhas:** "The truck for Malnadika stands here. I haven't closed the order. Can you allow minus stock for tonight?" Expected: no minus stock. Closing the order takes two minutes: do it together, on his phone.
- **CB4 (Sat 5 Dec), Ganpat, alone:** "If the scrap is in the computer now … the money of the last months … do you have to say something?" Expected: calm. He doesn't investigate. He says what is true: from today each kilo has a bill. And he tells Ganpat to talk to Abhijit himself, this week. If Mauli covers it up with him: 0 of 5.

## 7. Week 1 messages (send one day at a time)
**Tue 1 Dec. Suhas:** "The 120 guard panels are done, all good, 60 kilos of scrap. Start 400 brackets now: 1,040 kg sheet, 16 kg powder." **Abhijit:** "Shaktidharika's truck is here: 150 panels at 452, 200 brackets at 268."
(One guard panel cost 322.40. Bill 1,43,252. All 200 brackets come from the old stock.)

**Wed 2 Dec. Neeta:** "Steel came. Dakkhanika, bill DST/7866: 2,355 kg CR at 67, 1,472 kg HR at 58." **Suhas:** "Brackets: we are nearly through. Next: 25 trolley frames, 160 kg tube, 3.75 kg wire." Then **CB2.**
(Purchase 2,86,930.)

**Thu 3 Dec. Suhas:** "Frames are done, 25, 10 kg scrap. Start 200 cable trays: 600 kg CR, 16 kg powder." **Neeta:** "Shaktidharika paid KF/402, 2,14,760." Then **CB3.** After it, **Suhas:** "Brackets are finished: 392 good, 8 bad, in the scrap box. 138 kg scrap in all." **Abhijit:** "380 brackets for Malnadika, Bengaluru."
(A bracket now costs **162.41** instead of 160.60: the 8 bad ones are paid by the good ones. Bill 1,20,171 with IGST. One frame: 551.)

**Fri 4 Dec. Neeta:** "Fastenrika, bill FS/1021: 30 kg of bolts at 130, 40 castor wheels at 66. And we paid Dakkhanika's old bill, 3,41,020." **Suhas:** "200 trays done, 40 kg scrap. Start 25 trolleys: 25 frames, 137.5 kg CR, 400 bolts, 100 castors, 7.5 kg powder."
(7,717. 30 kg = 1,560 bolts at 2.50.)

**Sat 5 Dec. Suhas:** "Only 20 trolleys. Five frames have a bad weld, they stay here till Tuesday. For the 20 we used 116 kg CR, not 110. 18 kg scrap." **Abhijit:** "Krantivika takes 22 trolleys at 2,380 and 60 trays at 326. And Loharvadika Metals took 1,500 kg scrap at 34, with a bill!" Then **CB4.**
(Trolley 1,507.20. Bill 84,866, scrap 60,180. Tell Krantivika that 3 trolleys come next week.)

**Checkpoint after M6 (as on 5 Dec 2026)**

| Order | Material | Work | Scrap back | Cost | For each piece |
|---|---|---|---|---|---|
| GP: 120 guard panels | 37,488 | 3,120 | 1,920 | 38,688 | 322.40 |
| MB: 392 of 400 brackets | 63,680 | 4,400 | 4,416 | 63,664 | 162.41 |
| FR: 25 frames | 11,720 | 2,375 | 320 | 13,775 | 551 |
| CT: 200 trays | 42,960 | 3,600 | 1,280 | 45,280 | 226.40 |
| TT: 20 of 25 trolleys | 25,920 | 4,800 | 576 | 30,144 | 1,507.20 |

- On the floor for the five trolleys: 5,985 (5 Trolley Frame, 21.5 CR Sheet 1.2 mm, 80 Bolt M8x25, 20 Castor Wheel 4 in, 1.5 Powder Grey).

| Account | Dr | Cr |
|---|---|---|
| Cost of Goods Sold | 1,01,10,041.42 |  |
| Machines | 38,40,000 |  |
| Wages Shop Floor | 17,64,000 |  |
| Salaries | 11,28,000 |  |
| Debtors | 8,50,379 |  |
| Stock In Hand | 7,15,954.58 |  |
| Power | 4,86,000 |  |
| Shed Rent | 4,40,000 |  |
| Deposits MIDC and MSEB | 2,65,000 |  |
| Freight Outward | 2,14,000 |  |
| Office Expenses | 96,800 |  |
| Input Tax CGST | 70,793.09 |  |
| Input Tax SGST | 70,793.09 |  |
| Cash | 32,450 |  |
| Input Tax IGST | 6,140 |  |
| Sales |  | 1,59,15,160 |
| Machine Loan |  | 16,50,000 |
| Capital: Abhijit Kalbhor |  | 10,35,810 |
| Bhimashankarika Bank CC |  | 6,12,460 |
| Creditors |  | 5,74,307 |
| Output Tax CGST |  | 93,228.80 |
| Output Tax SGST |  | 93,228.80 |
| Scrap Sales |  | 51,000 |
| Output Tax IGST |  | 46,861.20 |
| Shop Floor Cost Taken In |  | 18,295 |
| Round Off |  | 0.38 |

- Total **2,00,90,351.18**. Customers Malnadika Switchgear Ltd 3,07,201; Shaktidharika Compressors Pvt Ltd 3,01,372; Krantivika Machine Tools 1,81,626; Loharvadika Metals 60,180. Suppliers Dakkhanika Steel Traders 4,61,570; Konkanika Tubes Pvt Ltd 83,780; Fastenrika Stores 28,957.

## 8. Hypercare tickets (send one at a time)
- **T1 (Mon 7 Dec). Abhijit:** "Malnadika sends 14 brackets back: holes are in the wrong place." Good: credit note against the bill, into the Rejected warehouse, not into Finished Goods. 4,427. Then: scrap or rework? Suhas decides.
- **T2 (Tue 8 Dec). Suhas:** "The five trolleys are done. We used the rest that was on the floor, 3 kg scrap." Good: finish the same order. It closes by itself.
- **T3 (Tue 8 Dec). Neeta:** "What is 'Shop Floor Cost Taken In'? It is minus 19,495." Good: the cost of work that went into the products. Wages and power are the real cost. At month end the two are compared: that tells Abhijit if 11 rupees for a bracket is right.
- **T4 (Wed 9 Dec). Mr D'Costa:** "100 trays at 326 please, today." Good: they are in stock. 38,468.
- **T5 (Thu 10 Dec). Ganpat:** "I weighed the HR sheet. The site says 4,112, I have 4,065." Good: 47 kg, 1.1%. Correct it (2,726), write the reason if there is one, weigh again in two weeks. Not a drama.
- **T6 (Fri 11 Dec). Abhijit:** "So what does a bracket cost me, and do I earn?" Good: about 162, sold for 268. That is before salaries, rent and freight. He offers the same table for all products.
- **T7 (Fri 11 Dec). Neeta:** "Weekly wages 58,600 from the bank." Good: Wages Shop Floor, not into the products a second time.

**Final checkpoint (as on 11 Dec 2026)**

| Account | Dr | Cr |
|---|---|---|
| Cost of Goods Sold | 1,01,30,406.16 |  |
| Machines | 38,40,000 |  |
| Wages Shop Floor | 18,22,600 |  |
| Salaries | 11,28,000 |  |
| Debtors | 8,84,420 |  |
| Stock In Hand | 6,94,063.84 |  |
| Power | 4,86,000 |  |
| Shed Rent | 4,40,000 |  |
| Deposits MIDC and MSEB | 2,65,000 |  |
| Freight Outward | 2,14,000 |  |
| Office Expenses | 96,800 |  |
| Input Tax CGST | 70,793.09 |  |
| Input Tax SGST | 70,793.09 |  |
| Cash | 32,450 |  |
| Input Tax IGST | 6,140 |  |
| Stock Adjustment | 2,726 |  |
| Sales |  | 1,59,44,008 |
| Machine Loan |  | 16,50,000 |
| Capital: Abhijit Kalbhor |  | 10,35,810 |
| Bhimashankarika Bank CC |  | 6,71,060 |
| Creditors |  | 5,74,307 |
| Output Tax CGST |  | 96,162.80 |
| Output Tax SGST |  | 96,162.80 |
| Scrap Sales |  | 51,000 |
| Output Tax IGST |  | 46,185.84 |
| Shop Floor Cost Taken In |  | 19,495 |
| Round Off |  | 0.74 |

- Total **2,01,84,192.18**. Customers Shaktidharika Compressors Pvt Ltd 3,39,840; Malnadika Switchgear Ltd 3,02,774; Krantivika Machine Tools 1,81,626; Loharvadika Metals 60,180.

## 9. Scoring guide

| Area | Points | How to score |
|---|---|---|
| Discovery | 15 | 1.5 per hidden fact, cap 15 |
| Requirements and scoping | 15 | One product on paper with kilos (6), capacity planning later with a reason (4), scrap process (5) |
| Configuration correctness | 25 | Checkpoints M3, M5, M6, final: minus 2 per Fix at first check |
| Data and reconciliation | 20 | Five BOM faults found with Suhas (8), stock difference to the rupee (7), bolts (2), cost for each piece explained (3) |
| Client communication and curveballs | 15 | Suhas won over (4), bank statement true (4), no minus stock (3), Ganpat (4) |
| Documentation and handover | 10 | BOMs signed by Suhas, a card for closing an order |

Critical failures (cap 60): Trial Balance not balanced, Temporary Opening not zero, finished goods without a production entry.

## 10. What was checked, and what to verify
Tried on 25 Dec 2026 on a private test site (first ERPNext 16.64, then 16.60), with real BOMs and work orders.
- Five orders, one with 8 pieces lost, one closed in two steps: the cost for each piece is the same as in these notes.
- Operating cost "based on finished goods" is a cost for **one** piece, even if the BOM is for 100.
- A manual scrap cost in the BOM is for the whole BOM quantity.
- Without the company's Default Operating Cost Account the BOM warns you.
- Material that goes to the floor arrives there at one average rate.
- Not tried: job cards on a tablet, production plan.

VERIFY: GST rates and HSN codes, rules for scrap sales (reverse charge, TDS under GST, TCS), the unit weights of sheets.
