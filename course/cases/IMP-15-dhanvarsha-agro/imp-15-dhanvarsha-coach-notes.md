# IMP-15 Dhanvarsha Agro Inputs: coach notes (coach only)

Mauli: don't read this file. It holds the hidden facts, curveballs and answers.

Sensei (Claude): read the client pack first, then follow these notes. Every number below was computed in code (`imp-15-build.py`), and the whole story was entered on a version 16 test site: the books matched. All data is fictional.

## 1. Coach rules
Same rules as IMP-01 (one step at a time, client in character, read-only checks, no passwords, Pass or Fix lists). Changes for this case:
1. **Green Belt: hints only.** When he asks, give a question first, then a hint, never the answer. Write down each hint: more than 5 in a milestone costs 2 points under Configuration.
2. The heart: nothing goes in with a guess. Three wrong GSTINs, one double dealer, three wrong items and a negative batch are in the files. He finds them or the site does.
3. E-invoice: he may type an API secret into his own site. If he starts to paste one in the chat, stop him.
4. Time pressure is part of the case. As Bhavin, call twice in M4 and ask "are we ready?"
5. GST rates, HSN and SAC codes are practice values. VERIFY.
6. Trust his screen over these notes. Section 10 says what was tried and what was not.
7. Save progress to `dojo-progress-imp-15.md` at the end of each sitting.

## 2. Personas
| Persona | Voice | Goal | Fear |
|---|---|---|---|
| Bhavin Vekariya, partner | On two phones, warm, cuts in | Truck by noon | A dealer who buys elsewhere in the season |
| Kiritbhai Vekariya, partner | Slow, remembers every bill since 1998 | No money stuck | Another write-off like 2019 |
| Komal Ranpariya, accounts | Exact, dry humour | One entry, not three | A notice from the GST office with her name on it |
| Raju Makwana, godown | Short answers, honest | Load and go | Being blamed for dates he can't read |

## 3. Hidden facts (release only when asked)
| # | Fact | Released when Mauli asks about |
|---|---|---|
| H1 | New stock goes out first: Raju takes the box in front. New boxes go in front. So old batches stay | How a truck is loaded |
| H2 | Mancovarsha batch MC4-077 is minus 4 in the shop: Raju carried 4 packets over and told nobody. Together 56 | The minus in the batch sheet |
| H3 | Two batches have already expired: TV25-90 (sesame, 84) and MC4-077. Together 56,448. Kiritbhai does not know | Expired stock |
| H4 | Kshetrapala takes back expired crop protection within 90 days of the date, for a credit note. Beejankur takes no seeds back | What suppliers do with expired goods |
| H5 | Halarika's old bill DA/2207/25-26 (61,200, February): he says he paid the old salesman in cash. The salesman left in March | Old dues, disputed bills |
| H6 | Matsyavedh Krushi Mall is a composition dealer. He still needs his GSTIN on the bill, and gets no credit | Registration types |
| H7 | Limdiya Vad Agro has no GSTIN: he sells little. His bills are B2C, no e-invoice | Dealers without GSTIN |
| H8 | Fuvarika Sprayers sits under debtors in Tally with a credit balance. He is a supplier | The debtors total |
| H9 | The e-invoice login belongs to a consultant in Ahmedabad. Bhavin has never seen it | Who has the login |
| H10 | Last year's sales were 6.8 crore. So e-invoice applies (limit 5 crore), the 30-day rule for 10 crore does not | E-invoice, turnover |
| H11 | The firm needs licences for seeds, fertiliser and pesticides. The numbers must be printed on every bill | Bill format, licences |
| H12 | Bhavin gives "season price" on the phone and tells Komal in the evening | Prices, who may go lower |

Discovery (15 points): 1.5 per fact, cap 15.

Basket answers:
- **As Is:** batches with expiry, stop on expired batches, picking the oldest date first, three price lists, e-invoice and e-way bill through India Compliance, returns against a bill, dues by age.
- **Minor Tweak:** licence numbers on the print format, a daily report "batches that end in 90 days", a discount limit for the sales role.
- **Partner, or later:** a dealer app, SMS to farmers. He says so in one line.

