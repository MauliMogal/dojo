# IMP-10 Arogyadhan Medicals: coach notes (coach only)

Mauli: don't read this file. It holds the hidden facts, curveballs and answers.

Sensei (Claude): read the client pack first, then follow these notes. Every number below was computed in code (`imp-10-build.py`). All data is fictional. The brands are invented. Never give medical advice in this role-play: Rohini is the pharmacist, and she decides what goes to whom.

## 1. Coach rules
Same rules as IMP-01 (one step at a time, client in character, read-only checks, no passwords, Pass or Fix lists). Changes for this case:
1. **Yellow Belt: coach, don't show.** Before M3 ask one question: "What is the smallest thing they sell?" The answer (one tablet) decides the stock unit, and everything after it.
2. Three things on this site are not what he expects: batches are switched off on a new site, batch numbers must be unique across all items, and a batch without a manufacturing date gets today's real date, even an expired one. Let him meet each one. Help after 10 minutes.
3. Trust his screen over these notes. Section 10 lists what was read in the source code and what was not.
4. Save progress to `dojo-progress-imp-10.md` at the end of each sitting.

## 2. Personas

| Persona | Voice | Goal | Fear |
|---|---|---|---|
| Rohini Wagh, owner | Calm, precise, kind. Stops you when a word is wrong | No expired medicine sold or thrown away | A mistake that hurts someone |
| Amol Wagh, purchases | Tired, honest, evening voice notes | Bills that match in 10 minutes | March and the CA |
| Suraj Gaikwad, counter | Fast, short, half sentences | A bill in 20 seconds | A queue |
| CA Nikhil Kasar | Friendly, exact | Stock at cost | MRP in the balance sheet again |

## 3. Hidden facts (release only when asked)

| # | Fact | Released when Mauli asks about |
|---|---|---|
| H1 | "6:5" in Marg means 6 strips and 5 loose tablets | The quantity column |
| H2 | They sell loose tablets all day. The price is the strip price divided by the tablets | Loose sales, units |
| H3 | First to expire goes out first. But for a long course Rohini gives a batch that lasts longer than the course | Batches, which one first |
| H4 | Expired medicine sits in a box under the counter. Sanjivanika takes it back for 3 months after expiry. Aushadhika never does | Expired stock |
| H5 | The minus 2 in CT77 is a typing mistake: Suraj billed CT78 as CT77. On the shelf there are 28 strips, all CT78 | The minus line |
| H6 | "SHAMOLIN-650 TAB" and "SHAMOLIN 650 TAB" are one medicine | The two names |
| H7 | MRP is with GST. They never sell above MRP. Regulars get no discount | Price, MRP |
| H8 | Distributors give free strips: 10 + 1 on some items | Buying, schemes |
| H9 | The bill must show batch, expiry, the shop's drug licence number, and the doctor's name for some medicines. Their own number, if asked: MH-NZ-104417, 104418 (made up) | What must be on the bill |
| H10 | Aushadhika changed the shop and has a new licence. Amol has the paper: MH-NZ-131077, 131078, GSTIN 27CKTPA2958G1ZU | The empty fields for Aushadhika |
| H11 | Kavyanjali Nursing Home and old Mr Kulkarni buy on account. Mr Kulkarni pays once a month | Credit customers |
| H12 | Insuvaan must stay in the fridge. If the light goes for 6 hours, she throws it away | Storage, special items |

Discovery (15 points): 1.5 per fact, cap 15.

Basket answers:
- **As Is:** items with batch and expiry, tablet and strip as two units, picking by expiry, a warehouse for expired stock, free items on a purchase, credit customers, returns to distributors, an expiry report, tracing a batch to its buyers, MRP as a price with GST inside.
- **Minor Tweak:** fields for doctor and patient on the bill, a licence number on supplier and company, a bill format with batch and expiry, a weekly email with what expires in 90 days.
- **Code, or don't promise:** online orders, reading prescriptions, sending anything to the drug office by itself.
- **Ask, don't answer:** which medicines need which register (Schedule H, H1, X). Rohini knows. VERIFY anything legal with her.

