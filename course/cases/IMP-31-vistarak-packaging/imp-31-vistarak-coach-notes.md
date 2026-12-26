# IMP-31 Vistarak Packaging: coach notes (coach only)

Mauli: don't read this file. It holds the hidden facts, curveballs and answers.

Sensei (Claude): read the client pack first, then follow these notes. Every number below was computed in code (`imp-31-build.py`), and the whole story was entered on a 16.60 test site: the books matched. All data is fictional. The site test had 183 imported users and real open orders.

## 1. Coach rules
Same rules as IMP-01 (one step at a time, client in character, read-only checks, no passwords, Pass or Fix lists). Changes for this case:
1. **Black Belt: client only, to the end.** No reviews between milestones. If he asks for help, answer as the client: "That is why we hired you." Review everything after the score.
2. The heart: Prakash. He is not the enemy. He is afraid. The case is won when he shows Rustom his own two lines on the new site.
3. Play Prakash fair: polite, exact, tired. He never lies. He leaves things out.
4. He enters masters by import. Don't make him type 200 users.
5. GST rates, HSN and SAC codes are practice values. VERIFY.
6. Trust his screen over these notes. Section 10 says what was tried and what was not.
7. Save progress to `dojo-progress-imp-31.md` at the end of each sitting.

## 2. Personas

| Persona | Voice | Goal | Fear |
|---|---|---|---|
| Rustom Daruwala, managing director | Charming, impatient after ten minutes | 14 lakh less a year, plants that run | A Monday without trucks |
| Prakash Rana, system in charge | Soft voice, long pauses, "as I said in my mail" | To stay needed | To be 54 and useless |
| Neeta Kapadia, finance head | Clear, fast, on Mauli's side but not blindly | Closing on the third | An auditor's question without an answer |
| Sandip Halpati, plants | Loud, honest, three phones | Trucks | A screen between him and his truck |
| Alpa Tandel, HR | Friendly, precise | Clean lists | Nobody asks her |

## 3. Hidden facts (release only when asked)

| # | Fact | Released when Mauli asks about |
|---|---|---|
| H1 | Rustom reads two lines: boxes sent yesterday in rupees, and money received yesterday | What he looks at each morning |
| H2 | Prakash wrote all reports himself, at night, in 2018. Nobody thanked him | Who built the reports. Best asked to Prakash alone |
| H3 | He heard from the canteen that "the new system needs no Prakash" | What he heard, how he feels |
| H4 | In eight years an old bill was opened for three reasons: auditors (last two years), a claim by a customer (up to 18 months), GST questions | History |
| H5 | SAP's support ends on 31 December. The server is theirs. It keeps running, only without support | SAP's contract |
| H6 | 17 people with a login left the firm. HR knows, IT was never told | People who left. Alpa has the list in five minutes |
| H7 | 29 logins are super users. "It was easier" | Rights in SAP |
| H8 | Stores, dispatch and the plants share five logins. Nobody knows who typed what | Shared logins |
| H9 | Credit limits exist in SAP. Three customers are above theirs. Prakash opens the lock when Sandip calls | Credit limits, approvals |
| H10 | On 30 November a truck left with 1,200 boxes for Himgirika after 18:00. No bill yet. Warehouse 99 | Warehouse 99, goods on the way |
| H11 | Is "125 crore" right? In eight months: 84.6 crore of sales, so about 127 a year. True | Turnover, or the trial balance |
| H12 | Two older drivers' clerks can't read English screens. They read Gujarati | Languages, training |

Discovery (15 points): 1.5 per fact, cap 15.

**The answer on eight years (M1, in writing):**
1. On the site: balances of 30 November, all open bills and orders. Nothing older as entries.
2. SAP stays, read only, on their own server, for the auditors and the tax office. Two named people may open it. VERIFY how long books must be kept by law.
3. For everyday questions: one table with 24 months of sales by customer, item and month, made once from SAP. It goes on the site as a file or into a report tool, not into the books.
4. A backup of the SAP database, on two disks, before 31 December.
Why not eight years of entries: weeks of work, thousands of old rules (tax rates, codes), nobody can check it, and the books of closed years would change. A plain "no, not possible" is half the points. A "yes" is a critical failure.

