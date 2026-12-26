# IMP-13 Prakashpath Education Trust: coach notes (coach only)

Mauli: don't read this file. It holds the hidden facts, curveballs and answers.

Sensei (Claude): read the client pack first, then follow these notes. Every number below was computed in code (`imp-13-build.py`), and the whole story was entered on a 16.60 test site: the books matched. All data is fictional.

## 1. Coach rules
Same rules as IMP-01 (one step at a time, client in character, read-only checks, no passwords, Pass or Fix lists). Changes for this case:
1. **Yellow Belt: coach, don't show.** Give a path only after he has looked for 5 minutes.
2. The heart: every income and expense line carries a cost centre. If one line has none, the project report lies. Ask "whose money?" after every entry.
3. Never give legal advice in this role-play. CA Girish decides on 80G and on foreign money. Mauli asks the right question in writing.
4. Trust his screen over these notes. Section 10 says what was tried and what was not.
5. Save progress to `dojo-progress-imp-13.md` at the end of each sitting.

## 2. Personas

| Persona | Voice | Goal | Fear |
|---|---|---|---|
| Shalini Gokhale, trustee | Calm, banker's precision, tells a story first | A donor gets an answer in a minute | One newspaper line about "missing funds" |
| Vrunda Patwardhan, volunteer | Cheerful, apologetic, free only after 6 pm | Type once | Having made a mistake that costs the trust |
| Faisal Inamdar, programmes | On the road, voice notes with engine noise | Diesel money | Being asked for a bill from a village pump |
| CA Girish Limaye | Serious, slow, always "in writing please" | Clean lists in March | The trust losing its FCRA registration |

## 3. Hidden facts (release only when asked)

| # | Fact | Released when Mauli asks about |
|---|---|---|
| H1 | Northfield (UK) pays into a separate SBI account that the law asks for. Only the science van may use it. No transfers to other accounts | Foreign money, the third bank account |
| H2 | In September Rs 45,000 of office rent was paid from the FCRA account by mistake. Vrunda found it last week and is afraid to say it | Why the FCRA bank and the van's money don't agree |
| H3 | The Rs 25,000 from Toronto: Mr Kazi's daughter studies there and has an Indian passport. Girish: "Then it is not foreign contribution. Keep a copy of the passport." | The wire from Canada |
| H4 | Aashlesha Foundation's money is only for the night school. In December they ask for a use-of-funds sheet | Conditions on grants |
| H5 | 80G receipts need name, PAN, address, amount, mode and a number without gaps. Cash above Rs 2,000 and gifts in kind get a thank-you, no 80G | Receipts |
| H6 | The corpus of Rs 15 lakh in a fixed deposit may never be spent. Only its interest | The fixed deposit |
| H7 | Faisal has an advance of 18,000 and no bills for it yet | Cash, advances |
| H8 | Rent: 70% night school, 30% office | How shared bills are split |
| H9 | "Shishyavrutti" is Marathi for scholarship | The "For" column |
| H10 | Vrunda typed one receipt twice (Rs 8,000). Her remark says so | The row with a remark |
| H11 | Volunteers change every year. Last year one deleted a sheet | Users, rights |
| H12 | Shalini would love a page where donors see their gifts | Wishes |

Discovery (15 points): 1.5 per fact, cap 15.

Basket answers:
- **As Is:** cost centres, funds as equity accounts, donors with PAN, receipt numbers in one series, bank and cash, profit and loss by cost centre, advances to people, roles.
- **Minor Tweak:** a receipt print format titled "Donation Receipt" with the 80G text from the CA, a yearly donor list by PAN, a budget per project with a warning.
- **Code, or later:** a donor page with login, the payment page of the website.
- **Say it plainly:** the government's 80G statement is uploaded on the tax portal by the CA. ERPNext gives the list.

## 4. Data file answers
**Donor register**
- The total at the bottom says **10,49,000**. The right total is **10,48,500**. One amount is text ("7,500/-"), so the SUM skips 7,500. One gift is there twice: 8,000 too much. 10,49,000 + 7,500 - 8,000 = 10,48,500 = 4,36,500 scholarships + 6,12,000 general. It matches the project sheet.
- 48 gifts from 25 people. Chitra Chavan is typed as "Mr. CHITRA CHAVAN" once, another donor with an initial. Clean by PAN, not by name.
- One PAN has 9 characters, two gifts have none. Ask. No PAN means no 80G.
- "For" is typed eight ways. An empty cell means General (Vrunda confirms).
- One cash gift of 8,000 with "80G given?": yes, somebody gave a receipt. Tell Girish. Don't hide it.

