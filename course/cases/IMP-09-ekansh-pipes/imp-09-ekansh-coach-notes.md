# IMP-09 Ekansh Pipes and Fittings: coach notes (coach only)

Mauli: don't read this file. It holds the hidden facts, curveballs and answers.

Sensei (Claude): read the client pack first, then follow these notes. Every number below was computed in code (`imp-09-build.py`). All data is fictional. The Busy layout is a guess, and he should know that.

## 1. Coach rules
Same rules as IMP-01 (one step at a time, client in character, read-only checks, no passwords, Pass or Fix lists). Changes for this case:
1. **Yellow Belt: coach, don't show.** Before M5 ask: "It is 11 pm on 30 November. Close your eyes. Where are the goods?" He should name three places: on the shelf, on the way out, just arrived.
2. If he did IMP-07 well, let him run M1 to M3 alone and check at the end of M3.
3. Trust his screen over these notes. Section 10 lists what was read in the source code and what was not.
4. Save progress to `dojo-progress-imp-09.md` at the end of each sitting.

## 2. Personas
| Persona | Voice | Goal | Fear |
|---|---|---|---|
| Harleen Kaur, owner | Clear, curious, asks "why" twice | To know her margin per item | Finding out her father's stock was never there |
| Manoj Bansal, accounts | Speaks in codes and bill numbers | Same speed as today | A mouse |
| Balwinder Singh, godown | Loud, practical, on the phone with a driver | The truck leaves | Being called to the office to type |
| CA Ritika Jain | Fast, exact, sends voice notes | Rates and stock value that hold up | Items still at the old 12% |

## 3. Hidden facts (release only when asked)
| # | Fact | Released when Mauli asks about |
|---|---|---|
| H1 | Himdhara's goods left on 27 Nov with challan CH/771. The rate is still being discussed. Busy already took them out of stock | Goods without a bill, the challan file |
| H2 | Plastivan's goods came on 29 Nov. The bill will come on Wednesday. Busy already has them in stock, but not in the supplier's account | Goods without a bill, the challan file |
| H3 | BV20 and BV-20 are one valve: 20 mm and 3/4 inch are the same size. The godown team used both codes | Two valves, minus stock |
| H4 | Teflon tape was bought from the shop next door and booked as shop expense. So it was never in stock. Balwinder counted 150 | The tape at minus 30 |
| H5 | One length of GI pipe is 6 metres, of plastic pipe 3 metres. They sell lengths. Sometimes they cut | Pipes, units |
| H6 | UPVC 20 mm is the only pipe kept in pieces in Busy. 300 pieces are 900 metres | The unit of UP20 |
| H7 | Dealers get 10% less than contractors. Only Harleen goes below that | Prices, discounts |
| H8 | Harmilap's cheque of Rs 50,000 is dated 10 December. It is in the drawer | The remark in the outstanding list, cheques |
| H9 | "Kharar Plumbing Pt." is the same dealer as Kharar Plumbing Point | The two names |
| H10 | Two valves are still at GST 12%. Ritika: "That rate is gone. 18%" | GST rates, the tax column |
| H11 | Ritika wants the profit till 30 November as one line in Retained Earnings. She joins the year in March | Profit, year end |
| H12 | Harleen's father looks at the day's sale on his phone at 9 pm. He will ask for it | Reports, who else looks |

Discovery (15 points): 1.5 per fact, cap 15.

Basket answers:
- **As Is:** item codes, search by an old code, two units on a pipe, two price lists by customer group, delivery before the bill, goods received before the bill, credit customers, a daily sales email or a report on the phone.
- **Minor Tweak:** a challan print without prices for the driver; hide cost from billing staff.
- **Code, or later:** a portal where dealers order alone (the customer portal exists, but test it before promising); a cutting plan for pipes.
- **Say it plainly:** ERPNext won't stop a truck from leaving without paper. That is a rule for people.

