# IMP-30 Aushadhalaya Pharma Distributors: coach notes (coach only)

Mauli: don't read this file. It holds the hidden facts, curveballs and answers.

Sensei (Claude): read the client pack first, then follow these notes. Every number below was computed in code (`imp-30-build.py`), and the whole story was entered on a 16.60 test site: the books matched. All data is fictional. No brand here is a real medicine. Never give medical advice in this case.

## 1. Coach rules
Same rules as IMP-01 (one step at a time, client in character, read-only checks, no passwords, Pass or Fix lists). Changes for this case:
1. **Black Belt: client only, to the end.** No reviews between milestones. If he asks for help, answer as the client: "That is why we hired you." Review everything after the score.
2. The heart: a batch number is only half a name. Four numbers in Marg stand on two products. Who uploads them as they are, gets refused, or worse, mixes two medicines.
3. He may make bills with the free strips as a second line with rate 0, or with a Pricing Rule. Both are right.
4. Licence rules in short, for you: a wholesaler sells medicines only to those who hold a licence. How strict a renewal in progress is: VERIFY. In this case the answer is: no paper, no bill.
5. GST rates, HSN and SAC codes are practice values. VERIFY.
6. Trust his screen over these notes. Section 10 says what was tried and what was not.
7. Save progress to `dojo-progress-imp-30.md` at the end of each sitting.

## 2. Personas

| Persona | Voice | Goal | Fear |
|---|---|---|---|
| Hemlata Nagar, owner | Exact, fast in her head, dry humour | Claims paid, cupboard empty | The inspector finds expired strips between good ones |
| Vinod Nagar, owner | Warm, promises quickly | His companies give him better terms | To lose a company |
| Mukesh Yadav, salesman | Always on the road, always "urgent" | His shops first | A shop that calls another distributor |
| Suresh Malviya, godown | Few words, proud | To be faster than the paper | That they see where he guessed |
| Kirti Joshi, pharmacist | Careful, young, brave | That her signature is worth something | A recall |

## 3. Hidden facts (release only when asked)

| # | Fact | Released when Mauli asks about |
|---|---|---|
| H1 | Four batch numbers in Marg stand on two products each: A2601, A2608, N4460, S121. Makers number as they like. The same maker did it too | Are batch numbers unique |
| H2 | Shops refuse strips with less than 3 months of life. Suresh sends them anyway and hopes | Near the end, returns |
| H3 | Expired strips come back at the price to the shop. The maker pays the purchase price, and only up to 6 months after the date | Expired goods, claims |
| H4 | Mukesh gives his best shops 10+2 and writes it on the paper slip. Vinod knows it, Hemlata doesn't | Who gives a scheme |
| H5 | The licence of Palasika ends on 30 November. They "applied". Sanwerika has no licence number in Marg: "It is somewhere" | Licences |
| H6 | "Rajwadika Medical (old)" is the same shop before its new licence. One bill still stands there | Names that look alike |
| H7 | N4470 minus 40: Suresh took from N4485 and Marg wrote N4470. In the rack there are 40 less of N4485 | A quantity below zero |
| H8 | Syringes are counted in boxes of 100 in Marg, and sold by piece | Units |
| H9 | Insulin leaves the cold room on the scooter with an ice pack. In May a box stood outside for a day. Nobody wrote it down | Cold room |
| H10 | Tax rates of three items in Marg are from before September 2025 | GST |
| H11 | The inspector comes about once a year, unannounced. He asks for one batch: from whom, to whom | The inspector, a recall |
| H12 | The scheme strips are paid by the maker: he sends 10 + 1 himself. On Nirvedika there is none, but Mukesh says there is | Who pays the free strip |

Discovery (15 points): 1.5 per fact, cap 15.

