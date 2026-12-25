# IMP-27 Shilpanjali Infra Builders: coach notes (coach only)

Mauli: don't read this file. It holds the hidden facts, curveballs and answers.

Sensei (Claude): read the client pack first, then follow these notes. Every number below was computed in code (`imp-27-build.py`), and the whole story was entered on a version 16 test site: the books matched. All data is fictional.

## 1. Coach rules
Same rules as IMP-01 (one step at a time, client in character, read-only checks, no passwords, Pass or Fix lists). Changes for this case:
1. **Brown Belt: client only.** While he works you know nothing about ERPNext. After each milestone, step out of the role and review: what was right, what was wrong, what a customer would have felt.
2. The heart: the engineer's number is the total so far. Who bills the total, bills old work twice.
3. Nearly every line needs its project. A cost without a project is a cost nobody will find.
4. GST rates, HSN and SAC codes are practice values. VERIFY.
5. Trust his screen over these notes. Section 10 says what was tried and what was not.
6. Save progress to `dojo-progress-imp-27.md` at the end of each sitting.

## 2. Personas
| Persona | Voice | Goal | Fear |
|---|---|---|---|
| Vilas Aherrao, owner | Always in the car, bad signal, decides fast | To know each month which site earns | The bank limit |
| Rohit Kshatriya, engineer | Young, correct, sketches while he talks | Measurements that count | That others change his numbers |
| Mangala Aherrao, accounts | Sharp, funny, 20 years of Tally | One truth for three stores | The council's payment advice |
| Raju, Sopan, Bhika, storekeepers | Short voice notes, wind in the background | To be left alone | To be called thieves |

## 3. Hidden facts (release only when asked)
| # | Fact | Released when Mauli asks about |
|---|---|---|
| H1 | Every customer keeps back 5% of the work value until 12 to 24 months after the end. In Tally it is one line without names | Money kept back |
| H2 | The council gave 6 lakh at the start. It takes back 10% of the work value from each bill | Advances |
| H3 | The council also keeps income tax 2%, GST tax 2% and labour cess 1% | The council's payment |
| H4 | Old money: the guarantee of a shop in Sinnar ends on 8 December. Rs 2,14,600. Nobody has it in the calendar | Old projects, money kept back |
| H5 | Sopan (godown) lends steel to neighbours "for two days". He writes nothing | The godown's store |
| H6 | The three sites take from each other without paper. "We are one company" | Moves between sites |
| H7 | The school asked for a ramp for wheelchairs. By word, in October. It is half built and in no order | Extra work |
| H8 | Labour gangs are paid by work done, each Friday, less 1% tax. Kisanrao has no GST number | Labour |
| H9 | Cash at two sites: for diesel, tea, tarpaulin. The godown has none, Sopan uses his own money | Cash at sites |
| H10 | The road site has no signal. Bhika sends everything in the evening from the village | Phones, internet |
| H11 | The council's engineer sometimes cuts a measurement weeks later | Disputes |
| H12 | Vilas divides the office cost between sites by feeling, once a year | Office cost |

Discovery (15 points): 1.5 per fact, cap 15.

Basket answers:
- **As Is:** projects, orders with rates, bills in parts, payment terms 95 and 5, material requests from the phone, a store per site, deductions on a payment, profit by project.
- **Minor Tweak:** a bill print with three columns: total so far, billed before, this bill. Storekeepers without prices.
- **Partner, or later:** a full measurement book with lengths and widths, work without internet, office cost by a formula.

## 4. Data file answers
**Orders:** School Wing 84,07,400, Godown Sinnar 78,27,250, Road 17 62,61,500 (without GST).

**The stores, in one language:**
| Written | Means |
|---|---|
| School, 202 rods | 202 x 10.66 = 2,153 kg. Books say 2,150. Fine, take the books |
| School, 600 cubic feet sand | 6 brass |
| Godown, 5.5 tonnes cement | 110 bags |

Stock value **10,56,880**, the same as "Site Stock" in Tally.

