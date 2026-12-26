# Kata bank: where would you look?

A kata is 10 minutes, once a day. Three sources:
1. **Library tickets** (`case-bank.md`, 125).
2. **Hypercare tickets** of cases you have finished (from each case's coach notes, section 8). Never from a case you have not done.
3. **Quick looks** (below). Each has one best place to look. Two minutes each. Do five in a row.

**How Sensei runs a quick look:** show the question only. The learner names the place and what they expect to see there. Then show the answer. 2 points: right place 1, right reason 1.

Report and form names were checked against the public source on 26 Dec 2026 (ERPNext and Frappe HR 16.60, Frappe CRM 16.1, Helpdesk 16.2). If your screen shows another name, the screen wins.

| ID | A client says | Best first look | Why |
|---|---|---|---|
| Q01 | "Who owes me money, and since when?" | Accounts Receivable | Shows each open bill with its age |
| Q02 | "What is my stock worth today, godown by godown?" | Stock Balance | Quantity and value for each warehouse |
| Q03 | "Stock was 40 yesterday, today 28. Who took it?" | Stock Ledger | Every movement with its document |
| Q04 | "The trial balance has something in Temporary Opening." | General Ledger, filtered on Temporary Opening | Shows which opening entry has no partner |
| Q05 | "Customer says he paid. Bill still shows unpaid." | Payment Entry of that customer, unallocated amount | The money came in but isn't linked to the bill |
| Q06 | "I have an advance and a bill for the same customer. Join them." | Payment Reconciliation | Links payments to invoices after the fact |
| Q07 | "Why does this bill show IGST?" | The place of supply and the addresses on the invoice | The state decides the tax type |
| Q08 | "New item will not save. It asks for HSN." | GST Settings, HSN/SAC check, and the item's HSN field | The check is on by default for items you sell |
| Q09 | "Staff can't see the Buy menu." | The user's roles, and the module settings of the user | No role, no menu |
| Q10 | "User can open it but can't submit." | Role Permissions Manager for that document | Submit is a separate right |
| Q11 | "What changed in this invoice, and who did it?" | The timeline at the bottom of the document, and Version | Keeps who, when and what |
| Q12 | "Import failed for 12 rows." | The Data Import record, its log | Each row shows its own error |
| Q13 | "Email is not going out." | Email Queue, then Email Account | See if it is waiting, failed, or never made |
| Q14 | "An automatic job did not run last night." | Scheduled Job Log | Shows the run and its error |
| Q15 | "Page shows a red server error." | Error Log | The full message with time |
| Q16 | "Profit looks too high this month." | Gross Profit, then Profit and Loss Statement | Finds sales with no cost |
| Q17 | "Which items must I order now?" | Itemwise Recommended Reorder Level, and open Material Requests | Compares use with stock |
| Q18 | "We received goods but have no bill yet. How much is that?" | Received Items To Be Billed | The list behind Stock Received But Not Billed |
| Q19 | "We delivered but forgot to bill." | Delivered Items To Be Billed | Delivery notes without invoices |
| Q20 | "Whose sales orders are late?" | Sales Order Analysis | Pending quantity and dates |
| Q21 | "What do I pay to suppliers this week?" | Accounts Payable, by due date | Open supplier bills with age |
| Q22 | "Bank balance in the system and in the bank differ." | Bank Reconciliation Statement | Entries not yet cleared |
| Q23 | "Bill number jumped from 458 to 460." | Deleted Document, and cancelled invoices | A draft took the number |
| Q24 | "Which batches expire next month?" | Batch Item Expiry Status | Days left for each batch |
| Q25 | "Item price is wrong on the order." | Item Price for that item, unit and price list, then Pricing Rule | The most exact price wins |
| Q26 | "Someone has 3 leaves left but the system refuses." | Employee Leave Balance, and the leave type's holiday setting | Holidays inside the leave may be counted |
| Q27 | "Salary is less than last month." | The Salary Slip's payment days | Leave without pay or joining date |
| Q28 | "One person has no salary slip." | Salary Structure Assignment of that person | No assignment, no slip |
| Q29 | "Holiday is counted as absent." | The employee's holiday list | Wrong or missing list |
| Q30 | "Who came in late this month?" | Shift Attendance | One line for each person and day, with "Late Entry By" |
| Q31 | "New leads don't reach anyone." | Assignment Rule for leads | Off, wrong day, or a condition that never matches |
| Q32 | "The CRM will not let me mark this deal as lost." | The lost reason on the deal | It is required |
| Q33 | "How many leads came from Instagram?" | Leads list, filtered by source | Works only if the source is filled |
| Q34 | "This ticket shows Failed but we answered in time." | The SLA's working hours and holiday list | The clock may run when you are closed |
| Q35 | "Customer replied and it became a new ticket." | The reply's subject and address | A fresh mail can't be matched to the old ticket |
| Q36 | "I can see other customers' tickets in the portal." | Stop. The contact's linked customer, today | One wrong link shows private data |
| Q37 | "Site is slow only in the evening." | What runs then: scheduled reports and background jobs | Ask what changed before buying more |
| Q38 | "Can I get yesterday's data back?" | The site's backups on Frappe Cloud | Check the time of the last one first |
| Q39 | "The print shows the wrong address." | The company's address and the letter head | Two places can hold it |
| Q40 | "Work order can't start. Material not available." | BOM Stock Analysis | Need against stock for each part |
| Q41 | "I typed a bill for last month. The rate comes up as zero." | Item Price of that item, "Valid From" | The price starts after the bill's date |
| Q42 | "I made the credit note. The old bill still shows as unpaid." | The credit note, "Update Outstanding for Self", then Payment Reconciliation | The two are not joined yet |
| Q43 | "Opening bills: it says 1 error and nothing else." | Error Log | The tool writes the reason there |
| Q44 | "I corrected yesterday's stock entry. The stock value is still wrong." | Repost Item Valuation | The site corrects later entries in a job every hour |
| Q45 | "The bill will not save. Transaction name must be 16 characters." | Document Naming Settings, the series of the invoice | GST allows 16 characters. `.FY.` is long, `.TFY.` is short |
| Q46 | "Salary slips are ready, but Payroll Entry will not submit. Something with the account." | The account Payroll Payable, its account type | It must be Payable |
| Q47 | "Our dollar customer: the bill says Overseas is disabled." | GST Settings, "Enable SEZ / Overseas Transactions" | It is off on a new site |
| Q48 | "The ticket target says 1 day, but it is due after three days." | The working hours in the SLA | Targets count working time: 1 day is 24 working hours |
| Q49 | "In Tally I pressed D for the Day Book. Where is it?" | Day Book | All vouchers of a day. "Detailed" opens each one |
| Q50 | "This screw gets dearer. Which products have it inside?" | Item Where Used | Every parts list that has this item |
| Q51 | "The customer wants a proforma before he pays." | The submitted Sales Order, Create, Proforma Invoice | Switch it on in Selling Settings first. It posts nothing |
| Q52 | "This dealer gets nothing more until he has paid." | The customer, "Block Customer" | Orders, deliveries and bills are refused. A date can end it |
