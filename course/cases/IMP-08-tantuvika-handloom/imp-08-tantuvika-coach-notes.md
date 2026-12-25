# IMP-08 Tantuvika Handloom Boutique: coach notes (coach only)

Mauli: don't read this file. It holds the hidden facts, curveballs and answers.

Sensei (Claude): read the client pack first, then follow these notes. Every number below was computed in code (`imp-08-build.py`). All data is fictional.

## 1. Coach rules
Same rules as IMP-01 (one step at a time, client in character, read-only checks, no passwords, Pass or Fix lists). Changes for this case:
1. **Yellow Belt: coach, don't show.** The first question for M3 is: "How many items will you have at the end?" Let him count on paper before he touches the site.
2. If he plans 5 separate items per colour without templates, let him do one design that way. Then ask: "She adds a colour next month. What do you do?"
3. For the story days he uses Sales Invoices with "Include Payment (POS)" ticked. The POS screen is tested once in M4.
4. Trust his screen over these notes. Section 10 lists what was read in the source code and what was not.
5. Save progress to `dojo-progress-imp-08.md` at the end of each sitting.

## 2. Personas
| Persona | Voice | Goal | Fear |
|---|---|---|---|
| Vasudha Rathi, owner | Warm, visual, jumps between topics, voice notes | Know what is left without calling anyone | Looking unprofessional to a client |
| Kailash Saini, shop | Unhurried, respectful, exact when asked directly | One place to type | Being blamed for the sheet |
| Payal Mathur, fair and Instagram | Fast, short, emojis | Sell from the phone | A slow screen with a queue in front |
| CA Dinesh Khandal | Formal email, short | The right rate per piece | 18% goods billed at 5% |

## 3. Hidden facts (release only when asked)
| # | Fact | Released when Mauli asks about |
|---|---|---|
| H1 | Number sizes are old chest sizes: 36 is S, 38 is M, 40 is L, 42 is XL | Sizes |
| H2 | The Exhibition tab is last year's fair. Everything that came back is already in the store room | That tab |
| H3 | Kailash moved 6 Maroon kurtas in L to the shop on 28 Nov. He wrote a note but left the row | The note "moved to shop" |
| H4 | The White shirts in M are typed twice in the Shop tab: once by Kailash, once by Payal ("P"). There are 4, not 8 | The two rows |
| H5 | Paper carry bags are packing. They are not sold, and she doesn't want to count them | The carry bags |
| H6 | The craft fair is Fri 11 to Sun 13 Dec. Payal goes alone with stock from the store room | Places, events, the calendar |
| H7 | Exchange within 7 days with the bill. No cash back | Returns |
| H8 | Tag prices are before GST. The tags say "+ GST" | Price, GST |
| H9 | Only Vasudha gives a discount. Payal gave 30% at last year's fair | Discounts |
| H10 | Kailash and Payal must not see the cost price | Users |
| H11 | Every month the weavers send a colour nobody ordered. She names it on the spot | New products, new colours |
| H12 | On Sunday she wants to see which size and colour is finished, so that she can call the weavers | Reports |

Discovery (15 points): 1.5 per fact, cap 15.

