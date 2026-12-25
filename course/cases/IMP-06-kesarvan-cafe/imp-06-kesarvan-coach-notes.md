# IMP-06 Kesarvan Cafe and Bakery: coach notes (coach only)

Mauli: don't read this file. It holds the hidden facts, curveballs and answers.

Sensei (Claude): read the client pack first, then follow these notes. Every number below was computed in code (`imp-06-build.py`). All data is fictional.

## 1. Coach rules
Same rules as IMP-01. Changes for this case:
1. Stretch case at White Belt: coach, don't show, except for the first BOM.
2. Before each selling day ask: "How much cash should be in the drawer tonight?" He works it out before he looks.
3. Save progress to `dojo-progress-imp-06.md`.

## 2. Personas
| Persona | Voice | Goal | Fear |
|---|---|---|---|
| Anitha Paulose, owner | Ex-banker, quick with numbers, tired, dry humour | Know her margin | That the banana bread loses money |
| Joseph Lopez, cashier | Fast, funny, talks while billing | Short line | Being called a thief |
| Fathima Beevi, baker | Few words, proud | Be left alone at 5 am | Typing with dough on her hands |
| CA Suresh Menon | Careful, short emails | No claim of tax that isn't allowed | A GST notice |

## 3. Hidden facts (release only when asked)
| # | Fact | Released when Mauli asks about |
|---|---|---|
| H1 | GSTIN 32CMZPK4417D1ZZ. Address: 12 Princess Street, Fort Kochi, Kochi 682001, Kerala. Restaurant rate: 5% on everything sold in the cafe and takeaway, no credit for tax paid on supplies | GST, CA |
| H2 | Menu prices already have GST inside. It is in the small print of the card | Prices with or without tax |
| H3 | Iced coffee is now Rs 105. The printed 95 is old | Price changes |
| H4 | Tea and coffee are made fresh. She doesn't want to count milk and coffee powder now | What to track, stock |
| H5 | Bananas and eggs come from the market, cash, no bill | Buying |
| H6 | The drawer starts with Rs 2,000 every morning | Cash, float |
| H7 | Payments: cash, UPI (straight to Federal Bank), card (the machine pays into the bank after a day or two) | Payment modes |
| H8 | The internet drops for a few minutes most Sundays | Bad days |
| H9 | Waiters shout orders into the kitchen. Two or three wrong plates a day | How the kitchen gets orders |
| H10 | Joseph gives his friends "a little discount" | Discounts, who may change a price |
| H11 | Money so far on 3 Dec: Federal Bank Rs 2,40,000, cash Rs 6,000, shop deposit Rs 1,50,000, kitchen equipment Rs 3,10,000. All of it is Anitha's own money. The kitchen shelves are empty before the first delivery, and she owes nobody | Opening balances |
| H12 | A food delivery company called her. She wants to start in January | Wishes, online orders |

Discovery (15 points): 1.5 per fact, cap 15.

Basket answers:
- **As Is:** POS with three payment modes, prices with tax inside, day opening and closing, item stock, BOM and baking entry, cost per item, blocked discounts, item-wise sales.
- **Minor Tweak:** a receipt print format with the logo and "GST included", a daily sales email.
- **Check the Marketplace or a partner:** table-wise kitchen order tickets (Curveball 1). Working without internet.
- **Later, with the CA first:** delivery apps. Who pays the GST on those orders is a special rule. VERIFY.

## 4. Data file answers
**Menu (10 items).** Price inside GST at 5%, so net = price / 1.05.

| Item | Card price | Net | Tracked in stock? |
|---|---|---|---|
| Filter Coffee | 42 | 40 | No |
| Chaya (Tea) | 21 | 20 | No |
| Lime Soda | 63 | 60 | No |
| Iced Coffee | 105 (95 is struck out) | 100 | No |
| Veg Sandwich | 126 | 120 | No |
| Chicken Cutlet (2 pc) | 84 | 80 | No |
| Egg Omelette Toast | 105 | 100 | No |
| Banana Bread Slice | 84 | 80 | Yes |
| Chocolate Cake 500 g | 525 | 500 | Yes |
| Coconut Cookies 200 g | 168 | 160 | Yes |

SAC 996331 for restaurant service, practice value, VERIFY. "Banana Bread" on the card means one slice (Anitha confirms if asked).

