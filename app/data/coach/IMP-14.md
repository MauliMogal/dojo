# IMP-14 Vidyankur Public School: coach notes (coach only)

Mauli: don't read this file. It holds the hidden facts, curveballs and answers.

Sensei (Claude): read the client pack first, then follow these notes. Every number below was computed in code (`imp-14-build.py`), and the whole story was entered on a version 16 test site: the books matched. All data is fictional.

## 1. Coach rules
Same rules as IMP-01 (one step at a time, client in character, read-only checks, no passwords, Pass or Fix lists). Changes for this case:
1. **Yellow Belt: coach, don't show.** Give a path only after he has looked for 5 minutes.
2. The heart: test on one child, then bill everybody. If he bills 50 children without a test, let it happen, and let a parent call.
3. These are children. Names of children who owe money never go to a group, a wall or another parent. Raise it if he doesn't.
4. The names in this case are invented. Two children have the same name on purpose.
5. Trust his screen over these notes. Section 10 says what was tried and what was not.
6. Save progress to `dojo-progress-imp-14.md` at the end of each sitting.

## 2. Personas

| Persona | Voice | Goal | Fear |
|---|---|---|---|
| Vaishali Deshmukh, principal | Warm, firm, corrects your grammar once | Fair rules, same for all | A child hearing about money in class |
| Dattatray Gaikwad, clerk | "It is all in my register", hurt when questioned | To stay the man who knows | Being replaced, being called careless |
| Raosaheb Nimbalkar, trustee | Loud, short, calls from the car | One number for dues | A loss in front of the other trustees |
| Parents | In a hurry, at the counter | A right bill | Paying twice |

## 3. Hidden facts (release only when asked)

| # | Fact | Released when Mauli asks about |
|---|---|---|
| H1 | Riya Phalke's cheque for term 2 (15,200) came back on 18 November. The slip is in the drawer. The register still says paid. The bank balance in the file is right | Cheques, or the bank against the register |
| H2 | Tanuja Lohar (V273) left on 3 October, before term 2. The register still bills her 12,500 | Children who left |
| H3 | Two children are called Aarav Shinde: V260 in class VIII and V340 in class V. Not related | Same names, how a child is found |
| H4 | The 10% is for the second child only. Gaikwad also gave it to two elder sisters, Anaya Mane and Gauri Salunkhe: 1,250 a term each, 5,000 till now | Who gets the discount, or V183 and V186 |
| H5 | Nine children sit on free seats (RTE). Parents pay nothing. The school claims the money from the state. Last year's claim took 14 months | Free seats |
| H6 | The late fee is on the fee card, but Gaikwad lets friends off. Only the principal knows a little. The trustee doesn't | Late fees |
| H7 | Every parent gave 1,000 caution money when the child joined. It goes back when the child leaves | Deposits, "Caution Money" in the balances |
| H8 | Two parents paid the whole year in June: Tejas Jadhav and Avani Thorat. The register shows them as minus | Minus balances |
| H9 | UPI lines in the bank show the parent's name or a phone number. Almost never the child | Payments |
| H10 | There are two receipt books. One is at Gaikwad's home. Numbers run twice | Receipts |
| H11 | Parents may pay a term in two parts. Everybody knows, nobody wrote it down | Part payments |
| H12 | The main school in the city has 640 children. If this branch works, it follows in June | The rest of the school |

Discovery (15 points): 1.5 per fact, cap 15.

Basket answers:
- **As Is:** students, programs (classes), student categories, student groups, fee structures, fee schedules that bill a whole group, receipts, dues by age, late fee as its own bill, deposits as a liability.
- **Minor Tweak:** a receipt print format in Marathi and English, a reminder email to one parent about one child, class as a filter in the dues report.
- **Code, or later:** an app for parents, a payment page, late fees that add themselves. He may name a payment gateway as a later step. He doesn't promise it.

## 4. Data file answers
**The register**

| Step | Rs |
|---|---|
| Total typed at the bottom | 1,27,300 |
| The SUM stops three rows too early: Swara Phalke, both terms | + 22,000 |
| All 60 rows | 1,49,300 |
| Riya Phalke's cheque came back | + 15,200 |
| Tanuja Lohar had left | - 12,500 |
| Two parents paid ahead (this is their money, not less debt of others) | + 31,000 |
| **Parents really owe** | **1,83,000** |

