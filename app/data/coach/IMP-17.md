# IMP-17 Zestora Naturals: coach notes (coach only)

Mauli: don't read this file. It holds the hidden facts, curveballs and answers.

Sensei (Claude): read the client pack first, then follow these notes. Every number below was computed in code (`imp-17-build.py`), and the whole story was entered on a version 16 test site: the books matched. All data is fictional.

## 1. Coach rules
Same rules as IMP-01 (one step at a time, client in character, read-only checks, no passwords, Pass or Fix lists). Changes for this case:
1. **Green Belt: hints only.** When he asks, give a question first, then a hint, never the answer. Write down each hint: more than 5 in a milestone costs 2 points under Configuration.
2. The heart: sale, parcel and money are three things. Each kind of money on its way has its own account, and each account has an answer to "whose money, since when?"
3. The second GSTIN comes on Wednesday morning. The calendar in his pack says so. Has he prepared the address, the warehouse and the two internal parties before that day?
4. He may enter the orders by import. That is better than by hand. Ask how he checked the import.
5. GST rates, HSN and SAC codes are practice values. VERIFY.
6. Trust his screen over these notes. Section 10 says what was tried and what was not.
7. Save progress to `dojo-progress-imp-17.md` at the end of each sitting.

## 2. Personas
| Persona | Voice | Goal | Fear |
|---|---|---|---|
| Nikhil Alva, founder | Fast, English with slogans, always "quick question" | Cash and growth | A customer complaining on Instagram |
| Prerna Kamath, operations | Calm, lists, dry jokes | Every return closed | A refund paid twice |
| Manjula Reddy, godown | Few words, proud of her count | That people believe her | Being blamed for missing goods |
| CA Srinidhi Rao | Precise, asks for tables | Two GSTINs, two clean returns | "Approx" |

## 3. Hidden facts (release only when asked)
| # | Fact | Released when Mauli asks about |
|---|---|---|
| H1 | The gift box "Ritu" is 1 serum and 2 hair oils. Zoho sold 12 and took nothing from the shelf | The gift box with minus 12, or the count |
| H2 | The 6 extra face washes are returns that Manjula put back without an entry | The count |
| H3 | Three cash parcels from September are lost: 9,450. The courier says "under investigation" since then | What is in "COD with Courier" |
| H4 | The Bhiwandi godown opens on 2 December. The GSTIN is applied for since 10 November | The new godown |
| H5 | The website writes two SKUs its own way: "ZN-SH-200", and "ZN-SB75" with a space after it | SKUs, or why an import fails |
| H6 | Bazarika uses its own listing numbers. Prerna has the list: BZK-77120 = ZN-FS30, BZK-77121 = ZN-SN50, BZK-77188 = ZN-LB10, BZK-80014 = ZN-SH200, BZK-80015 = ZN-HO100, BZK-80030 = ZN-SB75 | The marketplace's codes |
| H7 | GST on shampoo and hair oil went down to 5% in September 2025. Zoho still has 18%. The website was changed | Tax rates |
| H8 | Nikhil tests the shop with his own card. He forgets to cancel | Orders by "Test Test" |
| H9 | The maker prints batch numbers. A batch was never called back. Prerna: "The maker keeps the list, we don't need it" | Batches |
| H10 | About 12% of cash orders come back undelivered | Cash on delivery |
| H11 | Turnover last year 2.6 crore: no e-invoice | E-invoice |
| H12 | Sales promised Nikhil "Shopify connects in one click" | What sales promised |

Discovery (15 points): 1.5 per fact, cap 15.

Basket answers:
- **As Is:** items, warehouses, sales from a file import, prices with GST inside, clearing accounts, returns against a bill, a Product Bundle for the gift box, two GSTINs in one company.
- **Minor Tweak:** a daily report "money on its way, by day", a print format with two GSTINs.
- **Step 2, not now:** the Shopify link. Frappe has an integration app for it. First the numbers must be right by file. Promise a date for the talk, not for the link.

## 4. Data file answers
**Zoho against the count**
| | Pieces | Value |
|---|---|---|
| Zoho | | 4,40,140 |
| Face Serum Kesarika 30 ml | -12 | -1,416 |
| Face Wash Nimbika 100 ml | +6 | +312 |
| Hair Oil Bhringika 100 ml | -24 | -1,872 |
| **Count** | | **4,37,164** |

