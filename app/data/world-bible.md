# WORLD BIBLE: The Coffee Company (fictional)

Everything here is made up for practice. Names, GSTINs, people and figures are invented. Tax rates and legal limits are placeholders. Always VERIFY before real work.

## The business
The Coffee Company Private Limited. A Mumbai specialty coffee roaster and cafe chain.
- Roasts beans in its own roastery (light manufacturing).
- Runs 4 cafe outlets.
- Sells wholesale to other cafes.
- Sells online across India.
- Owner: Farah. Smart, busy, anxious about money and change. Her accountant has used Tally for 15 years.

## The game: build the company twice
- Company #1: The Coffee Company (Learn) in ERPNext. Built on the main path. Accounting is learned here.
- Company #2: The Coffee Company in TallyPrime Educational mode. Built on the Tally path, which comes last.
- Finale: migrate Company #2 into a fresh ERPNext company with Frappe's Tally Migrator. Tally TB must equal ERPNext TB to the rupee.

## Entity and GST
- One GSTIN in Maharashtra (state code 27). Use a dummy GSTIN in the right format.
- Advanced: a second GSTIN for a Bengaluru branch (Karnataka, 29).
- Fiscal year: 1 April to 31 March.

## Locations
- Head office: Lower Parel, Mumbai
- Roastery: Bhiwandi, Thane district
- Outlets: Bandra, Lower Parel, Andheri, Powai (all Mumbai, so CGST + SGST)

## Warehouses (Tally godowns use the same names)
- Roastery: Green Bean Store, Roasting WIP, Finished Goods, Packaging Store
- Central Dispatch
- Outlet Bandra, Outlet Lower Parel, Outlet Andheri, Outlet Powai
- Goods In Transit

## Items (HSN codes: you find them in GST-03)

| Item | UOM | Valuation | Notes |
|---|---|---|---|
| Green Arabica, Chikmagalur | Kg | Moving average | Raw material |
| Green Robusta, Coorg | Kg | Moving average | Raw material |
| House Blend Roasted 250 g | Nos | FIFO | Finished good. About 0.3 kg green per pack (guess, covers roast loss) |
| Espresso Blend Roasted 1 kg | Nos | FIFO | Finished good |
| Cold Brew Bottle 250 ml | Nos | FIFO | Finished good, outlets only |
| Paper Cup 8 oz | Nos | Moving average | Consumable |
| Valve Bag 250 g | Nos | Moving average | Packaging |
| Ceramic Mug | Nos | FIFO | Merch, trading good |
| T-shirt | Nos | FIFO | Merch, trading good |
| Cafe beverage service | Nos | n/a | Outlet service sale (restaurant GST: VERIFY) |

## Price lists
Standard Selling (retail), Wholesale Cafe, Standard Buying.

## Customers

| Customer | Location | GST | Teaches |
|---|---|---|---|
| Brew Lane Cafe | Bandra, Mumbai | Registered, intra-state | CGST + SGST, credit terms |
| Pantry Co Corporate Services | BKC, Mumbai | Registered, intra-state | Big B2B invoice, e-invoice |
| Blue Door Cafe | Bengaluru | Registered, inter-state | IGST, e-way bill |
| Sunset Shack | Goa | Registered, inter-state | IGST, e-way bill |
| Chai and Beans Kiosk | Pune | Unregistered | B2C |
| Walk-in Customer | Outlets | Unregistered | POS retail |
| Online Retail Customers | Across India | Unregistered | B2C inter-state |

## Suppliers

| Supplier | Location | Teaches |
|---|---|---|
| Baba Budan Estates | Chikmagalur, Karnataka | Inter-state purchase, IGST input |
| Bhiwandi Packaging Works | Bhiwandi | Intra-state purchase |
| Dairy Fresh Mumbai | Mumbai | Exempt or low-rate supply (VERIFY) |
| MerchPrint Studio | Mumbai | Trading goods |
| RoastTech Services | Pune | Machine maintenance, TDS on contract |
| Lower Parel Properties LLP | Mumbai | Office rent, TDS on rent |

## Employees (12, invented monthly gross in INR)

| Role | Count | Gross | Teaches |
|---|---|---|---|
| Barista | 4 | 16,000 to 20,000 | ESI (VERIFY limit), PF, PT |
| Outlet Manager | 2 | 35,000 | PF, PT, no ESI |
| Roaster | 1 | 28,000 | PF, PT |
| Roastery Helper | 1 | 15,000 | ESI, PF, PT slab edge |
| Accountant | 1 | 40,000 | PF, PT |
| Sales Executive | 1 | 45,000 | PF, PT, incentives |
| Delivery Rider | 1 | 18,000 | ESI, PF |
| Operations Head | 1 | 1,20,000 | TDS on salary, Form 16 |

## Story hooks for missions
- Green bean price jumps (moving average).
- A Goa shipment arrives damaged (credit note, Helpdesk ticket).
- Diwali gift box (new BOM).
- A barista resigns (full and final).
- Farah wants profit by outlet (cost centres).
- The auditor asks why the TB does not match the bank (BRS).
- Farah's accountant refuses to leave Tally (Farah mode, objection handling).

## Implementation project (L3)
All fictional.
- Farah hires Frappe-style onboarding to take The Coffee Company live on ERPNext, on Frappe Cloud.
- **Project champion:** Kiran, Operations Manager. Knows the business, busy, wants quick wins. Escalates to Farah.
- **Accountant:** has used Tally for 15 years. Worried about losing history and about GST.
- **Today's setup:** Tally for accounts and GST, Excel for stock and roasting, WhatsApp for orders.
- **Farah's goals:** cut receivables, deliver to cafes on time, see live stock at each outlet, know the cost per bag.
- **Problem statements:** "We never know live stock at outlets." "Cafes pay late and nobody chases." "We don't know what a bag really costs us." "Month end takes two weeks." "Payroll is a spreadsheet."
- **Phase 1:** Selling, Buying, Stock, Accounts, GST. **Phase 2:** roastery manufacturing, HR and payroll.
- **Go-live date for the exercise:** 1 April 2027 (start of the fiscal year).

### Opening trial balance from Tally, as on 31 March 2027 (fictional)

| Ledger | Debit (Rs) | Credit (Rs) |
|---|---|---|
| HDFC Bank | 8,40,000 | |
| Cash | 35,000 | |
| Sundry Debtors | 6,20,000 | |
| Stock in Hand | 9,15,000 | |
| Roasting Machine | 18,00,000 | |
| Furniture and Fittings | 6,50,000 | |
| Rent Security Deposit | 3,00,000 | |
| Farah's Capital | | 30,00,000 |
| Bank Loan | | 10,00,000 |
| Sundry Creditors | | 4,10,000 |
| GST Payable | | 85,000 |
| TDS Payable | | 15,000 |
| Salary Payable | | 3,20,000 |
| Reserves and Surplus | | 3,30,000 |
| **Total** | **51,60,000** | **51,60,000** |

**Debtors (bill-wise):** Brew Lane Cafe 1,80,000. Pantry Co Corporate Services 2,60,000. Blue Door Cafe 1,20,000. Sunset Shack 60,000.
**Creditors (bill-wise):** Baba Budan Estates 2,90,000. Bhiwandi Packaging Works 70,000. RoastTech Services 50,000.
**Stock:** Green Arabica 600 kg at Rs 900 = 5,40,000. Green Robusta 300 kg at Rs 500 = 1,50,000. House Blend Roasted 250 g, 500 bags at Rs 250 = 1,25,000. Valve Bag 250 g, 20,000 at Rs 5 = 1,00,000. Total 9,15,000.
