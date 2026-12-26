# Site facts: what a fresh 16.60 site really does

**The version.** The practice sites run version 16.60 (Frappe 16.60, ERPNext 16.60, both of November 2026). On 25 December 2026 the wizard, the menus, every form, the messages and the reports were compared on a private 16.60 site (with India Compliance 16.12), and 34 clients and all five gradings were entered there again, from the first item to the last ticket: every total matches the coach notes. The clients for Frappe CRM and Helpdesk were entered on CRM 16.1 and Helpdesk 16.2, the versions of the same weeks, and again on CRM 16.10 and Helpdesk 16.4. These two apps have version numbers of their own. Not entered on 16.60: IMP-12 (Tally Migrator) and IMP-14 (Education). The first tries were on newer versions: Frappe 16.68, ERPNext 16.64, India Compliance 16.13, Frappe HR 16.62. The learner's screen still wins. To see the version of a site: the name of the area at the top left, Help, About. A backup goes into the same version or a newer one, never into an older one.

**What newer sites have, and 16.60 has not.** Everything else that this course names is the same.

| On 16.60 | On newer sites (16.61 and later) |
|---|---|
| GST India: one long side menu (Purchase Reconciliation Tool, GST Settings, Bill of Entry, GSTR-1, "GSTR 3B Report", "GST Invoice Management System"), then Reports | Groups: Returns, Input Tax Credit, Reports. "IMS" and "GSTR-3B" are the short names |
| Document Naming Rule is not in the menu. Search for it | In the menu: Data, Naming |
| Manufacturing Settings has no tick for operations. "With Operations" on the BOM is enough | "Enable Operations & Job Cards" in Manufacturing Settings. It is off |
| A bill has no tick "Out of Scope of GST" | It has one (India Compliance 16.13) |
| An expired batch without a manufacturing date is saved, with today as that date | It is refused |
| Free goods on the first bill of an item: the first save can fill the free row (rate 0) with the price of the row above. Type 0 again in the draft and save: it stays | The 0 stays |
| A credit note without a bill brings goods in at their old cost, also with "Allow Zero Valuation Rate" | With that tick they come in at 0 |
| Job work with rejected pieces: their charge is taken from Cost of Goods Sold | It is taken from the job work account. The totals are the same |

The first half is for every case with ERPNext. **"By topic"** below is for Green, Brown and Black: read only the topics of the case. Frappe HR, Frappe CRM and Helpdesk have a part of their own at the end.

**How to use this file.** The learner is stuck, or a check shows a strange number: look here before you guess. Follow the help rule of the belt: first ask them to read the message aloud, then ask what it could mean, then point to the place. Don't recite this list. When the learner's site does something that is not here: write it down in the progress doc, with the message word for word.

## Frappe Cloud: Classic and the new one
There are two now. This part comes from Frappe's docs, read on 26 December 2026. It was not tried, so the learner's screen wins. Ask once which one they use.

| | Classic: the dashboard at cloud.frappe.io | The new one: a server of your own, with Pilot on it |
|---|---|---|
| What costs money | Each site has a plan | The server has a monthly plan. More sites on it cost nothing extra: one server can hold every practice site |
| A new site | Sites, New Site: apps, version, region, name | The server, "Open Pilot", Sites, "New site": "Site name", "Choose apps", "Create Site". Then "Setup site" opens the wizard |
| Another app | The site, Apps, Install App | Marketplace. "Choose apps" shows only what is on the bench. All sites of a bench have the same versions |
| In as Administrator | From the page of the site | The site, the actions menu, "Login as admin" |
| Backup | The site, Backups | The site, Backups, "Back up now". Automatic ones start only after "Enable". All stay on that server until a storage is connected |
| Copy one site into another | Backups, the three dots, "Restore Backup on another Site" | Backups, the actions menu, "Restore…", then "Restore into". Only on the same bench |
| Bring in a backup file | Look for restoring from files on the page of the site | The site, Settings, Danger, Restore, "Upload files". It replaces what is there |
| Drop a site | The site, Actions, Drop site | The site, Settings, Danger, Drop, then type its name |

- **A free trial of the new one** is one site with the app of one product, without Pilot. That is not enough for several clients.
- **These words belong to Classic:** shared and private bench, a site plan with a daily CPU limit, server scripts only on a private bench. For the new one, look into docs.frappe.io/cloud/new before you promise anything.

## Story dates (every case)
The story is in the past, and the site fills in the real today. This causes most of the strange numbers.

| What you see | Why | What to do |
|---|---|---|
| Rate is 0 on a bill, an order or a quotation. The site lets you submit it | Item Price "Valid From" is the real today: by hand, by import with the column empty, and with "Standard Selling Rate" on a new item | Set Valid From to 1 Apr 2026 on all prices. Fix the bills already made |
| "Validity period of this quotation has ended." | Valid Till is before the real today | A later Valid Till |
| An old batch shows a manufacturing date of today, after its expiry | An empty manufacturing date becomes the real today. 16.60 saves it without a word. Newer sites refuse: "Expiry Date must be after Manufacturing Date" | Type a manufacturing date on every batch, best from the pack |
| Days in the dues report look too high | The filter "Age as on" is on Today | Set it to Report Date |
| Stock value or cost of goods sold is a little off after entries in the wrong order | The site corrects later entries in a job that runs every hour (list: Repost Item Valuation) | Wait, reload, compare again |
| The POS screen refuses: "outdated", or "must be on the same day" | POS bills only on the real date, in a till session of the same day | Story bills as Sales Invoice with "Include Payment (POS)" and the story date |
| Requests from the reorder job show today | They carry the real date | Fine |