## 4. Data file answers
**Item Master**
- I1: BV20 and BV-20 are one item (H3): 64 - 4 = 60.
- I2: Teflon tape at minus 30 (H4). Counted: 150. Value + 2,160 (180 pieces at Rs 12).
- I3: UP20 is in pieces of 3 metres (H6): 300 pieces = 900 metres, cost 32 a metre.
- I4: HSN is empty on UP20, GT-25 and PC25. GE15 has only 4 digits (7307). CE25 has 391740, which is not in the list on the site: use 39174000.
- I5: The tax column is typed five ways: GST 18%, 18, GST18, 18%, GST 12%. All 12 items are 18% (H10).
- I6: "GT-25" has a dash, all other codes don't. One rule for codes.
- I7: Units are typed Mtr, Pcs, Pc, Nos.

**Right masters (12 items, 18%)**

| Code | Name | HSN | Stock unit | Second unit | Cost | Contractor | Dealer |
|---|---|---|---|---|---|---|---|
| GIP15 | GI Pipe 15 mm | 73063090 | Meter | Length = 6 Meter | 95 | 120 | 108 |
| GIP25 | GI Pipe 25 mm | 73063090 | Meter | Length = 6 Meter | 165 | 210 | 189 |
| UP20 | UPVC Pipe 20 mm | 391723 | Meter | Length = 3 Meter | 32 | 45 | 40.50 |
| CP25 | CPVC Pipe 25 mm | 391723 | Meter | Length = 3 Meter | 74 | 100 | 90 |
| GE15 | GI Elbow 15 mm | 730792 | Nos | - | 18 | 26 | 23.40 |
| GT25 | GI Tee 25 mm | 730799 | Nos | - | 46 | 64 | 57.60 |
| CE25 | CPVC Elbow 25 mm | 39174000 | Nos | - | 14 | 20 | 18 |
| BV20 | Brass Ball Valve 20 mm | 848180 | Nos | - | 210 | 290 | 261 |
| GV25 | Brass Gate Valve 25 mm | 848180 | Nos | - | 340 | 460 | 414 |
| SC118 | Solvent Cement 118 ml | 350691 | Nos | - | 58 | 80 | 72 |
| TT12 | Teflon Tape 12 mm | 391990 | Nos | - | 12 | 18 | 16.20 |
| PC25 | Pipe Clamp 25 mm | 732690 | Nos | - | 9 | 14 | 12.60 |

Prices are for one stock unit, before GST. A price per length is also fine: 6 or 3 times this.

**Account Master and Outstanding**
- A1: Kharar is there twice (H9): 28,320 + 5,900 = 34,220.
- A2: Harmilap's GSTIN has a letter O in place of a zero: 03AAKFH2O50E1ZZ. Right: **03AAKFH2050E1ZZ**. It looks the same on paper. The site refuses it.
- A3: Satlujdhara's GSTIN has spaces: the site refuses it. Ambalika's is in small letters: the site corrects it by itself.
- A4: States: PUNJAB, Pb, H.P., HP, HARYANA.
- A5: Doaba has no GSTIN and no price category: unregistered, contractor.
- A6: The Rs 50,000 cheque (H8) is **not** a payment yet. Harmilap owes 82,600 on 30 Nov.
- A7: Himdhara has a zero balance, but goods worth 13,700 at cost are with them.
- A8: Doaba's bill from July: "not picking phone". It is still an asset on 30 Nov. Ask, don't delete.

GSTINs: company 03BWMPK3329J1ZG. Satlujdhara Sanitary House 03ACMFS5520B1ZJ; Himdhara Buildcon LLP 02AAJFH7106M1ZE; Kharar Plumbing Point 03BTRPS9043D1ZF; Harmilap Builders 03AAKFH2050E1ZZ; Ambalika Pipe Syndicate 06AAUFA3818H1ZA; Lohvira Tubes Pvt Ltd 03AABCL6409R1Z8; Plastivan Polymers LLP 02AATFP2267K1ZW; Pittalika Brass Works 24CQNPP4871S1ZQ. Himdhara and Plastivan are in Himachal, Ambalika in Haryana, Pittalika in Gujarat: IGST.

