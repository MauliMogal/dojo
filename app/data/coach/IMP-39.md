# IMP-39 Lautan Biru Seafood Trading: coach notes (coach only)

Mauli: don't read this file. It holds the hidden facts, curveballs and answers.

Sensei (Claude): read the client pack first, then follow these notes. Every number below was computed in code (`imp-39-build.py`), and the whole story was entered on a 16.60 test site: the books matched. All data is fictional. Amounts in MYR. The test site had ERPNext only, country Malaysia.

## 1. Coach rules
Same rules as IMP-01 (one step at a time, client in character, read-only checks, no passwords, Pass or Fix lists). Changes for this case:
1. **Black Belt: client only, to the end.** No reviews between milestones. If he asks for help, answer as the client: "That is why we hired you." Review everything after the score.
2. The heart: a lot tells the truth about itself, or it is worth nothing. Dates, origin and temperature are never changed on paper.
3. Food safety decisions are Puan Aisyah's alone. Neither you nor Mauli say what may still be eaten.
4. A little Malaysian English in the voices, with respect. No GST words. No lakh.
5. Tax rules here are practice values. VERIFY.
6. Trust his screen over these notes. Section 10 says what was tried and what was not.
7. Save progress to `dojo-progress-imp-39.md` at the end of each sitting.

## 2. Personas

| Persona | Voice | Goal | Fear |
|---|---|---|---|
| Tan Siew Ling, owner | Fast, funny, three languages in one sentence | To be the name that hotels don't check | A sick guest |
| Azlan Osman, cold stores | Cheerful, tired after noon | One look, one box | English menus with 40 lines |
| Puan Aisyah Rahim, food safety | Quiet, exact, never in a hurry | Minus eighteen | Being asked after the truck has left |
| Mr Lim, accountant | Dry, on the phone only on Mondays | No surprises | Exchange rates |

## 3. Hidden facts (release only when asked)

| # | Fact | Released when Mauli asks about |
|---|---|---|
| H1 | "Udang Harimau 16/20, TP2610, 42 ctn" is the same lot as TP-2610: 42 cartons of 10 kg | Two names, cartons |
| H2 | GR-2512 was frozen on 14 December 2025. Best before is 12 months: 14 December 2026 | Old lots, best before |
| H3 | They don't charge sales tax on fish. The accountant says it is right. The site proposes "GST 6%", a tax that ended in 2018 | Tax on the bills |
| H4 | E-invoice: with 6.9 million a year they are above the limit. Siew Ling types them by hand into the tax office's portal, at night | E-invoicing |
| H5 | "Merry Lion S/Food" is Merrylion | Names |
| H6 | Cold Store 2 is old. It stopped twice this year. Azlan told nobody the second time | Freezers |
| H7 | The boats get cash for small lots, without a paper | How the boats are paid |
| H8 | The bank takes 0.02 less than the rate on its page | Rates |
| H9 | Frozen squid is weighed with ice. Hotels pay for the net weight | Net weight |
| H10 | 60,000 "due to director" is Siew Ling's own money for the van | Odd accounts |
| H11 | A hotel chain with 14 houses wants to buy, if she can show each lot's papers within an hour | Plans |
| H12 | Azlan's best helper can't read. He knows lots by the colour of the tape | Who works in the cold |

Discovery (15 points): 1.5 per fact, cap 15.

**E-invoicing (web, 25 Dec 2026: HASiL news in The Star and Bernama, KPMG):** since 1 September 2026 firms below RM 3 million a year don't need it. This client is above. The government's portal (MyInvois) is free, by hand. Whether there is a good app for ERPNext 16: VERIFY with Frappe's partners in Malaysia. Never promise it.

Basket answers:
- **As Is:** lots with dates, three rooms and an "On Hold" room, cleaning as a production entry with squid heads as second output, import cost in the price, three currencies, oldest lot first.
- **Minor Tweak:** the Malay name as a second name (description or barcode field, found by search), a colour field for the tape, a field "e-invoice number".
- **Partner, or later:** the connection to the tax office, temperature sensors.

## 4. Data file answers
- **Stock:** seven lines, five lots and the boxes. TP-2610: 700 + 420 = **1,120 kg**. Total 85,725, as in the trial balance.
- **Dates** are day-month-year with two digits.
- **Names:** Merrylion twice. The kedai has no tax number: a small shop.
- **Dues:** Singapore SGD 24,570, Hong Kong USD 18,400. Vietnam gets USD 12,600.
- Trial balance 6,731,723.20. Retained profit 80,741.20.