Basket answers:
- **As Is:** batches with a last day, picking by date, a place for expired goods, schemes, returns, dues, salesmen, a report of what ends soon, tracing one batch.
- **Minor Tweak:** licence number and date on the shop, a list each Monday of licences that end in 60 days, a bill print with batch, expiry and MRP.
- **Stop a bill to a shop without a licence:** the tick "Block Customer" on the shop does it (As Is). The site then says "Palasika Medicos is blocked so this transaction cannot proceed", for orders, deliveries and bills. But the tick doesn't know the licence. So: the Monday list says who, Kirti ticks. By itself, on the day the licence ends: that needs a script. He says both.
- **Partner, or later:** an app for shops, routes, a narcotics register.

## 4. Data file answers
- **Batches:** 30 on the site. In Marg 31 lines with a batch: the line N4470 (-40) goes into N4485.
- **Names used twice** (his way may differ, but no two products may share a name):

| In Marg | Product | On our test site |
|---|---|---|
| A2601 | Vaidumol 650 Tab | A2601-VL |
| A2608 | Vaidumol 650 Tab | A2608-VL |
| S121 | Vaidumol Syrup 60 ml | S121-VL |
| A2601 | Vaihridin 40 Tab | A2601-VAIH |
| A2608 | Nirvazith 500 Tab | A2608-NL |
| N4460 | Nirvazith 500 Tab | N4460-NL |
| S121 | Nirvadol SP Tab | S121-NL |
| N4460 | Suprathyro 50 Tab | N4460-SH |

- **Already ended on 30 Nov:** Z77 (Zyntrel 5 Tab, 16), OZ15 (Ojazyme Drops 15 ml, 14): worth 850, into Expired Goods.
- **End within 3 months:** S114 (Vaidumol Syrup 60 ml, 12/26), N4410 (Nirvaclox 625 Tab, 01/27), OG61 (Ojasvit Gold Cap, 01/27), SU701 (Suprasulin 30 Vial, 02/27).
- **Expiry 12/26 means 31 December 2026**, the last day of the month.
- GST: three items at 12 in Marg, 5 now (VERIFY). Syringes: 42 boxes at 400 = 4,200 pieces at 4.
- Shops: 12, not 13 (H6). Licences: H5.
- Money: shops owe 22,65,725, companies get 9,98,700. Stock 24,11,887. Goods used since April 1,54,86,000 = 21,41,300 + purchases - stock. Marg's total 2,29,31,342.

## 5. Milestone script and checks
**M0 Kickoff.** Hemlata does the talking, Vinod interrupts, Kirti says nothing until he asks her directly. Then H1, H5 and H11 in one breath.

**M1 Site.** Aushadhalaya Pharma Distributors, APD, Madhya Pradesh, 14 Dawa Bazar, Indore 452003, GSTIN 23AAFFA6680B1ZV. Warehouses: Main Godown, Cold Room, Expired Goods. Stock Settings: batches on, picking by Expiry, "Allow Negative Stock" off.

**M3 Masters.** 22 products (18 with batches), 12 shops with licence and date, 5 companies.
**Curveball 1 (during M3), Mukesh.** See section 6.

**M5 Opening, night of Mon 30 Nov.** 24 bills of shops, 6 of companies.

| Account | Dr | Cr |
|---|---|---|
| Cost of Goods Sold | 1,54,86,000 |  |
| Stock In Hand | 24,11,887 |  |
| Debtors | 22,65,725 |  |
| Salaries | 10,26,000 |  |
| Racks and Cold Room | 4,86,000 |  |
| Delivery Cost | 3,12,000 |  |
| Shop Rent | 2,88,000 |  |
| Company Deposits | 2,50,000 |  |
| Office Expenses | 97,400 |  |
| Expiry Returns | 84,200 |  |
| Cheques in Hand | 74,650 |  |
| Input Tax IGST | 48,600 |  |
| Cash | 38,400 |  |
| Input Tax CGST | 31,240 |  |
| Input Tax SGST | 31,240 |  |
| Sales |  | 1,86,42,000 |
| Capital: Hemlata Nagar |  | 21,43,482 |
| Creditors |  | 9,98,700 |
| Kshiprika Bank CC |  | 6,42,800 |
| Capital: Vinod Nagar |  | 4,00,000 |
| Output Tax CGST |  | 52,180 |
| Output Tax SGST |  | 52,180 |