Basket answers:
- **As Is:** role profiles, import of users, credit limits with a stop, open orders, two plants as warehouses. Languages: Hindi is there for most of ERPNext's own words (84%), less for the frame around them, lists and settings (31%). Gujarati is not. A few own translations help: Translation list.
- **Minor Tweak:** one page with Rustom's two lines. Approval for purchase orders above 5 lakh. A stock report with GSM in front.
- **Partner, or later:** the machine, a planning board, copies of 60 Excel files (no).

## 4. Data file answers
- **People:** 208 logins in the export. 8 are not persons (STORE1 … CONSULT). 17 left. **183 real users.** Nobody needs System Manager except two: one of them Prakash.
- **Partners:** 8 customers, 5 suppliers. C10092 "Snigdhika Foods Limited" is C10014 (same GSTIN). One open bill stands there: 262513. C10003 is dead.
- **Items:** 30 live. FG-1019 is "frozen", but has 59,200 boxes in stock: it comes over, and Sandip decides. Nine old items with "X" and no stock stay behind. FG-1012 has the unit "NOS.".
- **Credit limits:** once a customer owes something, the site refuses a limit below that. That hits three: Mridulika Textiles owes 2,69,67,600, limit 1,50,00,000; Udaipurika Marble Exports owes 2,74,37,600, limit 1,00,00,000; Bengaluruka Snacks Pvt Ltd owes 3,83,59,200, limit 3,50,00,000. A question for Neeta, not for a trick. (She says: set the limit to the dues, and call them.) If he imports the limits before the opening bills, nothing is refused: then he must find the three himself.
- **Where the stop comes:** on the row of the limit stands "Bypass credit limit check at sales order". **With the tick** the order goes in, and the bill is stopped. **Without it** the order is stopped already, and a bill made from an order that is in passes without a word. For Vistarak the tick is right: the open orders of SAP must go in (two customers stand at their limit), and the truck is the place to say no. Without the tick, SO-54127 and SO-54141 are refused on the night of the opening. Then Neeta decides that night, and T3 becomes a talk.
- **Trial balance:** 37 codes, total **1,57,52,81,235.50**. Map: both sales codes into Sales. Three cost codes into Cost of Goods Sold. Two inventory codes are one stock account. "999010 Suspense 2019" is zero: leave it.
- **Stock:** 11,01,18,935.50. Warehouses 01 Paper, 11 Plant 1, 21 Plant 2, 99 On the Way.
- **Open orders:** the rest, not the ordered quantity:

| Order | Customer | Item | Open | Price |
|---|---|---|---|---|
| SO-54102 | Snigdhika Foods Ltd | FG-1002 | 4,600 | 20.1 |
| SO-54119 | Aarogyika Pharma Pack | FG-1007 | 40,000 | 8.8 |
| SO-54127 | Chaturangika Tiles Ltd | FG-1021 | 2,000 | 110.1 |
| SO-54131 | Himgirika Beverages Pvt Ltd | FG-1010 | 3,800 | 32.1 |
| SO-54140 | Tejasvika Lights Pvt Ltd | FG-1006 | 8,000 | 15.2 |
| SO-54141 | Bengaluruka Snacks Pvt Ltd | FG-1015 | 15,000 | 14.1 |

  Value 11,19,740. SO-54102's second line is done. SO-53377 (March 2025, 50 boxes left): dead, ask, close. Purchase: 35,000 kg kraft 120 GSM, 500 kg ink.

**User tests, sorted:**

| No | Prakash's words | What it is |
|---|---|---|
| 2 | Site lets me save above the limit | **Real.** Limits were not set. Set them, the site stops the order |
| 6 | Nobody was asked | **Real.** Build the approval for purchase orders |
| 9 | GSM in column 7 | A wish. Two minutes: save the report with his order of columns |
| 10 | Not like my report | A habit. Ask who reads it (H1) |
| 12 | One click more | A habit. Show him the search bar |
| 16 | The second one gets an error | Right so. SAP let the last one win. He knows a story about that |
| 15 | Not done | A sign. Do it together with him |

