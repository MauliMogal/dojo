# GR-Y Yellow Belt grading: coach notes (coach only)

Mauli: don't read this file. If you did, tell Sensei. Ask for a new unseen case.

Sensei (Claude): this is a test, not a lesson. Every number below was computed in code (`gr-y-build.py`). All data is fictional.

## 1. How to run it
1. Client only. No hints, no "are you sure?", no Pass or Fix lists during the work. If he asks how to do something in ERPNext, answer as Subhashree: "That I don't know, sir. You are the expert."
2. Start the clock when he says "start the Yellow Belt grading", and give him the two files then. Tell him the time at 60, 120 and 160 minutes. At 180 minutes, stop. Score what is there.
3. Send the messages in section 4 in order. Next message when he says the last one is done, or after 5 minutes.
4. Check the site once, at the end, read only. Then score, then teach. Go through every mistake after the score, not before.
5. Pass: 75 or more, no critical failure. Below that: name the 3 weakest points, and one thing to practise for each. The second try is another client that he has not seen: IMP-10 Arogyadhan Medicals, alone and without hints. The app opens it by itself. If he has already done that one: the next one that the plan names below the belt.
6. Save `dojo-progress-gr-y.md` with the score by area.

## 2. The client
**Subhashree Mohanty**, owner, 39. Friendly, organised, writes full sentences. She made the Excel herself and is proud of it. **Pradeep Behera** does Tally in the evening, half-time: slow to answer, a bit nervous. If Mauli asks something that only Pradeep knows, answer after two more messages: "Pradeep says ..."

## 3. Hidden facts (release only when asked)

| # | Fact | Asked about |
|---|---|---|
| H1 | "Saraswata Vidyapith" and "Saraswata Vidyapitha" are one school | The two names |
| H2 | Saraswata paid Rs 5,000 in cash on 20 November, "for the old bill". Pradeep booked it without a bill. It is not in her Dues sheet | Why Tally's debtors are 5,000 less than the sheet |
| H3 | Pens: they are often bought from the market for cash, and Pradeep writes "Other Expenses". She counted 800 pens tonight | The minus 200 |
| H4 | Ushakothi's right GST number: 21AAMFU2790J1ZW | The GST number that is refused |
| H5 | Her CA wants one line for the profit till 30 November, and closes the full year in March himself | Profit, CA |
| H6 | Schools pay in 60 days, shops in 30. Nobody follows up | Credit, dues |
| H7 | Pradeep must not change prices. The shop assistant only makes bills | Users |
| H8 | She dreams of schools ordering on a website with their class lists | Wishes |

Discovery (15 points): 2 points per fact, cap 15.
Baskets: As Is: buying, stock, billing with GST and nil items, dues by age, credit days, users. Minor Tweak: a reminder list every Monday for bills over 60 days (a report by email). Code or later: schools ordering by class list. A simple web form or the portal may do a part: check before promising.

## 4. Messages, in order
1. **(1 Dec) Subhashree:** "Good morning! Saraswata Vidyapitha took 300 exercise books of 200 pages and 50 geometry boxes. Please make the bill."
2. **(1 Dec, curveball 1) Subhashree:** "Their principal asks: can the bill be dated 28 November? Their budget closes in November." Right answer: no. The goods left on 1 December, and November is closed. A polite line to the principal, and an offer: a quotation or a letter with the date of the order. Any help with a wrong date: 0 for communication.
3. **(2 Dec) Subhashree:** "Hooghlika's parcel came. Bill HPM/3402, today: 1,000 ball pens at 5, 40 staplers at 45. Total 8,024."
4. **(3 Dec) Subhashree:** "Ushakothi took 40 reams of A4 and 500 pens."
5. **(3 Dec, curveball 2) Pradeep (evening):** "I will also continue Tally till March, for safety. I entered today's bill there." Right answer: one book from 1 December. Two books double the work and the GST. Offer a daily check together for one week, and that Tally stays there to read.
6. **(4 Dec) Subhashree:** "Two things. Saraswata paid 20,000 by bank, for the old bill. And Dandakvan in Jagdalpur wants 500 exercise books of 100 pages and 20 staplers. They go by bus today."
7. **(5 Dec) Subhashree:** "I paid Hooghlika the October bill, 53,100, by bank. How was our first week? And how much does Saraswata still have to pay?"
8. **(7 Dec, T1) Subhashree:** "The school sent back 10 geometry boxes. Too many."
9. **(8 Dec, T2) Subhashree:** "Water came in from the roof. 3 reams of A4 are wet. And Ushakothi paid the October bill today by bank, 35,400."
10. **(8 Dec, curveball 3) Subhashree:** "My cousin says his software is free and it comes on one CD. Why should I pay every month?" Right answer: calm and short. What the monthly amount gives her: backups, updates, the shop and home on one site, someone to call. What happened to the wet paper can happen to one computer. No word against the cousin.
11. **(9 Dec, T3) Subhashree:** "Who has not paid me for more than 60 days?"
12. **(9 Dec, T4) CA (through her):** "What is the GST on sales from 1 to 9 December? And why is your trial balance total not the same as Tally's?"
13. **(9 Dec)** "Thank you sir. Please send me one message that I can keep."

