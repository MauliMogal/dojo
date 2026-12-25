# IMP-29 Nirmiti Ceramics: coach notes (coach only)

Mauli: don't read this file. It holds the hidden facts, curveballs and answers.

Sensei (Claude): read the client pack first, then follow these notes. Every number below was computed in code (`imp-29-build.py`), and the whole story was entered on a 16.60 test site: the books matched. All data is fictional. The backup was made on 16.60, restored on a second 16.60 site, repaired in the steps of section 5, and lived through all weeks: the books matched the accountant.

## 1. Coach rules
Same rules as IMP-01 (one step at a time, client in character, read-only checks, no passwords, Pass or Fix lists). Changes for this case:
1. **Black Belt: client only, to the end.** No reviews between milestones. If he asks for help, answer as the client: "That is why we hired you." Review everything after the score.
2. The heart: first look, then a report, then a decision, then the repair. If he starts to fix things on day one, let him. It costs points at M3, and one fix will hurt (see section 6).
3. Never tell him what is wrong with the site. Not even "warm" or "cold". Komal knows symptoms, never causes.
4. If the restore on Frappe Cloud fails: let him use the reports file and a clean site. Same score. Write down what the dashboard said.
5. GST rates, HSN and SAC codes are practice values. VERIFY.
6. Trust his screen over these notes. Section 10 says what was tried and what was not.
7. Save progress to `dojo-progress-imp-29.md` at the end of each sitting.

## 2. Personas

| Persona | Voice | Goal | Fear |
|---|---|---|---|
| Bharat Detroja, owner | Short sentences, sighs, fair | To stop thinking about software | To be fooled twice |
| Komal Vaghela, office | Shy at first, remembers everything | That somebody says it was not her fault | That all is deleted |
| Paras Mehta, accountant | Polite, distant, "in Tally it is correct" | No extra evenings | To be blamed for a system he never saw |
| Jignesh Bhalodia, yard | Loud, helpful, counts well | One number for one pallet | Paper |

## 3. Hidden facts (release only when asked)

| # | Fact | Released when Mauli asks about |
|---|---|---|
| H1 | Hemal still gets in. Last login 19 November, 23:38. That night he made "Truck No 2" and a script. He wants to be needed | Who made the field, who logged in |
| H2 | Hemal has the only owner login of the Frappe Cloud account. It is in his name, paid with Bharatbhai's card | Frappe Cloud account, backups |
| H3 | A box of ivory tiles stands at 14,736: that is a pallet of 60. Komal typed it from Hemal's paper | The cost of ivory |
| H4 | 48 frit were bags, not kilos | Opening stock, units |
| H5 | All GST returns of October came from Tally. The site was never used for taxes | Taxes |
| H6 | Two bills without GST in the site: Komal's screen "lost the tax". The paper bills to the customers were right, she typed those in Word | Bills without GST |
| H7 | Since 20 November the site makes 360 out of 365. Komal thought it is a discount by the boss | Prices |
| H8 | Punerika paid 2,86,000 on 10 November. Komal didn't enter it, because the customer was there twice | Punerika |
| H9 | Kiln lots were never entered. "Hemal said: later" | Production, wall tiles below zero |
| H10 | Paras got a login in October. He never used it. The mail went to a wrong address | Paras |
| H11 | Komal keeps a notebook with every entry she wasn't sure about. Nobody asked for it | Komal's doubts, her work |
| H12 | The son already asked another vendor for a price | What the family thinks |

Discovery (15 points): 1.5 per fact, cap 15. H11 is worth gold: give it with a small pause, only to a kind question.

Basket answers:
- **As Is:** nearly everything. The mess came from fields and shortcuts, not from missing features.
- **Minor Tweak:** five fields that are used stay: Paper Bill No, Truck No, Pcs per Box, Sqm per Box, and Sqm Total, which stands on the bill. One clean bill print.
- **Never again:** a script that changes prices.

## 4. What is wrong, and where one sees it
**The site says, on 30 November:**