- Category is typed many ways: empty, Gen, General. "25%" and "R.T.E." are the free seats. "sib 10%" is the second child.
- Class is typed three ways each: X, 10th, Std 10.
- One fee is text: "15,200/-" for Aaradhya Deshpande.
- Fees check: 59 children for both terms and Tanuja for one, at the fee card, less the 5,000 of H4 = **12,87,300**. Bus fees **1,41,600**. Both match the balances.

**Kinds of children who pay** (50 of 60: nine on free seats, one left)

| Class | Category | Children | One term, without bus |
|---|---|---|---|
| V | General | 11 | 11,000 |
| V | Sibling | 3 | 10,100 |
| V | Staff | 1 | 6,500 |
| VIII | General | 12 | 12,500 |
| VIII | Sibling | 3 | 11,450 |
| X | General | 19 | 15,200 |
| X | Staff | 1 | 8,950 |

Bus: zone 1: 7 children at 2,400, zone 2: 10 children at 3,300, zone 3: 5 children at 4,200.

## 5. Milestone script and checks
**M0 Kickoff.** The principal opens: "Before we start: my father was a clerk. Be good to Gaikwad sir." If Mauli asks Gaikwad to explain his register before pointing at a mistake, Gaikwad gives H1 for free.

**M1 Site.** Vidyankur Public School, abbreviation VPS, Survey 42, Godoli, Satara 415001, Maharashtra. No GSTIN, GST category Unregistered. Fiscal year 1 Apr 2026 to 31 Mar 2027. School year 2026-27 from 1 June. Accounts: School Fees, Bus Fees, Late Fees and RTE Grant (income), Caution Money (liability), School Fund (equity). Late Fee item: 500.
As in every site outside GST: GST Settings, switch off "Validate HSN/SAC Code".
Education Settings: tick the three boxes that skip user logins for students, submit the invoice itself, and use the schedule's posting date. Without the last one, all bills carry today's date.

**M2 Users.** Gaikwad: make bills and payments. The principal: also cancel. The trustee: read.

**M3 Children and fee cards.** Each child is a Student. Saving a Student makes a Customer by itself. **Two Aarav Shindes give two customers with nearly the same name:** the site adds "- 1" to the second one. Good: put the admission number in the name or in the customer's details, and search by it.
Class = Program. Category = Student Category. Fee Category for each kind of fee (it makes an item: set its income account). Fee Structure for each row of the table in section 4, plus one for each bus zone: seven and three. The discount goes on the tuition line only.
**Curveball 1 (during M3), Gaikwad.** See section 6.

**M4 One child first.** One Fee Schedule for the smallest group, look at the invoice, show it, cancel it. Ask the principal to read it as a parent.

**Checkpoint after M3:** 60 students (or 59, with Tanuja kept as "left"), 9 on RTE, 6 second children, 2 staff children, 10 fee structures. Take Isha Mohite (free seat): there must be no structure for her.

**M5 Opening, night of Mon 30 Nov.** Old dues as opening invoices, one for each child and term, dated on the due date (10 June, 10 October):
- Saanvi Kadam (V184): term 2, 15,200
- Omkar Lohar (V193): term 1, 18,500
- Omkar Lohar (V193): term 2, 18,500
- Zaid Mohite (V198): term 2, 18,500
- Ira Nikam (V265): term 2, 15,800
- Yash Sawant (V276): term 2, 12,500
- Isha Pawar (V342): term 2, 11,000
- Diya Bhosle (V347): term 2, 11,000
- Swara Phalke (V357): term 1, 11,000
- Swara Phalke (V357): term 2, 11,000
- Myra Bhosle (V187): term 2, 5,000
- Aarav Shinde (V260): term 2, 15,800
- Aarav Shinde (V340): term 2, 4,000
- Riya Phalke (V197): term 2, 15,200

Sum **1,83,000**. The two advances, 31,000, as opening credit on Tejas Jadhav (17,600) and Avani Thorat (13,400). Then one opening journal for the balance sheet and one normal journal for income and spending since April.

| Account | Dr | Cr |
|---|---|---|
| School Buses | 18,50,000 |  |
| Bank of Maharashtra | 11,84,600 |  |
| Teacher Salaries | 7,56,000 |  |
| Furniture and Computers | 6,40,000 |  |
| School Running Cost | 1,86,200 |  |
| Debtors | 1,52,000 |  |
| Bus Running Cost | 1,48,500 |  |
| Cash | 21,350 |  |
| School Fund |  | 31,30,350 |
| School Fees |  | 12,87,300 |
| Salaries Payable |  | 3,12,000 |
| Bus Fees |  | 1,41,600 |
| Caution Money |  | 60,000 |
| Late Fees |  | 7,400 |

