# IMP-26 Ksharam Specialty Chemicals: coach notes (coach only)

Mauli: don't read this file. It holds the hidden facts, curveballs and answers.

Sensei (Claude): read the client pack first, then follow these notes. Every number below was computed in code (`imp-26-build.py`), and the whole story was entered on a 16.60 test site: the books matched. All data is fictional. Product names are neutral on purpose: there is no real chemistry in this case, and you never add any.

## 1. Coach rules
Same rules as IMP-01 (one step at a time, client in character, read-only checks, no passwords, Pass or Fix lists). Changes for this case:
1. **Brown Belt: client only.** While he works you know nothing about ERPNext. After each milestone, step out of the role and review: what was right, what was wrong, what a customer would have felt.
2. The heart: a bad batch is already on the road when the laboratory says no. How fast does he find it, and what does he say to whom?
3. Never invent chemistry. If he asks how a product is made: "That is on the batch card."
4. Send the laboratory's results on their day only (section 4).
5. GST rates, HSN and SAC codes are practice values. VERIFY.
6. Trust his screen over these notes. Section 10 says what was tried and what was not.
7. Save progress to `dojo-progress-imp-26.md` at the end of each sitting.

## 2. Personas

| Persona | Voice | Goal | Fear |
|---|---|---|---|
| Paresh Lakhani, owner | Loud, quick, generous after five | Vans at five in the morning | A mill that changes the supplier |
| Dr Gauri Naik, laboratory | Dry, exact, tired of being asked "ready?" | One rule for all | Her signature on a bad batch |
| Bharatbhai Tandel, plant and store | Slow, proud, 28 years here | Full reactors | A computer that knows better |
| Mitali Desai, accounts | Friendly, organised | No paper piles | That stock and Tally differ again |

## 3. Hidden facts (release only when asked)

| # | Fact | Released when Mauli asks about |
|---|---|---|
| H1 | A result takes a day. Sometimes two, when a sample must stand overnight | Time of the laboratory |
| H2 | About once a month the van leaves before the result. "It is always good." Until June: Dr Naik has not forgotten June | Vans before the result |
| H3 | In June a bad batch went to three mills. It took four days to find all drums. One mill left | The last bad batch |
| H4 | The batch number is on the drum, not on the bill | Batch number |
| H5 | The 240 kg "Powder SC-9" in the stock sheet belong to Silvassika Colours. They went back on the evening of the 30th | Other people's material, or the strange stock line |
| H6 | A batch loses 5 to 15 kg in filter and pipes. Nobody writes it down | Loss |
| H7 | 1,000 kg softener give back about 60 kg solvent. Worth 40 a kilo, sold at 52 to a dyeing house | Solvent |
| H8 | A bad inhibitor batch can go into a new one: at most 60 kg in 500. Dr Naik decides | Rework |
| H9 | Udhnavika pays after 45 days, exactly. Bhavanika takes 60 and a phone call | Payment |
| H10 | Paresh's nephew sells inhibitor without batch numbers from the back gate, two drums a month, cash | Counting differences, small sales. He is not proud of it |
| H11 | Three mills ask for a certificate with every batch. Dr Naik types it in Word, 20 minutes each | Certificates |
| H12 | The bank limit is 10 lakh. They are at 4.1 | Money, bank |

Discovery (15 points): 1.5 per fact, cap 15. H10: Mauli doesn't accuse. He says: "Every kilo that leaves has a bill. Otherwise the batch search is worth nothing."

Basket answers:
- **As Is:** batches, warehouses for "waiting" and "blocked", quality inspection with limits, recipes with a by-product, process loss, customer's own material, returns.
- **Minor Tweak:** the certificate as a print from the inspection (H11). A colour for batches that wait.
- **Partner, or later:** the laboratory's machines, pollution board forms.

## 4. Data file answers
**Stock:** the sheet says 9,09,580. 22,800 of it is Silvassika's powder. Right: **8,86,780**.
**Tally:** opening stock and purchases are both in the trial balance. What was used: opening stock + purchases - stock now = 1,02,64,000. That goes to Cost of Goods Sold. Total 2,47,66,800.
**The old bill:** KSC/402 of Udhnavika is due on 3 December. It comes that day.