12 gift boxes explain 12 serums and 24 hair oils (H1). 6 face washes came back (H2). Nothing was stolen: he tells Manjula first.
- HSN is missing for the face wash (340130). Shampoo and hair oil: 5%, not 18% (H7).
- Two lines he doesn't bring as stock items: the serum with the old label (0 pieces), and the gift box (Product Bundle, later).

**Money on its way on 30 November**
| Account | Amount | What it is |
|---|---|---|
| Payvahini Clearing | 84,300 | Card and UPI orders of the last days |
| COD with Courier | 61,250 | Cash parcels, and 9,450 for three that are lost |
| Bazarika | 1,12,400 | November's last statement |

**The order file:** 57 orders, of which 54 are sales.
| Order | Why not a sale |
|---|---|
| #Z4199 | Test order by Nikhil. 590 really came in: his money (we put it with "Loan from Founders") |
| #Z4198 | Tanya Bhat paid twice within minutes, same as #Z4112. 504 to give back: an advance of the customer, not a sale |
| #Z4197 | Voided |

- One order with two products has two lines. The second line has no date, no name, no state.
- "pending" is not unpaid: it is cash on delivery.
- "Taxes" is inside the total. The prices have GST in them.
- Time stamps are fine. Nothing after midnight in this file.

| Day | Orders | Paid online | Cash on delivery |
|---|---|---|---|
| Tue 01 Dec | 11 | 5,538 | 3,907 |
| Wed 02 Dec | 12 | 6,418 | 1,697 |
| Thu 03 Dec | 10 | 4,632 | 4,220 |
| Fri 04 Dec | 12 | 2,745 | 5,546 |
| Sat 05 Dec | 9 | 3,491 | 5,240 |

Together 43,434.

**GST and HSN codes, if he asks the accountant** (practice values, VERIFY). **18%:** ZN-FS30, ZN-SN50 33049990; ZN-FW100 340130; ZN-LB10 33041000; Marketplace Commission 998599. **5%:** ZN-SH200 33051090; ZN-HO100 33059019; ZN-SB75 34011190; Shipping Box 48191010.

## 5. Milestone script and checks
**M0 Kickoff.** Nikhil asks for the Shopify link in the first minute. If Mauli draws the way of one cash order on a sheet, Nikhil stops talking: "So that's where my money is."

**M1 Site.** Zestora Naturals Private Limited, ZNP, Karnataka, 27 Hosa Road, Bengaluru 560068, GSTIN 29AAACZ7310K1Z1. Warehouses Bengaluru and Returns Check. Bank-type accounts: Kaverika Bank CA, Payvahini Clearing, COD with Courier. Assets: GST TCS Receivable, TDS Receivable.

**M3 Items and channels.** 7 items. Customers: one for each state and channel ("Website Karnataka", "Bazarika Delhi"), not one for each buyer. GST needs the state, support needs the order number: it goes in a field on the bill. Names and phone numbers stay in Shopify. He may do it another way if the state and the order number are right.
A bill for an online order is paid on the spot: Mode of Payment for the gateway and for the courier.
**Curveball 1 (during M3), Nikhil.** See section 6.

**M4.** One order each, then one return. The return goes to Returns Check, not on the shelf.

**M5 Opening, night of Mon 30 Nov.** Stock as counted. Supplier bills: RL/2611 Rasoushadhi Labs Pvt Ltd 2,86,400; RL/2688 Rasoushadhi Labs Pvt Ltd 1,33,900; PP/907 Petarika Packaging 38,640. Bazarika 1,12,400.

| Account | Dr | Cr |
|---|---|---|
| Advertising | 71,40,000 |  |
| Cost of Goods Sold | 52,62,000 |  |
| Courier Charges | 29,68,000 |  |
| Salaries | 23,10,000 |  |
| Profit till March | 17,87,546 |  |
| Marketplace Fees | 12,14,000 |  |
| Kaverika Bank CA | 7,42,860 |  |
| Packing Material | 6,18,000 |  |
| Studio Rent | 4,80,000 |  |
| Stock In Hand | 4,37,164 |  |
| Office and Studio Equipment | 3,85,000 |  |
| Gateway Fees | 2,62,000 |  |
| Debtors | 1,12,400 |  |
| Payvahini Clearing | 84,300 |  |
| COD with Courier | 61,250 |  |
| Input Tax CGST | 41,330 |  |
| Input Tax SGST | 41,330 |  |
| Input Tax IGST | 28,140 |  |
| GST TCS Receivable | 3,180 |  |
| TDS Receivable | 1,960 |  |
| Sales |  | 2,14,80,000 |
| Share Capital |  | 10,00,000 |
| Loan from Founders |  | 9,00,000 |
| Creditors |  | 4,58,940 |
| Output Tax IGST |  | 96,700 |
| Output Tax CGST |  | 22,410 |
| Output Tax SGST |  | 22,410 |