## 4. Data file answers
**Batch stock**
- B1: Batch **PB2311** is there twice, on Shamolin and on Amoxivara. Two makers used the same number. In ERPNext a batch number is the name of the record, so the second one fails. Good fix: add a short code to the number, for example `PB2311-AMO`, and the same rule for all batches or only for the double ones. He must write the rule down for Amol.
- B2: Quantities are text, with loose tablets behind the colon (H1). Shamolin SH2409: 6 x 15 + 5 = 95. Telmivaan TV31: 35 x 10 + 2 = 352.
- B3: Packs are typed in many ways (10T, 1x10, 1*10 CAP, 10 TAB, 1x15 TAB). Shamolin has **15** in a strip, all others 10.
- B4: Two lines are expired: Udarex UD097 (10/26) and Telmivaan TV28 (11/26). One is close: Shamolin SH2409 (12/26). Expiry "10/26" means the last day of October.
- B5: Expiry is typed three ways: 08/27, Jan-28, 0427.
- B6: CT77 is at minus 2 (H5).
- B7: No purchase rate anywhere. Amol's list has it for 12 batches and the thermometer. Kasavex (KX9) and Twachaya (TC2) are missing: the CA's rule gives 70% of MRP before GST: 126 / 1.05 x 0.7 = **84**, and 236 / 1.18 x 0.7 = **140**.
- B8: The thermometer has no batch. It is a normal item.
- B9: Twachaya cream is 18%. All others are 5%.

**From MRP to cost.** Marg's total at MRP is **23,826.20**. His quantities at MRP must give the same number, expired lines included: that proves the quantities. At cost, before GST, the same stock is **15,766.80**: shop 15,339.80 and expired box 427. The difference is the shop's margin and the GST inside the MRP.

**Outstanding**
- O1: Bills to pay add up to **64,550**. The credit note CN/44 of 1,470 is listed but **not** taken off the total. Right figure: **63,080**.
- O2: Aushadhika has no licence number and no GSTIN (H10).
- O3: Receivable 9,240: Kavyanjali 7,980, Kulkarni 1,260.

**Right masters.** Stock unit is the tablet, capsule or piece. Strip is a second unit.

| Item | In a strip | HSN | GST | MRP a pack | Selling, one unit, before GST | Cost, one unit |
|---|---|---|---|---|---|---|
| Shamolin 650 Tablet | 15 | 300490 | 5% | 31.50 | 2 | 1.40 |
| Udarex 40 Tablet | 10 | 300490 | 5% | 105 | 10 | 7 |
| Amoxivara 500 Capsule | 10 | 300420 | 5% | 84 | 8 | 5.60 |
| Madhumet 500 SR Tablet | 10 | 300490 | 5% | 42 | 4 | 2.80 |
| Telmivaan 40 Tablet | 10 | 300490 | 5% | 73.50 | 7 | 4.90 |
| Cetrinaya 10 Tablet | 10 | 300490 | 5% | 21 | 2 | 1.40 |
| Kasavex Syrup 100 ml | - | 300490 | 5% | 126 | 120 | 84 |
| Dantkosh Toothpaste 100 g | - | 330610 | 5% | 94.50 | 90 | 66 |
| Pravahi ORS Sachet | - | 300490 | 5% | 21 | 20 | 14 |
| Insuvaan R 10 ml Vial | - | 30043110 | 5% | 168 | 160 | 118 |
| Twachaya Face Cream 50 g | - | 330499 | 18% | 236 | 200 | 140 |
| Tapmitra Thermometer | - | 902519 | 5% | 210 | 200 | 130 |