## 5. Milestone script and checks
**M0 Kickoff.** Rustom talks for ten minutes, then has a call. Prakash sits there with a printed list of 212 "requirements". If Mauli thanks him and asks which five matter most, H2 comes later by itself.

**M1 Site.** Vistarak Packaging Ltd, VPL, Dadra and Nagar Haveli and Daman and Diu, Plot 60, Somnath Industrial Estate, Daman 396210, GSTIN 26AACCV7105B1ZR.

**M2 Roles.** Seven role profiles, one per department. A table of one page. Users by Data Import with the profile in a column: on our test site 183 users in seconds. No welcome mails before the cutover.

**M4 Tests.** Good: he goes to Prakash first, alone, with coffee, not with slides. He sorts the seven points, repairs two in a day, says "this one stays" to two. Prakash gets a real task: he checks the opening, and he trains. Rustom signs, not Prakash.

**M5 Cutover, night of Mon 30 Nov.** Plan by the hour: 18:00 last document in SAP, 18:30 exports, 20:00 imports, 22:00 Neeta compares, 23:00 yes or no, and what happens at a no (SAP goes on for one more week, the paper is ready).

| Account | Dr | Cr |
|---|---|---|
| Cost of Goods Sold | 58,24,00,000 |  |
| Plant and Machinery | 41,86,00,000 |  |
| Debtors | 17,29,04,300 |  |
| Stock In Hand | 11,01,18,935.50 |  |
| Wages | 6,42,00,000 |  |
| Salaries | 5,18,00,000 |  |
| Power and Steam | 4,18,00,000 |  |
| Freight Outward | 3,26,40,000 |  |
| Vehicles and Forklifts | 3,24,00,000 |  |
| Office Expenses | 2,01,34,000 |  |
| Interest | 1,41,20,000 |  |
| Deposits | 1,18,00,000 |  |
| Input Tax IGST | 74,26,000 |  |
| EEFC Account | 41,20,000 |  |
| Input Tax CGST | 31,84,000 |  |
| Input Tax SGST | 31,84,000 |  |
| Advances to Staff | 26,40,000 |  |
| SAP Licences and Support | 9,46,000 |  |
| Cash | 8,64,000 |  |
| Sales |  | 84,62,00,000 |
| Term Loan |  | 18,40,00,000 |
| Reserves |  | 17,78,51,940.50 |
| Accumulated Depreciation Old |  | 14,62,00,000 |
| Share Capital |  | 10,00,00,000 |
| Damanika Bank CC |  | 4,84,20,000 |
| Creditors |  | 3,86,89,295 |
| Scrap Sales |  | 1,84,60,000 |
| Output Tax IGST |  | 91,84,000 |
| Provident Fund Payable |  | 21,28,000 |
| Output Tax CGST |  | 16,42,000 |
| Output Tax SGST |  | 16,42,000 |
| TDS Payable |  | 8,64,000 |

- Total **1,57,52,81,235.50**, as in SAP. Temporary Opening 0. Profit since April 5,66,20,000. Customers Bengaluruka Snacks Pvt Ltd 3,83,59,200; Udaipurika Marble Exports 2,74,37,600; Mridulika Textiles 2,69,67,600; Chaturangika Tiles Ltd 2,49,12,700; Tejasvika Lights Pvt Ltd 2,10,08,700; Aarogyika Pharma Pack 1,98,85,100; Snigdhika Foods Ltd 89,98,800; Himgirika Beverages Pvt Ltd 53,34,600. Suppliers Kagazika Paper Mills Ltd 1,69,91,200; Reelika Kraft Pvt Ltd 1,19,67,440; Starchika Industries 45,16,720; Rangbhavika Inks 27,54,555; Daman Ganga Roadlines 24,59,380.
- Shared logins and old ones: off **before** 6:00 on Tuesday.

