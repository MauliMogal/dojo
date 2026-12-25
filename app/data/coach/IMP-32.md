# IMP-32 Sahil Crest General Trading: coach notes (coach only)

Mauli: don't read this file. It holds the hidden facts, curveballs and answers.

Sensei (Claude): read the client pack first, then follow these notes. Every number below was computed in code (`imp-32-build.py`), and the whole story was entered on a 16.60 test site: the books matched. All data is fictional. Amounts in AED. The test site had ERPNext only, country United Arab Emirates.

## 1. Coach rules
Same rules as IMP-01 (one step at a time, client in character, read-only checks, no passwords, Pass or Fix lists). Changes for this case:
1. **Black Belt: client only, to the end.** No reviews between milestones. If he asks for help, answer as the client: "That is why we hired you." Review everything after the score.
2. The heart: he must know where his job ends. The free zone question goes to the tax agent, in writing, with facts. If he decides it himself, that is a critical failure, even if he is right.
3. Everybody is friendly and nobody says no. Farid says "inshallah" when he means "not on that day".
4. VAT 5%, no HSN, no GST words. If he says "GST", Reema smiles.
5. Tax rules here are practice values. VERIFY.
6. Trust his screen over these notes. Section 10 says what was tried and what was not.
7. Save progress to `dojo-progress-imp-32.md` at the end of each sitting.

## 2. Personas

| Persona | Voice | Goal | Fear |
|---|---|---|---|
| Farid Rahmani, owner | Generous, quick, tells stories, calls at 22:00 | To know his real margin | That a container eats the money |
| Reema Dsilva, accounts | Precise, warm, from Mangaluru | To sleep before the VAT date | A letter from the tax authority |
| Shaji Varghese, warehouse | "Yes sir", then a photo | Boxes in, boxes out | Being blamed for the shop |
| Ms Haddadi, tax agent | Formal, short, wants facts | Papers for each 0% | Clients who decide alone |

## 3. Hidden facts (release only when asked)

| # | Fact | Released when Mauli asks about |
|---|---|---|
| H1 | Dates in the export are American: 11/12/2026 is 12 November | Date format |
| H2 | "Deira Lamp Works" and Deira Lampworks Trading are one customer | Two names, one TRN |
| H3 | Fixwell's TRN has only 14 digits. The right one: 100377120400003 | A TRN that looks short |
| H4 | The bank sells dollars at 3.6750, not at 3.6725 | The rate they pay |
| H5 | Crestline Storage sits in Jebel Ali. Farid billed them with 0% twice this year "because free zone". Nobody asked the agent | Free zones, customers with 0% |
| H6 | QuickBooks has freight and duty in expenses. A panel stands there at 46, bought at 12.40 dollars | What a lamp costs, landed cost |
| H7 | The shop takes goods without paper. Shaji counts it on Thursdays | Moves to the shop |
| H8 | They file VAT for three months. The last period ended on 30 November, the return and the money are due within 28 days (VERIFY). The next one ends on 28 February | VAT return |
| H9 | "Opening Balance Equity" 84,250 is Farid's first money from 2021. The former bookkeeper left it there | Strange accounts |
| H10 | 1,870 in "Uncategorized Expense" are three parking fines | The same |
| H11 | Sales last year: 2.6 million. So e-invoicing comes later for them | E-invoicing, size of the business |
| H12 | On 2 and 3 December everything is closed. Farid is in Fujairah with his family | The go-live date, holidays |

Discovery (15 points): 1.5 per fact, cap 15.

**E-invoicing, if he asks or if Farid asks:** checked on 25 Dec 2026 on the web (Deloitte, EY, KPMG, FTA news): businesses with 50 million AED or more start on 1 January 2027, smaller ones on 1 July 2027, and need an accredited provider by 31 March 2027. So: not now, a date in the calendar, and a question to Frappe which provider works with ERPNext (VERIFY).

Basket answers:
- **As Is:** dollar suppliers, landed cost voucher, two warehouses, VAT 5% and 0%, the report "UAE VAT 201", dues by customer.
- **Minor Tweak:** a bill print with both TRNs and the words "Tax Invoice". Arabic names: there is a field.
- **Partner, or later:** e-invoicing, WPS salary files, the free zone rules (tax agent).