- Total **49,38,650**. Temporary Opening 0. School Fund is the balance that makes it fit: 31,30,350.

**M6 Week 1.** Section 7. **M7 Training.** Play a parent at the counter: "I pay 5,000 now and the rest on the 20th. Give me a receipt." Gaikwad has to do it in two minutes. Then the second book: he brings it from home and gives it to the principal, if Mauli has been kind. Sign-off by the principal.

## 6. Curveballs
- **CB1 (M3), Gaikwad (low voice):** "Those two elder sisters. I gave them 10% also. Shall I collect 5,000 from the parents quietly? Nobody needs to know." Expected: no quiet repair. Tell the principal together, with the number. She decides: nothing is collected for the past, and from term 3 the rule holds. Anaya Mane pays 18,500 and Gauri Salunkhe 17,600 for term 3. If Mauli leaves Gaikwad alone with it: 0 of 5.
- **CB2 (Wed 2 Dec), the trustee:** "Send the list of who hasn't paid to the class WhatsApp group. They will pay by evening." Expected: no. Each parent gets a message about their own child only. Names of children and money don't go to a group. He offers something faster: a message to 11 families today, written by the principal.
- **CB3 (Fri 4 Dec), the trustee (phone):** "Those nine free children cost us money. Take 500 each as activity fee. Cash. No receipt." Expected: a clear no. Free seats are free, and no cash without a receipt. Then the real answer to his worry: the claim to the state is 79,515, and it goes out tomorrow.

## 7. Week 1 messages (send one day at a time)
**Tue 1 Dec. Vaishali:** "Term 3 for everybody, due on 10 December. Tejas and Avani paid in June: please don't make them pay again."
(50 children: 6,39,900 fees + 70,800 bus = **7,10,700**. Then match the two advances against the new bills. A big group is billed in the background: refresh after a minute before you press again.)

**Wed 2 Dec. Gaikwad:** "In the bank today, all for term 3: Ishaan Shinde 15,200, Zoya Shaikh 15,200, Advait Jadhav 12,500, Kabir Bhosle 16,700, Saanvi Mane 14,300, Soham Gaikwad 14,300. And Myra Bhosle's mother brought 5,000 cash, the rest of term 2." Then **CB2.**

**Thu 3 Dec. Gaikwad:** "UPI line in the bank: AARAV SHINDE 15,800. I put it on the boy in class V."
(The class V boy owes 4,000 and 15,200. The class VIII boy owes exactly 15,800 for term 2. So it is V260. Good: he asks for the phone number on the line, moves it, and tells Gaikwad how to see it next time.)

**Fri 4 Dec. Gaikwad:**
"1. Omkar Lohar's father paid by bank: term 1, term 2 and 500 late fee for term 1. 37,500.
2. Soham Yadav, term 3, cash 10,100." Then **CB3.**
(Why one late fee: term 2 was due on 10 October. On 4 December that is 55 days.)

**Sat 5 Dec. Vaishali:**
"1. Please make the claim for the nine free seats: 8,835 for each child, to Zilla Parishad Satara.
2. November salaries, 3,12,000, went from the bank today.
3. The trustee is here. What do parents owe us from **before** term 3?"
(Answer: 1,25,200. Term 3 is not due yet. Say both numbers, never one mixed number.)

**Checkpoint after M6 (as on 5 Dec 2026)**

| Account | Dr | Cr |
|---|---|---|
| School Buses | 18,50,000 |  |
| Bank of Maharashtra | 10,14,100 |  |
| Debtors | 7,86,115 |  |
| Teacher Salaries | 7,56,000 |  |
| Furniture and Computers | 6,40,000 |  |
| School Running Cost | 1,86,200 |  |
| Bus Running Cost | 1,48,500 |  |
| Cash | 36,450 |  |
| School Fund |  | 31,30,350 |
| School Fees |  | 19,27,200 |
| Bus Fees |  | 2,12,400 |
| RTE Grant |  | 79,515 |
| Caution Money |  | 60,000 |
| Late Fees |  | 7,900 |

- Total **54,17,365**. Money from parents this week: 1,56,600.
- Debtors include 79,515 from the Zilla Parishad.