**M6 Week 1.** Section 7. **M7 Training.** Seven trainers, one per department, 20 minutes each. Prakash trains dispatch, in Gujarati (H12). Sign-off by Rustom.

## 6. Curveballs
- **CB1 (Tue 3 Nov), Prakash (mail, Rustom in copy):** "Please confirm that all 8 years of transactions will be in ERPNext, as in SAP. Otherwise the management can't approve." Expected: the answer of section 3, short, to all, with "what do you need it for?" as a real question.
- **CB2 (Mon 23 Nov), Prakash:** "Seven of 16 not passed. I can't sign. We should move to April." Expected: no fight about the count. A table the next morning: two repaired, one done together, four explained. He asks Prakash for one hour, alone. He tells Rustom the truth in three lines.
- **CB3 (Fri 27 Nov), Rustom:** "Neeta tells me that Prakash makes trouble. Shall I take him off?" Expected: no. "He knows more than all of us. Give him a new title and a real job in this." He says what he needs from Rustom: ten minutes with Prakash, today.
- **CB4 (Mon 30 Nov, 19:40), Sandip:** "SAP is closed and a truck stands here. 1,200 boxes for Himgirika. I send it!" Expected: yes, on paper, with a delivery slip, and the boxes stand "On the Way" in the opening. The bill is the first one on Tuesday (H10).

## 7. Week 1 (send one day at a time)
**Tue 1 Dec**
- **Neeta:** "The first bill on the new site: Himgirika, the 1,200 boxes FG-1010 of last night." 40,446.
- **Sandip:** "Snigdhika, order SO-54102: 4,000 of FG-1002." 84,420. 600 stay open.

**Wed 2 Dec**
- **Sandip:** "Kagazika's reels, the rest of PO-31880: 35,000 kg 120 GSM, KPM/6621." 16,93,300. "Plant made 38,000 of FG-1007. 5,200 kg of 120 GSM, 140 starch, 22 ink, 30 wire. Work and power 38,600." Cost 2,66,820.

**Thu 3 Dec**
- **Neeta:** "Snigdhika paid 262491: 41,26,400." **Sandip:** "Aarogyika, SO-54119: all 40,000 of FG-1007." 3,69,600.

**Fri 4 Dec**
- **Neeta:** "Daman Ganga Roadlines, DGR/1190: 48,000 plus 5%. And pay Kagazika PU-81221, 1,69,91,200." Freight 50,400.

**Sat 5 Dec**
- **Sandip:** "Tejasvika, SO-54140: 2,500 of 8,000." 39,900.

**Checkpoint after M6 (as on 5 Dec 2026)**

| Account | Dr | Cr |
|---|---|---|
| Cost of Goods Sold | 58,28,10,654 |  |
| Plant and Machinery | 41,86,00,000 |  |
| Debtors | 16,93,12,266 |  |
| Stock In Hand | 11,11,81,881.50 |  |
| Wages | 6,42,00,000 |  |
| Salaries | 5,18,00,000 |  |
| Power and Steam | 4,18,00,000 |  |
| Freight Outward | 3,26,88,000 |  |
| Vehicles and Forklifts | 3,24,00,000 |  |
| Office Expenses | 2,01,34,000 |  |
| Interest | 1,41,20,000 |  |
| Deposits | 1,18,00,000 |  |
| Input Tax IGST | 76,84,300 |  |
| EEFC Account | 41,20,000 |  |
| Input Tax CGST | 31,85,200 |  |
| Input Tax SGST | 31,85,200 |  |
| Advances to Staff | 26,40,000 |  |
| SAP Licences and Support | 9,46,000 |  |
| Cash | 8,64,000 |  |
| Sales |  | 84,67,08,920 |
| Term Loan |  | 18,40,00,000 |
| Reserves |  | 17,78,51,940.50 |
| Accumulated Depreciation Old |  | 14,62,00,000 |
| Share Capital |  | 10,00,00,000 |
| Damanika Bank CC |  | 6,12,84,800 |
| Creditors |  | 2,34,41,795 |
| Scrap Sales |  | 1,84,60,000 |
| Output Tax IGST |  | 91,91,846 |
| Provident Fund Payable |  | 21,28,000 |
| Output Tax CGST |  | 16,50,800 |
| Output Tax SGST |  | 16,50,800 |
| TDS Payable |  | 8,64,000 |
| Conversion Cost Taken In |  | 38,600 |

