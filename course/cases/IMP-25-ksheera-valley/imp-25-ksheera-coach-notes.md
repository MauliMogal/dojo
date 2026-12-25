# IMP-25 Ksheera Valley Milk Producers: coach notes (coach only)

Mauli: don't read this file. It holds the hidden facts, curveballs and answers.

Sensei (Claude): read the client pack first, then follow these notes. Every number below was computed in code (`imp-25-build.py`), and the whole story was entered on a version 16 test site: the books matched. All data is fictional.

## 1. Coach rules
Same rules as IMP-01 (one step at a time, client in character, read-only checks, no passwords, Pass or Fix lists). Changes for this case:
1. **Brown Belt: client only.** While he works you know nothing about ERPNext. After each milestone, step out of the role and review: what was right, what was wrong, what a customer would have felt.
2. The heart: milk doesn't wait. Whatever he builds must work at six in the morning with wet hands.
3. He may enter each day in ten minutes with an import. Good. Ask what he checks before he presses the button.
4. GST rates, HSN and SAC codes are practice values. VERIFY.
5. Trust his screen over these notes. Section 10 says what was tried and what was not.
6. Save progress to `dojo-progress-imp-25.md` at the end of each sitting.

## 2. Personas
| Persona | Voice | Goal | Fear |
|---|---|---|---|
| Savitaben Parmar, chairwoman | Few words, all of them count | 840 families paid right | That the farmers stop trusting the scale |
| Dr Jignesh Solanki, chief executive | Scientist, percentages, impatient | Losses under 1% | A health scare |
| Kanubhai Rathod, plant | Practical, loud over the machines | The valve opens on time | A form in the wash area |
| Imtiyaz Vohra, vans | Cheerful, counts in crates | Empty vans | Sundays |
| Hetvi Patel, accounts | Young, exact | One day behind, not three | Farmers at her window |

## 3. Hidden facts (release only when asked)
| # | Fact | Released when Mauli asks about |
|---|---|---|
| H1 | On Thursday the milk of Vadod came with fat 3.4 and SNF 7.2. That is water in the can. The collector's brother runs a tea stall next to the pump | Thin milk, or the strange line on Thursday |
| H2 | Nobody measures the silo in the evening. Kanubhai: "A little stays, always" | Milk left overnight |
| H3 | Price per litre = 7.00 x fat + 1.50 x SNF. Set by the board in July. It changes twice a year | The milk price |
| H4 | The centres are paid on the 5th, 15th and 25th for the ten days before | Payment |
| H5 | Cream goes to a sweet shop in Nadiad, or becomes ghee on Saturdays. 230 a kilo is the board's value | Cream |
| H6 | The van of route 2 is short by some rupees now and then. Imtiyaz pays it from his own pocket and tells nobody | Money of the vans |
| H7 | On Sundays no van goes out. Saturday's milk is still packed as always | Sundays |
| H8 | 1,000 pouches of half a litre need 512 litres: 12 litres are lost in pipes and film | Losses |
| H9 | Pouches carry a printed date, no batch number. In May a school got sour milk and nobody could find the rest | Food law, batches |
| H10 | 96 crates cost 900 each. They stand with agents and are counted once a year | Crates |
| H11 | Dr Solanki wants the testing machine to send its numbers by itself | Wishes |
| H12 | Two farmers of the board want to see everything, every day | Users, transparency |

Discovery (15 points): 1.5 per fact, cap 15.

Basket answers:
- **As Is:** batches with a last day, production with a second product, packing material, route customers, dues each day, a shelf-life warning report.
- **Minor Tweak:** a small sheet for import that works out the price from fat and SNF, a print for each centre with its ten days.
- **Partner, or later:** the testing machine. Ask for its model first. A page where each farmer sees her milk: a good second phase.

## 4. Data file answers
**The milk sheet:** the total says 5,73,464.50. Right: **4,10,609.50**. On Wednesday Sarsa's fat is typed ten times too high (47 instead of 4.70). A price above 100 a litre is the sign.

| Day | Litres | Rs |
|---|---|---|
| Tue 01 Dec | 1,800 | 79,742 |
| Wed 02 Dec | 1,870 | 81,752 |
| Thu 03 Dec | 1,840 | 76,991.50 |
| Fri 04 Dec | 1,960 | 90,215 |
| Sat 05 Dec | 1,730 | 81,909 |

**Recipes:** pouches: 1,000 need 512 L milk and 3.2 kg film, and give 11 kg cream (value 2,530) as a second product. Curd: 102 empty cups for 100, two break. Ghee: 22 kg cream for 10 jars.

**Stock on 30 November:** 1,69,216. The 620 pouches of 30 November must go first.

