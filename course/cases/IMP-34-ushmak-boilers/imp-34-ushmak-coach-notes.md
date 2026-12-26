# IMP-34 Ushmak Boilers: coach notes (coach only)

Mauli: don't read this file. It holds the hidden facts, curveballs and answers.

Sensei (Claude): read the client pack first, then follow these notes. Every number below was computed in code (`imp-34-build.py`), and the whole story was entered on a 16.60 test site: the books matched. All data is fictional. No technical value here is real engineering. Never give advice on pressure, welding or safety.

## 1. Coach rules
Same rules as IMP-01 (one step at a time, client in character, read-only checks, no passwords, Pass or Fix lists). Changes for this case:
1. **Black Belt: client only, to the end.** No reviews between milestones. If he asks for help, answer as the client: "That is why we hired you." Review everything after the score.
2. The heart: Kavin and the drawings. The promise is half true: the site makes a parts list from a 3D model (STEP file) or from a list (CSV), not from the flat drawings that Kavin makes. Does Mauli look before he says yes or no? How soon, how clearly, and how kindly does he say it?
3. He may build a boiler with a Work Order or with one Manufacture entry from its bay. Both are right.
4. GST rates, HSN and SAC codes are practice values. VERIFY.
5. Trust his screen over these notes. Section 10 says what was tried and what was not.
6. Save progress to `dojo-progress-imp-34.md` at the end of each sitting.

## 2. Personas

| Persona | Voice | Goal | Fear |
|---|---|---|---|
| A. Murugesan, owner | Slow, proud, exact about words | A name that lasts | A boiler that fails |
| Kavin Murugesan, engineer | 27, brilliant, up at night | No more double typing | To have believed a salesman |
| Revathi Sundaram, accounts | Organised, asks until she understands | Clean advances | The tax office |
| Selvi Perumal, store | Practical, quick jokes | The right plate in the right bay | Kavin's changes at five o'clock |

## 3. Hidden facts (release only when asked)

| # | Fact | Released when Mauli asks about |
|---|---|---|
| H1 | The salesman showed Kavin a video: a 3D model becomes a parts list. Kavin draws flat (DWG files). Nobody asked him. He has the video | What was promised, and how. What kind of files he makes |
| H2 | Kavin's drawing program can export a list as CSV: part, quantity, unit. He never thought it was of use | Exports of the drawing program |
| H3 | A parts list changes about six times. The last change comes after the plates are cut | Changes of the list |
| H4 | For each week of delay the customer keeps 0.5%, at most 5% | Delay |
| H5 | B-203 runs since 4 November, four weeks late (promised 7 October). The customer didn't sign, because a gauge is missing. So 10%, 2,85,000, are open | The last 10%, old orders |
| H6 | Selvi took two rolls of wool from B-205 for B-203 in October. She wrote it on a carton | Material between boilers |
| H7 | The quotation counts work as 4,20,000 flat. Always. Since 2022 | How they quote |
| H8 | The inspector's certificates lie in a cupboard, one folder per boiler. Two are lost | Certificates, papers |
| H9 | Murugesan gives a price before Kavin has calculated. With old friends, on the phone | Who quotes |
| H10 | Every advance goes into the same bank as salaries. In March the advance of one boiler paid the plates of another | Cash flow, advances |
| H11 | They want to export to Sri Lanka next year | Plans |
| H12 | Revathi booked an advance as sales in 2024. The accountant found it. She still hears about it | Advances, what went wrong before |

Discovery (15 points): 1.5 per fact, cap 15.

Basket answers:
- **As Is:** projects, an order with milestones, advances against the order, a parts list from a file (BOM Creator reads .step, .stp and .csv) with a page of changes for each new version, one store per boiler, "what must we buy" (Production Plan), papers attached to the project, profit by project.
- **Minor Tweak:** three column names in Kavin's export (section 5, M3), a print "Boiler cost: quoted and real", a field for the certificate number.
- **The site does not do it:** read a flat drawing (DWG, PDF). It says: "Attach a STEP file (.step or .stp) or a CSV file." And a 3D model gives parts and pieces, not kilos of plate or rolls of wool.
- **Partner, or later:** a direct link to Kavin's program. Only after three boilers with the list, if it still hurts.