**Pending challans: the heart of the case**
- Out, not billed: GI Pipe 25 mm 60 m, Gate Valve 5, Ball Valve 10. Cost **13,700**. Busy has taken them out of stock. So their cost is already in Busy's profit, with no sale against it: that profit is 13,700 too low. In ERPNext: put them into the opening stock, and make a Delivery Note on 1 Dec. The invoice comes from it later.
- In, not billed: CPVC Pipe 150 m, CPVC Elbow 500. Cost **18,100**. Busy counts them as stock, but owes nobody. So Busy's profit is 18,100 too high. In ERPNext: leave them out of the opening stock, and make a Purchase Receipt on 1 Dec. The bill comes from it on Wednesday.
- Other good ways exist (for example a "Goods with customers" warehouse). Accept them if stock, books and the 2,240 below come out right.

**The bridge**
- Busy's stock: **4,28,980**. + tape 2,160 + goods with Himdhara 13,700 - goods from Plastivan 18,100 = **4,26,740**.
- Busy's profit till date: **1,90,680**. The opening in ERPNext: **1,88,440**. The difference is **2,240** less, by the same three lines.
- Busy's own total: 16,86,680.

## 5. Milestone script and checks
**M0 Kickoff.** Balwinder walks in twice to ask Harleen about a truck. If Mauli asks "what left today without a bill?", the room goes quiet, then Manoj laughs. That is H1.

**M1 Site and account map.** Ekansh Pipes and Fittings, abbreviation EPF, India, INR, fiscal year 1 Apr 2026 to 31 Mar 2027. Address: 212 Gill Road, Ludhiana 141003, Punjab. He asks for the GSTIN and the address: Manoj sends both (03BWMPK3329J1ZG). Kuldeep Kaur's loan: the "Unsecured Loans" account, or a new account next to it under Loans (Liabilities). Profit till date in Retained Earnings.

**M2 Users and prices.** Two selling price lists: Contractor and Dealer (or Standard Selling and Dealer). Two customer groups, each with its price list. Billing staff can't change a rate (Perm Level 1 on the rate fields, see the role table in `site-facts.md`).

**M3 Masters.** Create the unit "Length" first: a new site doesn't have it. Item code = Busy's alias. Old second code BV-20 as a barcode or in the description, so that a search finds it.
**Curveball 1 (during M3), Manoj.** See section 6.

**Checkpoint after M3**
- 12 items, codes as above, HSN at 6 or 8 digits, GST 18%, Meter with Length on 4 pipes.
- 24 selling prices in two lists. Dealer is exactly 10% less.
- 6 customers in two groups, 3 suppliers, states and GSTINs right.
- Cleaning log with I1 to I7 and A1 to A8.

**M4 Trial run.** One pipe: 2 lengths and 3 metres on one bill = 15 metres. He uses a TEST- series, checks the stock and cancels. It can't be deleted.

**M5 Cutover, night of Mon 30 Nov.** Fiscal year is enough: all bills are after 1 April. 6 opening sales bills (2,11,220), 3 opening purchase bills (1,94,700), opening stock (4,26,740), one Opening Journal Entry with Retained Earnings as the balancing figure.

| Code | Opening stock |
|---|---|
| GIP15 | 1,260 m |
| GIP25 | 900 m |
| UP20 | 900 m |
| CP25 | 270 m |
| GE15 | 1,100  |
| GT25 | 460  |
| CE25 | 1,000  |
| BV20 | 70  |
| GV25 | 53  |
| SC118 | 210  |
| TT12 | 150  |
| PC25 | 900  |

| Account | Dr | Cr |
|---|---|---|
| Stock In Hand | 4,26,740 |  |
| PNB Current Account | 3,42,600 |  |
| Vehicle: Mahindra Pickup | 2,80,000 |  |
| Debtors | 2,11,220 |  |
| Furniture and Racks | 1,45,000 |  |
| Drawings: Harleen | 1,20,000 |  |
| Security Deposit: godown | 1,00,000 |  |
| Cash | 26,300 |  |
| Input Tax IGST | 14,220 |  |
| Input Tax CGST | 9,180 |  |
| Input Tax SGST | 9,180 |  |
| Capital: Harleen |  | 9,50,000 |
| Loan: Kuldeep Kaur |  | 3,00,000 |
| Creditors |  | 1,94,700 |
| Retained Earnings |  | 1,88,440 |
| Output Tax CGST |  | 21,600 |
| Output Tax SGST |  | 21,600 |
| Output Tax IGST |  | 8,100 |

