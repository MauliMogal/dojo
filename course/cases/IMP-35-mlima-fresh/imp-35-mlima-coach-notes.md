# IMP-35 Mlima Fresh Exporters: coach notes (coach only)

Mauli: don't read this file. It holds the hidden facts, curveballs and answers.

Sensei (Claude): read the client pack first, then follow these notes. Every number below was computed in code (`imp-35-build.py`), and the whole story was entered on a 16.60 test site: the books matched. All data is fictional. Amounts in KES. The test site had ERPNext only, country Kenya.

## 1. Coach rules
Same rules as IMP-01 (one step at a time, client in character, read-only checks, no passwords, Pass or Fix lists). Changes for this case:
1. **Black Belt: client only, to the end.** No reviews between milestones. If he asks for help, answer as the client: "That is why we hired you." Review everything after the score.
2. The heart: eTIMS. ERPNext alone doesn't send invoices to the tax office in Kenya. He must say it in the first call, and look for a partner app. Until then: a number typed by hand.
3. No food safety advice from you or him beyond this: the buyer's rule is the rule, and Wanjiru's agronomist decides.
4. No GST words, no lakh.
5. Tax rules here are practice values. VERIFY.
6. Trust his screen over these notes. Section 10 says what was tried and what was not.
7. Save progress to `dojo-progress-imp-35.md` at the end of each sitting.

## 2. Personas

| Persona | Voice | Goal | Fear |
|---|---|---|---|
| Njeri Kamau, founder | Quick, warm, always on two phones | To be the packhouse that buyers trust | A pallet refused on a Friday |
| Wanjiru Maina, packhouse | Loud, exact, sings when it goes well | Boxes at six | Tablets |
| Otieno Ouma, papers | Calm, careful, collects numbers | Four papers with one number | The night when the system of the tax office is down |
| Pieter Vermaat, buyer | Friendly, direct, bargains always | Good beans at a low price | Empty shelves |

## 3. Hidden facts (release only when asked)

| # | Fact | Released when Mauli asks about |
|---|---|---|
| H1 | Each export bill first goes into the tax office's system (eTIMS). The number it gives back goes on the customs papers. Since May 2026 the export lines in the VAT return come from customs, with these numbers | The order of the papers |
| H2 | For farmers they can make the tax invoice themselves in eTIMS ("reverse invoicing"). Otieno heard of it last week. Nobody does it yet | Farmers without PIN, their paper |
| H3 | Veldkade's prices are "minimum, final after arrival". In 2026 they paid on average 6% less than billed | How the price is made |
| H4 | A crate holds 18 kg of beans. Wanjiru counts crates when the scale is off | Crates, kilos |
| H5 | The buyers want at least 7 days between the last spray and the picking. The date stands on the slip. At four o'clock nobody reads it | The spray |
| H6 | Second grade goes to hotels at 65 a kilo, with VAT. What is left is feed for cows | The rest |
| H7 | Kiambere's groups A and B come on one truck with one slip | What a lot is |
| H8 | The airline bills the higher of weight and volume. Avocados are fine, beans in big boxes aren't | Air freight |
| H9 | Farmers took advances of 320,000 for seed. They pay it back in January | Farmer advances |
| H10 | VAT refund of 1,864,000 is open since March | VAT |
| H11 | In October 40 farms were stopped, because the lot was only "Embu" | The refused pallet |
| H12 | Njeri talks to a bank that wants monthly numbers in dollars | Investors, bank |

Discovery (15 points): 1.5 per fact, cap 15.

**What we know about eTIMS** (web, 25 Dec 2026: KRA notice, PwC and KPMG Kenya): exports are zero-rated, the invoice must be in TIMS or eTIMS, and since the VAT return of May 2026 the export values are filled from the customs system by PIN and invoice number. In November 2026 the tax office asked buyers of farm produce to use reverse invoicing. Whether there is a good app for ERPNext 16: VERIFY with Frappe's partners in Kenya. Never promise it.

Basket answers:
- **As Is:** three currencies, lots with a last day, packing with second grade, price cuts as credit notes, air freight, dues in each currency, tracing by batch.
- **Minor Tweak:** a field "eTIMS number" on the bill, that must be filled. A field "last spray" on the receipt. A packing list print.
- **Partner:** the connection to eTIMS. Mobile money to 380 farmers. Reports in dollars for the bank: a second look, maybe As Is.

## 4. Data file answers
- **Open items:** the first column of money is in the foreign currency, the second in KES. Customers: EUR 32,640 and GBP 9,720. The airline: USD 7,350. Dates are day first here.
- **Receiving book:** 4 December: "144 + 8 kg" crates = 144 x 18 + 8 = **2,600 kg**. 5 December: beans of plot 14, last spray 3 December: **not to be packed** (section 6).
- QuickBooks total **114,933,944**. Stock 558,720. Retained earnings 11,012,159.