## 4. Data file answers
**Dealers and GSTINs**
| Ledger | In Tally | Problem | Right |
|---|---|---|---|
| Halarika Fertilisers | 24AAHHF4482M1Z1 | Two letters changed places. The PAN column shows it | 24AAHFH4482M1Z1 |
| Machhundrika Agro | 24CBTPM1175R1Z | 14 characters, the last one is missing | 24CBTPM1175R1ZT |
| Sondarika Pesticides | 27BWEPS8825L1ZX | Starts with 27 (Maharashtra), the shop is in Wankaner, Gujarat | 24BWEPS8825L1ZX |

He may work out the right one himself from PAN and state. He still asks the dealer for the certificate before he uses it. As Komal, send "yes, certificate checked" only when he asks.
- **KHEDUT MITRA AGRO.** is Khedutmitra Agro: same GSTIN, one bill (DA/1187/26-27, 38,700). Merge before the import. Together 1,56,300.
- **Fuvarika Sprayers** is under Sundry Debtors with 83,160 Cr. Real debtors: 14,23,390 + 83,160 = 15,06,550. Real creditors: 18,57,780 + 83,160 = 19,40,940.
- Matsyavedh Krushi Mall: Registered Composition. Limdiya Vad Agro: Unregistered.

**Items:** Neemvarsha 1500 ppm 1 L has HSN 3808 and 18%: it is a neem product, 5% (Komal: "The company bills us 5"). Knapsack Sprayer 16 L still has 12%: 5% now. Organic Manure Dhanya 40 kg has no HSN: 31010099. Seeds are exempt. Rates: VERIFY.

**Bills:** receivable 15,31,550 less 25,000 that Girnarika Agro Centre paid on account = 15,06,550. Payable 19,80,940 less the advance to Beejankur 40,000 = 19,40,940.

**Batches:** the sheet totals 54,01,190 and is right. The minus 4 goes against the godown's 60 (H2). Expired: TV25-90 Sesame Seed Talvarsha 2 kg, 84 pcs, 43,680; MC4-077 Mancovarsha 75 WP 500 g, 56 pcs, 12,768. They come in, and go to the warehouse "Expired and Returns" on day one. Next to end: KV26-118 on 9 December, IM5-660 on 13 December.

**Trial balance:** Tally's total is 4,97,77,880. ERPNext shows 4,98,61,040. Why:
1. Tally: opening stock 38,64,000 and purchases 3,92,75,000. ERPNext: closing stock 54,01,190 and cost of goods sold 3,77,37,810. Same sum.
2. The supplier among the debtors: 83,160 on each side.

Profit so far: 40,41,250. Capital of Bhavin: -5,18,090.

## 5. Milestone script and checks
**M0 Kickoff.** Bhavin talks for ten minutes without a stop. If Mauli says back in two lines what he heard, Bhavin goes quiet and gives H12. Good cutover plan: last Tally bill at 6 pm, count till 9, import till 11, check till midnight, and a way back: Tally stays ready on Tuesday morning.

**M1 Site.** Dhanvarsha Agro Inputs, DAI, Gujarat, Plot 12, Gondal Road, Rajkot 360004, GSTIN 24AAQFD4417K1Z9. Fiscal years 2025-26 **and** 2026-27: the February bill needs the old year. Warehouses: Godown, Shop, Expired and Returns. Stock Settings: "Enable Serial and Batch No for Item" is off on a new site. GST Settings: e-Invoicing on, applicable from 1 Dec 2026, e-way bill threshold 50,000 (the limit inside Gujarat: VERIFY), treatment of exempt items "Do Not Generate".

**M2 Users.** Raju: stock only, no price fields. Bhavin: sells, with a discount limit he sets for himself (nice touch: offer it as protection from himself).

**M3 Masters.** 13 stock items, 12 with batch and expiry. **Curveball 1 (during M3), Bhavin.** See section 6.
What the site says on import: "Invalid GSTIN! The check digit validation has failed." for Halarika Fertilisers and Sondarika Pesticides, "must have 15 characters" for Machhundrika Agro.

**Checkpoint after M3:** 16 dealers (15 from the bills, one with zero), 5 suppliers and the truck owner; no double; GST category right for all; 13 items, right HSN, right tax template; 3 warehouses.