## The setup wizard (4 screens, seen on 16.60)
1. **Language, Country, Time Zone, Currency.** India fills the other three.
2. **Your account:** name, email, password. On Frappe Cloud this screen may be missing.
3. **A little about you:** kind of work (needed), for whom, team size, what you use today, and four boxes: Accounting, Stock, Manufacturing, Project Management. These are only questions. Nothing is switched off.
4. **Your company:** name, abbreviation (filled in, check it), Company GSTIN (may stay empty), Default GST Rate, Chart of Accounts, Financial Year Begins On (01-04-2026), "Enable Audit Trail". Then "Complete Setup", about half a minute.
- **Abbreviation:** it ends every account and warehouse name. Decide it before the click.
- **Audit trail:** once on, it can never go off, and a submitted trial bill can never be deleted. Leave it off on a practice site. A real Indian company under the Companies Act must have one (VERIFY with the CA). A shop owned by one person need not.
- **No GSTIN typed:** the company gets the GST category "Unregistered" by itself. That is right.

## India chart or Standard chart
The wizard offers "India - Chart of Accounts". "Standard" and "Standard with Numbers" are in the list too. Both work. All White and Yellow cases gave the same totals with both, except IMP-12, which was tried with Standard only. The Green, Brown and Black notes were tried with Standard. Only the names differ:

| The notes say | On the India chart |
|---|---|
| Round Off | Rounded Off |
| Equity (group) | Capital Account. It counts as a **liability** there. That is right |
| Capital Stock, owner's capital | Shareholders Funds, or an own account under Capital Account |
| Retained Earnings | Reserves and Surplus |
| Accumulated Depreciation | Accumulated Depreciations |
| Bank Charges, Employee Advances, Prepaid Expenses, Interest Expense, Interest Income, Customer Advances, Accrued Expenses, Software, CWIP Account | Not there. Make it by hand, under the group that fits. Employee Advances needs the type Receivable |
A check is about the amount and the kind of account. A different name is never a Fix.

## Where things are (menu map, 16.60)
The home page shows app icons: ERPNext, India Compliance, Framework, and Frappe HR if it is there. ERPNext opens with a narrow bar of icons on the left: Setup, Accounts, Selling, Buying, Stock, Manufacturing, Projects, Assets, Quality. Each has its own side menu.
**The fastest way anywhere: Ctrl+K (Cmd+K on a Mac), then type the name.** It also finds what is in no menu: Opening Invoice Creation Tool, Payment Reconciliation, Item Price, Address, Auto Email Report.

| Menu | What is in it |
|---|---|
| Setup | Company, Users. Organization: Branch, Department, Holiday List. Access: Role, Role Permissions, User Permissions. Printing: Letter Head, Print Format. Email: Email Account, Email Template. Data: Data Import. Last: System Settings, Global Defaults |
| Accounts | Chart of Accounts, Sales Invoice, Purchase Invoice, Payment Entry, Journal Entry. Reports: General Ledger, Trial Balance, Profit and Loss, Balance Sheet, Accounts Receivable, Accounts Payable. Banking. Taxes: the tax templates, Tax Withholding Category. Budgeting. Setup: Fiscal Year, Mode of Payment, Payment Terms Template, Accounts Settings |
| Selling | Customer, Quotation, Sales Order, Delivery Note, Sales Invoice. Items: Item, Price List, Pricing Rule. POS. Setup: Customer Group, Territory, Selling Settings |
| Buying | Supplier, Material Request, Request for Quotation, Purchase Order, Purchase Receipt, Purchase Invoice. Setup: Supplier Group, Buying Settings |
| Stock | Item, Warehouse, Stock Entry, Stock Reconciliation. Reports: Stock Ledger, Stock Balance. Tools: Landed Cost Voucher, Quality Inspection. Serial & Batch. Setup: Item Group, Item Attribute, Unit of Measure, Stock Settings |
| Manufacturing | BOM, Production Plan, Work Order, Job Card. Subcontracting. Setup: Workstation, Operation, Manufacturing Settings |
| Projects | Project, Task, Timesheet. Setup: Activity Type, Project Template |
| Data (Framework, or Setup, Data) | Data Import, Data Export. Naming: Document Naming Settings |
| GST India (India Compliance) | GSTR-1, GSTR 3B Report, GST Invoice Management System (IMS), Purchase Reconciliation Tool, Bill of Entry, GST Settings. Reports: GST Sales Register, GST Balance and more |
| Income Tax India (search for it) | Reports: TDS Computation Summary-India, Tax Withholding Details-India. Masters: Tax Withholding Category |
| Frappe HR | Own areas: HR Setup, Leaves, Shift & Attendance, Payroll, Expenses, Recruitment, Tenure, Performance, Tax & Benefits |
- **Export a report:** the three dots at the top right, Export (Excel or CSV). **Export a list:** tick the rows (the box at the top takes all), then Actions, Export.
- **Numbers:** Document Naming Settings has three tabs. The counter is in "Update Series Counter": pick the Prefix, then "Update Series Number".
- **On a submitted bill:** the button Create holds Payment, Return / Credit Note, Delivery Note, Payment Request.
- **A past date on a bill:** tick "Edit Posting Date and Time" first.
- **A bill with a price that was wrong:** after the price is fixed, pick the item in the line again. The old rate stays otherwise.

## Who may do what (ready-made roles, tried by signing in as each one)