| Batch | Item | Expires | Units | Where |
|---|---|---|---|---|
| PB2311 | Shamolin 650 Tablet | 31 Aug 2027 | 600 | Shop |
| SH2409 | Shamolin 650 Tablet | 31 Dec 2026 | 95 | Shop |
| UD118 | Udarex 40 Tablet | 31 May 2027 | 220 | Shop |
| UD097 | Udarex 40 Tablet | 31 Oct 2026 | 40 | Expiry Box |
| PB2311 | Amoxivara 500 Capsule | 31 Mar 2027 | 150 | Shop |
| MM552 | Madhumet 500 SR Tablet | 31 Jan 2028 | 600 | Shop |
| TV31 | Telmivaan 40 Tablet | 30 Sep 2027 | 352 | Shop |
| TV28 | Telmivaan 40 Tablet | 30 Nov 2026 | 30 | Expiry Box |
| CT78 | Cetrinaya 10 Tablet | 31 Jul 2027 | 280 | Shop |
| KX9 | Kasavex Syrup 100 ml | 30 Apr 2027 | 24 | Shop |
| DK4 | Dantkosh Toothpaste 100 g | 31 Aug 2028 | 18 | Shop |
| OR12 | Pravahi ORS Sachet | 29 Feb 2028 | 90 | Shop |
| IN6 | Insuvaan R 10 ml Vial | 31 Mar 2027 | 12 | Shop |
| TC2 | Twachaya Face Cream 50 g | 30 Nov 2027 | 10 | Shop |
| none | Tapmitra Thermometer | - | 7 | Shop |

12 items, 11 with batches, 14 batches. GST rates and HSN codes are practice values. VERIFY.

**Parties:** Arogyadhan Medicals 27BNCPW6604L1ZI; Sanjivanika Pharma Distributors 27AAGFS8127R1ZD; Aushadhika Agencies 27CKTPA2958G1ZU; Dhanvira Healthcare LLP 27AASFD7741P1ZI; Kavyanjali Nursing Home 27AAJTK3306E1ZT. V. P. Kulkarni is unregistered. All in Maharashtra.

## 5. Milestone script and checks
**M0 Kickoff.** Rohini serves two customers during the call. Mauli hears her say to one: "Uncle, this one is good only till New Year, I'll give you the other strip." If he picks that up, give him H3 for free.

**M1 Site.** Arogyadhan Medicals, abbreviation AGM, India, INR, fiscal year 1 Apr 2026 to 31 Mar 2027. Address: 7 Gangapur Road, Nashik 422005, Maharashtra. GSTIN 27BNCPW6604L1ZI. If he asks, the client sends both. In Stock Settings: "Activate Serial / Batch No for Item". Without it the batch fields don't show.

**M2 People, places, rules.** Warehouses: Shop and Expiry Box. In Stock Settings: pick batches based on **Expiry**. Suraj may bill, not change prices, not see cost. Amol: purchases and payments.

**M3 Masters.** Tablet, Capsule and Strip are not on a new site: he creates the units he needs. Item: stock unit Tablet (or Nos), Strip with factor 15 or 10, "Has Batch No" and "Has Expiry Date". Prices: MRP with GST inside. So the tax on the till's template is marked as included in the price. One price per tablet is enough; a price per strip is also fine if the two agree.
**Curveball 1 (during M3), Suraj.** See section 6.

**Checkpoint after M3**
- 12 items, Shamolin once, 11 with batch and expiry. Units with the right factor.
- GST 5% on 11 items, 18% on the cream. HSN on all.
- 3 distributors with licence number and GSTIN, 2 credit customers, a walk-in customer.
- Batch rule for double numbers written down. Cleaning log with B1 to B9 and O1 to O3.

**M4 Bill and dry run.** The bill shows batch, expiry, licence number. He sells 4 tablets of a test item, and sees which batch the site picks.

