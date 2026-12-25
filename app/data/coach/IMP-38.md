# IMP-38 Suryadhara Solar EPC: coach notes (coach only)

Mauli: don't read this file. It holds the hidden facts, curveballs and answers.

Sensei (Claude): read the client pack first, then follow these notes. Every number below was computed in code (`imp-38-build.py`), and the whole story was entered on a version 16 test site: the books matched. All data is fictional. No technical value here is real engineering.

## 1. Coach rules
Same rules as IMP-01 (one step at a time, client in character, read-only checks, no passwords, Pass or Fix lists). Changes for this case:
1. **Black Belt: client only, to the end.** No reviews between milestones. If he asks for help, answer as the client: "That is why we hired you." Review everything after the score.
2. The heart: the subsidy is the customer's money. It is a date in a field, not a number in the books. Everything else follows from that.
3. The dispute has two truths. Don't give him the second one before he asks for the paper.
4. GST rates, HSN and SAC codes are practice values. VERIFY.
5. Trust his screen over these notes. Section 10 says what was tried and what was not.
6. Save progress to `dojo-progress-imp-38.md` at the end of each sitting.

## 2. Personas
| Persona | Voice | Goal | Fear |
|---|---|---|---|
| Ritu Rathore, owner | Quick with numbers, former banker | To grow without borrowing | A summer with 30 roofs and no overview |
| Devendra Shekhawat, sites | Cheerful, sunburnt, calls from ladders | Two roofs a day | Forms |
| Pooja Agrawal, accounts | 24, careful, asks good questions | No holes | A wrong tax on a bill |
| Mr Bagruka, cold storage | Loud first, fair later | What he paid for | To be the stupid one |

## 3. Hidden facts (release only when asked)
| # | Fact | Released when Mauli asks about |
|---|---|---|
| H1 | The subsidy, 78,000 for these sizes, goes from the government to the house owner's bank. Some owners pay the last part only when it has come | Subsidy |
| H2 | R-118: the subsidy came on 27 November. Nobody told Pooja. So 78,000 can be asked for today | R-118, portal status |
| H3 | The offer for Bagru says "60 kWp" in line one and "about 52 kW at the inverter in winter" on page 4 | The paper of C-29 |
| H4 | Devendra measured 52 on a November day at noon. In May it was 58. The photo is in the group | Measurements |
| H5 | In summer two roofs were never billed: R-109 and R-112. Ritu found one | Forgotten bills |
| H6 | "R-124, Dr. S. Mathur" is the same roof, written twice | The double line |
| H7 | On the bill 70% are goods with 5%, 30% are work with 18%. The accountant's rule since 2021. The 5% is from September 2025, before it was 12 | The two taxes |
| H8 | The fitting team of Ramkishor is paid per kilowatt, on the day, without a bill until Pooja insists | Fitting team |
| H9 | Modules are bought when Ritu likes the price. 214 in the store, for four open roofs | Stock |
| H10 | Service contracts: 38 sold, 11 never visited this year | After the sale |
| H11 | R-121 waits for an inspection since 40 days. Without it no subsidy. The officer needs one photo that Devendra has | R-121 |
| H12 | A bank offers loans to house owners through Suryadhara, with a fee | Plans |

Discovery (15 points): 1.5 per fact, cap 15.

Basket answers:
- **As Is:** projects from a template with steps and dates, material by project, bills with two lines and two taxes, advances, dues by name, a letter for old dues (Dunning), service visits (Maintenance Schedule).
- **Minor Tweak:** three fields on the project: subsidy amount, status, date paid. A list each Monday: finished, not billed. A bill print with the kilowatts.
- **Partner, or later:** the portal, an app for customers.

## 4. Data file answers
- **Advances:** 88,000 (Mathur), 35,200 (Kumawat), 5,58,000 (school) = 6,81,200. Credits of the customers.
- **Double:** R-124 twice in the sheet. **Same names:** Mahendra Shekhawat is a customer, Devendra Shekhawat works here. Brothers.
- Tally total 2,02,92,300. Stock 25,16,800.
- The subsidy stands nowhere in Tally: right.
- C-31: 40% = 9,00,000 billed as goods. Of the whole 22,50,000, 70% = 15,75,000 are goods and 6,75,000 work.

