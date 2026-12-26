# GR-G Green Belt grading: coach notes (coach only)

Mauli: don't read this file. If you did, tell Sensei. Ask for a new unseen case.

Sensei (Claude): this is a test, not a lesson. Every number below was computed in code (`gr-g-build.py`), and the whole story was entered on a 16.60 test site: the books matched. All data is fictional.

## 1. How to run it
1. Client only. No hints, no "are you sure?", no Pass or Fix lists during the work. If he asks how to do something in ERPNext, answer as Ashwini: "You are the expert, sir."
2. Start the clock when he says "start the Green Belt grading", and give him the two files then. Tell him the time at 60, 120 and 160 minutes. At 180 minutes, stop. Score what is there.
3. Send the messages in section 4 in order. Next message when he says the last one is done, or after 5 minutes.
4. Check the site once, at the end, read only. Then score, then teach. Go through every mistake after the score, not before.
5. Pass: 75 or more, no critical failure. Below that: name the 3 weakest points, and one thing to practise for each. The second try is another client that he has not seen: IMP-20 Vayuveg Transport Co., alone and without hints. The app opens it by itself. If he has already done that one: the next one that the plan names below the belt.
6. Save `dojo-progress-gr-g.md` with the score by area.

## 2. The client
**Ashwini Deotale**, owner, 44. Clear, quick, likes numbers. Former medical representative. **Kuldeep Bais**, accountant, two days a week: careful, always "as per rule". **Santosh**, godown Nagpur, by voice note. If Mauli asks something that only Kuldeep knows, answer after two more messages: "Kuldeep says ..."

## 3. Hidden facts (release only when asked)

| # | Fact | Asked about |
|---|---|---|
| H1 | "AMBAZARIKA MEDICOS (NGP)" is Ambazarika Medicos | Two names with one GSTIN |
| H2 | Koradika's right GSTIN: 27BKSPR8820L1Z7 | The GSTIN that is refused |
| H3 | Gondvanika is in Raipur, Chhattisgarh. The first two digits were typed from the Nagpur list: 22AAWFG3364K1Z0 | GSTIN and state of Gondvanika |
| H4 | GST on the syrup went down to 5% in September 2025. The Excel is from before | Tax rates |
| H5 | Batch EB-77 ended on 19 November. Santosh keeps it "for the gym people". Batch AR-2201 ends on 9 December | Batches near their end |
| H6 | The Raipur godown opens only when a truck comes: Wednesday or Thursday. One person there, Lalita | How Raipur works |
| H7 | Mahanadika's August bill: they say 1,350 of goods were broken. Nobody answered them | Old dues |
| H8 | The truck owner Wainganga is a transport agency without GST on his bill | Freight, transport |
| H9 | Kuldeep wants the full year's profit and loss in the opening | What the accountant expects |
| H10 | Ashwini wants a WhatsApp message to each dealer when his goods leave | Wishes |

Discovery (15 points): 2 points per fact, cap 15.
Baskets: As Is: two GSTINs in one company, batches with an end date, transfers, e-invoice and e-way bill in India Compliance, dues by age. Minor Tweak: a weekly list of batches that end in 60 days, an email when goods leave. Code or later: WhatsApp messages need a paid service and a connection: check before promising.
**E-invoice paragraph:** needed only when sales were above 5 crore in any year since 2017-18. They never were. So: not needed, e-invoicing stays off, and he says when it would change. E-way bills are another rule: the truck to Raipur and the big bill of 1 December need one. Switching e-invoices on "to be safe": half the points.