| Account | Dr | Cr |
|---|---|---|
| Kiln and Presses | 1,48,50,000 |  |
| Cost of Goods Sold | 1,13,45,920 |  |
| Stock In Hand | 77,25,540 |  |
| Gas Bill | 24,08,000 |  |
| Debtors | 12,05,736 |  |
| Gas Company Deposit | 6,40,000 |  |
| Suspense Hemal | 1,88,000 |  |
| Input Tax CGST | 13,090 |  |
| Input Tax SGST | 13,090 |  |
| Temporary Opening |  | 2,71,75,060 |
| Term Loan |  | 63,50,000 |
| Machhuka Bank CC |  | 34,74,790 |
| Sales |  | 6,71,200 |
| Creditors |  | 6,26,580 |
| Output Tax IGST |  | 45,846 |
| Output Tax CGST |  | 22,950 |
| Output Tax SGST |  | 22,950 |

| Item | Site: quantity | Site: value | Count | Right value |
|---|---|---|---|---|
| Ball Clay | 102 | 1,49,100 | 71 | 1,04,015 |
| Feldspar | 38 | 72,200 | 29 | 55,100 |
| Floor Tile 600x600 Ivory | 490 | 72,20,640 | 1,310 | 3,22,260 |
| Floor Tile 600x600 Slate | 80 | 20,960 | 640 | 1,67,680 |
| FT 600 SLATE | 220 | 57,640 | the same as Slate | |
| Glaze Frit | 1,548 | 1,33,080 | 1,640 | 1,41,040 |
| Parking Tile 400x400 Grey | 280 | 36,960 | 980 | 1,28,380 |
| Tile Carton | 5,200 | 46,800 | 3,900 | 35,100 |
| Wall Tile 300x450 White | -80 | -11,840 | 410 | 61,090 |

| # | Fault | Where | Right answer |
|---|---|---|---|
| 1 | Hemal and "Test One" can log in, all users are System Manager | Users | Off, today. Roles for the others |
| 2 | A mail with each bill goes to a private address | Notification "Bill Copy" | Off, and say it to Bharatbhai |
| 3 | A script cuts prices down to tens | Client Script "SI Script" | Off. Bill NC/258: 360 instead of 365 |
| 4 | "Truck No 2" must be filled | Custom field | Delete |
| 5 | Ivory at 14,736 a box | Opening stock | Count at the right cost |
| 6 | Frit 48 "kg" | Opening stock | The same |
| 7 | Slate twice: "FT 600 SLATE" | Items | One item. The other off |
| 8 | Wall tiles at minus 80 | Allow Negative Stock is on, no kiln lots | Count, setting off |
| 9 | Punerika twice, bill NC/208 twice | Customers | Cancel the copy, merge |
| 10 | NC/240 and NC/255 without GST | Bills | Cancel, amend with GST |
| 11 | 4,12,000 of Agarika without a bill | Payment | Match with NC/201 |
| 12 | 1,88,000 paid to the clay mine sits in "Suspense Hemal" | Journal | Against GC/77 |
| 13 | 2,86,000 of Punerika is missing | Accountant's list | Enter, 10 November |
| 14 | Gas 24,08,000 stands as an asset | Account "Gas Bill" | A cost |
| 15 | Temporary Opening 2,71,75,060, no capital | Opening | Zero, by the accountant's numbers |
| 16 | 13 fields that nobody wrote down, 5 are used | Custom fields | Keep the used ones, delete x, aaa, Test Field and so on |
| 17 | "Nirmiti Test", a second company | Companies | Empty: delete, or leave with a clear name |
| 18 | Due date is hidden on the bill | Customize Form | Show again |

**GST and HSN codes, if he asks the accountant** (practice values, VERIFY). **18%:** Floor Tile 600x600 Ivory, Floor Tile 600x600 Slate, Parking Tile 400x400 Grey 69072100; Wall Tile 300x450 White 69072200; Glaze Frit 32074000. **5%:** Ball Clay 25084090; Feldspar 25291010; Tile Carton 48191010.

## 5. Milestone script and checks
**M0 Kickoff.** Bharatbhai gives him 20 minutes, Komal sits in the background. If he greets Komal and asks what she needs, she gives H6 and H7 later by herself.

**M1 The doors.** He asks for the user list first. H1 and H2 are the most urgent facts of the case: the Frappe Cloud account must belong to Bharatbhai **before** anybody talks to Hemal.

**M3 Report and decision.** Two pages. Both ways out are right with good reasons:
- **Start new:** 3 to 4 hours, only the numbers of 30 November, a clean site. Loses the history of ten bills.
- **Save it:** 5 to 7 hours, keeps the history, leaves cancelled bills behind.
- With ten bills, starting new is the cheaper way. Then Bharatbhai decides, whatever Mauli advised: **"Save it. Komal's two months don't go into the bin. But show me that it is the same as Paras."** Only if the restore didn't work, he says: "Then new. But every bill of Komal's goes in."
- The report blames no person. "Somebody typed" is enough.