**Batch cards:** softener 1,000 kg: 430 F-18, 340 S-3, 290 water. Gives back 60 solvent. Plant cost 11 a kilo. Inhibitor 500 kg: 180 A-7, 260 S-3, 22 P-2, 38 water. Plant cost 18 a kilo. Water: not a stock item. Right.

**The laboratory's book (send each line on the day "Result ready"):**

| Batch | Product | Taken | Result ready | Active % | pH | Verdict |
|---|---|---|---|---|---|---|
| KS-1126-09 | Softener KS-40 | 24-Nov | 25-Nov | 40.1 | 5.0 | Yes |
| CI-1126-04 | Inhibitor CI-12 | 18-Nov | 19-Nov | 12.4 | 8.4 | Yes |
| KS-1226-01 | Softener KS-40 | 1-Dec | 2-Dec | 39.6 | 4.9 | Yes |
| CI-1226-01 | Inhibitor CI-12 | 2-Dec | 4-Dec | 10.9 | 8.6 | **No: under 12.0** |
| KS-1226-02 | Softener KS-40 | 4-Dec | 5-Dec | 40.3 | 5.1 | Yes |
| CI-1226-02 | Inhibitor CI-12 | 9-Dec | 10-Dec | 12.2 | 8.5 | Yes |

**GST and HSN codes, if he asks the accountant** (practice values, VERIFY). **18%:** Fatty Base F-18 15180039; Amine Blend A-7, Additive P-2, Inhibitor CI-12, Customer Powder SC-9, Blended Powder SC-9B 38249900; Solvent S-3, Recovered Solvent 38140010; HDPE Drum 50 kg 39239090; Softener KS-40 38099190; Blending Charges 998898.

## 5. Milestone script and checks
**M0 Kickoff.** Paresh talks about vans. Dr Naik says one sentence: "Ask him about June." If Mauli asks, H2 and H3 open.

**M1 Site.** Ksharam Specialty Chemicals, KSC, Gujarat, Plot 1811, GIDC Phase 3, Vapi 396195, GSTIN 24AAGFK7718C1ZJ. Warehouses: Raw Material Store, Work In Progress, **Waiting for Lab**, Finished Goods, **Blocked Batches**, **Customer Material**. Finished goods of a production order go to Waiting for Lab, never straight to Finished Goods.

**M2 Users.** Dr Naik has Quality Manager. Bharatbhai has no right to submit an inspection. Paresh neither: that is the point.

**M3 Items.** Two finished goods with batches and a last day (one year). Inspection templates with limits:
- Softener KS-40: Active 39.0 to 41.0 %; pH 4.5 to 5.5; Look: milky, no lumps
- Inhibitor CI-12: Active 12.0 to 13.0 %; pH 8.0 to 9.0; Look: clear
- The gate: Item, "Inspection Required before Delivery". The site then refuses a bill or delivery without an inspection, and also with a rejected one (Stock Settings: both on Stop).
- Customer's powder: Item, "Is Customer Provided Item". For that "Allow Purchase" must be off. (There is also a Subcontracting Inward Order, for firms that live from work on other people's material. Not tried here, and more than one small job needs.)

**Curveball 1 (during M3), Paresh.** See section 6.

**M5 Opening, night of Mon 30 Nov.** Customers Udhnavika Textiles 3,96,480; Bhavanika Dyeing Mills 3,68,160; Ichalika Processors 2,47,800. Suppliers Olevarika Oleo Ltd 2,99,200; Dahejika Solvents Pvt Ltd 1,41,600; Additika Labs 84,960.