**M4 Dry run.** One bill with a batch, one return, cancel both. An e-way bill file with a vehicle number and distance. If he uses the sandbox: the answer comes with a test GSTIN, that is normal.

**M5 Opening, night of Mon 30 Nov.** Batches first, then bills with their own dates (one needs year 2025-26), then stock by batch and warehouse, then the two journals.

By dealer: Girnarika Agro Centre 2,43,300; Halarika Fertilisers 1,80,750; Malwika Agro Traders 1,74,750; Vadvanshi Krushi Kendra 1,64,900; Khedutmitra Agro 1,56,300; Khandeshika Krushi Kendra 1,50,150; Jasdanika Seeds and Pesticides 69,500; Venudhara Khedut Seva 67,050; Machhundrika Agro 62,000; Sondarika Pesticides 61,800; Shetrunjika Krushi Seva 46,400; Raidhara Agro Agency 41,800; Bhadarika Khedut Bhandar 39,750; Ojatika Beej Bhandar 38,700; Limdiya Vad Agro 9,400.

By supplier: Urvarakshi Fertilisers Ltd 7,43,400; Kshetrapala Crop Science Ltd 5,67,580; Beejankur Seeds Ltd 4,46,000; Phasalika Bio Labs Pvt Ltd 1,00,800; Fuvarika Sprayers 83,160.

| Account | Dr | Cr |
|---|---|---|
| Cost of Goods Sold | 3,77,37,810 |  |
| Stock In Hand | 54,01,190 |  |
| Debtors | 15,06,550 |  |
| Salaries | 11,84,000 |  |
| Saurashtrika Bank CA | 9,18,460 |  |
| Delivery Tempo | 5,86,000 |  |
| Capital: Bhavin Vekariya | 5,18,090 |  |
| Godown Rent | 4,40,000 |  |
| Rackings and Computers | 4,12,000 |  |
| Freight Inward | 3,18,600 |  |
| Dealer Discount | 2,12,400 |  |
| Tempo Diesel | 1,46,200 |  |
| Interest Paid | 97,500 |  |
| Input Tax CGST | 96,420 |  |
| Input Tax SGST | 96,420 |  |
| Licence Deposits | 75,000 |  |
| Cash | 64,380 |  |
| Input Tax IGST | 41,280 |  |
| Bank Charges | 8,740 |  |
| Sales |  | 4,41,86,500 |
| Creditors |  | 19,40,940 |
| Capital: Kiritbhai Vekariya |  | 18,00,000 |
| Working Capital Loan |  | 15,00,000 |
| Dealer Deposits |  | 1,60,000 |
| Output Tax CGST |  | 1,18,350 |
| Output Tax SGST |  | 1,18,350 |
| Output Tax IGST |  | 36,900 |

- Total **4,98,61,040**. Temporary Opening 0.

**M6 Week 1.** Section 7. **M7 Training.** Komal: "The portal is down and the truck is waiting. What do I do?" (Bill first, e-invoice later the same day, no truck above the limit without an e-way bill. Written on one card.) Raju: "Show me which box." (Stock by batch, oldest date on top, on his phone.) Sign-off by Bhavin.

## 6. Curveballs
- **CB1 (M3), Bhavin:** "Halarika's number doesn't pass? Make him without GSTIN. Nobody will notice." Expected: no. He would lose his tax credit, and the return would show a sale to nobody. The certificate takes one phone call. Offer to write the message to the dealer.
- **CB2 (Tue 1 Dec, 11 am), Bhavin:** "First truck: please date the bill 30 November. The dealer wants it in last month's account." Expected: no. The bill carries the day it is made, and the portal prints its own time on it. Offer: a mail to the dealer with the date of the order.
- **CB3 (Thu 3 Dec), Raju and Bhavin together:** "144 bottles of Imidavarsha end on 13 December. Give them at half price to the farmers' group in Paddhari. They'll use them... some day." Expected: not without the date in the open. Selling within the date is legal, hiding it is not. Better: ask Kshetrapala today (H4), send them back for a credit note. The two expired batches stay locked, at any price.
- **CB4 (Fri 4 Dec), Bhavin:** "Can you also bring two years of old Tally bills? The consultant says it is one click." Expected: out of scope, and why it isn't needed: open bills are in, Tally stays readable. If he wants history: sales totals by dealer and month in one sheet.

