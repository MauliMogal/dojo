# IMP-11 Saptak Digital Agency: coach notes (coach only)

Mauli: don't read this file. It holds the hidden facts, curveballs and answers.

Sensei (Claude): read the client pack first, then follow these notes. Every number below was computed in code (`imp-11-build.py`). All data is fictional. Exchange rates are made up.

## 1. Coach rules
Same rules as IMP-01 (one step at a time, client in character, read-only checks, no passwords, Pass or Fix lists). Changes for this case:
1. **Yellow Belt: coach, don't show.** The two hard spots are dollars at cutover (M5) and the payment on Friday. For both, let him write the entry on paper first: what comes in, what goes out, what is left over.
2. There is no stock. If he sets up warehouses and items with stock, ask: "What will they count on Sunday?"
3. The case is won or lost on one report: profit by project. Ask for it in week 1 and at the end.
4. Trust his screen over these notes. Section 10 lists what was read in the source code and what was not.
5. Save progress to `dojo-progress-imp-11.md` at the end of each sitting.

## 2. Personas
| Persona | Voice | Goal | Fear |
|---|---|---|---|
| Rucha Phadke, partner | Quick, visual, a little allergic to process | Team stays creative | Designers leaving because of forms |
| Neeraj Kamat, partner, champion | Structured, spreadsheets, late at night | Profit by client | Finding out they work for free |
| Devika Rane, project manager | Dry humour, exact | True hours | Being the police |
| CA Sagar Bhide | Calm, asks for papers | Exports and TDS that stand in a check | A missing LUT |

## 3. Hidden facts (release only when asked)
| # | Fact | Released when Mauli asks about |
|---|---|---|
| H1 | "Retainer" means two things. For Rucha it is Tejasvini's monthly fee. In Zoho a "retainer invoice" is an advance: Northlake paid USD 1,000 | Retainers, monthly fees, advances |
| H2 | Zoho sends Tejasvini's invoice by itself on the 1st of every month. Nobody has switched it off | What runs by itself in Zoho |
| H3 | Foreign clients get invoices without GST. Sagar has the LUT for this year. Neeraj has never put its number on an invoice. If asked, Sagar sends it: AD270326004512K (made up) | GST on foreign invoices, the paper |
| H4 | Nilparna and Vanraji cut 10% TDS on the amount before GST. Tejasvini and Kalashri don't. Saptak must cut 10% from Mihir: he crossed the yearly limit in summer. His open 18,000 for November is after TDS, and Sagar already paid that TDS | TDS |
| H5 | Sparshika Salon is inactive, but still owes Rs 11,800 from last December. Rucha: "She is a friend. She will pay" | Old clients, inactive |
| H6 | "Tejasvini Foods (new)" was made by mistake. "Test customer" too | The two names, the test line |
| H7 | An hour costs them Rs 450 (Omkar) and Rs 600 (Tanya). Rucha doesn't want the team to see this | Cost of an hour, who may see it |
| H8 | The bank keeps about Rs 1,000 on every dollar payment | Dollars, bank charges |
| H9 | The website phase 2 invoice in Zoho is a draft because phase 2 is not delivered | The draft |
| H10 | Vanraji's void invoice was a mistake, replaced by nothing | The void |
| H11 | Devika's sheet has hours for only two of the five projects. For the others "we just work" | Hours, projects |
| H12 | Neeraj wants one page on Monday morning: hours, billed, cost, left, for every client | Reports |

Discovery (15 points): 1.5 per fact, cap 15.

Basket answers:
- **As Is:** projects, tasks, timesheets with a cost and a price per hour, invoice from a timesheet, dollar invoices, a subscription for the monthly fee, advances, TDS cut by customers and cut from vendors, profit by project, a Monday email with that report.
- **Minor Tweak:** the LUT line on the foreign invoice (India Compliance has a place for the LUT number on the Company: look there first); hide the cost of an hour from the team; an invoice design with their fonts.
- **Code, or later:** a client portal with live hours; a timer in the browser (check what the site offers before saying no).
- **Say it plainly:** hours work only if people write them the same day.

## 4. Data file answers
**Invoices**
- V1: The file has one row per **line**, not per invoice. INV-000412 and INV-000441 have two lines, so their balance is there twice.
- V2: INV-000443 is Void and INV-000444 is Draft. Nobody owes them. They still show a balance.
- V3: INV-000441 is in dollars. 3,000 is not Rs 3,000. At 89.00 it is Rs 2,67,000.
- V4: INV-000298 is from December 2025, before this fiscal year. The site needs the year 2025-2026 for it.
- V5: The Balance column adds up to **6,14,300**. The bridge to **6,50,800**: - 77,000 (412 twice) - 3,000 (441 twice) - 59,000 (void) - 88,500 (draft) - 3,000 + 2,67,000 (dollars into rupees).