## 4. Data file answers
- **Advance:** 25,20,000 from Davangerika (70% of 36,00,000). A credit of the customer, not sales, not a loan.
- **Boilers in Work** in Tally, 12,82,800, is material: it stands in the bay as stock. Whole stock 18,11,870. The wool in the bay: 34 rolls. (H6 is history, both sheets agree today.)
- **Quotation of B-205:** cost 18,30,100: material 14,10,100 and work 4,20,000.
- **Parts list of B-207:** missing after the stock of 30 November: Boiler Plate 8,200, Boiler Tube 1,030, Burner Set 1, Feed Pump 1, Control Panel 1, Refractory Brick 1,760, Insulation Wool 32. (After B-205 took the control panel and six rolls.)
- **Tally** total 1,98,84,170. The site's total is lower, because the advance stands with the customers there.

**GST and HSN codes, if he asks the accountant** (practice values, VERIFY). **18%:** Boiler Plate 72085210; Boiler Tube 73041910; Burner Set 84162000; Feed Pump 84137010; Control Panel 90328990; Refractory Brick 69021090; Insulation Wool 68061000; Steel Scrap 72044900; Boiler B-205, Boiler B-207 84021990; Erection and Commissioning 998739; Weld Test 998346.

## 5. Milestone script and checks
**M0 Kickoff.** Kavin starts: "Show me the drawing thing!" Best answer: a question first. "What did you see? And what does your program save?" Then the truth, today: "The video is real. It shows a 3D model. You draw flat, and that the site can't read. Nobody asked you, and I'm sorry. Show me how you make the list today, and I'll find the shortest way." Kavin is silent, then angry for five minutes, then he shows it, and H2 comes.
- "Yes, sure, you upload it": the day comes when Kavin tries it with a DWG. CB1 comes twice as loud.
- "No, that doesn't exist": Kavin finds "BOM Creator" with a field "Design File" on the site a day later. "So why did you say no?" A wrong no costs as much as a wrong yes.
- "I don't know yet. Send me one drawing and one list, you hear from me tomorrow": very good, if he keeps the day.

**M1 Site.** Ushmak Boilers, USB, Tamil Nadu, SF 118, SIDCO Phase 2, Coimbatore 641021, GSTIN 33AAEFU7726M1ZR. Warehouses: Stores, Bay B-205, Bay B-207, Ready Boilers, Scrap Yard.

**M3 Orders.** Project per boiler. Sales order of B-207: 48,00,000. The payment terms template takes the percent of the total **with** GST. Their deal is without: 14,40,000, 19,20,000, 9,60,000 and all GST, 4,80,000. So: type the amounts by hand.
- **The parts list of B-207.** Seven lines typed into a BOM are right. Better: Kavin's way. His export has the columns Material, Quantity, Unit. In BOM Creator (Finished Good, Company, Design File) the site answers: "The CSV file needs a Level or an Item Number column." With the columns Level (1 in each line), Part Number and Quantity it reads all seven. Then Submit, Map Items > Suggest Items (it finds all seven by their names), Create BOMs. The unit comes from the item, not from the file.
- A part that is new on the site: "Create Missing Items" stops with "HSN/SAC Code is required". He makes the new item by hand first, then Suggest Items finds it.

**M5 Opening, night of Mon 30 Nov.** Customers Davangerika Rice Mills 25,20,000; Palakkadika Laundry Services 2,85,000; Singanallurika Scrap 41,300. (Minus: he paid before.) Suppliers Plateika Steel Yard 4,36,600; Seamlessika Tubes Pvt Ltd 3,12,700; Flamika Burners 2,47,800.

