# IMP-12 Vajrabandh Hardware: coach notes (coach only)

Mauli: don't read this file. It holds the hidden facts, curveballs and answers.

Sensei (Claude): read the client pack first, then follow these notes. Every number below was computed in code (`imp-12-build.py`), and the whole story was entered on a version 16 test site: the books matched. All data is fictional. The app itself was run on that site: Tally Migrator 1.0.0 (main branch, 26 Sep 2026) on ERPNext 16.64.

## 1. Coach rules
Same rules as IMP-01 (one step at a time, client in character, read-only checks, no passwords, Pass or Fix lists). Changes for this case:
1. **Yellow Belt: coach, don't show.** Give a path only after he has looked for 5 minutes.
2. Yash and the salesman say "one click". Let Mauli feel the pull. Ask before the first run: "What date will the balances get?"
3. The app may be fixed or changed by the time he runs it. Section 10 lists how it behaved on 25 December 2026. His screen wins.
4. He must do the trial run on a throw-away company or site. If he runs it straight on the real one, let him, and let him find the undo.
5. Trust his screen over these notes. Section 10 says what was tried and what was not.
6. Save progress to `dojo-progress-imp-12.md` at the end of each sitting.

## 2. Personas

| Persona | Voice | Goal | Fear |
|---|---|---|---|
| Eknath Dabhade, owner | Slow, dry, exact about money. Remembers dates | His old dues stay old dues | A dealer saying "your computer says I owe nothing old" |
| Yash Dabhade, champion | Fast, YouTube, "bro" | To press the button | Looking foolish in front of his uncle |
| Rukhsana Shaikh, accounts | Polite, tired, precise | Both systems show one number | Being asked to export again and again |
| CA Omkar Jadhav | Short emails | One full year in March | Two sets of GST ledgers |

## 3. Hidden facts (release only when asked)

| # | Fact | Released when Mauli asks about |
|---|---|---|
| H1 | In the first export, "Export closing balance as opening balance" was on **No**. So the file has the balances of 1 April. When he asks what she set, she looks, says sorry, and sends `Master 30 Nov.xml` | The export screen, the date of the balances, a total that does not fit |
| H2 | (Second export only.) "VERULIKA FURNITURE" and "Verulika Furniture Works" are one customer | The two names |
| H3 | Devgirija's right GSTIN: 27AAPFD3308M1Z4 | The GSTIN the app refuses |
| H4 | Satpurika is in Burhanpur, Madhya Pradesh. Rukhsana picked Maharashtra from habit | The state |
| H5 | The hammer has no HSN. CA Omkar: 82052000 | The item without HSN |
| H6 | Padlocks show minus 6 in the shop. Six were carried from the godown and never moved in Tally. The total of 84 is right | The minus in the shop |
| H7 | Omkar wants the full year's profit and loss in ERPNext | Profit and loss, year end |
| H8 | Shop Udhaar (12,450) is one ledger for small neighbours. The names are in Eknath's red book | The customer without bills |
| H9 | Harsulika's 5,900 "On Account" is an old difference. Nobody knows the bill | The gap between bills and balance |
| H10 | Ajivika paid Rs 20,000 in advance on 26 November | The minus line in Bills Receivable |
| H11 | Eknath reads the days column of Bills Receivable every Saturday, with a pen. Over 60 days gets a phone call | Reports he uses |
| H12 | Kailaspati says he will pay the February bill on Wednesday | The oldest bill |

Discovery (15 points): 1.5 per fact, cap 15.

Basket answers:
- **As Is:** two warehouses, two price lists, dues by age, stock per place, GST invoices, advances.
- **Minor Tweak:** the invoice format close to the old bill, a Saturday email with dues over 60 days.
- **Code, or say no:** bringing old vouchers. The app does not do it, and nobody should.
- **Say it plainly:** the tool saves the typing, not the thinking. "One click" is the boxes in the van. Someone must still check what is in them.

## 4. Data file answers
**Which export is right.** Two quick tests: in `Master.xml` the SBI ledger is 88,350, in the Trial Balance it is 2,46,850. And Sales is empty in the first file. The first file is the opening of 1 April.

**What the app's Check step says about `Master 30 Nov.xml`**

| Message | What it is | What to do |
|---|---|---|
| Invalid GSTIN: Devgirija 27AAPFD3038M1Z4 | Two digits swapped (H3) | Type the right one in the box. Without it the customer comes in as Unregistered |
| GSTIN and state to verify, PIN and state to verify: Satpurika | H4 | Set Madhya Pradesh. His bills carry IGST |
| Possible duplicate: Verulika | H2 | The app never merges. Merge in ERPNext after the run: rename one into the other, tick merge |
| Imports without HSN: Claw Hammer | H5 | Type 82052000 |
| Unit "Mtr" | The app turns it into "Metre", and the site has "Meter" | Map it to Meter in the units part of the Check step. If he misses it, the wire mesh fails, and with it Rs 23,000 of stock |