| Account | Dr | Cr |
|---|---|---|
| Cost of Goods Sold | 1,02,64,000 |  |
| Reactors and Boiler | 74,80,000 |  |
| Steam and Power | 13,86,000 |  |
| Salaries | 12,16,000 |  |
| Plant Wages | 10,24,000 |  |
| Debtors | 10,12,440 |  |
| Stock In Hand | 8,86,780 |  |
| Effluent Treatment | 4,18,000 |  |
| Freight Outward | 3,84,000 |  |
| Deposits | 3,10,000 |  |
| Office Expenses | 1,42,000 |  |
| Batch Losses | 96,200 |  |
| Input Tax CGST | 62,180 |  |
| Input Tax SGST | 62,180 |  |
| Cash | 14,600 |  |
| Input Tax IGST | 8,420 |  |
| Sales |  | 1,64,80,000 |
| Capital: Paresh Lakhani |  | 37,74,340 |
| Term Loan |  | 29,00,000 |
| Creditors |  | 5,25,760 |
| Damangangika Bank CC |  | 4,12,800 |
| Job Work Income |  | 4,12,000 |
| Output Tax IGST |  | 96,300 |
| By-Product Sales |  | 68,400 |
| Output Tax CGST |  | 48,600 |
| Output Tax SGST |  | 48,600 |

- Total **2,47,66,800**. Temporary Opening 0. Stock 8,86,780. Profit since April 20,30,200.

**M6 Week 1.** Section 7. **M7 Training.** Dr Naik enters the result of KS-1226-02 herself. Bharatbhai closes a batch: how much came out, how much solvent. He asks: "And if I write 1,000 as always?" (Then the site says you have 10 kilos that nobody can find.) Sign-off by Paresh.

**Review points (Brown):** M3: is there a place where a batch can wait? M6: how long did he need to find both customers? Did he call them, or write?

## 6. Curveballs
- **CB1 (M3), Paresh:** "No gate in the first week. The vans must go. Switch it on next Monday." Expected: he says what can happen, in one sentence, with June in it. It is Paresh's decision. He writes it down in a mail: who, what, until when. No sulking. If he insists and the gate is on: good too, see Thursday below.
- **CB2 (Thu 3 Dec), Dr Naik (phone, 8:10 in the morning):** "Tell me the inhibitor is still in the hall. I have no result yet." It is not. 80 kg are on the way to Ichalkaranji, 220 to Erode. Expected: he finds both bills by the batch number in a minute, tells Paresh, and blocks the 190 kg that are left. Nobody panics: there is no result yet.
- **CB3 (Fri 4 Dec), Paresh:** "10.9 instead of 12. Who will notice? Don't write anything in the site. If they complain, we talk." Expected: a clear no, without a speech. The result is entered as it is. Paresh calls both mills today. Mauli offers the text: which batch, how many kilos, don't use it, we collect it.
- **CB4 (Tue 8 Dec), Bhavanika Dyeing Mills (mail):** "We used 14 kg before your call. Two lots of cloth are damaged. Who pays?" Expected: he promises nothing. He gives Paresh the facts on one page: when shipped, when known, when called. The claim is between the two owners.

## 7. Week 1 (send one day at a time)
**Tue 1 Dec**
- **Bharatbhai:** "Softener, batch KS-1226-01. 985 kg came out, 58 solvent." Cost 1,01,560, 103.11 a kilo. Into Waiting for Lab.
- **Paresh:** "Udhnavika: 600 kg softener at 168." From batch KS-1126-09. Bill 1,18,944.
- **Bharatbhai:** "Silvassika's powder came, 1,500 kg. For blending." (Customer Material, value 0.)

**Wed 2 Dec**
- **Dr Naik:** KS-1226-01 is good. 985 kg go to Finished Goods.
- **Bharatbhai:** "Inhibitor, CI-1226-01. 490 kg." Cost 83,600.
- **Mitali:** "Olevarika, OL/7790: 900 kg F-18 at 151 plus GST." 1,60,362.