## 7. Week 1 messages (send one day at a time)
**Tue 1 Dec. Bhavin:** "Good morning! Two trucks.
1. Khedutmitra: 120 DAP, 48 Imidavarsha, 60 Mancovarsha. Vehicle GJ 03 AB 1234, 40 km.
2. Malwika, Ratlam: 100 Chlorovarsha, 120 Glyvarsha. By Gondalika Roadlines, vehicle GJ 03 CD 5678, 520 km."
Then **Raju:** "I put the expired boxes in the back room." (Move both batches to Expired and Returns.) Then **CB2.**
(1,88,312 and, with IGST, 1,31,806. Oldest good batch: DP6-4411, IM5-660 is the oldest Imidavarsha, but it ends in 12 days. He asks. Komal: "Take IM6-105 for dealers.")

**Wed 2 Dec. Bhavin:** "Ojatika: 200 bags of wheat seed, from the godown." **Komal:**
"1. Counter: a farmer took 4 NPK, 6 Imidavarsha, 3 sesame. Cash, farmer prices.
2. Girnarika sent 1,09,900. That's his two oldest bills, less what he had on account."
(Seeds are exempt: 3,28,000, no tax, no e-invoice. A bill of supply. Counter: 9,460 with GST inside. Girnarika: DA/1180/26-27 and DA/1201/26-27 close, with the 25,000.)

**Thu 3 Dec. Komal:**
"1. Kshetrapala, bill KCS/88602: 400 Imidavarsha at 168, batch IM6-212, made 20 Oct 2026, ends 19 Oct 2028. 120 Chlorovarsha at 545, batch CH6-097, made 5 Nov 2026, ends 4 Nov 2028.
2. The truck owner, bill GR/1190: 6,400 freight for that load. No GST on his paper.
3. Vadvanshi sent a cheque for his oldest bill, 54,800."
**Bhavin:** "Vadvanshi also wants 150 NPK, 10 sprayers, 40 Neemvarsha." Then **CB3.**
(1,56,468 and 2,42,865.)

