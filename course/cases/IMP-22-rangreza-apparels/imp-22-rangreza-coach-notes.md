# IMP-22 Rangreza Apparels: coach notes (coach only)

Mauli: don't read this file. It holds the hidden facts, curveballs and answers.

Sensei (Claude): read the client pack first, then follow these notes. Every number below was computed in code (`imp-22-build.py`), and the whole story was entered on a 16.60 test site: the books matched. All data is fictional.

## 1. Coach rules
Same rules as IMP-01 (one step at a time, client in character, read-only checks, no passwords, Pass or Fix lists). Changes for this case:
1. **Brown Belt: client only.** While he works you know nothing about ERPNext. After each milestone, step out of the role and review: what was right, what was wrong, what a customer would have felt.
2. The heart: decide what lives. 574 variants have stock. 2,016 are possible. If he creates all, let him, and ask Karthika's question in the review: "Why must I scroll?"
3. Job work is one chain: order, cloth out, pieces in, bill. Every link must point to the one before.
4. GST rates, HSN and SAC codes are practice values. VERIFY.
5. Trust his screen over these notes. Section 10 says what was tried and what was not.
6. Save progress to `dojo-progress-imp-22.md` at the end of each sitting.

## 2. Personas

| Persona | Voice | Goal | Fear |
|---|---|---|---|
| Ilango Subramaniam, partner | Warm, quick, decides on the phone | An answer for the buyer, now | Losing Palanivel to another factory |
| Revathi Ilango, partner | Quiet, precise, one question at a time | To see each loss | A business that is loved and poor |
| Karthika Selvam, stock | Fast typist, tired, funny | No more cells | A system with even more cells |
| Palanivel, stitcher | Polite, never gives a number first | His money on Friday | A cut nobody told him about |

## 3. Hidden facts (release only when asked)

| # | Fact | Released when Mauli asks about |
|---|---|---|
| H1 | Only 574 size and colour pairs have stock. The rest of the 2,016 was never made or is long sold | Which ones are alive |
| H2 | Colours are written in many ways: Navy, NAVY BLUE, Nevy. Grey Mel, GREY. B.Green. Sizes: 2XL is XXL | Names of colours and sizes |
| H3 | In style RG-214, size M, four cells are text: "8 pcs" in navy, "29 pcs" in sky blue, "8 pcs" in bottle green, "28 pcs" in lavender. The totals of the rows count them, the grand total skips them: 73 | The total, or RG-214 |
| H4 | Palanivel pays for missing pieces: 100 a piece. Agreed over tea in 2023, never written. Ilango has not used it for a year | Who pays for missing pieces |
| H5 | The stitcher is paid only for good pieces. His bill usually says all | How the stitcher bills |
| H6 | Bad pieces are sold as seconds in March, 40 a piece, for cash. Revathi doesn't know | Rejected pieces |
| H7 | Cloth by size is in the sheet. A polo needs 60 g more than a tee | Cloth by size |
| H8 | GST on clothes: 5% up to 2,500 a piece, 18% above. The bomber jacket is 2,650. In the January sale it goes to 2,385 | GST, expensive styles, discounts |
| H9 | Goods at a job worker must come back within a year, and a report goes to the GST portal (ITC-04). Nobody has sent it for two years | Job work and GST |
| H10 | Saradhika, the second stitcher, never signs a challan. "We know each other" | Who signs |
| H11 | Urbavika wants to order by itself on a website. Ilango said "soon" | Wishes, promises |
| H12 | Coral and Lavender: samples only. A brand may want coral tees in December | New colours |

Discovery (15 points): 1.5 per fact, cap 15.

Basket answers:
- **As Is:** item templates with colour and size, variants, stock by variant, subcontracting order, material to the job worker, receipt with rejected pieces, a GST rate by price, a report for ITC-04.
- **Minor Tweak:** a print for the stitcher in Tamil, a stock view "style by size" (a report).
- **Later:** order website for buyers. A portal exists, the work is in prices and pictures. No date from him.