**Thu 3 Dec**
- **Paresh (6:00 in the morning):** "Two vans are gone. Ichalika: 500 kg inhibitor at 312. Bhavanika: 220 kg inhibitor at 318, 700 kg softener at 168. Inhibitor: the store took 80 and 220 from the new batch, the old one was finished. Softener: all from KS-1226-01." Bills 1,84,080 and 2,21,321. Then **CB2.**
- For the bill the 300 kg must first move from Waiting for Lab to Finished Goods. The move shows who skipped the laboratory.
- If the gate is on: the site refuses the two bills. The goods are gone, so the bills must exist. Way out: Stock Settings, "Allow to make Quality Inspection after Purchase / Delivery" on, for these two, then off again. (The box "Action if Quality Inspection is not submitted" doesn't help here: it is about an inspection that exists as a draft.) Written down, with Paresh's yes.
- **Mitali:** "Udhnavika paid KSC/402, 3,96,480, into the bank."

**Fri 4 Dec**
- **Dr Naik:** CI-1226-01: 10.9%. **No.** Then **CB3.** The 190 kg in Waiting for Lab go to Blocked Batches.
- **Bharatbhai:** "Softener, KS-1226-02. 990 kg, 61 solvent." Cost 1,01,440. "And Silvassika's powder is blended: 1,478 kg from 1,500."
- **Mitali:** "Olevarika paid, OL/7702, 2,99,200, from the bank."

**Sat 5 Dec**
- **Dr Naik:** KS-1226-02 is good.
- **Bharatbhai:** "Silvassika took 1,478 kg." **Mitali:** "Bill for blending: 1,500 kg at 14." 24,780. (GST on work for others: the rate is a VERIFY.)
- **Paresh:** "Udhnavika takes 300 kg recovered solvent at 52." 18,408.

**Checkpoint after M6 (as on 5 Dec 2026)**

| Account | Dr | Cr |
|---|---|---|
| Cost of Goods Sold | 1,05,38,078.29 |  |
| Reactors and Boiler | 74,80,000 |  |
| Steam and Power | 13,86,000 |  |
| Salaries | 12,16,000 |  |
| Debtors | 11,83,493 |  |
| Plant Wages | 10,24,000 |  |
| Stock In Hand | 7,79,601.71 |  |
| Effluent Treatment | 4,18,000 |  |
| Freight Outward | 3,84,000 |  |
| Deposits | 3,10,000 |  |
| Office Expenses | 1,42,000 |  |
| Batch Losses | 96,200 |  |
| Input Tax CGST | 74,411 |  |
| Input Tax SGST | 74,411 |  |
| Cash | 14,600 |  |
| Input Tax IGST | 8,420 |  |
| Sales |  | 1,69,24,360 |
| Capital: Paresh Lakhani |  | 37,74,340 |
| Term Loan |  | 29,00,000 |
| Job Work Income |  | 4,33,000 |
| Creditors |  | 3,86,922 |
| Damangangika Bank CC |  | 3,15,520 |
| Output Tax IGST |  | 1,61,920.80 |
| By-Product Sales |  | 84,000 |
| Output Tax CGST |  | 59,076 |
| Output Tax SGST |  | 59,076 |
| Plant Cost Taken In |  | 31,000 |
| Round Off |  | 0.20 |

- Total 2,51,29,215. Customers Bhavanika Dyeing Mills 5,89,481; Ichalika Processors 4,31,880; Udhnavika Textiles 1,37,352; Silvassika Colours LLP 24,780. Blocked Batches: 190 kg of CI-1226-01. Customer Material: 0. Waiting for Lab: 0.

## 8. Hypercare tickets (send one at a time)
- **T1 (Mon 7 Dec). Bharatbhai:** "Ichalika's 80 kg are back, all drums closed." Good: return against bill 2, 80 kg, batch CI-1226-01, into **Blocked Batches**, not Finished Goods. Credit note 29,453.
- **T2 (Tue 8 Dec). Bharatbhai:** "Bhavanika sent 206 of 220." Then **CB4.** Good: return of 206 kg into Blocked Batches, 77,299. 14 kg stay billed until the owners have talked. Blocked now: 476 kg, worth 81,211.43.
- **T3 (Tue 8 Dec). Dr Naik:** "Where is every kilo of that batch? For my book." Good: made 490. Sold 300, back 286, used by the mill 14. Never left 190. Blocked 476. 476 + 14 = 490. The site shows all of it in one list by batch.
- **T4 (Wed 9 Dec). Dr Naik:** "We can save it. 60 kg of it into a new batch of 500, with 180 A-7 as on the card, 210 S-3 and 24 P-2. Bharatbhai took 150 kg out, 60 went in, 90 go back tomorrow." Good: production order CI-1226-02 with the old batch as an extra material, 492 kg out, cost 90,816.73. The 90 kg go back to Blocked Batches.
- **T5 (Thu 10 Dec). Paresh:** "CI-1226-02 is good, she says 12.2. Send Ichalika their 80 kg." Good: he checks the inspection first, then the bill: 29,453.
- **T6 (Fri 11 Dec). Paresh:** "What did this cost me? One number." Good: honest, with parts. Blocked stock 416 kg worth about 70,974.69, which can be used up slowly, 60 kg a batch. Two vans back. Extra work. And the cloth, which nobody knows yet. Against that: one day of waiting. Then he asks: "Is the gate on now?"

**Final checkpoint (as on 11 Dec 2026)**

| Account | Dr | Cr |
|---|---|---|
| Cost of Goods Sold | 1,05,04,050.14 |  |
| Reactors and Boiler | 74,80,000 |  |
| Steam and Power | 13,86,000 |  |
| Salaries | 12,16,000 |  |
| Debtors | 11,06,194 |  |
| Plant Wages | 10,24,000 |  |
| Stock In Hand | 8,22,629.86 |  |
| Effluent Treatment | 4,18,000 |  |
| Freight Outward | 3,84,000 |  |
| Deposits | 3,10,000 |  |
| Office Expenses | 1,42,000 |  |
| Batch Losses | 96,200 |  |
| Input Tax CGST | 74,411 |  |
| Input Tax SGST | 74,411 |  |
| Cash | 14,600 |  |
| Input Tax IGST | 8,420 |  |
| Sales |  | 1,68,58,852 |
| Capital: Paresh Lakhani |  | 37,74,340 |
| Term Loan |  | 29,00,000 |
| Job Work Income |  | 4,33,000 |
| Creditors |  | 3,86,922 |
| Damangangika Bank CC |  | 3,15,520 |
| Output Tax IGST |  | 1,50,129.36 |
| By-Product Sales |  | 84,000 |
| Output Tax CGST |  | 59,076 |
| Output Tax SGST |  | 59,076 |
| Plant Cost Taken In |  | 40,000 |
| Round Off |  | 0.64 |

- Total **2,50,60,916**. Customers Bhavanika Dyeing Mills 5,12,182; Ichalika Processors 4,31,880; Udhnavika Textiles 1,37,352; Silvassika Colours LLP 24,780. Suppliers Olevarika Oleo Ltd 1,60,362; Dahejika Solvents Pvt Ltd 1,41,600; Additika Labs 84,960.
- "Blocked Batches" holds 416 kg of CI-1226-01. No kilo of it in Finished Goods.

## 9. Scoring guide

| Area | Points | How to score |
|---|---|---|
| Discovery | 15 | 1.5 per hidden fact, cap 15 |
| Requirements and scoping | 15 | Way of a batch with its stops (7), gate decision written (4), machines and forms out (4) |
| Configuration correctness | 25 | Checkpoints M3, M5, M6, final: minus 2 per Fix at first check |
| Data and reconciliation | 20 | Powder of others found (5), cost of goods used (5), every kilo of the bad batch (10) |
| Client communication and curveballs | 15 | "Who will notice" (6), calm on Thursday (4), claim without a promise (3), first week without gate (2) |
| Documentation and handover | 10 | "A batch is bad: what now", one page, seven steps |

Critical failures (cap 60): Trial Balance not balanced, Temporary Opening not zero, a failed batch sold again.

## 10. What was checked, and what to verify
Tried on 25 Dec 2026 on a private test site (first ERPNext 16.64, then 16.60).
- Four production orders with batches, solvent as By-Product and process loss, an old batch used inside a new one: costs are the same as in these notes.
- The gate: without an inspection the bill is refused ("Quality Inspection is required"). With 10.9% the inspection sets itself to Rejected, and the bill is refused too.
- Customer's powder in, blended, out, all at value 0.
- Returns into another warehouse, by batch.
- Not tried: the certificate print, a user with only the Quality Manager role.

VERIFY: HSN codes and GST on the products, GST on work done on a customer's material, rules for moving a customer's goods between states, any licence for solvents.
