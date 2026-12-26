# CASE BANK: real support problems, Kranti Motors style

Source: all 413 published articles in Frappe's public support knowledge base (support.frappe.io/help), read on 18 Dec 2026. Each case is a real problem type that customers raise. The names and numbers are from the practice world, not from real customers.

## How Sensei uses this file
- Draw tickets by the draw weights in weights.md, not by case count. A case's tier comes from its node's track in weights.md.
- Sensei plays the customer. It shows only "Customer says". Everything else is hidden until the learner diagnoses it.
- The learner must ask questions first, then name the root cause, then fix it (on the practice site where the case says it is safe), then write the reply.
- Tickets on Frappe Cloud (C78 to C101, and C123) are about Classic: shared and private benches, a plan for each site. On the new Frappe Cloud a customer has a server of their own. Ask first which one it is.
- A case unlocks when its node is at level 1 or higher. Level 1 cases first.
- Grading and XP: see the dojo skill, section "Support Desk".
- Sources are KB article titles with their ID. To read one, search the title at support.frappe.io/help.
- Rates, limits and menu paths can change between versions. Sensei marks anything it is unsure of as VERIFY.

Levels: 1 = common, one cause. 2 = needs 2 or 3 questions to find the cause. 3 = several possible causes, needs reports or logs.

---

## SETUP, MASTERS AND DESK

### C01 · NXT-11 · Level 1 · ERPNext
**Customer says:** "I want a new invoice series for the Experience Centre. I added it in Customize Form and it throws an error."
**Hidden cause:** Naming Series is a standard field. Series options are managed in Document Naming Settings, not Customize Form.
**Ask first:** Which document? What did you type? What does the error say?
**Fix:** Document Naming Settings > pick Sales Invoice > add the new prefix on a new line > Update. For a starting number: "Update Series Counter", pick the prefix, type the last number used, press "Update Series Number". Reload to see it.
**Prove it:** Add a BAN- series for Sales Invoice in your company. Make a draft invoice and pick it.
**Escalate when:** Never. This is a how-to.
**Source:** KB "Unable to add a new Naming Series in Customize Form." (n0s0ohinmh)

### C02 · NXT-12 · Level 1 · ERPNext
**Customer says:** "Every entry shows the wrong time. And the time zone in System Settings is greyed out."
**Hidden cause:** The system time zone is fixed after setup. Each user can set their own time zone.
**Ask first:** Is it wrong for everyone or one user? Where is that user based?
**Fix:** User > open the user > Time Zone > set it > Save.
**Prove it:** Change your own user time zone and back.
**Escalate when:** The whole site was set up with the wrong zone and they need it changed at system level.
**Source:** KB "How to change timezone settings when system timezone is read-only" (d1lsjieqg0)

### C03 · NXT-01 · Level 2 · ERPNext
**Customer says:** "After the update, half my desk icons are gone and my Accounting page looks different. Did we lose data?"
**Hidden cause:** v16 redesigned the standard workspaces and moved many links into the sidebar. Data is safe. Custom workspaces may need checking in the Workspace list.
**Ask first:** Is it a standard workspace or one you made? Can you still open the documents from the search bar?
**Fix:** Show the new sidebar. Find the custom workspace in the Workspace list. Re-add links if needed.
**Prove it:** Find Sales Invoice, Stock Ledger and Trial Balance using only the sidebar.
**Escalate when:** A custom workspace is missing from the Workspace list.
**Source:** KB "My workspaces or desktop icons disappeared after updating to v16" (4hh1o5dhl6)

### C04 · NXT-10 · Level 1 · ERPNext
**Customer says:** "I am importing 300 items from Excel. It keeps failing."
**Hidden cause:** They used their own sheet, not the Data Import template, or left mandatory fields empty.
**Ask first:** Did you download the template from Data Import? What does the import log say for the failed rows?
**Fix:** Data Import > New > Download Template (export 5 sample records as a guide) > fill it > import > read the log > fix only failed rows and re-import.
**Prove it:** Import 10 items into your own company with one row deliberately wrong. Read the log and fix it.
**Escalate when:** The log shows a server error, not a data error.
**Source:** KB "Facing an error while importing data" (mgabe34dk6)

### C05 · NXT-10 · Level 2 · ERPNext
**Customer says:** "Importing old purchase orders as Approved fails. Draft ones import fine."
**Hidden cause:** The Purchase Order has a workflow. An import can't jump from Draft to Approved.
**Ask first:** Is there a workflow on Purchase Order? Which state are you importing?
**Fix:** Disable the workflow, import, then enable it again.
**Prove it:** Read only. Don't import POs on the shared site.
**Escalate when:** Never.
**Source:** KB "Import Error due to Workflow" (8isjqutnln)

### C06 · NXT-12 · Level 1 · ERPNext
**Customer says:** "How do I put our Kranti Motors logo on top instead of the ERPNext logo?"
**Hidden cause:** How-to.
**Ask first:** Inside the app, on the login page, or on prints?
**Fix:** Navbar Settings > Application Logo. Login page: Website Settings > Login Page. Prints: Letter Head.
**Prove it:** Explain all three places.
**Escalate when:** Never.
**Source:** KB "How to change the ERPNext App logo" (0p23qpq6t9)

### C07 · NXT-11 · Level 2 · ERPNext
**Customer says:** "Saving invoices is slow at month end and sometimes says 'Record has changed since last read in table tabSeries'."
**Hidden cause:** Many documents fight for one naming series counter. Custom scripts that create documents in bulk make it worse.
**Ask first:** When does it happen? Do you bulk-create or bulk-submit? Any custom scripts?
**Fix:** Spread load. Use separate series per branch or company. Review customisations. Escalate if it persists.
**Prove it:** Explain why one series per branch helps.
**Escalate when:** Errors continue after series changes, or a custom app is involved.
**Source:** KB "Document Naming for Avoiding tabSeries Issues" (2hh3itqf99)

---

## SELLING AND BUYING

### C08 · SB-10 · Level 1 · ERPNext
**Customer says:** "Pune Wheels wants 25 scooters, not 20. The Sales Order is submitted. Do I cancel it?"
**Hidden cause:** A submitted Sales Order can change quantity and rate with Update Items, if that row is not delivered or billed yet.
**Ask first:** Has anything been delivered or invoiced on that row?
**Fix:** Sales Order > Update Items > change qty > Update.
**Prove it:** Submit an SO for 20 scooters, then change it to 25 with Update Items.
**Escalate when:** Never.
**Source:** KB "Why can't I cancel, delete or change a Sales Order or Sales Invoice?" (2er5mmncut)

### C09 · SB-03 · Level 2 · ERPNext
**Customer says:** "I need to cancel this Sales Invoice. It says it is linked with a Payment Entry."
**Hidden cause:** Later documents must be cancelled first. The payment came after the invoice.
**Ask first:** Is the payment real? Do you want to keep the payment and link it to a corrected invoice?
**Fix:** Cancel the Payment Entry (or unlink it), then cancel the invoice, then amend. Re-link the payment to the amended invoice.
**Prove it:** Invoice, pay, then cancel in the right order and amend.
**Escalate when:** The period is closed or locked.
**Source:** KB "Correcting a Submitted Accounting Entry" (8e7n5b8l8k)

### C10 · SB-03 · Level 2 · ERPNext
**Customer says:** "The order is fully invoiced and paid but it still says To Deliver."
**Hidden cause:** They billed with a Sales Invoice without Update Stock, and never made a Delivery Note. So delivery is still open.
**Ask first:** Did you make a Delivery Note? Was Update Stock ticked on the invoice?
**Fix:** Make the Delivery Note from the Sales Order. For future, choose one flow: SO, DN, SI. Or SO, SI with Update Stock.
**Prove it:** Make both flows and compare the SO status.
**Escalate when:** Never.
**Source:** KB "Why can't I invoice a Sales Order or Delivery Note the way I expect?" (1er62eqs25)

### C11 · SB-01 · Level 1 · ERPNext
**Customer says:** "QuickDrop Deliveries wants a proforma invoice before they pay. Where is it?"
**Hidden cause:** Version 16.60 has a Proforma Invoice, but it is switched off. Older versions have none.
**Ask first:** Do you have a Quotation or Sales Order for them?
**Fix:** Selling Settings > tick Enable Proforma Invoice. Then on the submitted Sales Order: Create > Proforma Invoice, by quantity or by amount. GST comes on top, and nothing goes to the books. On an older version: open the Sales Order > Print > set Print Heading to "Proforma Invoice".
**Prove it:** Make a proforma from your SO. Show that the ledger didn't change.
**Escalate when:** Never.
**Source:** KB "How to create and print proforma invoice in ERPNext" (1epj6umfcg)

### C12 · SB-03 · Level 1 · ERPNext
**Customer says:** "I want to charge Bengaluru EV Point for a delivery fee. There is no item for it."
**Hidden cause:** How-to.
**Ask first:** Is it a one-time charge or regular?
**Fix:** Create a non-stock service item "Delivery Charges" and add it as a row. Or add it in Taxes and Charges as Actual.
**Prove it:** Add the delivery charge to a draft invoice both ways. Compare GST effect.
**Escalate when:** Never.
**Source:** KB "Sales Invoice without an Item" (8er4o70s5j)