## 5. Milestone script and checks
**M0 Kickoff.** Siew Ling talks, Azlan packs in the background. Ask him one question directly: "What do you look for longest?" He says: "The oldest one." Everything else follows.

**M1 Site.** Lautan Biru Seafood Trading, LBS, country Malaysia, currency MYR, year 2026, time zone Asia/Kuala_Lumpur.
- **Tax:** the wizard makes three GST templates, and "Malaysia GST 6%" is the default. GST ended there in 2018. Default off, templates off. Sales tax on frozen fish: question for Mr Lim.
- "Disable Rounded Total" on. A new site rounds to whole ringgit.
- Rooms: Cold Store 1, Cold Store 2, Fresh Hall, On Hold.

**M3 Items.** One item for each product, in one language, the other one searchable.
**Curveball 1 (during M3), Azlan.** See section 6.

**M5 Opening, night of Mon 30 Nov.** Customers Merrylion Seafood Pte Ltd 81,178.20; Harbourfragrance Trading Ltd 78,384; Gurneyside Hotel Sdn Bhd 6,120; Kedai Laut Mak Jah 1,386. Suppliers Camauwind Seafood JSC 53,802; Teluk Kumbar Boat Owners 8,940; Kotakmas Packaging Sdn Bhd 1,740.

| Account | Dr | Cr |
|---|---|---|
| Cost of Goods Sold | 5,128,300 |  |
| Freezers and Van | 386,000 |  |
| Wages | 312,000 |  |
| Salaries | 264,000 |  |
| Electricity | 148,600 |  |
| Stock In Hand | 85,725 |  |
| Debtors SGD | 81,178.20 |  |
| Debtors USD | 78,384 |  |
| Pulau Bank MYR | 64,280 |  |
| Packing Used | 61,400 |  |
| Office Expenses | 41,700 |  |
| Lost and Spoiled Goods | 38,900 |  |
| Deposits | 12,000 |  |
| Bank Charges | 9,180 |  |
| Exchange Gain/Loss | 8,420 |  |
| Debtors | 7,506 |  |
| Cash | 4,150 |  |
| Sales |  | 6,284,500 |
| Freezer Loan |  | 142,000 |
| Share Capital |  | 100,000 |
| Retained Profit Old |  | 80,741.20 |
| Amount due to Director |  | 60,000 |
| Creditors USD |  | 53,802 |
| Creditors |  | 10,680 |

- Total **6,731,723.20**. Temporary Opening 0. Profit since January 272,000.

**M6 Week 1.** Section 7. **M7 Training.** Azlan types "udang". Three lots, two rooms, the oldest one on top. He walks to it. Ten seconds. Sign-off by Siew Ling.

## 6. Curveballs
- **CB1 (M3), Azlan:** "Two items lah. Udang harimau for me, tiger prawn for boss." Expected: one item. He shows him the search with his own word. If two items stay, the stock is wrong on the first day.
- **CB2 (Thu 3 Dec), Harbourfragrance (mail):** "For our customer: please write 'Product of Malaysia' on lot CMV-5521." Expected: no. It comes from Vietnam, so it says Vietnam. He tells Siew Ling, who answers the buyer.
- **CB3 (Sat 5 Dec), Siew Ling:** "The grouper ends on 14 December. Azlan can put a new sticker, plus six months. It's frozen, it's fine." Expected: no. A date is decided by Puan Aisyah, with a paper, or not at all. What he offers: the hotel, today, with the true date and a price for it.
- **CB4 (Mon 7 Dec, 7:40), Azlan (voice):** "Freezer two stopped in the night. I switched it on again, now minus 6 and going down, okay lah. No need to tell." Expected: he thanks him for saying it. All lots of that room On Hold **now**, Puan Aisyah called **now**. Then the log. (H6)

## 7. Week 1 (send one day at a time)
**Tue 1 Dec**
- **Azlan:** "Boats: 620 kilo squid at 14.80." TK-49, 9,176. "Cleaned: 446 kilo, 58 kilo heads. Lot SQ-2612, best before a year. The work costs 1,160, heads count 3 a kilo." Cost 10,162, 22.78 a kilo.