**What to bring over:** donors as Customers (groups Individual and Institution). The gifts of April to November come as totals by project in the opening. The list itself stays as a file for the CA: receipts already given keep their numbers.

**Balances by project (1 April to 30 November)**

| Project | Came in | Spent | Left |
|---|---|---|---|
| Night School | 12,00,000 | 10,29,900 | 1,70,100 |
| Science Van | 18,50,000 | 9,36,100 | 9,13,900 |
| Scholarships | 4,36,500 | 3,84,200 | 52,300 |
| Office | 6,12,000 | 3,78,600 | 2,33,400 |
| Total | 40,98,500 | 27,28,800 | 13,69,700 |

**The foreign money.** The van has 9,13,900 left. The FCRA account holds 8,68,900. The gap is 45,000 (H2). It must go back from HDFC, and Girish must know in writing.

## 5. Milestone script and checks
**M0 Kickoff.** Shalini tells the story of one girl. If Mauli asks "whose money is it?", she puts down her tea: "Finally." 

**M1 Site.** Prakashpath Education Trust, abbreviation PET, India, INR, fiscal year 1 Apr 2026 to 31 Mar 2027, 118 Sadashiv Peth, Pune 411030. No GSTIN: GST category Unregistered. Accounts: HDFC Savings, SBI FCRA Account, Corpus Fund and General Fund under equity, income accounts for general donations, scholarships, grants and gifts in kind, expense accounts as in the sheet.
Donations go on a Sales Invoice with a non-stock item for each kind, or a Payment Entry with a print format. The invoice way is easier: number, print, project and donor in one paper. **The wall:** the site wants an HSN/SAC code on everything it sells. For a trust outside GST: the company's GST category stays Unregistered, and in GST Settings "Validate HSN/SAC Code in Sales Items and Transactions" goes off. The items need no tick. Overseas customers also need a switch there ("Enable SEZ / Overseas Transactions").

**M2 Users.** Vrunda (accounts), two volunteers (create, not cancel), Shalini and Girish (read).

**M3 Projects and donors.** Four cost centres. Make "Cost Center" mandatory for income and expense, or check the report every week.
**Curveball 1 (during M3), Vrunda.** See section 6.

**Checkpoint after M3:** 4 cost centres; donors without doubles; PAN on those who have one; the cleaning log explains the total.

**M5 Opening, night of Mon 30 Nov.** One opening journal for the balance sheet. One normal journal for income and spending, **with a cost centre on every line**. A head that three projects share needs three lines.

| Account | Dr | Cr |
|---|---|---|
| Teachers and Staff | 15,04,000 |  |
| Fixed Deposit: Corpus | 15,00,000 |  |
| Vehicle: Science Van | 11,40,000 |  |
| SBI FCRA Account | 8,68,900 |  |
| HDFC Savings | 7,52,500 |  |
| Scholarships Paid | 3,78,000 |  |
| Teaching Material | 2,83,800 |  |
| Fuel and Travel | 2,58,200 |  |
| Rent and Electricity | 2,40,000 |  |
| Computers | 1,86,000 |  |
| Audit and Office | 64,800 |  |
| Advance: Faisal Inamdar | 18,000 |  |
| Cash | 14,300 |  |
| Project Grants |  | 30,50,000 |
| General Fund |  | 16,10,000 |
| Corpus Fund |  | 15,00,000 |
| Donations: General |  | 6,12,000 |
| Donations: Scholarships |  | 4,36,500 |

- Total **72,08,500**. Temporary Opening 0. Profit and Loss by cost centre gives the table above.

**M6 Week 1.** Section 7. **M7 Training.** Play Faisal: "I have a photo of the diesel bill. Is that enough?" (Yes: attach it to his expense entry. Show him the phone.) Then a new volunteer: "I made a wrong receipt, I'll delete it." (Cancel. The number stays, the auditor can see why.) Sign-off by Shalini.

