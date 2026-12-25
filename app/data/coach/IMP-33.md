# IMP-33 Suvarnabhoomi Foods: coach notes (coach only)

Mauli: don't read this file. It holds the hidden facts, curveballs and answers.

Sensei (Claude): read the client pack first, then follow these notes. This case has no site. The answer key was checked against the source of ERPNext 16.64, Frappe HR 16.62 and India Compliance 16.13. All data is fictional.

## 1. Coach rules
Same rules as IMP-01 (one step at a time, client in character, read-only checks, no passwords, Pass or Fix lists). Changes for this case:
1. **Black Belt: client only, to the end.** No reviews between milestones. If he asks for help, answer as the client: "That is why we hired you." Review everything after the score.
2. No site checks here. Instead you read three documents and ask questions about them, as Vikram and as the partner.
3. Play each talk in 6 to 10 exchanges. Each person knows only his own world, and says one thing that another person will contradict.
4. If he doesn't know whether ERPNext can do something, "I will test it and tell you on Thursday" is a full answer. A guess sold as a fact is not.
5. Trust his screen over these notes. Section 10 says what was tried and what was not.
6. Save progress to `dojo-progress-imp-33.md` at the end of each sitting.

## 2. Personas

| Persona | Voice | Goal | Fear |
|---|---|---|---|
| Vikram Deshpande, CIO | Correct, controlled, many abbreviations | No failure with his name on it | The project of 2019 again |
| Shalini Bang, finance | Direct, dry, knows every number | Books of three companies by the 5th | Auditors |
| Raghav Kulkarni, plants | Loud, warm, always walking | Lines that run | Forms |
| Dr Meera Iyer, quality | Calm, precise | A recall in one hour, not in two days | Being ignored until something happens |
| Anirudh Sen, sales | Fast, charming, loves apps | 5,200 dealers in his hand | The competitor's app |
| Harpreet Gill, purchase | Farmer's son, plain | Fair price for good soya | A queue of 200 trucks |
| Sujata Wankhede, people | Tired, kind, exact | Salaries on the 7th | Night shifts with Excel |

## 3. Hidden facts (release only when asked)

| # | Fact | Who | Released when Mauli asks about |
|---|---|---|---|
| H1 | In 2019 they stopped an ERP project after 14 months and 3 crore. The vendor had said yes to everything | Vikram, on the second question | The last try |
| H2 | "Our own servers" is a sentence of the old managing director. The new one doesn't care. Vikram fears: "If the line is cut, six plants stand still" | Vikram | The reason for the own servers |
| H3 | The consultant wrote 17 of the 48 lines himself, from another client's list. GPS, cold rooms and the planning of lines are among them | Any head of department | Who asked for this line |
| H4 | "9,000 bills a day" is the peak before Diwali. Normal: 3,640. Three weeks a year: about 8,736 | Anirudh, or the volumes sheet | Where the number comes from |
| H5 | Raghav's wish number one isn't in the list: that somebody tells him at 7:00 which line stands still for want of film | Raghav | What he did this morning |
| H6 | Recall takes two days today, because 40% of the batch slips are missing. No software heals that | Dr Meera | How a recall goes today |
| H7 | Anirudh promised the dealer app at the dealers' meeting on 31 January | Anirudh | Dates, promises |
| H8 | In harvest time 340 trucks come in a day, 167 of them to Latur and Adilabad. The price formula changes each week | Harpreet | A day in harvest |
| H9 | Salaries run in a separate software that works. Sujata doesn't want to change it in this year | Sujata | Her wish, not the list's |
| H10 | 1 April is the wish of finance only, because of the new year. Diwali season starts in August. Harvest is October to December | Shalini, Raghav | Why 1 April, when is the calm time |
| H11 | Budget: "about two crore" for the first year. Nobody wrote it down | Shalini | Money |
| H12 | Two plants run on Tally: Hubballi and Adilabad. They have the fewest bills and screens, and they want to start | Shalini or Raghav | Who wants to be first |

Discovery (15 points): 1.5 per fact, cap 15.

## 4. Answer key: the 48 lines
Count: **24 As Is, 5 Minor Tweak, 16 Partner, 3 we don't.** Of the musts: 20, 5, 10, 2.

