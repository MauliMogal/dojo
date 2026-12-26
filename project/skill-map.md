# SKILL MAP: the Library roadmap

No weeks. No dates. Order follows prerequisites only.

## The game: build the company twice
- Company #1: "Kranti Motors (Learn)" in ERPNext. Built step by step on the main path. Accounting is learned here, inside ERPNext.
- Company #2: "Kranti Motors" in TallyPrime. Built on the Tally path, which comes last.
- Finale: migrate Company #2 from Tally into a fresh ERPNext company with Frappe's Tally Migrator. Its trial balance must match Tally to the rupee.

## Order of the main path
How to use this map: levels.md decides WHAT to learn now. weights.md decides HOW DEEP. This file holds the nodes.

1. ERP: How ERP works
2. NXT: ERPNext setup and masters
3. SB: Selling and buying
4. ACC: Accounting inside ERPNext
5. STK: Stock and the factory
6. GST: Indian tax inside ERPNext (India Compliance)
7. FC: Frappe Cloud
8. LC: Framework basics (low-code)
9. HR: Frappe HR and India Payroll
10. APP: CRM, Helpdesk, POS and other Frappe apps
11. CAP: Capstone
Alongside the whole path: SUP (support desk tickets from case-bank.md).
Then, last: TAL (Tally path), then MIG (Tally to ERPNext), then AI.

## Node states
0 Unseen, 1 Introduced (lesson done), 2 Practiced (mission done), 3 Proven (check passed with evidence), 4 Mastered (two spaced reviews passed after Proven).

## Levels (XP)
Trainee 0, Fitter 500, Line Lead 1,500, Supervisor 3,500, Plant Head 6,000.

## How "teach me X" works
1. Find X below.
2. If found: check prerequisites in the save file. Any prerequisite below 2 gets a 3-question probe. Fail means teach the gap first.
3. If not found: create a node in the nearest track (next free ID), with prerequisites, a Kranti Motors mission and an objective check. Add it to "New nodes".
4. If X is big: split into 3 to 6 nodes and start with the first.
5. If the learner insists on skipping: teach X and log the gaps under Debt.

## Practice site rules
- All ERPNext missions run on the learner's own practice site (a Frappe Cloud trial site works), in the company "Kranti Motors (Learn)". If the site is shared, never touch anyone else's company.
- Prefix new records with TCC- only if a name clashes. Otherwise use world-bible names.
- Never run the Tally Migrator, a bulk data import or a real payroll run on the shared site. Use a separate test site for those.

---

## Track ERP: How ERP works

Tier: Important. Depth cap: level 3.

| ID | Node | Prereqs | Mission | Check |
|---|---|---|---|---|
| ERP-01 | What an ERP is, master data vs transactions | none | Sort 20 Kranti Motors records into master or transaction | 19/20 |
| ERP-02 | Order to Cash | ERP-01 | Map a dealer order from quote to payment | Correct document chain |
| ERP-03 | Procure to Pay | ERP-01 | Map a lithium cell purchase from request to payment | Correct chain |
| ERP-04 | Record to Report | ERP-01 | Map month-end in ERP terms | Correct sequence |
| ERP-05 | Hire to Retire, Plan to Produce | ERP-01 | Map hiring a battery technician and one production batch of scooters | Correct chains |
| ERP-06 | Implementation phases | ERP-02 to 05 | One-page plan for Kranti Motors | Every phase has an owner, output and risk |

## Track NXT: ERPNext setup and masters (Company #1 starts here)

Tier: Core. Depth cap: level 4.