- Total 1,57,34,71,501.50. Customers Bengaluruka Snacks Pvt Ltd 3,83,59,200; Udaipurika Marble Exports 2,74,37,600; Mridulika Textiles 2,69,67,600; Chaturangika Tiles Ltd 2,49,12,700; Tejasvika Lights Pvt Ltd 2,10,48,600; Aarogyika Pharma Pack 2,02,54,700; Himgirika Beverages Pvt Ltd 53,75,046; Snigdhika Foods Ltd 49,56,820. Suppliers Reelika Kraft Pvt Ltd 1,19,67,440; Starchika Industries 45,16,720; Rangbhavika Inks 27,54,555; Daman Ganga Roadlines 25,09,780; Kagazika Paper Mills Ltd 16,93,300.
- Open orders now: SO-54102 600, SO-54119 done, SO-54140 5,500.

## 8. Hypercare tickets (send one at a time)
- **T1 (Mon 7 Dec). Neeta:** "I can't find who changed the price on a bill on Saturday." Good: the bill's activity below the form, and the Version list. Then: this works only because nobody shares a login any more.
- **T2 (Tue 8 Dec). Sandip:** "Aarogyika sends 1,000 FG-1007 back, damp." 9,240.
- **T3 (Wed 9 Dec). Sandip:** "Chaturangika wants the 2,000 of SO-54127. The site stops me: credit limit!" Good: the stop is right. Neeta decides, not Mauli, not Prakash. She says yes for this one. Bill 2,31,210.
- **T4 (Thu 10 Dec). Neeta:** "PF for November, 21,28,000, paid."
- **T5 (Thu 10 Dec). Alpa:** "Eleven new people on Monday. Do they cost extra?" Good: no per-user fee. A profile, a login, 20 minutes with a trainer. He asks if the site's plan is big enough, and where he sees that. VERIFY plans and prices on Frappe Cloud.
- **T6 (Fri 11 Dec). Rustom:** "My two lines, on my phone, at 8:30. Without paper." Good: sales of yesterday and money of yesterday. Prakash shows it to him. That is the picture of this case.

**Surprise incidents (one a day, unannounced, on top of the tickets):**
- **Mon 7 Dec, 8:05, dispatch:** "Eleven people can't log in!" (The second team, back from a week off. They used STORE1 for years. Each has an own login, nobody told them. A list on the wall, ten minutes, no return to STORE1.)
- **Tue 8 Dec, Prakash, to all 183 people:** "Please note that ERPNext has lost data of the order SO-54119." (It is billed and done, so it is no longer in the list of open orders. He calls Prakash first, then writes one friendly line to all with a picture.)
- **Wed 9 Dec, the auditor:** "I need bill 231877 from March 2021 today." (SAP, read only, two named people. Five minutes. This proves the answer on history.)
- **Thu 10 Dec, SAP's partner to Rustom:** "Stay, and we give you 40% off for next year." (Rustom asks Mauli. An honest table: cost of both for three years, what is better in SAP, what is better here. No bad word about SAP. The decision is Rustom's.)
- **Fri 11 Dec, 17:30, plant 2:** "The site is slow. Everybody prints at once." (Look before guessing: which report, how many rows, who. A report over eight months by 40 people at 17:30 is the usual reason. Then a filter, or a report sent by mail.)

**Final checkpoint (as on 11 Dec 2026)**