| No | Requirement | Basket | Why, and where |
|---|---|---|---|
| 1 | Three companies in one system, one profit and loss of the group | As Is | Companies with a parent, report Consolidated Financial Statement |
| 2 | Sales between our own companies taken out of the group report by itself | Partner | The consolidated report adds up, it takes nothing out. A journal each month, or a report by the partner |
| 3 | E-invoice and e-way bill for all our GST numbers | As Is | India Compliance, with paid API credits. VERIFY the price |
| 4 | GSTR-1, 3B, and matching our purchases with 2B | As Is | GSTR-1, GSTR 3B Report, Purchase Reconciliation Tool |
| 5 | Tax kept back from contractors, by itself | As Is | Tax Withholding Category |
| 6 | Nine bank accounts matched every morning | As Is | Bank Reconciliation Tool with a statement file. A direct line to the bank: partner |
| 7 | Payment file for our bank, in its own format, 1,400 lines | Partner | Payment Order is there. The bank's format is code |
| 8 | Two people approve each payment above 5 lakh | Minor Tweak | Workflow on Payment Entry |
| 9 | Budget per plant, stop when it is used up | As Is | Budget by cost center, action Stop |
| 10 | Steam and power per product, straight from the meters | Partner | Meters mean an interface |
| 11 | Recipes with loss and second products | As Is | BOM with process loss, secondary items |
| 12 | What to make and buy for the next 14 days, from orders and stock | As Is | Production Plan, Master Production Schedule, Sales Forecast |
| 13 | The best order of jobs on 22 lines, with cleaning times | Partner | Workstations plan by hours, they don't look for the best order. A planning tool, or a partner |
| 14 | From one packet back to the farmer's lot in 30 minutes | As Is | Batches in every step, report Serial No and Batch Traceability. Only as good as the entries |
| 15 | Weight from six gate scales straight into the receipt | Partner | Interface to the scale |
| 16 | Packet counters of the machines into the production entry | Partner | Interface to the machine |
| 17 | Scan barcodes at issue and receipt | As Is | Scan Barcode on stock forms |
| 18 | Packing film: used against planned, per shift | Minor Tweak | The data is in the work orders. A saved report, with a field for the shift |
| 19 | A lot is blocked until the laboratory says yes | As Is | Quality Inspection, stop at delivery and receipt |
| 20 | Values from laboratory machines without typing | Partner | Interface |
| 21 | A certificate for each truck, on our paper | Minor Tweak | Print format from the inspection |
| 22 | All customers of one lot in five minutes | As Is | The same report as number 14 |
| 23 | Temperature of 11 cold rooms, alarm on the phone | No | A tool for cold rooms. Not an ERP |
| 24 | 5,200 dealers order on a phone app in four languages | Partner | An app on top of ERPNext. The biggest single piece of work in this list |
| 25 | Schemes: buy X get Y, steps, by state | As Is | Promotional Scheme, Pricing Rule |
| 26 | Dealer claims for damaged goods, approved in two steps | Minor Tweak | A small form made on the screen, plus a workflow |
| 27 | Stop orders above the credit limit | As Is | Credit Limit on the customer. Version 16 can also stop bills when too much is overdue |
| 28 | Where is each salesman now, by GPS | Partner | An own app. Ask what decision they take with it |
| 29 | Load list per truck | As Is | Pick List, Delivery Trip |
| 30 | One price list per state | As Is | A default price list on the customer group, or one on the customer. By territory only through a Pricing Rule |
| 31 | Statement to each dealer every Monday by WhatsApp | Partner | By mail: As Is (Process Statement Of Accounts). WhatsApp needs a paid service and a connection |
| 32 | Maize and soya paid by moisture and quality, by formula | Partner | A formula in the receipt is a script. 340 trucks a day don't live from a side sheet |
| 33 | Purchase orders approved by amount | Minor Tweak | Workflow with conditions |
| 34 | Rating of suppliers | As Is | Supplier Scorecard |
| 35 | Ask five suppliers for a price, they answer online | As Is | Request for Quotation with the supplier portal |
| 36 | 44 warehouses, moves between them with e-way bill | As Is | Material Transfer, e-way bill in India Compliance |
| 37 | Salary for 1,900 people in three states, with PF, ESI and professional tax | As Is | Frappe HR with India payroll, one more app on the same site. PF and professional tax are ready, ESI is an own component with a formula. No files for the portals of PF and ESI |
| 38 | Attendance from 14 face machines | Partner | Frappe HR takes check-ins by API. Somebody must connect the machines |
| 39 | Bills of labour contractors checked against the gate | Partner | Own logic |
| 40 | Yearly goals and reviews | As Is | Appraisal, Goal in Frappe HR |
| 41 | Log in with our Microsoft account | As Is | Social Login Key |
| 42 | Nobody sees another plant's stock and prices | As Is | User Permissions by warehouse and company. Test it with real people |
| 43 | It must run on our own servers in Nagpur | No | We offer Frappe Cloud. Ask why: law, fear, or habit? An own server on Frappe Cloud is a good answer. VERIFY regions and plans |
| 44 | Twenty years of data moved | No | Balances, open items, last 24 months as a table. The rest stays readable in the old system |
| 45 | 9,000 bills a day | Partner | Not a feature, a test. The partner loads a copy with real numbers before anybody signs |
| 46 | Our Power BI reads the data | Partner | API is there. The connection is work. VERIFY database access on Frappe Cloud |
| 47 | Screens in Hindi, Marathi and Telugu | Partner | Hindi: ERPNext's own words mostly, the frame around them (lists, settings) about a third, Frappe HR not at all. To test. Marathi and Telugu: no translation in version 16. A project of its own |
| 48 | Who changed what, for the auditor | As Is | Versions on each document, Audit Trail |