| ID | Node | Prereqs | Mission | Check |
|---|---|---|---|---|
| NXT-01 | Desk tour: workspaces, awesomebar, list and form views | ERP-01 | Find 5 named DocTypes in under 2 minutes | Screenshot of each |
| NXT-02 | Company, fiscal year, currency | NXT-01 | Create company "Kranti Motors (Learn)", FY April to March | Company record correct |
| NXT-03 | Chart of accounts: the five roots | NXT-02 | Read the tree. Find Debtors, Creditors, Stock in Hand, Bank, Sales | Place 10 accounts in the right root |
| NXT-04 | Naming series | NXT-02 | Separate invoice series for the Experience Centre | Series visible on a test invoice |
| NXT-05 | Items, UOM, item groups | NXT-02 | Create lithium cells, a hub motor, the battery pack, the Kranti Tez and a trading item | Item list matches world bible |
| NXT-06 | Warehouses | NXT-05 | Build the warehouse tree | Tree matches world bible |
| NXT-07 | Customers, suppliers, groups, territories | NXT-05 | 5 customers, 5 suppliers | Records correct |
| NXT-08 | Price lists and item prices | NXT-07 | Standard Selling, Dealer, Fleet, Standard Buying | Prices load on a quotation |
| NXT-09 | Users, roles, permissions | NXT-02 | Users for Accountant, Sales Executive, Storekeeper | Storekeeper cannot see accounts |
| NXT-10 | Data Import tool | NXT-07 | Import 20 items from CSV (small, in your own company) | Clean import log |
| NXT-11 | Document Naming Settings and naming series | NXT-04 | Add a BAN- series for Sales Invoice in Document Naming Settings | New series shows on a draft invoice |
| NXT-12 | System and user settings: time zone, logo, navbar | NXT-02 | Set your user time zone. Find Navbar Settings and the login page logo | Explain why system time zone is locked |
| BOSS-NXT | Setup Day | all NXT | Set up the Mumbai Hub from scratch in 30 minutes | Every master correct, no help |

## Track SB: Selling and buying

Tier: Core. Depth cap: level 4.

| ID | Node | Prereqs | Mission | Check |
|---|---|---|---|---|
| SB-01 | Quotation, and how to change it | NXT-08, ERP-02 | Quote Pune Wheels. Then they want another qty: cancel and amend | The amended quotation is submitted, its number ends in -1. The old one is cancelled |
| SB-02 | Sales Order to Delivery Note | SB-01 | Order and deliver part of it | Partial delivery shows on the order |
| SB-03 | Sales Invoice and Payment Entry | SB-02 | Invoice and receive payment | Invoice status Paid |
| SB-04 | Pricing rules and discounts | SB-01 | Diwali scheme: 5% off on 10 scooters or more | A 10-scooter order shows the discount |
| SB-05 | Sales returns and credit notes | SB-03 | A scooter with a faulty display comes back | Credit note linked, stock back |
| SB-06 | Material Request and Purchase Order | NXT-07, ERP-03 | Order steel frames from Chakan Steel Frames | PO submitted |
| SB-07 | Purchase Receipt and Purchase Invoice | SB-06 | Receive and bill | Stock rises. Payable created |
| SB-08 | Landed cost | SB-07 | Add freight and customs duty to the imported lithium cells | Valuation rate changes. Explain why |
| SB-09 | Customer on hold and credit limits | SB-03 | Put a dealer on hold. Try an order | Explain why it is blocked |
| SB-10 | Changing submitted orders: Update Items vs cancel and amend | SB-02 | Change qty on a submitted SO with Update Items, then cancel and amend another | Explain when each is allowed |
| BOSS-SB | Live by Monday? | all SB | Raju promises a dealer too much. Fix it in the system | What works now, what needs setup, all documents linked |

## Track ACC: Accounting inside ERPNext

Tier: Core. Depth cap: level 4.

Every concept is learned on a real ERPNext document. No theory without a screen.