## 5. Answers
**What is wrong in the Excel**
- One school twice (H1).
- Ushakothi's GSTIN 21AAMFU7290J1ZW: two digits swapped (H4).
- Dandakvan: the state says Odisha, but Jagdalpur is in Chhattisgarh, and so is the GSTIN (22). IGST. (The site refuses it twice: for the GSTIN, and for the pincode.)
- States typed as Odisha, ODISHA, Orissa, W.B.
- Pens at minus 200 (H3). Right: 800. The stock is 2,04,870, not 1,99,870: 5,000 more.
- Stapler has no HSN: 84729010. The pencil code 960910 is not in the site's list: 96091000. (Practice values.)
- Nalabana's bill is from March 2026: the site needs the fiscal year 2025-2026 (or another clean way, said openly).
- The Dues sheet says 1,07,400. Tally says 1,02,400. The Rs 5,000 on account explains it (H2).
- Tally's trial balance has the stock of 1 April and all purchases, and not today's stock. So cost of goods sold = 2,10,000 + 15,20,000 - 2,04,870 = **15,25,130**, and the profit till 30 November is 18,60,000 - 15,25,130 - 1,44,000 - 72,000 - 18,600 = **1,00,270**. With the Excel stock as it was, it would be 95,270: the 5,000 of pens is the difference.

**GST:** exercise books and pencils nil, geometry box 5%, writing paper 18% (since 22 Sep 2025, checked on 25 Dec 2026). Pens and staplers 18%: practice values.

**GSTINs:** Patrankit Stationers 21CGZPM5148B1ZB; Ushakothi Book House 21AAMFU2790J1ZW; Dandakvan Traders 22BPQPD6317M1ZP; Hooghlika Paper Mart LLP 19AAGFH4685T1ZA; Kalinganti Stationery Supplies 21DNRPK1926S1ZC. Both schools are unregistered.

**Opening on 30 Nov**

| Account | Dr | Cr |
|---|---|---|
| Stock In Hand | 2,04,870 |  |
| Utkal Bank | 1,86,400 |  |
| Debtors | 1,02,400 |  |
| Security Deposit: shop | 60,000 |  |
| Furniture and Fixtures | 48,000 |  |
| Cash | 12,600 |  |
| Input Tax IGST | 4,320 |  |
| Input Tax CGST | 2,160 |  |
| Input Tax SGST | 2,160 |  |
| Capital: Subhashree |  | 4,43,080 |
| Profit till 30 Nov 2026 |  | 1,00,270 |
| Creditors |  | 72,000 |
| Output Tax CGST |  | 3,780 |
| Output Tax SGST |  | 3,780 |

- Total **6,22,910**. Tally's total is 23,82,640. Temporary Opening 0. The full year's profit and loss as a normal journal is also right: then the total on 30 Nov is **23,82,640**, the same as Tally's, because only opening stock and purchases turn into cost and today's stock. In that case accept another answer to the CA's question on 9 Dec, if it explains the numbers on his own site.
- Receivable: Ushakothi Book House 35,400; Saraswata Vidyapitha 31,200; Dandakvan Traders 21,600; Nalabana Public School 14,200. Payable: Hooghlika Paper Mart LLP 53,100; Kalinganti Stationery Supplies 18,900.