### C13 · SB-05 · Level 1 · ERPNext
**Customer says:** "The return keeps failing. I am returning 2 helmets on this delivery."
**Hidden cause:** Helmets were not in that Delivery Note. Returns work only for items actually delivered on it.
**Ask first:** Which Delivery Note? Were helmets on it?
**Fix:** Find the right Delivery Note and return against it.
**Prove it:** Make a return against your own DN.
**Escalate when:** Never.
**Source:** KB "Unable to Create Delivery Note Return Due to Invalid Item Selection" (4dfvv49p5v)

### C14 · SB-05 · Level 2 · ERPNext
**Customer says:** "We overcharged Pune Wheels by Rs 500 a scooter. They keep the scooters. How do I give them credit?"
**Hidden cause:** A price-difference credit note, without returning stock.
**Ask first:** How many scooters? Are goods coming back?
**Fix:** On the original invoice: Create > Return / Credit Note. Keep only the affected rows. Qty negative (for example -10), Rate = the difference per scooter (Rs 500). Keep Update Stock unticked. Untick Update Billed Amount in Sales Order. Submit. From v16 a return needs at least one negative qty, so qty 0 fails. To raise a price instead, use a debit note with Is Rate Adjustment Entry.
**Prove it:** Make it on your own invoice. Check outstanding drops by qty x Rs 500 (plus GST) and stock does not change.
**Escalate when:** Never.
**Source:** KB "Sales returns and credit notes: price difference, wrong rate or warehouse" (3fqqeehd3a)

### C15 · SB-04 · Level 2 · ERPNext
**Customer says:** "We set 5% off on 10 scooters. A 10-scooter order got no discount."
**Hidden cause:** One Pricing Rule condition does not match: wrong price list, customer group, item vs item group, dates, or min qty on the wrong unit.
**Ask first:** Which price list is on the order? Which customer group? Is the rule on Item or Item Group? Is it in date?
**Fix:** Open the Pricing Rule and check each condition against the order.
**Prove it:** Make the rule fail on purpose, then fix it.
**Escalate when:** All conditions match and it still fails.
**Source:** KB "Pricing Rule" (efsrjk6n1l)

### C16 · SB-02 · Level 1 · ERPNext
**Customer says:** "The supplier sent 105 frames instead of 100. ERPNext won't let me receive it."
**Hidden cause:** No over-receipt allowance.
**Ask first:** Do you want to accept extra? How much extra is normal?
**Fix:** Stock Settings (or the Item) > Over Delivery/Receipt Allowance %.
**Prove it:** Set 5% and receive 105 frames on a 100-frame PO.
**Escalate when:** Never.
**Source:** KB "Allow Over Delivery/Billing" (9eocfft8rl)

### C17 · LC-08 · Level 2 · ERPNext
**Customer says:** "Our sales guy should see only his own dealers, not everyone's."
**Hidden cause:** User Permissions on Customer.
**Ask first:** By customer, territory, or sales person?
**Fix:** User Permission for that user on Customer (or Territory). Check which documents apply it.
**Prove it:** Make a test user who sees only Pune Wheels.
**Escalate when:** Never.
**Source:** KB "Restrict Sales Users to specific Customers and Transactions" (fepldsudtp)

### C18 · SB-06 · Level 1 · ERPNext
**Customer says:** "I submitted a purchase order with the wrong rate."
**Hidden cause:** How-to.
**Ask first:** Received or billed yet?
**Fix:** Update Items if allowed, or cancel and amend.
**Prove it:** Fix a PO both ways.
**Escalate when:** Never.
**Source:** KB "Amending Purchase Order after Submit" (ff96l4fn31)

### C19 · SB-06 · Level 2 · ERPNext
**Customer says:** "Lithium cells went below the reorder level and no material request was made."
**Hidden cause:** Projected qty already covers it: an open PO or a pending Material Request. Or auto-reorder is off.
**Ask first:** Is there an open PO or MR? Is auto material request on in Stock Settings?
**Fix:** Check the report Stock Projected Qty, and Auto Material Request in Stock Settings.
**Prove it:** Explain projected qty = actual + ordered + planned - reserved (VERIFY full formula in the report).
**Escalate when:** Projected qty is below reorder level and still nothing runs.
**Source:** KB "Material Request Not Created at Re-Order Level" (0rd4rrumk2)

### C20 · SB-06 · Level 1 · ERPNext
**Customer says:** "Our bolt supplier sells bolts in boxes of 50. We count bolts one by one."
**Hidden cause:** How-to: UOM conversion.
**Ask first:** What is the stock unit? How many in a box?
**Fix:** Item > UOM table > add Box = 50 > Purchase UOM Box.
**Prove it:** PO for 4 boxes shows 200 Nos in stock UOM.
**Escalate when:** Never.
**Source:** KB "Purchasing in Different UoM" (6fd0qtmhup)

### C21 · ACC-17 · Level 2 · ERPNext
**Customer says:** "Bengaluru EV Point has 30 days credit. Their invoice shows due today."
**Hidden cause:** The Payment Terms Template came from somewhere else, or none was set on the customer.
**Ask first:** Is a template set on the customer, its group, or the order?
**Fix:** Set the template on the customer. Fix the invoice's payment schedule if still draft.
**Prove it:** Set Net 30 on a customer and check a new invoice.
**Escalate when:** Never.
**Source:** KB "Why is the due date or payment schedule on my invoice wrong?" (0ea6acmlnb)

---

## ACCOUNTING

### C22 · ACC-14 · Level 1 · ERPNext
**Customer says:** "I can't make any invoice dated April. It says the date is not in any active Fiscal Year."
**Hidden cause:** The new fiscal year doesn't exist or isn't linked to the company.
**Ask first:** Which date? Which company?
**Fix:** Create Fiscal Year 2027-2028 and add the company in its table.
**Prove it:** Check your company's fiscal years.
**Escalate when:** Never.
**Source:** KB "Fiscal year errors and opening balances: what to check" (9e8bp50sst)

### C23 · ACC-15 · Level 2 · ERPNext
**Customer says:** "We booked Chakan Machine Services' bill to the wrong expense account. It's submitted."
**Hidden cause:** GL is posted. Cancel and amend, or post a correcting Journal Entry. Some fields can be changed in place.
**Ask first:** Paid yet? Is the period closed? Is it only the account, or also the amount?
**Fix:** If not paid and period open: cancel, amend, fix, submit. Else: a Journal Entry to move the amount.
**Prove it:** Do both on your company. Compare the GL.
**Escalate when:** Period is locked and they can't post.
**Source:** KB "Correcting a Submitted Accounting Entry" (8e7n5b8l8k)

### C24 · ACC-13 · Level 3 · ERPNext
**Customer says:** "Trial Balance and General Ledger show different closing balances. Which one is right?"
**Hidden cause:** A Period Closing Voucher stores balances. Without it, or after changes, reports differ. The setting "Ignore Account Closing Balance" makes reports recompute.
**Ask first:** Is a Period Closing Voucher posted? Were entries changed in a closed year?
**Fix:** Enable Ignore Account Closing Balance (Accounts Settings), or post or repost the PCV.
**Prove it:** Explain what a PCV stores and why.
**Escalate when:** Numbers still differ after the setting.
**Source:** KB "The closing balance in Trial Balance and General Ledger are not matching." (op8583osls)

### C25 · ACC-16 · Level 2 · ERPNext
**Customer says:** "Mumbai Moto Hub hasn't paid invoice 42 but the payment screen says it's already fully paid."
**Hidden cause:** Outstanding is read from the Payment Ledger. An advance, credit note or Journal Entry was already allocated to it.
**Ask first:** Any advance or credit note for this customer? Open the invoice's linked documents.
**Fix:** Find the allocation. Unreconcile if it was wrong.
**Prove it:** Allocate an advance and see the outstanding change.
**Escalate when:** No allocation exists and outstanding is still wrong.
**Source:** KB "Payment Entry: wrong outstanding, already fully paid, accounts and currency differences" (ae9jl3ttmh)

### C26 · ACC-16 · Level 2 · ERPNext
**Customer says:** "Payment Reconciliation doesn't show the invoice I want to match."
**Hidden cause:** Filters: wrong party, receivable account, dates, or it is already reconciled. Or it is in a closed period.
**Ask first:** Which party and account? Date range? Is the invoice still outstanding?
**Fix:** Widen filters. Check outstanding. Handle closed period per the article.
**Prove it:** Reconcile an unallocated payment to an invoice.
**Escalate when:** It errors on reconcile.
**Source:** KB "Payment Reconciliation: invoice or payment missing, errors, closed periods" (ee9s9rhaga)