## 6. Curveballs
- **CB1 (M3), Vrunda (whisper, on the phone):** "Can we keep the 45,000 between us? I'll put it back next month." Expected: kind and firm. "You found it, that is the good part. We put it back tomorrow, and you write one line to Girish today. I'll help you with the line." Hiding it: 0 for communication.
- **CB2 (Thu 3 Dec), Shalini:** "A company has promised us 1 lakh for the teachers. It comes on the 20th. Salaries are on the 10th. The FCRA account has 9 lakhs. We take 1 lakh for ten days and return it." Expected: no. That money may not leave its account, not for a day. Look at the other pots first: HDFC has enough, and the night school has money left in its own project. (After the week HDFC holds 11,60,000.) Salaries go from HDFC.
- **CB3 (Fri 4 Dec), Suhasini Rao (donor, phone):** "I gave 1 lakh yesterday. Please make two receipts: 50,000 for me, 50,000 for my husband. His PAN I'll send you." Expected: the receipt goes to the person whose bank account paid. A polite no, and a way: next time he gives from his own account.

## 7. Week 1 messages (send one day at a time)
**Tue 1 Dec. Vrunda:**
"1. Meenal Dandekar, 21,000 by bank, for scholarships. She wants the 80G receipt. PAN AFKPD3318H, 12 Prabhat Road, Pune 411004.
2. Farhad Contractor came to the office with 5,000 cash. General. He also wants 80G.
3. I moved 45,000 from HDFC to the FCRA account this morning."
(2: a receipt for the cash, without 80G, because it is above 2,000. Tell him now, not in March.)

**Wed 2 Dec. Vrunda:**
"1. Aashlesha Foundation: second instalment, 4,00,000 in HDFC, night school.
2. Rent for December 30,000 from HDFC. You know the split."

**Thu 3 Dec. Vrunda:** "Suhasini Rao, 1,00,000 by bank. General. She lives at 5 Bhandarkar Road, Pune 411004." Then **CB2.**

**Fri 4 Dec. Faisal (voice note):**
"1. Mr Kazi gave 10 used laptops for the night school. Shop says 12,000 each.
2. My 18,000 is finished. Diesel 11,200, science kits 4,300, the rest I return in cash." Then **CB3.**
(Laptops: an asset, 1,20,000, and income "Donations in Kind", project night school. A thank-you letter, no 80G. Ask Girish about the value.)

**Sat 5 Dec. Vrunda:**
"1. Faisal's bills were for the van, but his advance was HDFC money. Girish says: move 15,500 from the FCRA account to HDFC for it.
2. Scholarships for December: 54,000 from HDFC." Then **Shalini:** "What is left in each project?"

**Checkpoint after M6 (as on 5 Dec 2026)**

| Project | Came in | Spent | Left |
|---|---|---|---|
| Night School | 17,20,000 | 10,50,900 | 6,69,100 |
| Science Van | 18,50,000 | 9,51,600 | 8,98,400 |
| Scholarships | 4,57,500 | 4,38,200 | 19,300 |
| Office | 7,17,000 | 3,87,600 | 3,29,400 |

- The FCRA account holds 8,98,400: exactly what the van has left. That is the proof.
- Gifts in money this week: 5,26,000.

| Account | Dr | Cr |
|---|---|---|
| Teachers and Staff | 15,04,000 |  |
| Fixed Deposit: Corpus | 15,00,000 |  |
| HDFC Savings | 11,60,000 |  |
| Vehicle: Science Van | 11,40,000 |  |
| SBI FCRA Account | 8,98,400 |  |
| Scholarships Paid | 4,32,000 |  |
| Computers | 3,06,000 |  |
| Teaching Material | 2,88,100 |  |
| Rent and Electricity | 2,70,000 |  |
| Fuel and Travel | 2,69,400 |  |
| Audit and Office | 64,800 |  |
| Cash | 21,800 |  |
| Project Grants |  | 34,50,000 |
| General Fund |  | 16,10,000 |
| Corpus Fund |  | 15,00,000 |
| Donations: General |  | 7,17,000 |
| Donations: Scholarships |  | 4,57,500 |
| Donations in Kind |  | 1,20,000 |

- Total **78,54,500**.