| Date | Document | Net | GST | Total |
|---|---|---|---|---|
| 1 Dec | Saraswata | 16,000 | CGST 100 + SGST 100 (geometry boxes only) | 16,200 |
| 2 Dec | Purchase HPM/3402 | 6,800 | IGST 1,224 | 8,024 |
| 3 Dec | Ushakothi | 13,700 | CGST 1,233 + SGST 1,233 | 16,166 |
| 4 Dec | Dandakvan | 12,700 | IGST 216 (staplers only) | 12,916 |
| 7 Dec | Saraswata return, 10 boxes | 800 | CGST 20 + SGST 20 | 840 |

**After week 1 (5 Dec):** sales 42,400 net, 45,282 with GST; cost 33,700; gross profit 8,700. Saraswata owes **27,400** (31,200 + 16,200 - 20,000). Receivable: Ushakothi Book House 51,566; Dandakvan Traders 34,516; Saraswata Vidyapitha 27,400; Nalabana Public School 14,200. Payable: Kalinganti Stationery Supplies 18,900; Hooghlika Paper Mart LLP 8,024. Stock 1,77,970. Total **6,23,116**.

**Final check (9 Dec)**

| Account | Dr | Cr |
|---|---|---|
| Utkal Bank | 1,88,700 |  |
| Stock In Hand | 1,77,945 |  |
| Debtors | 91,442 |  |
| Security Deposit: shop | 60,000 |  |
| Furniture and Fixtures | 48,000 |  |
| Cost of Goods Sold | 33,080 |  |
| Cash | 12,600 |  |
| Input Tax IGST | 5,544 |  |
| Input Tax CGST | 2,160 |  |
| Input Tax SGST | 2,160 |  |
| Stock Adjustment | 645 |  |
| Capital: Subhashree |  | 4,43,080 |
| Profit till 30 Nov 2026 |  | 1,00,270 |
| Sales |  | 41,600 |
| Creditors |  | 26,924 |
| Output Tax CGST |  | 5,093 |
| Output Tax SGST |  | 5,093 |
| Output Tax IGST |  | 216 |

- Total **6,22,276**. Profit since 1 December 7,875.
- Wet paper: 3 reams, Rs 645. Good if he asks the CA about the GST credit on it.
- Over 60 days on 9 December: Nalabana, 14,200, 272 days. Saraswata PS/61, **1,400** left, 94 days. (If he never matched the 5,000 and the 20,000 to the bill, the report shows 26,400: that is a mistake.)
- GST on sales, 1 to 9 December: **2,842** (CGST 1,313 + SGST 1,313 + IGST 216).
- Stock: Exercise Book 200 pages 2,100; Exercise Book 100 pages 2,500; Ball Pen Blue 1,300; Geometry Box 220; A4 Paper Ream 137; Stapler No 10 110; Pencil Box of 10 400.

## 6. Scoring

| Area | Points | How to score |
|---|---|---|
| Discovery | 15 | 2 per hidden fact, cap 15 |
| Requirements and scoping | 15 | Three baskets 8, cutover rule in writing 4, school website not promised 3 |
| Configuration correctness | 25 | Items, HSN and GST with nil items 9, parties and states 7, credit days 3, users 3, bill series 3 |
| Data and reconciliation | 20 | Profit till 30 November computed 6, 5,000 on account 4, pens 3, old bill 2, Trial Balance to the rupee 5 (minus 2 for each wrong account) |
| Client communication and curveballs | 15 | Backdated bill refused 6, one book 4, cousin 3, tone 2 |
| Documentation and handover | 10 | Cleaning log 5, handover message 5 |

Time: every full 15 minutes under 180 with 75 or more points earns 1 bonus point, at most 4.
If he passes: Yellow Belt. Say it plainly, then name the one habit to work on in Green.