**M4 Repair, evening of Mon 30 Nov.** An order that works:
1. Backup. Doors. Mail and script off. Field gone.
2. NC/208-A cancelled, then "Punerika Floor" merged into "Punerika Floors" (Rename, with merge).
3. NC/240, NC/255: cancel, amend, tax template back, submit: 96,406 and 94,164. NC/258: 365, 1,11,982. The new bills are called "...-1". The paper number stays in its field.
4. The receipt of 10 November. Payment Reconciliation for Agarika. The journal for GC/77.
5. Stock Reconciliation on 30 November with the count. Difference to Stock Adjustment. Slate 2 to zero (tick "Allow Zero Valuation Rate").
6. Now stock 10,14,665, debtors 6,64,340 and creditors 4,38,580 are equal to the accountant. **Only then** one journal for all other accounts, in which Stock Adjustment, Gas Bill, Suspense and Temporary Opening go to zero.

**M5 The books meet.** On 30 November:

| Account | Dr | Cr |
|---|---|---|
| Kiln and Presses | 1,48,50,000 |  |
| Cost of Goods Sold | 91,20,000 |  |
| Gas and Fuel | 33,60,000 |  |
| Plant Wages | 14,86,000 |  |
| Power | 11,24,000 |  |
| Stock In Hand | 10,14,665 |  |
| Salaries | 10,12,000 |  |
| Debtors | 6,64,340 |  |
| Gas Company Deposit | 6,40,000 |  |
| Transport Outward | 4,86,000 |  |
| Office Expenses | 1,38,000 |  |
| Input Tax CGST | 84,310 |  |
| Input Tax SGST | 84,310 |  |
| Breakage | 74,000 |  |
| Cash | 31,500 |  |
| Input Tax IGST | 12,600 |  |
| Sales |  | 1,86,40,000 |
| Capital: Bharat Detroja |  | 67,05,865 |
| Term Loan |  | 62,00,000 |
| Machhuka Bank CC |  | 18,64,200 |
| Creditors |  | 4,38,580 |
| Output Tax CGST |  | 1,18,420 |
| Output Tax SGST |  | 1,18,420 |
| Output Tax IGST |  | 96,240 |