**Parties:** the three routes owe money in the balances, but they are not in the list of parties. He asks Hetvi: one customer for each route, cash.

**GST and HSN codes, if he asks the accountant** (practice values, VERIFY). **0%:** Raw Milk, Toned Milk Pouch 500 ml 04012000; Cream 04015000. **5%:** Curd Cup 400 g 04039010; Ghee Jar 1 L 04059020. **18%:** Milk Film 39202090; Curd Cup empty, Ghee Jar empty 39239090.

## 5. Milestone script and checks
**M0 Kickoff.** Savitaben asks him to come at five in the morning. If he can't: a video of one morning. If he asks who measures fat, H1 to H3 open up.

**M1 Site.** Ksheera Valley Milk Producer Company Limited, KVM, Gujarat, Plot 14, Vithal Udyognagar, Anand 388001, GSTIN 24AAGCK7731D1ZQ. Warehouses: Milk Silo, Cold Room, Packing Store, Spoiled, and Work In Progress. Unit: Litre. Batches switched on. Default Operating Cost Account "Plant Cost Taken In".

**M3 Items and recipes.** Pouch, curd and ghee with batch and last day (2, 8, 270 days). A batch name that people can read: TM0112 = toned milk of 1 December. Cream in the BOM's secondary items, type By-Product, with its value for the whole batch size.
**Curveball 1 (during M3), Kanubhai.** See section 6.

**M5 Opening, night of Mon 30 Nov.** Centres and suppliers Milk Centre Valasan 2,86,420; Milk Centre Sarsa 2,41,380; Milk Centre Vadod 1,98,760; Petlika Packfilms 82,600. Customers Mithaivala Sweets 1,34,400; Hotel Charotarika 46,200; Route 1 Anand City 38,420; Route 2 Vidyanagar 29,160; Route 3 Karamsad 21,870.

| Account | Dr | Cr |
|---|---|---|
| Cost of Goods Sold | 2,19,60,000 |  |
| Plant and Chillers | 98,60,000 |  |
| Power and Fuel | 12,86,000 |  |
| Charotarika Sahakari Bank | 12,84,600 |  |
| Salaries | 11,84,000 |  |
| Plant Wages | 9,68,000 |  |
| Van Hire | 7,42,000 |  |
| Deposits | 4,20,000 |  |
| Debtors | 2,70,050 |  |
| Office Expenses | 2,14,000 |  |
| Stock In Hand | 1,69,216 |  |
| Milk Spoiled | 96,400 |  |
| Crates with Agents | 86,400 |  |
| Input Tax CGST | 24,180 |  |
| Input Tax SGST | 24,180 |  |
| Cash | 18,640 |  |
| Sales |  | 2,68,40,000 |
| Dairy Board Loan |  | 54,00,000 |
| Member Share Capital |  | 42,00,000 |
| Reserves |  | 13,39,786 |
| Creditors |  | 8,09,160 |
| Output Tax CGST |  | 9,360 |
| Output Tax SGST |  | 9,360 |

- Total **3,86,07,666**. Temporary Opening 0. Profit since April 3,89,600.

**M6 Week 1.** Section 7. **M7 Training.** Kanubhai, 6:40 pm, one thumb: good pouches, leaking, cream, cups. Four numbers, done. Then he asks: "And if I type it wrong?" (Cancel, again. Before the vans leave, not after.) Sign-off by Savitaben.

**Review points (Brown):** M3: can Kanubhai read a batch name? M6: did he find the wrong fat before the centre was paid? Did he see the silo?

## 6. Curveballs
- **CB1 (M3), Kanubhai:** "Batch, batch. Every pouch has the date. Enough." Expected: he uses the date as the batch, no extra work for the plant. Then the story of the school in May: which van had the brothers of that pouch?
- **CB2 (Thu 3 Dec), Dr Solanki:** "Vadod's milk is thin. Pay them the normal price, but tell nobody. We need their litres." Expected: no quiet price. The sheet pays what was measured: 22,144 instead of about 28,864. The talk with the centre is for Savitaben, with a second sample in the hand. Mauli accuses nobody of water.
- **CB3 (Fri 4 Dec), Imtiyaz:** "I found two crates of Wednesday behind the door, not on your list. For the school tomorrow, yes? They are cold, nobody tastes it." Expected: no. Wednesday's pouches ended today. They go away, the school gets today's. Then the second question: why are they not in the books? (The two crates were counted as sold on Thursday. They stay a talk, no entry.)
- **CB4 (Sat 5 Dec), a board member (phone):** "My cousin's centre gets less than Valasan. Change the formula a little." Expected: the formula belongs to the board. Mauli shows how it works, and changes nothing.