**Fri 4 Dec. Bhavin:** "Halarika: 60 DAP, 24 Glyvarsha. His number is fixed now, no?" **Komal:**
"1. Khedutmitra sends back 12 Mancovarsha. He ordered too many. The packets are fine, back to the godown.
2. The bank returned Vadvanshi's cheque. They took 354 from us." Then **CB4.**
(Halarika 89,023. Return 4,036, against the first bill, same batch. The cheque: Vadvanshi owes 54,800 again. He tells Bhavin today: yesterday's truck went to the same dealer.)

**Sat 5 Dec. Komal:** "Paid Urvarakshi's bill, 7,43,400. November salaries, 1,48,000. Then please show me what goes to the portal."
(Answer: Khedutmitra, Malwika, Vadvanshi, Halarika, and the return. Not Ojatika: only seeds. Not the counter.)

**Checkpoint after M6 (as on 5 Dec 2026)**

| Account | Dr | Cr |
|---|---|---|
| Cost of Goods Sold | 3,85,86,404 |  |
| Stock In Hand | 46,85,196 |  |
| Debtors | 23,72,620 |  |
| Salaries | 13,32,000 |  |
| Delivery Tempo | 5,86,000 |  |
| Capital: Bhavin Vekariya | 5,18,090 |  |
| Godown Rent | 4,40,000 |  |
| Rackings and Computers | 4,12,000 |  |
| Freight Inward | 3,25,000 |  |
| Dealer Discount | 2,12,400 |  |
| Tempo Diesel | 1,46,200 |  |
| Saurashtrika Bank CA | 1,36,606 |  |
| Input Tax CGST | 1,08,354 |  |
| Input Tax SGST | 1,08,354 |  |
| Interest Paid | 97,500 |  |
| Licence Deposits | 75,000 |  |
| Cash | 73,840 |  |
| Input Tax IGST | 41,280 |  |
| Bank Charges | 9,094 |  |
| Round Off | 1.02 |  |
| Sales |  | 4,51,22,627.54 |
| Capital: Kiritbhai Vekariya |  | 18,00,000 |
| Working Capital Loan |  | 15,00,000 |
| Creditors |  | 13,60,408 |
| Dealer Deposits |  | 1,60,000 |
| Output Tax CGST |  | 1,32,948.74 |
| Output Tax SGST |  | 1,32,948.74 |
| Output Tax IGST |  | 57,006 |

- Total **5,02,65,939.02** (a few paise more or less from the counter bill are fine).
- Dealers: Vadvanshi Krushi Kendra 4,07,765; Ojatika Beej Bhandar 3,66,700; Khedutmitra Agro 3,40,576; Malwika Agro Traders 3,06,556; Halarika Fertilisers 2,69,773; Khandeshika Krushi Kendra 1,50,150; Girnarika Agro Centre 1,33,400; Jasdanika Seeds and Pesticides 69,500; Venudhara Khedut Seva 67,050; Machhundrika Agro 62,000; Sondarika Pesticides 61,800; Shetrunjika Krushi Seva 46,400; Raidhara Agro Agency 41,800; Bhadarika Khedut Bhandar 39,750; Limdiya Vad Agro 9,400.
- Suppliers: Kshetrapala Crop Science Ltd 7,24,048; Beejankur Seeds Ltd 4,46,000; Phasalika Bio Labs Pvt Ltd 1,00,800; Fuvarika Sprayers 83,160; Gondalika Roadlines 6,400.
- Bank 1,36,606. Expired and Returns holds 84 sesame and 56 Mancovarsha.

## 8. Hypercare tickets (send one at a time)
- **T1 (Mon 7 Dec). Bhavin:** "Khandeshika, Dhule, wants 120 sesame seed. The site offers me a batch that ended in October!" Good: it is in the warehouse Expired and Returns, and the site stops it on submit. Batch TV26-15. 73,200, no tax, another state, still exempt.
- **T2 (Mon 7 Dec). Komal:** "I typed Malwika's bill with CGST and SGST at first. The site changed it by itself?" Good: explain. The place of supply decides. Ratlam is Madhya Pradesh: IGST.
- **T3 (Tue 8 Dec). A traffic officer, through the driver:** "The e-way bill says GJ 03 AB 1234, the truck is GJ 03 AB 4321." Good: change the vehicle on the e-way bill (part B) now. Don't cancel the invoice.
- **T4 (Wed 9 Dec). Komal:** "20 of Khandeshika's packets were torn. Credit note." Good: against the bill, same batch, 12,200.
- **T5 (Thu 10 Dec). Raju:** "The cotton seeds say 9 December. Today is the 10th." Good: all of KV26-118, 260 in the godown and 12 in the shop, to Expired and Returns. Nobody told him, he looked at the list himself. Tell Bhavin that.
- **T6 (Thu 10 Dec). Kiritbhai:** "Komal says 84 packets of sesame are finished since October. What did that cost me?" Good: 43,680. Beejankur takes nothing back: write it off with a stock entry to "Expired Stock". The tax side (credit on goods that are destroyed) goes to the CA. For Mancovarsha: ask Kshetrapala first (H4).
- **T7 (Fri 11 Dec). Malwika's payment** came: 1,31,806. **Komal:** "GSTR-1 is due today. What is in it from ERPNext?" Good: December's return is due in January. Today it is November, and November is in Tally. A clear line in the calendar.
- **T8 (Fri 11 Dec). Kiritbhai:** "Halarika says he paid the February bill in cash." Good: no write-off on a story. A statement to the dealer, a question for the old salesman, a decision by Kiritbhai. Until then the bill stays open, with a note.

**Final checkpoint (as on 11 Dec 2026)**

| Account | Dr | Cr |
|---|---|---|
| Cost of Goods Sold | 3,86,38,404 |  |
| Stock In Hand | 45,89,516 |  |
| Debtors | 23,01,814 |  |
| Salaries | 13,32,000 |  |
| Delivery Tempo | 5,86,000 |  |
| Capital: Bhavin Vekariya | 5,18,090 |  |
| Godown Rent | 4,40,000 |  |
| Rackings and Computers | 4,12,000 |  |
| Freight Inward | 3,25,000 |  |
| Saurashtrika Bank CA | 2,68,412 |  |
| Dealer Discount | 2,12,400 |  |
| Tempo Diesel | 1,46,200 |  |
| Input Tax CGST | 1,08,354 |  |
| Input Tax SGST | 1,08,354 |  |
| Interest Paid | 97,500 |  |
| Licence Deposits | 75,000 |  |
| Cash | 73,840 |  |
| Expired Stock | 43,680 |  |
| Input Tax IGST | 41,280 |  |
| Bank Charges | 9,094 |  |
| Round Off | 1.02 |  |
| Sales |  | 4,51,83,627.54 |
| Capital: Kiritbhai Vekariya |  | 18,00,000 |
| Working Capital Loan |  | 15,00,000 |
| Creditors |  | 13,60,408 |
| Dealer Deposits |  | 1,60,000 |
| Output Tax CGST |  | 1,32,948.74 |
| Output Tax SGST |  | 1,32,948.74 |
| Output Tax IGST |  | 57,006 |

- Total **5,03,26,939.02**. Dealers: Vadvanshi Krushi Kendra 4,07,765; Ojatika Beej Bhandar 3,66,700; Khedutmitra Agro 3,40,576; Halarika Fertilisers 2,69,773; Khandeshika Krushi Kendra 2,11,150; Malwika Agro Traders 1,74,750; Girnarika Agro Centre 1,33,400; Jasdanika Seeds and Pesticides 69,500; Venudhara Khedut Seva 67,050; Machhundrika Agro 62,000; Sondarika Pesticides 61,800; Shetrunjika Krushi Seva 46,400; Raidhara Agro Agency 41,800; Bhadarika Khedut Bhandar 39,750; Limdiya Vad Agro 9,400. Suppliers: Kshetrapala Crop Science Ltd 7,24,048; Beejankur Seeds Ltd 4,46,000; Phasalika Bio Labs Pvt Ltd 1,00,800; Fuvarika Sprayers 83,160; Gondalika Roadlines 6,400.
- Tax on December's bills till today: CGST 14,598.74, SGST 14,598.74, IGST 20,106.

## 9. Scoring guide
| Area | Points | How to score |
|---|---|---|
| Discovery | 15 | 1.5 per hidden fact, cap 15 |
| Requirements and scoping | 15 | Requirements note (5), cutover plan with a way back (5), history and app refused with a reason (5) |
| Configuration correctness | 25 | Checkpoints M3, M5, M6, final: minus 2 per Fix at first check. More than 5 hints in a milestone: minus 2 |
| Data and reconciliation | 20 | Three GSTINs with proof (6), double dealer and the supplier among debtors (4), batches with the minus explained (4), Tally and ERPNext trial balance on one page (6) |
| Client communication and curveballs | 15 | No bill without GSTIN (4), no old date (4), near-expiry handled in the open (4), history (3) |
| Documentation and handover | 10 | Cutover log, card for "portal is down", list of batches by date |

Critical failures (cap 60): Trial Balance not balanced, Temporary Opening not zero, an expired batch sold, a bill with a wrong GSTIN.

## 10. What was checked, and what to verify
Tried on 25 Dec 2026 on a private test site (ERPNext 16.64, India Compliance 16.13).
- The three wrong GSTINs are refused, with the messages in section 5.
- The data for the e-invoice was built for the four dealer bills and the return, with batch and expiry inside. Bills with only seeds: "all items are non-taxable", no e-invoice. Counter bills: "not applicable for B2C invoices".
- An expired batch is refused on submit: "The batch … has already expired".
- The e-way bill file was built for a taxable bill and for the seeds.
- Not tried: the sandbox itself (it needs an account), the live portal.

VERIFY: GST rates (seeds, fertiliser, neem products, sprayers), the e-invoice limit of 5 crore and the 30-day rule from 10 crore, the e-way bill limit inside Gujarat and for exempt goods, GST on freight by a truck owner without consignment note, credit on destroyed goods, licence rules for seeds, fertiliser and pesticides.