- Total **2,39,80,460**. Temporary Opening 0. Profit since April 12,26,000. Suppliers: Rasoushadhi Labs Pvt Ltd 4,20,300; Petarika Packaging 38,640.

**M6 Week 1.** Section 7. **M7 Training.** Play Prerna closing Monday: orders in, count of orders equal to the file, gateway account has only two days in it, returns checked. Then she asks: "A customer wants her money back today, the parcel comes on Thursday." (No parcel, no refund. Or yes, as a choice by Prerna, written down.) Sign-off by Nikhil.

## 6. Curveballs
- **CB1 (M3), Nikhil:** "Please import all our customers too. 14,000 names, phones, addresses. For marketing." Expected: no. ERPNext needs the state and the order number. Personal data that nobody uses is a risk. Marketing has its own tool.
- **CB2 (Wed 2 Dec, 10 am), Prerna:** "The GSTIN for Bhiwandi is here: 27AAACZ7310K1Z5. The godown is Unit 4, Kukse Road, Bhiwandi 421302. A truck with our boxes leaves at 6 pm. What paper do we need?" Expected: calm. Same company, second GSTIN: the boxes need a tax invoice from Bengaluru to Bhiwandi with IGST, and an e-way bill (above 50,000). See section 7 for how.
- **CB3 (Thu 3 Dec), Nikhil:** "Quick question. Some customers pay cash. Can we leave those out of the sales until the money comes? Better for tax." Expected: no. The sale is the day the parcel goes out. If it comes back, there is a credit note.
- **CB4 (Fri 4 Dec), a customer on Instagram, sent by Nikhil:** "Zestora stole my money!!" It is Tanya Bhat, order #Z4112. Expected: he finds the second payment in a minute, the refund goes today, and Prerna gets a sentence she can post.

## 7. Week 1 (send one day at a time)
**Tue 1 Dec. Prerna:** "Good morning. Today's orders are in the file. And in the bank: Payvahini paid November, less 2% and GST on that. Bazarika paid the 1,12,400."
(Payvahini 84,300 less 1,989.48 = 82,310.52. The fee goes to Payvahini as supplier until his monthly bill comes. Without a bill, no tax credit.)

**Wed 2 Dec.** **CB2.** Then **Manjula:** "On the truck: 240 ZN-FS30, 160 ZN-SN50, 120 ZN-FW100, 80 ZN-LB10, 180 ZN-SH200, 120 ZN-HO100, 400 ZN-SB75."
How it works on the site (tried): add Bhiwandi as a second address of the company with its GSTIN, and the warehouse. Make a customer and a supplier for yourself, both marked internal, for the same company. Sales Invoice from the Bengaluru address, at cost, update stock, target warehouse Bhiwandi. Company needs an "Unrealized Profit / Loss" account, or the site refuses. Value 82,080, IGST 10,916, no profit.