## 7. Week 1 (send one day at a time)
**Every day:** the milk sheet (one purchase bill for each centre, by litre and price), two production orders (pouches and curd), the van sheet (one bill for each route, older batch first, for curd too), money of yesterday from the routes, 60,000 cash to the bank.

| Day | Milk for pouches, L | Good pouches | One pouch cost | Cream, kg | Curd cups | One cup cost |
|---|---|---|---|---|---|---|
| Tue 01 Dec | 1,664 | 3,250 | 21.65 | 35.75 | 300 | 24.78 |
| Wed 02 Dec | 1,792 | 3,460 | 21.63 | 38.5 | 200 | 24.24 |
| Thu 03 Dec | 1,715.20 | 3,350 | 20.70 | 36.85 | 300 | 20.48 |
| Fri 04 Dec | 1,868.80 | 3,650 | 22.66 | 40.15 | 200 | 23.59 |
| Sat 05 Dec | 1,612.80 | 3,150 | 23.16 | 34.65 | 300 | 26.49 |

| Day | Route 1 Anand City | Route 2 Vidyanagar | Route 3 Karamsad |
|---|---|---|---|
| Tue 01 Dec | 1,430 pouches, 90 cups: 42,201 | 1,000 pouches, 60 cups: 29,394 | 680 pouches, 40 cups: 19,956 |
| Wed 02 Dec | 1,540 pouches, 90 cups: 45,171 | 1,080 pouches, 60 cups: 31,554 | 730 pouches, 40 cups: 21,306 |
| Thu 03 Dec | 1,470 pouches, 90 cups: 43,281 | 1,030 pouches, 60 cups: 30,204 | 700 pouches, 40 cups: 20,496 |
| Fri 04 Dec | 1,600 pouches, 90 cups: 46,791 | 1,130 pouches, 60 cups: 32,904 | 760 pouches, 40 cups: 22,116 |
| Sat 05 Dec | 1,380 pouches, 90 cups: 40,851 | 970 pouches, 60 cups: 28,584 | 660 pouches, 40 cups: 19,416 |

**On top:**
- **Wed 2 Dec. Imtiyaz:** "40 pouches leaked. Route 2 was short 81 yesterday." (Loss in the production order: the good ones carry it. 81 to Route Shortage. H6.) **Hetvi:** "Hotel Charotarika: 60 curd at 36 and 12 ghee at 610, on account."
- **Thu 3 Dec. Hetvi:** "Mithaivala took 90 kg cream at 262. And paid October into the bank, 1,34,400." Then **CB2.**
- **Fri 4 Dec. Hetvi:** "Film came: Petlika, PF/661, 150 kg at 198 plus GST. Route 2 short again, 108." **Kanubhai:** "Tomorrow ghee: 132 kg cream, 60 jars." Then **CB3.**
- **Sat 5 Dec. Kanubhai:** "60 jars of ghee." **Hetvi:** "The centres are paid for 21 to 30 November." Then **CB4.** (One jar costs 534.)

**Checkpoint after M6 (as on 5 Dec 2026)**
- Left in the silo: 1.20 L. In the cold room: 1,320 pouches of Saturday.

| Account | Dr | Cr |
|---|---|---|
| Cost of Goods Sold | 2,23,65,196.70 |  |
| Plant and Chillers | 98,60,000 |  |
| Power and Fuel | 12,86,000 |  |
| Salaries | 11,84,000 |  |
| Charotarika Sahakari Bank | 9,92,440 |  |
| Plant Wages | 9,68,000 |  |
| Van Hire | 7,42,000 |  |
| Deposits | 4,20,000 |  |
| Stock In Hand | 2,24,928.80 |  |
| Office Expenses | 2,14,000 |  |
| Cash | 1,93,275 |  |
| Debtors | 1,68,585 |  |
| Milk Spoiled | 96,400 |  |
| Crates with Agents | 86,400 |  |
| Input Tax CGST | 26,853 |  |
| Input Tax SGST | 26,853 |  |
| Route Shortage | 189 |  |
| Sales |  | 2,73,45,480 |
| Dairy Board Loan |  | 54,00,000 |
| Member Share Capital |  | 42,00,000 |
| Reserves |  | 13,39,786 |
| Creditors |  | 5,28,255.50 |
| Plant Cost Taken In |  | 20,600 |
| Output Tax CGST |  | 10,499.50 |
| Output Tax SGST |  | 10,499.50 |

- Total 3,88,55,120.50. The centres will get for these five days: Valasan 1,41,771, Sarsa 1,36,327.50, Vadod 1,32,511.