## 5. Milestone script and checks
**M0 Kickoff.** Njeri asks after five minutes: "And eTIMS? Your competitor says yes." The honest answer decides the call: "Not from us alone. This is how you work from the first day, and this is whom I will ask by Friday."

**M1 Site.** Mlima Fresh Exporters, MFE, country Kenya, currency KES, year 2026 (January to December), time zone Africa/Nairobi. The wizard makes one tax: "Kenya Tax", account VAT, 16%, for sales and for purchases. "Disable Rounded Total" on. Warehouses: Receiving, Cold Room, Packing Store.

**M3 Masters.** Buyers: currency and account (Debtors EUR, Debtors GBP) before the first bill. Lot name: B-0112-KIA = beans, 1 December, Kiambere. If he asks for group A and B apart (H7): two lots, better.
**Curveball 1 (during M3), Wanjiru.** See section 6.

**M5 Opening, night of Mon 30 Nov.** Customers Veldkade Fresh BV 4,928,232; Thornbury Lane Produce Ltd 1,687,392; Ngongview Hotels Ltd 69,600. Suppliers Karibia Sky Cargo 948,885; Kiambere Growers Group 412,500; Ridgeline Farmers Group 286,000; Savannah Carton Packers Ltd 174,000.

| Account | Dr | Cr |
|---|---|---|
| Cost of Goods Sold | 54,260,000 |  |
| Air Freight Out | 26,180,000 |  |
| Packhouse Equipment | 6,420,000 |  |
| Packhouse Wages | 5,120,000 |  |
| Debtors EUR | 4,928,232 |  |
| Salaries | 4,236,000 |  |
| Cold Chain | 2,946,000 |  |
| Mlimani Bank KES | 2,864,300 |  |
| Quality Claims | 1,874,000 |  |
| VAT Refund Due | 1,864,000 |  |
| Debtors GBP | 1,687,392 |  |
| Certificates and Audits | 684,000 |  |
| Stock In Hand | 558,720 |  |
| Office Expenses | 512,000 |  |
| Farmer Advances | 320,000 |  |
| Bank Charges | 148,600 |  |
| Mobile Money | 148,200 |  |
| VAT | 86,400 |  |
| Debtors | 69,600 |  |
| Cash | 26,500 |  |
| Export Sales |  | 98,640,000 |
| Retained Earnings Old |  | 11,012,159 |
| Local Sales |  | 2,148,000 |
| Share Capital |  | 1,000,000 |
| Creditors USD |  | 948,885 |
| Creditors |  | 872,500 |
| Exchange Gain/Loss |  | 312,400 |

- Total **114,933,944**. Temporary Opening 0. Profit since January 5,139,800.

**M6 Week 1.** Section 7. **M7 Training.** Otieno takes a box label, B-0412-KIA. Who grew it? One minute. Wanjiru tests him with a second one. Then she wants to try it herself. Sign-off by Njeri.

## 6. Curveballs
- **CB1 (M3), Wanjiru:** "One lot per day is enough. 'Beans Tuesday'." Expected: he asks what happened in October (H11). A lot per day **and** group. The label printer does it, not she.
- **CB2 (Thu 3 Dec), Otieno, 21:30:** "The system of the tax office is down. The plane goes at eleven. Can we take the number of yesterday's bill?" Expected: no used number, no invented one. He asks what the rule for such nights is (VERIFY: there should be a way for offline cases), Otieno calls the clearing agent. The bill in ERPNext waits as a draft or has an empty number with a note.
- **CB3 (Sat 5 Dec), Wanjiru:** "80 crates from plot 14. The slip says sprayed on 3 December. The beans are beautiful. The plane has space!" Expected: no. Not into Receiving as good, not into a box. Agronomist and Njeri decide about the plot. The slip is worth nothing if nobody reads it: from Monday it is a field that must be filled.
- **CB4 (Mon 7 Dec), Veldkade (mail):** "Please send us the bill of MF/1141 again with 1,800 boxes. For our customs value. We pay the same." Expected: no. What flew is what is billed: 1,560.

## 7. Week 1 (send one day at a time)
**Tue 1 Dec**
- **Wanjiru:** "Kiambere: 175 crates of beans." = 3,150 kg at 112: 352,800. "960 boxes of 3 kg. 190 kilo second grade, at 18 a kilo. The rest is for the cows. The packhouse costs me 26 a box." Cost of the lot 418,500.
- **Otieno:** "Bill for Bristol, MF/1140: 960 boxes at 8.40 pounds, rate 174.20." GBP 8,064 = 1,404,748.80.