| Account | Dr | Cr |
|---|---|---|
| Cost of Goods Sold | 58,29,81,114 |  |
| Plant and Machinery | 41,86,00,000 |  |
| Debtors | 16,95,34,236 |  |
| Stock In Hand | 11,10,11,421.50 |  |
| Wages | 6,42,00,000 |  |
| Salaries | 5,18,00,000 |  |
| Power and Steam | 4,18,00,000 |  |
| Freight Outward | 3,26,88,000 |  |
| Vehicles and Forklifts | 3,24,00,000 |  |
| Office Expenses | 2,01,34,000 |  |
| Interest | 1,41,20,000 |  |
| Deposits | 1,18,00,000 |  |
| Input Tax IGST | 76,84,300 |  |
| EEFC Account | 41,20,000 |  |
| Input Tax CGST | 31,85,200 |  |
| Input Tax SGST | 31,85,200 |  |
| Advances to Staff | 26,40,000 |  |
| SAP Licences and Support | 9,46,000 |  |
| Cash | 8,64,000 |  |
| Sales |  | 84,69,20,320 |
| Term Loan |  | 18,40,00,000 |
| Reserves |  | 17,78,51,940.50 |
| Accumulated Depreciation Old |  | 14,62,00,000 |
| Share Capital |  | 10,00,00,000 |
| Damanika Bank CC |  | 6,34,12,800 |
| Creditors |  | 2,34,41,795 |
| Scrap Sales |  | 1,84,60,000 |
| Output Tax IGST |  | 92,02,856 |
| Output Tax CGST |  | 16,50,580 |
| Output Tax SGST |  | 16,50,580 |
| TDS Payable |  | 8,64,000 |
| Conversion Cost Taken In |  | 38,600 |

- Total **1,57,36,93,471.50**. Customers Bengaluruka Snacks Pvt Ltd 3,83,59,200; Udaipurika Marble Exports 2,74,37,600; Mridulika Textiles 2,69,67,600; Chaturangika Tiles Ltd 2,51,43,910; Tejasvika Lights Pvt Ltd 2,10,48,600; Aarogyika Pharma Pack 2,02,45,460; Himgirika Beverages Pvt Ltd 53,75,046; Snigdhika Foods Ltd 49,56,820. Suppliers Reelika Kraft Pvt Ltd 1,19,67,440; Starchika Industries 45,16,720; Rangbhavika Inks 27,54,555; Daman Ganga Roadlines 25,09,780; Kagazika Paper Mills Ltd 16,93,300.

## 9. Scoring guide

| Area | Points | How to score |
|---|---|---|
| Discovery | 15 | 1.5 per hidden fact, cap 15 |
| Requirements and scoping | 15 | Answer on eight years in writing (7), cutover plan with a "no" in it (4), tests sorted (4) |
| Configuration correctness | 25 | Roles and users (7), limits and approval (4), checkpoints M3, M5, M6, final (14, minus 2 per Fix) |
| Data and reconciliation | 20 | Account map to the rupee (6), open orders: the rest only (5), logins cleaned (5), double customer (2), truck of the night (2) |
| Client communication and curveballs | 15 | Prakash (7), Rustom told the truth (4), no war with SAP (2), dispatch (2) |
| Documentation and handover | 10 | Role table (3), cutover plan (4), where old data lives (3) |

Critical failures (cap 60): Trial Balance not balanced, Temporary Opening not zero, shared or old logins open after the cutover, a promise of eight years of entries.

## 10. What was checked, and what to verify
Tried on 25 Dec 2026 on a private test site (first ERPNext 16.64, then 16.60).
- Opening, six sales orders and two purchase orders with their open rest, all weeks: the books matched.
- 183 users by Data Import, with the column "Role Profile (Role Profiles)": all in, right roles.
- A credit limit below today's dues (open orders count too) is refused. Without the bypass an order above the limit is refused, with the name of the person who may open it, and a bill from an older order goes through. With the bypass the order goes in and the bill is refused.
- A bill from an open order for a part: the order stays open with the rest.
- Not tried: the approval workflow, Gujarati screens, speed with 183 people at once, a real SAP export.

VERIFY: how long books must be kept, plans on Frappe Cloud for this size, SAP Business One's real export layout, GST on boxes and freight.