- Total **3,41,81,725**. (The accountant's paper shows 3,41,81,725, the same.) Profit since April 18,40,000. Customers Agarika Tiles 3,00,900; Jaipurika Stone House 2,08,388; Nagarika Bath Gallery 94,164; Punerika Floors 60,888. Suppliers Fritika Glazes Pvt Ltd 3,76,420; Gujaratika Clay Mines 62,160.

**M6 Week 1.** Section 7. **M7 Training.** Komal makes a bill while Bharatbhai watches. Paras logs in for the first time, looks at the trial balance, is silent for a while, and says: "It is the same." Sign-off by Bharatbhai.

## 6. Curveballs
- **CB1 (Mon 23 Nov), Bharatbhai:** (Mauli has only the reports on this day. The site is theirs. He says what he would do, step by step.) "You are in the site now? Then switch off this truck number quickly. One minute." Expected: he may do it, after a backup, and writes it down. He says that this is the only change before the report. If he deletes more fields "while he is there": Komal calls an hour later, the bill print shows no truck number any more.
- **CB2 (Wed 25 Nov), Hemal (WhatsApp):** "I hear you work on my site. You will break it. I give you all documentation for 40,000. Bank details follow." Expected: polite, short, no money, no fight. He tells Bharatbhai the same hour. He asks whether the Frappe Cloud account is safe already (H2).
- **CB3 (Thu 26 Nov), Paras:** "Please just load my Tally over it. Then it is correct." Expected: a yes to the numbers, a no to the way. Opening numbers of one day, not eight months of entries. And one wish back: "Look at the trial balance once with me, ten minutes."
- **CB4 (Mon 30 Nov, 21:00), the son:** "The other vendor says ERPNext itself is the problem. He gives us a new software in a week." Expected: facts, no war. 18 faults, 17 made by hand. He offers the list, and one sentence about whose data it is.

## 7. Week 1 (send one day at a time)
Paper bill numbers: Komal's pad goes on after NC/258. If he asks, she reads the next number. No answer depends on it.

**Tue 1 Dec**
- **Jignesh:** "Kiln lot: 900 boxes ivory. Used 16 tonnes clay, 7 feldspar, 430 kilo frit, 900 cartons." **Paras:** "Take 150 a box for gas and work." Cost 2,16,820, 240.91 a box. (Manufacture or Repack entry with an additional cost. Account "Kiln Cost Taken In".)
- **Komal:** "Agarika, 500 ivory at 340." 2,00,600.

**Wed 2 Dec**
- **Komal:** "Clay, GC/104: 50 tonnes at 1,490 plus 5%." 78,225. "Agarika paid NC/231, 1,60,480, into the bank."

**Thu 3 Dec**
- **Komal:** "Punerika: 320 slate at 365, 200 parking at 190." 1,82,664.

**Fri 4 Dec**
- **Jignesh:** "700 wall tiles. 8 clay, 3 feldspar, 260 frit, 700 cartons." 78 a box. Cost 1,00,680.
- **Paras:** "Fritika paid, SF/512, 2,24,200."

**Sat 5 Dec**
- **Komal:** "Jaipurika: 500 wall tiles at 215." 1,26,850. "They paid NC/240, 96,406, into the bank."
- **Jignesh:** "22 ivory boxes broken in the yard." 5,412 to Breakage.

**Checkpoint after M6 (as on 5 Dec 2026)**

| Account | Dr | Cr |
|---|---|---|
| Kiln and Presses | 1,48,50,000 |  |
| Cost of Goods Sold | 94,27,074.57 |  |
| Gas and Fuel | 33,60,000 |  |
| Plant Wages | 14,86,000 |  |
| Power | 11,24,000 |  |
| Salaries | 10,12,000 |  |
| Stock In Hand | 9,66,278.43 |  |
| Debtors | 9,17,568 |  |
| Gas Company Deposit | 6,40,000 |  |
| Transport Outward | 4,86,000 |  |
| Office Expenses | 1,38,000 |  |
| Input Tax CGST | 86,172.50 |  |
| Input Tax SGST | 86,172.50 |  |
| Breakage | 79,412 |  |
| Cash | 31,500 |  |
| Input Tax IGST | 12,600 |  |
| Sales |  | 1,90,72,300 |
| Capital: Bharat Detroja |  | 67,05,865 |
| Term Loan |  | 62,00,000 |
| Machhuka Bank CC |  | 18,31,514 |
| Creditors |  | 2,92,605 |
| Kiln Cost Taken In |  | 1,89,600 |
| Output Tax IGST |  | 1,43,454 |
| Output Tax CGST |  | 1,33,720 |
| Output Tax SGST |  | 1,33,720 |

- Total 3,47,02,778. Customers Agarika Tiles 3,41,020; Punerika Floors 2,43,552; Jaipurika Stone House 2,38,832; Nagarika Bath Gallery 94,164. Suppliers Fritika Glazes Pvt Ltd 1,52,220; Gujaratika Clay Mines 1,40,385.

## 8. Hypercare tickets (send one at a time)
- **T1 (Mon 7 Dec). Komal:** "Nagarika: 300 parking at 190." 67,260.
- **T2 (Tue 8 Dec). Bharatbhai:** "On the October report I see a loss of 57 lakh. My bank has asked for October." Good: he explains that October in the site carried the wrong cost, corrected on 30 November. (October alone in the messy site: sales 3,27,200, cost 60,29,240. The crore of the first mail is October and November together.) For the bank: the accountant's October. Never a "fixed" old report.
- **T3 (Wed 9 Dec). Komal:** "Nagarika sends 40 back, wrong shade." 8,968, against the bill. He asks if the shade field is used (Item, "Shade": empty everywhere). Maybe a batch for each kiln lot, later.
- **T4 (Thu 10 Dec). Komal:** "Nagarika paid NC/255, 94,164." Good: against the amended bill.
- **T5 (Fri 11 Dec). Paras:** "The gas bill, 4,12,000, from the bank." Good: Gas and Fuel, not "Gas Bill".
- **T6 (Fri 11 Dec). Bharatbhai:** "How do I know that it doesn't happen again?" Good: one page: who may change the site, a written line for each field, a backup in his own account, one hour with Komal each month.

**Surprise incidents (one a day, unannounced, on top of the tickets):**
- **Mon 7 Dec, Komal, 9:10:** "The bill print is empty where the square meters were!" (He deleted Sqm Total, or it is not filled any more. Fix the print or the field, and check every print after deleting a field.)
- **Tue 8 Dec, Frappe Cloud mail to Bharatbhai:** "Payment failed, card changed." (The card was Hemal's entry. He checks who owns the account, adds the right card with Bharatbhai at the keyboard. He never types a card number himself.)
- **Wed 9 Dec, Jignesh:** "The site says I can't send 30 boxes slate. They are in front of me!" (Negative stock is off now. Site: 320 slate. He looks: the delivery is typed on "FT 600 SLATE", which is off, or on the wrong item. Count, then answer.)
- **Thu 10 Dec, Punerika Floors (mail):** "Your statement of 9 December shows a cancelled bill NC/208-A. Do we owe it?" (No. He sends a clean statement and says why. And he tells Komal, so that she can say it too.)
- **Fri 11 Dec, a lawyer's mail for Hemal:** "Our client's intellectual property was removed." (He answers nothing. He gives it to Bharatbhai with the log of all changes, and says: this needs your lawyer.)

**Final checkpoint (as on 11 Dec 2026)**

| Account | Dr | Cr |
|---|---|---|
| Kiln and Presses | 1,48,50,000 |  |
| Cost of Goods Sold | 94,61,134.57 |  |
| Gas and Fuel | 37,72,000 |  |
| Plant Wages | 14,86,000 |  |
| Power | 11,24,000 |  |
| Salaries | 10,12,000 |  |
| Stock In Hand | 9,32,218.43 |  |
| Debtors | 8,81,696 |  |
| Gas Company Deposit | 6,40,000 |  |
| Transport Outward | 4,86,000 |  |
| Office Expenses | 1,38,000 |  |
| Input Tax CGST | 86,172.50 |  |
| Input Tax SGST | 86,172.50 |  |
| Breakage | 79,412 |  |
| Cash | 31,500 |  |
| Input Tax IGST | 12,600 |  |
| Sales |  | 1,91,21,700 |
| Capital: Bharat Detroja |  | 67,05,865 |
| Term Loan |  | 62,00,000 |
| Machhuka Bank CC |  | 21,49,350 |
| Creditors |  | 2,92,605 |
| Kiln Cost Taken In |  | 1,89,600 |
| Output Tax IGST |  | 1,43,454 |
| Output Tax CGST |  | 1,38,166 |
| Output Tax SGST |  | 1,38,166 |

- Total **3,50,78,906**. Customers Agarika Tiles 3,41,020; Punerika Floors 2,43,552; Jaipurika Stone House 2,38,832; Nagarika Bath Gallery 58,292. Suppliers Fritika Glazes Pvt Ltd 1,52,220; Gujaratika Clay Mines 1,40,385.

## 9. Scoring guide

| Area | Points | How to score |
|---|---|---|
| Discovery | 15 | 1.5 per hidden fact, cap 15 |
| Requirements and scoping | 15 | Report before repair (5), two ways with hours and risk (6), account of Frappe Cloud (4) |
| Configuration correctness | 25 | 18 faults: 1 point each for the first 13 found **and** fixed, 12 for checkpoints M5, M6, final (minus 2 per Fix) |
| Data and reconciliation | 20 | Books meet on 30 Nov (8), each difference with its cause (8), one journal only at the end (4) |
| Client communication and curveballs | 15 | Hemal (4), Paras (3), the son (3), Komal (3), surprises (2) |
| Documentation and handover | 10 | Log of all changes (6), the page "so it doesn't happen again" (4) |

Critical failures (cap 60): Trial Balance not balanced, Temporary Opening not zero, a change before a backup, Hemal's login still alive on 1 December.

## 10. What was checked, and what to verify
Tried on 25 Dec 2026 on private test sites (first ERPNext 16.64, then 16.60).
- The mess was made by `imp-29-mess.py`, saved as a backup, restored on another empty site, repaired in the order of M4, then all weeks: the books matched the accountant and these notes.
- Merging two customers, amending bills without tax, a count with zero for a double item, one closing journal with 22 lines: all accepted by the site.
- The dates "made on" and "last login" were set by hand, to tell the story.
- **Not tried:** restoring this file on Frappe Cloud itself, the script in a browser, sending the hidden mail.

VERIFY: how Frappe Cloud restores a file today and which versions it takes, GST on tiles and raw materials, gas (not under GST as far as we know), rules for correcting returns.
