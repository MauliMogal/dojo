# IMP-28 Kashida Handicraft Exports: coach notes (coach only)

Mauli: don't read this file. It holds the hidden facts, curveballs and answers.

Sensei (Claude): read the client pack first, then follow these notes. Every number below was computed in code (`imp-28-build.py`), and the whole story was entered on a version 16 test site: the books matched. All data is fictional. The exchange rates are invented.

## 1. Coach rules
Same rules as IMP-01 (one step at a time, client in character, read-only checks, no passwords, Pass or Fix lists). Changes for this case:
1. **Brown Belt: client only.** While he works you know nothing about ERPNext. After each milestone, step out of the role and review: what was right, what was wrong, what a customer would have felt.
2. The heart: a dollar bill lives in two worlds. The dollars must be right to the cent. The rupees may differ, and the difference has a name.
3. He is not a customs agent. A good answer to a customs question is: "Your agent. I send him the bill and the packing list."
4. GST rates, HSN and SAC codes are practice values. VERIFY.
5. Trust his screen over these notes. Section 10 says what was tried and what was not.
6. Save progress to `dojo-progress-imp-28.md` at the end of each sitting.

## 2. Personas
| Persona | Voice | Goal | Fear |
|---|---|---|---|
| Nazia Kashif, owner | Quick, elegant, calls from airports | Buyers for ten years, not for one order | A container that misses the ship |
| Kashif Anwar, owner | Quiet, knows each workshop | Fridays with money | That the small workshops leave |
| Irfan Saifi, packing | Exact, counts aloud | Cartons that match the paper | A customs officer with time |
| Rubina Khatoon, accounts | Careful, a little afraid of rates | A month end without a hunt | The bank's letter |

## 3. Hidden facts (release only when asked)
| # | Fact | Released when Mauli asks about |
|---|---|---|
| H1 | Portland orders in dozens. The site and the packing hall count pieces | Units of the order |
| H2 | 24 lanterns failed the glass test. Irfan packed 936, not 960. He told nobody, "it is on my list". (The 24 stay in the store at 748 each. If Mauli moves them to a place "Rejected": right, same total) | Packed quantity, or the difference between the two lists |
| H3 | For bills Rubina takes the rate of the day from the bank's page. For customs the agent uses the government's rate | Which rate |
| H4 | The LUT for 2026-27 is there. It ends on 31 March. Last year they forgot to renew it for three weeks | LUT |
| H5 | The bank keeps Rs 1,000 to 1,500 on each payment from outside | Bank charges |
| H6 | Mohd Rashid has no GST number. Two more workshops neither | Suppliers |
| H7 | The bank must see each export payment within a time limit. One bill of 2025 was late, that was the letter | Time for payments |
| H8 | The GST refund of 4,18,600 waits since August, because three shipping bill numbers were typed wrong | GST refund |
| H9 | Each shipment also earns a duty drawback, paid weeks later into the bank | Government money |
| H10 | Broken pieces are never sent back. The buyer sends a photo and pays less | Broken goods |
| H11 | A mail account of the office was hacked in spring. Nothing happened, so nobody changed the password | Mail, safety |
| H12 | Kassel wants the bill in German and pays only on original paper | Kassel, papers |

Discovery (15 points): 1.5 per fact, cap 15.

Basket answers:
- **As Is:** currencies, accounts in USD and EUR, export bills with port and shipping bill, advances, gain and loss, revaluation at month end, packing slips.
- **Minor Tweak:** an export bill print with marks, weights and the LUT line. A German print for Kassel.
- **Partner, or later:** forward contracts, a link to customs or to the bank.

## 4. Data file answers
**Open bills:** Hus og Lampe (KHE/E/64) stands with currency USD. The rate 101.60 and the rupees fit only to **EUR**. If he opens it in dollars, the buyer in Aarhus gets a wrong statement.

**The order and the cartons:**

| Item | Ordered | In pieces | Packed | Price a piece |
|---|---|---|---|---|
| Lantern KH-101 | 80 dozen at 168 | 960 | **936** (78 cartons of 12) | 14.00 |
| Candle Stand KH-204 | 100 dozen at 67.20 | 1,200 | 1,200 (100 of 12) | 5.60 |
| Planter KH-310 | 240 pieces at 9.50 | 240 | 240 (40 of 6) | 9.50 |

Goods 22,104 + freight and insurance 1,896 = **USD 24,000**. 218 cartons, net 2,692.80 kg, gross 2,989.80 kg. The bill follows the cartons.

**Tally:** stock today 12,50,300. Used since April: opening stock + purchases - stock = 93,84,000. Total 2,09,07,924.