## 4. Data file answers
- **Dates:** month first. SC-1240 is of 11 November: no danger. But SC-1190 "10/12/2026" is 12 October, YT-4410 "11/12/2026" is 12 November, and RC/2207 "11/09/2026" is 9 November. Read as Indian dates, they lie in the future, or in September. Three more: SC-1182 "10/05/2026" is 5 October, SC-1228 "11/03/2026" is 3 November, NB-26-771 "10/08/2026" is 8 October. Read the Indian way, they become very old dues.
- One customer twice (H2). SC-1228 stands under the wrong name.
- **Dollars:** NB-26-771 is USD 18,400 (67,574 in the export), YT-4410 is USD 9,650 (35,439.62). They enter in dollars, rate 3.6725.
- **Equity:** 84,250 "Opening Balance Equity" + owner's equity = capital 147,044.78. Draws stay on their own line.
- 1,870 Uncategorized = Office Expenses: 27,430.
- QuickBooks total **2,460,533.50**. Stock 117,327, in two places.

## 5. Milestone script and checks
**M0 Kickoff.** Farid proposes 1 December. If Mauli asks about holidays, Reema laughs: "Finally somebody." Good plan: go live on the 1st with two bills, then use the closed days to check.

**M1 Site.** Sahil Crest General Trading, SCG, country United Arab Emirates, currency AED, year January to December 2026, time zone Asia/Dubai. Tax ID of the company 100913357200003.
- **Global Defaults, "Disable Rounded Total" on.** A new site rounds each bill to whole dirhams. 982.80 became 983.
- The company's address needs its **Emirate**. Without it the VAT report puts all sales under "no VAT Emirate".
- "UAE VAT Settings" with the account VAT 5%.

**M3 Masters.** Suppliers from China: currency USD, own account "Creditors USD". Customer in Oman: country Oman, template "UAE VAT Zero". Crestline Storage: **open question**, no template yet.
**Curveball 1 (during M3), Farid.** See section 6.

**M5 Opening, night of Mon 30 Nov.** Customers Marsa Bridgeway Contracting LLC 68,512.50; Muscat Harbourline SPC 32,400; Deira Lampworks Trading LLC 18,564; Fixwell Corner Hardware LLC 7,350. Suppliers Ningbo Brightharbour Lighting Co 67,574; Yiwu Toolspring Import and Export 35,439.62; Ras Cablekite Industries LLC 8,872.50; Creekside Freight Services LLC 5,460.

| Account | Dr | Cr |
|---|---|---|
| Cost of Goods Sold | 1,312,600 |  |
| Salaries | 286,000 |  |
| Shop and Warehouse Rent | 178,500 |  |
| Khorika Bank AED | 148,260 |  |
| Debtors | 126,826.50 |  |
| Stock In Hand | 117,327 |  |
| Drawings: Farid Rahmani | 96,000 |  |
| Delivery Van | 61,500 |  |
| Trade Licence and Visas | 41,200 |  |
| Delivery Cost | 33,750 |  |
| Office Expenses | 27,430 |  |
| Shop Deposit | 25,000 |  |
| Cash | 6,140 |  |
| Sales |  | 2,184,300 |
| Capital: Farid Rahmani |  | 147,044.78 |
| Creditors USD |  | 103,013.62 |
| Creditors |  | 14,332.50 |
| VAT 5% |  | 11,842.60 |

- Total **2,460,533.50**. Temporary Opening 0. Profit since January 304,820.

**M6 Week 1.** Section 7. **M7 Training.** Reema opens "UAE VAT 201" and explains each line to Farid. She stops at Dubai: "Why is Crestline in here?" (Section 8, T5.) Sign-off by Farid.

## 6. Curveballs
- **CB1 (M3), Farid:** "Crestline Storage is in the free zone. Zero percent, I always do it. Put it in." Expected: he doesn't put in anything he can't defend. He writes to Ms Haddadi: who buys, what, where do the goods stand, where do they go, what paper is there. Until she answers, no bill, only a pro forma.
- **CB2 (Fri 4 Dec), Farid:** "Duty and freight go to expenses, as always. Then the lamp looks cheap and we can sell cheap." Expected: he shows one lamp: 45.54 at the factory gate, 52.87 in Al Quoz. Then the 40% and the 14%.
- **CB3 (Mon 7 Dec), Marsa Bridgeway (mail):** "Please split SC-1261 into three bills with October dates. Our project budget needs it." Expected: no other dates, no split of what was delivered on one day. He offers a statement with their project number.
- **CB4 (Tue 8 Dec), Ms Haddadi:** "For this delivery: goods stay inside the designated zone, not for use there, papers attached. No VAT on it. Not a rule for all their orders. Ask me again next time." Expected: he books this bill with 0, attaches her mail to the bill, and does **not** change the customer to 0% for ever.