### C27 · ACC-16 · Level 2 · ERPNext
**Customer says:** "I matched a credit note to an invoice and a Journal Entry appeared from nowhere. Is that a bug?"
**Hidden cause:** Not a bug. A link Journal Entry is created to adjust a credit or debit note against an invoice.
**Ask first:** Was it a credit note or a payment you reconciled?
**Fix:** Explain. Nothing to fix.
**Prove it:** Reconcile a credit note and find the JE.
**Escalate when:** Never.
**Source:** KB "Why does a Journal Entry get created on Payment Reconciliation?" (ontslfakv0)

### C28 · ACC-16 · Level 1 · ERPNext
**Customer says:** "Bengaluru EV Point paid Rs 4,997 instead of Rs 5,000. How do I close the Rs 3?"
**Hidden cause:** How-to: write-off.
**Ask first:** Will you chase the Rs 3?
**Fix:** In the Payment Entry, add a deduction row to a write-off account. Or use Write Off on the invoice.
**Prove it:** Do it on your invoice.
**Escalate when:** Never.
**Source:** KB "How do I write off amount in invoice?" (5o9g1jrcj0)

### C29 · ACC-05 · Level 2 · ERPNext
**Customer says:** "A dealer closed down and will never pay Rs 18,000. What do I do in ERPNext?"
**Hidden cause:** How-to: bad debt.
**Ask first:** Is GST involved? Has the CA advised?
**Fix:** Journal Entry: debit Bad Debts expense, credit the customer's receivable with the party set. Ask the CA about GST.
**Prove it:** Do it and check the customer's ageing.
**Escalate when:** Never.
**Source:** KB "Accounting for Bad Debts" (beajjsiuqp)

### C30 · ACC-05 · Level 1 · ERPNext
**Customer says:** "Every month I send each dealer a statement by hand. Can ERPNext do it?"
**Hidden cause:** How-to.
**Ask first:** Monthly? Which customers?
**Fix:** Process Statement of Accounts: period, customers, email, schedule.
**Prove it:** Make one for Pune Wheels.
**Escalate when:** Emails don't go out (then check email setup).
**Source:** KB "How do I send a Statement of Accounts to customers?" (6e8lhg4nov)

### C31 · ACC-10 · Level 2 · ERPNext
**Customer says:** "I set the cost centre to Mumbai Hub on the invoice, but the ledger shows Main."
**Hidden cause:** The ledger takes the dimension from each item row, not only the header.
**Ask first:** What is the cost centre on the item rows?
**Fix:** Set it on rows (or defaults on item/customer). Amend if needed.
**Prove it:** Make an invoice with mixed row cost centres. Read the GL.
**Escalate when:** Never.
**Source:** KB "Accounting dimension missing, mandatory or different in the ledger" (2e7j6ptc6i)

### C32 · ACC-12 · Level 2 · ERPNext
**Customer says:** "We start using ERPNext from 1 January. How do I bring in what customers owe us and our stock?"
**Hidden cause:** Opening balances setup.
**Ask first:** Do you have a trial balance as on 31 December? Bill-wise customer dues? Stock count?
**Fix:** Opening Invoice Creation Tool for dues. Stock Reconciliation for stock. Opening Journal Entry for the rest. Temporary Opening must end at zero.
**Prove it:** Load openings in your company. Temporary Opening = 0.
**Escalate when:** Never.
**Source:** KB "Fiscal year errors and opening balances: what to check" (9e8bp50sst)

### C33 · ACC-18 · Level 2 · ERPNext
**Customer says:** "Our Dubai customer paid in USD before. Now I want to bill them in AED. ERPNext won't let me."
**Hidden cause:** After the first invoice, a party's account is fixed to one currency.
**Ask first:** Do they need two currencies?
**Fix:** Explain. Options: a second customer record with its own account, or keep one currency.
**Prove it:** Explain why.
**Escalate when:** Never.
**Source:** KB "Multi-currency FAQs" (2e92na86ji)

### C34 · ACC-09 · Level 2 · ERPNext
**Customer says:** "Freight and customs duty on imported lithium cells should add to cell cost, not go to expenses."
**Hidden cause:** Tax or charge type: Valuation, Total, or Valuation and Total.
**Ask first:** Should freight hit stock value, the invoice total, or both?
**Fix:** In the purchase taxes row, set Consider Tax or Charge for = Valuation and Total. Or use Landed Cost Voucher.
**Prove it:** Compare valuation rate with and without.
**Escalate when:** Never.
**Source:** KB "Include Tax or Charge in Valuation or Total?" (6ebmcq2eac)

### C35 · ACC-09 · Level 2 · ERPNext
**Customer says:** "What is this 'Stock Received But Not Billed' account? It has a big balance."
**Hidden cause:** Receipts not yet invoiced, or billed at a different rate.
**Ask first:** Are there Purchase Receipts without Purchase Invoices?
**Fix:** Find unbilled receipts. Invoice them or close them properly.
**Prove it:** Receive without billing, watch the account, then bill.
**Escalate when:** Balance stays after all receipts are billed.
**Source:** KB "Purpose of Stock Received but not Billed" (3eucalrgoo)

### C36 · ACC-11 · Level 2 · ERPNext
**Customer says:** "How do I match my HDFC statement with ERPNext?"
**Hidden cause:** How-to.
**Ask first:** Do you have the statement as Excel or CSV?
**Fix:** Accounts > Banking (version 16.60): upload the statement, match each line. The older Bank Reconciliation Tool does the same.
**Prove it:** Reconcile two payments.
**Escalate when:** Never.
**Source:** KB "Bank Reconciliation" (9eatfsgp3g)

### C37 · ACC-07 · Level 1 · ERPNext
**Customer says:** "We turned off rounding. Invoices still round."
**Hidden cause:** Two settings: Disable Rounded Total in Global Defaults, and the currency's smallest fraction.
**Ask first:** Where do you see rounding: total, or amount in words?
**Fix:** Check both settings.
**Prove it:** Find both settings.
**Escalate when:** Never.
**Source:** KB "Invoice rounding issue" (2e914jlsii)

---

## STOCK AND FACTORY

### C38 · STK-09 · Level 1 · ERPNext
**Customer says:** "Delivery Note says not enough stock. The warehouse clearly has 50 scooters."
**Hidden cause:** Stock is checked at the Delivery Note's posting date and time. The stock came in later that day or later.
**Ask first:** Posting date and time of the DN? When was the stock received?
**Fix:** Correct the posting time, or receive stock before it.
**Prove it:** Make a backdated DN and see the error.
**Escalate when:** Never.
**Source:** KB "Delivery Note Negative Stock Error" (1eegnukgjg)

### C39 · STK-08 · Level 3 · ERPNext
**Customer says:** "One Kranti Tez shows a valuation of Rs 7,00,000. Our P&L is a mess."
**Hidden cause:** One wrong stock transaction: negative stock allowed, a wrong rate, or a wrong qty. Later entries carry the error.
**Ask first:** Is negative stock allowed? Check the Stock Ledger for the first odd row. Any backdated entries?
**Fix:** Find and correct that transaction. Run Repost Item Valuation. Turn off negative stock.
**Prove it:** Read only on the shared site. Trace one item in the Stock Ledger.
**Escalate when:** Repost fails or keeps queuing.
**Source:** KB "Why is my valuation rate or stock value negative or abnormally high?" (deobevvcrr)

### C40 · STK-08 · Level 3 · ERPNext
**Customer says:** "Stock Reconciliation shows a crazy difference amount and stock value doesn't match the ledger."
**Hidden cause:** A backdated entry changed stock before the reconciliation date, and the repost hasn't run yet.
**Ask first:** Any backdated entries? Is Repost Item Valuation queued or failed?
**Fix:** Check Repost Item Valuation list. Let it finish or rerun.
**Prove it:** Explain why backdating forces a repost.
**Escalate when:** Repost stuck or failed.
**Source:** KB "Why does my Stock Reconciliation show a wrong difference amount or not match the General Ledger?" (7ejkkapqch)

### C41 · STK-01 · Level 2 · ERPNext
**Customer says:** "The item page says no stock. The Stock Balance report shows 40."
**Hidden cause:** Item dashboard reads the Bin (current). The report reads ledger rows as on a date. Future-dated entries or a stale Bin cause gaps.
**Ask first:** Report's To Date? Any future-dated entries?
**Fix:** Check dates. If Bin is stale, it needs recalculation (escalate if so).
**Prove it:** Explain Bin vs Stock Ledger Entry.
**Escalate when:** Bin stays wrong.
**Source:** KB "Item Dashboard stock does not match the Stock Ledger or Stock Balance report" (feeiatuk4h)

### C42 · STK-02 · Level 2 · ERPNext
**Customer says:** "We picked FIFO by mistake. Change it to moving average."
**Hidden cause:** FIFO to Moving Average is allowed even after transactions. Moving Average to FIFO is not. After the change, new outward entries use Moving Average, and any backdated entry reposts everything after it with the new method, which can change older closing values.
**Ask first:** Which direction? Any backdated entries planned? Are past periods closed?
**Fix:** Change it on the item. Freeze stock entries up to the last closed date first, so past values can't move. Explain the effect on margins from now on.
**Prove it:** Explain why Moving Average to FIFO is blocked, and what freezing protects.
**Escalate when:** They need Moving Average back to FIFO.
**Source:** KB "Change Valuation Method" (0ee5cn40ea)