| Role | Can | Can't |
|---|---|---|
| Sales User | Make customers, quotations, orders, delivery notes. Rates fill in by themselves | Open or make a **Sales Invoice**, see dues, profit, bank, stock balance, the price list |
| Accounts User | Bills, payments, journals, dues, **and Profit and Loss, Trial Balance, all ledgers** | Make a customer or a quotation, change prices |
| Auditor | Trial Balance, Profit and Loss, ledgers, purchase bills, journals. Reads only | Open a **sales bill** or the dues report |
| Stock User | Receipts, stock entries, delivery notes, Stock Balance. **Sees buying rates and stock value** | Bills, dues, profit, Stock Reconciliation (that is Stock Manager) |
| Purchase User | Requests, purchase orders, receipts. Reads purchase bills | Pay |
| Sales Master Manager | Change prices | Sell |
| System Manager | Users, imports, settings | Business papers. Add the other roles |
- Roles add up. An owner who sells and looks at money needs several.
- **"The counter boy must bill, but not see the profit."** No ready role does that. Make an own role, for example Counter Billing. In Role Permissions give it read, write, create, submit and print on Sales Invoice and Payment Entry. Give the user Sales User plus this role. Tried: he bills and takes the money, and Profit and Loss and the dues report stay closed.
- **"Staff must not change a rate."** Customize Form for Sales Invoice Item: Perm Level 1 on Rate, Price List Rate, Discount (%) and Discount Amount. Accounts Manager has level 1 already, so the boss can still change it. Tried: the counter user sees the rate and can't type in it. It locks the screen, not a data import. On the POS screen it is a tick in the POS Profile: "Allow User to Edit Rate" off.
- **"A salesman sees only his own dealers."** User Permission: Allow = Customer, one row for each dealer, for all document types. Tried: the list shows only them. He can't make a new customer then. Someone in the office does it and adds the row.
- **A CA who only checks:** Accounts User is the simple answer. Auditor alone can't open sales bills.
- One change in Role Permissions counts for the whole site. Write it in the handover note.

## Not there on a new site
- Item tax templates for GST: 5, 12, 18, 28 percent, Nil-Rated, Exempted, Non-GST. No 40 percent.
- Fiscal year: only the year chosen in the wizard. Opening bills from before it need the older year first.
- Units: no Pack, Coil, Strip, Tablet, Capsule, Length, Pcs. There are Nos, Box, Set, Pair, Kg, Meter, Square Foot, Hour.
- Modes of payment: Cash, Cheque, Credit Card, Wire Transfer, Bank Draft. No UPI. Each needs an account for the company.
- Warehouses: Stores, Work In Progress, Finished Goods, Goods In Transit.
- Item attributes Size and Colour exist already, with their own values.
- HSN list: often only the 8-digit code (flour 11010000). Not found with 6 digits? Type 4 digits and pick.
- Batches: off, until Stock Settings has "Activate Serial / Batch No for Item".
- Overseas bills: off, until GST Settings allows overseas transactions.

## Messages and what they mean

| Message | Meaning |
|---|---|
| "HSN/SAC Code is required", "should be 6 or 8 digits long" | Needed on every item you sell, also before GST registration |
| "The check digit validation has failed" | A digit in the GSTIN is wrong. Ask the client, never guess |
| "First 2 digits of GSTIN should match with State Number" | State in the address and GSTIN don't fit. One of them is wrong |
| "Postal Code ... is not associated with ..." | Pincode and state don't fit |
| "Transaction Name must be 16 characters or fewer" | The bill number is too long. `.FY.` gives 2026-2027, `.TFY.` gives 26-27 |
| "Cannot delete or cancel because ... is linked with GL Entry" | A submitted document stays, even when cancelled. Use a TEST- series for trials |
| A bill with a number you used in a trial is refused. Error Log: "Duplicate entry" | The cancelled trial bill still holds the number. Use TEST- numbers in trials. Before go-live only: Accounts Settings, "Delete Accounting and Stock Ledger entries on deletion of transaction", delete the trial bills, switch it off again |
| "... units of Item ... needed in Warehouse ..." | Not enough stock there. Move it first. Never switch on negative stock |
| "quantity must be positive number" | No minus lines on a normal bill. Make a return |
| "You had ... errors while creating opening invoices" | The reason stands in the Error Log. Rows that worked are already in |
| "Account type should be set Payable for payroll payable account" | Give the account Payroll Payable the type Payable |
| "Employee advance account ... should be of type Receivable" | The ready account has the wrong type. Make one with type Receivable |

## Behaviour worth knowing
- **Credit and debit notes** don't close the old bill by themselves. "Update Outstanding for Self" is ticked: untick it before submit, or join them in Payment Reconciliation.
- **Data Import:** one unknown word in a link column (unit, group, state) stops the whole file until it is mapped or fixed. One date style per file. A customer with a name that exists is refused in an import; typed by hand it becomes "Name - 1".
- **Numbers:** a draft takes a number. Deleting the newest draft gives it back.
- **Opening entries:** profit and loss accounts are refused, stock accounts are refused in a journal, stock comes in by Stock Reconciliation.
- **Payment in another currency:** the difference between the dollars' worth and the money received goes to Exchange Gain/Loss by itself. A bank charge is moved from there with a journal.
- **POS screen:** it shows every item, raw materials too, with a price of 0. Choose the selling groups in the POS Profile, table Item Groups. A sale: tap the item, Checkout, payment mode, Complete Order, Yes.
- **For people who come from Tally:** the report **Day Book** (new in 16.60) shows all vouchers of a day, "Detailed" opens each one. **Banking** (Accounts menu) takes the bank's file, matches the lines, and has rules for lines that come every month. The older one is called "Bank Reconciliation (old)".
- **Proforma Invoice** (new, switched off): Selling Settings, "Enable Proforma Invoice". Then Create, Proforma Invoice on a submitted Sales Order, by quantity or by amount. GST comes on top. Nothing goes to the books.
- **Item Where Used** (new report): every parts list that has this item.
- **Block Customer** (on the customer, new in 16.60, with a Release Date): orders, deliveries and bills are refused, "... is blocked so this transaction cannot proceed". Quotations and returns are not. The date ends the block, it doesn't start one.
- **BOM Creator** makes a parts list from a file: a 3D model (.step, .stp) or a list (.csv) with the columns Level or Item Number, Part Number or Part Name, Quantity. Not from a flat drawing (.dwg, .pdf). A unit in the file is not read, the item's unit counts. Submit, then Map Items > Suggest Items, then Create BOMs. "New Revision" shows what changed. Rows typed by hand stay when a file is read: everything twice. "Create Missing Items" stops on an Indian site: "HSN/SAC Code is required".
- **Addresses in the browser** start with `/desk/` in v16. Old `/app/` addresses still work.