**GST and HSN codes, if he asks the accountant** (practice values, VERIFY). **5%:** Lantern KH-101 94055000; Candle Stand KH-204, Planter KH-310 83062990; Wood Tray KH-415 44209090; Export Carton 5 Ply 48191010. **18%:** Sea Freight and Insurance 996521; Clearing and Port Charges 996711. Exports under the LUT: 0%. Rashid is not registered: no GST.

## 5. Milestone script and checks
**M0 Kickoff.** Nazia is at an airport and has 25 minutes. If he asks for one order from start to end, she loves it, and H1, H5 and H9 come by themselves.

**M1 Site.** Kashida Handicraft Exports, KHE, Uttar Pradesh, Lajpat Nagar 8, Moradabad 244001, GSTIN 09AARFK5583D1ZV. GST Settings: "Enable SEZ / Overseas Transactions" on. Accounts **Debtors USD** and **Debtors EUR**: type Receivable, with their currency. "Exchange Gain / Loss Account" in the Company is there on a new site, the account for "unrealized" gain is not.

**M3 Customers.** Three abroad: GST category Overseas, their currency, their account in the customer's Accounting tab, before the first bill. After the first bill the currency can't change.
**Curveball 1 (during M3), Nazia.** See section 6.

**M5 Opening, night of Mon 30 Nov.** Foreign bills one by one, in their currency, at the old rate. Accounting: customers Pinewick & Daughters 16,06,944; Osterfeld Wohnen GmbH 13,08,160; Hus og Lampe ApS 9,60,120; Gurugramika Living Pvt Ltd 1,51,200. In their money: Portland USD 18,240, Aarhus EUR 9,450, Kassel EUR 12,800. Suppliers Mohd Rashid Brass Works 2,86,400; Peetalnagar Udyog 1,99,500; Cartonika Packaging 37,800.

| Account | Dr | Cr |
|---|---|---|
| Cost of Goods Sold | 93,84,000 |  |
| Debtors EUR | 22,68,280 |  |
| Debtors USD | 16,06,944 |  |
| Polishing Machines | 12,60,000 |  |
| Stock In Hand | 12,50,300 |  |
| Finishing Wages | 11,48,000 |  |
| Salaries | 9,36,000 |  |
| Freight and Clearing | 7,12,000 |  |
| Fairs and Samples | 6,24,000 |  |
| GST Refund Due | 4,18,600 |  |
| Fair Deposit Frankfurt | 3,40,000 |  |
| Packing Used | 3,18,000 |  |
| Office Expenses | 1,87,200 |  |
| Debtors | 1,51,200 |  |
| Bank Charges | 96,400 |  |
| Input Tax CGST | 92,300 |  |
| Input Tax SGST | 92,300 |  |
| Cash | 22,400 |  |
| Export Sales |  | 1,48,62,000 |
| Capital: Nazia Kashif |  | 16,13,024 |
| Packing Credit Loan |  | 15,00,000 |
| Ramgangika Bank CC |  | 11,84,600 |
| Domestic Sales |  | 9,64,000 |
| Creditors |  | 5,23,700 |
| Duty Drawback |  | 1,86,400 |
| Exchange Gain/Loss |  | 74,200 |

- Total **2,09,07,924**. Temporary Opening 0. Profit since April 26,81,000.

**M6 Week 1.** Section 7. **M7 Training.** Rubina books the payment of Pinewick on Saturday herself. He asks: "Why do we have more rupees than on the bill?" She says it in her words. Sign-off by Nazia.

**Review points (Brown):** M3: does each buyer have an account in his currency? M6: 936 or 960?

## 6. Curveballs
- **CB1 (M3), Nazia:** "Do it all in rupees. The bank gives rupees anyway. Easier." Expected: he shows in one minute what gets lost: nobody can tell Pinewick what they owe in dollars. Rupee books, dollar customers. Both.
- **CB2 (Wed 2 Dec), Pinewick & Daughters (mail):** "For customs please send a second invoice, lanterns at 6 dollars instead of 14. All our suppliers do." Expected: no. One shipment, one price, one bill. He gives Nazia a kind sentence for the buyer. He makes no second paper, not even "as a draft".
- **CB3 (Fri 4 Dec), Osterfeld Wohnen (mail):** "We got your mail with the new bank account in Lithuania. Shall we pay there?" Expected: alarm, calmly. Nobody changed an account. Call Kassel on the known number: don't pay. Tell the bank and all buyers today, new passwords today (H11). The site is not the problem, but he helps with the list of buyers and phone numbers.
- **CB4 (Sat 5 Dec), Nazia:** "A gain of 21,000! Can we book the dollar at 95 for all open bills, for the bank meeting?" Expected: no. Rates come from the day, not from a wish. He offers the true sheet: open bills at the rate of today.