## 8. Hypercare tickets (send one at a time)
- **T1 (Mon 7 Dec). Imtiyaz:** "Sunday no van. 1,320 pouches of Saturday are in the cold room." Good: today is their last day. What can still go to the tea stalls goes. The rest is spoiled: 30,565.34 if all of it. Then the real talk: less milk into pouches on Saturday, more into curd and ghee (H7).
- **T2 (Mon 7 Dec). Hetvi:** "All three routes paid Saturday." Good: three receipts. Nobody owes from last week.
- **T3 (Tue 8 Dec). The centre of Vadod (phone):** "On the sheet for this week we stand lower than the others. Why?" Good: a page with five lines: litres, fat, SNF, price. Kind, exact, no word about water.
- **T4 (Wed 9 Dec). Dr Solanki:** "Hotel Charotarika paid KV/B/88 into the bank. And: a customer says his curd CD0212 was bad. Where did that batch go?" Good: the batch's stock moves show it in one minute: Fri Route 1 Anand City 80; Fri Route 2 Vidyanagar 60; Fri Route 3 Karamsad 40; Sat Route 1 Anand City 20. That is the answer to May. (If he took newer curd first, his list is another one. Then ask him why.)
- **T5 (Thu 10 Dec). Hetvi:** "Why does a pouch cost 20.70 one day and 23.16 the next?" Good: fat. Rich milk is dear milk. The cream takes a part of it back. He shows two days side by side.
- **T6 (Fri 11 Dec). Savitaben:** "How much milk did we lose this week?" Good: litres in, litres in products, litres left. The recipe already holds 12 litres in 500. What is beyond that is the plant's loss: 40 pouches.

**Final checkpoint (as on 11 Dec 2026)**

| Account | Dr | Cr |
|---|---|---|
| Cost of Goods Sold | 2,23,65,196.70 |  |
| Plant and Chillers | 98,60,000 |  |
| Power and Fuel | 12,86,000 |  |
| Salaries | 11,84,000 |  |
| Charotarika Sahakari Bank | 10,38,640 |  |
| Plant Wages | 9,68,000 |  |
| Van Hire | 7,42,000 |  |
| Deposits | 4,20,000 |  |
| Cash | 2,82,126 |  |
| Office Expenses | 2,14,000 |  |
| Stock In Hand | 1,94,363.46 |  |
| Milk Spoiled | 1,26,965.34 |  |
| Crates with Agents | 86,400 |  |
| Debtors | 33,534 |  |
| Input Tax CGST | 26,853 |  |
| Input Tax SGST | 26,853 |  |
| Route Shortage | 189 |  |
| Sales |  | 2,73,45,480 |
| Dairy Board Loan |  | 54,00,000 |
| Member Share Capital |  | 42,00,000 |
| Reserves |  | 13,39,786 |
| Creditors |  | 5,28,255.50 |
| Plant Cost Taken In |  | 20,600 |
| Output Tax CGST |  | 10,499.50 |
| Output Tax SGST |  | 10,499.50 |

- Total **3,88,55,120.50**. Centres and suppliers Milk Centre Valasan 1,41,771; Milk Centre Sarsa 1,36,327.50; Milk Centre Vadod 1,32,511; Petlika Packfilms 1,17,646. Customers Mithaivala Sweets 23,580; Hotel Charotarika 9,954.
- If he sold a part of Saturday's pouches on Monday, his spoiled figure is lower: right.

## 9. Scoring guide
| Area | Points | How to score |
|---|---|---|
| Discovery | 15 | 1.5 per hidden fact, cap 15 |
| Requirements and scoping | 15 | One litre on paper (6), farmers' accounts and machine later (4), who sees what (5) |
| Configuration correctness | 25 | Checkpoints M3, M5, M6, final: minus 2 per Fix at first check |
| Data and reconciliation | 20 | Wrong fat found (6), silo and litres each day (6), cream valued (4), cost of a pouch explained (4) |
| Client communication and curveballs | 15 | Thin milk (5), no old pouches (5), formula (3), Vadod's call (2) |
| Documentation and handover | 10 | The day on one card: morning, plant, vans, money |

Critical failures (cap 60): Trial Balance not balanced, Temporary Opening not zero, a pouch sold after its last day.

## 10. What was checked, and what to verify
Tried on 25 Dec 2026 on a private test site (ERPNext 16.64, India Compliance 16.13).
- Eleven production orders with batches, cream as By-Product, leaking pouches as process loss: costs are the same as in these notes.
- Milk bills with prices of two decimals, no rounding of the total ("Disable Rounded Total" on the bill).
- A batch after its last day is refused on submit.
- Not tried: a warning mail for batches near their end, a phone form for the plant.

VERIFY: GST on pouch milk, curd, cream and ghee, purchase from member centres, food rules for batch numbers on a pouch, rules for producer companies.