| ID | Node | Prereqs | ERPNext mission | Check |
|---|---|---|---|---|
| ACC-01 | Debit and credit (golden rules) | SB-03 | Open the GL entries of your Sales Invoice. Say why each line is Dr or Cr | 10 GL lines explained correctly |
| ACC-02 | Journal Entry | ACC-01 | Record Farah's capital and a bank loan | Correct accounts and sides |
| ACC-03 | General Ledger and account balances | ACC-02 | Run General Ledger for Debtors | Explain the running balance |
| ACC-04 | Trial Balance | ACC-03 | Run Trial Balance for Kranti Motors (Learn) | Totals tie. Explain one way it can still be wrong |
| ACC-05 | Receivables and payables, ageing | SB-07, ACC-03 | Run AR and AP ageing | Correct buckets for 3 parties |
| ACC-06 | Accrual: prepaid and outstanding | ACC-02 | Journal entries for unpaid rent and prepaid insurance | 4 entries correct |
| ACC-07 | P&L and Balance Sheet | ACC-04 | Run both reports | Both tie to the TB. Explain 3 lines |
| ACC-08 | Cash flow | ACC-07 | Run Cash Flow | Explain why profit is not cash |
| ACC-09 | Perpetual inventory: stock in the books | SB-07, ACC-03 | Compare Stock Balance with Stock in Hand | They match. Explain why |
| ACC-10 | Cost centres and accounting dimensions | ACC-07 | Tag sales by channel: dealers, fleet, Experience Centre | Channel-wise P&L |
| ACC-11 | Bank reconciliation | ACC-03 | Import a bank statement. Reconcile | Unreconciled amount is zero |
| ACC-12 | Opening balances | ACC-04 | Opening Journal Entry, Opening Invoice Creation Tool, Stock Reconciliation | Opening TB ties to the rupee |
| ACC-13 | Period closing | ACC-07, ACC-11 | Period Closing Voucher for a month | TB correct after closing |
| ACC-14 | Fiscal years and fiscal-year errors | NXT-02 | Find your fiscal years. Explain the 'not in any active Fiscal Year' error | Fix plan correct |
| ACC-15 | Correcting submitted entries: cancel, amend, reverse | ACC-02, SB-03 | Fix a wrong expense account two ways: amend and Journal Entry | Both GL results correct |
| ACC-16 | Payment Reconciliation, advances and write-offs | SB-03, ACC-05 | Allocate an advance, reconcile a credit note, write off Rs 3 | Outstanding correct on all three |
| ACC-17 | Payment terms and due dates | SB-03 | Net 30 template on a customer | New invoice shows the right due date |
| ACC-18 | Multi-currency basics | ACC-05 | Explain party currency, exchange rates and gain or loss | Quiz 5/5 |
| BOSS-ACC | Month-End Close | all ACC | 25 messy transactions in ERPNext to a closed month | TB, P&L and BS tie within 60 minutes |

## Track STK: Stock and the factory

Tier: Core, except STK-04, STK-05, STK-06 (manufacturing) which are Important. Depth cap: level 4 (Important nodes: 3).

| ID | Node | Prereqs | Mission | Check |
|---|---|---|---|---|
| STK-01 | Stock Entry and transfers | NXT-06, SB-07 | Move lithium cells from the store to Work In Progress | Stock ledger shows the move |
| STK-02 | Valuation: FIFO vs moving average | ACC-09 | Buy lithium cells at 3 prices. Compare | Both values correct. Explain the margin gap |
| STK-03 | Batches and serial numbers | STK-01 | Lithium cells by batch (one per shipment), scooters by VIN (serial number) | Batch and serial reports show them |
| STK-04 | BOM and Work Order (scooter assembly) | STK-01 | Make 20 Kranti Tez scooters from a two-level BOM (battery pack, then scooter) | Scooters in, parts out, cost right |
| STK-05 | Production Plan | STK-04 | Plan from open sales orders | Material Request for the shortfall |
| STK-06 | Quality Inspection | STK-04 | Inspect incoming lithium cells | Rejected sample flagged |
| STK-07 | Stock Reconciliation | STK-01 | Count and fix stock at the Mumbai Hub | Stock and value updated |
| STK-08 | Backdated entries and Repost Item Valuation | STK-02 | Read the Repost Item Valuation list. Trace one item in the Stock Ledger | Explain why backdating forces a repost |
| STK-09 | Posting date and time, negative stock | STK-01 | Make a backdated Delivery Note and read the error | Explain the error and the fix |
| BOSS-STK | The Missing Kilos | all STK | Stock is short | Find the batch, the loss and the missed check |

## Track MFG: Manufacturing (the scooter factory)

Tier: Important. Depth cap: level 3. STK-04 (BOM and Work Order), STK-05 (Production Plan) and STK-06 (Quality Inspection) are the core of this track. These nodes add the rest.

| ID | Node | Prereqs | Mission | Check |
|---|---|---|---|---|
| MFG-01 | Manufacturing Settings | STK-04 | Read Manufacturing Settings. Pick backflush and over-production settings for the factory | Explain 3 settings and why |
| MFG-02 | Workstations, operations and job cards | STK-04 | Battery Line as a Workstation, Pack Assembly as an Operation, one Job Card | Job card time posts to the work order |
| MFG-03 | Yield and process loss | STK-04 | Build 100 battery packs where 1% of cells fail testing. Record the scrap | Finished qty and cost per pack correct |
| MFG-04 | Subcontracting | STK-04 | Bhosari Powder Coaters paints your frames: Subcontracting Order and Receipt | Stock moves out and back correctly |
| BOSS-MFG | Festive Rush | STK-04, STK-05, STK-06, MFG-01 to 04 | Plan from dealer orders, make, test, record scrap, cost it | Stock, cost and plan all tie |