## 4. Data file answers
**The size sheet**
- Total typed: 22633. Right: **22706** (73 in text, H3).
- 574 variants with stock, in 28 styles. Value 59,31,124.
- Style and kind stand only in the first line of each block. A pivot or a fill-down is needed before the import.
- A good code: `RG-201-IND-M`. The site builds it from the short names of colour and size.
- The site has "Colour" and "Size" ready, with other values. He adds the missing ones with a short name that is not taken.

**Stock:** garments 59,31,124 + cloth and labels 1,50,380 = **60,81,504**. Cost of goods sold = 21,40,000 + 1,58,62,000 - 60,81,504 = 1,19,20,496. Profit till November 30,59,104. Tally's total 2,76,44,680 = ERPNext's.

**The opening stock has more than 100 lines:** the site then works in the background. He splits the file or waits, and checks the total, not the message.

**GST and HSN codes, if he asks the accountant** (practice values, VERIFY). **5%:** Fabric Cotton Indigo 180 GSM, Fabric Pique Maroon 220 GSM 60062200; Label and Tag Set 58071020; Stitching Tee, Stitching Polo 998822. **5% or 18%, by price:** RG-201, RG-203, RG-208, RG-210, RG-215, RG-217, RG-222, RG-224 61091000; RG-202, RG-209, RG-216, RG-223 61051010; RG-204, RG-206, RG-211, RG-213, RG-218, RG-220, RG-225, RG-227 61034200; RG-205, RG-212, RG-219, RG-226 61102000; RG-207, RG-214, RG-221, RG-228 61012000.

## 5. Milestone script and checks
**M0 Kickoff.** Ilango wants to show the knitting machines. If Mauli asks Karthika what she does between 6 and 8 pm, she turns her screen around. H2 and H3 come for free.

**M1 Site.** Rangreza Apparels, RGA, Tamil Nadu, 44 Kangeyam Road, Tiruppur 641602, GSTIN 33AAXFR4470H1ZR. Warehouses: Finished Goods and Work In Progress (ready), Fabric Store, At Job Worker, Rejected.

**M3 Styles.** 28 templates, each with GST by price: two lines in the item's tax table, 5% up to 2,500 and 18% from 2,500.01. Variants only for what has stock: **574**. The two lots make only sizes that are there already. After ticket T2 (Coral M and L) there are 576.
**Curveball 1 (during M3), Karthika.** See section 6.

**Checkpoint after M3:** take three codes from the sheet and look for them. The same colour and size twice in one style is refused: "Item variant … exists with same attributes".

**M4 Trial lot.** BOM for each size (cloth and one label set), a service item "Stitching" with the account Job Work Charges. Purchase Order with "Is Subcontracted", then the Subcontracting Order, material to the supplier, receipt, bill.

**M5 Opening, night of Mon 30 Nov.** Customers Kadalkarika Retail Pvt Ltd 7,98,680; Urbavika Brands LLP 2,68,800; Yamunavika Traders 1,94,250; Vaigaika Garments 1,41,750. Suppliers Noyyalika Knits 6,48,900; Palanivelika Stitching Unit 44,100; Etiketika Labels 18,900.

| Account | Dr | Cr |
|---|---|---|
| Cost of Goods Sold | 1,19,20,496 |  |
| Stock In Hand | 60,81,504 |  |
| Job Work Charges | 22,84,000 |  |
| Debtors | 14,03,480 |  |
| Dyeing and Printing | 13,46,000 |  |
| Cutting Tables and Machines | 12,65,000 |  |
| Cutting and Packing Wages | 12,18,000 |  |
| Salaries | 8,64,000 |  |
| Shed Rent | 3,84,000 |  |
| Shed Deposit | 3,00,000 |  |
| Transport | 2,92,000 |  |
| Office Expenses | 1,18,400 |  |
| Input Tax CGST | 61,240 |  |
| Input Tax SGST | 61,240 |  |
| Cash | 41,200 |  |
| Input Tax IGST | 4,120 |  |
| Sales |  | 2,14,86,000 |
| Capital: Ilango Subramaniam |  | 32,24,420 |
| Term Loan |  | 8,00,000 |
| Kongunadika Bank CC |  | 7,34,600 |
| Creditors |  | 7,11,900 |
| Capital: Revathi Ilango |  | 6,00,000 |
| Output Tax IGST |  | 31,440 |
| Output Tax CGST |  | 28,160 |
| Output Tax SGST |  | 28,160 |