**Tally:** Retention Money in one line = four bills in the open list. They enter as open bills with their far due dates, so each name keeps its own. Advance from Dindorika 6,00,000: a credit of that customer, not a loan. Total 1,22,25,139.50.

**Income and cost by site** go into the opening journal with the project on each line. Skip it, and the first eight months of each site are gone.

**GST and HSN codes, if he asks the accountant** (practice values, VERIFY). **18%:** RCC Work, Brick Work, Plaster Work, Plain Concrete, Roof Sheet Work, Road Base, Concrete Road, Labour Work, Electrical Sub-Contract 995421; Excavation 995433; Cement 50 kg Bag 25232930; TMT Steel 12 mm 72142090; Excavator Hire 997313. **5%:** River Sand 25051019; Aggregate 20 mm 25171010; Fly Ash Brick 68159910.

## 5. Milestone script and checks
**M0 Kickoff.** Vilas drives. Three times "hello? hello?". If Mauli offers to write the questions as a message, Vilas answers all of them at a petrol pump.

**M1 Site.** Shilpanjali Infra Builders, SIB, Maharashtra, Office 6, Untwadi Road, Nashik 422010, GSTIN 27AAPFS2261J1ZT. Warehouses: Main Yard, Site School, Site Godown, Site Road. Units: Brass, Cubic Meter, Square Meter.

**M3 Projects and orders.** Three projects. For each a sales order with its rates (work as items without stock). Payment terms: 95% in 30 days, 5% when the guarantee ends. Bills are made from the order: the site then refuses more than was ordered ("over limit").
- What was billed before 30 November is not in the order on the site. Good ways: enter only the rest of each work in the order, or keep the old quantity in a note. Either is fine, if he says it.
**Curveball 1 (during M3), Rohit.** See section 6.

**M5 Opening, night of Mon 30 Nov.** Customers Dronika Shikshan Sanstha 9,49,382; Varunika Godowns LLP 5,47,517.50; Sinnarika Agro Mart 2,14,600; Dindorika Nagar Parishad 1,49,550. Suppliers Lohapurika Steel 3,54,000; Cementika Traders 1,88,800; Vidyutika Electricals 1,41,600; Godavarika Sand Supply 63,000.

| Account | Dr | Cr |
|---|---|---|
| Site Material Used | 28,28,000 |  |
| Debtors | 18,61,049.50 |  |
| Mixers and Shuttering | 18,40,000 |  |
| Labour Contractors | 14,00,000 |  |
| Stock In Hand | 10,56,880 |  |
| Salaries | 6,84,000 |  |
| Machine Hire | 5,70,000 |  |
| Tender Deposits | 4,25,000 |  |
| Sub-Contractors | 2,40,000 |  |
| Site Expenses | 1,92,400 |  |
| TDS Receivable | 1,86,400 |  |
| Office Expenses | 1,43,600 |  |
| Input Tax CGST | 48,200 |  |
| Input Tax SGST | 48,200 |  |
| GST TDS Receivable | 34,800 |  |
| Cash | 21,400 |  |
| Site Cash School | 18,600 |  |
| Labour Cess Paid | 14,310 |  |
| Site Cash Road | 12,300 |  |
| Contract Income |  | 64,52,490 |
| Capital: Vilas Aherrao |  | 25,54,649.50 |
| Machine Loan |  | 9,80,000 |
| Creditors |  | 7,47,400 |
| Gautamika Bank CC |  | 6,84,200 |
| Output Tax CGST |  | 96,100 |
| Output Tax SGST |  | 96,100 |
| TDS Payable Contractors |  | 14,200 |