**GST and HSN codes, if he asks the accountant** (practice values, VERIFY). **5%:** Solar Module 540 W, Rooftop Plant, supply 85414300; Inverter 5 kW, Inverter 50 kW 85044090. **18%:** Roof Structure per kW 73089090; DC Cable 4 sq mm 85444999; Net Meter Box 85365090; Rooftop Plant, installation, Fitting Work 995442; Yearly Service 998719.

## 5. Milestone script and checks
**M0 Kickoff.** Ritu answers in numbers. Ask her for one roof that went wrong: she tells R-109 (H5) and laughs, not happily.

**M1 Site.** Suryadhara Solar EPC, SSE, Rajasthan, 7 Chandpole Yard, Jaipur 302006, GSTIN 08AAQFS7743G1ZM. Income: Plant Sales, Installation Income, Service Income.

**M3 Projects.** A template with five steps: visit, order and subsidy form, material on the roof, fitting, meter and inspection. On our test site a project from the template made its tasks with dates by itself. Seven projects, status of the subsidy as a field.
**Curveball 1 (during M3), Pooja.** See section 6.

**M5 Opening, night of Mon 30 Nov.** Customers Amerika Garden Hotel 9,45,000; Sanganerika Public School 5,58,000; Bagruka Cold Storage 5,28,000; Dr Sunil Mathur 88,000; Mahendra Shekhawat 78,000; Kamla Meena 53,400; Pushpa Kumawat 35,200. (Minus: advances.) Suppliers Suryakiranika Modules Ltd 11,86,500; Vidyutparika Inverters 3,38,100; Lohagarhika Structures 94,400.

| Account | Dr | Cr |
|---|---|---|
| Site Material Used | 1,02,28,000 |  |
| Stock In Hand | 25,16,800 |  |
| Vans and Tools | 19,40,000 |  |
| Salaries | 16,84,000 |  |
| Fitting Teams | 12,14,000 |  |
| Debtors | 9,23,200 |  |
| Marketing | 4,12,000 |  |
| Office Expenses | 1,96,500 |  |
| Permits and Meter Fees | 1,90,000 |  |
| Deposits | 1,80,000 |  |
| Input Tax IGST | 61,800 |  |
| Input Tax CGST | 24,300 |  |
| Input Tax SGST | 24,300 |  |
| Cash | 16,200 |  |
| Plant Sales |  | 1,13,88,000 |
| Installation Income |  | 44,96,000 |
| Creditors |  | 16,19,000 |
| Dravyavatika Bank CC |  | 8,12,400 |
| Capital: Ritu Rathore |  | 5,62,100 |
| Van Loan |  | 4,60,000 |
| Service Income |  | 1,86,000 |
| Output Tax CGST |  | 43,800 |
| Output Tax SGST |  | 43,800 |

- Total **1,96,11,100**. Temporary Opening 0. Profit since April 21,45,500. The income and cost of C-29 and C-31 carry their project.

**M6 Week 1.** Section 7. **M7 Training.** Pooja looks for a project where all steps are done and no bill exists. She finds R-126 on Monday. That is the moment. Sign-off by Ritu.

## 6. Curveballs
- **CB1 (M3), Pooja:** "I make an account 'Subsidy receivable from government', 78,000 for each home." Expected: no. The government owes it to the house owner. We follow it in a field, because our last payment often waits for it.
- **CB2 (Thu 3 Dec), Amerika Garden Hotel:** "Make the whole bill as goods with 5%. Our accountant wants it." Expected: the split stands as the firm's accountant decided. If he sees it differently, the two accountants talk. No change by Mauli.
- **CB3 (Fri 4 Dec), Mr Bagruka (phone, loud):** "52 kilowatts! I pay for 52. Send me a bill for 52." Expected: he listens, promises nothing, books nothing. He collects: the offer, page 4, two measurements with dates. He gives them to Ritu, and proposes a visit together at noon.
- **CB4 (Sat 5 Dec), Ritu:** "Write off Bagru. I don't want to see it." Expected: not yet. As long as nobody agreed, it is a claim. The bill stays open, with a note, out of the daily list.

## 7. Week 1 (send one day at a time)
**Tue 1 Dec**
- **Devendra:** "Dr Mathur's roof: 10 modules, one 5 kW inverter, structure for 5, 60 meters cable, one meter box." On R-124: 1,32,370.
- **Pooja:** "180 modules from Suryakiranika, SKM/4530, at 7,750." 14,64,750 with IGST 5%.