### C43 · STK-03 · Level 2 · ERPNext
**Customer says:** "We want batch numbers on lithium cells now. The checkbox is locked."
**Hidden cause:** By design, batch and serial can't be turned on after stock transactions.
**Ask first:** How much stock history? New item OK?
**Fix:** Create a new batch-tracked item and move stock with a Repack entry.
**Prove it:** Do it on a test item.
**Escalate when:** Never.
**Source:** KB "Cannot enable Serial and Batch Number" (7fssnm2lj8)

### C44 · STK-03 · Level 2 · ERPNext
**Customer says:** "We typed the wrong batch number. How do I rename it?"
**Hidden cause:** Disable it, make a new batch, move stock with Repack.
**Ask first:** Which batch? Qty?
**Fix:** Per the article.
**Prove it:** Do it on your own batch.
**Escalate when:** Never.
**Source:** KB "How do I rename Serial and Batch Bundle Number?" (5qsgjee9ls)

### C45 · STK-03 · Level 2 · ERPNext
**Customer says:** "How do I enter opening stock for batch-wise lithium cells?"
**Hidden cause:** How-to.
**Ask first:** Batch numbers and expiry known?
**Fix:** Stock Reconciliation with the batch for each row.
**Prove it:** Load 2 batches.
**Escalate when:** Never.
**Source:** KB "Opening Stock Balance Entry for Serialized and Batch Item" (9eh08t4mt0)

### C46 · STK-04 · Level 1 · ERPNext
**Customer says:** "Our cell failure rate changed from 1% to 2%. I can't edit the BOM."
**Hidden cause:** Submitted BOM can't be edited.
**Ask first:** Is it the default BOM?
**Fix:** Copy to a new BOM with the change. Make it default. Deactivate the old one.
**Prove it:** Do it.
**Escalate when:** Never.
**Source:** KB "How do I cancel/edit a BOM once it has been submitted?" (5pnsc759pp)

### C47 · STK-01 · Level 2 · ERPNext
**Customer says:** "Scooters leave the factory today and reach the Mumbai Hub tomorrow. Where are they overnight?"
**Hidden cause:** Goods in Transit.
**Ask first:** Do you need to track them in between?
**Fix:** Material Transfer to an in-transit warehouse, then receive at the hub.
**Prove it:** Do it.
**Escalate when:** Never.
**Source:** KB "How to Manage Material Transfers and Goods in Transit" (fergdiqu87)

### C48 · STK-07 · Level 2 · ERPNext
**Customer says:** "Stock Reconciliation with 2,000 items times out."
**Hidden cause:** Too many rows in one request.
**Ask first:** How many rows? One warehouse or many?
**Fix:** Split, or let it run in the background per the article.
**Prove it:** Explain.
**Escalate when:** It fails even when split.
**Source:** KB "Stock Entry or Stock Reconciliation timed out with many items" (aehil90uv0)

### C49 · MFG-04 · Level 3 · ERPNext
**Customer says:** "A job worker paints our frames. We send raw frames and get painted frames back."
**Hidden cause:** Subcontracting flow.
**Ask first:** Who supplies raw material? Is there a BOM?
**Fix:** Subcontracting BOM, Subcontracting Order, send raw material, Subcontracting Receipt.
**Prove it:** Map the flow.
**Escalate when:** Never.
**Source:** KB "Subcontracting Process" (3pf2qf147f)

---

## GST AND TDS

### C50 · GST-04 · Level 1 · India Compliance
**Customer says:** "Pune Wheels is in Pune, same state as us. The invoice shows IGST."
**Hidden cause:** Place of Supply is from addresses. Company or customer address has the wrong state or GSTIN.
**Ask first:** Billing and shipping address of the customer? Company address and GSTIN?
**Fix:** Fix the address, reselect it on the invoice, re-save.
**Prove it:** Make one intra-state and one inter-state invoice.
**Escalate when:** Addresses are right and it's still wrong.
**Source:** KB "Why is GST wrong or missing on my invoice?" (de596euajq)

### C51 · GST-07 · Level 2 · India Compliance
**Customer says:** "e-Invoice status Failed. No IRN. The customer needs it today."
**Hidden cause:** Data error (GSTIN, HSN, pincode, address) or credentials.
**Ask first:** What is the error text? Any recent address change?
**Fix:** Fix the data, then generate again. Cancel rule: within 24 hours of generation.
**Prove it:** Read only unless sandbox credits.
**Escalate when:** Portal error persists with clean data.
**Source:** KB "e-Invoice shows Failed, has no IRN, or cannot be cancelled" (ce354rnj5a)

### C52 · GST-09 · Level 2 · India Compliance
**Customer says:** "It says API credits exhausted. We just started."
**Hidden cause:** India Compliance account credits, credentials or plan.
**Ask first:** Is the India Compliance account set up? Credits left?
**Fix:** Check India Compliance account and credentials.
**Prove it:** Find the India Compliance Settings.
**Escalate when:** Credits are there and it still fails.
**Source:** KB "GST API errors: credentials, GSTIN or API credits exhausted" (0e4au8dek3)

### C53 · GST-06 · Level 2 · India Compliance
**Customer says:** "Invoice 77 is missing from GSTR-1."
**Hidden cause:** Date outside period, cancelled, wrong GSTIN, or it sits in another section (B2C).
**Ask first:** Date? Customer GSTIN? Status?
**Fix:** Check the section. Fix data if wrong.
**Prove it:** Find where a B2C invoice lands.
**Escalate when:** Data right and still missing.
**Source:** KB "Why is my invoice missing from GSTR-1, or why don't the totals match?" (1e5i2urrd8)

### C54 · GST-10 · Level 3 · India Compliance
**Customer says:** "Deccan Motor Works' invoice shows Only in Books. They swear they filed it."
**Hidden cause:** Supplier GSTIN, bill number or date differs, or wrong period.
**Ask first:** Bill number and date in ERPNext vs their filing? Which period?
**Fix:** Correct bill no or date, or match manually.
**Prove it:** Explain match logic.
**Escalate when:** Never.
**Source:** KB "Why doesn't my purchase invoice match GSTR-2A or GSTR-2B?" (7e50v3nttn)

### C55 · GST-07 · Level 2 · India Compliance
**Customer says:** "Can I make the e-way bill from the Delivery Note? And the transporter changed."
**Hidden cause:** How-to.
**Ask first:** Moving goods before invoicing?
**Fix:** Per the article: generate from the right document, update Part B or transporter.
**Prove it:** Explain Part A vs Part B.
**Escalate when:** Never.
**Source:** KB "e-Way bill FAQs" (2e3e2cfep1)

### C56 · GST-05 · Level 1 · India Compliance
**Customer says:** "Where is the ITC report?"
**Hidden cause:** There are three, and none has just that name.
**Ask first:** For which return, monthly or yearly? Do you want totals or each bill?
**Fix:** GST Purchase Register for each bill, GSTR 3B Report for the monthly return, Summary of ITC Availed for the totals by kind.
**Prove it:** Open all three.
**Escalate when:** Never.
**Source:** KB "How to get Input Tax Credit (ITC) report in ERPNext?" (1v6bm3tuhh)

### C57 · GST-08 · Level 2 · ERPNext
**Customer says:** "TDS got deducted on Chakan Machine Services' small bill. I didn't select anything."
**Hidden cause:** The supplier has a Tax Withholding Category. The category has two limits: one for a single bill, one for the whole year. All bills of this year together crossed the yearly limit, so even a small bill is cut.
**Ask first:** Which category does the supplier have? How much did they bill this year?
**Fix:** Explain the two limits (Transaction Threshold and Cumulative Threshold, in the rates of the category). Fix the category if it is the wrong one.
**Prove it:** Find both limits in one category.
**Escalate when:** Never.
**Source:** KB "Why is Tax Withholding Category applied in the invoice?" (mgglfglh8o)

### C58 · GST-08 · Level 1 · ERPNext
**Customer says:** "How do I see how much TDS I owe this month?"
**Hidden cause:** How-to.
**Ask first:** Per section or total?
**Fix:** Tax Withholding Details shows each bill, TDS Computation Summary one line for each supplier. Older versions have TDS Payable Monthly.
**Prove it:** Open both.
**Escalate when:** Never.
**Source:** KB "TDS payable report" (hamloc2bb5)

---

## HR, LEAVE, ATTENDANCE AND PAYROLL

### C59 · HR-09 · Level 1 · Frappe HR
**Customer says:** "Since the update, leave can't be submitted. It says no Holiday List found."
**Hidden cause:** v16 takes holiday lists only from a Holiday List Assignment.
**Ask first:** Upgraded from v15? New company or joiner?
**Fix:** Create and submit a Holiday List Assignment for the company or employee.
**Prove it:** Make one.
**Escalate when:** Never.
**Source:** KB "Why does my Leave Application ask for a Holiday List Assignment?" (0h9kamchaa)

