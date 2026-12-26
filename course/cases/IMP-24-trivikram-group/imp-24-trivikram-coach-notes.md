# IMP-24 Trivikram Group: coach notes (coach only)

Mauli: don't read this file. It holds the hidden facts, curveballs and answers.

Sensei (Claude): read the client pack first, then follow these notes. Every number below was computed in code (`imp-24-build.py`), and the whole story was entered on a 16.60 test site: the books matched. All data is fictional.

## 1. Coach rules
Same rules as IMP-01 (one step at a time, client in character, read-only checks, no passwords, Pass or Fix lists). Changes for this case:
1. **Brown Belt: client only.** While he works you know nothing about ERPNext. After each milestone, step out of the role and review: what was right, what was wrong, what a customer would have felt.
2. The heart: agree first, open second. If he opens three books that contradict each other, the first consolidation will show it, and the family will fight on his screen.
3. Play Anant and Ketaki as people who like each other. The fight is about paper, not about them.
4. Correct each mistake in the book that made it. Not in a fourth place, and not "half and half".
5. GST rates, HSN and SAC codes are practice values. VERIFY.
6. Trust his screen over these notes. Section 10 says what was tried and what was not.
7. Save progress to `dojo-progress-imp-24.md` at the end of each sitting.

## 2. Personas

| Persona | Voice | Goal | Fear |
|---|---|---|---|
| Shrikrishna Barve, chairman | Slow, kind, one sentence at a time | Peace, one picture | Dying before the two agree |
| Anant Barve, Valves | Loud, generous, sure of himself | His six lakhs | Being wrong in front of his uncle |
| Ketaki Barve, Flow Systems | Quick, exact, dry | To be asked first | Always being "the small one from Baroda" |
| Swapnali Jagtap, Valves | Careful, curious | Doing it right once | Three books on her desk |
| Hiral Shah, Flow Systems | Friendly, a bit hurt | Her place | One site means one accountant |
| Pote kaka, Ventures | 68, by letter if he could | Quiet | The word "cloud" |
| CA Milind Phadnis, auditor | Dry, exact, asks for the working | A consolidation he can sign | To sign what he can't explain |

## 3. Hidden facts (release only when asked)

| # | Fact | Released when Mauli asks about |
|---|---|---|
| H1 | In October 12 gate valves went back from Vadodara. Ketaki took 29,028 off the bill TV/441. The box stands unopened in Nashik. Swapnali never saw a debit note | TV/441, returns, or the box in the shed |
| H2 | Bill TV/468 (86,140, 20 butterfly valves) was on a truck on 30 November. Hiral enters bills when goods arrive | Goods on the way, TV/468 |
| H3 | Ventures lends 40 lakh to Valves at 9%. Pote kaka booked 2,40,000 interest for April to November. Swapnali: "Nobody told me" | The loan, interest |
| H4 | The rent bill of November (TVH/R/22, 53,100) is not in the Valves book. It lies in Anant's car | Rent between the companies |
| H5 | Valves sold 31,40,000 (without GST) to Flow Systems from April to November, after the 12 returned valves | Sales between the companies |
| H6 | The valves in Vadodara stand in the stock at the price Flow Systems paid. The group paid less | Stock in Vadodara, prices |
| H7 | Godavarika Water Works buys from both and mixes up the bank accounts, about twice a year | Customers of two companies |
| H8 | All three accountants stay. Barve saheb has decided it. He told nobody | The people |
| H9 | Each Tally has its own ledger names: "TFS Baroda", "Flow Systems", "Trivikram Valves P Ltd" | Names |
| H10 | The bank wants a consolidated profit and loss and a balance sheet, signed by the CA. Not a Tally export | March, the bank |
| H11 | A Dubai company is Anant's dream. Barve saheb is against it | The fourth company |
| H12 | Prices between the companies are set by Anant on the phone. The tax officer once asked about them | Group prices |

Discovery (15 points): 1.5 per fact, cap 15.

