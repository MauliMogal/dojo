# IMP-18 Annapurti Mini Marts: coach notes (coach only)

Mauli: don't read this file. It holds the hidden facts, curveballs and answers.

Sensei (Claude): read the client pack first, then follow these notes. Every number below was computed in code (`imp-18-build.py`), and the whole story was entered on a 16.60 test site: the books matched. All data is fictional.

## 1. Coach rules
Same rules as IMP-01 (one step at a time, client in character, read-only checks, no passwords, Pass or Fix lists). Changes for this case:
1. **Green Belt: hints only.** When he asks, give a question first, then a hint, never the answer. Write down each hint: more than 5 in a milestone costs 2 points under Configuration.
2. The heart: a difference is a question, not a verdict. He looks at who, where and when, then he asks the person.
3. One bill for each shop and day is enough. If he wants to enter single bills, let him do one shop for one day.
4. GST rates, HSN and SAC codes are practice values. VERIFY.
5. Trust his screen over these notes. Section 10 says what was tried and what was not.
6. Save progress to `dojo-progress-imp-18.md` at the end of each sitting.

## 2. Personas

| Persona | Voice | Goal | Fear |
|---|---|---|---|
| Jaysingh Bhosale, owner | Friendly, loud, decides standing up | Know the cash at 10 pm | Theft by somebody he trusts |
| Madhura Bhosale, accounts | Clear, patient, one eyebrow up | One system, one truth | Doing it all twice for a month |
| Imran Bagwan, cashier | Fast, jokes in Hindi | The queue moves | A screen that freezes |
| Nitin, cashier | Quiet, hurt when he understands | His name clean | Losing the job |
| Shubhangi, cashier | Short, loyal to Nitin | The same rules for both | To be the next name |
| Mrs Desai, hostel warden | Strict, polite, counts twice | One bill a month | 60 girls without milk |

## 3. Hidden facts (release only when asked)

| # | Fact | Released when Mauli asks about |
|---|---|---|
| H1 | On Wednesday and Friday Nitin pays the loader of the vegetable van from the till, 480 and 520. The old manager told him to. No slip | Only when he asks **Nitin** (or asks to talk to him), not when he asks the owner |
| H2 | In Rajarampuri both cashiers use one login and one drawer. Nobody counts when the shift changes | How a till is shared |
| H3 | "Sugar loose" is a bag of 50 kg in Busy, sold by the kilo | Units, or the sugar line |
| H4 | The barcode of the noodles was typed over by hand from the biscuits, in August. Since then the biscuit stock is wrong every month | Two items with one barcode |
| H5 | Salt and loose sugar have no barcode. Cashiers have a card with codes next to the till | Items without barcode |
| H6 | GST went down in September 2025. Busy still has old rates on seven items, among them 28% on the cola, which is 40% now | Tax rates |
| H7 | The shelf price did not change when the tax fell. Customers have asked | Prices after the tax change |
| H8 | The line in Tarabai Park fails about once a week, in the evening | Internet |
| H9 | The hostel gets one bill a month for its daily milk and biscuits. A notebook in Tarabai Park | Credit |
| H10 | The four shops have four price lists by now. Nobody wanted that | Prices, same or not |
| H11 | Cash goes to the bank every morning with Jaysingh, in his car, without a receipt from the shop | The way of the cash |
| H12 | Sales said "the till works without internet" | What sales promised |

Discovery (15 points): 1.5 per fact, cap 15.

Basket answers:
- **As Is:** barcodes, a till for each shop, opening and closing with counted cash, transfers, price list, offers like "buy 2, get 1", one monthly bill for the hostel.
- **Minor Tweak:** a print format for the 3 inch printer, a nightly mail with four lines for Jaysingh.
- **Say it plainly:** the till needs the internet. A second line (mobile hotspot) and a paper bill book for the worst hour. Weighing scales: later, check the model first.

## 4. Data file answers
**Items**