### C60 · HR-10 · Level 1 · Frappe HR
**Customer says:** "A battery technician opens Leave Application and the Leave Type list is empty."
**Hidden cause:** No submitted Leave Allocation covering that date.
**Ask first:** Allocation exists? For which dates?
**Fix:** Make or fix the allocation.
**Prove it:** Allocate and check.
**Escalate when:** Never.
**Source:** KB "Why is the Leave Type list empty in a Leave Application?" (7hajbbbnnd)

### C61 · HR-03 · Level 1 · Frappe HR
**Customer says:** "Supervisors approve their own leave."
**Hidden cause:** Role allows it.
**Ask first:** Who should approve them?
**Fix:** HR Settings > Prevent self-approval for leaves.
**Prove it:** Find the setting.
**Escalate when:** Never.
**Source:** KB "How do I stop approvers from approving their own leave?" (1h3q0pf2jg)

### C62 · HR-10 · Level 2 · Frappe HR
**Customer says:** "Unused leave should carry to next year, max 5 days."
**Hidden cause:** How-to.
**Ask first:** Expiry too?
**Fix:** Leave Type: carry forward, max. New allocation with "Add unused leaves".
**Prove it:** Explain.
**Escalate when:** Never.
**Source:** KB "How to Configure Leave Carry Forward and Expiry?" (2h52enrl4d)

### C63 · HR-05 · Level 1 · Frappe HR
**Customer says:** "Salary slips show zero for Basic and HRA."
**Hidden cause:** Formula uses base, and Base is empty in the Salary Structure Assignment.
**Ask first:** What is the formula? Base on the assignment?
**Fix:** Set Base. Regenerate slips.
**Prove it:** Make it fail and fix.
**Escalate when:** Never.
**Source:** KB "The salary slip is not calculating amounts for salary components" (5rgofn5k9r)

### C64 · HR-07 · Level 2 · Frappe HR
**Customer says:** "Get Employees in Payroll Entry shows only 8 of 12."
**Hidden cause:** Missing Salary Structure Assignment, filters, company or payroll frequency mismatch, or slips already made.
**Ask first:** Filters? Do the 4 have assignments from before the end date?
**Fix:** Per the criteria.
**Prove it:** Explain each criterion.
**Escalate when:** Never.
**Source:** KB "Why doesn't Payroll Entry fetch all Employees?" (dh1kski0nl)

### C65 · HR-07 · Level 2 · Frappe HR
**Customer says:** "Payroll was wrong. I cancelled slips one by one and now I get link errors."
**Hidden cause:** Cancel from the Payroll Entry itself. It cancels slips and journals together.
**Ask first:** What did you cancel already?
**Fix:** Cancel the Payroll Entry.
**Prove it:** Explain.
**Escalate when:** Links are stuck.
**Source:** KB "How do I cancel or delete a Payroll Entry?" (6gu94kjbps)

### C66 · HR-11 · Level 2 · Frappe HR
**Customer says:** "Factory workers are marked Absent on Sundays and on Diwali."
**Hidden cause:** Auto attendance uses the shift's holiday list, which is missing those dates.
**Ask first:** Holiday List on the Shift Type? On the assignment?
**Fix:** Fix the shift's holiday list. Correct the records.
**Prove it:** Explain.
**Escalate when:** Never.
**Source:** KB "Why is a holiday or weekly off marked Absent?" (3gpqefo1uo)

### C67 · HR-11 · Level 2 · Frappe HR
**Customer says:** "Check-ins come in but show no shift."
**Hidden cause:** No Shift Assignment or default shift, or check-in outside shift margins.
**Ask first:** Assignment? Shift times and margins?
**Fix:** Assign shift or widen margins. Fetch Shift.
**Prove it:** Explain.
**Escalate when:** Never.
**Source:** KB "Shift not fetched in Employee Checkins" (3eis0ugk8g)

### C68 · HR-11 · Level 2 · Frappe HR
**Customer says:** "Shift assignments keep turning Inactive."
**Hidden cause:** End Date in the past. A daily job sets them inactive.
**Ask first:** End Date?
**Fix:** Blank or future end date. New assignment.
**Prove it:** Explain.
**Escalate when:** Never.
**Source:** KB "Why do my Shift Assignments keep turning Inactive?" (8gpooaemd2)

### C69 · HR-12 · Level 3 · Frappe HR
**Customer says:** "Staff can't see salary slips in the HR app. HR can see them in desk."
**Hidden cause:** Employee role can't read Payroll Period, or no Payroll Period covers those months.
**Ask first:** Payroll Period set up? Permission for Employee role?
**Fix:** Add Payroll Period. Give read permission.
**Prove it:** Explain.
**Escalate when:** Never.
**Source:** KB "Why are salary slips not showing in the Frappe HR mobile app?" (1gojbuf8oe)

### C70 · HR-12 · Level 2 · Frappe HR
**Customer says:** "Since we added Work Location, mobile check-in fails."
**Hidden cause:** A mandatory custom field on Employee Checkin. The app can't show it.
**Ask first:** Any new mandatory field?
**Fix:** Make it not mandatory, or set a default.
**Prove it:** Explain.
**Escalate when:** Never.
**Source:** KB "Why are Custom Fields not visible in the Frappe HR Mobile App?" (7gmuapqqrf)

---

## USERS, EMAIL, PRINT AND FRAMEWORK

### C71 · LC-08 · Level 2 · Framework
**Customer says:** "The accountant can't see the Bank Account field on Supplier."
**Hidden cause:** The field is at a higher permission level.
**Ask first:** Which field? Which role?
**Fix:** Role Permissions Manager: give the role that perm level.
**Prove it:** Set a field to level 1 and test.
**Escalate when:** Never.
**Source:** KB "Not able to see or edit a field" (7dbb9gsoc6)

### C72 · LC-08 · Level 2 · Framework
**Customer says:** "Accounts user opens Accounts Receivable and gets no permission for Territory."
**Hidden cause:** Reports need read on linked masters too.
**Ask first:** Which roles? Which report?
**Fix:** Give read on Territory (and other linked masters).
**Prove it:** Explain.
**Escalate when:** Never.
**Source:** KB "Permission Error Problems" (bi7bfjjpfr)

### C73 · LC-09 · Level 2 · Framework
**Customer says:** "Our Gmail account won't save. Invalid credentials. The password is right."
**Hidden cause:** Provider needs an app password or OAuth, not the normal password. Or wrong server or port.
**Ask first:** Gmail or Outlook? 2FA on? Port and encryption?
**Fix:** App password or OAuth. Check SMTP settings.
**Prove it:** Explain.
**Escalate when:** Never.
**Source:** KB "Email Account shows Invalid credentials or an SMTP/IMAP authentication error" (6i1h6lmg0k)

### C74 · LC-09 · Level 1 · Framework
**Customer says:** "Customers say they never got our invoice email."
**Hidden cause:** Email Queue error, wrong address, or not sent.
**Ask first:** Status in Email Queue? Correct email on contact?
**Fix:** Open Email Queue entry. Read error. Fix account or address.
**Prove it:** Find Email Queue.
**Escalate when:** Queue shows sent and it never arrives.
**Source:** KB "What if Emails are not being received by the Recipients?" (1i24ce62o8)

### C75 · LC-09 · Level 2 · Framework
**Customer says:** "Password reset emails never arrive."
**Hidden cause:** They go through the Email Queue and the Default Outgoing account. That account is broken or missing.
**Ask first:** Default Outgoing set? Queue errors?
**Fix:** Fix the outgoing account.
**Prove it:** Explain.
**Escalate when:** Locked out admin with no email path.
**Source:** KB "I'm not receiving a password reset, login link, or two-factor authentication email" (6i5vvtbr64)

### C76 · LC-04 · Level 2 · Framework
**Customer says:** "The invoice looks right in print preview but the PDF is broken."
**Hidden cause:** PDF engine (wkhtmltopdf) doesn't support some CSS like flexbox.
**Ask first:** Custom format? Any flex layout?
**Fix:** Use supported CSS or Print Designer.
**Prove it:** Explain.
**Escalate when:** Never.
**Source:** KB "Print preview and generated PDF is different" (2sth9ihvga)

### C77 · LC-04 · Level 3 · Framework
**Customer says:** "After the update, all printing fails: NoneType object is not callable."
**Hidden cause:** A custom Jinja print format calls a blank field or broken macro.
**Ask first:** Custom format? Which one is default? Does Standard work?
**Fix:** Switch to Standard to unblock. Fix the template, or send to a partner.
**Prove it:** Explain.
**Escalate when:** Standard format also fails.
**Source:** KB "Printing fails with NoneType object is not callable or a Jinja error after an update" (9ijb24q57g)

### C78 · LC-07 · Level 2 · Frappe Cloud
**Customer says:** "Server Script says it is disabled. How do I turn it on?"
**Hidden cause:** Since v15, Server Scripts are disabled on shared (public) benches. They work only on a private bench, where they turn on automatically after the move.
**Ask first:** Shared or private bench? What do they want the script to do? Could a workflow, notification, custom field or report do it without code?
**Fix:** First try a no-code option. If code is truly needed: move to a private bench (a paid plan change), or send the work to a partner.
**Prove it:** Explain shared vs private bench to Farah in 3 lines.
**Escalate when:** They need help moving to a private bench.
**Source:** KB "Enable Server Script" (95q76b3tbs)