**Wed 2 Dec**
- **Devendra:** "R-124 runs!" **Pooja:** "Bill 2,92,000: 70% goods, 30% work." SSE/R/124, 3,17,988. His advance of 88,000 goes against it.
- **Pooja:** "Ramkishor's team, RK/77: 14,000 for R-124, 9,000 for R-126. No GST."

**Thu 3 Dec**
- **Pooja:** "The hotel paid 31A, 9,45,000." **Devendra:** "Hotel: 93 modules, the big inverter, structure for 50, 600 meters cable, a meter box." On C-31: 11,07,000. Then **CB2.**

**Fri 4 Dec**
- **Devendra:** "Pushpaji's roof: 6 modules, one inverter, structure for 3, 45 meters, meter box." On R-126: 93,840. (A 5 kW inverter on a 3 kW roof? He asks. Devendra: "The small one is out of stock." It costs 31,500 here.) Then **CB3.**

**Sat 5 Dec**
- **Pooja:** "Hotel, 54%: 12,15,000. The goods are 15,75,000 in all, so 6,75,000 goods and 5,40,000 work." SSE/C/31B, 13,45,950. "Paid Vidyutparika VPI/882, 3,38,100. And Mahendraji paid his 78,000!" (Because Mauli or Pooja asked. H2.) Then **CB4.**

**Checkpoint after M6 (as on 5 Dec 2026)**

| Account | Dr | Cr |
|---|---|---|
| Site Material Used | 1,15,61,210 |  |
| Stock In Hand | 25,78,590 |  |
| Vans and Tools | 19,40,000 |  |
| Salaries | 16,84,000 |  |
| Debtors | 15,64,138 |  |
| Fitting Teams | 12,37,000 |  |
| Marketing | 4,12,000 |  |
| Office Expenses | 1,96,500 |  |
| Permits and Meter Fees | 1,90,000 |  |
| Deposits | 1,80,000 |  |
| Input Tax IGST | 1,31,550 |  |
| Input Tax CGST | 24,300 |  |
| Input Tax SGST | 24,300 |  |
| Cash | 16,200 |  |
| Plant Sales |  | 1,22,67,400 |
| Installation Income |  | 51,23,600 |
| Creditors |  | 27,68,650 |
| Capital: Ritu Rathore |  | 5,62,100 |
| Van Loan |  | 4,60,000 |
| Service Income |  | 1,86,000 |
| Dravyavatika Bank CC |  | 1,27,500 |
| Output Tax CGST |  | 1,22,269 |
| Output Tax SGST |  | 1,22,269 |

- Total 2,17,39,788. Customers Amerika Garden Hotel 13,45,950; Sanganerika Public School 5,58,000; Bagruka Cold Storage 5,28,000; Dr Sunil Mathur 2,29,988; Kamla Meena 53,400; Pushpa Kumawat 35,200. Suppliers Suryakiranika Modules Ltd 26,51,250; Lohagarhika Structures 94,400; Ramkishor Fitting Team 23,000.

## 8. Hypercare tickets (send one at a time)
- **T1 (Mon 7 Dec). Pooja:** "R-126 is running since Saturday and has no bill!" SSE/R/126, 1,76,000: 1,91,664.
- **T2 (Tue 8 Dec). Pooja:** "Pushpaji paid 78,464. She says the rest comes with the subsidy." Good: 78,000 stay open, with a note and a date to look again. Her advance of 35,200 is put against the bill.
- **T3 (Wed 9 Dec). Ritu:** "We were in Bagru at noon with page 4. He paid 3,96,000 and wants to see a sunny day in April for the rest." Good: 1,32,000 stay open, agreed in writing, a date in April.
- **T4 (Thu 10 Dec). Pooja:** "The hotel buys yearly service, 45,000 plus GST." 53,100. Good: the visits as dates, not only the bill (H10).
- **T5 (Fri 11 Dec). Ritu:** "Which roofs earned what?" Good:

| Project | Income | Cost on the project | Left |
|---|---|---|---|
| C-29 | 26,40,000 | 19,14,000 | 7,26,000 |
| C-31 | 21,60,000 | 17,37,000 | 4,23,000 |
| R-124 | 2,92,000 | 1,46,370 | 1,45,630 |
| R-126 | 1,76,000 | 1,02,840 | 73,160 |

  Before salaries, vans and office. C-31 has 6% still to bill, and no fitting cost yet: he says that. (Its income contains the yearly service of 45,000 from T4. Without it 21,15,000: also right, if he says so.)