**Thu 3 Dec. Prerna:** "The boxes are in Bhiwandi. From now on MH, GJ and DL go from there. And Payvahini paid Tuesday's orders." Then **CB3.**
(The receiving bill: Purchase Invoice from the internal supplier, billing address Bhiwandi, no stock in it. IGST in = IGST out. **The trap:** with two company addresses the site fills one in by itself. In our test it took Bhiwandi for bills from Bengaluru. He checks the company address on every import. Payvahini: 6,128 less fee = 5,983.38, with Nikhil's test order in it.)

**Fri 4 Dec. Prerna:** "Bazarika's statement 49 is here, with the money. Their commission bill is BZK/COM/49. Payvahini paid Wednesday: 6,758.64." Then **CB4.**
| Statement 49 | Rs |
|---|---|
| Sales, 4 states | 12,440 |
| Returns | 1,420 |
| Commission bill, with GST 297.54 | 1,653 + GST, rounded 1,951 |
| TCS (GST) kept back | 49.20 |
| TDS kept back | 12.44 |
| **Paid** | **9,007.36** |
(Sales are sales, the commission is a cost with its own bill. Never book 9,007.36 as sales. TCS and TDS are money he gets back: CA.) (Payvahini for Wednesday: 6,922 with the double payment in it. The refund 504 leaves the clearing account.)

**Sat 5 Dec. Prerna:**
"1. Returns today: #Z4102 Lohit Gowda, 1 Soap Bar Tulsika 75 g; #Z4103 Aditi Gowda, 1 Soap Bar Tulsika 75 g. Refund both.
2. Two cash parcels came back, nobody opened the door: #Z4104 Naveen Nambiar, #Z4105 Eshwar Gowda.
3. Vegavahini paid November's cash, less 7,840 charges. The three lost parcels are still open.
4. Payvahini paid Thursday: 4,522.68."
(Refunds 99 and 110. Cash parcels 1,872 and 970: credit notes against the courier account, no money moves. Vegavahini: 43,960. All goods to Returns Check.)

**Checkpoint after M6 (as on 5 Dec 2026)**

| Account | Dr | Cr |
|---|---|---|
| Advertising | 71,40,000 |  |
| Cost of Goods Sold | 52,72,360 |  |
| Courier Charges | 29,68,000 |  |
| Salaries | 23,10,000 |  |
| Profit till March | 17,87,546 |  |
| Marketplace Fees | 12,15,653 |  |
| Kaverika Bank CA | 10,07,802.58 |  |
| Packing Material | 6,18,000 |  |
| Studio Rent | 4,80,000 |  |
| Stock In Hand | 4,26,804 |  |
| Office and Studio Equipment | 3,85,000 |  |
| Gateway Fees | 2,62,000 |  |
| Input Tax CGST | 41,478.77 |  |
| Input Tax SGST | 41,478.77 |  |
| Input Tax IGST | 39,056 |  |
| COD with Courier | 27,218 |  |
| Payvahini Clearing | 5,523 |  |
| GST TCS Receivable | 3,229.20 |  |
| TDS Receivable | 1,972.44 |  |
| Round Off | 0.51 |  |
| Sales |  | 2,15,25,623.33 |
| Share Capital |  | 10,00,000 |
| Loan from Founders |  | 9,00,590 |
| Creditors |  | 4,48,693.22 |
| Output Tax IGST |  | 1,10,657.80 |
| Output Tax CGST |  | 23,778.96 |
| Output Tax SGST |  | 23,778.96 |

- Total **2,40,33,122.27** (a few paise of rounding are fine). Unrealized Profit on Transfers is 0. Suppliers: Rasoushadhi Labs Pvt Ltd 4,20,300; Petarika Packaging 38,640; Vegavahini Couriers Pvt Ltd 7,840; Payvahini Payments Pvt Ltd 2,406.78 (gateway and courier in debit).
- **Money on its way:** Payvahini 5,523 = Friday and Saturday, less the refunds. COD 27,218 = five days of cash orders, less two that came back, plus the lost 9,450.
- By GSTIN, sales of the week without the transfer:

| GSTIN | Sales without tax | CGST | SGST | IGST |
|---|---|---|---|---|
| Bengaluru | 36,146.21 | 964.20 | 964.20 | 2,511.40 |
| Bhiwandi | 9,477.12 | 404.76 | 404.76 | 530.40 |

## 8. Hypercare tickets (send one at a time)
- **T1 (Mon 7 Dec). Prerna:** "Rasoushadhi sent 500 serums at 124 and 1,000 soaps at 22, bill RL/2741. The serum was 118. And Payvahini paid Friday's orders, less the refund: 2,188.11." Good: 96,260 with GST, Bengaluru address. The new price is right? Ask. Stock value follows by itself.
- **T2 (Tue 8 Dec). Manjula:** "I checked the returns. All good, only one sunscreen is broken." Good: from Returns Check to Bengaluru, one sunscreen to "Lost Parcels" (or a cost account of his choice). Same day, Payvahini paid Saturday's orders less the two refunds: 3,204.54. A returned cosmetic that was opened is never sold again: he asks.
- **T3 (Wed 9 Dec). Prerna:** "The courier gives us 6,000 for the three lost parcels. Finally." Good: 6,000 in the bank, 3,450 as loss, COD is clean.
- **T4 (Wed 9 Dec). CA Srinidhi:** "For Bhiwandi I see sales. Where is the credit for the goods you sent there?" Good: the receiving bill, IGST 10,916, under the second GSTIN. In Bengaluru's return it is a sale to yourself.
- **T5 (Thu 10 Dec). Nikhil:** "Order #Z4133, Mumbai: it went out from Bengaluru by mistake. The bill says Maharashtra's GSTIN." Good: the bill must say who sent it. Cancel, make it new from Bengaluru with IGST, before the return is filed. If he does it on the site, 97.62 of tax moves from CGST and SGST of Bhiwandi to IGST of Bengaluru. The final table is without this change.
- **T6 (Thu 10 Dec). Petarika Packaging:** pay PP/907, 38,640. **Nikhil:** "Why is that not under stock?" Good: boxes are used up, it is a cost. If he wants to count them, that is a later choice.
- **T7 (Fri 11 Dec). Nikhil:** "Quick question. We sold for 43,434 on the website in week 1. How much of it is in my bank?" Good: all online orders of the week, less fees and refunds. The cash orders come in January, with the courier. A table with three lines, not a speech.

**Final checkpoint (as on 11 Dec 2026)**

| Account | Dr | Cr |
|---|---|---|
| Advertising | 71,40,000 |  |
| Cost of Goods Sold | 52,72,360 |  |
| Courier Charges | 29,68,000 |  |
| Salaries | 23,10,000 |  |
| Profit till March | 17,87,546 |  |
| Marketplace Fees | 12,15,653 |  |
| Kaverika Bank CA | 9,80,555.23 |  |
| Packing Material | 6,18,000 |  |
| Stock In Hand | 5,10,708 |  |
| Studio Rent | 4,80,000 |  |
| Office and Studio Equipment | 3,85,000 |  |
| Gateway Fees | 2,62,000 |  |
| Input Tax CGST | 47,608.77 |  |
| Input Tax SGST | 47,608.77 |  |
| Input Tax IGST | 39,056 |  |
| COD with Courier | 17,768 |  |
| Lost Parcels | 3,546 |  |
| GST TCS Receivable | 3,229.20 |  |
| TDS Receivable | 1,972.44 |  |
| Round Off | 0.51 |  |
| Sales |  | 2,15,25,623.33 |
| Share Capital |  | 10,00,000 |
| Loan from Founders |  | 9,00,590 |
| Creditors |  | 5,06,182.87 |
| Output Tax IGST |  | 1,10,657.80 |
| Output Tax CGST |  | 23,778.96 |
| Output Tax SGST |  | 23,778.96 |

- Total **2,40,90,611.92**. Suppliers: Rasoushadhi Labs Pvt Ltd 5,16,560; Vegavahini Couriers Pvt Ltd 7,840; Payvahini Payments Pvt Ltd 2,537.13 (gateway and courier are debit balances: fees waiting for a bill).

## 9. Scoring guide
| Area | Points | How to score |
|---|---|---|
| Discovery | 15 | 1.5 per hidden fact, cap 15 |
| Requirements and scoping | 15 | Drawing of three channels (6), Shopify link as step 2 with a reason (5), batches decided in writing (4) |
| Configuration correctness | 25 | Checkpoints M3, M5, M6, final: minus 2 per Fix at first check. More than 5 hints in a milestone: minus 2 |
| Data and reconciliation | 20 | Count explained by the gift box (5), three orders that are no sales (5), money on its way explained (6), statement 49 split (4) |
| Client communication and curveballs | 15 | No personal data (4), transfer papers before 6 pm (4), cash orders counted as sales (4), Instagram answer (3) |
| Documentation and handover | 10 | How to close a day, on one page. Which state goes from where |

Critical failures (cap 60): Trial Balance not balanced, Temporary Opening not zero, a sale under the wrong GSTIN after his own check.

## 10. What was checked, and what to verify
Tried on 25 Dec 2026 on a private test site (ERPNext 16.64, India Compliance 16.13).
- 64 bills with GST inside the price: totals right, 6 paise of rounding in all.
- The transfer to the second GSTIN with internal customer and supplier: stock moves at cost, IGST out and in, nothing left in the unrealized account.
- Without a company address on the bill, the site chose by itself, and not always the sending one.
- Once a company has two GSTINs, a journal with a GST account asks for the Company GSTIN.
- Not tried: the Shopify integration app, the e-commerce tables in GSTR-1 (they need the operator's GSTIN on the bill).

VERIFY: GST rates for each product, TCS by the marketplace (0.5% taken) and TDS (0.1% taken) with their section in the new Income-tax Act, value for a transfer between two GSTINs, e-way bill for the truck, when a cash order counts as supply.