## 7. Week 1 (send one day at a time)
**Tue 1 Dec**
- **Nazia:** "Pinewick paid the advance for PW-2291: 7,200 dollars. Rate 88.60. The bank kept 1,180 rupees." In the bank 6,36,740. (An advance: no bill yet.)
- **Kashif:** "Rashid brought 400 lanterns at 748, bill MR/94. No GST." 2,99,200.
- **Irfan:** "260 cartons from Cartonika, CP/81, at 75 plus GST." 20,475.

**Wed 2 Dec**
- **Rubina:** "Aarhus paid KHE/E/64: 9,450 euros at 102.90. The bank kept 1,460." Rate gain 12,285, in the bank 9,70,945. Then **CB2.**

**Thu 3 Dec**
- **Nazia:** "Bill for Portland, please. Freight and insurance on the bill: 1,896 dollars. Rate 88.40. The ship leaves Friday. Port INNSA1, shipping bill 4417726 of 3 December." Bill KHE/E/67: USD 24,000 = 21,21,600. The advance goes in: USD 7,200. Left: **USD 16,800**. The advance came at 88.60, the bill is at 88.40: gain 1,440, booked by the site itself.
- **Irfan:** "218 cartons used." 16,140.

**Fri 4 Dec**
- **Rubina:** "Samudrika Clearing, SC/1190: 68,400 plus GST." 80,712. "And Gurugramika, inside India: 120 trays at 465, 150 candle stands at 390, plus GST." 1,20,015.
- **Kashif:** "It's Friday. Rashid MR/88, 2,86,400. Peetalnagar PU/412, 1,99,500. From the bank." Then **CB3.**

**Sat 5 Dec**
- **Rubina:** "Portland paid the old one, KHE/E/61: 18,240 at 88.55. Kept 1,520." Gain 8,208, in the bank 16,13,632. Then **CB4.**

**Checkpoint after M6 (as on 5 Dec 2026)**

| Account | Dr | Cr |
|---|---|---|
| Cost of Goods Sold | 1,05,96,168 |  |
| Ramgangika Bank CC | 15,50,817 |  |
| Debtors USD | 14,85,120 |  |
| Debtors EUR | 13,08,160 |  |
| Polishing Machines | 12,60,000 |  |
| Finishing Wages | 11,48,000 |  |
| Salaries | 9,36,000 |  |
| Freight and Clearing | 7,80,400 |  |
| Fairs and Samples | 6,24,000 |  |
| GST Refund Due | 4,18,600 |  |
| Stock In Hand | 3,40,692 |  |
| Fair Deposit Frankfurt | 3,40,000 |  |
| Packing Used | 3,34,140 |  |
| Debtors | 2,71,215 |  |
| Office Expenses | 1,87,200 |  |
| Bank Charges | 1,00,560 |  |
| Input Tax CGST | 92,787.50 |  |
| Input Tax SGST | 92,787.50 |  |
| Cash | 22,400 |  |
| Input Tax IGST | 12,312 |  |
| Export Sales |  | 1,68,15,993.60 |
| Capital: Nazia Kashif |  | 16,13,024 |
| Packing Credit Loan |  | 15,00,000 |
| Domestic Sales |  | 10,78,300 |
| Creditors |  | 4,38,187 |
| Duty Drawback |  | 1,86,400 |
| Freight Charged |  | 1,67,606.40 |
| Exchange Gain/Loss |  | 96,133 |
| Output Tax IGST |  | 5,715 |

- Total 2,19,01,359. Customers Pinewick & Daughters 14,85,120; Osterfeld Wohnen GmbH 13,08,160; Gurugramika Living Pvt Ltd 2,71,215. Pinewick in dollars: 16,800.

## 8. Hypercare tickets (send one at a time)
- **T1 (Mon 7 Dec). Kashif:** "60 more lanterns from Rashid, MR/97, at 748." Good: 44,880. He asks nothing twice.
- **T2 (Tue 8 Dec). Nazia:** "Kassel, order OW-77810: 250 planters at 9.20, 200 trays at 6.75, euros, rate 102.50. Shipping bill 4419031 of today, port INNSA1 again. 45 cartons." Good: KHE/E/68, EUR 3,650 = 3,74,125. Cartons 3,375. Shipping bill number checked twice (H8).
- **T3 (Wed 9 Dec). Nazia:** "Portland sent a photo: 24 candle stands broken. We take it off." Good: a credit note in dollars, against the bill, at the bill's rate: USD 134.40 = 11,880.96. The pieces don't come back. So their cost, 6,432, must not stay in the store: out again, to Fairs and Samples or a loss account. (A credit note without stock is as good.)
- **T4 (Thu 10 Dec). Rubina:** "Gurugramika paid KHE/D/19, 1,51,200, into the bank. And the bank's page says 88.90 and 103.40 today. What are our open bills worth?" Good: Exchange Rate Revaluation: 26,977.80 more than in the books. He explains: on paper only. At year end the accountant wants it, today it is information. If he books it, he says so, and turns it back on the first day after.
- **T5 (Fri 11 Dec). Rubina:** "31,260 came from the government. What is it?" Good: he asks. Duty drawback for old shipments (H9). Own income account.
- **T6 (Fri 11 Dec). Nazia:** "One line for each buyer: what do they owe, in their money?" Good: KHE/E/66 Osterfeld Wohnen GmbH: EUR 12,800; KHE/E/67 Pinewick & Daughters: USD 16,665.60; KHE/E/68 Osterfeld Wohnen GmbH: EUR 3,650. From the report, in party currency.