**Contacts**
- C1: "Tejasvini Foods (new)" and "Test customer": leave out (H6). Zephyrine Cafe: inactive, nothing owed, leave out or ask.
- C2: Sparshika is inactive but must come over (H5).
- C3: Nilparna's place says MH, but the GSTIN starts with 29 and the city is Bengaluru: Karnataka, IGST.
- C4: Maplewick and Northlake: GST category Overseas, currency USD.
- C5: Kalashri has no GSTIN: unregistered, Maharashtra.

**Items**
- S1: "Social media, monthly" is there twice, once without SAC. One service: 998365.
- S2: Festive campaign has no SAC. He proposes 998365 or 998361, Sagar confirms.
- S3: They are services: no stock. SAC codes and 18% are practice values. VERIFY.

**Trial balance and lists**
- B1: Zoho's total is **19,10,600**. In ERPNext the total is **18,21,100**. The difference is 89,500: Northlake's advance. Zoho shows it as a liability of its own. ERPNext shows it as a minus on the customer.
- B2: The recurring invoice (H2). This is the trap for Tuesday.
- B3: Receivables 6,50,800 match the dashboard.

**GSTINs:** Saptak Digital Agency LLP 27AEOFS4172N1Z8; Tejasvini Foods Pvt Ltd 27AAJCT5083L1ZQ; Nilparna Realty LLP 29AAPFN2916C1Z7; Vanraji Resorts Pvt Ltd 30AAICV7740R1ZQ; Sparshika Salon 27DLMPS3851T1ZV; Chitrapat Studio Rentals 27BXAPC6627J1ZH. Mihir Sathe: unregistered.

**Masters after cleaning:** 7 customers (Tejasvini, Nilparna, Vanraji, Kalashri, Maplewick, Northlake, Sparshika), 2 suppliers, 8 services (without the double), 5 projects, 3 employees with timesheets, Mihir as a supplier.

## 5. Milestone script and checks
**M0 Kickoff.** Rucha and Neeraj finish each other's sentences, and disagree. Mauli should hear it: she fears forms, he needs numbers. The good answer: hours only on billable work, one minute a day, and the first Monday page after one week.

**M1 Site.** Saptak Digital Agency LLP, abbreviation SDA, India, INR, fiscal year 1 Apr 2026 to 31 Mar 2027 and 2025-2026 added. Address: 402 Baner Road, Pune 411045, Maharashtra. GSTIN 27AEOFS4172N1Z8. If he asks, the client sends both. A receivable account in USD ("Debtors USD") for the two foreign clients. An equity account "Profit till 30 Nov 2026" or Retained Earnings. Partner capital in two accounts. In GST Settings: switch on overseas transactions. If he forgets, the first dollar bill stops with "GST Category cannot be set to Overseas since it is disabled in GST Settings".

**M2 Users, team, rates.** Employees Omkar, Tanya, Devika. Activity types (Design, Development). Activity cost: cost 450 and 600, price USD 35 an hour for Maplewick (set on the project or on the timesheet). The team sees its own timesheets, not the cost.

**M3 Masters.** Customers with currency and GST category. Services with SAC. Item tax 18%.
**Curveball 1 (during M3), Devika.** See section 6.

**Checkpoint after M3**
- 7 customers, 2 of them Overseas in USD. Nilparna in Karnataka, Vanraji in Goa. 2 suppliers.
- 8 services, not stock items, all with SAC.
- 5 projects linked to their customers.
- Cleaning log with V1 to V5, C1 to C5, S1 to S3, B1 to B3.

**M4 Dry run.** One hour on a test project, invoice from the timesheet, then all cancelled. One USD invoice print: no GST, LUT line, dollars and rupees right.

**M5 Cutover, night of Mon 30 Nov.**
1. Five opening bills in rupees: 3,83,800.
2. One opening bill in dollars: USD 3,000 at **89.00**. The site takes the rate from Currency Exchange for that date, or from the internet. So first store the rate 89.00 for 10 Nov, or fix the rate on the draft. If it comes in at another rate, the opening doesn't match Zoho.
3. Two vendor bills: 47,500.
4. One Opening Journal Entry: bank, cash, TDS, deposit, laptops, GST, capital, Northlake's advance USD 1,000 at 89.50 (89,500) as a credit on Debtors USD, and the profit till 30 Nov, **8,86,300**, in one line. (Sagar agrees. Mauli should ask.)