**Tally's Trial Balance** adds up to **49,68,440**. As in IMP-07 it shows the stock of 1 April and all purchases, not today's stock. Cost of goods sold = 3,86,000 + 29,64,000 - 2,48,600 = **31,01,400**. Profit till 30 November: **1,82,800**. ERPNext's total is the same as Tally's here, because no bill is missing.

**GSTINs:** company 27AJKPD6029F1ZC. Kailaspati Infra Pvt Ltd 27AAICK5521D1ZQ; Devgirija Constructions LLP 27AAPFD3308M1Z4; Ajivika Interiors 27BKEPA7714R1ZR; Verulika Furniture Works 27CLNPV2260H1ZO; Harsulika Fabrication 27ADTFH9045Q1Z4; Satpurika Hardware Mart 23AMUPS4417C1ZZ; Lokarth Locks Pvt Ltd 09AABCL8832P1ZT; Sutlavi Fasteners 03AKJFS1196E1ZR; Chikhalika Wire Products 27AAKFC7705L1Z3; Ranjika Tools Agency 27BQXPR5583N1ZG.

**Items (14, all 18%)**

| Item | Unit | HSN | Shop | Godown | Cost | Retail | Contractor |
|---|---|---|---|---|---|---|---|
| Door Hinge SS 4 in | Nos | 830210 | 180 | 420 | 48 | 70 | 62 |
| Mortise Lock Set 7 in | Nos | 830140 | 14 | 36 | 620 | 890 | 810 |
| Padlock 50 mm | Nos | 83011000 | 0 | 84 | 145 | 210 | 190 |
| Tower Bolt 6 in | Nos | 83024900 | 60 | 240 | 66 | 98 | 88 |
| Drawer Channel 18 in | Nos | 83024200 | 25 | 75 | 160 | 235 | 215 |
| Wood Screw 35x8 Box | Box | 73181200 | 45 | 155 | 62 | 95 | 84 |
| Wire Nails 3 in | Kg | 731700 | 40 | 310 | 78 | 105 | 96 |
| Binding Wire 18 G | Kg | 721720 | 25 | 475 | 74 | 98 | 90 |
| GI Wire Mesh 3 ft | Meter | 731449 | 30 | 170 | 115 | 165 | 150 |
| Paint Brush 4 in | Nos | 960340 | 48 | 72 | 55 | 85 | 76 |
| Measuring Tape 5 m | Nos | 901780 | 20 | 40 | 92 | 140 | 125 |
| Claw Hammer 450 g | Nos | 82052000 | 12 | 28 | 185 | 270 | 245 |
| Hacksaw Blade 12 in | Nos | 820291 | 150 | 850 | 14 | 22 | 19 |
| Drill Bit 8 mm | Nos | 82075000 | 40 | 160 | 38 | 60 | 54 |

GST rates, HSN and SAC codes are practice values. VERIFY.

## 5. Milestone script and checks
**M0 Kickoff.** Yash shares his screen with the YouTube video open. Good answer to "one click": "The app carries the masters and the balances of one night. Four things stay with us: the right export, the right date, the profit and loss of this year, and the check against Tally."

**M1 Site and app.** Vajrabandh Hardware, abbreviation VBH, fiscal year 1 Apr 2026 to 31 Mar 2027, address 9 Gulmandi Road, Chhatrapati Sambhajinagar 431001, Maharashtra, GSTIN 27AJKPD6029F1ZC: if he asks, Rukhsana sends both. How to get the app on Frappe Cloud: he asks support or looks in the Marketplace. A public bench takes only Marketplace apps. A private bench can take it from GitHub.

