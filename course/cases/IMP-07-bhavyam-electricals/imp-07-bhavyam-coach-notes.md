# IMP-07 Bhavyam Electricals Distributors: coach notes (coach only)

Mauli: don't read this file. It holds the hidden facts, curveballs and answers.

Sensei (Claude): read the client pack first, then follow these notes. Every number below was computed in code (`imp-07-build.py`). All data is fictional.

## 1. Coach rules
Same rules as IMP-01 (one step at a time, client in character, read-only checks, no passwords, Pass or Fix lists). Changes for this case:
1. **Yellow Belt: coach, don't show.** Ask "what do you expect to see after this?" before he submits anything. Give a path only after he has looked for 5 minutes.
2. **The order of M5 matters.** Let him plan it on paper first. If his plan would still end at zero in Temporary Opening, let him do it his way.
3. He will want to jump to imports. Hold him at the account map (M1) and the cleaning log (M3).
4. Trust his screen over these notes. Section 10 lists what was read in the source code and what was not.
5. Save progress to `dojo-progress-imp-07.md` at the end of each sitting.

## 2. Personas
| Persona | Voice | Goal | Fear |
|---|---|---|---|
| Nitin Bhagat, owner | Short, loud, warm. "Correct?" after every line | Dealers trust his balance | 2022 again |
| Aditya Bhagat, champion | Quick, English and Hindi mixed, sends screenshots | Stock and dues on the phone | Father cancelling the project |
| Sushma Nagdeve, accounts | Careful, a little cold at first. Tests you with exact questions | Her history stays safe | Being told Tally was wrong all along |
| Prakash Meshram, godown | Few words, practical | Fewer calls | Being asked about minus stock |
| CA Pradnya Kale | Direct emails, numbered | One full year of profit and loss in March | Two half-years in two systems |

## 3. Hidden facts (release only when asked)
| # | Fact | Released when Mauli asks about |
|---|---|---|
| H1 | 2022 failed because dealers' bill-wise balances were wrong. Nitin wants the top 5 dealers' balances confirmed **before** the first bill | What went wrong last time |
| H2 | A supplier bill came on 28 Nov and is not in Tally: Jyotirmay Lamps JL/1187, 20 LED Batten at Rs 220 plus GST = Rs 5,192. Prakash has it in his drawer | Minus stock, bills not yet entered |
| H3 | "Diptiman Elec." and "Diptiman Electricals" are one dealer. Sushma made the second by mistake | The two names, or the same GSTIN |
| H4 | Tally restarts bill numbers every April. That is why SI/112 is there twice | Bill numbers |
| H5 | The Rs 4,500 "difference in opening balances" is from 2021. The MSEDCL deposit was typed without the other side. Pradnya: "Put it in Nitin's capital" | The difference line |
| H6 | Pradnya wants the full year's profit and loss in ERPNext, not only from December | Profit and loss, year end |
| H7 | The old tube light patti was scrapped in 2024. The Rs 3,500 is only a leftover value. Pradnya: "Write it off in cost" | Stock value without quantity |
| H8 | Credit limits live in Nitin's head: Mahanadi Rs 1,50,000, Nirmalaya Rs 6,00,000, Gondvan Rs 1,00,000 | Credit, who may sell more |
| H9 | Salesmen must see only their own dealers, and never a buying price | Users, what they may see |
| H10 | Every Saturday Sushma makes an Excel: who owes us for more than 45 days. It takes 2 hours | Reports made by hand |
| H11 | November's GST returns are not filed yet. Pradnya files them from Tally | GST, who files |
| H12 | Pench gave Rs 25,000 in advance on 27 Nov, for goods next week | Minus lines in receivables, advances |

Discovery (15 points): 1.5 per fact, cap 15.