| Account | Dr | Cr |
|---|---|---|
| HDFC Current Account | 6,84,500 |  |
| Debtors | 3,83,800 |  |
| Laptops and Cameras | 3,20,000 |  |
| Security Deposit: office | 1,80,000 |  |
| Debtors USD | 1,77,500 |  |
| TDS Receivable | 48,600 |  |
| Input Tax CGST | 11,250 |  |
| Input Tax SGST | 11,250 |  |
| Cash | 4,200 |  |
| Profit till 30 Nov 2026 |  | 8,86,300 |
| Capital: Rucha |  | 4,00,000 |
| Capital: Neeraj |  | 4,00,000 |
| Creditors |  | 47,500 |
| Output Tax CGST |  | 34,200 |
| Output Tax SGST |  | 34,200 |
| Output Tax IGST |  | 18,900 |

- Total **18,21,100**. Temporary Opening 0.
- Receivable by client: Maplewick Studio Inc 2,67,000; Vanraji Resorts Pvt Ltd 2,36,000; Nilparna Realty LLP 77,000; Tejasvini Foods Pvt Ltd 35,400; Kalashri Academy 23,600; Sparshika Salon 11,800. Northlake 89,500 in advance. Payable: Chitrapat Studio Rentals 29,500; Mihir Sathe 18,000.

**M6 Week 1.** Section 7, one day at a time.

**M7 Training.** Play Devika: "It is Friday, 6 pm. Omkar and Tanya have not written hours. What do I click?" (A list or report of missing timesheets, or a reminder.) Then: "Omkar worked 3 hours on two projects. One line or two?" Then Neeraj: "Show me the Monday page." (Project profitability or a report he saved.) Each explains one flow back. Sign-off by Neeraj.

**M8 Hypercare.** Section 8. **M9 Retrospective.** Score, then teach-back.

## 6. Curveballs
- **CB1 (M3), Devika:** "Hours every day? They are designers. We will fill it on Friday from memory." Expected: no lecture. Ask her: "Can you say what you did on Tuesday at 3?" Then make it small: only billable projects, one line a day, on the phone. After one week, show the team one number that helps them (for example: who needs help). She agrees to try one week.
- **CB2 (Tue 1 Dec, 11 am), Tejasvini's accountant (email):** "We received two invoices for December: INV-000451 from Zoho at 6 am and one from your new system. Which one is right?" (H2.) Expected: call or write at once, say sorry, say which one counts: the ERPNext one. Void INV-000451 in Zoho, stop the recurring profile, and check for others. Then add a line to his checklist. If he found H2 before and switched it off, skip this and praise him.
- **CB3 (Fri 4 Dec), Neeraj:** "Maplewick says they sent the full 3,000 dollars. The bank shows Rs 2,69,600. Your system says they owe Rs 2,67,000. So are we rich or poor?" Expected: three numbers. The dollars were worth 2,67,000 on the bill's day and **2,70,600** on the day they came (90.20): a gain of **3,600**. The bank kept 1,000. So 2,69,600. Maplewick owes nothing. **On the site:** he types 2,69,600 as received, as on the bank statement, with the rate 90.20. The site then puts the missing 1,000 into Exchange Gain/Loss by itself, and puts that row back if he changes it. So he moves it with one journal: Bank Charges 1,000 debit, Exchange Gain/Loss 1,000 credit. If he adds a Bank Charges row to the payment instead, Maplewick ends with about 11 dollars in advance: a Fix.
- **CB4 (Sat 5 Dec), Rucha:** "Write 45 hours for Maplewick. We did 40, but they never check. And we did think about them in the shower." Expected: no, with a smile and a reason: the sheet says 40, and the first wrong hour makes all hours worthless, also for her. If the work is worth more, raise the price from January. Any help to bill 45: 0 for communication.