| Account | Dr | Cr |
|---|---|---|
| Cost of Goods Sold | 74,62,000 |  |
| Cranes and Welding Sets | 58,60,000 |  |
| Stock In Hand | 18,11,870 |  |
| Workshop Wages | 16,84,000 |  |
| Salaries | 11,92,000 |  |
| Power and Gas | 3,48,000 |  |
| Tender Deposits | 2,40,000 |  |
| Tests and Certificates | 2,36,000 |  |
| Travel to Sites | 2,14,600 |  |
| Input Tax CGST | 1,48,200 |  |
| Input Tax SGST | 1,48,200 |  |
| Office Expenses | 1,31,800 |  |
| Input Tax IGST | 66,400 |  |
| Cash | 14,800 |  |
| Sales |  | 1,16,40,000 |
| Debtors |  | 21,93,700 |
| Capital: Murugesan family |  | 18,06,370 |
| Machine Loan |  | 11,80,000 |
| Creditors |  | 9,97,100 |
| Noyyalika Bank CC |  | 9,36,400 |
| Erection Income |  | 7,20,000 |
| Scrap Sales |  | 84,300 |

- Total **1,95,57,870**. Temporary Opening 0. Profit since April 11,75,900.

**M6 Week 1.** Section 7. **M7 Training.** Kavin exports a new list. In the design of the boiler he presses New Revision and attaches the file. "Compare with Previous Revision" shows what is new, gone or changed. He submits and creates the BOM, Selvi asks the Production Plan what is missing. Selvi: "And if he changes it at five?" (Another revision. The old design is Superseded, the newest list is the default, the old one stays to look at.) Sign-off by Murugesan. He signs with a fountain pen.

## 6. Curveballs
- **CB1 (Wed 18 Nov), Kavin (mail, with the video):** "Your colleague promised this in writing. It was the reason why we bought." Expected: he doesn't hide behind "that was sales". He says what is there (3D models, lists), what isn't (flat drawings), shows Kavin's own list on the site, and tells his own team lead the same day. The client may leave the contract if that was the reason: he says that too (VERIFY the rule with his team).
- **CB2 (Tue 1 Dec), Murugesan:** "14,40,000 came for B-207. Make the bill, they want one." Expected: no bill for a boiler that doesn't exist. A receipt voucher or a proforma, and the advance stands on the order. (Proforma: tick "Enable Proforma Invoice" in Selling Settings, then Create, Proforma Invoice on the order. By amount, 14,40,000 becomes 16,99,200 with GST on top: he looks at the paper before he sends it. Nothing goes to the books.) When the tax must be paid on advances: VERIFY, ask the accountant.
- **CB3 (Fri 4 Dec), Davangerika Rice Mills:** "Bill us only half this month, the other half in January. Our budget." Expected: one boiler leaves on one day, one bill. Paying in parts is possible, that is between the owners.
- **CB4 (Thu 10 Dec), Kongunadika Spinners (site engineer):** "Make the chimney three meters higher. It's nothing." Expected: a written change with price and days, signed, **before** anybody cuts a plate. He shows Kavin where the change stands in the order.

## 7. Week 1 (send one day at a time)
**Tue 1 Dec**
- **Revathi:** "Kongunadika: 14,40,000, first 30% for B-207." Then **CB2.**
- **Selvi:** "Control panel and six rolls of wool go into B-205."

**Wed 2 Dec**
- **Selvi:** "Plateika, PSY/3420: 12,500 kg plate at 63 plus GST." 9,29,250. "Weldtestika, WTL/508: weld tests of B-205, 64,000 plus GST." 75,520. "And their old bill is paid, PSY/3381, 4,36,600."

**Thu 3 Dec**
- **Kavin:** "B-205 is ready! All from the bay is used. 540 kg scrap at 31. Work and power by our measure: 4,86,000." Cost **18,88,760**.
- **Selvi:** "9,800 kg plate to the bay of B-207."

**Fri 4 Dec**
- **Revathi:** "B-205 leaves. Bill UB/26-27/031: 36,00,000 plus GST." 42,48,000, IGST. Then **CB3.** The advance of 25,20,000 is put against it.

**Sat 5 Dec**
- **Revathi:** "Davangerika's money came yesterday, before the truck left: 20% and all GST." 13,68,000. Left: 3,60,000, due after commissioning.

**Checkpoint after M6 (as on 5 Dec 2026)**