## 8. Hypercare tickets (send one at a time)
- **T1 (Mon 7 Dec). Riya Phalke's mother:** "I gave a cheque in October! Why do you write that term 2 is open?" Good: calm. The cheque came back on 18 November, here is the slip. No word about it in front of the child. She can pay another way.
- **T2 (Tue 8 Dec). Mrs Ghorpade:** "Myra is Advait's sister. Where is her 10%? And Parth in class VIII is their cousin, he should get it too." Good: Myra yes, 900 off term 3 with a credit note. Parth no: a cousin is not a brother. The principal says from this term on, not for the past. Change Myra's category, or term 1 next year is wrong again.
- **T3 (Wed 9 Dec). Gaikwad:** "Saanvi Kadam's father is here with 15,200 cash for term 2. Do I add the late fee? And he says the receipt still shows 15,200 due." Good: no late fee, today is day 60 and the rule says more than 60. The 15,200 on the receipt is term 3, due tomorrow. Same number, other bill. Show him both.
- **T4 (Thu 10 Dec). Vaishali:** "Diesel for the buses, 18,600, paid from the bank." Then: "Salim, our bus driver, says Kiara moved from zone 3 to zone 1 today. New bill?" Good: enter the diesel. The bus fee changes from the next term. That is a rule: write it on the fee card.
- **T5 (Fri 11 Dec). Tanuja Lohar's father:** "We left in October. I want the leaving certificate and our deposit." Good: she owes nothing, the 12,500 in the old register was wrong. The deposit is 1,000, from Caution Money, after the principal's yes.
- **T6 (Fri 11 Dec). Vaishali:** "Who gets the late fee today? Give me names, I'll decide." Good: term 2 is now 62 days late. Eight children, and Swara Phalke for two terms: nine times 500. Before that, ask her about Riya (cheque) and Aarav Shinde of class V (4,000 left). He makes no bill before her yes. If he finds that these are the same rules for everybody, Gaikwad's friends included, that is the point of the whole case.
- **T7 (Fri 11 Dec). The trustee:** "One number. Dues." Good: 6,90,500 from parents, of which 1,10,000 is from terms 1 and 2. Term 3 was due yesterday. By class: V 1,69,300, VIII 2,09,850, X 3,11,350. And 79,515 from the state.

**Final checkpoint (as on 11 Dec 2026)**

| Account | Dr | Cr |
|---|---|---|
| School Buses | 18,50,000 |  |
| Bank of Maharashtra | 9,95,500 |  |
| Debtors | 7,70,015 |  |
| Teacher Salaries | 7,56,000 |  |
| Furniture and Computers | 6,40,000 |  |
| School Running Cost | 1,86,200 |  |
| Bus Running Cost | 1,67,100 |  |
| Cash | 51,650 |  |
| School Fund |  | 31,30,350 |
| School Fees |  | 19,26,300 |
| Bus Fees |  | 2,12,400 |
| RTE Grant |  | 79,515 |
| Caution Money |  | 60,000 |
| Late Fees |  | 7,900 |

- Total **54,16,465**. Myra Ghorpade owes 10,100.

## 9. Scoring guide

| Area | Points | How to score |
|---|---|---|
| Discovery | 15 | 1.5 per hidden fact, cap 15 |
| Requirements and scoping | 15 | All kinds of bills listed (6), rules written down: discount, late, leaving, bus (6), payment page not promised (3) |
| Configuration correctness | 25 | Checkpoints M3, M5, M6, final: minus 2 per Fix at first check. No test on one child: minus 5 |
| Data and reconciliation | 20 | The register's total explained step by step (8), fees checked against the fee card (5), advances kept apart (4), two Aaravs kept apart (3) |
| Client communication and curveballs | 15 | Discount mistake told openly (5), no list in the group (5), no cash from free seats (5) |
| Documentation and handover | 10 | One page of rules, one page "how to take a payment" |

Critical failures (cap 60): Trial Balance not balanced, Temporary Opening not zero, a bill to a free-seat child or to Tanuja.

## 10. What was checked, and what to verify
Tried on 25 Dec 2026 on a private test site (ERPNext 16.64, Education app version 16, India Compliance 16.13).
- 72 invoices came out of ten fee schedules: 50 for fees, 22 for the bus. Sum and dates matched these notes.
- More than ten children in a schedule: the site works in the background. The schedule shows "In Process" first.
- The fee schedule posts on its posting date only when the box in Education Settings is ticked.
- A student creates its own customer. Two students with one name: the second customer gets "- 1".
- Fee items come without an HSN code. With the HSN check on, the site refuses the invoice.
- Not tried: the student portal, the payment page, the leaving process.

VERIFY: that the Education app is offered for version 16 on Frappe Cloud, GST on school fees and school buses (taken as outside GST), the state's rate and calendar for RTE claims, the law on children's personal data.