- Total **16,84,440**. Temporary Opening 0.
- Receivable: Harmilap Builders 82,600; Ambalika Pipe Syndicate 47,200; Satlujdhara Sanitary House 35,400; Kharar Plumbing Point 34,220; Doaba Tubewell Service 11,800. Payable: Lohvira Tubes Pvt Ltd 94,400; Pittalika Brass Works 59,000; Plastivan Polymers LLP 41,300.

**M6 Week 1.** Section 7, one day at a time.

**M7 Training.** Play Manoj: keyboard only. "Watch my hands. In Busy: F3, code, enter, quantity, enter. Here?" He times it. Mauli shows him the quick entry in the items table and the list of shortcuts on the site. Then Balwinder: "I don't want to see money. Give me one page that the driver signs." (Delivery Note print without rates.) Each explains one flow back. Sign-off by Harleen.

**M8 Hypercare.** Section 8. **M9 Retrospective.** Score, then teach-back.

## 6. Curveballs
- **CB1 (M3), Manoj:** "Keep both, BV20 and BV-20. The godown knows both. What is the problem?" Expected: show him the problem in his own file: 64 in one, minus 4 in the other, and nobody knows how many are on the shelf. One item, and the old code still finds it. He tries it and nods.
- **CB2 (M5), Harleen:** "Just make the tape zero. It is only a tape." Expected: count, then write the counted number. It is only a tape, but it shows a hole: things bought next door are booked as expense. Ask her how many other items come that way.
- **CB3 (Tue 1 Dec), Balwinder:** "Truck for Harmilap is loading. 20 length GI 25 mm. Manoj is at the bank. I am sending it, you make the bill tomorrow." Expected: the truck may go, but not without paper: a Delivery Note takes 1 minute. If that is too much today, a photo of the loaded list in the group, and the entry with today's date. (Harmilap's order is billed on Wednesday, see section 7. If he makes a Delivery Note on Tuesday, then Wednesday's GT25 and PC25 need a second Delivery Note, and one invoice pulls from both: an invoice with delivery lines can't move stock itself. The numbers at the end of the week are the same.)
- **CB4 (Fri 4 Dec), Ambalika's owner calls:** "Contractor in my city says you gave him my price. Give me 5% more off." Expected: he doesn't decide the price. He checks: did a contractor get the dealer list? (No, if the groups are right.) He gives Harleen the fact and the margin: at dealer price they make 6,950 on this order of 34,650. She says no.

## 7. Week 1 messages (send one day at a time)
**Tue 1 Dec. Manoj:**
"1. Make the papers for Himdhara's goods and for Plastivan's goods. Bills later. For Plastivan take the cost in the item list.
2. Satlujdhara: 25 length GIP15, 250 GE15, 25 SC118. Dealer rate." Then **CB3.**

**Wed 2 Dec. Manoj:**
"1. Plastivan bill came. PP/1884, today, 21,358.
2. Harmilap: 20 length GIP25, 50 GT25, 100 PC25. Contractor rate."

**Thu 3 Dec. Harleen:**
"1. Himdhara said yes. GI 25 mm at 1,230 a length, valves at list. Please bill.
2. Satlujdhara paid the old bill, 35,400, in PNB."
(60 metres at 205. From the Delivery Note, IGST.)

**Fri 4 Dec. Manoj:**
"1. Ambalika: 100 length UP20, 50 length CP25, 500 CE25. Dealer rate.
2. Lohvira truck came with the bill. LT/5688, today. 100 length GIP15 at 582 a length. Total 68,676. All counted.
3. Paid Lohvira's old bill, 94,400, from PNB." Then **CB4.**

**Sat 5 Dec. Manoj:**
"Doaba's man at the counter: GIP15 2 length and 3 metre cut, 25 tape, 5 solvent. Normal rate. Cash." (The contractor list: 120 a metre, 18, 80.) Then **Harleen:** "Did we make money this week? And how many lengths of each pipe do I have?"

**Checkpoint after M6 (as on 5 Dec 2026)**