## Rules without code (Automation Flow, seen on 16.60)
Desk, Automation, **Automation Flow**. The site marks it as "Experimental": try it, say so, have a plan without it.
- When: a document is created, updated or submitted, a field changes, some days before or after a date, at a fixed time. Match Fields: conditions like in a list filter.
- What: Set Field Value, Create Document, Increment Field Value, Send Notification, Assign to User, Call Webhook, Run Script. The parameters are typed as text, for example `{"field": "priority", "value": "Urgent"}` with the field's internal name. "Test Run" tries it on one document.
- It runs a moment after the save. If it fails often, the site switches it off and writes the reason into the flow. Each run leaves an Automation Run.
- **In the CRM** the same thing is called **Workflow Automations** (Settings, Automation & Rules), with a drawing board and a Test Run. More starts (a deal changed stage, the prospect replied, a task is overdue) and more steps (Wait, If, Notify in CRM, Email the Lead or Deal). Tried: "when Status changes, set Probability", and "a new lead, wait three days, still New, ring the bell". A Data Import starts them too: switch on after the import. In a condition only `doc` is known, not `frappe`.
- Older and not experimental: Assignment Rule, Notification (also days before or after a date), Auto Email Report, Auto Repeat.

## By topic (Green, Brown, Black)

**Tax papers (India)**
- "Download JSON" for an e-way bill works without API access. The e-invoice button needs it. In the sandbox, test GSTINs replace the real ones.
- A bill with only exempt goods gets no e-invoice: "Do Not Generate".
- There is no "GST 40%" template on a new site.
- Reverse charge on sales needs "Enable Reverse Charge in Sales Transactions" in GST Settings. On purchases: "Is Reverse Charge" on the bill.
- "Is Ineligible for Input Tax Credit" on an item puts the GST into its cost.
- A journal with a GST account asks for the Company GSTIN when there are two.

**Two GSTINs, several companies**
- Branch in another state: one address per GSTIN, an internal customer and an internal supplier. The transfer is a sales invoice to ourselves and a purchase invoice from it. The company needs the "Unrealized Profit / Loss Account".
- The site picks the company address by itself, and may pick the wrong one. Look at Company GSTIN on each bill.
- Group: add accounts in the parent company, the child refuses. An item needs a tax row for each company. The Consolidated Financial Statement adds up, it takes out nothing.
- An inter-company bill needs a price list that is ticked for buying **and** selling.