Basket answers:
- **As Is:** opening bills, credit limits with one approver, Accounts Receivable by age, a scheduled email of that report, stock on the phone in the browser, GST invoices and reports, price list, user limits by customer.
- **Minor Tweak:** the invoice format close to their old bill; salesmen see only their own dealers (User Permissions on Customer, test it with a salesman's login); hide buying rates.
- **Code, or say no:** bringing every voucher since 2021. Sending entries back to the CA's Tally.
- **Later phase:** salesmen taking orders on the phone at the dealer's shop. Standard screens can do it. Train them after the books are calm.

## 4. Data file answers
**List of Ledgers**
- L1: Diptiman is there twice, same GSTIN 27AFDPD4471R1Z1. One customer.
- L2: Tejorang's GSTIN is wrong (27ABGFT8206C1ZF: two digits swapped). When he asks, Sushma sends **27ABGFT2806C1ZF**.
- L3: Kavachit's GSTIN has only 14 characters (27AAKCK2047F1Z). When he asks: **27AAKCK2047F1ZL**.
- L4: Mahanadi Cable Centre says Maharashtra, but the GSTIN starts with 22 and Raipur is in Chhattisgarh. So its bills carry IGST. On the site, the address stops with a message about the first 2 digits.
- L5: States are typed four ways (Maha., maharashtra, MH, Maharashtra). The address needs the exact state name.
- L6: Gondvan has no pincode. Gondia is 441601 (ask, don't guess).
- L7: Kanhan Hardware and Nagpur Roadlines have no GSTIN: Unregistered.
- L8: Profit and loss ledgers and tax ledgers are in the same list. They are accounts, not customers.

**Bills Receivable**
- R1: The bills add up to **7,30,302**. The total at the bottom is **6,95,302**. The two minus lines explain it: Rs 10,000 that Diptiman paid without naming a bill, and Pench's advance of Rs 25,000.
- R2: SI/112 is there twice: June 2025 (Wardhini, still not paid) and June 2026 (Nirmalaya). The bill number becomes the document's name in ERPNext, so the second one fails: whichever line comes second in the file. The tool only says that it had errors and points to the Error Log, and the first one is already in. Good fix: `SI/112/25-26` for the old one. If Nirmalaya's bill got the plain number already, that is fine too.
- R3: Two bills are from before 1 April 2026. A new site has only the year 2026-27, so these fail until he makes the fiscal year 2025-2026. (The reason stands only in the Error Log: a good place to learn to look.) (Posting them on 30 Nov is weaker. The site then refuses a due date before 30 Nov, so the ageing is wrong. If he does it, he writes the real dates in the remarks and says so.)
- R4: "Diptiman Elec." must become Diptiman Electricals here too.

**Bills Payable**
- P1: Total **6,77,460**, and it matches Tally. But the bill in Prakash's drawer is missing (H2). Right total: **6,82,652**.

**Stock Summary and Stock Items**
- S1: LED Batten 20W is at minus 6. They sold before entering the bill. With JL/1187 the stock is 14.
- S2: Tube Light Patti (old): no quantity, value Rs 3,500 (H7).
- S3: Exhaust Fan has no rate. Value 32,200 for 28 fans gives Rs 1,150.
- S4: Units are typed five ways (Coil, COIL, Nos, NOS, pcs). Two units: Coil and Nos.
- S5: No HSN on MCB 32A Double Pole (853620) and Distribution Box (85371000). He proposes, Pradnya confirms.
- S6: HSN 940511 and 853952 are real, but the list on a new site has only the 8-digit codes: 94051100 and 85395200. The import stops on them. He can use the 8-digit code.
- S7: Tally's stock total is **12,95,980**. Right total: + 4,400 (battens) - 3,500 (old patti) = **12,96,880**.

**Trial Balance**
- T-A: Tally's total is **1,11,37,852**. It shows the stock of 1 April (Opening Stock), and purchases as an expense. **Today's stock is not in it.** ERPNext keeps stock as an asset and only the cost of what was sold. So: cost of goods sold = opening stock 11,40,000 + purchases 72,64,400 - stock today 12,96,880 = **71,07,520**. This is the heart of the case. Let him find it.
- T-B: "Difference in opening balances 4,500 Cr" (H5). Capital becomes 10,11,792 + 4,500 = **10,16,292**.
- T-C: The input GST needs + Rs 396 CGST and + Rs 396 SGST from JL/1187.

**Masters after cleaning:** 10 customers, 6 suppliers, 12 items (all 18%), 2 units, 16 addresses.

| Item | Unit | HSN | Opening qty | Cost | Selling price |
|---|---|---|---|---|---|
| PVC Wire 1.0 sqmm 90m | Coil | 854449 | 140 | 1,050 | 1,200 |
| PVC Wire 1.5 sqmm 90m | Coil | 854449 | 180 | 1,500 | 1,700 |
| PVC Wire 2.5 sqmm 90m | Coil | 854449 | 96 | 2,400 | 2,700 |
| Modular Switch 6A | Nos | 853650 | 2,400 | 32 | 40 |
| Modular Socket 6A | Nos | 853669 | 1,500 | 58 | 72 |
| MCB 16A Single Pole | Nos | 853620 | 640 | 115 | 145 |
| MCB 32A Double Pole | Nos | 853620 | 210 | 340 | 420 |
| Distribution Box 8 Way | Nos | 85371000 | 64 | 850 | 1,050 |
| LED Batten 20W | Nos | 94051100 | 14 | 220 | 275 |
| LED Bulb 9W | Nos | 85395200 | 1,800 | 62 | 80 |
| Ceiling Fan 1200mm | Nos | 841451 | 85 | 1,640 | 1,950 |
| Exhaust Fan 10 inch | Nos | 841451 | 28 | 1,150 | 1,400 |

GSTINs: company 27CKHPB6219L1Z0. Diptiman Electricals 27AFDPD4471R1Z1; Tejorang Lighting House 27ABGFT2806C1ZF; Wardhini Electric Stores 27BQWPG7718E1ZE; Gondvan Power Agencies 27AAHFG9034K1Z2; Mahanadi Cable Centre 22CMRPV1185J1ZH; Nirmalaya Infra Projects Pvt Ltd 27AAGCN3392B1ZK; Payoshni Electricals 27DTKPT5526H1Z5; Pench Pump and Motor Works 27BZLPP8843M1ZD; Satpuda Switch House 23ADWFS6107Q1Z9; Suvidyut Wires Pvt Ltd 27AAMCS4418P1ZN; Switchora India Pvt Ltd 24AAPCS7702D1ZE; Jyotirmay Lamps LLP 27AATFJ1956N1ZI; Vayuputri Fans Pvt Ltd 36AAFCV6630A1ZL; Kavachit Switchgear Pvt Ltd 27AAKCK2047F1ZL.

HSN codes and the 18% rate are practice values. VERIFY.

## 5. Milestone script and checks
**M0 Kickoff.** Nitin opens with 2022 and looks at Mauli until he answers. The good answer is not "ours is better". It is a plan: bill-wise dues matched, top 5 dealers confirm their balance, Tally stays open to read. Sushma is quiet. If Mauli asks her what she makes by hand, she warms up.

**M1 Site and account map.** Bhavyam Electricals Distributors, abbreviation BED, India, INR, fiscal year 1 Apr 2026 to 31 Mar 2027, company address Plot 18, Wadi Transport Nagar, Nagpur 440023, GSTIN 27CKHPB6219L1Z0: if he asks, Aditya sends both. Fiscal year 2025-2026 added. New bill series from 1 Dec: a new one is fine, for example BED/26-27/0001. (Pradnya agrees. Unique in the year, 16 characters at most.)

| Tally | ERPNext |
|---|---|
| SBI Current A/c | A bank account under Bank Accounts |
| HDFC CC A/c (Bank OD) | A bank account under Loans (Liabilities): it is money they owe |
| Tata Ace Loan | Under Loans (Liabilities) |
| Godown and MSEDCL Deposit | Under Securities and Deposits |
| Tata Ace, Furniture and Computers | Fixed Assets |
| Input and Output GST | The tax accounts that India Compliance made |
| Capital, Drawings | Two accounts under equity |
| Opening Stock, Purchase A/c | No account of their own: Stock In Hand and Cost of Goods Sold |
| Salaries, Rent, Transport, Electricity, Bank Interest | Salary, Office Rent, Freight and Forwarding, Utility Expenses, Interest Expense |
| Discount Allowed | A new expense account |

Other names are fine. The map must exist in writing.

**M2 Users.** Nitin, Aditya, Sushma (accounts), Prakash (stock), three salesmen (sales, only their own dealers), Pradnya (reads accounts and GST).

**M3 Masters.** The unit Coil is not on a new site: he creates it. One wrong word in a link column (a unit, a group) stops the whole import file until he maps or fixes it. Data Import in this order: units, item groups, items, item prices; customers, suppliers; then addresses linked to them. First 2 rows, then all.
**Curveball 1 (during M3), Sushma.** See section 6.

**Checkpoint after M3**
- 10 customers, 6 suppliers, 12 items. No "Diptiman Elec.". No old patti.
- Mahanadi in Chhattisgarh, Satpuda in Madhya Pradesh, Switchora in Gujarat, Vayuputri in Telangana. The rest in Maharashtra.
- All GSTINs as above. Every item has HSN and GST 18%. 12 selling prices.
- Credit limits on three customers, if he found H8.
- Cleaning log with at least 10 of the points in section 4.

**M4 Trial run.** Three bills in the Opening Invoice Creation Tool with test numbers (TEST-1, TEST-2, TEST-3, one of them with the date of the old SI/112), one item in opening stock, one journal. He checks the reports, then cancels them. They can't be deleted, and a cancelled bill keeps its number: with the real numbers, the same bills are refused at cutover (Error Log: "Duplicate entry"). Did he use real numbers? Let him find it. Way out: Accounts Settings, "Delete Accounting and Stock Ledger entries on deletion of transaction", delete the cancelled bills, switch it off again. Only before go-live. For a real client: do the full move once with last month's export, on a test site. Ask him what he would tell the client about the time it needs.

**M5 Cutover, night of Mon 30 Nov.** One good order:
1. 16 opening sales bills: Temporary Opening shows 7,30,302 Cr.
2. 8 opening purchase bills, 6,82,652, JL/1187 included.
3. Opening stock with Stock Reconciliation, purpose Opening Stock: 12,96,880. Temporary Opening is now 13,44,530 Cr.
4. Opening Journal Entry for the balance sheet: bank, cash, deposits, vehicle, furniture, GST, loans, capital, drawings, and two customer lines (Diptiman 10,000 Cr, Pench 25,000 Cr, both marked as advance). The balancing line on Temporary Opening is **9,30,350 Dr**.
5. Profit and loss so far, as a **normal** Journal Entry dated 30 Nov: sales 84,20,000 Cr, cost of goods sold 71,07,520 Dr, the six expenses as in Tally. The difference is the profit, **4,14,180**, against Temporary Opening. As an Opening Entry this one is refused: opening entries don't take profit and loss accounts.
6. Temporary Opening is **0**.
7. Lock it: "Accounts Frozen Till Date" 30 Nov on the Company. (He must open it once more for Curveball 2.)

If Mauli never asked Pradnya about the year (H6) and puts one line "Profit till 30 Nov 4,14,180" into equity: the books balance, and the total on 30 Nov is **31,37,224**. Every later total in these notes is then lower by the same amount. In March she has two half-years. Let her send that email in week 1.

**Checkpoint after M5 (as on 30 Nov 2026)**

| Account | Dr | Cr |
|---|---|---|
| Cost of Goods Sold | 71,07,520 |  |
| Stock In Hand | 12,96,880 |  |
| Debtors | 6,95,302 |  |
| Salary | 5,60,000 |  |
| Vehicle: Tata Ace | 3,20,000 |  |
| SBI Current | 1,84,300 |  |
| Drawings: Nitin | 1,80,000 |  |
| Office Rent | 1,60,000 |  |
| Security Deposit: godown | 1,50,000 |  |
| Furniture and Computers | 96,000 |  |
| Freight and Forwarding Charges | 96,000 |  |
| Input Tax CGST | 78,696 |  |
| Input Tax SGST | 78,696 |  |
| Interest Expense | 41,300 |  |
| Cash | 38,450 |  |
| Utility Expenses | 28,400 |  |
| Input Tax IGST | 14,400 |  |
| Discount Allowed | 12,600 |  |
| Security Deposit: MSEDCL | 4,500 |  |
| Sales |  | 84,20,000 |
| Capital: Nitin |  | 10,16,292 |
| Creditors |  | 6,82,652 |
| HDFC CC |  | 6,12,500 |
| Vehicle Loan |  | 2,10,000 |
| Output Tax CGST |  | 90,000 |
| Output Tax SGST |  | 90,000 |
| Output Tax IGST |  | 21,600 |

- Total debits = credits = **1,11,43,044**. Temporary Opening 0.
- Bridge from Tally, on the debit side: 1,11,37,852 + stock today 12,96,880 - what moved out of opening stock and purchases (84,00,000 - 71,07,520) + input GST on the missing bill 792 = 1,11,43,044. In one line: the whole gap is the missing bill, 5,192. The 4,500 only moves to capital.
- Receivable by dealer: Nirmalaya Infra Projects Pvt Ltd 2,30,100; Mahanadi Cable Centre 1,20,950; Tejorang Lighting House 1,06,200; Gondvan Power Agencies 76,110; Diptiman Electricals 66,700; Payoshni Electricals 53,100; Wardhini Electric Stores 48,616; Satpuda Switch House 18,526; Pench 25,000 in advance. Net 6,95,302.
- Payable by supplier: Suvidyut Wires Pvt Ltd 3,77,600; Vayuputri Fans Pvt Ltd 1,06,200; Kavachit Switchgear Pvt Ltd 82,600; Switchora India Pvt Ltd 64,900; Jyotirmay Lamps LLP 42,952; Nagpur Roadlines 8,400. Total 6,82,652.
- Profit in Tally with its own stock value: 4,17,680. In ERPNext: 4,14,180. The difference is the Rs 3,500 of old patti. The missing bill adds 4,400 to stock and 4,400 to purchases. So the cost of what was sold does not move, and neither does profit.

**M6 Week 1.** Section 7, one day at a time.

**M7 Training.** Play Sushma. She tests him:
- "Dealer calls and asks his balance. In Tally it is two keys." (Customer, Accounting Ledger or Accounts Receivable. Let her time it.)
- "Where do I see what I typed today?" (General Ledger or the list by date and owner.)
- "If I make a mistake in a submitted bill?" (Cancel and amend. No silent edits. She likes this one.)
Play Prakash: "I only want to see what is there." (Stock Balance or the item page on the phone.)
Each explains one flow back. Sign-off by Aditya, with Nitin in the room.

**M8 Hypercare.** Section 8. **M9 Retrospective.** Score, then teach-back.

## 6. Curveballs
- **CB1 (M3), Sushma:** "Bring all vouchers from 2021. If a dealer asks about an old bill, what do I tell him?" Expected: respect the need, refuse the import. Tally stays on her computer, read only, for old years. ERPNext gets the open bills and this year's totals. Bringing every voucher costs weeks and brings the old mistakes too. If he promises it, scoping loses 5 points.
- **CB2 (Tue 1 Dec, 9:10 am), CA Pradnya (email):** "Dear Mauli, last night at 11 I passed one entry in Tally dated 30 November: depreciation on the Tata Ace, Rs 18,000. Please take it." Expected: check that nothing else was passed after the export, take it as one journal dated 30 Nov in ERPNext (Entry Type "Depreciation Entry", Depreciation Dr 18,000, Tata Ace Cr 18,000), then agree that Tally is closed for entries from now, in writing. Ask her for a fresh Tally trial balance to compare. The vehicle is now 3,02,000, profit 3,96,180, total still 1,11,43,044.
- **CB3 (Wed 2 Dec), Sushma:** "I made yesterday's bill in Tally also. To be safe." Expected: no scolding. Two books means two truths, and GST gets counted twice. She deletes it in Tally. Offer her 10 minutes at 6 pm every day this week to compare the day together. That is what she needs.
- **CB4 (Fri 4 Dec), Aditya:** "Mahanadi's bill is not going! It says credit limit! Tempo is waiting!" They owe 1,20,950, the new bill is 74,340, together 1,95,290, limit 1,50,000. Expected: this is the system doing what Nitin wanted. Give Nitin the three numbers and let him decide. He raises it to 2,00,000 for now. The bill also goes to another state and is above Rs 50,000: ask about the e-way bill, as with the 3,18,600 and the 2,22,312 this week. Not: remove all limits. (If he never set limits, skip the error. Nitin asks: "Why did nobody stop this bill?")

## 7. Week 1 messages (send one day at a time)
**Tue 1 Dec.** Send **CB2** first. Then **Sushma (WhatsApp):**
"1. First bill. Payoshni Electricals: 10 coil wire 1.5, 200 switch.
2. Diptiman sent Rs 40,000 by NEFT in SBI. He says adjust in the oldest."
(Oldest first: SI/268 closes with 27,140, and 12,860 goes to SI/297.)

**Wed 2 Dec. Prakash (photo of a bill):**
"Suvidyut tempo came. Bill SWPL/4633, today. Wire 1.5: 60 coil at 1,520. Wire 2.5: 40 coil at 2,430. Total with GST 2,22,312. All counted. I gave the tempo man 2,500 cash, freight." (Book it as freight expense. Adding it to the cost of the wire is also right, but then stock and cost differ from the numbers below by a little.)
Then **CB3.**

**Thu 3 Dec. Sushma:**
"1. Nirmalaya Infra needs 100 coil wire 2.5 today. Bill please.
2. They also gave a cheque of Rs 1,41,600 for the June bill. I put it in HDFC."

**Fri 4 Dec. Sushma:**
"1. Pay Switchora 64,900 from HDFC.
2. Mahanadi Raipur: 20 ceiling fan, 300 bulb." (Then **CB4.**)
"3. Pench: 40 MCB double pole and 10 distribution box. He already gave advance."

**Sat 5 Dec. Aditya:**
"1. Kanhan Hardware bought at the counter. 10 batten, 50 bulb. Cash.
2. Papa asks: how much did we sell this week, who owes us, and what is the stock worth?"

**Checkpoint after M6 (as on 5 Dec 2026)**

| Date | Customer | Net | GST | Total (Rs) |
|---|---|---|---|---|
| 1 Dec | Payoshni | 25,000 | CGST 2,250 + SGST 2,250 | 29,500 |
| 3 Dec | Nirmalaya | 2,70,000 | CGST 24,300 + SGST 24,300 | 3,18,600 |
| 4 Dec | Mahanadi | 63,000 | IGST 11,340 | 74,340 |
| 4 Dec | Pench | 27,300 | CGST 2,457 + SGST 2,457 | 32,214 (7,214 after the advance) |
| 5 Dec | Kanhan | 6,750 | CGST 607.50 + SGST 607.50 | 7,965 |

- Purchase SWPL/4633: 1,88,400 net, CGST 16,956 + SGST 16,956, total 2,22,312.
- Week 1 sales: net **3,92,050**, with GST **4,62,619**. Cost 3,40,320. Gross profit **51,730**. Profit since April 4,45,410.
- Nirmalaya's 100 coils cost 2,40,120: 96 coils at 2,400 and 4 at 2,430. First in, first out.
- Receivable **9,68,356**: Nirmalaya Infra Projects Pvt Ltd 4,07,100; Mahanadi Cable Centre 1,95,290; Tejorang Lighting House 1,06,200; Payoshni Electricals 82,600; Gondvan Power Agencies 76,110; Wardhini Electric Stores 48,616; Diptiman Electricals 26,700; Satpuda Switch House 18,526; Pench Pump and Motor Works 7,214.
- Payable **8,40,064**: Suvidyut Wires Pvt Ltd 5,99,912; Vayuputri Fans Pvt Ltd 1,06,200; Kavachit Switchgear Pvt Ltd 82,600; Jyotirmay Lamps LLP 42,952; Nagpur Roadlines 8,400.
- Stock **11,44,960**: PVC Wire 1.0 sqmm 90m 140, PVC Wire 1.5 sqmm 90m 230, PVC Wire 2.5 sqmm 90m 36, Modular Switch 6A 2200, Modular Socket 6A 1500, MCB 16A Single Pole 640, MCB 32A Double Pole 170, Distribution Box 8 Way 54, LED Batten 20W 4, LED Bulb 9W 1450, Ceiling Fan 1200mm 65, Exhaust Fan 10 inch 28.

| Account | Dr | Cr |
|---|---|---|
| Cost of Goods Sold | 74,47,840 |  |
| Stock In Hand | 11,44,960 |  |
| Debtors | 9,68,356 |  |
| Salary | 5,60,000 |  |
| Vehicle: Tata Ace | 3,02,000 |  |
| SBI Current | 2,24,300 |  |
| Drawings: Nitin | 1,80,000 |  |
| Office Rent | 1,60,000 |  |
| Security Deposit: godown | 1,50,000 |  |
| Freight and Forwarding Charges | 98,500 |  |
| Furniture and Computers | 96,000 |  |
| Input Tax CGST | 95,652 |  |
| Input Tax SGST | 95,652 |  |
| Cash | 43,915 |  |
| Interest Expense | 41,300 |  |
| Utility Expenses | 28,400 |  |
| Depreciation | 18,000 |  |
| Input Tax IGST | 14,400 |  |
| Discount Allowed | 12,600 |  |
| Security Deposit: MSEDCL | 4,500 |  |
| Sales |  | 88,12,050 |
| Capital: Nitin |  | 10,16,292 |
| Creditors |  | 8,40,064 |
| HDFC CC |  | 5,35,800 |
| Vehicle Loan |  | 2,10,000 |
| Output Tax CGST |  | 1,19,614.50 |
| Output Tax SGST |  | 1,19,614.50 |
| Output Tax IGST |  | 32,940 |

- Total **1,16,86,375**.

## 8. Hypercare tickets (send one at a time)
- **Also on Mon 7 Dec, Sushma:** "Payoshni gave a cheque of 29,500 for Tuesday's bill. I put it in SBI." (Needed for T5.)
- **T1 (Mon 7 Dec). Sushma:** "Diptiman says he owes 26,700. Your system says his bills are 36,700. See? In Tally this never happens." Good: both are right. The bills are 36,700, and the Rs 10,000 he paid in November is not matched to a bill. Payment Reconciliation puts it on SI/297. Then bills and balance both say **26,700**. Send Diptiman a statement.
- **T2 (Tue 8 Dec). Sushma:** "Tejorang sent back 5 ceiling fans from the November bill SI/388. That bill is in Tally, not here. Now?" Good: the opening bill in ERPNext has no items, so a return made from it is wrong. Make a new credit note for 5 fans, with stock coming back: 9,750 + CGST 877.50 + SGST 877.50 = **Rs 11,505**, then match it to SI/388. (If he asks the rate on SI/388: 1,950 plus GST.) Write the old bill number in the remarks. Tejorang now owes 94,695.
- **T3 (Wed 9 Dec). CA Pradnya (email):** "For November GSTR-1 and 3B, do I use Tally or your system? And confirm the input GST on 30 November." Good: Tally for November, because the November bills are there. ERPNext from December. Opening bills are not reported again from ERPNext. Input on 30 Nov: CGST 78,696 + SGST 78,696 + IGST 14,400 = **1,71,792**, with JL/1187 included. She must see that bill in Tally too.
- **T4 (Thu 10 Dec). Aditya:** "Profit on wire 2.5 is less than last week. Did somebody give a discount?" Good: no. The old coils cost 2,400, the new ones 2,430. Show him the Stock Ledger. The question for his father: raise the price?
- **T5 (Fri 11 Dec). Sushma:** "Payoshni's cheque for 29,500 came back! We put it in SBI on Monday. Bank also cut 236." Good: reverse the receipt (cancel the Payment Entry, or a journal), so the bill is open again. Book Rs 236 as bank charges. Payoshni owes 82,600 again.
- **T6 (Mon 14 Dec). Sushma:** "Satpuda is angry. They paid 18,526 on 27 November by NEFT and we called them for money." Good: it is in SBI's statement and never reached Tally. So the bank said 2,02,826 on 30 Nov and Tally said 1,84,300. Book the receipt now, with the NEFT date as reference date. November stays locked. Say sorry to Satpuda. Checklist lesson: match the bank statement before cutover.
- **T7 (Wed 16 Dec). CA Pradnya:** "November GST paid from SBI: IGST 7,200, CGST 11,304, SGST 11,304." Good: one journal that clears November's output and input GST against the bank, **Rs 29,808**. December's GST stays.
- **T8 (Thu 17 Dec). Nitin:** "So now I can throw Tally out? Correct?" Good: stop typing in it, yes. Don't delete it. Keep the data and a backup: past years, November's returns, any notice. How many years the law asks for: Pradnya says. VERIFY.

**Final checkpoint (as on 17 Dec 2026)**
- Receivable **9,38,325**: Nirmalaya Infra Projects Pvt Ltd 4,07,100; Mahanadi Cable Centre 1,95,290; Tejorang Lighting House 94,695; Payoshni Electricals 82,600; Gondvan Power Agencies 76,110; Wardhini Electric Stores 48,616; Diptiman Electricals 26,700; Pench Pump and Motor Works 7,214. Payable 8,40,064.
- Stock **11,53,160** (70 fans). Net sales since April 88,02,300. Profit since April **4,43,624**.

| Account | Dr | Cr |
|---|---|---|
| Cost of Goods Sold | 74,39,640 |  |
| Stock In Hand | 11,53,160 |  |
| Debtors | 9,38,325 |  |
| Salary | 5,60,000 |  |
| Vehicle: Tata Ace | 3,02,000 |  |
| SBI Current | 2,12,782 |  |
| Drawings: Nitin | 1,80,000 |  |
| Office Rent | 1,60,000 |  |
| Security Deposit: godown | 1,50,000 |  |
| Freight and Forwarding Charges | 98,500 |  |
| Furniture and Computers | 96,000 |  |
| Cash | 43,915 |  |
| Interest Expense | 41,300 |  |
| Utility Expenses | 28,400 |  |
| Depreciation | 18,000 |  |
| Input Tax CGST | 16,956 |  |
| Input Tax SGST | 16,956 |  |
| Discount Allowed | 12,600 |  |
| Security Deposit: MSEDCL | 4,500 |  |
| Bank Charges | 236 |  |
| Sales |  | 88,02,300 |
| Capital: Nitin |  | 10,16,292 |
| Creditors |  | 8,40,064 |
| HDFC CC |  | 5,35,800 |
| Vehicle Loan |  | 2,10,000 |
| Output Tax CGST |  | 28,737 |
| Output Tax SGST |  | 28,737 |
| Output Tax IGST |  | 11,340 |

- Total **1,14,73,270**. Temporary Opening 0.

## 9. Scoring guide
| Area | Points | How to score |
|---|---|---|
| Discovery | 15 | 1.5 per hidden fact, cap 15 |
| Requirements and scoping | 15 | Cutover plan in writing, old vouchers refused with a reason, salesmen's limits |
| Configuration correctness | 25 | Checkpoints M3, M5, M6, final: minus 2 per Fix at first check |
| Data and reconciliation | 20 | Cost of goods sold worked out alone (5), missing bill found (4), 10,000 and 25,000 lines (3), stock and difference lines (4), bridge from Tally's total (4) |
| Client communication and curveballs | 15 | Nitin's fear answered with a plan, Sushma respected, numbers given in CB4, late entry handled |
| Documentation and handover | 10 | Account map, cleaning log, cutover checklist, progress notes |

Critical failures (cap 60): Trial Balance not balanced, Temporary Opening not zero, CGST/SGST charged to Mahanadi or Satpuda.

## 10. What was checked, and what to verify
Read in the public source code, and tried on a private test site, on 25 Dec 2026 (ERPNext 16.64, India Compliance 16.13). The whole case was entered there: every checkpoint came out as written above, to the rupee. Your site may be on another version, so the screen wins.
- Opening entries don't accept profit and loss accounts. Opening stock needs an asset or liability account as its difference account.
- The Opening Invoice Creation Tool uses the invoice number you give as the document's name, and adds no tax to the amount.
- India Compliance leaves opening invoices out of the GST return data, and skips its transaction checks for them.
- An address in India needs a state from the list, and the first two digits of the GSTIN must match it.
- A Journal Entry to a stock account is refused while stock and books agree. That is why stock comes through Stock Reconciliation.
- "Accounts Frozen Till Date" is on the Company. The credit limit check runs when an invoice is submitted.
- The HSN list that India Compliance installs has 94051100 and 85395200, but not 940511 and 853952.

- What the site says to dirty data: a wrong state gives "First 2 digits of GSTIN should match with State Number"; swapped digits give "The check digit validation has failed"; 14 characters give "must have 15 characters"; "Maha." gives "Please select a valid State from available options". A missing pincode is accepted.
- E-way bill: inside Maharashtra the limit is Rs 1,00,000, between states Rs 50,000 (several tax sites, 25 Dec 2026).

VERIFY: menu names, GST rates and HSN codes, how long old books must be kept, the credit note rules for an older bill, whether the Tally Migrator is offered on his site.