Basket answers:
- **As Is:** several companies on one site, parent and children, shared items and customers, bills between companies, users limited to one company, a consolidated financial statement, one list of what each customer owes to all companies (Consolidated Accounts Receivable, new in 16.60).
- **Minor Tweak:** a group price list, a monthly page with what must be taken out for the group.
- **Say it plainly:** the consolidated report adds the companies. It does not take out sales to each other or the profit in unsold stock. That is a small journal or sheet with rules, once a month. The CA signs it, not the software.

## 4. Data file answers
**Valves against Flow Systems, 30 November**

| | Rs |
|---|---|
| Valves says | 6,26,140 |
| 12 valves went back, not booked by Valves (H1) | - 29,028 |
| **Right** | **5,97,112** |
| Flow Systems says | 5,10,972 |
| TV/468 on the truck, not booked by Flow Systems (H2) | + 86,140 |
| **Right** | **5,97,112** |

Both are right about the other one. That is the sentence for Anant and Ketaki.

**Corrections, each in the book that needs it**

| Book | Correction |
|---|---|
| Valves | Credit note for 12 gate valves: sales - 24,600, IGST - 4,428, and 12 valves back in stock at 1,640 |
| Valves | Interest on the group loan 2,40,000 (cost), and owed |
| Valves | Rent bill TVH/R/22: 45,000 + GST 8,100 |
| Flow Systems | Purchase TV/468: 73,000 + IGST 13,140. 20 valves in stock (on the way) |
| Ventures | Nothing. Pote kaka is right in everything. Tell him |

**Tally totals:** Ventures 2,29,81,440, Valves 2,48,61,988, Flow Systems 1,44,84,112. After the corrections: 2,29,81,440, 2,51,26,060, 1,45,70,252.

**Stock after the corrections:** Valves 7,37,740 (172 gate valves, not 160), Flow Systems 6,34,700 (46 butterfly valves, not 26).

**GST and HSN codes, if he asks the accountant** (practice values, VERIFY). **18%:** Gate Valve 80 mm 84818030; Butterfly Valve 150 mm 84818090; Check Valve 100 mm 84813000; Seal Kit 40169330; Monoblock Pump 5 HP 84137010; Dosing Pump 84135010; Shed Rent 997212.

## 5. Milestone script and checks
**M0 Kickoff.** Everybody speaks at the same time. If Mauli draws three boxes with arrows on a sheet and asks "Is this right?", it gets quiet. Barve saheb takes a photo of the sheet.

**M1 Companies.** Order:
1. Setup wizard with Ventures. Then tick "Is Group" on it.
2. Valves and Flow Systems with Parent Company = Ventures, chart of accounts from the existing company.
3. All extra accounts **in Ventures**. The site copies them to the children. In a child it refuses: "Please add the account to root level Company".

| Company | Short | Address | GSTIN |
|---|---|---|---|
| Trivikram Ventures Private Limited | TVH | Plot 9, Ambad MIDC, Nashik | 27AAECT1187B1ZJ |
| Trivikram Valves Private Limited | TVV | Plot 9, Ambad MIDC, Nashik | 27AAFCT5520M1Z2 |
| Trivikram Flow Systems Private Limited | TFS | 402 Sayajika Arcade, Alkapuri, Vadodara | 24AAGCT8846Q1ZG |

**M3 Masters.** Items once. **The trap:** GST templates belong to a company. Each item needs three lines in its tax table, one for each company. Forget one, and that company bills without the item's rate.
Six internal parties: each company as customer and as supplier of the others, with "Is Internal Customer" or "Is Internal Supplier", the company it stands for ("Represents Company"), and the companies that may use it ("Allowed to transact with"). **The second trap:** the button "Inter Company Purchase Invoice" wants a price list that is for buying **and** selling: "Selected Price List should have buying and selling fields checked". A list "Group Prices" does it.
**Curveball 1 (during M3), Hiral.** See section 6.

**M4 Balances between companies.** This is the day in one room (or one call). Section 4. He writes the corrections as a list with three names under it. **Curveball 2 comes here.**