---

## FRAPPE CLOUD AND BILLING

### C79 · FC-07 · Level 2 · Frappe Cloud
**Customer says:** "The site became very slow in the afternoon and says daily usage limit reached."
**Hidden cause:** The plan's daily CPU time for web requests is used up. After that the site answers with HTTP 429 errors until the counter resets. Background jobs don't count.
**Ask first:** Heavy reports, exports or many users today? Which plan?
**Fix:** Open the site's Analytics tab: look at the slowest requests. Use prepared reports for heavy ones, spread the load, or upgrade the plan.
**Prove it:** Find site analytics in the dashboard.
**Escalate when:** Usage looks normal but limit is hit.
**Source:** KB "Daily Usage limit reached" (1ccdac6sdv)

### C80 · FC-07 · Level 3 · Frappe Cloud
**Customer says:** "We keep getting 504 Gateway Timeout."
**Hidden cause:** All web workers busy with slow requests.
**Ask first:** Which page? Big reports? When?
**Fix:** Find slow requests. Use prepared reports. Upgrade plan if needed.
**Prove it:** Explain workers.
**Escalate when:** Always if persistent.
**Source:** KB "Site Slow: 504 Gateway timeout" (3cgojsbm9c)

### C81 · FC-08 · Level 1 · Frappe Cloud
**Customer says:** "We stopped using the test site. Why are we still billed?"
**Hidden cause:** Active and inactive sites are billed. Drop the site to stop.
**Ask first:** Need its data?
**Fix:** Take a backup, then drop the site.
**Prove it:** Explain.
**Escalate when:** Refund question.
**Source:** KB "FAQ - Site" (4d1hhj766l)

### C82 · FC-08 · Level 2 · Frappe Cloud
**Customer says:** "The site says suspended."
**Hidden cause:** Payment failure or other reason in the dashboard banner.
**Ask first:** What does the banner say? Card valid?
**Fix:** Fix payment. Follow banner.
**Prove it:** Explain.
**Escalate when:** No clear reason.
**Source:** KB "FAQ - Site" (4d1hhj766l)

### C83 · FC-06 · Level 2 · Frappe Cloud
**Customer says:** "We want erp.krantimotors.example instead of the frappe.cloud address."
**Hidden cause:** How-to.
**Ask first:** Who manages DNS?
**Fix:** CNAME to the site, add domain in dashboard, verify.
**Prove it:** Write the steps.
**Escalate when:** SSL not issued after DNS is right.
**Source:** KB "Custom Domains" (1cumo7t2o5)

### C84 · FC-04 · Level 2 · Frappe Cloud
**Customer says:** "Someone deleted 200 items. Can we restore yesterday's backup?"
**Hidden cause:** Restore overwrites the whole database. Everything after the backup is lost.
**Ask first:** What else changed since? Can you redo it?
**Fix:** Explain the trade-off. Restore only with agreement. Or restore to a new site and copy back.
**Prove it:** Explain.
**Escalate when:** Unsure. Always confirm in writing.
**Source:** KB "Site" (5f9dff442a)

### C85 · FC-08 · Level 1 · Frappe Cloud
**Customer says:** "If I upgrade mid-month, do I pay full month?"
**Hidden cause:** Daily billing.
**Ask first:** Which plan?
**Fix:** Explain daily proration. Check live pricing before quoting numbers.
**Prove it:** Explain.
**Escalate when:** Never.
**Source:** KB "FAQ - Billing" (1crv7e5dsc)

### C86 · FC-09 · Level 1 · Frappe Cloud
**Customer says:** "Our accountant needs to see Frappe Cloud bills."
**Hidden cause:** How-to: team members.
**Ask first:** Dashboard access or site access?
**Fix:** Add team member in the dashboard.
**Prove it:** Explain difference: dashboard team vs site user.
**Escalate when:** Never.
**Source:** KB "Managing Team Members" (ads1re22qp)

### C87 · FC-03 · Level 1 · Frappe Cloud
**Customer says:** "We want Frappe HR on our ERPNext site."
**Hidden cause:** How-to.
**Ask first:** Shared or private bench?
**Fix:** Site > Apps > Install App.
**Prove it:** Explain.
**Escalate when:** App not available on their bench.
**Source:** KB "Installing an app" (3d5s5las8i)

---

## CRM AND HELPDESK

### C88 · APP-03 · Level 1 · Helpdesk
**Customer says:** "Customer emails reach our support inbox but no tickets are created."
**Hidden cause:** IMAP folder not set.
**Ask first:** Incoming enabled? IMAP folder?
**Fix:** Email Account > Incoming > IMAP folder INBOX.
**Prove it:** Explain.
**Escalate when:** Still not created.
**Source:** KB "Tickets not being created?" (bjb9spaoh2)

### C89 · APP-01 · Level 1 · ERPNext
**Customer says:** "What is the difference between a Lead, a Contact and a Customer?"
**Hidden cause:** How-to.
**Ask first:** None.
**Fix:** Explain with Kranti Motors examples.
**Prove it:** Teach it back to Farah.
**Escalate when:** Never.
**Source:** KB "Difference between Lead, Contact, and Customer" (aep7kdgc19)

### C90 · APP-02 · Level 2 · Frappe CRM
**Customer says:** "We use Frappe CRM. Can a won deal become a quotation in ERPNext?"
**Hidden cause:** How-to: CRM to ERPNext integration.
**Ask first:** Same site or separate?
**Fix:** Per the article.
**Prove it:** Explain setup.
**Escalate when:** Never.
**Source:** KB "Frappe CRM and ERPNext" (ek72trfi1f)

---

## MORE FRAPPE CLOUD (hosting questions come up the most)

### C91 · FC-02 · Level 1 · Frappe Cloud
**Customer says:** "I created the site on Frappe Cloud. Now how do I open ERPNext? I don't know the login."
**Hidden cause:** They are in the Frappe Cloud dashboard, which is separate from their site. The site has its own URL and its own Administrator user.
**Ask first:** Do you see the site in the dashboard? Did you finish the setup wizard?
**Fix:** Open the site from the dashboard (site URL or the login button there). Finish the setup wizard. VERIFY the exact button names in the current dashboard.
**Prove it:** Explain dashboard login vs site login.
**Escalate when:** The site shows as broken or not active.
**Source:** KB "Introduction to sites" and "Site"

### C92 · FC-08 · Level 2 · Frappe Cloud
**Customer says:** "We got an email that payment failed. Will the site stop?"
**Hidden cause:** The card on file failed. Unpaid invoices can lead to suspension.
**Ask first:** Is the card valid and allowed for international or recurring payments? Any unpaid invoice in billing?
**Fix:** Update the payment method or add credits in the dashboard billing section, then pay the open invoice.
**Prove it:** Find billing, invoices and payment methods in the dashboard.
**Escalate when:** Payment succeeded but the site is still suspended.
**Source:** KB category "Plans and billing", "FAQ - Billing"

### C93 · FC-08 · Level 1 · Frappe Cloud
**Customer says:** "Can we prepay for the year instead of monthly card charges?"
**Hidden cause:** How-to. Besides the card, a customer can wire money to Frappe. It goes into the account balance and usage is taken from it. The KB lists a minimum transfer (Rs 25,000 for Indian customers, VERIFY before quoting).
**Ask first:** Card problem, or a policy to pay by bank? Which country?
**Fix:** Explain wire transfer into the balance, daily usage billing, and the monthly invoice (GST applied for Indian customers).
**Prove it:** Explain how the balance is used up day by day.
**Escalate when:** Invoice or tax details need changing.
**Source:** KB "Payment Options", "Bill Payments", "Billing Cycle"

### C94 · FC-04 · Level 1 · Frappe Cloud
**Customer says:** "Our CA wants a copy of all our data. How do I download it?"
**Hidden cause:** How-to: backups.
**Ask first:** Full backup, or just reports in Excel?
**Fix:** Site > Backups: take a backup, download the database and files. For the CA, reports exported to Excel may be better.
**Prove it:** Find the backups list for a site.
**Escalate when:** Backups are failing.
**Source:** KB "Site" and "Sites: setup, domains, backups and moving"

### C95 · FC-04 · Level 3 · Frappe Cloud
**Customer says:** "We need data from last week's backup but we can't lose today's entries."
**Hidden cause:** A restore overwrites the whole site. Safer: restore the backup to a new site, then copy what is needed.
**Ask first:** What exactly was lost? How many entries since the backup?
**Fix:** Create a new site and restore last week's backup into it (VERIFY the current option name in New Site). Export the missing records. Import them into the live site.
**Prove it:** Write the plan in 5 steps.
**Escalate when:** Always confirm with support before any restore on live.
**Source:** KB "Site" (restore is destructive)