## Track GST: Indian tax inside ERPNext

Tier: Important. Depth cap: level 3. (Fewer tickets, but an Indian customer can't invoice without it.)

| ID | Node | Prereqs | Mission | Check |
|---|---|---|---|---|
| GST-01 | GST basics: CGST, SGST, IGST, place of supply | SB-03 | Tag 10 sales as intra- or inter-state | 10/10 |
| GST-02 | India Compliance setup: GSTIN, GST Settings, accounts | GST-01 | Configure Maharashtra GSTIN | Settings correct |
| GST-03 | HSN, item tax templates | GST-02 | HSN on items, tax templates | Codes set. Rates marked VERIFY |
| GST-04 | GST on invoices | GST-03 | One intra-state and one inter-state invoice | CGST+SGST vs IGST correct |
| GST-05 | Input tax credit | GST-04, SB-07 | Purchase with GST | ITC posted to the right account |
| GST-06 | GSTR-1 and GSTR-3B reports | GST-05 | Generate a month's reports | Tie to GST ledgers |
| GST-07 | e-Invoice and e-Way bill | GST-04 | Read the flow. Sandbox only if available | Explain IRN, QR, e-way bill rules |
| GST-08 | TDS | GST-02, ACC-05 | TDS on a contractor and on rent | TDS deducted. Sections marked VERIFY |
| GST-09 | India Compliance account, credentials and API credits | GST-02 | Find India Compliance Settings and the API account | Explain the 3 causes of GST API errors |
| GST-10 | Purchase reconciliation with GSTR-2A and 2B | GST-05 | Read the Purchase Reconciliation Tool | Explain Only in Books, Only in 2B and Mismatch |
| BOSS-GST | GST Return Day | all GST | One month to GSTR-1 and 3B | Ties to the GST ledgers |

## Track FC: Frappe Cloud

Tier: Core. Depth cap: level 4. (Hosting and billing questions come up the most.)

| ID | Node | Prereqs | Mission | Check |
|---|---|---|---|---|
| FC-01 | Sites and benches | ERP-06 | Explain site vs bench to a client | Quiz 5/5 |
| FC-02 | Plans and regions | FC-01 | Find your site's plan and region | Correct |
| FC-03 | Installing apps | FC-01 | Steps to add India Compliance and HR | Correct order |
| FC-04 | Backups and restore | FC-01 | Find and explain a backup | What is backed up (VERIFY frequency) |
| FC-05 | Updates and versions | FC-01 | version-16 vs develop | Says which branch customers run |
| FC-06 | Custom domains | FC-01 | Plan erp.krantimotors.example | Correct steps |
| FC-07 | Site slow: CPU limits, 504s and analytics | FC-02 | Find your site's analytics and slow requests | Explain daily usage limit and 504 |
| FC-08 | Plans, billing, suspension and dropping sites | FC-02 | Read the billing FAQ | Explain daily billing, inactive vs dropped, suspension |
| FC-09 | Team members and access | FC-01 | Explain dashboard team vs site user | Quiz 5/5 |
| BOSS-FC | The Site Is Down | all FC | A bad day | Where to look, what support covers |

## Track LC: Framework basics (low-code)

Tier: Important, except LC-02, LC-03, LC-04, LC-08 which are Core (custom fields, workflows, print formats and permissions appear in almost every real implementation). Depth cap: level 3 (Core nodes: 4).

| ID | Node | Prereqs | Mission | Check |
|---|---|---|---|---|
| LC-01 | What a DocType is | NXT-01 | Read one DocType | A form and a table, defined once |
| LC-02 | Customize Form and custom fields | LC-01 | Add "Warranty Months" to Item | Shows on Item and invoice |
| LC-03 | Workflows | NXT-09 | Purchase approval above a limit | Test passes |
| LC-04 | Print formats | SB-03 | Branded GST invoice | Meets requirements |
| LC-05 | Report Builder | SB-03 | Dealer-wise sales report | Numbers match |
| LC-06 | Notifications | LC-03 | Alert on low lithium cell stock | Fires |
| LC-07 | When you need code | LC-02 | Server Script vs app vs partner work | Right call on 3 cases |
| LC-08 | Permission levels and user permissions | NXT-09 | Hide one field at level 1. Limit a user to one customer | Test user sees only what they should |
| LC-09 | Email accounts and the Email Queue | NXT-02 | Find Email Account, Email Queue and Default Outgoing | Explain 3 reasons an email doesn't arrive |
| BOSS-LC | Hook or Custom App? | all LC | 4 client requests | Right tool for each, with the catch |

## Track HR: Frappe HR and India Payroll

Tier: Important. Depth cap: level 3.

| ID | Node | Prereqs | Mission | Check |
|---|---|---|---|---|
| HR-01 | Employees, departments, designations | NXT-02, ERP-05 | Create 12 employees | Match world bible |
| HR-02 | Holiday list, shifts, attendance | HR-01 | Factory shifts and check-ins | Attendance correct |
| HR-03 | Leave | HR-01 | Leave policy for factory workers | Balances correct |
| HR-04 | Expense claims | HR-01, ACC-03 | Claim against an advance | Posts to the right account |
| HR-05 | Salary components and structures | HR-01 | Basic, HRA, special allowance. Make one draft salary slip | Structure assigned. Slip totals right |
| HR-06 | PF, ESI, PT, LWF | HR-05 | Apply to eligible staff | Matches hand calculation (VERIFY limits) |
| HR-07 | Payroll run and accounting | HR-06 | One month's payroll (test site) | Slips and JV correct |
| HR-08 | TDS on salary, Form 24Q, Form 16 | HR-07, GST-08 | TDS for the Operations Head | Logic correct |
| HR-09 | Holiday List Assignment (v16) | HR-02 | Submit a Holiday List Assignment for your company | Leave Application submits |
| HR-10 | Leave allocation, carry forward, encashment | HR-03 | Allocation with carry forward max 5 days | Explain why Leave Type list can be empty |
| HR-11 | Shift assignments and auto attendance | HR-02 | Shift Type with holiday list, assignment without end date | Explain Absent on holidays |
| HR-12 | Frappe HR mobile app | HR-01 | Read how the app shows salary slips and check-ins | Explain the Payroll Period permission issue |
| BOSS-HR | Payday | all HR | Payroll for 12 staff | Statutory totals tie |

## Track APP: Other Frappe apps

Tier: Aware, except APP-01 and APP-02 (CRM) which are Important. Depth cap: level 2 (CRM: 3).

| ID | Node | Prereqs | Mission | Check |
|---|---|---|---|---|
| APP-01 | Frappe CRM: lead to deal | SB-01 | Track a new dealer lead to a won deal | Pipeline correct |
| APP-02 | CRM to ERPNext | APP-01 | Deal creates a quotation | Same items both sides |
| APP-03 | Helpdesk: tickets and SLAs | SB-03 | Ticket for a damaged delivery | SLA flow correct |
| APP-04 | POS profile | SB-03, NXT-06 | POS profile for the Experience Centre | Profile works |
| APP-05 | POS sales and closing | APP-04 | 10 sales, close the shift | Closing ties to cash |
| APP-06 | Insights dashboards | ACC-07 | Dealer sales dashboard | Ties to reports |
| APP-07 | Raven | NXT-01 | Channel, mention a Sales Order | Link opens the order |
| APP-08 | Frappe Learning | LC-01 | A short course with a quiz | Learner sees it |

## Track SUP: Support desk (runs alongside the main path)

Tier: Core. Depth cap: level 4.

Real tickets from case-bank.md. A case unlocks when its node reaches level 1. Every main-path session can end with one ticket.

| ID | Node | Prereqs | Mission | Check |
|---|---|---|---|---|
| SUP-01 | Symptom vs root cause | ERP-01 | Read 3 tickets. Write the symptom and 2 possible causes for each | Causes are plausible and testable |
| SUP-02 | The first questions | SUP-01 | For 3 tickets, write the 3 questions you ask before touching anything | Questions narrow the cause |
| SUP-03 | Reproduce on the practice site | SUP-02, NXT-02 | Reproduce one case in your own company | Same error seen. Screenshot |
| SUP-04 | Where to look: Error Log, Email Queue, Stock Ledger, GL, Repost list | SUP-03 | Find each log or report in under 2 minutes | Screenshot of each |
| SUP-05 | The reply: answer, steps, check, takeaway | SUP-02 | Write a customer reply for one case | Rubric pass |
| SUP-06 | Fix, escalate or partner | SUP-05 | Sort 10 cases into fix yourself, escalate to support, send to partner | 9/10 |
| BOSS-SUP | Support Shift | SUP-01 to 06 | 5 mixed tickets in 45 minutes, no hints | 4 of 5 solved with the right cause and a good reply |

## Track IMP: Implementation (the 4-phase method)

Tier: Core. Depth cap: level 4.
Source: a real agile ERPNext implementation plan: 25 tasks in 4 phases (Initiation, Process Mapping, Implementation, Go Live). Projects tend to stall at Go Live, Final Testing and Signoff, and the openings (AP/AR, accounting and stock), so the nodes spend extra time there.

| ID | Node | Prereqs | Mission | Check |
|---|---|---|---|---|
| IMP-01 | The implementation lifecycle: 4 phases, 25 tasks | ERP-06 | Draw the 4 phases and their tasks from memory | All 4 phases, 20 of 25 tasks |
| IMP-02 | Kickoff, project champion, escalation matrix | IMP-01 | Run a mock kickoff with Farah. Name a champion. Write a RACI escalation matrix | Champion named, matrix has 3 levels each side |
| IMP-03 | Implementation priorities: goals to modules | IMP-02 | Turn Farah's goals (cut receivables, on-time dealer and fleet orders, live stock at the Mumbai Hub) into priority modules | Each goal mapped to modules and a measure |
| IMP-04 | Test and production sites | IMP-01, FC-02 | Plan staging and production sites on Frappe Cloud | Explain what moves from staging to production and how |
| IMP-05 | Basic setup checklist and module settings | IMP-04, NXT-02 | Letter head, company details, then Accounts, Stock, Selling, Buying, HR and POS Settings, before any master | Settings sheet with each choice and its reason |
| IMP-06 | Master data templates: collect, clean, reconcile | IMP-05, NXT-10 | Share the module-wise master list with Farah. Clean a messy customer sheet. Reconcile counts after upload | Upload clean. Counts match source |
| IMP-07 | Module-wise scenario mapping | IMP-03, ERP-02 to 05 | Map 10 Kranti Motors scenarios to ERPNext flows | Every scenario has a flow or a gap |
| IMP-08 | Gap document and sign-off | IMP-07 | Sort gaps: standard, configuration, customisation (partner), not now | Gap sheet signed by Farah (role-play) |
| IMP-09 | Configuration pack: users, permissions, print formats, custom fields, workflows | IMP-08, LC-02, LC-03, LC-04, LC-08 | Build the pack for Kranti Motors | Each item listed, planned and done |
| IMP-10 | Openings: accounting, stock, AP and AR | IMP-06, ACC-12 | Collect opening data in week 1. Load it. Reconcile to the old books | Opening TB, stock value and party balances tie to the rupee |
| IMP-11 | Module-wise user training and training sign-off | IMP-09 | 20-minute training for the storekeeper and sales team (role-play) | Training sign-off. 3 trainees pass a quiz |
| IMP-12 | Final testing (UAT) and sign-off | IMP-11 | Write 15 UAT scripts. Farah's team runs them | UAT sign-off with issues closed or deferred |
| IMP-13 | Go live: phases, staging to production, switch-off | IMP-10, IMP-12 | Go-live checklist with rollback plan. Phase 1: sell, buy, stock, accounts. Phase 2: manufacturing, HR, warranty | Checklist complete. Legacy switched off |
| IMP-14 | Hypercare and adoption | IMP-13 | 30-day hypercare log. Watch usage. Hand over to support | Issues closed. Handover note |
| BOSS-IMP | Go-Live Day | all IMP | Run go-live. Sensei throws 3 problems: openings don't tie, a user can't log in, a print format breaks | Each fixed or rolled back with a reason |

## Track CAP: Capstone (Company #1 goes live)

Exams. Each level's exit capstone lives here. See levels.md.

| ID | Node | Prereqs | Mission | Check |
|---|---|---|---|---|
| CAP-00 | One day at Kranti Motors (L1 exit) | ERP-01 | Setup, then one sale, one purchase, one production batch, one journal entry, one salary slip, one CRM lead, one ticket, one Frappe Cloud tour | Every document submitted and read in the ledger |
| CAP-01 | Discovery call with Farah (role-play) | ERP-06 | 30-minute discovery | Requirements doc rubric |
| CAP-02 | Go-live plan and cutover | CAP-01, ACC-12 | Cutover plan for Kranti Motors | Every step has owner and date |
| CAP-03 | Certification prep | BOSS-SB, BOSS-ACC, BOSS-STK, BOSS-HR | Mock oral evaluation | Pass 3 mocks |
| FINAL BOSS | Go-Live Day | CAP-02 | Sensei throws 10 live incidents | All solved with right root cause |

---

## Track TAL: Tally path (last, separate path, Company #2)

Tier: Aware. Depth cap: level 2. TAL-01 to TAL-03 are needed in L3 (read a Tally trial balance).

Opens after BOSS-ACC. Recommended after the Final Boss. TallyPrime Educational mode accepts vouchers only on the 1st, 2nd or 31st of a month.

| ID | Node | Prereqs | Mission | Check |
|---|---|---|---|---|
| TAL-01 | Why Tally matters, and Educational mode | BOSS-ACC | Install TallyPrime. Create "Kranti Motors" | Screenshot shows EDU |
| TAL-02 | Groups and ledgers vs chart of accounts | TAL-01 | Create 25 ledgers under the right groups | Paste List of Accounts, 0 wrong groups |
| TAL-03 | Accounting vouchers | TAL-02 | Enter 15 transactions on valid dates | TB matches key |
| TAL-04 | Inventory: stock groups, items, godowns | TAL-02 | Set up lithium cells, motors, scooters, godowns | Stock summary |
| TAL-05 | Manufacturing journal and BOM | TAL-04 | Make 20 scooters from parts | Stock and value correct |
| TAL-06 | GST in Tally | TAL-03 | Intra- and inter-state invoices | GSTR reports match key |
| TAL-07 | Reports | TAL-03 | TB, P&L, BS, Day Book, outstanding | Explain 3 figures |
| TAL-08 | Tally to ERPNext map | TAL-07 | Map ledger, voucher, godown, stock item, price level | 100% correct |
| TAL-09 | XML export of masters | TAL-08 | Export masters, closing as opening Yes | Master.xml exists |
| BOSS-TAL | Company #2: A Full Year in Tally | all TAL | Run a full year on valid dates | TB, P&L, BS and GST all tie |

## Track MIG: Tally to ERPNext (the finale)

Tier: Important. Depth cap: level 3.

| ID | Node | Prereqs | Mission | Check |
|---|---|---|---|---|
| MIG-01 | Migration strategy and cutover | BOSS-TAL, CAP-02 | Write the cutover plan | Rubric pass |
| MIG-02 | Tally Migrator: masters | MIG-01 | On a separate v16 test site, import Master.xml | Log reviewed. Skips explained |
| MIG-03 | Opening balances and reconciliation | MIG-02 | Load openings | Tally TB equals ERPNext TB to the rupee |
| MIG-04 | What the migrator does not move | MIG-03 | List gaps: history, TDS, payroll, custom fields | Rubric pass |
| BOSS-MIG | The Rupee-Perfect Migration | all MIG | Migrate Company #2 into ERPNext. Farah watches | Zero difference |

## Track AI: AI-assisted onboarding

Tier: Later. Depth cap: level 1 until L5.

| ID | Node | Prereqs | Mission | Check |
|---|---|---|---|---|
| AI-01 | Claude for discovery notes and fit-gap | CAP-01 | Call notes to fit-gap table | Rubric pass |
| AI-02 | Connect Claude to ERPNext safely | NXT-09, FC-01 | Read-only MCP user | Reads, cannot write |
| AI-03 | AI data cleaning for migration | MIG-02 | Clean a messy customer list | Import passes first time |

## New nodes
(Sensei adds nodes here when the learner asks for something not on the map.)