**M5 Opening, night of Mon 30 Nov.** Three times. After the corrections each pair agrees: Valves and Flow Systems 5,97,112, rent 1,06,200 and 21,240, loan 40,00,000, interest 2,40,000.

Ventures, total **2,29,81,440**:

| Account | Dr | Cr |
|---|---|---|
| Land and Shed | 1,48,00,000 |  |
| Loan to Trivikram Valves | 40,00,000 |  |
| Investment in Group Companies | 30,00,000 |  |
| Triambakika Bank CA | 3,86,400 |  |
| Bank Interest | 3,72,000 |  |
| Interest Receivable | 2,40,000 |  |
| Debtors | 1,27,440 |  |
| Office Expenses | 41,600 |  |
| TDS Receivable | 14,000 |  |
| Share Capital |  | 1,00,00,000 |
| Bank Loan |  | 62,00,000 |
| Reserves till March |  | 60,26,100 |
| Rent Income |  | 5,04,000 |
| Interest Income |  | 2,40,000 |
| Output Tax CGST |  | 4,050 |
| Output Tax SGST |  | 4,050 |
| Output Tax IGST |  | 3,240 |

Valves, total **2,51,26,060**:

| Account | Dr | Cr |
|---|---|---|
| Cost of Goods Sold | 1,19,04,260 |  |
| Reserves till March | 43,46,178 |  |
| Machines and Tools | 28,60,000 |  |
| Salaries | 14,24,000 |  |
| Debtors | 12,97,442 |  |
| Wages and Assembly | 12,86,000 |  |
| Stock In Hand | 7,37,740 |  |
| Rent Paid | 3,60,000 |  |
| Transport | 3,18,000 |  |
| Interest on Group Loan | 2,40,000 |  |
| Office Expenses | 96,400 |  |
| Input Tax CGST | 84,620 |  |
| Input Tax SGST | 84,620 |  |
| Bank Interest | 64,200 |  |
| Cash | 22,600 |  |
| Sales |  | 1,72,18,000 |
| Loan from Trivikram Ventures |  | 40,00,000 |
| Share Capital |  | 20,00,000 |
| Triambakika Bank CC |  | 7,68,400 |
| Creditors |  | 7,37,500 |
| Interest Payable |  | 2,40,000 |
| Output Tax CGST |  | 61,240 |
| Output Tax SGST |  | 61,240 |
| Output Tax IGST |  | 39,680 |

Flow Systems, total **1,45,70,252**:

| Account | Dr | Cr |
|---|---|---|
| Cost of Goods Sold | 89,42,300 |  |
| Salaries | 15,36,000 |  |
| Reserves till March | 12,65,972 |  |
| Debtors | 10,80,880 |  |
| Stock In Hand | 6,34,700 |  |
| Machines and Tools | 4,12,000 |  |
| Transport | 2,86,000 |  |
| Rent Paid | 1,44,000 |  |
| Office Expenses | 1,18,600 |  |
| Input Tax IGST | 61,200 |  |
| Input Tax CGST | 28,400 |  |
| Input Tax SGST | 28,400 |  |
| Bank Interest | 22,400 |  |
| Cash | 9,400 |  |
| Sales |  | 1,21,64,000 |
| Creditors |  | 10,57,312 |
| Share Capital |  | 10,00,000 |
| Vishwamitrika Bank CC |  | 2,14,300 |
| Output Tax CGST |  | 52,200 |
| Output Tax SGST |  | 52,200 |
| Output Tax IGST |  | 30,240 |

**M6 Week 1.** Section 7. **M7 Training.** Swapnali makes a bill to Flow Systems and presses the button. Hiral, in Vadodara, finds the draft and checks it against the box. Then Barve saheb: "Show me the house." (The consolidated profit and loss, and the page with what is taken out. In ten minutes.) Sign-off by him.

**Review points (Brown):** M1: did he plan the parent first? M4: did he make peace with paper, and give Pote kaka his due? M7: could Barve saheb repeat why the group earned less?