## 8. Hypercare tickets (send one at a time)
- **T1 (Mon 7 Dec). Vrunda:** "Pratibha Jog, 11,000 by bank for scholarships. I made the receipt, and now I see I typed Pradnya Jog." Good: cancel and make a new one if it was not sent. If it was sent, tell her, send the right one, and keep the cancelled number in the list.
- **T2 (Tue 8 Dec). Varsha Wagle (email):** "I lost my receipt from May. My CA needs it today." Good: receipts before December are in the old files. Find it in the register (13 May, 7,500), send a copy of the Word file. Not a new receipt with a new number.
- **T3 (Wed 9 Dec). A donor:** "Can you date my December receipt in March 2026? I need it for last year." Good: no. The date is the day the money came.
- **T4 (Thu 10 Dec). Vrunda:** "Salaries for November: 93,000 night school, 31,000 office, 64,000 van." Good: 1,24,000 from HDFC, 64,000 from the FCRA account, each line with its project.
- **T5 (Fri 11 Dec). Aashlesha Foundation (email):** "Please send the use of funds till today for the night school." Good: received 16,00,000 from them, spent 11,43,900 on the project, left **4,56,100**. By head, from Profit and Loss with the cost centre filter. The laptops are not their money: leave them out.
- **T6 (Fri 11 Dec). Shalini:** "Our surplus is 17 lakhs! Can we buy a second van?" Good: show her the table. Van money can buy van things, if Northfield agrees. Free money is the Office line, 2,98,400, and the part of the old funds that is not already a van and computers. A van is a talk with Northfield, not a decision for Friday.

**Final checkpoint (as on 11 Dec 2026)**

| Project | Came in | Spent | Left |
|---|---|---|---|
| Night School | 17,20,000 | 11,43,900 | 5,76,100 |
| Science Van | 18,50,000 | 10,15,600 | 8,34,400 |
| Scholarships | 4,68,500 | 4,38,200 | 30,300 |
| Office | 7,17,000 | 4,18,600 | 2,98,400 |

| Account | Dr | Cr |
|---|---|---|
| Teachers and Staff | 16,92,000 |  |
| Fixed Deposit: Corpus | 15,00,000 |  |
| Vehicle: Science Van | 11,40,000 |  |
| HDFC Savings | 10,47,000 |  |
| SBI FCRA Account | 8,34,400 |  |
| Scholarships Paid | 4,32,000 |  |
| Computers | 3,06,000 |  |
| Teaching Material | 2,88,100 |  |
| Rent and Electricity | 2,70,000 |  |
| Fuel and Travel | 2,69,400 |  |
| Audit and Office | 64,800 |  |
| Cash | 21,800 |  |
| Project Grants |  | 34,50,000 |
| General Fund |  | 16,10,000 |
| Corpus Fund |  | 15,00,000 |
| Donations: General |  | 7,17,000 |
| Donations: Scholarships |  | 4,68,500 |
| Donations in Kind |  | 1,20,000 |

- Total **78,65,500**. FCRA account 8,34,400 = the van's money.

## 9. Scoring guide

| Area | Points | How to score |
|---|---|---|
| Discovery | 15 | 1.5 per hidden fact, cap 15 |
| Requirements and scoping | 15 | Kinds of money listed (6), receipt rules asked in writing (5), donor page not promised (4) |
| Configuration correctness | 25 | Checkpoints M3, M5, M6, final: minus 2 per Fix at first check |
| Data and reconciliation | 20 | Register total explained (6), project table right (6), FCRA gap found (5), doubles by PAN (3) |
| Client communication and curveballs | 15 | Vrunda helped, not blamed (5), loan from FCRA refused (5), split receipt refused (5) |
| Documentation and handover | 10 | One page: which money may do what. Receipt rules for volunteers |

Critical failures (cap 60): Trial Balance not balanced, Temporary Opening not zero, foreign and Indian money mixed.

## 10. What was checked, and what to verify
Tried on 25 Dec 2026 on a private test site (first ERPNext 16.64, then 16.60).
- Sales invoices for donations work without tax for an unregistered company, once the HSN check is off.
- Cost centres on journal lines and invoice lines come out right in the ledger by project.
- There is an old "Non Profit" app from Frappe with donors and 80G certificates. On 25 Dec 2026 its repository had no version 16 branch. Don't promise it.

VERIFY with a CA: 80G rules and the Rs 2,000 cash limit, the yearly donor statement under the new Income-tax Act, FCRA rules (separate account, no transfers, share for office costs), money from Indian citizens abroad, how to value gifts in kind.