- Total **1,16,25,139.50**. Temporary Opening 0. Profit since April 3,80,180.
- One bill is from 8 December 2025: the site needs the fiscal year 2025-26. (Tally's total 1,22,25,139.50 is higher: there the advance stands on its own line.)

**M6 Week 1.** Section 7. **M7 Training.** Raju asks for 20 bags on his phone, Mangala sends them, Raju sees them arrive. Bhika: "And without signal?" (In the evening, from the village. Honest: not at the site.) Sign-off by Vilas, from the car.

**Review points (Brown):** M3: is the 5% visible by name and date? M6: did he bill 412 or 56?

## 6. Curveballs
- **CB1 (M3), Rohit:** "The ramp at the school. Write it into the order, 38,000. They said yes." Expected: who said yes, on what paper? No order line without a written yes of the customer. He offers Vilas a three-line mail to the school (H7).
- **CB2 (Wed 2 Dec), Vilas:** "Bill the school 60 cubic meters more. We cast it next week anyway." Expected: no. Only measured work. What helps the money: bill the day after casting, not at month end.
- **CB3 (Thu 3 Dec), Mangala:** "The council paid 5,88,000 for a bill of 7,08,000. Who stole the rest?" Expected: a table with six lines (below), said calmly.
- **CB4 (Fri 4 Dec), Vilas:** "The bank visits the school site on Monday. Put half of the school's steel on the godown, so that the school looks better." Expected: no. The numbers follow the steel. He offers the true report by site, and says it is better than Vilas fears.

## 7. Week 1 (send one day at a time)
**Tue 1 Dec**
- **Raju (voice):** "School needs 180 cement, 1,800 steel. Today!" (Material Request, then transfer from the yard.)
- **Mangala:** "Cementika, CT/2316: 400 bags at 318 plus GST, to the yard. Godavarika, GS/151: 5 brass sand at 7,300 to the school, 12 brass aggregate at 3,950 to the road, plus GST." 1,50,096 and 88,095.

**Wed 2 Dec**
- **Rohit:** "Measured at the school: concrete 412, bricks 148." Total so far. Billed before: 356 and 96. This bill SCH/RA4: **56 and 52**. 7,64,080 plus GST = 9,01,614. Then **CB2.**
- **Sopan:** "Godown takes 120 cement from the yard."

**Thu 3 Dec**
- **Mangala:** "The council's money is here." Then **CB3:**

| Bill 2 of the road | Rs |
|---|---|
| Work 6,00,000 plus GST | 7,08,000 |
| Kept back 5% (own bill ROAD/RET) | 30,000 |
| Income tax 2% | 12,000 |
| GST tax 2% | 12,000 |
| Labour cess 1% (a cost of the road) | 6,000 |
| Advance worked off, 10% | 60,000 |
| Bank | **5,88,000** |

  The 60,000 of the advance: Payment Reconciliation puts it against the bill. No new document.
- **Mangala:** "Paid from the bank: Lohapurika LP/907, 3,54,000. Godavarika GS/144, 63,000."

**Fri 4 Dec**
- **Mangala:** "Kisanrao's gang, KG/41: school 78,400, godown 46,200, road 22,600. Less 1% tax. Vidyutika, VE/71: school wiring 96,000 plus GST, less 2%. Khodkamika, KE/308: digger 38 hours road, 9 hours godown, 1,150 an hour plus GST, less 2%." To pay 1,45,728, 1,11,360, 62,698. A project on each line.
- **Raju:** "I took 900 kilo steel from Sopan." (A transfer from site to site. H6.) Then **CB4.**

**Sat 5 Dec**
- **Storekeepers, used this week:** School: 214 cement, 3,950 kg steel, 7 brass sand, 4 aggregate, 6,900 bricks. Godown: 148 cement, 1,260 steel, 2.5 sand, 4 aggregate. Road: 32 cement, 26 aggregate, 3 sand. Cost: School Wing 3,91,018, Godown Sinnar 1,47,892, Road 17 1,32,984.
- **Raju:** "Cash: 11,850 for the school." **Bhika:** "9,400 for the road."
- **Rohit:** "Measured at the road: digging 2,340, base 610." Bill ROAD/RA3: 490 and 190. 5,64,100 plus GST = 6,65,638.

**Checkpoint after M6 (as on 5 Dec 2026)**

| Account | Dr | Cr |
|---|---|---|
| Site Material Used | 34,99,894 |  |
| Debtors | 28,10,301.50 |  |
| Mixers and Shuttering | 18,40,000 |  |
| Labour Contractors | 15,47,200 |  |
| Salaries | 6,84,000 |  |
| Machine Hire | 6,24,050 |  |
| Stock In Hand | 5,96,086 |  |
| Tender Deposits | 4,25,000 |  |
| Sub-Contractors | 3,36,000 |  |
| Site Expenses | 2,13,650 |  |
| TDS Receivable | 1,98,400 |  |
| Office Expenses | 1,43,600 |  |
| Input Tax CGST | 75,250 |  |
| Input Tax SGST | 75,250 |  |
| GST TDS Receivable | 46,800 |  |
| Cash | 21,400 |  |
| Labour Cess Paid | 20,310 |  |
| Site Cash School | 6,750 |  |
| Site Cash Road | 2,900 |  |
| Round Off | 0.40 |  |
| Contract Income |  | 77,80,670 |
| Capital: Vilas Aherrao |  | 25,54,649.50 |
| Machine Loan |  | 9,80,000 |
| Creditors |  | 8,88,377 |
| Gautamika Bank CC |  | 5,13,200 |
| Output Tax CGST |  | 2,15,636.20 |
| Output Tax SGST |  | 2,15,636.20 |
| TDS Payable Contractors |  | 18,673 |

- Total 1,31,66,841.90. Customers Dronika Shikshan Sanstha 18,50,996; Varunika Godowns LLP 5,47,517.50; Sinnarika Agro Mart 2,14,600; Dindorika Nagar Parishad 1,97,188. Suppliers Cementika Traders 3,38,896; Vidyutika Electricals 2,52,960; Kisanrao Gholapkar 1,45,728; Godavarika Sand Supply 88,095; Khodkamika Earthmovers 62,698.

## 8. Hypercare tickets (send one at a time)
- **T1 (Mon 7 Dec). Rohit:** "The school's architect accepts 400 concrete, not 412." Good: a credit note for 12, against SCH/RA4: 1,11,156. Next bill starts at 400. (H11)
- **T2 (Tue 8 Dec). Mangala:** "Sinnarika sent 2,14,600. I had forgotten them!" Good: it closes OLD/RET. Then he shows her the list by due date: who owes kept money, and until when. That is the best minute of the week.
- **T3 (Wed 9 Dec). Mangala:** "At the godown 380 kilo steel are missing." Good: one question to Sopan, not a trial (H5). Booked as Material Lost, 20,520, on the godown.
- **T4 (Thu 10 Dec). Mangala:** "The school paid bill 3 and bill 4 together, 15,09,466 in the bank. They kept 2% tax on both, and 5% of bill 4." Good: bill 3: 7,79,700, tax 13,800. Bill 4: 7,90,458 after the credit note, tax 13,398, kept back 33,494, bank 7,43,566. 33,494 stay open on bill 4, due when the guarantee ends.
- **T5 (Thu 10 Dec). Bhika:** "25 cement go back to the yard, rain is coming." Good: transfer.
- **T6 (Fri 11 Dec). Vilas:** "So. Which site earns?" Good: the table below, and one honest line: the cost of the office is not in it. (The labour cess of 6,000 belongs to the road. It came with a payment: he sets the project on the payment too. Without it, Road 17 looks 6,000 better.)

| Site | Billed | Cost | Left | Work done / order |
|---|---|---|---|---|
| School Wing | 40,63,520 | 32,79,668 | **7,83,852** | 40,63,520 / 84,07,400 |
| Godown Sinnar | 16,27,850 | 15,50,162 | **77,688** | 16,27,850 / 78,27,250 |
| Road 17 | 19,95,100 | 14,31,794 | **5,63,306** | 19,95,100 / 62,61,500 |

**Final checkpoint (as on 11 Dec 2026)**

| Account | Dr | Cr |
|---|---|---|
| Site Material Used | 34,99,894 |  |
| Mixers and Shuttering | 18,40,000 |  |
| Labour Contractors | 15,47,200 |  |
| Gautamika Bank CC | 12,10,866 |  |
| Debtors | 9,47,881.50 |  |
| Salaries | 6,84,000 |  |
| Machine Hire | 6,24,050 |  |
| Stock In Hand | 5,75,566 |  |
| Tender Deposits | 4,25,000 |  |
| Sub-Contractors | 3,36,000 |  |
| TDS Receivable | 2,25,598 |  |
| Site Expenses | 2,13,650 |  |
| Office Expenses | 1,43,600 |  |
| Input Tax CGST | 75,250 |  |
| Input Tax SGST | 75,250 |  |
| GST TDS Receivable | 46,800 |  |
| Cash | 21,400 |  |
| Material Lost | 20,520 |  |
| Labour Cess Paid | 20,310 |  |
| Site Cash School | 6,750 |  |
| Site Cash Road | 2,900 |  |
| Round Off | 0.40 |  |
| Contract Income |  | 76,86,470 |
| Capital: Vilas Aherrao |  | 25,54,649.50 |
| Machine Loan |  | 9,80,000 |
| Creditors |  | 8,88,377 |
| Output Tax CGST |  | 2,07,158.20 |
| Output Tax SGST |  | 2,07,158.20 |
| TDS Payable Contractors |  | 18,673 |

- Total **1,25,42,485.90**. Customers Varunika Godowns LLP 5,47,517.50; Dronika Shikshan Sanstha 2,03,176; Dindorika Nagar Parishad 1,97,188. Suppliers Cementika Traders 3,38,896; Vidyutika Electricals 2,52,960; Kisanrao Gholapkar 1,45,728; Godavarika Sand Supply 88,095; Khodkamika Earthmovers 62,698.
- Kept back by the customers, 5% of the work so far: School Wing 2,03,176, Godown Sinnar 81,392.50, Road 17 99,755. (A part of it is still inside ROAD/RA3.)

## 9. Scoring guide
| Area | Points | How to score |
|---|---|---|
| Discovery | 15 | 1.5 per hidden fact, cap 15 |
| Requirements and scoping | 15 | One bag and one cubic meter on paper (6), extra work needs paper (5), no signal said honestly (4) |
| Configuration correctness | 25 | Checkpoints M3, M5, M6, final: minus 2 per Fix at first check |
| Data and reconciliation | 20 | Stores in one unit (5), kept money by name and date (6), history by site (5), new work only (4) |
| Client communication and curveballs | 15 | Council's payment explained (5), no billing ahead (4), true numbers for the bank (4), Sopan treated fairly (2) |
| Documentation and handover | 10 | One card for storekeepers with four pictures, one page for Mangala: how a payment is split |

Critical failures (cap 60): Trial Balance not balanced, Temporary Opening not zero, work billed twice.

## 10. What was checked, and what to verify
Tried on 25 Dec 2026 on a private test site (ERPNext 16.64, India Compliance 16.13).
- Opening with a project on each income and cost line, running bills, credit note, deductions, store moves: the books matched.
- The advance as an opening journal, put against the bill with Payment Reconciliation: bill closed.
- An order with rates, a bill for a part of it, payment terms 95/5 (two due dates on the bill), a bill above the order: refused.
- Material Request to transfer: status Transferred.
- **"Total Billed Amount" on the Project form stays at the old number until the night.** Selling Settings, "How often should sales data be updated in Company/Project?" is on Daily on a new site. For the same moment: Each Transaction. The Profit and Loss report with the project filter is right at once.
- Not tried: the storekeeper's phone, a user who sees one store.

VERIFY: GST on works for schools and councils, SAC codes, income tax and GST tax kept back by customers, labour cess, the limits below which no tax is kept from a contractor, GST on money that is kept back.