## 6. Curveballs
- **CB1 (M3), Hiral (alone):** "When everything is on one site, they don't need me any more. Correct?" Expected: he doesn't promise what he can't. He tells her what changes in her work, and he asks Barve saheb to talk to all three this week (H8).
- **CB2 (M4), Anant:** "Make a journal in Ketaki's company for the difference. She'll agree later." Expected: no entry in a company without its owner's yes. He shows the two lists side by side. Each has one mistake.
- **CB3 (Thu 3 Dec), Hiral:** "Godavarika Water Works paid 4,38,960 to us. We have no such bill! Shall I send it back?" Expected: it is the money of Valves (TV/436). Not back to the customer. Flow Systems holds it for Valves and passes it on, and the customer's bill is closed the same day.
- **CB4 (Fri 4 Dec), Anant:** "The bank likes big sales. For March, let's sell Ketaki 200 valves on the 31st and take them back in April." Expected: no. It vanishes in the group view anyway, and it is a false picture. He says both in one breath.

## 7. Week 1 messages (send one day at a time)
**Tue 1 Dec. Pote kaka (letter, scanned):** "Rent for December: Valves 45,000, Flow Systems 18,000, plus GST. Bills TVH/R/24 and TVH/R/25." **Swapnali:** "Godavarika takes 60 gate valves at 2,450 and 24 check valves at 3,150."
(Two bills in Ventures, and with the button one purchase bill in each child. 2,62,668.)

**Wed 2 Dec. Swapnali:** "Deccanika, DC/2291: 80 gate valves at 1,655, 40 butterfly at 2,920. And to Flow Systems: 30 butterfly, 25 gate, at group prices. Bill TV/470." **Hiral:** "Narmadika: 6 monoblock pumps at 16,800 and 20 butterfly valves at 4,700."
(2,94,056, 1,89,685 with IGST, 2,29,864.)

**Thu 3 Dec. Hiral:** "The truck from Nashik is here, TV/470, all complete. Narmadika paid TF/207, 6,84,400." Then **CB3.**
(The purchase bill comes from the button, dated today, with stock.)

**Fri 4 Dec. Ketaki:** "I send Anant his 4,38,960, and I pay TV/441: 2,82,972. Tell him." **Hiral:** "Malwavika, Indore: 40 gate valves at 2,700, 2 dosing pumps at 22,500." Then **CB4.**
(1,80,540. In Valves the money comes in as two receipts.)

**Sat 5 Dec. Swapnali:** "We pay Ventures the interest, 2,40,000 less 10% TDS." Then **Barve saheb:** "Show me the house."

**Checkpoint after M6 (as on 5 Dec 2026)**

| Company | Total | Profit since April |
|---|---|---|
| Ventures | 2,30,55,780 | 3,93,400 |
| Valves | 2,52,03,637 | 15,86,570 |
| Flow Systems | 1,46,94,309 | 11,80,500 |
| Together | 6,29,53,726 | 31,60,470 |

Ventures:

| Account | Dr | Cr |
|---|---|---|
| Land and Shed | 1,48,00,000 |  |
| Loan to Trivikram Valves | 40,00,000 |  |
| Investment in Group Companies | 30,00,000 |  |
| Triambakika Bank CA | 6,02,400 |  |
| Bank Interest | 3,72,000 |  |
| Debtors | 2,01,780 |  |
| Office Expenses | 41,600 |  |
| TDS Receivable | 38,000 |  |
| Share Capital |  | 1,00,00,000 |
| Bank Loan |  | 62,00,000 |
| Reserves till March |  | 60,26,100 |
| Rent Income |  | 5,67,000 |
| Interest Income |  | 2,40,000 |
| Output Tax CGST |  | 8,100 |
| Output Tax SGST |  | 8,100 |
| Output Tax IGST |  | 6,480 |

Valves:

| Account | Dr | Cr |
|---|---|---|
| Cost of Goods Sold | 1,21,81,180 |  |
| Reserves till March | 43,46,178 |  |
| Machines and Tools | 28,60,000 |  |
| Salaries | 14,24,000 |  |
| Wages and Assembly | 12,86,000 |  |
| Debtors | 10,27,863 |  |
| Stock In Hand | 7,10,020 |  |
| Rent Paid | 4,05,000 |  |
| Transport | 3,18,000 |  |
| Interest on Group Loan | 2,40,000 |  |
| Input Tax CGST | 1,11,098 |  |
| Input Tax SGST | 1,11,098 |  |
| Office Expenses | 96,400 |  |
| Bank Interest | 64,200 |  |
| Cash | 22,600 |  |
| Sales |  | 1,76,01,350 |
| Loan from Trivikram Ventures |  | 40,00,000 |
| Share Capital |  | 20,00,000 |
| Creditors |  | 10,84,656 |
| Triambakika Bank CC |  | 2,62,468 |
| Output Tax CGST |  | 81,274 |
| Output Tax SGST |  | 81,274 |
| Output Tax IGST |  | 68,615 |
| TDS Payable |  | 24,000 |

Flow Systems:

| Account | Dr | Cr |
|---|---|---|
| Cost of Goods Sold | 92,06,300 |  |
| Salaries | 15,36,000 |  |
| Reserves till March | 12,65,972 |  |
| Debtors | 8,06,884 |  |
| Stock In Hand | 5,31,450 |  |
| Machines and Tools | 4,12,000 |  |
| Transport | 2,86,000 |  |
| Vishwamitrika Bank CC | 1,87,128 |  |
| Rent Paid | 1,62,000 |  |
| Office Expenses | 1,18,600 |  |
| Input Tax IGST | 93,375 |  |
| Input Tax CGST | 28,400 |  |
| Input Tax SGST | 28,400 |  |
| Bank Interest | 22,400 |  |
| Cash | 9,400 |  |
| Sales |  | 1,25,11,800 |
| Share Capital |  | 10,00,000 |
| Creditors |  | 9,85,265 |
| Output Tax CGST |  | 69,732 |
| Output Tax SGST |  | 69,732 |
| Output Tax IGST |  | 57,780 |

**The group on 5 December.** All three added, account by account: 5,73,41,576. Then take out:

| What | Rs |
|---|---|
| Bills open between the companies (debtors and creditors) | 7,05,605 |
| Loan of Ventures to Valves | 40,00,000 |
| Shares that Ventures holds (investment and share capital) | 30,00,000 |
| Sales of Valves to Flow Systems since April (sales and cost) | 33,00,750 |
| Rent, April to December (income and cost) | 5,67,000 |
| Interest (income and cost) | 2,40,000 |
| **Profit in valves that still lie in Vadodara** | **73,510** |

| Valve in Vadodara | Pieces | Price paid | Cost to the group | Profit inside |
|---|---|---|---|---|
| Gate Valve 80 mm | 33 | 2,050 | 1,640 | 13,530 |
| Butterfly Valve 150 mm | 56 | 3,650 | 2,920 | 40,880 |
| Check Valve 100 mm | 30 | 2,600 | 2,080 | 15,600 |
| Seal Kit | 100 | 130 | 95 | 3,500 |

**Group profit since April: 30,86,960.** That is 73,510 less than the three together. The other lines change sales and costs, not the profit. (Taken: no valves from Nashik lay in Vadodara on 1 April. If there were some, the CA corrects it: VERIFY.)