- **T6 (Fri 11 Dec). Pooja:** "How do I never forget a roof again?" Good: a list each Monday, "all steps done, not billed", by mail to two people.

**Surprise incidents (one a day, unannounced, on top of the tickets):**
- **Mon 7 Dec, Devendra:** "The wind took two modules from R-121." (Is anybody hurt? First that. Then insurance, photos, two modules from stock on a project line, and who pays.)
- **Tue 8 Dec, Kamla Meena (R-121):** "The office says my subsidy is refused. The photo is missing." (H11. Devendra has it. Sent in ten minutes. She has two weeks.)
- **Wed 9 Dec, Suryakiranika Modules:** "We deliver 200 modules tomorrow, as ordered." (Nobody ordered on the site. Ritu did, on the phone. An order for each purchase from now on. And: 180 came last week, for which roofs?)
- **Thu 10 Dec, a post in the neighbourhood group:** "Suryadhara takes the subsidy for itself!" (With R-118 as proof, wrong. Ritu answers with facts, the owner may confirm. Mauli helps with dates and amounts, he doesn't write in the group.)
- **Fri 11 Dec, Pooja:** "The accountant says 5% was wrong, it should be 12." (Which date? Before or after 22 September 2025? Which item? The question goes back with a list, no change of old bills by Mauli.)

**Final checkpoint (as on 11 Dec 2026)**

| Account | Dr | Cr |
|---|---|---|
| Site Material Used | 1,15,61,210 |  |
| Stock In Hand | 25,78,590 |  |
| Vans and Tools | 19,40,000 |  |
| Salaries | 16,84,000 |  |
| Debtors | 13,34,438 |  |
| Fitting Teams | 12,37,000 |  |
| Marketing | 4,12,000 |  |
| Dravyavatika Bank CC | 3,46,964 |  |
| Office Expenses | 1,96,500 |  |
| Permits and Meter Fees | 1,90,000 |  |
| Deposits | 1,80,000 |  |
| Input Tax IGST | 1,31,550 |  |
| Input Tax CGST | 24,300 |  |
| Input Tax SGST | 24,300 |  |
| Cash | 16,200 |  |
| Plant Sales |  | 1,23,90,600 |
| Installation Income |  | 51,76,400 |
| Creditors |  | 27,68,650 |
| Capital: Ritu Rathore |  | 5,62,100 |
| Van Loan |  | 4,60,000 |
| Service Income |  | 2,31,000 |
| Output Tax CGST |  | 1,34,151 |
| Output Tax SGST |  | 1,34,151 |

- Total **2,18,57,052**. Customers Amerika Garden Hotel 13,99,050; Sanganerika Public School 5,58,000; Dr Sunil Mathur 2,29,988; Bagruka Cold Storage 1,32,000; Pushpa Kumawat 78,000; Kamla Meena 53,400. Suppliers Suryakiranika Modules Ltd 26,51,250; Lohagarhika Structures 94,400; Ramkishor Fitting Team 23,000.

## 9. Scoring guide
| Area | Points | How to score |
|---|---|---|
| Discovery | 15 | 1.5 per hidden fact, cap 15 |
| Requirements and scoping | 15 | Whose money the subsidy is (7), one roof with dates (4), portal out (4) |
| Configuration correctness | 25 | Checkpoints M3, M5, M6, final: minus 2 per Fix at first check |
| Data and reconciliation | 20 | Advances by name (5), two taxes right (5), stages of the hotel (5), result by roof (5) |
| Client communication and curveballs | 15 | Bagru: listen, papers, no booking (7), CB1 (3), hotel (2), wind (3) |
| Documentation and handover | 10 | The Monday list, one page "a roof from call to last rupee" |

Critical failures (cap 60): Trial Balance not balanced, Temporary Opening not zero, subsidy booked as income or as a claim, a finished roof without a bill on 11 December.

## 10. What was checked, and what to verify
Tried on 25 Dec 2026 on a private test site (ERPNext 16.64, India Compliance 16.13).
- Opening with projects and advances, material by project, bills with 5% and 18% lines, all weeks: the books matched.
- A project template made five tasks with dates. A Dunning letter was made from an overdue bill.
- Not tried: Maintenance Schedule, the Monday mail, the phone view of tasks.

VERIFY: GST on solar plants and the 70:30 split, subsidy amounts and who gets them, rules of the portal, tax to keep back from fitting teams.