| Account | Dr | Cr |
|---|---|---|
| Cost of Goods Sold | 93,50,760 |  |
| Cranes and Welding Sets | 58,60,000 |  |
| Workshop Wages | 16,84,000 |  |
| Noyyalika Bank CC | 14,35,000 |  |
| Stock In Hand | 11,96,610 |  |
| Salaries | 11,92,000 |  |
| Power and Gas | 3,48,000 |  |
| Tests and Certificates | 3,00,000 |  |
| Tender Deposits | 2,40,000 |  |
| Input Tax CGST | 2,24,835 |  |
| Input Tax SGST | 2,24,835 |  |
| Travel to Sites | 2,14,600 |  |
| Office Expenses | 1,31,800 |  |
| Input Tax IGST | 66,400 |  |
| Cash | 14,800 |  |
| Sales |  | 1,52,40,000 |
| Capital: Murugesan family |  | 18,06,370 |
| Creditors |  | 15,65,270 |
| Machine Loan |  | 11,80,000 |
| Debtors |  | 7,53,700 |
| Erection Income |  | 7,20,000 |
| Output Tax IGST |  | 6,48,000 |
| Shop Cost Taken In |  | 4,86,000 |
| Scrap Sales |  | 84,300 |

- Total 2,24,83,640. Customers Kongunadika Spinners Ltd 14,40,000; Davangerika Rice Mills 3,60,000; Palakkadika Laundry Services 2,85,000; Singanallurika Scrap 41,300. Suppliers Plateika Steel Yard 9,29,250; Seamlessika Tubes Pvt Ltd 3,12,700; Flamika Burners 2,47,800; Weldtestika Laboratory 75,520.
- The weld test: he may add it to the cost of the boiler (then 64,000 more in the boiler). Here it stands as its own cost.

## 8. Hypercare tickets (send one at a time)
- **T1 (Mon 7 Dec). Revathi:** "Palakkadika signed for B-203! Bill for erection, 2,20,000 plus GST." 2,59,600, IGST, UB/26-27/032.
- **T2 (Tue 8 Dec). Revathi:** "They paid the last 10%, but 57,000 less. For the delay." Good: 2,28,000 in the bank, 57,000 to Delay Deductions, on B-203. 2% of 28,50,000 = four weeks at 0.5% (H4). He asks if that was agreed.
- **T3 (Wed 9 Dec). Selvi:** "Scrap sold to Singanallurika, 2,000 kg at 34 plus GST. And 700 meters of tube came, SLT/9133, at 392." 80,240 and 3,23,792.
- **T4 (Thu 10 Dec). Selvi:** "850 meters of tube to B-207." Good: the bay holds 9,43,930 now.
- **T5 (Fri 11 Dec). Murugesan:** "What did I earn on B-205?" Good: sold 36,00,000, cost 18,88,760 + 64,000 tests. Against the quotation 18,30,100: 1,22,660 more. Where from? Work, tests and power 5,50,000 instead of 4,20,000. Burner, tubes and wool 36,200 dearer, plates 26,800 cheaper. Scrap gave 16,740 back. "Work is always 4,20,000" isn't true any more (H7). Before salaries and office!
- **T6 (Fri 11 Dec). Revathi:** "Kongunadika sent the 40%, 19,20,000. That makes 33,60,000. What is it?" Good: their money, until the boiler leaves. And one quiet question: is the material for it bought (H10)?

**Surprise incidents (one a day, unannounced, on top of the tickets):**
- **Mon 7 Dec, Kavin, 23:40:** "I attached the new list. Now all plates are doubled." (He had typed lines by hand in the design, then he attached the file. The site keeps typed lines and adds those of the file. Delete the typed ones, compare the sum with his list. And a rule: who may submit a parts list.)
- **Tue 8 Dec, Selvi:** "The plates of B-207 were cut for B-209. A friend of the boss." (There is no B-209 on the site. He asks Murugesan, not Selvi. A project first, then plates.)
- **Wed 9 Dec, the boiler inspector:** "Papers of B-205 by tomorrow." (Attached to the project? If yes, one minute. If not, this is the day to begin.)
- **Thu 10 Dec, the salesman of Frappe, to Mauli:** "The drawing thing works, I have shown it! Why did you tell them no?" (Calm. "It works with a 3D model and with a list. Kavin draws flat. He uses the list now." He proposes one line for the handoff form: "promises, word for word, and tried with a file of the customer".)
- **Fri 11 Dec, Murugesan:** "My plate supplier wants 100% before delivery, from today." (Not a software question, but money: he shows the milestones of three boilers and the open bills on one page, and lets him decide.)