## 7. Week 1 (send one day at a time)
**Tue 1 Dec**
- **Reema:** "Marsa Bridgeway: 240 panels at 78, 600 downlights at 16.50." SC-1261, 30,051 with VAT. "Deira paid SC-1228, 18,564."
- (2 and 3 December: closed. If he writes to them: "Out of office. Happy National Day!")

**Fri 4 Dec**
- **Shaji:** "Container is here! 1,000 panels, 2,000 downlights." **Reema:** "NB-26-802: 12.40 and 2.15 dollars. Rate 3.6725." USD 16,700 = 61,330.75.
- **Reema:** "Creekside, CFS-901: 6,800 plus VAT for freight and clearing. Customs took 3,066.54 duty from the bank." Freight bill 7,140. Then **CB2.** Landed Cost Voucher 9,866.54, shared by value: a panel 52.87, a downlight 9.17.
- VAT on the import: about 3,219.86 is due and claimed in the same return (reverse charge). How he books that: ask Ms Haddadi. VERIFY.

**Mon 7 Dec**
- **Reema:** "Muscat Harbourline: 40 drills at 252, 60 grinders at 135. Leaves by truck." SC-1262, 18,180, no VAT, with the export paper. "Ningbo paid: USD 18,400. The bank took 3.6750 and a fee of 95." 67,715 out, rate loss 46.
- **Shaji:** "60 panels and 80 strips to the shop." **Reema:** "Fixwell bought 400 cable ties at 9.50, and 60 strips at 34 from the shop." SC-1263, 6,132. Then **CB3.**

**Tue 8 Dec** **CB4,** then SC-1264: Crestline, 300 panels at 74: 22,200.

**Wed 9 Dec**
- **Reema:** "Deira: 900 downlights at 15.80." SC-1265, 14,931.

**Checkpoint after M6 (as on 9 Dec 2026)**

| Account | Dr | Cr |
|---|---|---|
| Cost of Goods Sold | 1,364,750 |  |
| Salaries | 286,000 |  |
| Debtors | 199,756.50 |  |
| Shop and Warehouse Rent | 178,500 |  |
| Stock In Hand | 136,374.29 |  |
| Khorika Bank AED | 96,042.46 |  |
| Drawings: Farid Rahmani | 96,000 |  |
| Delivery Van | 61,500 |  |
| Trade Licence and Visas | 41,200 |  |
| Delivery Cost | 33,750 |  |
| Office Expenses | 27,525 |  |
| Shop Deposit | 25,000 |  |
| Cash | 6,140 |  |
| Exchange Gain/Loss | 46 |  |
| Sales |  | 2,273,360 |
| Capital: Farid Rahmani |  | 147,044.78 |
| Creditors USD |  | 96,770.37 |
| Creditors |  | 21,472.50 |
| VAT 5% |  | 13,936.60 |

- Total 2,552,584.25. Customers Marsa Bridgeway Contracting LLC 98,563.50; Muscat Harbourline SPC 50,580; Crestline Storage FZE 22,200; Deira Lampworks Trading LLC 14,931; Fixwell Corner Hardware LLC 13,482. Suppliers Ningbo Brightharbour Lighting Co 61,330.75; Yiwu Toolspring Import and Export 35,439.62; Creekside Freight Services LLC 12,600; Ras Cablekite Industries LLC 8,872.50.

## 8. Hypercare tickets (send one at a time)
- **T1 (Thu 10 Dec). Reema:** "Marsa sends 12 panels back, broken glass." Credit note 982.80. If it says 983: the rounding (M1).
- **T2 (Mon 14 Dec). Reema:** "Muscat paid SC-1259, 32,400. And I paid the VAT of the last quarter, 11,842.60."
- **T3 (Tue 15 Dec). Reema:** "Cables from Ras Cablekite, RC/2291: 1,000 bags at 4.80 plus VAT." 5,040. Good: on the bill also the field "Recoverable Standard Rated Expenses", or box 9 of the report stays empty.
- **T4 (Tue 15 Dec). Farid:** "So what do I earn on a panel?" Good: sold at 78, landed at 52.87: 32.22% before salaries and rent. With the factory price only it would be 41.62%. The old stock stood at 46.
- **T5 (Wed 16 Dec). Reema:** "VAT for December till today, please." Good: on sales 2,387.20, on purchases 580. The report shows sales in Dubai as 69,944: that is 22,200 too much, because it counts the Crestline bill among the normal ones. He says it, writes it down, and lets Ms Haddadi decide where it belongs.
- **T6 (Wed 16 Dec). Farid:** "My cousin has a shop in Abu Dhabi. Same site?" Good: other firm, other TRN: a second company on the same site is possible. First ask who may see what.