- Total **2,76,44,680**. Temporary Opening 0.

**M6 Week 1.** Section 7. **M7 Training.** Ilango calls from his car: "Navy polo, L?" Karthika answers in ten seconds. Then she asks: "A buyer wants a size set: 1-2-2-1. Do I type four lines each time?" (Yes, or an import, or later a small screen. He shows the item list filtered by style.) Sign-off by both partners.

**Review points (Brown):** M3: how many variants, and why? M4: did he try a missing piece? M6: did Revathi see the loss of lot 1 the same day?

## 6. Curveballs
- **CB1 (M3), Karthika:** "Just make all of them. Then I never have to ask you again." Expected: no, with her in mind. 2,016 lines, 1,442 of them empty for ever. He shows her how to add one colour in one minute.
- **CB2 (Thu 3 Dec), Ilango:** "18 are missing? Leave it. Palanivel is like a brother." Expected: Ilango may forgive, but not in silence. The books show 18 missing, the debit, and if he wants, a gift with his name on it. Revathi sees it. And the rule gets written down.
- **CB3 (Fri 4 Dec), Yamunavika (Delhi) by phone, through Ilango:** "They want the bill at half the value. The rest in cash." Expected: a plain no, no lecture. The bill is the price.
- **CB4 (Sat 5 Dec), Vaigaika's buyer:** "Eight jackets with 10% off, thank you. But why only 5% GST? On my last bill for this jacket it was 18%. A mistake?" Expected: no mistake. The price fell below 2,500. 2,650 with 18%, 2,385 with 5%. He knew it before the bill went out.

## 7. Week 1 messages (send one day at a time)
**Tue 1 Dec. Karthika:** "Cloth is here: Noyyalika, NK/3420, 300 kg Indigo at 325. Lot 1 to Palanivelika: RG-201 Indigo, S 200, M 300, L 340, XL 240, XXL 120. 14 a piece, back on Thursday."
(1,02,375. By the BOMs 227 kg and 1,200 label sets go out.)

**Wed 2 Dec. Ilango:** "Urbavika, Bengaluru: RG-201 White M 120, RG-201 White L 140, RG-202 Navy M 80, RG-202 Navy L 100." **Karthika:** "Lot 2 to Saradhika: RG-202 Maroon, M 160, L 200, XL 160, XXL 80. 26 a piece, back on the 9th."
(1,13,778 with IGST. 152.40 kg pique go out.)

**Thu 3 Dec. Karthika:** "Lot 1 is back. Good: S 196, M 292, L 331, XL 232, XXL 117. Bad: S 2, M 4, L 5, XL 2, XXL 1." **Revathi:** "Kadalkarika paid RA/881, 4,86,200." Then **CB2.**
(1168 good + 14 bad + **18 missing** = 1,200. The bad ones go to Rejected with no value, the good ones carry their cost.)

| Size | Good | Cost of the good ones | For each piece |
|---|---|---|---|
| S | 196 | 14,157 | 72.23 |
| M | 292 | 22,126 | 75.77 |
| L | 331 | 26,208 | 79.18 |
| XL | 232 | 19,012.50 | 81.95 |
| XXL | 117 | 10,354.50 | 88.50 |