**Batches, serials, quality**
- A new batch name can't be one that exists, even for another item.
- An expired batch is refused on submit in a sale and in a Material Receipt. Material Issue and Material Transfer work. Expired goods from a customer: credit note with Update Stock. On 16.60 they come in at their old cost, also with the tick "Allow Zero Valuation Rate": write the value off when they are thrown away. Newer sites bring them in at 0 with the tick. That note can't be cancelled later.
- "Pick Serial / Batch Based On" = Expiry takes the batch that ends first, even if it ends next week.
- "Quality Inspection is required for Item ...": the item has "Inspection Required before Delivery". A failed value sets the inspection to Rejected, and the bill stops too. The goods are gone already and the bill must exist? Stock Settings, "Allow to make Quality Inspection after Purchase / Delivery", for this bill only. ("Action if Quality Inspection is not submitted" = Warn doesn't help when there is no inspection at all.)
- A serial that is sold: "You cannot outward following Serial No as either they are Delivered, Inactive or located in a different warehouse". "Serial No Ledger" shows the life of one number.
- A second item with the same barcode is refused.

**Making things**
- Operations: tick "With Operations" on the BOM. Newer sites also need "Enable Operations & Job Cards" in Manufacturing Settings.
- "Finished Goods based Operating Cost" on a BOM is per **one** piece. The cost of a second product typed by hand is for the whole BOM quantity.
- Default warehouses for work in progress and finished goods, and the "Default Operating Cost Account", are in the Company now.
- Second products: Type (By-Product, Co-Product, Scrap) and Valuation Type (Manual, to type the value).
- Without a BOM or a value: "Valuation Rate for the Item ... is required". Set Valuation Type to Manual.
- Job work: rejected pieces come in with value 0, the good ones carry the cost. The job worker's charge for the rejected ones is taken from Cost of Goods Sold on 16.60, and from the job work account on newer sites. The total is the same. Scrap is counted for good pieces only. The report "GST Job Work Stock Movement" needs the Original Document References filled.
- "Is Customer Provided Item" needs "Allow Purchase" off.

**Schemes, limits, dues**
- Pricing Rule 10 + 1: with "Is Recursive", 35 pieces give 3.5 free. Tick "Round Free Qty". The free line comes in the browser, when the item is typed.
- A credit limit below what the customer owes today, open orders too, is refused. Above it: "Credit limit has been crossed for customer ...", with the name of the person who can open it. **Where it stops:** normally at the order. A bill made from an order that is in passes without a check. Tick "Bypass credit limit check at sales order" on the row of the limit, and the order goes in and the bill is stopped.
- One person who sells and buys: Accounts Settings, "Enable Common Party Accounting", plus a Party Link. A bill is then set against his other account by itself.
- **The first income account typed by hand on a bill becomes the item's own default,** if the item had none. An export bill can turn the next domestic bill into Export Sales. Set the income account on the item first.
- Payment terms with 95% and 5% give two due dates on one bill: money kept back stays visible by customer. Percentages count the total **with** tax.
- A bill made from an order can't go above it: "over limit". 
- A project's "Total Billed Amount" stays old until the night: Selling Settings, "How often should sales data be updated in Company/Project?" is on Daily. Set it to Each Transaction. The Profit and Loss report with the project filter is right at once.
- A credit note against a bill can't have a rate above the bill's rate. A price cut is quantity x small rate, not 1 x a big number.

**Foreign money**
- Give each foreign customer a receivable account in his currency before the first bill.
- Rates come from an outside service for the real today. On story dates type the rate.
- Book the payment in full at the day's rate. Bank charges: an own small journal. Typed as "received less", they become an exchange loss.
- Use "Get Advances Received" on the bill. The gain is then booked on the bill's day.
- Revaluation needs the "Unrealized Exchange Gain/Loss Account". It is empty on a new site.
- Landed Cost Voucher works on a purchase invoice with Update Stock. It changes the cost on the day of the bill.

**Outside India (ERPNext without India Compliance)**

| Country | What the wizard makes | Watch |
|---|---|---|
| United Arab Emirates | VAT 5%, Zero, Exempted, Excise. Fields VAT Emirate, Company TRN, Arabic name. Report UAE VAT 201 | The company address needs its Emirate, and "UAE VAT Settings" the account. Zero-rated counts only customers abroad. Box 9 needs a field on each purchase bill |
| Kenya | one VAT 16% | No eTIMS in the product |
| United States | sales tax 4%, 6%, 6.25%. **6% is the default** | Take the default off |
| Malaysia | GST 5%, 6%, 10%. **6% is the default** | Out of date since 2018. Take it off |
- AED, KES and MYR bills are rounded to the whole unit, until Global Defaults has "Disable Rounded Total". USD bills are not.

**People and pay**
- Once an income tax component exists, each employee needs an Income Tax Slab in the assignment. The slab needs the Tax Relief Limit **and** the Marginal Relief Limit.
- Users by Data Import with the column "Role Profile (Role Profiles)": 183 users in seconds.

**Big files and languages**
- A Stock Reconciliation above 100 rows, and more than 10 students in one go, run in the background. Wait for the job.
- Languages in version 16: Hindi for about 84% of ERPNext. No Marathi, Gujarati, Telugu, Kannada or Punjabi. The Tamil file is empty.

**Tally Migrator app, version 1.0.0** (tried in IMP-12 on ERPNext 16.64. A new version is being built, so look at the app first)
- It stops at the opening stock: it looks for the default warehouse in Stock Settings, and that field moved to the Company. The opening stock also lands on the real today.
- Opening bills lose their age, the profit and loss stays in Temporary Opening, and Tally's GST ledgers stand beside those of India Compliance.

## Frappe HR: leave, claims, shifts, hiring, pay
**Leave**
- A Leave Policy Assignment in the middle of the year gives the **full** yearly number for every type that isn't earned leave. Only earned leave is shared by months. For the rest of the first year: import Leave Allocations with the balances.
- Monthly credits run up to the real today.
- Over New Year: "Application period cannot be across two allocation records". Two requests, one for each year.
- After the year-end run with carry forward, a December request is refused: "Leave cannot be applied/cancelled before 01-01-2027, as leave balance has already been carry-forwarded". Way out: Leave Adjustment, Reduce. Sick leave and leave without pay still go in.
- A new closed day doesn't correct leave that is approved already. Cancel it and enter it again.
- Comp-off needs an attendance "Present" on that day, and a Leave Period. Optional days need a Leave Period with "Holiday List for Optional Leave".
- A person can approve his own leave, until HR Settings has "Prevent self approval for leaves even if user has permissions". The same tick exists for expense claims.

**Logins**
- "Create User Permission" on the Employee is ticked and locks the login to that one person. An HR Manager then sees one employee. Take the tick off and save.
- The role Employee disappears from a login that has no employee yet.
- A lead sees only the requests that name him as approver.

**Expense claims and advances**
- "Account is required": the company needs a "Default Expense Claim Payable Account" (type Payable). Every line needs a cost centre. The advance account must be Receivable.
- What is left of an advance comes back with "Return": it makes a Journal Entry.

**Shifts, punches, overtime**
- "Allow check-out after shift end time (in minutes)" is 60. Who works two hours longer is **Absent** that day. Set it as long as the longest overtime. Shift and both windows together must stay under 24 hours.
- The shift plan goes in before the punches. Otherwise "Fetch Shifts" on the punches.
- "Absent" is written only in the shift that a worker has at the end of the period. For the payslip: "Consider Unmarked Attendance As" Absent.
- Night shifts: "Last Sync of Checkin" on the afternoon after the last night.
- "Allow Overtime" pays every minute above the shift: no minimum, nobody asked, nothing on Sundays. Overtime Slips by import: bring them in as drafts, then submit.
- A punch number belongs to one person for ever, also after he left.
- A punch that comes too late gets "Skip Auto Attendance". Cancel the attendance of that day first.

**Hiring**
- Every applicant needs an email, and it becomes the name of the record. The tick against doubles compares only the email, for one opening.
- The vacancy check counts every submitted offer, also a declined one: "There are no vacancies under staffing plan". Cancel the declined one.
- Onboarding can't begin before the joining date. Import of onboardings: first "Allow Import" in Customize Form.
- No age check. A submitted interview doesn't change the applicant.

**Pay and income tax (India), tried on 16.60 with 60 slips a month**
- **Starting in the middle of the tax year:** the Salary Structure Assignment starts on 1 April (or on the joining date) and carries "Taxable Earnings Till Date" and "Tax Deducted Till Date". With a later date the rent exemption counts only the months after it. Both fields can be changed after submission, also by import. A second assignment in the year needs both figures again.
- Old regime: a slab with "Allow Tax Exemption", Basic and HRA Component on the Company, categories for savings and insurance (a new site has none), an Employee Tax Exemption Declaration with monthly rent and "Rented in Metro City" (half of Basic. VERIFY: also Bengaluru, Hyderabad, Pune, Ahmedabad since April 2026). Professional Tax: tick "Exempted from Income Tax".
- Professional tax in one formula by `branch`, `gender`, `gross_pay`, and February: `getdate(start_date).month == 2`. The preview on the structure doesn't know the branch, the real slip does.
- Tax is spread over the months that are left. It never goes below zero.
- **ESI** counts on Basic and DA since 21 November 2025, not on the whole pay, and the limit of 21,000 looks at the same wage (section 2(88) of the Code on Social Security, circular of ESIC of 11 December 2025). House rent, conveyance, overtime and special expenses stay outside, as long as they are not more than half of the pay. Formula: `ceil(round(BD * 0.0075, 2))`, with a condition on Basic, not on `base`. Old Excel files and many consultants still take the whole pay.
- **India Payroll**, Frappe's own free app (tried: 16.3.1 on 16.60, three clients, 626 slips): PF, ESI, professional tax and welfare fund by state without a formula, the employer's split, a register for each, the text file for the PF portal, a page that compares both tax regimes, Form 16 and the quarterly return through an outside service. Set per person on the Salary Structure Assignment (state, "EPF Applicable"), switched on in Payroll Settings. PF came out the same to the rupee everywhere. **Check before the first real month:** (1) ESI keeps the paise, it doesn't round each person up. (2) Gujarat: it takes professional tax from exactly 12,000, the schedule says nil up to 12,000. (3) Haryana's welfare fund: 34 from everybody, the rule is 0.2% and at most 35. (4) The page for the two regimes takes the base of the assignment as Basic. If base is the gross, the rent exemption is wrong. (5) An own component called "ESI" stays beside the app's "Employee State Insurance": cut twice. Own lines out first.
- A Payroll Entry with more than 50 slips is cancelled in the background. It takes slips and entries with it.
- **Late raise:** document Arrear. **A day that was no absence:** Payroll Correction. Both need submitted slips on the site and the tick "Arrear Component" on the components ("No arrear details found"). Payroll Correction adds PF also for people at the PF limit: remove that line.
- **A last day:** relieving date, slip, Gratuity (the Indian rule is there, add Basic to it: "No applicable Earning components found"), Leave Encashment (amount per day on the assignment), then Full and Final Statement, where you pick the documents yourself.

## Frappe CRM
Tried on CRM 16.1 (November 2026, the time of 16.60) and on 16.10 (December). Same on both, unless it says "newer". The number stands in the Desk under Help, About.
- **Where things are:** on the left Dashboard, Leads, Deals, Contacts, Organizations, Notes, Tasks. Settings is behind the name at the top left: Dashboard (currency, "Enable Forecasting"), Users, Invite User, Sales Hierarchy, Accounts and Templates (email), Assignment Rules, SLA Policies, Forms, Lead Syncing. Import and Export: any list, the three dots. Stages, sources and lost reasons are lists in the Desk: CRM Deal Status, CRM Lead Source, CRM Lost Reason.
- **First look:** an admin first gets a guided setup (email, leads, team): "Skip setup" needs a second click. The Getting Started panel covers Filter and Columns until you close it.
- **Selling to people, not firms:** the Deals list shows Organization and Annual Revenue. Without an organization every row has no name and Rs 0.00. Give each home or person an Organization with that name (type it on the lead before converting), and swap Annual Revenue for Deal Value under Columns.
- **The chance of a deal is set once, from its first stage.** Moving the deal doesn't change it. The forecast is wrong until somebody types the new chance.
- Keep one stage with the type Open, or "Convert to Deal" stops ("list index out of range"). The deal page has no field for the value until you add it. With forecasting on: "Expected deal value is required." The currency can be chosen once.
- **Import:** organizations, contacts, deals, then notes. A contact takes any spelling of its company without a word. A deal refuses it: "... is not a valid Organization". The owner is the login, not the name. No warning about a double phone or email.
- **Every won deal gets today as its Closed Date**, whatever the file says. Second import: "Update Existing Records" with ID and Closed Date. A deal in dollars gets today's rate from the web: Exchange Rate in the same second import.
- Every imported deal gives its owner a to-do and a bell, also deals that are over.
- "You do not have import permission for FCRM Note": nobody has it on a new site. Role Permissions Manager, FCRM Note, System Manager, tick Import. The same for CRM Product.
- **The dashboard after a move:** won deals and the forecast go by Closed Date. "Sales trend" and the charts by source and by person go by the day of the import. "Avg. time to close a deal" is below zero. On 16.1 the forecast line of past months also counts lost deals. Newer: not.
- **Who sees what:** a Sales User sees leads and deals that he owns or that are assigned to him. Change the owner, and the old one still sees the deal until he is taken off "Assigned To". Somebody on top of others in the Sales Hierarchy sees theirs. A Sales Manager outside the tree sees all. Companies and people are open to all. Notes too on 16.1. Newer: only the notes of the own deals.
- A Sales User may export and delete by default. Role Permissions Manager takes it away.
- **A promise on answers (SLA):** a new site has none. The clock starts when the record is made on the site, and for an old record at its next save. Keep imported ones out with a condition on a tick of your own.
- The team's logins stand among the contacts. Deleted, they come back when the login is saved.
- **A phone number only once:** Customize Form, CRM Lead, Mobile No., tick Unique. Then every second one is refused, in the form, the import and the web form: "Mobile No. ... already exists". Only if all numbers are written in one way (+91 and ten digits).
- **Who is away gets no new leads:** the person sets himself to Unavailable (click on your own picture). A rule takes Active people first, then Away, and only then the rest. **A login that is switched off still gets leads from a rule**: take the person out of the rule.
- **Handing over a leaver's leads, in this order:** 1. out of the rule, 2. filter Lead Owner, tick all, Clear Assignment (this empties the owner too), 3. Lead Owner in bulk, 4. the same for deals, 5. tree and login. The other way round takes the leads away from the new owner.
- The Sales Hierarchy needs its switch in Settings. The head of sales stays outside the tree, or he no longer sees records without an owner.
- **The promise for a first call** stops with Communication Status "Replied". A new status or a call written by hand doesn't stop it. A lead at night shows the next morning.
- WhatsApp: since December 2026 with Frappe's own app WhatsApp, before that with a community app. Both need a business account at Meta.
- **The first page of Deals:** the list itself, or a saved list that is public and has the tick "Is Default" (Desk, CRM View Settings). Then it is the first page for everybody, also when it shows nothing. Deleting it helps at once. Newer: the tick does nothing, but an old one keeps its effect until the list is deleted. One public list "Open deals" (Status not in Won, Lost) is enough for a team: a Sales User sees his own deals in it, a manager all.
- **Two values on a deal.** With forecasting on, the window for a new deal asks for Expected Deal Value. Deal Value stays 0. The dashboard's averages and the chart by salesperson use Deal Value, the forecast line uses the expected one. Show the expected one in lists, type Deal Value when the deal is won.
- **A field that is a must and stands nowhere on the screen** stops everything: a new deal ("Value missing for CRM Deal: ..."), a move ("Mandatory fields required: ...") and an import. Look at Custom Field in the Desk, filter Mandatory.
- **A Notification on Status mails for every move by hand or in bulk.** An import stays silent as long as "Don't Send Emails" is ticked (it is by default). Merging two stages is silent too. Without a mail account the site says "Please setup default outgoing Email Account from Tools > Email Account" and the Error Log gets "Failed to send Notification".
- **A sum of an own field by month** (lifts, units): the CRM's own charts can't. Desk, CRM Deal, Report View, Add Group: Expected Closure Date, Sum, the field. Save As, then "Setup Auto Email" sends it every week. The mail calls the column "Sum of No Label".
- **Who opens it?** User, Last Login. And the list of open deals sorted by Last Modified: it shows in one look who works in it.
- **CRM beside ERPNext on one site.** Two switches: in the CRM (Settings, ERPNext) and in ERPNext (CRM Settings, "Enable Frappe CRM Data Synchronization"). Only the first one on, and a deal can't be Won: "Frappe CRM data synchronization is not enabled on ERPNext...".
  - The switch gives the role Sales User the right to create and delete **items** in ERPNext. Take the ticks off and leave the line with Read: a deleted line comes back at the next save.
  - All items become products in the CRM, with the price 0: it takes "Standard Selling Rate" of the item, not the price list. New products are made in ERPNext ("ERPNext integration is active. Create an Item in ERPNext..."). Disabling a product disables the item.
  - A won deal, or an order from the CRM's quotation, makes the customer in ERPNext. The exact name decides if it is a new one. A new one has no group, no tax number, no address. Merging two customers in ERPNext leaves the old name on the deal.
  - A quotation made from a deal has no tax and the company's own state as place of supply. After an address of another state: "Cannot charge IGST for intra-state supplies" until Place of Supply is right.
  - An order in ERPNext doesn't move the deal to Won. Newer: a switch for it.
- **A form for the website:** Settings, Forms. Source is "Web Form". The field is Phone, not Mobile No. The areas need "Grant Access". An assignment rule runs once: if the area changes later, the person stays.

## Helpdesk
Tried on Helpdesk 16.2 (November 2026, the time of 16.60) and on 16.4 (December). Same on both, unless it says "newer".
- **Where things are:** Tickets, Knowledge Base, Customers and Contacts on the left. Settings is behind the name at the top left: Email Accounts, Agents, Invite Agents, Teams, SLA Policies, Business Holidays, Assignment Rules, Saved Replies, Knowledge Base. On a ticket, Reply and Comment stand side by side: one goes to the customer, the other stays inside. Ticket types, statuses and the template of the form are lists in the Desk.
- **First wall on a new 16.2 site:** a new holiday is refused with "Value cannot be changed for Description". The reason is the sample ticket "Welcome to Helpdesk". Closing it gives the same message. **Delete it**, then the holidays go in. Newer: repaired.
- The ready holiday list ends on 1 January: first a later To Date.
- **Targets count working time.** "1 day" is 24 working hours. Working hours can have a break.
- "Unable to send email. Please setup default outgoing email account.": Settings, General, "Skip email workflow" on a practice site.
- **Phone customers:** the form for a new ticket has no field for the caller, and a contact needs an email ("At least one email address is required"). Way out: fields of your own for name and mobile, put into the HD Ticket Template "Default". A field shows in the form only when it is in the template. "Required" there counts for the form, not for an import.
- **Old tickets by import:** "You do not have import permission for HD Ticket": nobody has it on a new site. Role Permissions Manager, tick Import. The status in the file is ignored, all come in as Open: second import with ID and Status. The clock starts at the import. The column "SLA Creation" brings the true start, and then old tickets are late from the first minute. Without a contact in the file the importer's own name stands on each ticket.
- **Teams:** each new team gets an assignment rule of its own, and it gives out tickets at once, also at an import. A ticket without a team goes to nobody. When the team changes, the ticket gets a new person. Every agent sees all tickets. "Restrict tickets by Team" hides those of other teams, also from a manager who is in no team.
- A status with the category Paused stops the clock. "% SLA Fulfilled" on the board counts only solved tickets.
- Merging tickets of two companies gives no warning. Each would see the other's messages.
- **Closed teams** (Restrict tickets by Team): agents see the tickets of their team, what is assigned to them and what they wrote. An Agent Manager in no team sees no ticket, but the board with all numbers. "Ignore Restrictions" on a team opens everything for its people. Side doors: a System Manager can read the messages in the Desk's list "Communication" and can join any team without a trace. Comments written in the Desk are open to all agents.
- **A customer or employee can't fill in Team, Type or Priority** on the page for customers: the site drops it. So their tickets come without a team. Way out: an own field (Department), and an Automation Flow that sets the team.
- **Deleting a ticket:** an agent can't, an Agent Manager can, in his own team. "... is linked with Automation Run ...": delete the run first. The text stays in "Deleted Document".
- **An article for everybody has two locks:** its own access (Public) and Settings, Knowledge Base, "Make knowledge base public".
- **"Replied" stops the clock for the repair too.** The first answer counts with a written reply, or with the status Replied. After a reply the ticket can stay Open, and the clock runs on.
- **A ticket that an agent writes for a caller** carries the agent as "Raised By (Email)". The caller doesn't see it on the customer page, and the reply goes to the agent. Put "Raised By (Email)" into the template (Agents). The first save ignores it: fill it in after "Create ticket".
- **Different promises for different customers:** a field on HD Customer, a field on HD Ticket with "Fetch From" `customer.<field>`, and the SLA condition on the ticket's field. With "Fetch on Save if Empty" the ticket keeps the contract of its first day. Around the clock: 0:00 to 23:59 and a holiday list of its own, an empty one. A promise without a repair time shows "Resolution: Overdue" from the first minute: write a long time instead.
- **Who belongs to a customer:** the list Contacts on the customer's page in Helpdesk. Only then a mail from this person gets the customer, the contract and the promise. "Is Manager" there: sees all tickets of the customer. Others see their own.
- A ticket without a team goes to nobody, because the ready rule "Support Rotation" is off and has no people. A person's status "Unavailable" keeps a rule from giving him tickets, unless he is the only one.
- **Helpdesk beside ERPNext on one site:** Desk, ERPNext HD Settings, Enabled. New customers come over by themselves, old ones with "Sync Customers", people linked in ERPNext don't. **A customer deleted in Helpdesk is deleted in ERPNext too**, if no document hangs on it. Back: Deleted Documents, the Customer first. A Link field to an ERPNext list (Serial No) needs a right to read for the role Agent.
- **Coming from another helpdesk.** Tickets first, then the messages, then the statuses: every message that comes in opens its ticket again. Messages go into the Desk's list Communication (Reference Document Type HD Ticket, Reference Name, Sent or Received, Date, From, From Full Name, Email Account): they keep their old names and dates. The Description becomes one more message, by the importer, with today's date.
- **An answer to a mail from the old desk** finds its ticket only by the subject and the sender, 60 days back. So the subject must stand in the import exactly as in the customer's mailbox, with the old number: `[#21249] Date change`. The old number can't become the ticket's number. Two short mails with the same subject from one person land in one ticket.
- **From which address does an answer leave?** From the one the last message came to. A ticket made on the phone has none: it leaves from the default outgoing account. If an agent has two linked addresses, a box "From" appears. It doesn't look at the ticket.
- **When a shift ends:** new tickets go only to people with the status Active. What somebody has, stays with him. "Assign" in the list adds a second person. A new team moves the ticket to somebody of that team who is there. After "Clear Assignment" (Desk) nobody has it until the ticket is saved again.
- **Saved replies use the fields of the ticket and of the agent.** {{ contact }} is the customer. {{ first_name }}, {{ full_name }} and also {{ name }} are the agent: {{ name }} prints his login, not the ticket's number. Marks of another tool ({{ticket.id}}): an error on 16.2, a hole on newer versions.
- **One answer to many tickets:** tick them in the list, Reply. Each customer gets his own mail.
- A promise can look at dates: a condition in the Desk with `frappe.utils.getdate(doc.opening_date)`.
- WhatsApp: newer versions (16.4) have it built in, with Frappe's own app WhatsApp. 16.2 has not.