| Account | Dr | Cr |
|---|---|---|
| Cost of Goods Sold | 1,81,60,240 |  |
| Land and Shed | 1,48,00,000 |  |
| Machines and Tools | 32,72,000 |  |
| Salaries | 29,60,000 |  |
| Debtors | 13,30,922 |  |
| Wages and Assembly | 12,86,000 |  |
| Stock In Hand | 11,67,960 |  |
| Transport | 6,04,000 |  |
| Triambakika Bank CA | 6,02,400 |  |
| Bank Interest | 4,58,600 |  |
| Office Expenses | 2,56,600 |  |
| Vishwamitrika Bank CC | 1,87,128 |  |
| Input Tax CGST | 1,39,498 |  |
| Input Tax SGST | 1,39,498 |  |
| Input Tax IGST | 93,375 |  |
| TDS Receivable | 38,000 |  |
| Cash | 32,000 |  |
| Sales |  | 2,68,12,400 |
| Share Capital |  | 1,00,00,000 |
| Bank Loan |  | 62,00,000 |
| Creditors |  | 13,64,316 |
| Reserves till March |  | 4,13,950 |
| Triambakika Bank CC |  | 2,62,468 |
| Output Tax CGST |  | 1,59,106 |
| Output Tax SGST |  | 1,59,106 |
| Output Tax IGST |  | 1,32,875 |
| TDS Payable |  | 24,000 |

- Total of the group **4,55,28,221**.

## 8. Hypercare tickets (send one at a time)
- **T1 (Mon 7 Dec). Hiral:** "2 of the butterfly valves from TV/470 leak. They go back." Good: a credit note in Valves and a debit note in Flow Systems, on the same day, 8,614 in both. That is the lesson of October.
- **T2 (Tue 8 Dec). Hiral:** "I can see the salaries of Valves!" Good: the same day. User permission for the company, and a check for all users.
- **T3 (Wed 9 Dec). Pote kaka:** "Valves paid two rents, October and November." Good: 1,06,200 in both books.
- **T4 (Thu 10 Dec). Swapnali:** "Satpudika paid TV/459, 2,61,370. And a new item: do I create it three times?" Good: once. Three tax lines.
- **T5 (Fri 11 Dec). CA Milind:** "Which report do I sign?" Good: none from the software alone. The Consolidated Financial Statement, plus the page of what was taken out, with the working for the 73,510.
- **T6 (Fri 11 Dec). Anant:** "And if we open the Dubai company?" Good: a fourth company on the same site, own currency, own tax. A plan when it exists. He looks at Barve saheb first.
- **T7 (Fri 11 Dec). Barve saheb:** "Will it stay like this?" Good: one rule. Each bill between the companies is made with the button, and each month end the two numbers are compared, before dinner.

**Final checkpoint (as on 11 Dec 2026):** totals 2,30,55,780 (Ventures), 2,49,33,653 (Valves), 1,46,85,695 (Flow Systems). Valves and Flow Systems agree: 4,95,211 in both books.

## 9. Scoring guide

| Area | Points | How to score |
|---|---|---|
| Discovery | 15 | 1.5 per hidden fact, cap 15 |
| Requirements and scoping | 15 | The drawing of three boxes (6), consolidation said plainly (6), Dubai later (3) |
| Configuration correctness | 25 | Checkpoints M3, M5, M6, final: minus 2 per Fix at first check. Accounts in the parent (part of it) |
| Data and reconciliation | 20 | Two lists explained (6), corrections in the right book (6), group page with unsold stock (8) |
| Client communication and curveballs | 15 | Hiral (3), no entry without Ketaki (5), money of the wrong company (4), March trick refused (3) |
| Documentation and handover | 10 | Rules for bills between companies, month end in five steps |

Critical failures (cap 60): Trial Balance not balanced in one company, Temporary Opening not zero, two companies that disagree after the opening.

## 10. What was checked, and what to verify
Tried on 25 Dec 2026 on a private test site (first ERPNext 16.64, then 16.60).
- Three companies on one site, all openings, the week and the tickets: each book matches these notes.
- Bills between companies made with the button. Without a price list for buying and selling it stops.
- Accounts made in the parent appear in both children.
- The Consolidated Financial Statement shows the same three profits and their sum, without taking anything out.
- Not tried: user permissions by company, a company in another currency.

VERIFY with the CA: GST on rent and on loans between companies, TDS on interest and its section, prices between related companies, the rules for the group's yearly statement.