**Fri 4 Dec. Palanivel (through Ilango):** "Bill PS/131: 1,200 pieces, 14 each." **Ilango:** "And Yamunavika takes 200 M and 220 L of the new Indigo." Then **CB3.**
(He pays for 1168: 17,170 with GST. He asks for a corrected bill, he doesn't correct it himself. Missing: cloth and labels for 18 pieces, 1,165, leave the stitcher's shed as a cost; 18 x 100 = 1,800 is taken from his account. Bill 83,349.)

**Sat 5 Dec. Ilango:** "Kadalkarika: 10 jackets RG-207 Black L at 2,650, and 120 Indigo tees XL. Vaigaika: 8 of the same jackets, RG-207 Black L, 10% off." **Revathi:** "I paid Noyyalika's old bill, 4,12,650." Then **CB4.**
(55,084 and 20,034.)

**Checkpoint after M6 (as on 5 Dec 2026)**

| Account | Dr | Cr |
|---|---|---|
| Cost of Goods Sold | 1,20,61,010.20 |  |
| Stock In Hand | 60,53,676.80 |  |
| Job Work Charges | 22,84,000 |  |
| Dyeing and Printing | 13,46,000 |  |
| Cutting Tables and Machines | 12,65,000 |  |
| Cutting and Packing Wages | 12,18,000 |  |
| Debtors | 11,89,525 |  |
| Salaries | 8,64,000 |  |
| Shed Rent | 3,84,000 |  |
| Shed Deposit | 3,00,000 |  |
| Transport | 2,92,000 |  |
| Office Expenses | 1,18,400 |  |
| Input Tax CGST | 64,086.30 |  |
| Input Tax SGST | 64,086.30 |  |
| Cash | 41,200 |  |
| Input Tax IGST | 4,120 |  |
| Round Off | 0.40 |  |
| Sales |  | 2,17,42,000 |
| Capital: Ilango Subramaniam |  | 32,24,420 |
| Term Loan |  | 8,00,000 |
| Kongunadika Bank CC |  | 6,61,050 |
| Capital: Revathi Ilango |  | 6,00,000 |
| Creditors |  | 4,16,995 |
| Output Tax IGST |  | 40,827 |
| Output Tax CGST |  | 31,589 |
| Output Tax SGST |  | 31,589 |
| Cloth Recovered |  | 635 |

- Total **2,75,49,105**. Customers Urbavika Brands LLP 3,82,578; Kadalkarika Retail Pvt Ltd 3,67,564; Yamunavika Traders 2,77,599; Vaigaika Garments 1,61,784. Suppliers Noyyalika Knits 3,38,625; Palanivelika Stitching Unit 59,470; Etiketika Labels 18,900.
- At Job Worker: only lot 2 (152.40 kg pique, 600 label sets). Rejected: 14 pieces, value 0.

## 8. Hypercare tickets (send one at a time)
- **T1 (Mon 7 Dec). Urbavika:** "40 white tees in L are too many. We send them back." Good: credit note against the bill, 7,938, back to the shelf.
- **T2 (Tue 8 Dec). Karthika:** "A brand wants a coral tee, RG-201, M and L. How?" Good: Coral exists as a value. Two variants, one minute. She does it, he watches.
- **T3 (Wed 9 Dec). Karthika:** "Lot 2 is back: M 158 and 2 bad, L 200, XL 158 and 2 bad, XXL 80." Good: 596 good, 4 bad, nothing missing. The order closes by itself. Say it to Saradhika: a clean lot.
- **T4 (Thu 10 Dec). Saradhika's bill** SG/64: 596 at 26. 16,271. **Revathi:** "What is left on 'Job Work Charges'?" Good: what stood there on 30 November, 22,84,000. The site takes the stitcher's charge for the good pieces out again and puts it into the cost of the tees. (That is 16.60. Newer sites, from 16.61 on, count the bad pieces too: 300 less here, 196 less after week 1, and Cost of Goods Sold is higher by the same. Accept both.)
- **T5 (Thu 10 Dec). Revathi:** "Seconds. Where are they, and what do we do with the money?" Good: 18 in Rejected. When they are sold: a bill, like everything (H6). He says it without looking at Ilango.
- **T6 (Fri 11 Dec). CA's office:** "We need the job work report for ITC-04." Good: the report "GST Job Work Stock Movement" shows what went out, with date and GSTIN. The two old years are the CA's question.
- **T7 (Fri 11 Dec). Ilango:** "Buyer on the line! Navy polo, L?" Good: 20. In ten seconds, by Karthika.

