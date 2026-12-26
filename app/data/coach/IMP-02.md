# IMP-02 Rasvanti Kitchenware Traders: coach notes (coach only)

Mauli: don't read this file. It holds the hidden facts, curveballs and answers.

Sensei (Claude): read the client pack first, then follow these notes. Every number below was computed in code (`imp-02-build.py`). All data is fictional.

## 1. Coach rules
Same rules as IMP-01 (one step at a time, client in character, read-only checks, no passwords, Pass or Fix lists). Changes for this case:
1. **White Belt, second case.** M1 and M2: let him try first, help if stuck for 5 minutes. M3 (items, units, taxes) and the first purchase: show one full example, then he does the rest. M6 from Thursday on: ask "where would you look?" before giving a path.
2. After each day of week 1, ask one question: "What did this do to stock? What did it do to the books?" That is the point of the case.
3. Trust his screen over these notes. Section 10 lists what was checked in the source code and what was not.
4. Save progress to `dojo-progress-imp-02.md` at the end of each sitting.

## 2. Personas

| Persona | Voice | Goal | Fear |
|---|---|---|---|
| Devendra Rathore, partner | Fast, warm, market Hindi words ("peti", "nag", "udhaar"), phone calls while driving | Sell fast, never run out | Staff cheating, losing a customer over slow billing |
| Meghna Rathore, partner, champion | Calm, exact, numbered WhatsApp messages, asks "which report shows this?" | Clean GST, no surprises | A notice from the GST department |
| Balram Verma, godown | Short, careful, a little defensive | Fewer calls, no blame | The system "proving" he lost stock |
| CA Vaidehi Joshi | Polite, precise emails, always gives a date | Correct tax types, monthly totals | Cleaning up someone else's mess |

## 3. Hidden facts (release only when asked)

| # | Fact | Released when Mauli asks about |
|---|---|---|
| H1 | GSTIN 23ABGFR7318K1ZZ, regular scheme, from 1 Oct 2026. Vaidehi files the returns. Office: Sanwer Road, Indore 452015 | GST, registration, who files |
| H2 | Two places: Godown (Sanwer Road) and Shop (Siyaganj). All supplier goods arrive at the Godown. Balram sends boxes to the Shop on a scooter | Where stock is kept, movement |
| H3 | A full box gets the box rate. Loose pieces get the piece rate. Even if someone says "10 tawa", that is a full box | Pricing, box and piece |
| H4 | Box size is different for each item (4 to 48 pieces) | Packing, units |
| H5 | Credit: Shrivalli 15 days, Mahakosh 30 days. New parties pay half or a fixed advance, rest on delivery. Shop customers pay at once | Credit, payment terms |
| H6 | Money so far: Devendra put in Rs 8,40,000 and Meghna Rs 5,00,000. They paid a Rs 1,20,000 godown deposit and bought second-hand racks for Rs 60,000. Bank of Baroda has Rs 11,40,000, cash Rs 20,000. Nothing else is spent yet: the first salaries and the rent are due on 10 December | Capital, what is already spent, bank |
| H7 | Dhatukosh gives 30 days. Polyvarna wants full payment on delivery | Supplier terms |
| H8 | "Running low" means 2 boxes or less in the Godown. Then order 5 boxes. For water bottles in the Shop: at 24 pieces, bring one more box | Reorder, stock control |
| H9 | Balram must not see buying prices or profit. The two shop boys only make bills. Vaidehi only reads reports | Who uses it, what they may see |
| H10 | Devendra wants one number every night: what is the stock worth, and who owes us | Reports |
| H11 | Vaidehi uses Tally in her office and asks: "Can your system send entries to my Tally every month?" | Accountant, other software, exports |
| H12 | Devendra saw a barcode scanner in a mall and wants one "next month" | Wishes, hardware |

Discovery (15 points): 1.5 per fact, cap 15.

Basket answers:
- **As Is:** purchase orders, receipts, two warehouses, transfers, box and piece units, item prices per unit, reorder levels, GST for in-state and out-of-state, credit terms, advances, stock balance and receivable reports, barcode field on items.
- **Minor Tweak:** hide buying rates from Balram (a Stock User sees the rate on a receipt and the value in Stock Balance. Hiding it takes permission levels on the rate fields, so test it with his login), a daily email with stock value and dues, barcode labels print format.
- **Code, or check the Marketplace first:** pushing entries into the CA's Tally. Never promise it. Better answer: give Vaidehi her own login (no per-user fee) and the GST reports.
- **Later phase:** barcode scanners. The field is standard. The hardware and labels are a small project of their own.