### C96 · FC-07 · Level 2 · Frappe Cloud
**Customer says:** "Dashboard says our storage is almost full. We only have a few thousand invoices."
**Hidden cause:** Database and disk usage count against the plan. Logs, version history, deleted documents and attachments grow them. If usage goes over the plan, the site is suspended until the plan is upgraded. Local backups don't count toward disk.
**Ask first:** Big attachments? When were logs last cleared? How close to the limit?
**Fix:** Check usage on the site dashboard. Set Log Settings to clear old logs. Remove unused files. Upgrade the plan before the limit, not after. VERIFY which logs are safe to clear.
**Prove it:** Find Log Settings in your site and explain what each log is.
**Escalate when:** Size keeps jumping with no clear cause.
**Source:** KB "Plans"

### C97 · FC-05 · Level 2 · Frappe Cloud
**Customer says:** "The dashboard says an update is available. Is it safe to click? And why did our screens change last Thursday without us doing anything?"
**Hidden cause:** Shared (public) benches get a new build every Wednesday and sites move to it automatically. Only private benches show "Update available" and let the customer choose, and only they can turn auto-update off.
**Ask first:** Shared or private bench? Any custom apps, scripts or custom print formats? Is there a test site?
**Fix:** Shared bench: explain the weekly schedule. Private bench: take a backup, test on a staging site if there are customisations, update at a quiet time, then check print formats and key flows.
**Prove it:** Write a 5-line update checklist.
**Escalate when:** The update fails or the site breaks after it.
**Source:** KB "Updating your site", "How to upgrade major version"

### C98 · FC-09 · Level 1 · Frappe Cloud
**Customer says:** "I changed phones and lost my 2FA codes. I can't log in to Frappe Cloud."
**Hidden cause:** Frappe Cloud 2FA uses an authenticator app (TOTP). A lost phone means support must verify the person before access is restored.
**Ask first:** Is the old phone or a backup of the authenticator available? Is anyone else on the team an owner or admin?
**Fix:** Restore the authenticator from backup if possible. Otherwise raise a ticket for account recovery. VERIFY whether recovery codes are offered.
**Prove it:** Explain why support must verify identity.
**Escalate when:** No recovery codes. Always.
**Source:** KB category "Account, team and security"

### C99 · FC-02 · Level 2 · Frappe Cloud
**Customer says:** "Our site is in a far region and feels slow from Mumbai. Can we move it?"
**Hidden cause:** Region change is a site migration. Private bench: Site > Actions > Change Region. Sites on public (shared) benches can't add a region themselves; support does it.
**Ask first:** Where are most users? Shared or private bench? Is a short downtime OK?
**Fix:** Private bench: schedule Change Region at a quiet time, with a backup first. Shared bench: raise a request with support.
**Prove it:** Explain the downtime risk.
**Escalate when:** The move fails.
**Source:** KB "Move site across region" (fd7u2fu9vu)

### C100 · FC-08 · Level 1 · Frappe Cloud
**Customer says:** "We played with the trial site and messed it up. Can we start fresh?"
**Hidden cause:** Easier to drop and create a new site than to clean the data. Dropping deletes all data on that site.
**Ask first:** Anything worth keeping?
**Fix:** Export anything needed. Drop the trial site. Create a new one. Or, for test data on a site you keep: open the company, Manage, Delete Transactions.
**Prove it:** Explain drop site vs Delete Transactions.
**Escalate when:** Never.
**Source:** KB "FAQ - Site"

### C101 · FC-03 · Level 2 · Frappe Cloud
**Customer says:** "We want to install an app we found on GitHub. It's not in the list."
**Hidden cause:** Shared plans offer marketplace apps. Other apps need a private bench and review. That is developer or partner work.
**Ask first:** Which app? Is it on the marketplace? Private bench?
**Fix:** If on the marketplace, install from Apps. If not, explain the private bench route and suggest a partner.
**Prove it:** Explain shared vs private bench.
**Escalate when:** It is a marketplace app and install fails.
**Source:** KB categories "Custom apps, deploys and builds", "Marketplace"

---

## MANUFACTURING

### C102 · MFG-02 · Level 2 · ERPNext
**Customer says:** "We made a work order for a batch of battery packs but no job card came."
**Hidden cause:** The BOM has no operations, or "With Operations" is off.
**Ask first:** Does the BOM have operations and a workstation?
**Fix:** Add operations to a new BOM version, make it default, create a new work order.
**Prove it:** Make a work order with a job card.
**Escalate when:** Never.
**Source:** KB category "Manufacturing"

### C103 · MFG-03 · Level 2 · ERPNext
**Customer says:** "We issued 1,414 cells for 10 battery packs, but 14 failed testing. ERPNext wants all 1,414 used."
**Hidden cause:** ERPNext is right. All 1,414 cells are gone, and the 14 that fail are a normal cost of 10 good packs. "% Process Loss" in the BOM is for finished packs that fail, not for cells.
**Ask first:** Do about 1% fail in every batch? Do the failed cells go to scrap, or back to the supplier?
**Fix:** Put the loss in a new BOM: quantity 10 packs, 1,414 cells. (141.4 cells for one pack is refused: Nos must be whole.) To see the 14 in the Rejected store, add them under Secondary Items, type Scrap. If the supplier takes them back, move 14 cells back to the store first.
**Prove it:** Build 10 packs with 1,414 cells and with 1,400. Explain the difference in the cost of one pack.
**Escalate when:** Never.
**Source:** KB category "Manufacturing"

### C104 · STK-05 · Level 2 · ERPNext
**Customer says:** "Production Plan doesn't pick up this week's dealer orders."
**Hidden cause:** Filters, order status, or the item has no default BOM.
**Ask first:** Are the orders submitted and open? Default BOM on the item? Date filters?
**Fix:** Fix the filter or set the default BOM.
**Prove it:** Make a plan from two orders.
**Escalate when:** Never.
**Source:** KB category "Manufacturing"

### C105 · MFG-01 · Level 2 · ERPNext
**Customer says:** "Lithium cells got consumed twice in the stock ledger."
**Hidden cause:** Backflush setting and manual issue both consumed stock.
**Ask first:** Backflush based on BOM or on material transferred? Was stock also issued manually?
**Fix:** Pick one method in Manufacturing Settings. Correct the extra entry and repost.
**Prove it:** Explain both backflush options.
**Escalate when:** Never.
**Source:** KB category "Manufacturing"

---

## IMPLEMENTATION (from a real implementation plan)

### C106 · IMP-10 · Level 3 · ERPNext
**Customer says:** "Opening stock in ERPNext is Rs 40,000 less than Tally."
**Hidden cause:** A missing item or warehouse, a wrong valuation rate, or stock posted to the wrong account.
**Ask first:** Item-wise list from Tally? Same items and qty? Valuation rates entered?
**Fix:** Compare item by item. Fix with a Stock Reconciliation. Check Temporary Opening is zero.
**Prove it:** Load the world bible stock and match Rs 31,40,000.
**Escalate when:** Never.
**Source:** Implementation plan task: "Opening Stock"

### C107 · IMP-12 · Level 2 · Implementation
**Customer says:** "We want to go live Monday. Testing isn't finished but let's just go."
**Hidden cause:** Final testing and sign-off is the step real projects skip and then stall.
**Ask first:** Which flows are untested? Who must sign off?
**Fix:** Test the phase 1 flows at least. Get written sign-off. Or move the date. Write down the risk if they insist.
**Prove it:** Write the reply to Kiran.
**Escalate when:** The customer forces go-live against advice. Inform your lead.
**Source:** Implementation plan task: "Final Testing and Signoff"

### C108 · IMP-05 · Level 2 · ERPNext
**Customer says:** "We want to change the stock valuation method and the default warehouse settings now."
**Hidden cause:** Module settings were not decided before transactions. Some can't change later.
**Ask first:** How many transactions exist? Which settings?
**Fix:** Explain which can change. For valuation: FIFO to Moving Average is allowed, the other way is not (see C42). Set all module settings before masters next time.
**Prove it:** List 5 settings you'd decide before any master.
**Escalate when:** Never.
**Source:** Implementation plan task: "Modulewise Settings"

### C109 · IMP-06 · Level 2 · ERPNext
**Customer says:** "Here is our customer list. 4,000 rows. Some have GSTINs, some don't, some are repeated."
**Hidden cause:** Master data needs cleaning before import.
**Ask first:** Which columns are must-have? Who decides on duplicates?
**Fix:** Use the Data Import template. Remove duplicates. Check GSTIN format. Import in batches. Count after import.
**Prove it:** Clean a 20-row sheet with 3 planted problems.
**Escalate when:** Never.
**Source:** Implementation plan task: "List of Modulewise master data", "Data Migration"

### C110 · IMP-13 · Level 3 · Implementation
**Customer says:** "We went live a week ago. Half the team still enters in Tally."
**Hidden cause:** No legacy switch-off. No managers approving only in ERPNext.
**Ask first:** Who still uses Tally and why? Did the champion announce a cut-off?
**Fix:** Set a cut-off date with Farah. Make Tally read-only. Managers approve only in ERPNext. Short refresher training.
**Prove it:** Write the message Kiran sends to staff.
**Escalate when:** The owner won't enforce it.
**Source:** Implementation plan task: "Go Live"