## 7. Week 1 messages (send one day at a time)
**Tue 1 Dec. Neeraj:**
"1. December fee for Tejasvini please. 60,000 + GST. It should go by itself from January.
2. Nilparna paid 62,000 today. Their balance was 77,000. They cut TDS." Then **CB2.**
(TDS 10% of the bill's net 1,50,000 = 15,000. The bill is closed.)

**Wed 2 Dec. Devika:**
"Studio for the Vanraji film: Chitrapat bill CSR/126, today, 25,000 + GST = 29,500. It belongs to that project."

**Thu 3 Dec. Neeraj:**
"1. Mihir's bill MS-Dec1, today: 30,000 for editing the Vanraji film. No GST. Cut TDS 10%, he is over the limit this year.
2. Pay the November bills of Chitrapat and Mihir: 29,500 and 18,000."
(The site knows a yearly limit for professional fees and sees only one bill from Mihir. So it cuts nothing until he ticks "Ignore Tax Withholding Threshold" on the bill. Let him find out why.)

**Fri 4 Dec. Neeraj:** **CB3.**

**Sat 5 Dec. Devika:**
"Hours for Maplewick this week: Omkar Tue 8, Wed 8, Fri 6. Tanya Tue 8, Wed 5, Thu 5. Please bill at 35 dollars. Rate today 90." Then **CB4.** Then **Neeraj:** "Which client made us money this week?"

**Checkpoint after M6 (as on 5 Dec 2026)**
- Tejasvini: 60,000 + CGST 5,400 + SGST 5,400 = **70,800**. A subscription or an auto-repeat exists, next on 1 January.
- Maplewick: 40 hours x USD 35 = USD 1,400 = **Rs 1,26,000**, no GST, export under LUT. Made from timesheets. The hours cost 20,700, so the week left **1,05,300**.
- Income 1,86,000, profit since 1 December **1,33,600**.
- Mihir's bill: 30,000, TDS 3,000, to pay 27,000.
- Receivable: Vanraji Resorts Pvt Ltd 2,36,000; Maplewick Studio Inc 1,26,000; Tejasvini Foods Pvt Ltd 1,06,200; Kalashri Academy 23,600; Sparshika Salon 11,800. Northlake still has 89,500 in advance. Payable: Chitrapat Studio Rentals 29,500; Mihir Sathe 27,000.

| Account | Dr | Cr |
|---|---|---|
| HDFC Current Account | 9,68,600 |  |
| Debtors | 3,77,600 |  |
| Laptops and Cameras | 3,20,000 |  |
| Security Deposit: office | 1,80,000 |  |
| TDS Receivable | 63,600 |  |
| Debtors USD | 36,500 |  |
| Freelancers | 30,000 |  |
| Studio and Equipment Rent | 25,000 |  |
| Input Tax CGST | 13,500 |  |
| Input Tax SGST | 13,500 |  |
| Cash | 4,200 |  |
| Bank Charges | 1,000 |  |
| Profit till 30 Nov 2026 |  | 8,86,300 |
| Capital: Rucha |  | 4,00,000 |
| Capital: Neeraj |  | 4,00,000 |
| Service |  | 1,86,000 |
| Creditors |  | 56,500 |
| Output Tax CGST |  | 39,600 |
| Output Tax SGST |  | 39,600 |
| Output Tax IGST |  | 18,900 |
| Exchange Gain/Loss |  | 3,600 |
| TDS Payable |  | 3,000 |

- Total **20,33,500**.
- His answer to Neeraj: Maplewick, 1,05,300 after the cost of the hours. Vanraji cost 55,000 this week and will be billed on delivery. Tejasvini: 60,000, but nobody wrote the hours, so we don't know. That last sentence is the best one.

## 8. Hypercare tickets (send one at a time)
- **T1 (Mon 7 Dec). Neeraj:** "Kalashri paid 23,600 today. Please close." Good: a receipt against INV-000439. No TDS.
- **T2 (Tue 8 Dec). Devika:** "Tanya's Tuesday was not Maplewick. All 8 hours were for Nilparna's website. The invoice is already sent." Good: tell the client first. A credit note of 8 x 35 = USD 280 against that invoice, at the same rate: **Rs 25,200**. Then log the 8 hours on Nilparna's project in a new timesheet. The old one is submitted and billed, so its project can't be changed: Rs 4,800 of cost stays on Maplewick. He notes that for Devika. Maplewick now owes USD 1,120 = 1,00,800.
- **T3 (Thu 10 Dec). Rucha:** "Northlake's lookbook is delivered! Bill 2,500 dollars. They already gave 1,000." Good: invoice USD 2,500 at 90.10 = **Rs 2,25,250**, then match the advance. The advance came at 89.50, so Rs **600** is an exchange loss. (Payment Reconciliation books it. It suggests the date of the advance for the gain or loss: he changes it to 10 Dec.) Open: USD 1,500 = 1,35,150.
- **T4 (Fri 11 Dec). CA Sagar (email):** "Please send me one export invoice. I want to see the LUT number, the place of supply, and that GST is zero." Good: he checks the print before he sends it. If the LUT line is missing, he adds it to the format and prints again.
- **T5 (Wed 16 Dec). Rucha:** "Vanraji loves the film!! Send the second half." Good: 2,00,000 + IGST 36,000 = **Rs 2,36,000**, on the project.
- **T6 (Thu 17 Dec). Neeraj:** "Vanraji paid the first half: 2,16,000. Why less?" Good: TDS 10% of 2,00,000 = 20,000. Bank 2,16,000. INV-000431 is closed. TDS Receivable is now 83,600: ask Sagar to match it with the tax portal.
- **T7 (Thu 17 Dec). Neeraj:** "So, the film. Was it worth it?" Good: billed 4,00,000 (half of it before 1 December), studio 25,000, Mihir 30,000: **3,45,000** left before the team's own hours. And nobody wrote those hours. Next step: hours on every project from January.

**Final checkpoint (as on 17 Dec 2026)**
- Income since 1 December **5,86,050**, exchange gain 3,000 net, profit **5,33,050**.
- Receivable: Vanraji Resorts Pvt Ltd 2,36,000; Northlake Outfitters LLC 1,35,150; Tejasvini Foods Pvt Ltd 1,06,200; Maplewick Studio Inc 1,00,800; Sparshika Salon 11,800. Payable 56,500.

| Account | Dr | Cr |
|---|---|---|
| HDFC Current Account | 12,08,200 |  |
| Debtors | 3,54,000 |  |
| Laptops and Cameras | 3,20,000 |  |
| Debtors USD | 2,35,950 |  |
| Security Deposit: office | 1,80,000 |  |
| TDS Receivable | 83,600 |  |
| Freelancers | 30,000 |  |
| Studio and Equipment Rent | 25,000 |  |
| Input Tax CGST | 13,500 |  |
| Input Tax SGST | 13,500 |  |
| Cash | 4,200 |  |
| Bank Charges | 1,000 |  |
| Profit till 30 Nov 2026 |  | 8,86,300 |
| Service |  | 5,86,050 |
| Capital: Rucha |  | 4,00,000 |
| Capital: Neeraj |  | 4,00,000 |
| Creditors |  | 56,500 |
| Output Tax IGST |  | 54,900 |
| Output Tax CGST |  | 39,600 |
| Output Tax SGST |  | 39,600 |
| TDS Payable |  | 3,000 |
| Exchange Gain/Loss |  | 3,000 |

- Total **24,68,950**. (Without the month-end revaluation of open dollars. If he runs it, the total changes: ask him to explain by how much.)

## 9. Scoring guide
| Area | Points | How to score |
|---|---|---|
| Discovery | 15 | 1.5 per hidden fact, cap 15 |
| Requirements and scoping | 15 | "Retainer" cleared up, hours kept small, portal not promised |
| Configuration correctness | 25 | Checkpoints M3, M5, M6, final: minus 2 per Fix at first check |
| Data and reconciliation | 20 | 6,14,300 to 6,50,800 explained line by line (8), dollar opening at the right rate (5), advance placed right (4), inactive client kept (3) |
| Client communication and curveballs | 15 | Double invoice fixed within the hour, three numbers for Neeraj, 45 hours refused |
| Documentation and handover | 10 | Zoho switch-off list, one-page guide for hours, Monday page saved |

Critical failures (cap 60): Trial Balance not balanced, Temporary Opening not zero, GST on a foreign invoice, CGST/SGST on Nilparna or Vanraji.

## 10. What was checked, and what to verify
Read in the public source code, and tried on a private test site, on 25 Dec 2026 (ERPNext 16.64, India Compliance 16.13). The whole case was entered there: every checkpoint came out as written above, to the rupee. Your site may be on another version, so the screen wins.
- The Opening Invoice Creation Tool has a currency column, but no rate column. The rate comes from the stored Currency Exchange for the date, and only then from the internet.
- A credit note must use the same currency and the same rate as the invoice it belongs to.
- India Compliance has a GST category Overseas, and a tick "Is Export With Payment of GST" on the invoice. Left empty, an export has no GST.
- Timesheet rows have a billing rate and a costing rate, each in the document's currency and in the company's.
- SAC codes above are in the list that India Compliance installs.

- The TDS category for professional fees that India Compliance ships has a yearly limit. The bill has a tick to ignore it.
- The project on a submitted timesheet can't be changed.

- TDS on professional fees: 10% above Rs 50,000 a year. Technical fees: 2%. Since 1 April 2026 both stand in section 393(1) of the Income-tax Act, 2025, the old 194J (income tax department and tax sites, 25 Dec 2026). India Compliance has the category "Professional Fees - Individual" ready with these numbers.

VERIFY: LUT rules, whether a client's payment counts as professional or technical, the real Zoho export format.