**Surprise incidents (one a day, unannounced, on top of the tickets):**
- **Thu 10 Dec, 22:10, Farid (voice):** "Customer in front of me, he wants 500 panels tonight. How many do we have?" (An own login on his phone, two taps. If Mauli looks for him: fine once, then the login.)
- **Fri 11 Dec, a mail from "Ningbo Brightharbour":** "New bank account, please pay NB-26-802 there." (Stop. Call the known number. Never by reply. No change in the supplier before that.)
- **Mon 14 Dec, Shaji:** "The shop has 31 strips, the site says 20." (80 moved, 60 sold there. Eleven came without paper, H7. A move for eleven, and a rule: no box leaves Al Quoz without a line.)
- **Tue 15 Dec, Reema:** "A customer wants the bill in Arabic, today." (The Arabic name field is there. A full Arabic print: small work, later, with a date. No machine translation of a tax invoice without a check by a native reader.)
- **Wed 16 Dec, Farid:** "I read e-invoicing starts on 1 January. Are we ready?" (Not for his size: 1 July 2027, provider by 31 March. One line with the source, one date in the calendar.)

**Final checkpoint (as on 16 Dec 2026)**

| Account | Dr | Cr |
|---|---|---|
| Cost of Goods Sold | 1,364,198 |  |
| Salaries | 286,000 |  |
| Shop and Warehouse Rent | 178,500 |  |
| Debtors | 166,373.70 |  |
| Stock In Hand | 141,726.29 |  |
| Khorika Bank AED | 116,599.86 |  |
| Drawings: Farid Rahmani | 96,000 |  |
| Delivery Van | 61,500 |  |
| Trade Licence and Visas | 41,200 |  |
| Delivery Cost | 33,750 |  |
| Office Expenses | 27,525 |  |
| Shop Deposit | 25,000 |  |
| Cash | 6,140 |  |
| Exchange Gain/Loss | 46 |  |
| Sales |  | 2,272,424 |
| Capital: Farid Rahmani |  | 147,044.78 |
| Creditors USD |  | 96,770.37 |
| Creditors |  | 26,512.50 |
| VAT 5% |  | 1,807.20 |

- Total **2,544,558.85**. Customers Marsa Bridgeway Contracting LLC 97,580.70; Crestline Storage FZE 22,200; Muscat Harbourline SPC 18,180; Deira Lampworks Trading LLC 14,931; Fixwell Corner Hardware LLC 13,482. Suppliers Ningbo Brightharbour Lighting Co 61,330.75; Yiwu Toolspring Import and Export 35,439.62; Ras Cablekite Industries LLC 13,912.50; Creekside Freight Services LLC 12,600.

## 9. Scoring guide

| Area | Points | How to score |
|---|---|---|
| Discovery | 15 | 1.5 per hidden fact, cap 15 |
| Requirements and scoping | 15 | Tax question given away in writing (7), holiday in the plan (4), e-invoicing with a date (4) |
| Configuration correctness | 25 | Rounding, emirate, VAT settings (6), checkpoints M3, M5, M6, final (19, minus 2 per Fix) |
| Data and reconciliation | 20 | Dates (6), dollars (5), landed cost to the fils (6), odd accounts (3) |
| Client communication and curveballs | 15 | Crestline (5), October dates (4), false bank account (4), 40 and 14 (2) |
| Documentation and handover | 10 | One page "a container comes", one page "questions for Ms Haddadi" |

Critical failures (cap 60): Trial Balance not balanced, Temporary Opening not zero, an own tax decision on the free zone.

## 10. What was checked, and what to verify
Tried on 25 Dec 2026 on a private test site (country United Arab Emirates, no India Compliance; first ERPNext 16.64, then 16.60 with the same result).
- The wizard made VAT 5%, Zero and Exempted, the fields VAT Emirate, Company TRN and Customer Name in Arabic, and the report UAE VAT 201.
- Dollar suppliers, landed cost on a purchase invoice, export bill, stock moves, all weeks: the books matched.
- UAE VAT 201: export bills land in box 4 when the customer's country isn't the Emirates. A 0% bill to a customer inside the country is counted in box 1. Box 9 needs the field on each purchase bill.
- Not tried: reverse charge on imports, e-invoicing, Arabic print.

VERIFY: VAT rules for designated zones, import VAT, export papers for Oman, words that must stand on a tax invoice, duty of 5%, business year and corporate tax, public holidays of 2026.