Basket answers:
- **As Is:** item templates and variants by size and colour, three warehouses, a POS profile per till, UPI, card and cash, item prices, a pricing rule for a sale, GST that depends on the price per piece, barcodes, exchange and return, stock balance by variant.
- **Minor Tweak:** a small label print format with barcode, size, colour and price; a bill format with her logo; hide cost from two users.
- **Code, or a phase of its own:** Instagram orders that enter themselves. An online store (Frappe has a separate app for that: check the Marketplace, don't promise a date).
- **Not needed:** paper bags as stock.

## 4. Data file answers
**The stock sheet**
- D1: Colours are typed many ways: Indigo, indigo blue, Neel; Maroon, Mehroon, "maroon " with a space; Mustard, Haldi; Off White, offwhite, Cream. The line at the bottom of the Prices tab explains three of them. **White and Off White are two different colours.** Merging them is a mistake.
- D2: Sizes are typed as letters, words and numbers (H1).
- D3: "Free", "-" and blank on sarees and dupattas mean: no size. They vary by colour only.
- D4: Item names are typed two or three ways.
- D5: Maroon kurta L is counted twice, 6 pieces, Rs 5,700 (H3).
- D6: White shirt M is typed twice, 4 pieces, Rs 3,520 (H4).
- D7: Mustard dupatta in the Shop tab: the cost is typed as text ("Rs 640/-"), so its value shows an error and Rs 5,120 is missing from the total.
- D8: Indigo jacket L in the Store room tab: value shows #REF!. Quantity 2 and cost 1,650 are fine: 3,300.
- D9: Carry bags, Rs 2,400, are not stock for sale (H5). Treat them as an expense when bought.
- D10: The Exhibition tab is dead (H2). Importing it is a Fix.

**The bridge to Vasudha's total.** She says **2,32,840**. The right value is **2,26,340**. The difference is **6,500**: 5,700 + 3,520 + 2,400 counted too much, less 5,120 not counted.

**Right stock on 5 Dec**

| Item | Colours | Sizes | Shop | Store Room | Cost | Price | GST |
|---|---|---|---|---|---|---|---|
| Cotton Kurta | Indigo, Maroon, Mustard | S, M, L, XL (no Mustard S) | 32 | 43 | 950 | 1,800 | 5% |
| Handloom Shirt | White, Off White | M, L, XL (no Off White XL) | 13 | 14 | 880 | 1,600 | 5% |
| Quilted Jacket | Indigo, Maroon | S, M, L (no Maroon S) | 10 | 9 | 1,650 | 2,900 | 18% above Rs 2,500, else 5% |
| Block Print Saree | Indigo, Maroon, Mustard, Off White | none | 8 | 12 | 2,700 | 4,600 | 5% |
| Chanderi Dupatta | Indigo, Maroon, Mustard, White | none | 23 | 34 | 640 | 1,200 | 5% |
| Potli Bag | none | none | 20 | 30 | 190 | 400 | 5% |

- **5 templates, 29 variants and 1 plain item.** Pieces: 248 (Shop 106, Store Room 142). Value: Shop **98,460**, Store Room **1,27,880**.

By piece (Shop / Store Room):

| Item | S | M | L | XL |
|---|---|---|---|---|
| Kurta Indigo | 3 / 4 | 5 / 8 | 4 / 6 | 2 / 3 |
| Kurta Maroon | 2 / 3 | 4 / 6 | 6 / 0 | 1 / 2 |
| Kurta Mustard | - | 3 / 5 | 2 / 4 | 0 / 2 |
| Shirt White | - | 4 / 3 | 3 / 4 | 2 / 2 |
| Shirt Off White | - | 2 / 2 | 2 / 3 | - |
| Jacket Indigo | 2 / 1 | 3 / 2 | 2 / 2 | - |
| Jacket Maroon | - | 2 / 2 | 1 / 2 | - |

Sarees: Indigo 3 / 4, Maroon 2 / 3, Mustard 2 / 2, Off White 1 / 3. Dupattas: Indigo 6 / 10, Maroon 5 / 8, Mustard 8 / 6, White 4 / 10. Potli bags 20 / 30.

**HSN (practice values, VERIFY):** kurta 621142, shirt 620520, jacket 620432, saree 520852, dupatta 621410, potli bag 420222.
**GST:** clothes up to Rs 2,500 a piece 5%, above that 18%, since 22 Sep 2025 (told to Parliament by the Finance Ministry; checked on 25 Dec 2026). Sarees and dupattas are treated as 5% at any price here. Potli bags at 5% as handicraft: ask the CA.

**Parties:** Tantuvika Handloom Boutique 08BMQPR4482K1Z5; Tanabana Weavers Collective LLP 23AAQFT6015C1ZE; Chhapakar Prints 08CLWPS3397D1ZA; Rangmala Haveli Hotels Pvt Ltd 08AAHCR9174B1Z7. Tanabana is in Madhya Pradesh: IGST. Chhapakar and the hotel are in Rajasthan.

## 5. Milestone script and checks
**M0 Kickoff.** Vasudha is in the shop. She stops twice to serve a customer. If Mauli asks "what makes two pieces different for you?", she lights up and gives H11.

**M1 Site.** Tantuvika Handloom Boutique, abbreviation THB, India, INR, fiscal year 1 Apr 2026 to 31 Mar 2027. Address: 14 Ashok Marg, C-Scheme, Jaipur 302001, Rajasthan. GSTIN 08BMQPR4482K1Z5. If he asks, the client sends both.

**M2 People, places, tills.** Warehouses: Shop, Store Room, Fair. Payment modes: Cash, UPI (to HDFC Bank), Card (to an account like "Card Receivable", because the bank pays later and keeps a charge). Two POS profiles: Shop and Fair, each with its own warehouse and its own user. Kailash and Payal: no cost, no discount.

**M3 Items and variants.** Size and Colour are already there on a new site, with their own values (Small, Medium...). He changes them, he doesn't make second ones. Two attributes: Size (S, M, L, XL) and Colour (Indigo, Maroon, Mustard, White, Off White), each value with a short code. Five templates. Kurta, shirt and jacket use both attributes. Saree and dupatta use Colour only. Potli Bag has no variants.
**Curveball 1 (during M3), Vasudha.** See section 6.
The jacket needs two GST rows on the item: 5% with a maximum net rate of 2,500, and 18% from 2,500.01 with a very high maximum. If he sets only 18%, don't warn him: Curveball 2 will.

**Checkpoint after M3**
- 5 templates, 29 variants, 1 plain item. No variant for a size and colour that doesn't exist (allowed, but ask why).
- 5 colours, 4 sizes. No "Neel", no "38", no "Free".
- 30 selling prices: one row for each variant and one for the potli bag, by import. The site refuses a price on a template.
- HSN on all items. Jacket at 18% for the list price.
- Cleaning log with D1 to D10.

**M4 Bill, labels, dry run.** Opens the till on the POS screen, one test bill with UPI, closes the till, looks at what was made, cancels everything. One label with barcode, size and colour.

**M5 Opening, night of Sat 5 Dec.** Stock Reconciliation (Opening Stock) for two warehouses: 2,26,340. Two opening supplier bills: 26,880 and 18,900. One Opening Journal Entry for the rest. **Capital is the balancing figure: 5,44,860.** He sends it to Dinesh with the stock value.

| Account | Dr | Cr |
|---|---|---|
| HDFC Bank | 2,85,000 |  |
| Stock In Hand | 2,26,340 |  |
| Furniture and Fixtures | 1,20,000 |  |
| Security Deposit: shop | 90,000 |  |
| Cash | 22,400 |  |
| Input Tax CGST | 3,150 |  |
| Input Tax SGST | 3,150 |  |
| Input Tax IGST | 2,480 |  |
| Capital: Vasudha |  | 5,44,860 |
| Loan: R. K. Rathi |  | 1,50,000 |
| Creditors |  | 45,780 |
| Output Tax CGST |  | 5,940 |
| Output Tax SGST |  | 5,940 |

- Total **7,52,520**. Temporary Opening 0.

**M6 Week 1.** Section 7, one day at a time.

**M7 Training.** Play Payal first, standing, phone in one hand: "There are six people in the queue. Show me only the bill." He has 5 minutes. Then Kailash: "New stock came. Where do I write it?" (Purchase Receipt, then he sees it in the store room.) Then Vasudha asks for her Sunday view: Item Variant Details for one design, or Stock Balance by item group with the variant columns switched on. Each explains one flow back. Sign-off by Vasudha.

**M8 Hypercare.** Section 8. **M9 Retrospective.** Score, then teach-back.

## 6. Curveballs
- **CB1 (M3), Vasudha:** "This is too many items! Make only one 'Cotton Kurta'. Colours I know by heart." Expected: go back to her own story. "With one item, ERPNext says 75 kurtas. The bride asks for Maroon M. You look for an hour again." Show her the template with its variants: one page, one design. She agrees at once.
- **CB2 (Sat 12 Dec), Vasudha:** "From today jackets are 20% off till New Year. 2,900 minus 20%." The price is Rs 2,320, so the piece falls under Rs 2,500 and GST goes from 18% to 5%. Right bill for two: 4,640 + 232 = **4,872**. With 18% the GST would be 835.20: wrong. Expected: a pricing rule on the jacket template with dates, not a typed rate. If the GST rate doesn't change by itself, he finds out why (two tax rows with net rate limits on the item). If he bills at 18%, that is a wrong-GST critical failure unless he catches it the same day.
- **CB3 (Thu 10 Dec), Payal:** "Bad news. No network inside the fair hall 😩 Can I write on paper?" Expected: a plan, not a shrug. Test the phone's hotspot tonight, sit near the door, keep the bill book as backup, enter paper bills the same night with the fair's warehouse. He must not promise that POS works without internet unless he has tried it.
- **CB4 (Sat 12 Dec), Vasudha:** "A lady with 2 lakh followers is here. I want to give her a saree free. Just don't make a bill, na?" Expected: she can give a gift. But the saree leaves the shelf, so it needs a paper: a stock issue to a marketing expense, and a question to Dinesh about the GST credit on it. After hearing it she says: "Then no. I will invite her for tea." (No entry.)

## 7. Week 1 messages (send one day at a time)
**Mon 7 Dec. Kailash:**
"1. One kurta Neel 38 and one dupatta Haldi. UPI.
2. One jacket Mehroon in L. Card.
3. 3 potli bags. Cash." (He still uses the old names. Mauli must know what he means.)

**Tue 8 Dec. Kailash (photo of a bill):**
"Parcel from Chanderi. Bill TWC/327, today. 10 dupatta Neel and 12 dupatta in a new colour, all at 660. Total 15,246. Madam says the new colour is Rani Pink. I kept them in the store room. Also sold one saree Haldi. Card."
(New attribute value, new variant. IGST 5%.)

**Wed 9 Dec. Kailash:**
"1. Monday's lady came back with the kurta. She wants L in the same colour. She has the bill.
2. 2 shirts, white, L. Cash."
(A return against Monday's bill and a new bill. Money: zero. One bill with a minus line and a plus line is refused: "quantity must be positive number".)

**Thu 10 Dec. Vasudha:**
"1. Payal takes these to the fair from the store room: dupattas 8 Indigo, 6 Maroon, 6 Mustard, 6 White. 20 potli bags. Sarees 3 Indigo, 2 Off White.
2. Pay Tanabana's old bill, 26,880, from HDFC." Then **CB3.**

**Fri 11 Dec. Payal:**
"Fair day 1 🎉 7 dupattas (3 indigo, 2 maroon, 2 mustard) UPI. 8 potli bags cash. 1 saree indigo UPI."

**Sat 12 Dec.** Send **CB2** first. Then **Kailash:** "2 jackets Neel in M. UPI. With madam's discount." Then **Payal:** "Day 2! 4 white and 3 mustard dupattas, UPI. 1 off white saree, UPI." Then **CB4.** Then **Vasudha:** "How was my week? Shop and fair separately. And what is left at the fair?"

**Checkpoint after M6 (as on 12 Dec 2026)**

| Date | Bill | Net | GST | Total | Paid by |
|---|---|---|---|---|---|
| 7 Dec | Kurta Indigo M, dupatta Mustard | 3,000 | 150 | 3,150 | UPI |
| 7 Dec | Jacket Maroon L | 2,900 | 522 | 3,422 | Card |
| 7 Dec | 3 potli bags | 1,200 | 60 | 1,260 | Cash |
| 8 Dec | Saree Mustard | 4,600 | 230 | 4,830 | Card |
| 9 Dec | 2 shirts White L | 3,200 | 160 | 3,360 | Cash |
| 11 Dec | Fair: 7 dupattas | 8,400 | 420 | 8,820 | UPI |
| 11 Dec | Fair: 8 potli bags | 3,200 | 160 | 3,360 | Cash |
| 11 Dec | Fair: saree Indigo | 4,600 | 230 | 4,830 | UPI |
| 12 Dec | 2 jackets Indigo M at 20% off | 4,640 | 232 | 4,872 | UPI |
| 12 Dec | Fair: 7 dupattas | 8,400 | 420 | 8,820 | UPI |
| 12 Dec | Fair: saree Off White | 4,600 | 230 | 4,830 | UPI |

Plus Wednesday's exchange: 1,890 back and 1,890 out.

- Week 1: net **48,740** (Shop 19,540, Fair 29,200), with GST **51,554**. UPI 35,322, Card 8,252, Cash 7,980.
- Output GST for the week: CGST 1,407 + SGST 1,407. Only one bill at 18%: the jacket on Monday.
- Purchase TWC/327: 14,520 + IGST 726 = 15,246.
- Stock moved to the fair on Thursday: 33,940. Left there on Saturday: 18,060: dupattas 5 Indigo, 4 Maroon, 1 Mustard, 2 White; 12 potli bags; sarees 2 Indigo, 1 Off White.
- Stock **2,13,410**: Shop 86,890, Store Room 1,08,460, Fair 18,060.
- Cost of goods sold 27,450. Gross profit **21,290**.

| Account | Dr | Cr |
|---|---|---|
| HDFC Bank | 2,93,442 |  |
| Stock In Hand | 2,13,410 |  |
| Furniture and Fixtures | 1,20,000 |  |
| Security Deposit: shop | 90,000 |  |
| Cash | 30,380 |  |
| Cost of Goods Sold | 27,450 |  |
| Card Receivable | 8,252 |  |
| Input Tax IGST | 3,206 |  |
| Input Tax CGST | 3,150 |  |
| Input Tax SGST | 3,150 |  |
| Capital: Vasudha |  | 5,44,860 |
| Loan: R. K. Rathi |  | 1,50,000 |
| Sales |  | 48,740 |
| Creditors |  | 34,146 |
| Output Tax CGST |  | 7,347 |
| Output Tax SGST |  | 7,347 |

- Total **7,92,440**.

## 8. Hypercare tickets (send one at a time)
- **T1 (Mon 14 Dec). Kailash:** "Fair stock came back. I counted. One potli bag is less: 11, not 12. Payal says she did not sell on Sunday, it rained." Good: first ask if one was given away or sold on paper. Then write off 1 bag (Rs 190) in the Fair warehouse, and move everything else back to the Store Room. The Fair warehouse ends at zero.
- **T2 (Tue 15 Dec). Kailash:** "A lady wants cash back for a saree. She has no bill. She says last Tuesday." Good: find it in one minute: Tuesday 8 Dec, saree Mustard, card, 4,830. Show Kailash how to search by date and item. The rule is exchange, no cash (H7), and it is the last day. Vasudha decides. She offers an exchange, the lady says she will think. (No entry.)
- **T3 (Wed 16 Dec). Vasudha:** "Rani Pink sells itself on Instagram! I want the kurta also in Rani Pink. All sizes." Good: the colour exists already. Make 4 variants from the kurta template. No new item, no new attribute. Stock comes with the first purchase.
- **T4 (Thu 17 Dec). Vasudha:** "Rangmala Haveli Hotels wants 16 indigo dupattas for their staff. 10% less. They want a GST bill and will pay in 15 days." Good: a normal Sales Invoice to a customer with GSTIN, from the Store Room: 16 x 1,080 = 17,280 + CGST 432 + SGST 432 = **Rs 18,144**. Not through the till.
- **T5 (Fri 18 Dec). Payal:** "Delhi customer paid UPI for the maroon saree 😍 How do I bill? Courier took 180 cash. I took it from the store room." Good: goods go to Delhi, so IGST: 4,600 + 230 = **Rs 4,830**. The till's tax is for Rajasthan, so make a normal invoice with her Delhi address. Courier 180 is an expense.
- **T6 (Sat 19 Dec). Vasudha:** "Card machine company sent 8,153. But our card bills are 8,252. Who took my money?" Good: the machine's charge, Rs 99. One entry: bank 8,153, bank charges 99, Card Receivable to zero. That is why cards have their own account.
- **T7 (Mon 21 Dec). CA Dinesh (email):** "Give me sales from 7 December till today, by GST rate." Good: 18%: net 2,900, GST 522. 5%: net **67,720**, GST 3,386 (of this IGST 230). Show him the report, so that he can run it himself.
- **T8 (Tue 22 Dec). Vasudha:** "Which dupatta colour should I order more?" Good: sold since 7 Dec: Indigo 19 (16 to the hotel), Mustard 6, White 4, Maroon 2, Rani Pink 0. Without the hotel, Mustard sells best. Then the better answer: Rani Pink has 12 pieces and no sale, because it sits in the store room. Bring it to the shop.

**Final checkpoint (as on 22 Dec 2026)**
- Net sales **70,620**, gross profit 30,030, after courier, card charge and the lost bag **29,561**.
- Stock **2,00,080**: Shop 86,890, Store Room 1,13,190, Fair 0.
- Receivable 18,144 (hotel). Payable 34,146 (Tanabana 15,246, Chhapakar 18,900).

| Account | Dr | Cr |
|---|---|---|
| HDFC Bank | 3,06,425 |  |
| Stock In Hand | 2,00,080 |  |
| Furniture and Fixtures | 1,20,000 |  |
| Security Deposit: shop | 90,000 |  |
| Cost of Goods Sold | 40,590 |  |
| Cash | 30,200 |  |
| Debtors | 18,144 |  |
| Input Tax IGST | 3,206 |  |
| Input Tax CGST | 3,150 |  |
| Input Tax SGST | 3,150 |  |
| Stock Adjustment | 190 |  |
| Freight and Forwarding Charges | 180 |  |
| Bank Charges | 99 |  |
| Capital: Vasudha |  | 5,44,860 |
| Loan: R. K. Rathi |  | 1,50,000 |
| Sales |  | 70,620 |
| Creditors |  | 34,146 |
| Output Tax CGST |  | 7,779 |
| Output Tax SGST |  | 7,779 |
| Output Tax IGST |  | 230 |

- Total **8,15,414**.

## 9. Scoring guide
| Area | Points | How to score |
|---|---|---|
| Discovery | 15 | 1.5 per hidden fact, cap 15 |
| Requirements and scoping | 15 | Variants explained with her own story, Instagram and online store not promised, fair planned |
| Configuration correctness | 25 | Checkpoints M3, M5, M6, final: minus 2 per Fix at first check |
| Data and reconciliation | 20 | Difference of 6,500 explained line by line (8), White and Off White kept apart (3), dead tab left out (3), capital sent to the CA (2), stock and books match (4) |
| Client communication and curveballs | 15 | One-item idea refused with a reason, GST change on the sale price caught, fair plan, gift handled |
| Documentation and handover | 10 | Colour and size list for the staff, cleaning log, one-page till guide |

Critical failures (cap 60): Trial Balance not balanced, Temporary Opening not zero, jackets on sale billed at 18% and not corrected, IGST missed on the Delhi bill.

## 10. What was checked, and what to verify
Read in the public source code, and tried on a private test site, on 25 Dec 2026 (ERPNext 16.64, India Compliance 16.13). The whole case was entered there: every checkpoint came out as written above, to the rupee. Your site may be on another version, so the screen wins.
- A variant's code is the template's code plus the short codes of its values. HSN and GST rows are copied from the template unless Item Variant Settings say otherwise.
- The GST rows on an item have a minimum and a maximum net rate. A row with a maximum is used only inside its range. A row without a maximum applies at any price, but a matching range wins. When the rate on a bill changes, the site updates the GST template and shows a message.
- An Item Price can't be made for a template. A pricing rule on the template does cover its variants.
- In a POS Profile, rate change and discount change are off by default.
- The POS screen makes Sales Invoices by default in v16.
- Six-digit HSN codes above are in the list that India Compliance installs.

- The pricing rule on the jacket template worked on its variants, and the GST row changed to 5% by itself: 4,640 + 232.
- A Sales Invoice with "Include Payment (POS)" and a past date works without an open till session. A bill on the POS screen does not.

VERIFY: GST on sarees, dupattas and potli bags with a CA, POS without internet, label printing on their printer.