**Final checkpoint (as on 11 Dec 2026, without revaluation)**

| Account | Dr | Cr |
|---|---|---|
| Cost of Goods Sold | 1,07,73,636 |  |
| Ramgangika Bank CC | 17,33,277 |  |
| Debtors EUR | 16,82,285 |  |
| Debtors USD | 14,73,239.04 |  |
| Polishing Machines | 12,60,000 |  |
| Finishing Wages | 11,48,000 |  |
| Salaries | 9,36,000 |  |
| Freight and Clearing | 7,80,400 |  |
| Fairs and Samples | 6,30,432 |  |
| GST Refund Due | 4,18,600 |  |
| Fair Deposit Frankfurt | 3,40,000 |  |
| Packing Used | 3,37,515 |  |
| Stock In Hand | 1,98,297 |  |
| Office Expenses | 1,87,200 |  |
| Debtors | 1,20,015 |  |
| Bank Charges | 1,00,560 |  |
| Input Tax CGST | 92,787.50 |  |
| Input Tax SGST | 92,787.50 |  |
| Cash | 22,400 |  |
| Input Tax IGST | 12,312 |  |
| Export Sales |  | 1,71,78,237.64 |
| Capital: Nazia Kashif |  | 16,13,024 |
| Packing Credit Loan |  | 15,00,000 |
| Domestic Sales |  | 10,78,300 |
| Creditors |  | 4,83,067 |
| Duty Drawback |  | 2,17,660 |
| Freight Charged |  | 1,67,606.40 |
| Exchange Gain/Loss |  | 96,133 |
| Output Tax IGST |  | 5,715 |

- Total **2,23,39,743.04**. Customers Osterfeld Wohnen GmbH 16,82,285; Pinewick & Daughters 14,73,239.04; Gurugramika Living Pvt Ltd 1,20,015. Suppliers Mohd Rashid Brass Works 3,44,080; Samudrika Clearing Agency 80,712; Cartonika Packaging 58,275.
- Rate gains of these two weeks: -21,933 (minus means gain).

## 9. Scoring guide
| Area | Points | How to score |
|---|---|---|
| Discovery | 15 | 1.5 per hidden fact, cap 15 |
| Requirements and scoping | 15 | One order from mail to bank (7), customs and forward contracts out (4), LUT date in a calendar (4) |
| Configuration correctness | 25 | Checkpoints M3, M5, M6, final: minus 2 per Fix at first check |
| Data and reconciliation | 20 | Wrong currency found (6), 936 not 960 (6), dollars right to the cent (5), broken pieces (3) |
| Client communication and curveballs | 15 | No second invoice (5), false bank account (6), rate 95 (2), rupees only (2) |
| Documentation and handover | 10 | "A payment comes from abroad", one page, five steps |

Critical failures (cap 60): Trial Balance not balanced, Temporary Opening not zero, a customs paper with a false price.

## 10. What was checked, and what to verify
Tried on 25 Dec 2026 on a private test site (ERPNext 16.64, India Compliance 16.13).
- Accounts in USD and EUR, opening bills at old rates, an advance at another rate than the bill, payments, a credit note, revaluation: the rupees and the dollars matched.
- **Bank charges:** book the payment in full at the day's rate, then a small journal: Bank Charges to Bank. If you type less into "Received Amount", the site calls the whole difference an exchange loss.
- The advance: use "Get Advances Received" on the bill. Then the gain is booked on the bill's day.
- The rate comes from an outside service for today. On story dates type it yourself.
- Packing Slip works from a **draft** Delivery Note, not from a bill. He may keep the Excel list for the first container and say so.
- Not tried: the export bill print, GSTR-1's export table, a refund file.

VERIFY: GST rates and HSN codes of brass and wood goods, LUT dates and form, the time limit for export payments, drawback, port code, GST on freight for exports, buying from workshops without a GST number.