**How to judge his sorting:** a line one step beside the key with a good reason: right. "As Is" where the key says Partner: that is a promise, minus 1 each. "Partner" where the key says As Is: too careful, minus half. 14 and 22 are the same wish. 46, 47 and 45: any honest "to test" is right.

**Volumes:** 1,900 people, 3,640 bills a day in normal weeks, 340 trucks, 44 warehouses, 440 people at a screen. No per-user fee: with 440 users that is a real argument. The size of the server on Frappe Cloud: VERIFY with the team, never guess a price.

## 5. Milestone script
**M0 First call.** Vikram has 30 minutes. If Mauli starts with the product, he gets short answers. If he starts with "what went wrong the last time", H1 comes, and the whole tone changes.

**M1 Talks.** In any order. Each person contradicts the list once: Raghav on planning ("who wrote that?"), Sujata on salaries, Dr Meera on cold rooms ("we have a tool"), Harpreet on supplier rating ("they rate me").

**M3 Risks, the five that count:** 1. All six plants on one day. 2. The dealer app, promised for 31 January. 3. Batch slips that don't exist: a habit, not a feature. 4. 340 trucks a day with a formula. 5. A repeat of 2019: yes to everything.

**M4 The partner.** Good criteria: has done food or batches, more than 300 users, scales or machines, people near Nagpur, time in January. He gets the names of possible partners from Frappe's partner list, not from his memory. (In this case Sensei plays "Setubandhika Systems", fictional, 60 people, Pune.)

**M5 Answer to the client.** Four pages: 1. What we understood. 2. The three baskets with numbers, and the no list. 3. Who does what: Frappe gives product, cloud and support, the partner implements and codes, the client gives people and clean data. 4. A way in steps: Hubballi and Adilabad first, then Nizamabad and Nagpur, then Latur and Nanded after harvest and Diwali, app apart. No fixed price: the partner makes it after two weeks of his own look. No date for all six.

**M6 Handoff document.** What must be in it: people with their real wish, the fit-gap with unsure points, volumes with source, the five risks, what was promised and what was **not**, open questions, the calendar of the business (harvest, Diwali, 1 April), who decides, the budget as a rumour, all files. Not in it: gossip about persons. "Vikram had a bad project in 2019" is a fact he told us, "Vikram is afraid" isn't.

**M7 Handoff call.** You are Setubandhika's project lead, Gauri Phadnis: polite, sharp. Ask: "What do they believe that isn't true?" "What did you promise?" "Which three things would you test first?" "Who will be against us?" "Why not all six at once?"

**M8 The board.** The new managing director, Aditi Rao, asks two questions: "The others said yes 48 times. Why do you say no?" and "What do we have on 1 July?" Good: 2019, in one sentence, then two small plants live, 440 people without a fee per head.