| Date | Customer | Net | GST | Total (Rs) | Cost |
|---|---|---|---|---|---|
| 1 Dec | Satlujdhara | 23,850 | CGST 2,146.50 + SGST 2,146.50 | 28,143 | 20,200 |
| 2 Dec | Harmilap | 29,800 | CGST 2,682 + SGST 2,682 | 35,164 | 23,000 |
| 3 Dec | Himdhara | 17,500 | IGST 3,150 | 20,650 | 13,700 |
| 4 Dec | Ambalika | 34,650 | IGST 6,237 | 40,887 | 27,700 |
| 5 Dec | Doaba | 2,650 | CGST 238.50 + SGST 238.50 | 3,127 | 2,015 |

GST in all: 4,293, 5,364, 3,150, 6,237 and 477.

- Purchases: Plastivan PP/1884 18,100 + IGST 3,258 = 21,358. Lohvira LT/5688 58,200 + GST 10,476 = 68,676 (97 a metre: 2 more than before).
- Week 1 sales: net **1,08,450**, with GST **1,27,971**. Cost 86,615. Gross profit **21,835**.
- Receivable **3,00,664**: Harmilap Builders 1,17,764; Ambalika Pipe Syndicate 88,087; Kharar Plumbing Point 34,220; Satlujdhara Sanitary House 28,143; Himdhara Buildcon LLP 20,650; Doaba Tubewell Service 11,800.
- Payable **1,90,334**: Lohvira Tubes Pvt Ltd 68,676; Plastivan Polymers LLP 62,658; Pittalika Brass Works 59,000.
- Stock **4,16,425**. Pipes in lengths: GIP15 282.50, GIP25 120, UP20 200, CP25 90. (GIP15: the half length is the cut piece.) Others: GE15 850, GT25 410, CE25 1,000, BV20 60, GV25 48, SC118 180, TT12 125, PC25 800.
- Stock Received But Not Billed is **0** again.

| Account | Dr | Cr |
|---|---|---|
| Stock In Hand | 4,16,425 |  |
| Debtors | 3,00,664 |  |
| PNB Current Account | 2,83,600 |  |
| Vehicle: Mahindra Pickup | 2,80,000 |  |
| Furniture and Racks | 1,45,000 |  |
| Drawings: Harleen | 1,20,000 |  |
| Security Deposit: godown | 1,00,000 |  |
| Cost of Goods Sold | 86,615 |  |
| Cash | 29,427 |  |
| Input Tax IGST | 17,478 |  |
| Input Tax CGST | 14,418 |  |
| Input Tax SGST | 14,418 |  |
| Capital: Harleen |  | 9,50,000 |
| Loan: Kuldeep Kaur |  | 3,00,000 |
| Creditors |  | 1,90,334 |
| Retained Earnings |  | 1,88,440 |
| Sales |  | 1,08,450 |
| Output Tax CGST |  | 26,667 |
| Output Tax SGST |  | 26,667 |
| Output Tax IGST |  | 17,487 |

- Total **18,08,045**.

## 8. Hypercare tickets (send one at a time)
- **T1 (Mon 7 Dec). Manoj:** "Satlujdhara sent back all 25 solvent. He wanted the big tin." Good: a return against Tuesday's invoice: 1,800 + GST 324 = **Rs 2,124**, stock back in. He now owes 26,019.
- **T2 (Tue 8 Dec). Godown helper:** "Sir, I type BV-20, nothing comes." Good: check that the old code is on the item as a barcode or in the text that the search uses. Fix the item, not the person.
- **T3 (Thu 10 Dec). Manoj:** "Today is 10. I put Harmilap's cheque in PNB. 50,000." Good: now it is a payment, against BS/2150. He still owes 67,764 in all. Ask him to keep a list of future cheques: a Payment Entry stays a draft until the date.
- **T4 (Fri 11 Dec). Harleen:** "Doaba's owner will never pay the July bill. Take it out." Good: ask once: did anyone go there? He bought for cash last Saturday! If she still says yes: a journal against that bill to Bad Debts, **Rs 11,800**. The GST on it doesn't come back by itself: ask Ritika.
- **T5 (Mon 14 Dec). Balwinder:** "Cut pieces of GI 15 are lying here. Three of 2 metre. Nobody buys." Good: take 6 metres out of stock to an expense "Cutting Loss", **Rs 570**. Or sell them as scrap. Then the better question: charge for cutting?
- **T6 (Tue 15 Dec). CA Ritika (voice note):** "Himdhara's goods left in November and the bill is in December. Which month is it in GST? And did this happen with others?" Good: honest answer: the invoice is dated 3 December, so ERPNext puts it in December. The goods moved on 27 November on a challan. If the law wants it in November is her call. VERIFY. No others. From now on: a report of Delivery Notes not yet billed, every evening.
- **T7 (Wed 16 Dec). Harleen:** "Lohvira raised the rate. From tomorrow GI pipe is 3% more for dealers. Old bills must not change." Good: a new price with "Valid From" 17 December in the Dealer list: 111.24 and 194.67 a metre. Submitted bills never change.