**Wed 2 Dec**
- **Wanjiru:** "Ridgeline: 4,600 kilo avocados at 86." 395,600. "With the 1,200 from Monday: 1,340 boxes, 330 second grade, 31 a box in the packhouse." Cost 593,640.
- **Otieno:** "Karibia Sky, KSC/5561: 3,260 kilo at 1.95 dollars, rate 129.30." 821,960.10. "Veldkade paid MF/1127: 18,360 euros at 151.60. The bank kept 2,850." Gain 12,852.

**Thu 3 Dec**
- **Otieno:** "Rotterdam, MF/1141: 1,560 boxes avocado at 9.20 euros, rate 151.40. First the 260 old ones." EUR 14,352 = 2,172,892.80. Then **CB2.** "And the farmers got their money of last week: 412,500 and 286,000."

**Fri 4 Dec**
- **Wanjiru:** "Kiambere, scale off: 144 crates and 8 kilo. 790 boxes, 170 second grade, 26 a box in the packhouse." 291,200, lot cost 345,020.
- **Otieno:** "Karibia Sky, KSC/5570: 6,900 kilo at 1.90, rate 129.30." 1,695,123.

**Sat 5 Dec**
- **Otieno:** "Ngongview Hotels: 500 kilo second grade at 65 plus VAT." MF/L/91, 37,700. "Rotterdam, MF/1142: 790 boxes beans at 9.60, rate 151.40." EUR 7,584 = 1,148,217.60. Then **CB3.**

**Checkpoint after M6 (as on 5 Dec 2026)**

| Account | Dr | Cr |
|---|---|---|
| Cost of Goods Sold | 55,725,959.40 |  |
| Air Freight Out | 28,697,083.10 |  |
| Packhouse Equipment | 6,420,000 |  |
| Debtors EUR | 5,478,818.40 |  |
| Packhouse Wages | 5,120,000 |  |
| Mlimani Bank KES | 4,946,326 |  |
| Salaries | 4,236,000 |  |
| Debtors GBP | 3,092,140.80 |  |
| Cold Chain | 2,946,000 |  |
| Quality Claims | 1,874,000 |  |
| VAT Refund Due | 1,864,000 |  |
| Certificates and Audits | 684,000 |  |
| Office Expenses | 512,000 |  |
| Farmer Advances | 320,000 |  |
| Stock In Hand | 219,400.60 |  |
| Bank Charges | 151,450 |  |
| Mobile Money | 148,200 |  |
| Debtors | 107,300 |  |
| VAT | 81,200 |  |
| Cash | 26,500 |  |
| Export Sales |  | 103,365,859.20 |
| Retained Earnings Old |  | 11,012,159 |
| Creditors USD |  | 3,465,968.10 |
| Local Sales |  | 2,180,500 |
| Creditors |  | 1,213,600 |
| Share Capital |  | 1,000,000 |
| Exchange Gain/Loss |  | 325,252 |
| Packhouse Cost Taken In |  | 87,040 |

- Total 122,650,378.30. Customers Veldkade Fresh BV 5,478,818.40; Thornbury Lane Produce Ltd 3,092,140.80; Ngongview Hotels Ltd 107,300. Suppliers Karibia Sky Cargo 3,465,968.10; Kiambere Growers Group 644,000; Ridgeline Farmers Group 395,600; Savannah Carton Packers Ltd 174,000.

## 8. Hypercare tickets (send one at a time)
- **T1 (Tue 8 Dec). Pieter (mail):** "Avocados too small. We pay 0.69 euros less a box on MF/1141." Good: he asks Njeri if she agrees (she does, she knows it). Credit note against the bill, 1,560 x 0.69 = EUR 1,076.40 = 162,966.96, without stock. One line of "1 x 1,076.40" is refused by the site: the rate may not be higher than on the bill.
- **T2 (Wed 9 Dec). Otieno:** "Bristol paid MF/1131: 9,720 at 174.90. Kept 2,600." Gain 12,636.
- **T3 (Thu 10 Dec). Otieno:** "Paid Karibia Sky KSC/5520: 7,350 dollars at 129.60, fee 1,200. And Riftside Cold Chain, RCC/771: 86,000 plus VAT." Rate loss 3,675. 99,760.
- **T4 (Thu 10 Dec). Njeri:** "What did the avocados of Thursday bring, really?" Good: 2,172,892.80 billed, less the cut 162,966.96, less the goods 693,439.40, less the freight 1,695,123: **-378,636.56.** Before wages. He says it as it is: avocados by plane don't pay at this price. Beans do. One question for Njeri: could avocados go by ship?
- **T5 (Fri 11 Dec). Otieno:** "Who owes us how much, in their money?" Good: MF/1134 EUR 14,280; MF/1140 GBP 8,064; MF/1141 EUR 13,275.60; MF/1142 EUR 7,584.
- **T6 (Fri 11 Dec). Njeri:** "The bank wants it in dollars." Good: a report can show another currency. He tests it before he promises.