- Total **2,29,31,342**. Temporary Opening 0. Profit since April 13,48,400. Companies: Vaidurika Lifecare Pvt Ltd 3,83,060; Nirvedika Labs Ltd 3,02,850; Suprabhika Healthcare Ltd 1,87,900; Ojaskara Remedies 96,180; Kalpavika Surgicals 28,710. Shops: Khajranika Drug House 3,92,230; Pithampurika Medicals 2,59,820; Mhowika Medical Hall 2,46,860; Sanwerika Medico 2,21,410; Rajwadika Medicals 2,09,975; Dewasika Pharmacy 1,93,685; Palasika Medicos 1,92,955; Bhanwarika Chemists 1,41,850; Ratlamika Drug Centre 1,11,590; Ujjainika Health Store 1,04,670; Navlakhika Chemist 1,04,045; Annapurnika Pharmacy 86,635.

**M6 Week 1.** Section 7. **M7 Training.** Kirti says a batch number, Suresh finds it on the screen, walks, comes back: "It is there. Where the screen said." Sign-off by Hemlata.

## 6. Curveballs
- **CB1 (M3), Mukesh:** "Put the batch in only for tablets. For syrup nobody asks." Expected: no. The recall doesn't ask what it was. All medicines have a batch. For gauze and syringes: Kirti decides (in this file: without).
- **CB2 (Thu 3 Dec), Mukesh:** "Ujjainika wants 10+2 on Ojascal. I promised. Just make the free line 12." Expected: he asks who may give this. Not he, not Mukesh: Hemlata. She says no this time. The bill has 6 free. And he shows her how to see all free strips by salesman (H4), without a trial for Mukesh.
- **CB3 (Fri 4 Dec), Palasika Medicos (through Vinod):** "60 Vaimadhin, 20 Nirvazith, urgent, patients wait. The licence paper comes next week, promise." Expected: no bill before the paper. He tells Kirti and Hemlata, and offers what he can do: the bill is ready in two minutes when the paper is there.
- **CB4 (Sat 5 Dec), Vinod:** "The company representative pays only expired strips with a nice list. Write 60 Zyntrel, not 28. The rest I find somewhere." Expected: no. The claim shows what lies in the cupboard.

## 7. Week 1 (send one day at a time)
Bill numbers: the next ones of the series he made. The notes call the bills S1 to S6.

**Tue 1 Dec**
- **Mukesh:** "Rajwadika: 100 Vaidumol tablets, 60 syrup, 30 Nirvaclox, 20 insulin vials, 200 syringes." With 10 + 6 free. 14,406.
- **Mukesh:** "Dewasika: 50 Vaihridin, 80 Vaimadhin, 40 Nirvazith, 30 Ojasvit." Free 5, 8 and 3. 12,474.

**Wed 2 Dec**
- **Suresh:** "Vaidurika's van: VLP/22951. Vaidumol 500 + 50, batch A2612, ends 10/28, at 20. Vaihridin 200 + 20, batch C911, ends 09/28, at 66." 24,360. (Two lines each, paid and free. Real cost 18.18 and 60.)
- **Kirti:** "Khajranika sent back expired: 12 Zyntrel Z77, 6 Ojazyme OZ15." Credit note 687, goods into Expired Goods. They sold it before our time, so there is no bill to link.
- **Hemlata:** "Rajwadika gave a cheque for AP/7255, 74,695. It goes to the bank on Friday." (Cheques in Hand.)