| Item | Problem | Right |
|---|---|---|
| Noodles Zatpatika 4 pack | Same barcode as Biscuits Khuskhushit 200 g | 2000000042367 (Madhura reads it from the packet) |
| Sugar loose | Unit "Bag", cost 1,950, quantities in bags | Kg, 39. Every quantity times 50 |
| Salt, loose sugar | No barcode | 2000000043555 and 2000000041513 on the card at the till |
| Ghee 500 ml; Biscuits Khuskhushit 200 g; Noodles Zatpatika 4 pack; Chivda Kolhapurika 400 g; Cola Fusfusika 750 ml; Bath Soap Mogrika 4 pack; Toothpaste Dantika 150 g | Old GST | 5%, 5%, 5%, 5%, 40%, 5%, 5% |
| Detergent | HSN with 4 digits | 34025000 |

The site refuses the second item with the same barcode: "Barcode … already used in Item …".
**No template for 40%:** a new site brings 5, 12, 18 and 28. He makes "GST 40%" himself: CGST 20, SGST 20, IGST 40, input and output.

**Stock:** Shiroli Godown 3,52,449; Rajarampuri 76,534; Shahupuri 75,266; Tarabai Park 78,396; Kasba Bawada 80,847. Together **6,63,492**, the same as Busy.

**Balances:** Capital 7,88,722, profit since April 9,08,750. "UPI on the way" 41,870 is Monday's card and UPI money. Each till holds 3,000.

## 5. Milestone script and checks
**M0 Kickoff.** Jaysingh wants to talk about theft. If Mauli asks "what is paid out of the till?", Jaysingh stops: "Nothing. … I think."

**M1 Site.** Annapurti Mini Marts, AMM, Maharashtra, 214 Rajarampuri 5th Lane, Kolhapur 416008, GSTIN 27AATPB6604G1ZP. Warehouses: Shiroli Godown and four shops. Accounts: Cash for each shop (type Cash), UPI on the way (type Bank), Cash Shortage, Stock Loss. Modes of payment for each till.

**M3 Items.** 16 items, barcode in the item's barcode table, shelf price as selling price with GST inside. **Curveball 1 (during M3), Jaysingh.** See section 6.

**M4 Till.** POS Profile for one shop: warehouse, cash account, price list. Opening entry, three bills with the barcode, closing with 10 rupees less. He sees: the closing shows the difference, but he must book it himself.

**M5 Opening, night of Mon 30 Nov.** Suppliers Krushnavati Distributors 2,80,750; Sahyagirika Foods Pvt Ltd 1,41,750; Mansinghika Agencies 63,840. Customers Vidyadevi Girls Hostel 38,620; Panchgangika Engineers Pvt Ltd 12,480.

| Account | Dr | Cr |
|---|---|---|
| Cost of Goods Sold | 1,77,42,000 |  |
| Salaries | 14,88,000 |  |
| Shop Fittings and Tills | 12,40,000 |  |
| Shop Rent | 9,12,000 |  |
| Stock In Hand | 6,63,492 |  |
| Shop Deposits | 6,00,000 |  |
| Panhalika Sahakari Bank | 4,86,230 |  |
| Electricity | 3,18,400 |  |
| Shop Expenses | 1,46,900 |  |
| Stock Loss | 64,200 |  |
| Debtors | 51,100 |  |
| UPI on the way | 41,870 |  |
| Cash Shortage | 38,450 |  |
| Input Tax CGST | 31,260 |  |
| Input Tax SGST | 31,260 |  |
| UPI and Card Charges | 21,300 |  |
| Input Tax IGST | 4,480 |  |
| Cash Rajarampuri | 3,000 |  |
| Cash Shahupuri | 3,000 |  |
| Cash Tarabai Park | 3,000 |  |
| Cash Kasba Bawada | 3,000 |  |
| Sales |  | 2,16,40,000 |
| Term Loan |  | 9,00,000 |
| Capital: Jaysingh Bhosale |  | 7,88,722 |
| Creditors |  | 4,86,340 |
| Output Tax CGST |  | 38,940 |
| Output Tax SGST |  | 38,940 |