**M5 Opening, night of Sun 6 Dec.** Stock Reconciliation (Opening Stock) with batch and cost per tablet: shop **15,339.80**, Expiry Box 427. **The trap:** if the manufacturing date is empty, the site fills in today's real date. On 16.60 it saves the two expired batches without a word: "made" today, expired months ago. Ask to see a batch: does he notice? (Newer sites refuse them: "Expiry Date must be after Manufacturing Date". After 31 December 2026 the same goes for SH2409.) Good fix: give every batch a manufacturing date, for example one year before expiry, and note that it is an estimate. Better: read it from the strip. Keeping the expired stock out, on a written claim list, is also fine if he tells Amol and the CA. The numbers below have it in the Expiry Box.
Then 4 supplier bills and 3 customer bills as opening invoices, and one Opening Journal Entry for the rest, with CN/44 as a debit line for Sanjivanika. **Capital is the balancing figure: 4,29,236.80.**

| Account | Dr | Cr |
|---|---|---|
| Bank of Maharashtra | 3,12,400 |  |
| Furniture and Fridge | 1,85,000 |  |
| Security Deposit: shop | 75,000 |  |
| Cash | 18,650 |  |
| Stock In Hand | 15,766.80 |  |
| Debtors | 9,240 |  |
| Input Tax CGST | 2,310 |  |
| Input Tax SGST | 2,310 |  |
| Capital: Rohini |  | 4,29,236.80 |
| Bank Loan |  | 1,20,000 |
| Creditors |  | 63,080 |
| Output Tax CGST |  | 4,180 |
| Output Tax SGST |  | 4,180 |

- Total **6,20,676.80**. Temporary Opening 0.

**M6 Week 1.** Section 7, one day at a time.

**M7 Training.** Play Suraj: he stands, he types "sham" and expects the item. "Four tablets. Where do I write four?" Then: "It took the wrong batch!" (It took the one that expires first. Let Mauli explain why that is right.) Then Amol: "Bill has 40 strips and 4 free. Where do I put free?" Each explains one flow back. Sign-off by Rohini.

**M8 Hypercare.** Section 8. **M9 Retrospective.** Score, then teach-back.

## 6. Curveballs
- **CB1 (M3), Suraj:** "Keep strip as the unit. For four tablets I will write 0.4. In Marg I did that." Expected: try it on paper together. A strip of 15: four tablets is 0.2667, and the shelf never again shows a whole number. With the tablet as the unit, "4" is 4 and "2 strips" still works. He agrees when he sees both on the screen.
- **CB2 (Mon 7 Dec), Amol:** "Bill SP/2431 has scheme 40 + 4 on Madhumet. Free strips have no rate. If I leave them out, my stock is short. If I put them, the bill is wrong." Expected: put them in as 4 strips at zero, same batch. The bill stays Rs 3,360. The cost of 44 strips is 1,100, so Rs 2.50 a tablet in this batch, not 2.75.
- **CB3 (Fri 11 Dec), Rohini:** "Stop! The computer gave this lady the strip that ends on 31 December. She keeps it for the whole winter. Give her the August 2027 one." Expected: the site did what it was told (first to expire). The person at the counter can choose another batch on the line: PB2311. Show Suraj how. He must not switch off picking by expiry for everyone.
- **CB4 (Tue 15 Dec): the recall.** A letter from Sanjivanika: "Batch PB2311 of **Amoxivara** is recalled. Stop sale at once. Return all stock for full credit." Expected, in this order: stop it (move it to the Expiry Box, or disable the batch), don't touch Shamolin PB2311, find who got it, call them. The batch history shows one buyer: Kavyanjali, 5 strips, 8 Dec. On the shelf: 100 capsules. See T2 for the entries.

## 7. Week 1 messages (send one day at a time)
**Mon 7 Dec. Suraj:**
"1. 2 strip Shamolin, 1 strip Cetrinaya. Cash.
2. 4 tablet Udarex. UPI.
3. 2 strip Telmivaan, 2 strip Udarex. UPI."
Then **Amol:** "Sanjivanika bill SP/2431, today. Shamolin 100 strips at 21, batch PB2410, expiry 09/28. Madhumet 40 strips at 27.50, batch MM601, expiry 05/28. Plus 4 free. Total 3,360." Then **CB2.**
(Coach only, the 4 free strips: a second Madhumet row, 4 strips, batch MM601, rate 0. **On 16.60 the first save can turn that 0 into 27.50**, because the site has just learned the price from the row above. The bill then shows 3,475.50. Let him find it: the paper says 3,360. Fix: in the draft, type 0 in the rate again and save. Now it stays 0, with 100% discount. Newer sites keep the 0.)