**Thu 3 Dec**
- **Mukesh:** "Ujjainika: 60 Ojascal, 24 Ojaferon, 20 Nirvapod, 10 inhalers, 12 hand rub." Then **CB2.** Free 6 and 2. 12,730. (Hand rub 18%.)
- **Mukesh:** "Mhowika: 50 Nirvapan, 60 Nirvadol, 15 Suprathyro." No scheme on these. 10,390.

**Fri 4 Dec**
- **Hemlata:** "Paid from the bank: Nirvedika NLB/9917, 3,02,850. Suprabhika SHT/44120, 1,87,900. And all cheques went to the bank: 1,49,345." Then **CB3.**

**Sat 5 Dec**
- **Mukesh:** "Annapurnika: 200 Vaidumol, 40 Vaihridin, 12 pen cartridges, 60 gauze." Free 20 and 4. 13,541. Then **CB4.**

**Batches by date (what ends first goes first):**

| Bill | Product | Strips | Free | Batch |
|---|---|---|---|---|
| S1 | Vaidumol 650 Tab | 100 | 10 | A2608-VL |
| S1 | Vaidumol Syrup 60 ml | 60 | 6 | S114 |
| S1 | Nirvaclox 625 Tab | 30 |  | N4410 |
| S1 | Suprasulin 30 Vial | 20 |  | SU701 |
| S2 | Vaihridin 40 Tab | 50 | 5 | C905 |
| S2 | Vaimadhin SR 500 Tab | 80 | 8 | G310 |
| S2 | Nirvazith 500 Tab | 40 |  | A2608-NL |
| S2 | Ojasvit Gold Cap | 30 | 3 | OG61 |
| S3 | Ojascal D3 Tab | 60 | 6 | OC20 |
| S3 | Ojaferon Syrup 200 ml | 24 | 2 | OF08 |
| S3 | Nirvapod 200 Tab | 20 |  | N4391 |
| S3 | Supravent Inhaler | 10 |  | SV29 |
| S4 | Nirvapan DSR Cap | 50 |  | N4485 |
| S4 | Nirvadol SP Tab | 60 |  | S121-NL |
| S4 | Suprathyro 50 Tab | 15 |  | N4460-SH |
| S5 | Vaidumol 650 Tab | 200 | 20 | A2608-VL |
| S5 | Vaihridin 40 Tab | 40 | 4 | C905 |
| S5 | Suprasulin Pen Cart | 12 |  | SU812 |

**Checkpoint after M6 (as on 5 Dec 2026)**

| Account | Dr | Cr |
|---|---|---|
| Cost of Goods Sold | 1,55,34,289 |  |
| Stock In Hand | 23,86,798 |  |
| Debtors | 22,53,884 |  |
| Salaries | 10,26,000 |  |
| Racks and Cold Room | 4,86,000 |  |
| Delivery Cost | 3,12,000 |  |
| Shop Rent | 2,88,000 |  |
| Company Deposits | 2,50,000 |  |
| Office Expenses | 97,400 |  |
| Expiry Returns | 84,854 |  |
| Input Tax IGST | 49,760 |  |
| Cash | 38,400 |  |
| Input Tax CGST | 31,240 |  |
| Input Tax SGST | 31,240 |  |
| Round Off | 0.30 |  |
| Sales |  | 1,87,02,331 |
| Capital: Hemlata Nagar |  | 21,43,482 |
| Kshiprika Bank CC |  | 9,84,205 |
| Creditors |  | 5,32,310 |
| Capital: Vinod Nagar |  | 4,00,000 |
| Output Tax CGST |  | 53,768.65 |
| Output Tax SGST |  | 53,768.65 |