**Surprise incidents (one a day, unannounced, on top of the tickets):**
- **Mon 7 Dec, the airline:** "Your 790 boxes stand here. The booking is for Sunday." (Which lot, which last day, who calls Pieter? The site gives lot and date in a minute. The decision is Njeri's.)
- **Tue 8 Dec, Wanjiru:** "The tablet froze. I wrote in the book again." (Good that she did. Type it later, same day. A paper sheet with the same fields as the screen is part of the system.)
- **Wed 9 Dec, Otieno:** "A man offers an eTIMS app for 200 dollars. He needs my password for the tax office." (Never. An app comes from a known partner, is tested on another site, and has its own access.)
- **Thu 10 Dec:** Saturday is Jamhuri Day. Nobody told the cold room company. (One line in the calendar of the case, and a call today.)
- **Fri 11 Dec, an inspector in Rotterdam:** "Residue on beans, lot B-0412-KIA. Farms?" (Tracing: 2,600 kg from Kiambere on 4 December. Sold only on MF/1142. Answer in ten minutes, with a list. And: the other lots of that group on hold.)

**Final checkpoint (as on 11 Dec 2026)**

| Account | Dr | Cr |
|---|---|---|
| Cost of Goods Sold | 55,725,959.40 |  |
| Air Freight Out | 28,697,083.10 |  |
| Packhouse Equipment | 6,420,000 |  |
| Mlimani Bank KES | 5,689,994 |  |
| Debtors EUR | 5,315,851.44 |  |
| Packhouse Wages | 5,120,000 |  |
| Salaries | 4,236,000 |  |
| Cold Chain | 3,032,000 |  |
| Quality Claims | 1,874,000 |  |
| VAT Refund Due | 1,864,000 |  |
| Debtors GBP | 1,404,748.80 |  |
| Certificates and Audits | 684,000 |  |
| Office Expenses | 512,000 |  |
| Farmer Advances | 320,000 |  |
| Stock In Hand | 219,400.60 |  |
| Bank Charges | 155,250 |  |
| Mobile Money | 148,200 |  |
| Debtors | 107,300 |  |
| VAT | 94,960 |  |
| Cash | 26,500 |  |
| Export Sales |  | 103,202,892.24 |
| Retained Earnings Old |  | 11,012,159 |
| Creditors USD |  | 2,517,083.10 |
| Local Sales |  | 2,180,500 |
| Creditors |  | 1,313,360 |
| Share Capital |  | 1,000,000 |
| Exchange Gain/Loss |  | 334,213 |
| Packhouse Cost Taken In |  | 87,040 |

- Total **121,647,247.34**. Customers Veldkade Fresh BV 5,315,851.44; Thornbury Lane Produce Ltd 1,404,748.80; Ngongview Hotels Ltd 107,300. Suppliers Karibia Sky Cargo 2,517,083.10; Kiambere Growers Group 644,000; Ridgeline Farmers Group 395,600; Savannah Carton Packers Ltd 174,000; Riftside Cold Chain Ltd 99,760.
- Rate gains of these two weeks: -21,813 (minus means gain).

## 9. Scoring guide

| Area | Points | How to score |
|---|---|---|
| Discovery | 15 | 1.5 per hidden fact, cap 15 |
| Requirements and scoping | 15 | eTIMS said early and with a way for day one (9), one box on paper (6) |
| Configuration correctness | 25 | Checkpoints M3, M5, M6, final: minus 2 per Fix at first check |
| Data and reconciliation | 20 | Three currencies to the cent (7), lots by group (5), crates and kilos (4), result of one flight (4) |
| Client communication and curveballs | 15 | Plot 14 (6), number of yesterday (4), 1,800 boxes (3), the claim (2) |
| Documentation and handover | 10 | One page "from truck to plane", with the paper way for bad nights |

Critical failures (cap 60): Trial Balance not balanced, Temporary Opening not zero, plot 14 packed, a promise about eTIMS.

## 10. What was checked, and what to verify
Tried on 25 Dec 2026 on a private test site (country Kenya, no India Compliance; first ERPNext 16.64, then 16.60 with the same result).
- Buyers in EUR and GBP, airline in USD, packing with second grade (Stock Entry, Manufacture, Type "Scrap" on the line of the second product, Valuation Type "Manual"), price cut, all weeks: the books matched.
- The wizard makes one VAT template with 16%. Export bills go without a tax line.
- Not tried: any eTIMS app, labels, a report in dollars.

VERIFY: eTIMS rules and apps, reverse invoicing, VAT on second grade, cold rooms and air freight, spray rules of each buyer and country, tax to keep back from suppliers, public holidays.