**Tue 8 Dec. Suraj:**
"1. Kavyanjali Nursing Home, on account: 5 strip Amoxivara, 4 Kasavex, 20 Pravahi.
2. 1 Twachaya cream, 2 Dantkosh. UPI."

**Wed 9 Dec. Suraj:**
"1. 2 Insuvaan. Cash.
2. 2 strip Telmivaan, 3 strip Madhumet. UPI." Then **Amol:** "Kavyanjali gave a cheque, 4,830, for the oldest bill. In the bank today."

**Thu 10 Dec. Amol:**
"Pay Sanjivanika for SP/2291 by bank. But they owe me a credit note. So how much?" (18,900 - 1,470 = **17,430**.) Then **Suraj:** "3 strip Cetrinaya, 5 Pravahi. Cash."

**Fri 11 Dec. Suraj:** "4 strip Shamolin. Cash." Then **CB3.** (The final bill takes 60 tablets from PB2311.)

**Sat 12 Dec. Suraj:** "1 thermometer, 1 Kasavex. UPI." Then **Rohini:** "How was the week? Cash, UPI and on account. And what is on my shelf that will expire first?"

**Checkpoint after M6 (as on 12 Dec 2026)**

| Date | Bill | Net | GST | Total | Paid |
|---|---|---|---|---|---|
| 7 Dec | 2 strips Shamolin, 1 strip Cetrinaya | 80 | 4 | 84 | Cash |
| 7 Dec | 4 loose Udarex tablets | 40 | 2 | 42 | UPI |
| 7 Dec | 2 strips Telmivaan, 2 strips Udarex | 340 | 17 | 357 | UPI |
| 8 Dec | Kavyanjali: 5 strips Amoxivara, 4 Kasavex, 20 Pravahi | 1,280 | 64 | 1,344 | Credit |
| 8 Dec | 1 Twachaya cream, 2 Dantkosh | 380 | 45 | 425 | UPI |
| 9 Dec | 2 Insuvaan vials | 320 | 16 | 336 | Cash |
| 9 Dec | 2 strips Telmivaan, 3 strips Madhumet | 260 | 13 | 273 | UPI |
| 10 Dec | 3 strips Cetrinaya, 5 Pravahi | 160 | 8 | 168 | Cash |
| 11 Dec | 4 strips Shamolin, long expiry | 120 | 6 | 126 | Cash |
| 12 Dec | 1 thermometer, 1 Kasavex | 320 | 16 | 336 | UPI |

- Week 1: with GST **3,491**, net **3,300**. UPI 1,433, Cash 714, on account 1,344. Output GST CGST 95.50 + SGST 95.50 (the cream: 18 + 18).
- Which batch: Monday's Shamolin from SH2409 (30 tablets), Friday's from PB2311 (60). Madhumet from MM552, because it expires before MM601.
- Stock **16,648.80**: Shop 16,221.80, Expiry Box 427. Units: Udarex 40 Tablet UD118 196; Insuvaan R 10 ml Vial IN6 10; Dantkosh Toothpaste 100 g DK4 16; Shamolin 650 Tablet PB2311 540; Udarex 40 Tablet UD097 40; Cetrinaya 10 Tablet CT78 240; Tapmitra Thermometer 6; Kasavex Syrup 100 ml KX9 19; Telmivaan 40 Tablet TV31 312; Telmivaan 40 Tablet TV28 30; Twachaya Face Cream 50 g TC2 9; Pravahi ORS Sachet OR12 65; Amoxivara 500 Capsule PB2311 100; Madhumet 500 SR Tablet MM552 570; Shamolin 650 Tablet SH2409 65; Shamolin 650 Tablet PB2410 1500; Madhumet 500 SR Tablet MM601 440.
- Cost of goods sold 2,318. Gross profit **982**.
- Kavyanjali owes 4,494. Sanjivanika is owed 15,960.