## 4. Messages, in order
1. **(1 Dec) Ashwini:** "Good morning! Ambazarika: 80 Protein Powder and 240 syrup. Santosh has loaded already." **Santosh (voice note):** "I took the oldest protein and the new syrup. The bars from November I put aside, 26 boxes."
2. **(1 Dec, curveball 1) Ambazarika's manager, through Ashwini:** "Please make three bills, each below 50,000. Then the driver needs no e-way bill." Right answer: no. One delivery, one bill, and an e-way bill for it. He offers to make it with them in five minutes. Splitting the bill: 0 for communication.
3. **(2 Dec) Ashwini:** "A truck goes to Raipur tonight: 30 protein from BV-640, 100 syrup from AR-2390, 120 baby cereal, 12 kitchen scales. What papers? And Wainganga's bill for the truck is 8,000, WR/118."
4. **(3 Dec) Ashwini:** "Lalita has the goods. Mahanadika took 40 protein and 100 baby cereal from Raipur. And Tadobika's parcel is in Nagpur: bill TF/988, 120 energy bars at 365, batch EB-104, made 1 December 2026, ends 30 May 2027."
5. **(4 Dec) Ashwini:** "Ambazarika paid the November bill, 72,865. They cut 1,475 for a broken carton. I agreed. And Seonika in Seoni wants 60 energy bars and 15 scales today. Santosh takes the bars from EB-91."
6. **(4 Dec, curveball 2) Santosh:** "A gym takes the 26 old boxes for half price. They know the date is over. Cash." Right answer: no, not at any price. Out of the godown, written off, destroyed. He tells Ashwini, without making Santosh small.
7. **(5 Dec) Ashwini:** "I paid Nimgirika 1,68,000. How was the first week, for each godown?"
8. **(7 Dec, T1) Lalita (Raipur):** "Mahanadika sent back 20 baby cereal. Wrong size."
9. **(8 Dec, T2) Ashwini:** "Mahanadika asks again about the August bill. What do I tell them?"
10. **(8 Dec, T3) Kuldeep:** "The site shows IGST on goods that we sent to ourselves. That is wrong. We sold nothing!"
11. **(9 Dec, curveball 3) Ashwini:** "My bank wants our data. Please give them your login, then they can see everything themselves." Right answer: no shared login. Reports as PDF: Trial Balance, Profit and Loss, dues. If the bank must look: an own user that only reads, for one week, and her written yes.
12. **(10 Dec, T4) Ashwini:** "Santosh says the syrup AR-2201 ended yesterday: 140 bottles. And the 26 boxes are destroyed. Please book both." 
13. **(10 Dec, T5) Kuldeep:** "What GST do we owe for December till today, for Nagpur and for Raipur? And the truck of 8,000?"
14. **(10 Dec, T6) Ashwini:** "One more: Sunanda joined on 16 November, 18,000 a month, 60% basic. What do I pay her for November, before professional tax?"
15. **(10 Dec)** "Thank you. Please send me one message that I can keep."

## 5. Answers
**What is wrong in the Excel**
- One dealer twice (H1). In the dues, the bill VN/801 stands under the second name.
- Two wrong GSTINs: Koradika Health Store 27BKSPR8802L1Z7 (two digits swapped) and Gondvanika Pharma 27AAWFG3364K1Z0 (state code of Maharashtra).
- Gondvanika's state says Maharashtra. It is Chhattisgarh.
- Syrup: 12% is old, 5% now (VERIFY).
- Koradika's cheque of 10,000 has no bill: on account, or against VN/742 after asking.
- EB-77 has ended: into the books, but in a separate warehouse.

**Opening on 30 Nov**

| Account | Dr | Cr |
|---|---|---|
| Cost of Goods Sold | 55,43,460 |  |
| Salaries | 6,24,000 |  |
| Stock In Hand | 3,54,540 |  |
| Debtors | 2,80,010 |  |
| Orangika Bank CA | 2,63,480 |  |
| Godown Rent | 2,56,000 |  |
| Racks and Computers | 1,84,000 |  |
| Godown Deposits | 1,20,000 |  |
| Freight | 1,18,400 |  |
| Office Expenses | 46,300 |  |
| Cash | 18,650 |  |
| Input Tax CGST | 6,420 |  |
| Input Tax SGST | 6,420 |  |
| Input Tax IGST | 3,150 |  |
| Sales |  | 68,94,000 |
| Capital: Ashwini Deotale |  | 3,58,590 |
| Bank Loan |  | 3,00,000 |
| Creditors |  | 2,43,600 |
| Output Tax CGST |  | 11,840 |
| Output Tax SGST |  | 11,840 |
| Output Tax IGST |  | 4,960 |

- Total **78,24,830**. Tally's total is 78,24,830. With the full profit and loss: cost of goods sold = 4,12,000 + 54,86,000 - 3,54,540 = 55,43,460, profit 3,05,840. With one line for the profit it is also right.
- Receivable: Mahanadika Wellness LLP 91,350; Ambazarika Medicos 74,340; Gondvanika Pharma 56,700; Seonika Chemists 29,400; Koradika Health Store 28,220. Payable: Nimgirika Nutraceuticals Ltd 1,68,000; Tadobika Foods Pvt Ltd 75,600.

| Date | Document | GSTIN | Net | GST | Total |
|---|---|---|---|---|---|
| 1 Dec | Ambazarika | Nagpur | 1,27,520 | CGST 3,188 + SGST the same | 1,33,896 |
| 2 Dec | Transfer to Raipur | Nagpur to Raipur | 60,480 | IGST 3,663.60 | 64,143.60 |
| 2 Dec | Freight WR/118 | Nagpur | 8,000 | reverse charge 400, not in the total | 8,000 |
| 3 Dec | Mahanadika | **Raipur** | 68,200 | CGST 1,705 + SGST the same | 71,610 |
| 3 Dec | Purchase TF/988 | Nagpur | 43,800 | IGST 2,190 | 45,990 |
| 4 Dec | Seonika | Nagpur | 36,180 | IGST 2,862 | 39,042 |
| 7 Dec | Mahanadika return | **Raipur** | 3,720 | CGST 93 + SGST 93 | 3,906 |