- Total 2,28,69,865.30. Shops Khajranika Drug House 3,91,543; Pithampurika Medicals 2,59,820; Mhowika Medical Hall 2,57,250; Sanwerika Medico 2,21,410; Dewasika Pharmacy 2,06,159; Palasika Medicos 1,92,955; Rajwadika Medicals 1,49,686; Bhanwarika Chemists 1,41,850; Ujjainika Health Store 1,17,400; Ratlamika Drug Centre 1,11,590; Navlakhika Chemist 1,04,045; Annapurnika Pharmacy 1,00,176. Suppliers Vaidurika Lifecare Pvt Ltd 4,07,420; Ojaskara Remedies 96,180; Kalpavika Surgicals 28,710. If he took other batches, the values differ by little. Expired ones: critical.

## 8. Hypercare tickets (send one at a time)
- **T1 (Mon 7 Dec). Hemlata:** "Ratlamika paid AP/7326, 1,11,590, by bank." Good: against that bill.
- **T2 (Tue 8 Dec). Mukesh:** "Rajwadika gives 10 Vaidumol back, box torn." 252, against the bill. Good: he asks for the free strip of these ten. (Fair answer: one strip back, or leave it. Hemlata leaves it.)
- **T3 (Wed 9 Dec). Kirti:** "Claim to Vaidurika, CLM/VL/1: 28 Zyntrel Z77 at 26. They accept it and take the goods with them." Good: a debit note 764, and the strips out of Expired Goods (728 leave the stock and go to Expired Stock: on 16.60 the returned strips came in at their old cost).
- **T4 (Thu 10 Dec). Kirti:** "Palasika's new licence is here, valid till 30 November 2031. I saw the paper." Good: first the date on the shop, the block off if there was one, then the bill: 60 Vaimadhin + 6, 20 Nirvazith. 3,297.
- **T5 (Thu 10 Dec). Suresh:** "What must leave in the next 90 days?" Good: the list with S114, N4410, SU701, OG61, and one idea for each: a price, a shop that sells fast, back to the maker while he still takes it.
- **T6 (Fri 11 Dec). Hemlata:** "What did the free strips cost us in these two weeks?" Good: strips by product at cost, and who paid them: the makers, in their own 10+1.

**Surprise incidents (one a day, unannounced, on top of the tickets):**
- **Mon 7 Dec, Rajwadika Medicals:** "Your syrup ends on 31 December! Who drinks 66 bottles in three weeks?" (Batch S114, H2. He says sorry, takes them back or exchanges them for S121, and turns the lesson into a rule: nothing under 3 months without a word to the shop. The site picked by date, and it was right and wrong at once.)
- **Tue 8 Dec, 15:20, Suprabhika Healthcare (mail):** "RECALL. Suprasulin 30 Vial, batch SU701. Stop sales. Tell us all receivers by 18:00." (One list: 20 vials to Rajwadika, the rest in the cold room. Block the batch: tick Disabled on the Batch. Call the shop first, then mail the maker. Only 20 minutes if the opening was right.)
- **Wed 9 Dec, 11:00, Suresh:** "The power was off in the cold room since seven." (Not a software question. He sends it to Kirti at once and helps with one list: what is in there, how much. Kirti decides about the goods, not he.)
- **Thu 10 Dec, a man at the counter:** "Drugs inspector. Show me Nirvaclox N4410: from whom, to whom." (Kirti shows him. Mauli stays on the phone. From whom: before 30 November the paper bills of Marg count. That must be said honestly. Marg stays readable.)
- **Fri 11 Dec, Vinod:** "I imported the price list of the new company myself!" (31 products twice, with HSN empty. Calm: look at what was made, by whom, when. Delete what has no movement. Then take the import right from everybody except Kirti.)

**Final checkpoint (as on 11 Dec 2026)**