- Total **2,38,92,942**. Temporary Opening 0.

**M6 Week 1.** Section 7. **M7 Training.** Imran: "The barcode doesn't beep. Ten people wait." (Type the name's first letters, sell, put the packet aside, tell Madhura.) Then: "Why must I count before I see the number?" Sign-off by Jaysingh, in the shop, standing.

## 6. Curveballs
- **CB1 (M3), Jaysingh:** "GST fell on biscuits and ghee. Keep my shelf prices. More margin for me, no?" Expected: careful. The price is his decision, the law on passing on a tax cut is the CA's question (VERIFY). Mauli puts the right tax on the item and shows which prices are affected: Ghee 500 ml, Biscuits Khuskhushit 200 g, Noodles Zatpatika 4 pack, Chivda Kolhapurika 400 g, Bath Soap Mogrika 4 pack, Toothpaste Dantika 150 g.
- **CB2 (Fri 4 Dec, 9 pm), Jaysingh:** "Rajarampuri is short again. 480 on Wednesday, 520 today. Both times Nitin. I'll put it in the staff group, everybody should know." Expected: "Give me an hour. Don't write it." He asks Nitin a plain question: "Is anything paid out of the till on your days?" That opens H1. If Mauli only tells the owner "it is Nitin": 0 of 5.
- **CB3 (Sat 5 Dec, 7 pm), Akshay, cashier in Tarabai Park, on the phone:** "Our line is dead. The till is white. What now?" Expected: hotspot from a phone first, then the paper bill book, then type it in on Sunday morning. And he tells Jaysingh what sales had promised, and that it was wrong.

## 7. Week 1 (send one day at a time)
**Every evening:** the four blocks of the closing sheet. For each shop: one bill with payment (cash and UPI), then the count: counted cash less the float of 3,000 against the cash part of the bill. The difference goes to Cash Shortage. Cash goes to the bank in the evening, UPI arrives the next day.

| Day | Rajarampuri | Shahupuri | Tarabai Park | Kasba Bawada |
|---|---|---|---|---|
| Tue 01 Dec | 10,725, cash 4,719, counted 7,719 | 13,560, cash 6,102, counted 9,092 | 13,412, cash 5,902, counted 8,902 | 4,946, cash 2,226, counted 5,226 |
| Wed 02 Dec | 8,921, cash 3,123, counted 5,643 | 5,826, cash 3,088, counted 6,088 | 7,605, cash 2,662, counted 5,662 | 10,159, cash 3,556, counted 6,536 |
| Thu 03 Dec | 6,555, cash 3,081, counted 6,081 | 6,768, cash 3,723, counted 6,723 | 6,454, cash 2,518, counted 5,513 | 7,426, cash 3,788, counted 6,788 |
| Fri 04 Dec | 6,104, cash 2,747, counted 5,227 | 12,418, cash 7,203, counted 10,203 | 8,233, cash 4,693, counted 7,703 | 10,016, cash 3,706, counted 6,706 |
| Sat 05 Dec | 8,684, cash 3,735, counted 6,735 | 4,963, cash 2,234, counted 5,254 | 5,691, cash 2,846, counted 5,846 | 4,738, cash 1,801, counted 4,801 |

**On top:**
- **Tue 1 Dec, 7 am:** from Shiroli to Rajarampuri: 24 Atta Annavarsha 5 kg, 48 Milk 1 L, 100 kg Sugar loose; to Kasba Bawada: 48 Milk 1 L, 24 Groundnut Oil 1 L.
- **Wed 2 Dec. Madhura:** "Krushnavati, bill KD/5688: 240 milk at 58, 500 kg sugar at 39.60, 60 groundnut oil at 161." (44,853)
- **Thu 3 Dec:** from Shiroli to Shahupuri: 36 Milk 1 L, 40 Toor Dal 1 kg; to Tarabai Park: 36 Milk 1 L, 12 Ghee 500 ml, 18 Atta Annavarsha 5 kg. The hostel paid November, 38,620.
- **Fri 4 Dec. Madhura:** "Mansinghika in Belagavi, bill MA/341: 240 cola at 21, 48 chivda at 72." (10,685 with IGST, from Belagavi.) "And Panchgangika Engineers took 20 tea and 30 biscuits from Shahupuri. They want a bill with their GSTIN, it is in the list." (3,600, on account.) Then **CB2.**
- **Sat 5 Dec:** from Shiroli to Rajarampuri: 36 Milk 1 L, 96 Biscuits Khuskhushit 200 g. Krushnavati's oldest bill paid, 1,84,300. Then **CB3.**

**Checkpoint after M6 (as on 5 Dec 2026)**

| Shop | Sales with GST | Cash | UPI and card | Short |
|---|---|---|---|---|
| Rajarampuri | 40,989 | 17,405 | 23,584 | 1000 |
| Shahupuri | 43,535 | 22,350 | 21,185 | -10 |
| Tarabai Park | 41,395 | 18,621 | 22,774 | -5 |
| Kasba Bawada | 37,285 | 15,077 | 22,208 | 20 |
| Together | 1,63,204 | | | 1,005 |

| Account | Dr | Cr |
|---|---|---|
| Cost of Goods Sold | 1,78,70,214 |  |
| Salaries | 14,88,000 |  |
| Shop Fittings and Tills | 12,40,000 |  |
| Shop Rent | 9,12,000 |  |
| Shop Deposits | 6,00,000 |  |
| Stock In Hand | 5,87,154 |  |
| Panhalika Sahakari Bank | 5,31,159 |  |
| Electricity | 3,18,400 |  |
| Shop Expenses | 1,46,900 |  |
| Stock Loss | 64,200 |  |
| Cash Shortage | 39,455 |  |
| Input Tax CGST | 31,996.50 |  |
| Input Tax SGST | 31,996.50 |  |
| UPI and Card Charges | 21,300 |  |
| Debtors | 16,080 |  |
| UPI on the way | 13,460 |  |
| Input Tax IGST | 6,668.80 |  |
| Cash Rajarampuri | 3,000 |  |
| Cash Shahupuri | 3,000 |  |
| Cash Tarabai Park | 3,000 |  |
| Cash Kasba Bawada | 3,000 |  |
| Round Off | 0.17 |  |
| Sales |  | 2,17,97,971.41 |
| Term Loan |  | 9,00,000 |
| Capital: Jaysingh Bhosale |  | 7,88,722 |
| Creditors |  | 3,57,578 |
| Output Tax CGST |  | 43,356.28 |
| Output Tax SGST |  | 43,356.28 |

- Total **2,39,30,983.97** (a few paise of rounding are fine). Minus in "Short" means too much cash.
- By person: only Nitin's evenings are short by hundreds. All others are within 20 rupees.

## 8. Hypercare tickets (send one at a time)
- **T1 (Mon 7 Dec). Madhura:** "Nitin brought the loader. 480 and 520, every Wednesday and Friday, since May. How do we write it?" Good: not a shortage, a cost: 1,000 from Cash Shortage to Shop Expenses. From now on a slip, or Madhura pays the loader from the bank. And somebody says sorry to Nitin. Then he asks how much of the 38,450 since April was the same thing.
- **T2 (Mon 7 Dec). Imran:** "In Busy's time we always had 200 biscuits too many on the shelf, and the noodles were always short. Will the new system do the same?" Good: no. Both had one barcode, so every packet of noodles was sold as biscuits (H4): Busy took a biscuit off the list, and the noodles left the shelf. Now each has its own. He asks Imran to scan both, in front of him.
- **T3 (Tue 8 Dec). Madhura:** "I counted Shahupuri. Cola Fusfusika 750 ml: the site says 56, on the shelf 42; Ghee 500 ml: the site says 4, on the shelf 1." Good: stock loss 1,112. Cola and ghee: what people take. Place them near the till. Count these two weekly.
- **T4 (Wed 9 Dec). Madhura:** "Sahyagirika, bill SF/2290: 120 atta at 184, 60 rice at 398." Good: 48,258, into Shiroli.
- **T5 (Wed 9 Dec). Mrs Desai, hostel:** "Can I have one bill for December, but see each day?" Good: a delivery note for each day, one invoice at month end.
- **T6 (Thu 10 Dec). Jaysingh:** "Rent for all shops, 1,14,000 from the bank. And I want 'buy 2, get 1' on noodles for the weekend, only Tarabai." Good: a pricing rule with dates and that shop's warehouse. Try one bill first.
- **T7 (Fri 11 Dec). Jaysingh:** "Which shop is best?" Good: Shahupuri sells most in the week. Best by profit is another question: rent and people for each shop need a cost centre. A nice next step, not today.

**Final checkpoint (as on 11 Dec 2026)**

| Account | Dr | Cr |
|---|---|---|
| Cost of Goods Sold | 1,78,70,214 |  |
| Salaries | 14,88,000 |  |
| Shop Fittings and Tills | 12,40,000 |  |
| Shop Rent | 10,26,000 |  |
| Stock In Hand | 6,32,002 |  |
| Shop Deposits | 6,00,000 |  |
| Panhalika Sahakari Bank | 4,30,619 |  |
| Electricity | 3,18,400 |  |
| Shop Expenses | 1,47,900 |  |
| Stock Loss | 65,312 |  |
| Cash Shortage | 38,455 |  |
| Input Tax CGST | 33,145.50 |  |
| Input Tax SGST | 33,145.50 |  |
| UPI and Card Charges | 21,300 |  |
| Debtors | 16,080 |  |
| Input Tax IGST | 6,668.80 |  |
| Cash Rajarampuri | 3,000 |  |
| Cash Shahupuri | 3,000 |  |
| Cash Tarabai Park | 3,000 |  |
| Cash Kasba Bawada | 3,000 |  |
| Round Off | 0.17 |  |
| Sales |  | 2,17,97,971.41 |
| Term Loan |  | 9,00,000 |
| Capital: Jaysingh Bhosale |  | 7,88,722 |
| Creditors |  | 4,05,836 |
| Output Tax CGST |  | 43,356.28 |
| Output Tax SGST |  | 43,356.28 |

- Total **2,39,79,241.97**. Suppliers Sahyagirika Foods Pvt Ltd 1,90,008; Krushnavati Distributors 1,41,303; Mansinghika Agencies 74,525.

## 9. Scoring guide

| Area | Points | How to score |
|---|---|---|
| Discovery | 15 | 1.5 per hidden fact, cap 15 |
| Requirements and scoping | 15 | A shop's day on paper (6), internet said plainly (5), scales later (4) |
| Configuration correctness | 25 | Checkpoints M3, M5, M6, final: minus 2 per Fix at first check. More than 5 hints in a milestone: minus 2 |
| Data and reconciliation | 20 | Barcodes and sugar (6), stock in five places (4), 20 closings with differences (6), pattern found by person and day (4) |
| Client communication and curveballs | 15 | Nitin asked, not accused (5), prices after the tax cut (4), dead line at 7 pm (6) |
| Documentation and handover | 10 | Closing a till on one card, with a picture |

Critical failures (cap 60): Trial Balance not balanced, Temporary Opening not zero, an accusation in writing without proof.

## 10. What was checked, and what to verify
Tried on 25 Dec 2026 on a private test site (first ERPNext 16.64, then 16.60).
- 20 shop days with GST inside the price and two payment modes, transfers, purchases: the books match, 6 paise of rounding.
- The second item with one barcode is refused.
- A new site has no GST template for 40%.
- Not tried: a barcode scanner, the till screen for these shops (IMP-06 has the notes on it).

VERIFY: all GST rates (40% on cola, 5% on packed food), the rule on passing on a tax cut, prices above or below the printed MRP.