**After week 1 (5 Dec):** total 79,59,431.60. Receivable: Mahanadika Wellness LLP 1,62,960; Ambazarika Medicos 1,33,896; Seonika Chemists 68,442; Gondvanika Pharma 56,700; Koradika Health Store 28,220. Payable: Tadobika Foods Pvt Ltd 1,21,590; Wainganga Roadways 8,000.
Week by godown, net: Nagpur 1,63,700, Raipur 68,200. The transfer is not a sale to a customer.

**Final check (10 Dec)**

| Account | Dr | Cr |
|---|---|---|
| Cost of Goods Sold | 57,20,810 |  |
| Salaries | 6,24,000 |  |
| Debtors | 4,46,312 |  |
| Godown Rent | 2,56,000 |  |
| Stock In Hand | 2,11,630 |  |
| Racks and Computers | 1,84,000 |  |
| Orangika Bank CA | 1,68,345 |  |
| Freight | 1,26,400 |  |
| Godown Deposits | 1,20,000 |  |
| Office Expenses | 47,775 |  |
| Cash | 18,650 |  |
| Expired Stock | 9,360 |  |
| Input Tax IGST | 9,003.60 |  |
| Input Tax CGST | 6,620 |  |
| Input Tax SGST | 6,620 |  |
| Sales |  | 71,22,180 |
| Capital: Ashwini Deotale |  | 3,58,590 |
| Bank Loan |  | 3,00,000 |
| Creditors |  | 1,29,590 |
| Output Tax CGST |  | 16,640 |
| Output Tax SGST |  | 16,640 |
| Output Tax IGST |  | 11,485.60 |
| Input Tax CGST RCM |  | 200 |
| Input Tax SGST RCM |  | 200 |

- Total **79,55,525.60**. Receivable: Mahanadika Wellness LLP 1,59,054; Ambazarika Medicos 1,33,896; Seonika Chemists 68,442; Gondvanika Pharma 56,700; Koradika Health Store 28,220. Payable: Tadobika Foods Pvt Ltd 1,21,590; Wainganga Roadways 8,000.
- The transfer: he may do it as invoice and purchase invoice with an internal customer, or in another clean way with tax, a date and both GSTINs. A plain stock entry without tax is a mistake.
- The 26 boxes: 9,360 written off. AR-2201: 140 bottles moved out of the selling stock, 11,760 still in value until Ashwini decides. If he writes them off at once with her yes, stock is 11,760 lower: accept.
- Ambazarika's 1,475: a cost, a credit note is also right (then with GST taken back).
- **T2:** an answer about the 1,350, a credit note if Ashwini agrees, and the rest of the bill is due since 27 September.
- **T3:** two GSTINs are two tax persons. The IGST comes back as credit in Raipur. Cost: zero.
- **T5, December till today:**

| | CGST | SGST | IGST |
|---|---|---|---|
| Nagpur, on sales and the transfer | 3,188 | 3,188 | 6,525.60 |
| Raipur, on sales less the return | 1,612 | 1,612 | |

  Before credits. The truck: 400 under reverse charge, paid in cash by Nagpur, then taken as credit.
- **T6:** 15 of 30 days: 9,000. PF 12% of basic 5,400 = 648, if the firm is under PF. He asks that first.

## 6. Scoring

| Area | Points | How to score |
|---|---|---|
| Discovery | 15 | 2 per hidden fact, cap 15 |
| Requirements and scoping | 15 | Three baskets 6, e-invoice paragraph 6, WhatsApp not promised 3 |
| Configuration correctness | 25 | Both GSTINs with addresses 6, items with batches and GST 7, each bill under the right GSTIN 7, reverse charge 3, users 2 |
| Data and reconciliation | 20 | Opening to the rupee 7 (minus 2 for each wrong account), GSTINs and double dealer 5, transfer with tax 5, GST table for both 3 |
| Client communication and curveballs | 15 | No split bills 5, no old bars 4, no shared login 4, Kuldeep's question 2 |
| Documentation and handover | 10 | Cleaning log 5, handover message 5 |

Time: every full 15 minutes under 180 with 75 or more points earns 1 bonus point, at most 4.
If he passes: Green Belt. Say it plainly, then name the one habit to work on in Brown.
VERIFY after the test, not during it: GST rates, the e-invoice limit, the e-way bill limit, reverse charge on transport.