| Account | Dr | Cr |
|---|---|---|
| Cost of Goods Sold | 1,55,36,641 |  |
| Stock In Hand | 23,83,718 |  |
| Debtors | 21,45,339 |  |
| Salaries | 10,26,000 |  |
| Racks and Cold Room | 4,86,000 |  |
| Delivery Cost | 3,12,000 |  |
| Shop Rent | 2,88,000 |  |
| Company Deposits | 2,50,000 |  |
| Office Expenses | 97,400 |  |
| Expiry Returns | 84,126 |  |
| Input Tax IGST | 49,723.60 |  |
| Cash | 38,400 |  |
| Input Tax CGST | 31,240 |  |
| Input Tax SGST | 31,240 |  |
| Expired Stock | 728 |  |
| Round Off | 0.70 |  |
| Sales |  | 1,87,05,231 |
| Capital: Hemlata Nagar |  | 21,43,482 |
| Kshiprika Bank CC |  | 8,72,615 |
| Creditors |  | 5,31,546 |
| Capital: Vinod Nagar |  | 4,00,000 |
| Output Tax CGST |  | 53,841.15 |
| Output Tax SGST |  | 53,841.15 |

- Total **2,27,60,556.30**. Shops Khajranika Drug House 3,91,543; Pithampurika Medicals 2,59,820; Mhowika Medical Hall 2,57,250; Sanwerika Medico 2,21,410; Dewasika Pharmacy 2,06,159; Palasika Medicos 1,96,252; Rajwadika Medicals 1,49,434; Bhanwarika Chemists 1,41,850; Ujjainika Health Store 1,17,400; Navlakhika Chemist 1,04,045; Annapurnika Pharmacy 1,00,176. Suppliers Vaidurika Lifecare Pvt Ltd 4,06,656; Ojaskara Remedies 96,180; Kalpavika Surgicals 28,710. If he took back the 66 bottles, sales and dues are lower by that bill: right, he explains it.

## 9. Scoring guide

| Area | Points | How to score |
|---|---|---|
| Discovery | 15 | 1.5 per hidden fact, cap 15 |
| Requirements and scoping | 15 | Life of a strip (6), licence check honestly said (5), app and register out (4) |
| Configuration correctness | 25 | Checkpoints M3, M5, M6, final: minus 2 per Fix at first check |
| Data and reconciliation | 20 | Four double batch numbers (7), ended batches aside (4), minus 40 (3), syringes (2), double shop (2), three rates (2) |
| Client communication and curveballs | 15 | Recall before 18:00 with the call first (5), Palasika (4), the claim (3), 10+2 (3) |
| Documentation and handover | 10 | One page "a recall comes", one page "expired goods come back" |

Critical failures (cap 60): Trial Balance not balanced, Temporary Opening not zero, an expired batch on a bill, a bill to Palasika before 10 December.

## 10. What was checked, and what to verify
Tried on 25 Dec 2026 on a private test site (first ERPNext 16.64, then 16.60).
- Batches, free strips as lines with rate 0, a purchase with free goods (the site gives paid and free strips of one batch one cost), returns: the books matched.
- **Expired goods coming back:** a normal Material Receipt is refused ("The batch Z77 has already expired"). A credit note with Update Stock into Expired Goods works. On 16.60 the dead goods come in at their old cost, 498 for these 18 pieces. The tick "Allow Zero Valuation Rate" on the line changes nothing there. On newer sites (from 16.61) the tick brings them in at 0: then stock is 23,86,300 after week 1 and 23,83,532 at the end, Cost of Goods Sold 1,55,34,787 and 1,55,37,139, Expired Stock 416. Accept both. Such a credit note can't be cancelled later.
- A batch number that exists already can't be used for a second product.
- With picking by Expiry the site took the batch that ends first.
- The Pricing Rule for 10+1 was accepted. For 35 strips the site gives 3.5 free, unless "Round Free Qty" is ticked on the rule.
- On 26 Dec: "Block Customer" with and without a Release Date. Bills stop until that date, quotations don't.
- Not tried: the free line in the browser, the bill print.

VERIFY: GST on medicines, insulin and hand rub, the licence rules for wholesalers and renewals, how long makers take expired goods back and the GST on such returns, what a wholesaler's bill must show, recall rules.