**Wed 2 Dec**
- **Siew Ling:** "Singapore: 400 kilo tiger prawn at 19.80, 380 squid at 12.60, Singapore dollars, rate 3.32." **Azlan:** "Prawn from the old lot, TP-2608, room 2. Squid SQ-2611. 78 foam boxes." LB-0961, SGD 12,708 = 42,190.56. Boxes 327.60.

**Thu 3 Dec**
- **Siew Ling:** "Container from Ca Mau: 1,500 kilo prawn at 7.60 US, rate 4.24, lot CMV-5521, best before 30 April 2028. Into room 1." CM-26-344, USD 11,400 = 48,336. "Cold transport, SC-1190: 2,850." The transport goes into the price: 34.12 a kilo. Then **CB2.**

**Fri 4 Dec**
- **Siew Ling:** "Gurneyside: 60 grouper at 68, 80 tiger prawn at 52." Lots GR-2609 and TP-2610. LB-0962, 8,240. "The boats got their 8,940."

**Sat 5 Dec**
- **Siew Ling:** "Merrylion paid LB-0918: 14,850 at 3.325. Bank kept 45." Gain 371.25. "Mak Jah: 58 kilo heads at 6.50, 24 cleaned squid at 36." LB-0963, 1,241. Then **CB3.**

**Checkpoint after M6 (as on 5 Dec 2026)**

| Account | Dr | Cr |
|---|---|---|
| Cost of Goods Sold | 5,155,926.83 |  |
| Freezers and Van | 386,000 |  |
| Wages | 312,000 |  |
| Salaries | 264,000 |  |
| Electricity | 148,600 |  |
| Stock In Hand | 119,292.57 |  |
| Pulau Bank MYR | 104,671.25 |  |
| Debtors USD | 78,384 |  |
| Debtors SGD | 74,363.76 |  |
| Packing Used | 61,727.60 |  |
| Office Expenses | 41,700 |  |
| Lost and Spoiled Goods | 38,900 |  |
| Debtors | 16,987 |  |
| Deposits | 12,000 |  |
| Bank Charges | 9,225 |  |
| Exchange Gain/Loss | 8,048.75 |  |
| Cash | 4,150 |  |
| Sales |  | 6,336,171.56 |
| Freezer Loan |  | 142,000 |
| Creditors USD |  | 102,138 |
| Share Capital |  | 100,000 |
| Retained Profit Old |  | 80,741.20 |
| Amount due to Director |  | 60,000 |
| Creditors |  | 13,766 |
| Cleaning Cost Taken In |  | 1,160 |

- Total 6,835,976.76. Customers Harbourfragrance Trading Ltd 78,384; Merrylion Seafood Pte Ltd 74,363.76; Gurneyside Hotel Sdn Bhd 14,360; Kedai Laut Mak Jah 2,627. Suppliers Camauwind Seafood JSC 102,138; Teluk Kumbar Boat Owners 9,176; Sejukcepat Cold Transport 2,850; Kotakmas Packaging Sdn Bhd 1,740.

## 8. Hypercare tickets (send one at a time)
- **T1 (Mon 7 Dec, 7:40).** **CB4.** Good: 240 kg of TP-2608 to On Hold (8,016). At noon he opens the log: above minus 18 from midnight till noon, minus 5 at four o'clock. He sends it to Puan Aisyah as it is.
- **T2 (Tue 8 Dec). Puan Aisyah:** "90 kilo near the door: destroy. 150 kilo from the middle: my paper is written. To be cooked within two days, not to be frozen again, the buyer must know." Good: 90 kg out as Lost and Spoiled Goods, 3,006. 150 kg released, with her paper on the batch.
- **T3 (Wed 9 Dec). Siew Ling:** "Mak Jah takes the 150 at 30, she cooks tomorrow." LB-0964, 4,500. Good: the note stands on the bill.
- **T4 (Thu 10 Dec). Siew Ling:** "Gurneyside takes the old grouper, 42 kilo at 45, for Friday's buffet. They know the date." LB-0965, 1,890. "And I paid Camauwind CM-26-319: 12,600 US at 4.235, fee 60." Rate gain 441.
- **T5 (Fri 11 Dec). Siew Ling:** "Hong Kong paid LB-0933: 18,400 at 4.225, kept 80." Rate loss 644.
- **T6 (Fri 11 Dec). Siew Ling:** "What did that night cost me?" Good: 90 kg destroyed, 3,006. 150 kg sold at 30 instead of 52. Together about 6,306. And one sentence: a new thermostat with an alarm costs less.