## 4. Data file answers
**Dhatukosh price list (PDF, 7 rows, 6 real items)**
- D1: HSN is printed with 4 digits (7323, 7615). India Compliance asks for at least 6 by default. Use 732393 (steel) and 761510 (aluminium). Good question to Vaidehi. For a real client the CA confirms the codes.
- D2: Tawa is priced per piece (Rs 380). All others are per box. Per box it is Rs 3,800.
- D3: "SS Bottle 1000 ml" is the same as "S.S. Water Bottle 1 Ltr". One item.
- D4: The plate packing is "4 doz", which is 48.
- D5: "Dents: inform within 24 hours" matters on Wednesday (Curveball 2).

**Polyvarna rate sheet (2 items)**
- V1: The kettle price is old. The small grey note says Rs 5,360 per carton from 1 Nov 2026 (Rs 670 a piece).
- V2: The GSTIN on the sheet is wrong (24AAVFP2497Q1Z9: two digits swapped, the check digit fails). If Mauli asks Meghna, she calls them and sends **24AAVFP2947Q1Z9**.
- V3: A "set" is 6 jars but it is bought and sold as one set. Stock unit is Nos (1 set = 1). Don't count jars.
- V4: Prices are text ("Rs 3,000/- per ctn").

**First order plan**
- F1: Meghna's total is Rs 2,54,000. The right total is **Rs 2,54,800**. The difference is **Rs 800**: 5 kettle boxes at the old price (5 x Rs 160).
- F2: Her item names are nicknames (Dabba set, Paani bottle).
- F3: Selling prices per piece and per box are here. Both are before GST.

**WhatsApp chat**
- W1: Shrivalli's tiffin order was corrected from 2 to 3 boxes, 15 minutes later.
- W2: "10 nag tawa" is one full box, so the box rate applies (H3).
- W3: "1 dozen kettle" is 12 pieces: 1 box of 8 and 4 loose.
- W4: "Thali" is the dinner plate, "dabba set" is the jar set.
- W5: Nandadeep is in Maharashtra (27): IGST.

**Expected items (8)**. Stock unit Nos, second unit Box:

| Item | HSN | GST | Pieces in a box | Buy per piece | Sell per piece | Sell per box |
|---|---|---|---|---|---|---|
| Steel Kadhai 24 cm | 732393 | 5% | 6 | 420 | 560 | 3,240 |
| Steel Tiffin 3 Tier | 732393 | 5% | 12 | 240 | 325 | 3,720 |
| Steel Water Bottle 1 L | 732393 | 5% | 24 | 180 | 250 | 5,760 |
| Steel Dinner Plate 12 in | 732393 | 5% | 48 | 75 | 105 | 4,800 |
| Aluminium Pressure Cooker 5 L | 761510 | 5% | 4 | 1,050 | 1,400 | 5,400 |
| Nonstick Tawa 28 cm | 761510 | 5% | 10 | 380 | 520 | 5,000 |
| Plastic Storage Jar Set of 6 | 392410 | 5% | 20 | 150 | 215 | 4,100 |
| Electric Kettle 1.5 L | 851679 | 18% | 8 | 670 | 900 | 7,000 |