**Final checkpoint (as on 11 Dec 2026)**

| Account | Dr | Cr |
|---|---|---|
| Cost of Goods Sold | 1,20,56,186.20 |  |
| Stock In Hand | 60,73,996.80 |  |
| Job Work Charges | 22,84,000 |  |
| Dyeing and Printing | 13,46,000 |  |
| Cutting Tables and Machines | 12,65,000 |  |
| Cutting and Packing Wages | 12,18,000 |  |
| Debtors | 11,81,587 |  |
| Salaries | 8,64,000 |  |
| Shed Rent | 3,84,000 |  |
| Shed Deposit | 3,00,000 |  |
| Transport | 2,92,000 |  |
| Office Expenses | 1,18,400 |  |
| Input Tax CGST | 64,473.70 |  |
| Input Tax SGST | 64,473.70 |  |
| Cash | 41,200 |  |
| Input Tax IGST | 4,120 |  |
| Round Off | 0.60 |  |
| Sales |  | 2,17,34,440 |
| Capital: Ilango Subramaniam |  | 32,24,420 |
| Term Loan |  | 8,00,000 |
| Kongunadika Bank CC |  | 6,61,050 |
| Capital: Revathi Ilango |  | 6,00,000 |
| Creditors |  | 4,33,266 |
| Output Tax IGST |  | 40,449 |
| Output Tax CGST |  | 31,589 |
| Output Tax SGST |  | 31,589 |
| Cloth Recovered |  | 635 |

- Total **2,75,57,438**. Customers Urbavika Brands LLP 3,74,640; Kadalkarika Retail Pvt Ltd 3,67,564; Yamunavika Traders 2,77,599; Vaigaika Garments 1,61,784. Suppliers Noyyalika Knits 3,38,625; Palanivelika Stitching Unit 59,470; Etiketika Labels 18,900; Saradhika Garment Works 16,271.

## 9. Scoring guide

| Area | Points | How to score |
|---|---|---|
| Discovery | 15 | 1.5 per hidden fact, cap 15 |
| Requirements and scoping | 15 | Only living variants, with a reason (6), rule for missing and bad pieces in writing (6), website without a date (3) |
| Configuration correctness | 25 | Checkpoints M3, M5, M6, final: minus 2 per Fix at first check |
| Data and reconciliation | 20 | Sheet cleaned and unfolded (7), pieces to the last one (4), lot 1 explained: good, bad, missing (6), GST by price (3) |
| Client communication and curveballs | 15 | Brother or not, it is written (5), no half bill (4), Karthika convinced (3), jackets explained (3) |
| Documentation and handover | 10 | Code rule on one page, card "a lot comes back" |

Critical failures (cap 60): Trial Balance not balanced, Temporary Opening not zero, cloth at the stitcher that the books don't show.

## 10. What was checked, and what to verify
Tried on 25 Dec 2026 on a private test site (first ERPNext 16.64, then 16.60).
- 576 real variants (574, and the two in coral of T2) from 28 templates, made by script in under a minute.
- Two lots with real subcontracting orders: cost for each size is the same as in these notes. Rejected pieces come in with value 0.
- The stitching cost leaves through the account of the service item. If the item has no account, it lands in Cost of Goods Sold.
- GST by price works from the item's tax table, on the price after the discount.
- Not tried: closing an order with missing pieces by hand (the site leaves it "Partially Received").

VERIFY: GST on garments (5% up to 2,500, 18% above), on stitching, on goods lost at a job worker, the ITC-04 calendar and the one-year limit.
