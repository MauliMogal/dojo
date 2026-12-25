# Site facts: what a fresh v16 site really does

Tried on a private test site on 25 Dec 2026: Frappe 16.68, ERPNext 16.64, India Compliance 16.13, Frappe HR 16.62, Frappe CRM 1.92, Helpdesk 1.32. All White and Yellow cases were entered there from start to end. The learner's screen still wins.

**How to use this file.** The learner is stuck, or a check shows a strange number: look here before you guess. Follow the help rule of the belt: first ask them to read the message aloud, then ask what it could mean, then point to the place. Don't recite this list.

## Story dates (every case)
The story is in the past, and the site fills in the real today. This causes most of the strange numbers.
| What you see | Why | What to do |
|---|---|---|
| Rate is 0 on a bill, an order or a quotation. The site lets you submit it | Item Price "Valid From" is the real today: by hand, by import with the column empty, and with "Standard Selling Rate" on a new item | Set Valid From to 1 Apr 2026 on all prices. Fix the bills already made |
| "Validity period of this quotation has ended." | Valid Till is before the real today | A later Valid Till |
| "Expiry Date must be after Manufacturing Date" on an old batch | An empty manufacturing date becomes today | Type a manufacturing date |
| Days in the dues report look too high | The filter "Age as on" is on Today | Set it to Report Date |
| Stock value or cost of goods sold is a little off after entries in the wrong order | The site corrects later entries in a job that runs every hour (list: Repost Item Valuation) | Wait, reload, compare again |
| The POS screen refuses: "outdated", or "must be on the same day" | POS bills only on the real date, in a till session of the same day | Story bills as Sales Invoice with "Include Payment (POS)" and the story date |
| Requests from the reorder job show today | They carry the real date | Fine |

## Not there on a new site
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
| "Unable to send email. Please setup default outgoing email account." (Helpdesk) | Settings, General: "Skip email workflow" on a practice site |

## Behaviour worth knowing
- **Credit and debit notes** don't close the old bill by themselves. "Update Outstanding for Self" is ticked: untick it before submit, or join them in Payment Reconciliation.
- **Data Import:** one unknown word in a link column (unit, group, state) stops the whole file until it is mapped or fixed. One date style per file. A customer with a name that exists is refused in an import; typed by hand it becomes "Name - 1".
- **Numbers:** a draft takes a number. Deleting the newest draft gives it back.
- **Opening entries:** profit and loss accounts are refused, stock accounts are refused in a journal, stock comes in by Stock Reconciliation.
- **Payment in another currency:** the difference between the dollars' worth and the money received goes to Exchange Gain/Loss by itself. A bank charge is moved from there with a journal.
- **Helpdesk targets** count working time. "1 day" is 24 working hours.
- **CRM:** keep one deal stage with the type Open, or "Convert to Deal" stops. A Sales User may export and delete leads and deals by default. The deal page has no field for the value until you add it.
- **Addresses in the browser** start with `/desk/` in v16. Old `/app/` addresses still work.

When the learner's site does something that is not here: write it down in the progress doc, with the message word for word.