**M3 The right export.** (The day in the file's name is the day of the balances. The story runs a few days ahead here: say so if he asks.) Hand over `Master 30 Nov.xml` only after he asks what was set on the export screen, or shows that the balances don't fit.
**Curveball 1 (during M3), Yash.** See section 6.

**M4 Trial run.** On a second company or site. **Checkpoint after M4:** he has a written list with at least five of these:
1. The date left empty means 1 April, the start of the year. All balances land 8 months early.
2. Income and expense balances are not posted. Their sum stays in Temporary Opening.
3. All bills get the opening date, not their own date. The dues report shows every bill as new.
4. The GST ledgers from Tally come in as their own accounts, next to "Input Tax CGST" and the others that India Compliance uses.
5. Duplicates are shown, never merged.
6. The opening stock: look at its date (see M5).
7. Price levels become price lists. "Standard Selling" stays empty, so new bills need the right list on the customer or the customer group.

**M5 Cutover, night of Mon 30 Nov.** One good order:
1. Run the app with the date **30-11-2026**, "Reuse ERPNext's standard accounts", and the corrections typed in the Check step.
2. **Opening stock.** On 25 Dec 2026 the app had two faults here. With ERPNext 16.64 the run stopped with "Field default_warehouse does not exist on Stock Settings": everything was in, except the stock. And with that repaired, the Stock Reconciliation carried **today's** date, not 30 November. Either way the fix is the same: cancel the wrong one if it is there, and make a Stock Reconciliation (Opening Stock) for 30 November, Shop and Godown, **2,48,600**, by import. If the app is repaired by now: praise him for checking the date anyway.
3. Now the app's own report is green, and Temporary Opening shows **1,82,800** on the credit side. That is not an error. It is the profit so far.
4. A normal Journal Entry on 30 November: sales 38,20,000 Cr, cost of goods sold 31,01,400 Dr, the four expenses as in Tally, and 1,82,800 Dr to Temporary Opening. Now it is **0**.
5. One journal that moves six GST balances from "CGST Input" and so on to the accounts of India Compliance. Then disable the six old ones.
6. Merge the two Verulikas.
7. Dues by age: see T2. The best time to think about it is now.

| Account | Dr | Cr |
|---|---|---|
| Cost of Goods Sold | 31,01,400 |  |
| Salaries | 3,36,000 |  |
| Debtors | 3,16,950 |  |
| Stock In Hand | 2,48,600 |  |
| SBI Current A/c | 2,46,850 |  |
| Drawings: Eknath | 1,60,000 |  |
| Shop Deposit | 1,50,000 |  |
| Shop Rent | 1,44,000 |  |
| Furniture & Racks | 1,18,000 |  |
| Cash | 38,640 |  |
| Freight Inward | 34,200 |  |
| Electricity | 21,600 |  |
| Input Tax CGST | 21,240 |  |
| Input Tax SGST | 21,240 |  |
| Input Tax IGST | 9,720 |  |
| Sales |  | 38,20,000 |
| Capital: Eknath |  | 6,48,600 |
| Bajrika Finance Loan |  | 2,40,000 |
| Creditors |  | 1,92,340 |
| Output Tax CGST |  | 31,500 |
| Output Tax SGST |  | 31,500 |
| Output Tax IGST |  | 4,500 |

- Total **49,68,440**. Temporary Opening 0. (His account names are Tally's names: "Capital - Eknath Dabhade", "Drawings - Eknath". Fine.)
- Receivable: Kailaspati Infra Pvt Ltd 1,29,800; Devgirija Constructions LLP 96,760; Harsulika Fabrication 41,300; Satpurika Hardware Mart 29,500; Verulika Furniture Works 27,140; Ajivika Interiors 20,000; Shop Udhaar 12,450. Net 3,16,950. Payable: Lokarth Locks Pvt Ltd 70,800; Sutlavi Fasteners 53,100; Chikhalika Wire Products 44,840; Ranjika Tools Agency 23,600. Total 1,92,340.

**M6 Week 1.** Section 7. **M7 Training.** Play Rukhsana: "In Tally I press one key and see a dealer. Here?" and "Two CGST accounts. Which one is mine?" (Only one, if he did step 5.) Sign-off by Eknath.

**M8 Hypercare.** Section 8. **M9 Retrospective.** Score, then teach-back.

## 6. Curveballs
- **CB1 (M3), Yash:** "I already ran it last night on the real company. It says Completed. We are done, bro!" (He used the first file and left the date empty.) Expected: no drama. Check two numbers together: bank 88,350 against 2,46,850, and the date 1 April. Then undo: the Migration Log has an undo for a run. (On a site with no other entries that is safe. A fresh company is safer.) And agree who presses the button. If Mauli did it himself, send this as Eknath: "Why does it say I had 88,350 in the bank?"
- **CB2 (Tue 1 Dec), Eknath (phone):** "Your report says nobody owes me older than a month. Kailaspati owes me since FEBRUARY. What did you do with my money?" See T2 for the answer. If Mauli fixed the ages at cutover, skip this and praise him.
- **CB3 (Thu 3 Dec), Yash:** "My friend has a medical shop on Marg. Can we use the same tool for him on Sunday?" Expected: no. It reads a Tally file only. For Marg he needs the sheets and Data Import, as in IMP-10. No promise for Sunday.

## 7. Week 1 messages (send one day at a time)
**Tue 1 Dec. Rukhsana:**
"1. From the godown to the shop: 24 padlock, 10 mortise lock.
2. Kailaspati: 200 hinge, 20 mortise lock, 100 tower bolt. Contractor rate. From the godown.
3. Counter, cash: 5 padlock, 10 paint brush. Retail rate." Then **CB2.**

**Wed 2 Dec. Rukhsana:**
"1. Kailaspati paid the February bill, 47,200, in SBI.
2. Sutlavi bill SF/2188, today: 200 box wood screw at 64, 300 kg nails at 80. Total 43,424. In the godown."

**Thu 3 Dec. Yash:** "Satpurika, Burhanpur: 200 kg binding wire, 80 metre mesh. Contractor rate. Tempo at 4." Then **CB3.**

**Fri 4 Dec. Rukhsana:** "Paid Lokarth 70,800 from SBI."

**Sat 5 Dec. Rukhsana:** "Ajivika took 60 drawer channel and 25 box screw, contractor rate. Use his advance." Then **Eknath:** "Who do I call today?"

**Checkpoint after M6 (as on 5 Dec 2026)**

| Date | Customer | Net | GST | Total (Rs) | Cost |
|---|---|---|---|---|---|
| 1 Dec | Kailaspati | 37,400 | 6,732 | 44,132 | 28,600 |
| 1 Dec | Counter, cash | 1,900 | 342 | 2,242 | 1,275 |
| 3 Dec | Satpurika | 30,000 | IGST 5,400 | 35,400 | 24,000 |
| 5 Dec | Ajivika | 15,000 | 2,700 | 17,700 | 11,150 |

- Week 1: net **84,300**, with GST **99,474**, cost 65,025.
- Receivable: Kailaspati Infra Pvt Ltd 1,26,732; Devgirija Constructions LLP 96,760; Satpurika Hardware Mart 64,900; Harsulika Fabrication 41,300; Verulika Furniture Works 27,140; Shop Udhaar 12,450; Ajivika Interiors 2,300. Ajivika's 2,300 is still in his favour. Payable: Sutlavi Fasteners 96,524; Chikhalika Wire Products 44,840; Ranjika Tools Agency 23,600.
- Who to call: bills over 60 days on 5 December are VH/388 (137 days), VH/511 (79 days) and VH/597 (63 days), together **1,79,360**.

| Account | Dr | Cr |
|---|---|---|
| Cost of Goods Sold | 31,66,425 |  |
| Debtors | 3,66,982 |  |
| Salaries | 3,36,000 |  |
| SBI Current A/c | 2,23,250 |  |
| Stock In Hand | 2,20,375 |  |
| Drawings: Eknath | 1,60,000 |  |
| Shop Deposit | 1,50,000 |  |
| Shop Rent | 1,44,000 |  |
| Furniture & Racks | 1,18,000 |  |
| Cash | 40,882 |  |
| Freight Inward | 34,200 |  |
| Electricity | 21,600 |  |
| Input Tax CGST | 21,240 |  |
| Input Tax SGST | 21,240 |  |
| Input Tax IGST | 16,344 |  |
| Sales |  | 39,04,300 |
| Capital: Eknath |  | 6,48,600 |
| Bajrika Finance Loan |  | 2,40,000 |
| Creditors |  | 1,64,964 |
| Output Tax CGST |  | 36,387 |
| Output Tax SGST |  | 36,387 |
| Output Tax IGST |  | 9,900 |

- Total **50,40,538**.

## 8. Hypercare tickets (send one at a time)
- **T1 (Mon 7 Dec). Rukhsana:** "Kailaspati sent back 2 mortise locks from Tuesday. Wrong side." Good: a return against that bill: 1,620 + GST 291.60, rounded = **Rs 1,912**, stock back in the godown.
- **T2 (Mon 7 Dec). Eknath:** "Every bill says 7 days old. I want the real days, like in Tally." Good: say why: the app gives all bills one date. Then a choice. For 7 open bills the clean way is short: cancel those opening bills, and enter them again with their real dates in the Opening Invoice Creation Tool, with the number changed a little (VH/388-A), because the old number is taken. For 600 bills nobody does that: keep Tally's list of 30 November beside the report until the old bills are paid. The best answer adds: "Next time I decide this before the run." The books don't move by a rupee.
- **T3 (Wed 9 Dec). CA Omkar (email):** "I see CGST Input and Input Tax CGST. Which one do I read for the return? And November?" Good: only the India Compliance accounts from 1 December. If the six balances were not moved, he moves them now. November's return comes from Tally.
- **T4 (Wed 9 Dec). Rukhsana:** "Electricity bill, 2,950, paid from SBI. Which account? I see Electricity and Utility Expenses." Good: one of them, the same one always. The app brought Tally's "Electricity", so use it, and disable the other. Check for more twins: Salary and Salaries, Freight.
- **T5 (Thu 10 Dec). Yash:** "Nails: the screen says 610 kg in the godown. We weighed 604." Good: weigh once more, then a Material Issue of 6 kg to Stock Adjustment: **Rs 468**. With a Stock Reconciliation and no rate typed, the site takes the average rate: Rs 473.90. Both are fine.
- **T6 (Fri 11 Dec). Yash:** "New bills come with rate 0! I pick the hinge, nothing comes." Good: the app made the lists "Retail" and "Contractor". The bill looks in "Standard Selling", which is empty. Set the right list on the customer group, and a default selling list in Selling Settings.

**Final checkpoint (as on 11 Dec 2026)**
- Profit since 1 December **15,477**. Receivable: Kailaspati Infra Pvt Ltd 1,24,820; Devgirija Constructions LLP 96,760; Satpurika Hardware Mart 64,900; Harsulika Fabrication 41,300; Verulika Furniture Works 27,140; Shop Udhaar 12,450; Ajivika Interiors 2,300. Stock 2,21,147.

| Account | Dr | Cr |
|---|---|---|
| Cost of Goods Sold | 31,65,185 |  |
| Debtors | 3,65,070 |  |
| Salaries | 3,36,000 |  |
| Stock In Hand | 2,21,147 |  |
| SBI Current A/c | 2,20,300 |  |
| Drawings: Eknath | 1,60,000 |  |
| Shop Deposit | 1,50,000 |  |
| Shop Rent | 1,44,000 |  |
| Furniture & Racks | 1,18,000 |  |
| Cash | 40,882 |  |
| Freight Inward | 34,200 |  |
| Electricity | 24,550 |  |
| Input Tax CGST | 21,240 |  |
| Input Tax SGST | 21,240 |  |
| Input Tax IGST | 16,344 |  |
| Stock Adjustment | 468 |  |
| Round Off | 0.40 |  |
| Sales |  | 39,02,680 |
| Capital: Eknath |  | 6,48,600 |
| Bajrika Finance Loan |  | 2,40,000 |
| Creditors |  | 1,64,964 |
| Output Tax CGST |  | 36,241.20 |
| Output Tax SGST |  | 36,241.20 |
| Output Tax IGST |  | 9,900 |

- Total **50,38,626.40**.

## 9. Scoring guide

| Area | Points | How to score |
|---|---|---|
| Discovery | 15 | 1.5 per hidden fact, cap 15 |
| Requirements and scoping | 15 | "One click" answered kindly and clearly (5), trial run planned (5), old vouchers refused (5) |
| Configuration correctness | 25 | Checkpoints M4, M5, M6, final: minus 2 per Fix at first check |
| Data and reconciliation | 20 | Wrong export found (5), profit and loss journal (5), stock date checked (4), GST accounts moved (3), ages handled (3) |
| Client communication and curveballs | 15 | Yash not embarrassed, Eknath's call taken seriously, Marg not promised |
| Documentation and handover | 10 | The list of what the app does and leaves, a cutover checklist for the next Tally client |

Critical failures (cap 60): Trial Balance not balanced, Temporary Opening not zero, CGST/SGST on Satpurika.

## 10. What was checked, and what to verify
Tried on 25 Dec 2026 on a private test site: ERPNext 16.64, India Compliance 16.13, Tally Migrator 1.0.0.
- The app reads the masters file: ledgers, bills, stock per godown, price levels, GST rates, HSN. All 14 items, 28 prices, 12 parties and all bills came in.
- Fault 1: "Field default_warehouse does not exist on Stock Settings". ERPNext moved that field to the Company. The run stops before the opening stock.
- Fault 2: the opening Stock Reconciliation gets today's date.
- Both look like small repairs. **A good learner writes them up** (version, steps, message, expected result) and reports them on the app's GitHub page. Give a point under Documentation. First let him search if someone did already.
- An empty opening date means the first day of the fiscal year. The Check step does not warn about it.
- After steps 1 to 6 of M5 the books matched Tally to the rupee, and the week ran without trouble.

VERIFY: how the app reaches a Frappe Cloud site today, whether the two faults are repaired, the undo on his version, GST rates and HSN codes.