GST rates: utensils and kitchenware went from 12% to 5% on 22 Sep 2025 (CGST rate notification 9/2025; checked in a state tax department's list on 25 Dec 2026). The kettle is an electric appliance: 18%. For a real client the CA confirms each code.

**Parties**

| Party | Type | GSTIN | State | Terms |
|---|---|---|---|---|
| Dhatukosh Utensils Pvt Ltd | Supplier | 23AALCD5526M1ZE | Madhya Pradesh | 30 days |
| Polyvarna Plast LLP | Supplier | 24AAVFP2947Q1Z9 | Gujarat | On delivery |
| Shrivalli Bartan Bhandar | Customer | 23BKTPS6641H1ZN | Madhya Pradesh | 15 days |
| Mahakosh Hotel Supplies LLP | Customer | 23ABKFM3085D1ZF | Madhya Pradesh | 30 days |
| Nandadeep Housewares | Customer | 27CLRPN7752F1ZH | Maharashtra | Advance, rest on delivery |
| Gopal Steel Corner | Customer | Unregistered | Madhya Pradesh | At once |
| Walk-in Customer | Customer | Unregistered | Madhya Pradesh | At once |

## 5. Milestone script and checks
**M0 Kickoff.** Devendra drives and shouts over traffic. Meghna fills the gaps. Devendra leaves after 10 minutes: "Meghna will tell you everything. Just make it fast."

**M1 Site and wizard.** Rasvanti Kitchenware Traders, abbreviation RKT, India, INR, fiscal year 1 Apr 2026 to 31 Mar 2027, GSTIN entered. Company address: Sanwer Road, Indore 452015, Madhya Pradesh.

**M2 Users, roles, warehouses.** Users: Devendra, Meghna, Balram (Stock User only), two shop users (Sales User plus an own role that may bill and take payments: Sales User alone can't open a Sales Invoice, and Accounts User would show them the profit. See the role table in `site-facts.md`), Vaidehi (accounts, read or user). Warehouses: Godown and Shop. The wizard already makes Stores, Work In Progress, Finished Goods and Goods In Transit. Fine to rename Stores to Godown, or add new ones and disable the rest. One clean answer: only the places they use are visible.

**M3 Masters.** Show one item fully: stock unit Nos, Box with conversion factor, HSN, item tax template GST 5%, two item prices (per Nos and per Box), reorder row. Then he does seven.
**Curveball 1 (during M3), Devendra:** "Listen, make two items for everything. Kadhai Box and Kadhai Piece. My boys will not make mistakes then." Good answer: one item, two units. With two items, the stock of a kadhai sits in two places and never adds up when someone opens a box. Offer to show him.

**The reorder job.** The setup wizard switches on "Raise Material Request when stock reaches re-order level". It runs once a day. Stock is zero until Tuesday, so on the first night it would raise requests for everything, and those open requests then hide the real ones later. Ask him: "What will the system do tonight, with zero stock?" Then: untick it in Stock Settings now, and tick it on Saturday 28 Nov after the last bill.

**Checkpoint after M3**
- 8 stock items, stock unit Nos, Box conversion as in the table, 6-digit HSN, kettle at 18%, the rest at 5%.
- 16 selling prices (8 per piece, 8 per box) in Standard Selling, "Valid From" before 23 Nov 2026. (The site puts today's real date there. Then the story orders come up with rate 0, and it lets him submit them.) Buying prices in Standard Buying (kettle Rs 670 a piece or Rs 5,360 a box).
- 2 suppliers, 5 customers, GSTINs and states as above. Polyvarna's GSTIN corrected by asking.
- Reorder rows: Godown level 2 boxes, quantity 5 boxes, type Purchase, for all 8 items (for example bottle 48 and 120). Shop: bottle only, level 24, quantity 24, type Transfer.
- Cleaning log exists.

**M4 Look and dry run.** GST invoice print shows HSN, taxable value, CGST and SGST or IGST, and place of supply. Dry run: buy, receive, move, sell, get paid with a test item and a TEST- series, then cancel it all, the newest first. Submitted documents can't be deleted. Watch the numbering trap from IMP-01.

**M5 Opening, night of Sun 22 Nov.** One opening Journal Entry: Bank of Baroda 11,40,000 Dr; Cash 20,000 Dr; Security Deposit 1,20,000 Dr; Furniture and Fixtures 60,000 Dr; Devendra's capital 8,40,000 Cr; Meghna's capital 5,00,000 Cr. Total **13,40,000**. Two capital accounts, not one. No opening stock: nothing has arrived. (Racks as a proper Asset record is also fine, but not needed.)
**Checkpoint after M5:** the six balances above. Temporary Opening 0.

**M6 Week 1.** Section 7, one day at a time.

**M7 Training.** Play Balram first. He makes mistakes:
- "I moved the boxes to the shop. I told the boys. Done." (Stock Entry, Material Transfer. If it is not in the system, the shop shows zero and cannot bill.)
- He books a receipt for 10 when 9 boxes came. "Bill says 10." (Book what you count, not what the bill says.)
- "Why does it ask Box or Nos? I write 24." (Let him see 24 Box vs 24 Nos on the screen.)
Then Meghna asks: "Which report shows stock value by place? Which shows who owes us? Which one do I send Vaidehi?" (Stock Balance; Accounts Receivable; the GST sales and purchase registers.)
Each must explain one flow back. Sign-off by Meghna.

**M8 Hypercare.** Section 8. **M9 Retrospective.** Score, then teach-back.

## 6. Curveballs
- **CB1 (M3): two items for box and piece.** See M3.
- **CB2 (Wed 25 Nov): dented box.** Balram, voice note: "One box of plates is badly dented. All 48. I called Dhatukosh, they said send it back, they will give credit. What do I do in the system?" Expected: a return against the Purchase Receipt from the Godown (48 Nos), and a debit note against bill DUP/26-27/0918: Rs 3,600 plus GST Rs 180, **Rs 3,780**. Not an edit of the submitted bill. The purchase order may now show 48 plates still to receive: close it, because Dhatukosh gives credit, not a new box. The debit note has "Update Outstanding for Self" ticked, so the bill still shows 2,07,900 as open, with 3,780 lying next to it. Unticking it, or Payment Reconciliation, joins them. If he misses it, let it be: T7 brings it up.
- **CB3 (Sat 28 Nov): the transporter.** Devendra: "Truck for Nashik is standing here. Driver says the bill is above 50 hazaar, he needs an e-way bill. What is this? Do it from your ERPNext now!" Expected: stay calm. The invoice is Rs 68,985, so it needs one. Fastest today: Meghna makes it on the government e-way bill portal with the invoice details, then the number goes into the "e-Waybill No." field on the invoice. Making it directly from ERPNext needs API features switched on in GST Settings and credentials: plan that for next week, don't promise it for now. Without the API, the invoice can download a JSON file for the portal. That is a fine answer too. The truck waits. (Between states the limit is Rs 50,000. Inside Madhya Pradesh it is Rs 1,00,000 for most goods. Checked on several tax sites on 25 Dec 2026. GST Settings has Rs 50,000 by default.)
- **CB4 (Fri 27 Nov): a friend's price.** Devendra: "Give Mahakosh the kettles at Rs 640. He is an old friend." The buying price is Rs 670. Expected: say it plainly, it is below cost, a loss of Rs 30 on each. It is his decision. If he still wants it, it is a discount on the invoice, never a change to the price list. After hearing the number, Devendra says: "No no, then normal price."

## 7. Week 1 messages (send one day at a time)
**Mon 23 Nov. Meghna (WhatsApp):**
"1. Please send both purchase orders today. Dhatukosh and Polyvarna. Use my plan.
2. Put the three orders from the WhatsApp group in the system. Shrivalli wants delivery on Wednesday, Mahakosh on Friday, Nandadeep on Saturday."

**Tue 24 Nov. Balram (WhatsApp):**
"Dhatukosh tempo came. 56 boxes, full count. Bill number DUP/26-27/0918, today's date, total 2,07,900. I paid the unloading boys Rs 1,200 cash."

**Wed 25 Nov.** Send **CB2** first. Then **Balram:**
"Sent to shop: kadhai 1 box, tiffin 1, bottle 2, thali 1, cooker 1, tawa 1." Then **Meghna:** "Shrivalli's order is going now. Please make the bill."

**Thu 26 Nov. Meghna:**
"1. Polyvarna goods came, 15 cartons, all fine. Bill PVP/2211, total Rs 63,124.
2. First shop sale! One kadhai, 2 bottles, 4 plates. Cash."

**Fri 27 Nov. Meghna:**
"1. Mahakosh order is going out. Bill please." (Send **CB4** here.)
"2. I paid Polyvarna in full by NEFT.
3. Nandadeep's Rs 35,000 advance came by NEFT."

**Sat 28 Nov. Meghna:**
"1. Nashik order is ready to go. Bill please." (Then **CB3**.)
"2. Gopal bhai came to the shop. 12 tiffin and 24 bottles. Paid by UPI." (Full boxes, so box rate.)
"3. How much did we sell this week? Who owes us? What is the stock worth, godown and shop?"

**Checkpoint after M6 (as on 28 Nov 2026)**

| Date | Customer | Lines | Net | GST | Total (Rs) |
|---|---|---|---|---|---|
| 25 Nov | Shrivalli | Kadhai 2 boxes, Tiffin 3 boxes, Tawa 1 box | 22,640 | CGST 566 + SGST 566 | 23,772 |
| 26 Nov | Walk-in | Kadhai 1, Bottle 2, Plate 4 pieces | 1,480 | CGST 37 + SGST 37 | 1,554 |
| 27 Nov | Mahakosh | Plate 4 boxes, Cooker 2 boxes, Kettle 1 box + 4 pieces | 40,600 | CGST 1,704 + SGST 1,704 | 44,008 |
| 28 Nov | Nandadeep | Bottle 5 boxes, Jar set 9 boxes | 65,700 | IGST 3,285 | 68,985 |
| 28 Nov | Gopal | Tiffin 1 box, Bottle 1 box | 9,480 | CGST 237 + SGST 237 | 9,954 |

- Week 1 sales: net **1,39,900**; with GST **1,48,273**.
- Purchases: Dhatukosh 1,98,000 net, 2,07,900 total; Polyvarna 56,800 net, IGST 6,324, **63,124** total; debit note 3,780.
- Accounts Receivable **1,01,765**: Mahakosh 44,008; Nandadeep 33,985 (68,985 less the 35,000 advance); Shrivalli 23,772.
- Accounts Payable: Dhatukosh **2,04,120**.
- Bank of Baroda **11,21,830**; Cash **20,354**.
- Stock value **1,46,000**: Godown 1,28,640; Shop 17,360.
- Profit so far **33,500** (sales 1,39,900 less cost 1,05,200 less unloading 1,200).

Stock in pieces:

| Item | Godown | Shop |
|---|---|---|
| Kadhai | 42 | 5 |
| Tiffin | 72 | 0 |
| Bottle | 72 | 22 |
| Plate | 192 | 44 |
| Cooker | 28 | 4 |
| Tawa | 40 | 10 |
| Jar set | 20 | 0 |
| Kettle | 28 | 0 |

- Trial Balance: debits = credits = **16,92,393**. Temporary Opening 0. Stock Received But Not Billed 0.

| Account | Dr | Cr |
|---|---|---|
| Bank of Baroda | 11,21,830 | |
| Cash | 20,354 | |
| Debtors | 1,01,765 | |
| Stock In Hand | 1,46,000 | |
| Security Deposit | 1,20,000 | |
| Furniture and Fixtures | 60,000 | |
| Input Tax CGST, SGST, IGST | 4,860 + 4,860 + 6,324 | |
| Cost of Goods Sold | 1,05,200 | |
| Freight and Forwarding (unloading) | 1,200 | |
| Creditors | | 2,04,120 |
| Output Tax CGST, SGST, IGST | | 2,544 + 2,544 + 3,285 |
| Sales | | 1,39,900 |
| Capital, Devendra and Meghna | | 8,40,000 + 5,00,000 |

- **Reorder:** the jar set (20 in the Godown, level 40) should raise a Purchase Material Request for 100. Bottles in the Shop (22, level 24) should raise a Transfer request for 24. He switches the job on after Saturday's last bill (see M3). It runs once a day with the site's real date, so check the next morning. The site shows the real date on them, not the story date. That is fine.

## 8. Hypercare tickets (send one at a time)
- **T1 (Mon 30 Nov). Balram:** "Shop boys counted. System says 22 bottles. We have 19. I did not take them!" Good: first ask for a recount and look for a sale not billed. Then a Stock Reconciliation for the Shop to 19. Value Rs 540 goes to Stock Adjustment. Tell Balram the count protects him. Bonus: the law gives no GST credit on lost goods (section 17(5)(h) of the CGST Act), so Rs 27 has to go back. He asks Vaidehi for the entry. The numbers below leave it in. Don't just fix the number silently.
- **T2 (Tue 1 Dec). Meghna:** "Shrivalli sent back one box of kadhai, wrong size for them. Balram put it in the godown. They still have not paid. What do I give them?" Good: a sales return and credit note against the invoice: 3,240 + CGST 81 + SGST 81 = **Rs 3,402**, stock back in the Godown.
- **T3 (Wed 2 Dec; send it only after the daily job has made the request). Devendra:** "There is a Material Request for dabba set. Who ordered this without asking me?" Good: nobody ordered. It is a reminder made by his own rule (2 boxes or less). He approves by turning it into a Purchase Order. Polyvarna, 5 boxes, net Rs 15,000. Offer an email when one is made.
- **T4 (Thu 3 Dec). Meghna:** "Shrivalli paid Rs 20,370 by NEFT. Their bill was 23,772. Is that right?" Good: yes, 23,772 less the credit note 3,402. Link the payment and the credit note to the invoice (Payment Entry, Payment Reconciliation if needed) so the balance is 0.
- **T5 (Fri 4 Dec). Shop boy:** "Customer wants 12 tawa. System gives an error and will not make the bill. He is standing here. He pays cash." The message: "2.0 units of Item Nonstick Tawa 28 cm needed in Warehouse Shop". Cause: the Shop has 10. Good: move one box from the Godown first (Material Transfer), then bill 1 box and 2 pieces: 6,040 + GST 302 = **Rs 6,342**, cash. Never switch on "Allow negative stock".
- **T6 (Mon 7 Dec). CA Vaidehi (email):** "Please confirm November GST: output, input and the balance." Answer as on 30 Nov: output **8,373** (CGST 2,544, SGST 2,544, IGST 3,285); input **16,044** (CGST 4,860, SGST 4,860, IGST 6,324); credit left **7,671**. She does the set-off and filing. Show her the reports so she can do it alone in January.
- **T7 (Tue 8 Dec). Meghna:** "Pay Dhatukosh by NEFT. The bill says 2,07,900. Correct?" Good: no, 2,04,120, because of the debit note of 3,780.
- **T8 (Wed 9 Dec). Meghna:** "Nandadeep paid Rs 33,980. Rs 5 short. I don't want to call them for five rupees." Good: Payment Entry of 33,980 and write off Rs 5 in the same entry, so the invoice closes. Due was 33,985.

**Final checkpoint (as on 9 Dec 2026)**
- Accounts Receivable **44,008** (Mahakosh only). Accounts Payable 0.
- Bank of Baroda **9,72,060**; Cash **26,696**.
- Stock value **1,43,420**: Godown 1,27,360; Shop 16,060. Kadhai 48 in the Godown; tawa 30 and 8; bottles 19 in the Shop.
- Output Tax CGST 2,614, SGST 2,614, IGST 3,285. Input Tax unchanged.
- Net sales **1,42,700**; cost of goods sold 1,07,240; stock adjustment 540; write off 5; profit **33,715**.
- Trial Balance: debits = credits = **14,91,213**. Temporary Opening 0.

## 9. Scoring guide

| Area | Points | How to score |
|---|---|---|
| Discovery | 15 | 1.5 per hidden fact, cap 15 |
| Requirements and scoping | 15 | Tally push not promised, barcode in a later phase, one item with two units explained |
| Configuration correctness | 25 | Checkpoints M3, M5, M6, final: minus 2 per Fix at first check |
| Data and reconciliation | 20 | Rs 800 difference explained, kettle price, Polyvarna GSTIN by asking, duplicate bottle, stock and books match |
| Client communication and curveballs | 15 | Two items refused with a reason, truck handled calmly, below-cost price said plainly, Balram not blamed |
| Documentation and handover | 10 | Requirements note, cleaning log, go-live checklist, progress notes |

Critical failures (cap 60): Trial Balance not balanced, Temporary Opening not zero, IGST charged in-state or CGST/SGST charged out-of-state.

## 10. What was checked, and what to verify
Read in the public source code, and tried on a private test site, on 25 Dec 2026 (first ERPNext 16.64, then 16.60). The whole case was entered there: every checkpoint came out as written above, to the rupee. Your site may be on another version, so the screen wins.
- HSN/SAC is required on items you sell, with at least 6 digits by default (GST Settings).
- The setup wizard sets FIFO valuation and switches on automatic Material Requests at the reorder level.
- A request is made when projected quantity is equal to or below the level. Projected counts open orders too, so the numbers can move if he keeps orders open.
- If there is no price for Box, the price per piece times the conversion factor is used. That is why the box prices must be entered.
- Invoice totals round to a whole rupee. All totals here are whole rupees already.
- A supplier invoice number is required on GST purchases by default.
- Negative stock is blocked by default.

- An order or a bill with a rate of 0 can be submitted. The site does not warn.
- The request for jar sets asks for 100 Nos and carries the real date.

The numbers assume one buying price per item, so FIFO and Moving Average give the same result.