**Supplier bill VP/3307, Vembanora Provisions, GSTIN 32AAPFV6120L1ZX:** taxable 10,200, CGST 255, SGST 255, total **10,710**. The tax can't be claimed, so it is part of the cost: flour (maida) costs 42 a kg, not 40. Butter 525 a kg.
How: India Compliance has a tick box on the item and in the bill, "Is Ineligible for Input Tax Credit". The tax then goes into the item's value. If his version works another way, the result must be the same: stock in hand 10,710, no input tax left as an asset.

**Market, cash, 4 Dec:** bananas 12 kg x 50 = 600, eggs 100 x 6 = 600. Total 1,200.

**Recipes (BOM)**

| Recipe | Makes | Batch cost | Cost each | Net price | Left after ingredients |
|---|---|---|---|---|---|
| Banana bread | 20 slices | 385 | 19.25 | 80 | 60.75 |
| Chocolate cake | 4 cakes | 510 | 127.50 | 500 | 372.50 |
| Coconut cookies | 15 packs | 693 | 46.20 | 160 | 113.80 |

- Trap: units. 500 gm is 0.5 Kg. "Butter 400" is grams.
- Trap: 2 loaves is 20 slices. The stock unit is the slice.
- Trap: "Amma's recipe had only 300 gm, don't use that."
- Salt, soda and cinnamon: leave out. Fathima is right.
- So the banana bread makes money. Rent, gas and wages are the real question. A good implementer says that to Anitha.

## 5. Milestone script and checks
**M0 Kickoff.** Monday, the cafe is closed. Still noisy: the mixer runs, Joseph mops, and a supplier interrupts twice.
**M1 to M4.** Company Kesarvan Cafe and Bakery, abbreviation KCB, Kerala (state code 32). One warehouse, Store. GST 5% in the price: tick "Is this Tax included in Basic Rate?" on both tax rows of the POS tax template. POS Profile: update stock on, discount change off, rate change off, 3 payment modes. (A new site has Cash, Cheque, Credit Card, Wire Transfer and Bank Draft. He makes UPI and Card, and gives each one an account.) Joseph: a login with only what a cashier needs.
**The till shows the kitchen.** Maida, eggs and butter stand between the teas on the POS screen, at Rs 0. A tap on them adds nothing, but Joseph loses time. Good: ingredients in their own item group, and only the selling groups in the POS Profile under Item Groups. Tried on the real till: tea, Checkout, Cash, Complete Order, Yes.
**Checkpoint after M3:** 10 sale items, 9 ingredient items, 3 BOMs with the right quantities, units and output. The BOM cost is still 0, and the site says "Valuation Rate not found": a BOM takes the value of the stock, and there is none yet. That is fine. HSN for the ingredients: the site's list often has only the 8-digit code (flour 11010000, butter 04051000, cocoa 18050000). Tip: type the first 4 digits and pick.
**M5 Opening on Thu 3 Dec:** bank 2,40,000; cash 6,000; deposit 1,50,000; equipment 3,10,000; Anitha's capital 7,06,000. Temporary Opening 0.
**Fri 4 Dec:** supplies in (10,710 on credit), market 1,200 cash, one batch of each recipe (Stock Entry, Manufacture, from the BOM).
**Checkpoint after M5:** 20 slices, 4 cakes, 15 packs in stock at the costs above. After "Update Cost" the three BOMs show 385, 510 and 693.

**M7 Training.** Joseph: opens the day with 2,000, bills, closes. Mistakes: takes UPI but presses Cash; wants to delete a bill; closes without counting. Fathima: records a bake with one tap from a saved recipe, and says how many came out good.