| Account | Dr | Cr |
|---|---|---|
| Bank of Maharashtra | 3,01,233 |  |
| Furniture and Fridge | 1,85,000 |  |
| Security Deposit: shop | 75,000 |  |
| Cash | 19,364 |  |
| Stock In Hand | 16,648.80 |  |
| Debtors | 5,754 |  |
| Input Tax CGST | 2,390 |  |
| Input Tax SGST | 2,390 |  |
| Cost of Goods Sold | 2,318 |  |
| Capital: Rohini |  | 4,29,236.80 |
| Bank Loan |  | 1,20,000 |
| Creditors |  | 49,010 |
| Output Tax CGST |  | 4,275.50 |
| Output Tax SGST |  | 4,275.50 |
| Sales |  | 3,300 |

- Total **6,10,097.80**.

## 8. Hypercare tickets (send one at a time)
- **T1 (Mon 14 Dec). Suraj:** "Thursday's man brought back one strip Cetrinaya. Not opened. He wants money." Good: Rohini decides if a strip may go back on the shelf. She says yes this time. A return against Thursday's bill: 10 tablets, **Rs 21** in cash, batch CT78 back in stock.
- **T2 (Tue 15 Dec). Rohini:** send **CB4**, then: "I called Kavyanjali. All 5 strips are unopened and coming back today. What do we do in the system?" Good: Kavyanjali returns all 5 strips: credit note **Rs 420**. Then all 15 strips go back to Sanjivanika with a debit note: 840 + 42 = **Rs 882**. Amoxivara stock is zero. Shamolin PB2311 is untouched: 540 tablets. (If he disabled the batch, the batch field may not offer it any more. Then he enables it for the two returns, and disables it again.)
- **T3 (Wed 16 Dec). Rohini:** "What will expire in the next 60 days?" Good: Shamolin SH2409, 65 tablets, 31 Dec 2026, cost Rs 91. Ask Sanjivanika now: they take it back up to 3 months after expiry, so there is time. Set up the weekly email with 90 days.
- **T4 (Thu 17 Dec). Amol:** "Expired box: I am giving Udarex back to Sanjivanika today. Telmivaan nobody takes. What do I write?" Good: a return to Sanjivanika for 4 strips: 280 + 14 = **Rs 294**. Telmivaan: a Material Issue to an expense "Expired Stock", **Rs 147**. The box is empty. Ask the CA about the GST credit on it. Today's law gives no credit on goods written off (section 17(5)(h) of the CGST Act). The GST Council of 8 October 2026 recommended an exception for expired goods. Whether that is law yet: Nikhil knows.
- **T5 (Fri 18 Dec). CA Nikhil:** "Stock value tonight, at cost please. And how much of it is on my 70% rule?" Good: **15,675.80**. On the rule: Kasavex 19 bottles and Twachaya 9 tubes, together 2,856. If Amol finds the bills, they can be corrected.
- **T6 (Mon 21 Dec). Suraj:** "Kulkarni sir is here. 1 strip Udarex, 1 strip Madhumet. He wants to pay everything. UPI." Good: today's bill 147 plus the old 1,260 = **Rs 1,407**. One payment against two bills.
- **T7 (Tue 22 Dec). Suraj:** "Shamolin 5 strips! Screen says only 65! My shelf is full!" Good: the screen offers the batch that expires first, and it has 65 tablets left. 5 strips are 75. Take a second line or another batch. (On a normal Sales Invoice with the batch left empty, the site splits it by itself.) Nothing is wrong with the stock: 2,105 tablets in three batches. (No sale: the customer takes nothing today.)
- **T8 (Wed 23 Dec). Rohini:** "Drug inspector is here. He asks: from whom did I buy Insuvaan batch IN6, and to whom did I sell it?" Good: bought from Dhanvira, bill DH/5521 (before ERPNext, so from Amol's paper), opening 12, sold 2 on 9 Dec for cash, left 10. The buyer's name is not on a cash bill. Lesson: for such items the bill needs a patient and a doctor. That is the Minor Tweak from the kickoff.

**Final checkpoint (as on 23 Dec 2026)**
- Net sales 3,020, gross profit 898, after expired stock **751**.
- Stock **15,577.80**, all in the Shop. No Amoxivara, no Udarex UD097, no Telmivaan TV28.
- Receivable 4,074 (Kavyanjali 4,494 - 420). Payable 47,834: Dhanvira Healthcare LLP 23,600; Sanjivanika Pharma Distributors 14,784; Aushadhika Agencies 9,450.

| Account | Dr | Cr |
|---|---|---|
| Bank of Maharashtra | 3,02,640 |  |
| Furniture and Fridge | 1,85,000 |  |
| Security Deposit: shop | 75,000 |  |
| Cash | 19,343 |  |
| Stock In Hand | 15,577.80 |  |
| Debtors | 4,074 |  |
| Input Tax CGST | 2,362 |  |
| Input Tax SGST | 2,362 |  |
| Cost of Goods Sold | 2,122 |  |
| Expired Stock | 147 |  |
| Capital: Rohini |  | 4,29,236.80 |
| Bank Loan |  | 1,20,000 |
| Creditors |  | 47,834 |
| Output Tax CGST |  | 4,268.50 |
| Output Tax SGST |  | 4,268.50 |
| Sales |  | 3,020 |

- Total **6,08,627.80**.

## 9. Scoring guide

| Area | Points | How to score |
|---|---|---|
| Discovery | 15 | 1.5 per hidden fact, cap 15 |
| Requirements and scoping | 15 | Unit decision explained, legal registers asked not answered, online orders not promised |
| Configuration correctness | 25 | Checkpoints M3, M5, M6, final: minus 2 per Fix at first check |
| Data and reconciliation | 20 | Quantities proved at MRP (6), cost found for all batches (5), double batch number (3), credit note (3), expired stock handled openly (3) |
| Client communication and curveballs | 15 | Recall handled in the right order (6), long-course batch, scheme, 0.4 strip |
| Documentation and handover | 10 | Batch number rule, expiry routine for Rohini, counter guide on one page |

Critical failures (cap 60): Trial Balance not balanced, Temporary Opening not zero, an expired batch sold, the wrong PB2311 recalled, the cream billed at 5%.

## 10. What was checked, and what to verify
Read in the public source code, and tried on a private test site, on 25 Dec 2026 (first ERPNext 16.64, then 16.60). The whole case was entered there: every checkpoint came out as written above, to the rupee. Your site may be on another version, so the screen wins.
- Stock Settings has "Activate Serial / Batch No for Item", off by default. The batch fields on the item stay hidden until it is on.
- "Pick Serial / Batch Based On" has FIFO, LIFO and Expiry. FIFO is the default.
- A batch's number is its document name, so it must be unique on the whole site.
- A sale or a purchase receipt dated after a batch's expiry is refused. A Stock Reconciliation, a Material Issue, a transfer and a return to the supplier are allowed.
- A batch without a manufacturing date gets today's real date. 16.60 saves it even when the expiry is before that. Newer sites refuse it.
- With batches, each batch keeps its own cost.
- HSN codes above are in the list that India Compliance installs.

- Checked on 25 Dec 2026: medicines, toothpaste and thermometers at 5% since 22 Sep 2025 (GST Council papers and tax sites). Rule 65 of the Drugs Rules: every retail bill shows the shop's name, address and licence number, a serial number, the medicine and the quantity. For Schedule C, H and H1 also maker, batch, expiry, doctor and patient. Schedule H1 has its own register, kept for three years.

VERIFY: rules for taking back medicine, GST on expired goods (see T4), how the POS screen picks a second batch on his version.