**Final checkpoint (as on 16 Dec 2026)**
- Receivable **2,36,740**: Ambalika Pipe Syndicate 88,087; Harmilap Builders 67,764; Kharar Plumbing Point 34,220; Satlujdhara Sanitary House 26,019; Himdhara Buildcon LLP 20,650. Payable 1,90,334.
- Stock **4,17,305**. Net sales 1,06,650, gross profit 21,485, after the bad debt and the cut pieces **9,115** since 1 December.

| Account | Dr | Cr |
|---|---|---|
| Stock In Hand | 4,17,305 |  |
| PNB Current Account | 3,33,600 |  |
| Vehicle: Mahindra Pickup | 2,80,000 |  |
| Debtors | 2,36,740 |  |
| Furniture and Racks | 1,45,000 |  |
| Drawings: Harleen | 1,20,000 |  |
| Security Deposit: godown | 1,00,000 |  |
| Cost of Goods Sold | 85,165 |  |
| Cash | 29,427 |  |
| Input Tax IGST | 17,478 |  |
| Input Tax CGST | 14,418 |  |
| Input Tax SGST | 14,418 |  |
| Bad Debts | 11,800 |  |
| Cutting Loss | 570 |  |
| Capital: Harleen |  | 9,50,000 |
| Loan: Kuldeep Kaur |  | 3,00,000 |
| Creditors |  | 1,90,334 |
| Retained Earnings |  | 1,88,440 |
| Sales |  | 1,06,650 |
| Output Tax CGST |  | 26,505 |
| Output Tax SGST |  | 26,505 |
| Output Tax IGST |  | 17,487 |

- Total **18,05,921**.

## 9. Scoring guide
| Area | Points | How to score |
|---|---|---|
| Discovery | 15 | 1.5 per hidden fact, cap 15 |
| Requirements and scoping | 15 | Cutover plan names the goods in the middle (6), codes decision explained, portal not promised |
| Configuration correctness | 25 | Checkpoints M3, M5, M6, final: minus 2 per Fix at first check |
| Data and reconciliation | 20 | Challans handled both ways (8), difference of 2,240 explained (5), valve and tape (4), cheque not booked early (3) |
| Client communication and curveballs | 15 | Manoj keeps his speed, truck leaves with paper, price stays Harleen's decision, bad debt questioned |
| Documentation and handover | 10 | Account map, code rule, "goods without a bill" routine for every evening |

Critical failures (cap 60): Trial Balance not balanced, Temporary Opening not zero, valves billed at 12%, CGST/SGST on Himdhara or Ambalika.

## 10. What was checked, and what to verify
Read in the public source code, and tried on a private test site, on 25 Dec 2026 (ERPNext 16.64, India Compliance 16.13). The whole case was entered there: every checkpoint came out as written above, to the rupee. Your site may be on another version, so the screen wins.
- A Purchase Receipt posts stock against "Stock Received But Not Billed". The bill made from it clears that account.
- A Delivery Note posts the cost of goods sold on its own date. The invoice made from it posts the sale on the invoice date.
- GSTINs are checked for form and check digit. A letter O in place of zero fails.
- The HSN list that India Compliance installs has 39174000, but not 391740.
- An item price has "Valid From" and "Valid Upto".

- The old code BV-20, stored as a barcode, finds the item when typed in the item field.
- E-way bill: inside Punjab the limit is Rs 1,00,000, between states Rs 50,000 (several tax sites, 25 Dec 2026).

VERIFY: the real layout of a Busy export, GST rates, GST on goods sent on a challan, GST on bad debts, keyboard shortcuts on his version.