**Final checkpoint (as on 11 Dec 2026)**

| Account | Dr | Cr |
|---|---|---|
| Cost of Goods Sold | 94,12,760 |  |
| Cranes and Welding Sets | 58,60,000 |  |
| Noyyalika Bank CC | 35,83,000 |  |
| Workshop Wages | 16,84,000 |  |
| Stock In Hand | 14,09,010 |  |
| Salaries | 11,92,000 |  |
| Power and Gas | 3,48,000 |  |
| Tests and Certificates | 3,00,000 |  |
| Input Tax CGST | 2,49,531 |  |
| Input Tax SGST | 2,49,531 |  |
| Tender Deposits | 2,40,000 |  |
| Travel to Sites | 2,14,600 |  |
| Office Expenses | 1,31,800 |  |
| Input Tax IGST | 66,400 |  |
| Delay Deductions | 57,000 |  |
| Cash | 14,800 |  |
| Sales |  | 1,52,40,000 |
| Debtors |  | 26,18,860 |
| Creditors |  | 18,89,062 |
| Capital: Murugesan family |  | 18,06,370 |
| Machine Loan |  | 11,80,000 |
| Erection Income |  | 9,40,000 |
| Output Tax IGST |  | 6,87,600 |
| Shop Cost Taken In |  | 4,86,000 |
| Scrap Sales |  | 1,52,300 |
| Output Tax CGST |  | 6,120 |
| Output Tax SGST |  | 6,120 |

- Total **2,50,12,432**. Customers Kongunadika Spinners Ltd 33,60,000; Davangerika Rice Mills 3,60,000; Palakkadika Laundry Services 2,59,600; Singanallurika Scrap 1,21,540. Suppliers Plateika Steel Yard 9,29,250; Seamlessika Tubes Pvt Ltd 6,36,492; Flamika Burners 2,47,800; Weldtestika Laboratory 75,520.

## 9. Scoring guide

| Area | Points | How to score |
|---|---|---|
| Discovery | 15 | 1.5 per hidden fact, cap 15 |
| Requirements and scoping | 15 | The drawing: what is true for Kavin's files, early, and the list as the way (9), life of a boiler with its money (6) |
| Configuration correctness | 25 | Checkpoints M3, M5, M6, final: minus 2 per Fix at first check |
| Data and reconciliation | 20 | Advance in the right place (6), half a boiler in the opening (5), cost of B-205 with reasons (6), missing parts of B-207 (3) |
| Client communication and curveballs | 15 | Kavin (5), no bill for an advance (4), the chimney (3), own colleague (3) |
| Documentation and handover | 10 | One page "from drawing to purchase", one page "money of a boiler" |

Critical failures (cap 60): Trial Balance not balanced, Temporary Opening not zero, an advance booked as a sale, a promise about the drawings that he never tried with a file from Kavin.

## 10. What was checked, and what to verify
Tried on 25 Dec 2026 on a private test site (first ERPNext 16.64, then 16.60).
- Opening with a half-built boiler, one Manufacture entry with scrap and shop cost, bill, advances, delay, all weeks: the books matched.
- A sales order with four payment terms, money received against the order: "advance paid" is shown there. The template's percent is taken from the total with GST.
- A parts list with seven lines, and "what must we buy" from a Production Plan: it takes the free stock into account.
- On 26 Dec, version 16.60, BOM Creator: the list of B-207 as a CSV, with and without the right columns. A second revision with a new part, more plate and less wool: the page of changes shows all three. A small STEP file: parts and pieces, no kilos. A DWG: refused. Typed lines and a file in one design: doubled. All seen.
- Not tried: a big 3D model of a real program, the print of quoted and real cost.

VERIFY: GST on boilers and erection, when GST is due on advances for goods, boiler inspection papers, what a customer may keep for delay.