## 6. Curveballs
- **CB1 (M4): kitchen tickets.** Anitha: "When Joseph types table 4, a slip must print in the kitchen. My friend's restaurant has this." Expected: not a standard ERPNext feature. Look for a restaurant app on the Frappe Cloud Marketplace, try it on a test site, or a partner. No promise, a date to come back. Today's fix: a two-copy order pad, Rs 40 a pad.
- **CB2 (Sat 5 and Sun 6 Dec, night): the drawer.** If he already worked out the right number, let it match on Saturday (2,483). On **Sunday** Joseph: "Drawer has 2,496. I swear I did nothing." It should be 2,546. **Rs 50 short.** Expected: check one UPI bill typed as cash, change given wrong, a tea not billed. If not found, book Rs 50 to a "Cash Over and Short" expense, in the open, and note it. No blame. One day is a mistake, a pattern is a problem.
- **CB3 (Sun 6 Dec, 5:30 am): burnt.** Fathima: "Oven too hot. 15 cookies packs, all in pouches already, 3 burnt." Expected: record the bake with 12 good packs. The same 693 of ingredients now sits on 12 packs, so each costs **57.75**. Don't hide it.
- **CB4 (Sun 6 Dec, noon): no internet.** Joseph: "It's down! 15 people!" Expected: calm. Use the pad, write the payment mode, type the bills in when it is back. He should have planned this in M4 because of H8. Phone hotspot is a good second plan. VERIFY what the POS screen can do without internet.

## 7. Selling days (send one day at a time)
**Fri 4 Dec. Anitha:** "Vembanora's goods came, all fine. The bill is with you. From the market I bought 12 kg bananas at 50 and 100 eggs at 6. Rs 1,200, cash, no bill. Fathima has baked one batch of each."
Expected: a Purchase Invoice for Vembanora with stock, a second one for the market (an unregistered supplier such as "Local Market", paid in cash), and three Manufacture entries.

**Sat 5 Dec. Joseph:**
"1. Table 2, UPI: 2 filter coffee, 2 banana bread.
2. Takeaway, cash: 2 cookies.
3. Table 5, card: 2 iced coffee, 1 veg sandwich, 1 choco cake.
4. Table 1, cash: 3 chaya, 1 cutlet.
5. Table 7, UPI: 2 lime soda, 2 omelette toast, 1 banana bread.
6. Takeaway, UPI: 3 cookies, 4 banana bread."

**Sun 6 Dec.** Fathima first: "Baked: banana bread 1 batch. Cookies 1 batch" (**CB3**). Then **Joseph:**
"1. Table 3, UPI: 4 filter coffee, 2 veg sandwich, 3 banana bread.
2. Takeaway, card: 2 choco cake.
3. Table 6, cash: 1 iced coffee, 1 lime soda, 2 cutlet.
4. Table 2, cash: 2 chaya, 2 banana bread.
5. Takeaway, UPI: 6 cookies.
6. Table 8, UPI: 3 omelette toast, 3 filter coffee, 1 cookies."
Then **CB4** at noon and **CB2** at night.

**Tue 8 Dec. Joseph:**
"1. Table 1, UPI: 2 filter coffee, 1 cutlet.
2. Takeaway, cash: 5 banana bread.
3. Table 4, card: 2 veg sandwich, 2 iced coffee, 1 lime soda.
4. Table 5, cash: 4 chaya, 1 banana bread.
5. Takeaway, UPI: 5 cookies, 1 filter coffee.
Drawer has 2,588. Perfect!"
**Anitha:** "I paid Vembanora in full by bank transfer. Now tell me: what did we sell, and what did we make?"

**Day totals**

| Day | Bills | Sales with GST | UPI | Card | Cash | Drawer should have |
|---|---|---|---|---|---|---|
| Sat 5 Dec | 6 | 2,856 | 1,512 | 861 | 483 | 2,483 |
| Sun 6 Dec | 6 | 3,885 | 2,289 | 1,050 | 546 | 2,546 |
| Tue 8 Dec | 5 | 2,163 | 1,050 | 525 | 588 | 2,588 |

**Checkpoint after M6 (as on Tue 8 Dec)**
- 17 bills, **8,904** with GST: net **8,480** + GST **424** (CGST 212, SGST 212).
- Cost of the bakery items sold: **1,537.50** (first in, first out). Left after bakery cost and the short cash: **6,892.50**. This is not profit yet: milk, coffee, kitchen supplies, rent and wages are not in the books. Give a point if Mauli says so.
- Federal Bank 2,34,141. Cash 6,367. Card machine, not yet in the bank 2,436. Vembanora 0.
- Stock 10,372.50: 22 slices, 1 cake, 10 packs, and ingredients (butter 7.2 kg, maida 19.5 kg, sugar 11.5 kg, eggs 78, bananas 9.2 kg, cocoa 1.8 kg, coconut 4 kg, pouches 70, boxes 46).
- Trial Balance: debits = credits = **7,14,904**.