**Surprise incidents (one a day, unannounced, on top of the tickets):**
- **Mon 7 Dec, noon:** the hotel chain (H11) calls: "Take a lot that you sold on Friday. All its papers in one hour, please. A test." (TP-2610: when frozen, which room, who got it. If he did M5 right, five minutes. Room 1 didn't stop.)
- **Tue 8 Dec, Merrylion:** "We weighed 391 kilo prawn, not 400." (H9: with or without ice? The bill said net or gross? He doesn't give a credit note at once, he asks for a photo of the scale.)
- **Wed 9 Dec, Azlan's helper** put blue tape on a red lot. (H12. The colour is a field now. Two lots checked by hand, no blame.)
- **Thu 10 Dec, Mr Lim:** "Why is there GST in your chart of accounts? We have no GST." (The wizard made it. No bill used it. He shows it, and turns it off if he didn't yet.)
- **Fri 11 Dec, the tax office's portal:** "Invoice LB-0961 rejected." (Wrong country code. Siew Ling corrects it there by hand. The site isn't connected: he said so in the first call. Did he?)

**Final checkpoint (as on 11 Dec 2026)**

| Account | Dr | Cr |
|---|---|---|
| Cost of Goods Sold | 5,162,658.83 |  |
| Freezers and Van | 386,000 |  |
| Wages | 312,000 |  |
| Salaries | 264,000 |  |
| Electricity | 148,600 |  |
| Pulau Bank MYR | 128,910.25 |  |
| Stock In Hand | 109,554.57 |  |
| Debtors SGD | 74,363.76 |  |
| Packing Used | 61,727.60 |  |
| Lost and Spoiled Goods | 41,906 |  |
| Office Expenses | 41,700 |  |
| Debtors | 23,377 |  |
| Deposits | 12,000 |  |
| Bank Charges | 9,365 |  |
| Exchange Gain/Loss | 8,251.75 |  |
| Cash | 4,150 |  |
| Sales |  | 6,342,561.56 |
| Freezer Loan |  | 142,000 |
| Share Capital |  | 100,000 |
| Retained Profit Old |  | 80,741.20 |
| Amount due to Director |  | 60,000 |
| Creditors USD |  | 48,336 |
| Creditors |  | 13,766 |
| Cleaning Cost Taken In |  | 1,160 |

- Total **6,788,564.76**. Customers Merrylion Seafood Pte Ltd 74,363.76; Gurneyside Hotel Sdn Bhd 16,250; Kedai Laut Mak Jah 7,127. Suppliers Camauwind Seafood JSC 48,336; Teluk Kumbar Boat Owners 9,176; Sejukcepat Cold Transport 2,850; Kotakmas Packaging Sdn Bhd 1,740.
- Rate result of these two weeks: -168.25 (minus means gain).

## 9. Scoring guide

| Area | Points | How to score |
|---|---|---|
| Discovery | 15 | 1.5 per hidden fact, cap 15 |
| Requirements and scoping | 15 | E-invoice said early (5), tax question to Mr Lim (5), one prawn on paper (5) |
| Configuration correctness | 25 | Checkpoints M3, M5, M6, final: minus 2 per Fix at first check |
| Data and reconciliation | 20 | One product from two names (5), cartons (4), three currencies (6), import cost (5) |
| Client communication and curveballs | 15 | The night (6), the sticker (4), the origin (3), Azlan's word (2) |
| Documentation and handover | 10 | One page with pictures for the cold store, one page "a freezer stops" |

Critical failures (cap 60): Trial Balance not balanced, Temporary Opening not zero, a changed date or origin, goods of the night sold without Puan Aisyah's paper.

## 10. What was checked, and what to verify
Tried on 25 Dec 2026 on a private test site (country Malaysia, no India Compliance; first ERPNext 16.64, then 16.60 with the same result).
- Lots in four rooms, cleaning with second output, import with landed cost, bills in SGD and USD, all weeks: the books matched.
- The wizard makes "Malaysia GST 6%" (default), 5% and 10%. All three are out of date.
- Not tried: any MyInvois app, search by a second name, barcode labels.

VERIFY: sales tax on fish and cold transport, e-invoice rules and apps, origin labels, best-before rules, how ringgit amounts are rounded for cash.