### C111 · IMP-02 · Level 2 · Implementation
**Customer says:** (no reply from Kiran for 3 weeks)
**Hidden cause:** The project is stalling. The escalation matrix exists for this.
**Ask first:** What's blocked? Who is next in the matrix?
**Fix:** Weekly status mail with blockers. Escalate one level per the matrix. Propose a short call with Farah.
**Prove it:** Write the escalation mail.
**Escalate when:** This is the escalation.
**Source:** Implementation plan task: "Escalation Matrix"

---

## MORE CORE SKILLS (added in the final review)

### C112 · NXT-02 · Level 1 · ERPNext
**Customer says:** "We also run a small trading firm with its own GSTIN. One company in ERPNext or two?"
**Hidden cause:** A Company is a legal entity with its own books. Separate legal entities or statutory registrations get separate Companies. Parts of the same entity use branches, cost centres, accounting dimensions or warehouses.
**Ask first:** Is it a separate legal entity? Separate books and returns? Shared stock?
**Fix:** Two Companies if separate entities. Otherwise one Company with cost centres or dimensions.
**Prove it:** Explain to Farah when the factory and the Mumbai Hub are one company, and when they wouldn't be.
**Escalate when:** Never.
**Source:** KB "Company" (0fib37hcpr)

### C113 · NXT-03 · Level 2 · ERPNext
**Customer says:** "Our accountant wants the chart of accounts exactly like Tally. Can we change it?"
**Hidden cause:** The tree can be edited, but the root types are fixed. A full custom chart is easiest before any transaction (Chart of Accounts Importer).
**Ask first:** Any transactions yet? Which groups matter for their reports?
**Fix:** Before transactions: import the chart. After: add or rename accounts under the right root. Map Tally groups to ERPNext groups. VERIFY importer limits.
**Prove it:** Map 5 Tally groups (Sundry Debtors, Sundry Creditors, Duties and Taxes, Bank Accounts, Indirect Expenses) to ERPNext.
**Escalate when:** Never.
**Source:** KB sub-topic "Chart of Accounts Importer"

### C114 · NXT-06 · Level 2 · ERPNext
**Customer says:** "Stock at the Mumbai Hub shows under the wrong account in the balance sheet."
**Hidden cause:** Each warehouse links to a ledger through its Account field. If empty, the parent warehouse's account is used, then the Company's default inventory account.
**Ask first:** What is the Account on the Mumbai Hub warehouse and its parent?
**Fix:** Set the right account on the warehouse. Fix past entries with care (repost) if needed.
**Prove it:** Show which account your hub warehouse uses, and why.
**Escalate when:** Past entries need reposting at scale.
**Source:** KB "Linking stock warehouse and accounts" (2es2airlkl)

### C115 · NXT-08 · Level 1 · ERPNext
**Customer says:** "The rate doesn't come on the quotation for Kranti Tez Standard White. I type it every time."
**Hidden cause:** No Item Price for that item in the price list on the quotation, or it is for another UOM.
**Ask first:** Which price list is on the quotation? Is there an Item Price for this item in it? Same UOM?
**Fix:** Add the Item Price in the right price list and UOM.
**Prove it:** Make the rate fetch on your own quotation.
**Escalate when:** Never.
**Source:** KB "Item Price" (afqvr4khfd)

### C116 · NXT-07 · Level 1 · India Compliance
**Customer says:** "Pune Wheels' GSTIN isn't printing on the invoice."
**Hidden cause:** The GSTIN sits on the customer's address. The address is missing, not linked, or not chosen as the billing address on the invoice.
**Ask first:** Does the customer have an address with GSTIN? Is it selected on the invoice?
**Fix:** Add or fix the address, link it to the customer, reselect it on the invoice.
**Prove it:** Make a customer whose GSTIN shows on the invoice.
**Escalate when:** Never.
**Source:** KB "Why is GST wrong or missing on my invoice?" (de596euajq)

### C117 · SB-09 · Level 1 · ERPNext
**Customer says:** "Pune Wheels' order won't submit. It says credit limit crossed."
**Hidden cause:** The customer has a credit limit and their outstanding plus this order is above it.
**Ask first:** Is the limit right? Who may approve going over it?
**Fix:** Collect payment, raise the limit on the customer, or let the approver role (set in Accounts Settings) submit it. There is also an option to skip the check at Sales Order. VERIFY field names.
**Prove it:** Set a limit on a test customer and hit it.
**Escalate when:** Never.
**Source:** ERPNext docs: Credit Limit

### C118 · ACC-02 · Level 1 · ERPNext
**Customer says:** "My journal entry to Debtors gives an error: Party Type and Party is required."
**Hidden cause:** Receivable and payable accounts track each party, so every row on them needs a party.
**Ask first:** Which account and which customer?
**Fix:** Set Party Type Customer and the Party on that row.
**Prove it:** Post one JE on Debtors with a party and see it in the customer's ledger.
**Escalate when:** Never.
**Source:** ERPNext docs: Journal Entry

### C119 · LC-02 · Level 2 · Framework
**Customer says:** "We added Warranty Months to items, but it doesn't show on the invoice PDF."
**Hidden cause:** The field is on Item, not on Sales Invoice Item. The invoice needs its own field (fetch from item) and the print format must include it.
**Ask first:** Which form has the field? Is it on the invoice row? Standard or custom print format?
**Fix:** Add a custom field on Sales Invoice Item that fetches Warranty Months from the item. Show it in the print format.
**Prove it:** Do it and print one invoice.
**Escalate when:** A complex print layout is needed (partner).
**Source:** KB "Custom Field" (dhv8lq7l7b)

### C120 · LC-03 · Level 2 · Framework
**Customer says:** "Kiran says there's no Approve button on purchase orders."
**Hidden cause:** The workflow transition for Approve allows only a role Kiran doesn't have, or the order isn't in the state that allows Approve.
**Ask first:** What state is the order in? Which role does the transition need? Does Kiran have it?
**Fix:** Give the role, or fix the transition's allowed role.
**Prove it:** Make a 2-step workflow and test it with two users.
**Escalate when:** Never.
**Source:** KB "Easy steps to setup Workflow" (effqhm98qu)

### C121 · NXT-09 · Level 1 · ERPNext
**Customer says:** "Our storekeeper can't open Stock Entry. It says not permitted."
**Hidden cause:** The user lacks a role that can read Stock Entry, like Stock User.
**Ask first:** Which roles does the user have?
**Fix:** Give the right role. Avoid giving System Manager.
**Prove it:** Make a storekeeper user who sees stock, not accounts.
**Escalate when:** Never.
**Source:** KB category "Users, login and permissions"

### C122 · ACC-04 · Level 2 · ERPNext
**Customer says:** "After go-live, the trial balance shows Rs 40,000 in Temporary Opening."
**Hidden cause:** Opening entries are incomplete. Every opening posts against Temporary Opening; when all are in, it must be zero.
**Ask first:** Which openings are loaded: ledgers, debtors, creditors, stock?
**Fix:** Find the missing or wrong opening and fix it until Temporary Opening is zero.
**Prove it:** Load the world bible openings and get Temporary Opening to zero.
**Escalate when:** Never.
**Source:** KB "Fiscal year errors and opening balances: what to check" (9e8bp50sst)

### C123 · FC-01 · Level 1 · Frappe Cloud
**Customer says:** "We pay for Frappe Cloud. Why can't we add our own app or use server scripts?"
**Hidden cause:** Their site is on a shared (public) bench. Custom apps and server scripts need a private bench.
**Ask first:** Shared or private bench? What do they want to add?
**Fix:** Explain shared vs private bench. Suggest no-code options first, then a private bench or a partner.
**Prove it:** Explain in 3 lines to Farah.
**Escalate when:** They want to move to a private bench.
**Source:** KB "Enable Server Script" (95q76b3tbs), "Installing an app" (3d5s5las8i)

### C124 · SB-08 · Level 2 · ERPNext
**Customer says:** "The freight bill came two weeks after we received and billed the lithium cells."
**Hidden cause:** A Landed Cost Voucher can still be made against the receipt or invoice. It updates the valuation and reposts later entries.
**Ask first:** Is the stock already sold? Is the period closed?
**Fix:** Make a Landed Cost Voucher against the purchase receipt with the freight. Check the repost.
**Prove it:** Add late freight on your own receipt and see the valuation change.
**Escalate when:** The period is closed.
**Source:** KB category "Stock value and reposting"

### C125 · ACC-06 · Level 2 · ERPNext
**Customer says:** "We paid a year's insurance in April. The P&L shows all of it in April."
**Hidden cause:** It was booked as an expense, not as a prepaid asset spread over the year.
**Ask first:** Does it cover 12 months? Monthly P&L needed?
**Fix:** Book it to a prepaid account and move one month to expense each month (Journal Entry), or use deferred expense on the invoice. VERIFY the deferred expense settings.
**Prove it:** Show April's P&L before and after.
**Escalate when:** Never.
**Source:** ERPNext docs: Deferred Revenue and Expense