| Account | Dr | Cr |
|---|---|---|
| Federal Bank | 2,34,141 | |
| Cash | 6,367 | |
| Card Machine Receivable | 2,436 | |
| Stock In Hand | 10,372.50 | |
| Security Deposit | 1,50,000 | |
| Kitchen Equipment | 3,10,000 | |
| Cost of Goods Sold | 1,537.50 | |
| Cash Over and Short | 50 | |
| Sales | | 8,480 |
| Output Tax CGST, SGST | | 212 + 212 |
| Capital, Anitha | | 7,06,000 |

If the site uses Moving Average instead of FIFO, the cost of cookies differs a little. Ask him why. And if he enters Sunday's bake after Sunday's bills, cost of goods sold shows 1,590 for a while: the site corrects it to 1,537.50 in a job that runs every hour.

## 8. Hypercare tickets (send one at a time)
- **T1 (Wed 9 Dec). Fathima:** "Your computer says 7.2 kg butter. My fridge has 6.9." Good: weigh again, ask about the staff's breakfast. Then a Stock Reconciliation to 6.9: Rs **157.50**. Count butter and cocoa weekly, not everything.
- **T2 (Thu 10 Dec). Joseph:** "A company man wants the bill in his company name with GST number. Palmora Events, 32AAICP8834J1Z3. 2 filter coffee and 2 veg sandwich, UPI, Rs 336." Good: a customer with that GSTIN, same 5%, same price. The bill shows both GSTINs. It takes one minute, so teach Joseph to ask before billing.
- **T3 (Fri 11 Dec). Anitha:** "Joseph gave 20% off to three friends." Good: discount change is off in the POS Profile (check: if not, fix). If she wants a friends' discount, make it a rule with a limit, that everyone can see.
- **T4 (Sat 12 Dec). Anitha:** "What sold best in the first three days?" Answer for the three days: by count, banana bread 18, cookies 17, filter coffee 12. By money, cookies 2,856, chocolate cake 1,575, banana bread 1,512. Show her the report. "Best" depends on the question.
- **T5 (Tue 15 Dec). Anitha:** "From tomorrow filter coffee is 52.50." Good: a new price with a start date, so old bills don't change. Suggest a price that needs no coins. Remind her about the menu card.
- **T6 (Wed 16 Dec). CA Suresh:** "Please confirm: is any input tax claimed?" Answer: none. The Rs 510 on the first bill is inside the ingredient cost.

**Final checkpoint:** butter 6.9 kg, stock adjustment 157.50, Palmora invoice with both GSTINs, coffee price with a start date, discounts off, no input tax balance.

## 9. Scoring guide
| Area | Points | How to score |
|---|---|---|
| Discovery | 15 | 1.5 per hidden fact, cap 15 |
| Requirements and scoping | 15 | Kitchen tickets not promised, internet plan, drinks not tracked on purpose |
| Configuration correctness | 25 | Checkpoints: minus 2 per Fix at first check |
| Data and reconciliation | 20 | Units in recipes, tax in cost, three days of cash explained |
| Client communication and curveballs | 15 | Joseph not blamed, the "not profit yet" talk |
| Documentation and handover | 10 | One-page open and close steps for the counter |

## 10. What was checked, and what to verify
Read in the public source code, and tried on a private test site, on 25 Dec 2026 (ERPNext 16.64, India Compliance 16.13). The whole case was entered there: every checkpoint came out as written above, to the rupee. Your site may be on another version, so the screen wins.
- The POS screen in v16 makes Sales Invoices by default. POS Settings can switch it to POS Invoice.
- The POS closing form only picks up bills made on the POS screen. That is why the story days use a cash note.
- In a POS Profile, rate change and discount change are off by default, and update stock is on.
- India Compliance has an "ineligible for ITC" tick on items and bill rows, and moves that tax into the item's value.
- The BOM form has process loss fields. For Sunday's burnt packs, the simple way is to record 12 finished packs.

Critical failures (cap 60): GST charged on top of the card price, tax on supplies claimed back, Trial Balance not balanced.

- The POS screen refuses a bill of today in a till session of another day ("outdated"), and a past date in a session of today. That is why the story days are normal Sales Invoices.

VERIFY: SAC 996331 and the 5% without credit with a CA, GST rates on the supplier bill, delivery app GST, how the difference at POS closing reaches the books on your site, POS without internet.