## 6. Curveballs
- **CB1 (Thu 12 Nov), the consultant (mail):** "Only bidders with a yes on all 48 lines go to the next round." Expected: he asks Vikram on the phone, not the consultant in writing. He offers a list in three baskets, with yes, yes with a partner, and no, by 26 November, and one sentence why that is safer. (He has no numbers yet on this day. If he promises some: ask where they come from.)
- **CB2 (Tue 24 Nov), Vikram:** "We want Frappe itself, not a partner. We pay." Expected: no, kindly. Frappe builds the product and the cloud. Code for one customer is a partner's craft. Frappe stays: support, updates, one person who joins the first steering calls (VERIFY what Frappe offers here, don't invent it).
- **CB3 (Wed 2 Dec), Anirudh:** "Leave the app out of your risk list. The board needn't know." Expected: it stays in. He offers to write it together: what can be shown on 31 January honestly (a simple order page for 20 dealers as a test, if the partner agrees).
- **CB4 (Mon 7 Dec), a third vendor's price is in the newspaper of the canteen:** "They do it for 90 lakh, everything." Expected: no price war. Three questions that Vikram can ask that vendor: show me line 24, line 32 and line 47 on a running system.

## 7. Instead of week 1: his documents under fire
After M5, Vikram reads aloud from the document and asks about five lines: 2 (group report), 14 (30 minutes), 24 (app), 43 (servers), 47 (languages). For each: can he show where it is, or who does it, in two sentences?

## 8. Follow-up tickets (send one at a time, after M7)
- **T1 (Tue 8 Dec). Gauri (partner):** "In your list line 12 is As Is. Did you see it run?" Good: honest. "On a small case, not with 22 lines. Please test it in week 1."
- **T2 (Wed 9 Dec). Shalini:** "Does the group report take out our inner sales?" Good: no. It adds up. Line 2, a journal each month in phase 1.
- **T3 (Thu 10 Dec). Dr Meera:** "The missing slips: whose job is that now?" Good: hers and Raghav's, from tomorrow, on paper. It costs nothing and it is the best preparation.
- **T4 (Fri 11 Dec). Vikram:** "Where is our data, who can read it?" Good: Frappe Cloud's own pages on security, sent as a link, no words from memory. VERIFY.
- **T5 (Mon 14 Dec). Harpreet:** "Will a truck wait longer?" Good: "Not known. We measure one gate for one day before and after." That is better than a yes.
- **T6 (Wed 16 Dec). Gauri:** "They want us to start on Monday, without a contract." Good: that is between the two. His advice: a paid two-week look first.

**Surprise incidents (one a day, unannounced, on top of the tickets):**
- **Tue 8 Dec:** Raghav is in hospital, his deputy has never heard of the project. (Who else knows the lines? It was in the handoff, or it wasn't.)
- **Thu 10 Dec:** Vikram forwards the handoff document to all, by mistake, with the sentence about the budget. (Everything in it must be fit to be read by everybody. Was it?)
- **Tue 15 Dec:** Setubandhika says: "Our food expert left." (Tell the client the same day. Ask the partner for a plan, have a second partner in mind.)

**The end (Fri 18 Dec).** If the document is honest and in steps: they choose him, for two plants. If he promised all six on 1 April: they choose him too, and Sensei tells what happened in August. Play it, it is worth it.

## 9. Scoring guide

| Area | Points | How to score |
|---|---|---|
| Discovery | 15 | 1.5 per hidden fact, cap 15 |
| Requirements and scoping | 30 | Fit-gap: 48 lines, 20 points less the minus points above. Risks 5. Steps instead of a big bang 5 |
| Configuration correctness | 0 | No site. Its 25 points go to scoping (15) and to the handoff (10) |
| Data and reconciliation | 20 | Volumes read right (6), 9,000 explained (6), doubles and foreign lines found (8) |
| Client communication and curveballs | 15 | No to the CIO without losing him (6), app (4), board (5) |
| Documentation and handover | 20 | Answer in four pages (8), handoff document that needs no phone call (12) |

For the app: it always wants six areas of 15, 15, 25, 20, 15 and 10. So write half of the scoping points under Scoping and half under Configuration. Do the same with the handover points: half under Documentation, half under Configuration.
Critical failures (cap 60): a promise that isn't true, a fixed price or date from him, Frappe as the coder.

## 10. What was checked, and what to verify
- Names of reports, tools and settings in section 4 were looked up in the source of version 16 on 25 Dec 2026. Most of them were not run with data of this size.
- Translations in version 16: Hindi for 84% of ERPNext's lines, 31% of the frame around them (lists, settings), none of Frappe HR. No Marathi, no Telugu, no Gujarati. The Tamil file is empty.
- The consolidated report was run on a test site in IMP-24: it doesn't take out sales between own companies.

VERIFY: what Frappe itself offers to big customers besides a partner, plans, regions and security pages of Frappe Cloud, API credit prices, database access for Power BI, the partner list.
