# WORLD BIBLE: Pankha Works (fictional)

Everything here is made up for practice. Names, GSTINs, people and figures are invented. Tax rates and legal limits are placeholders. Always VERIFY before real work.

## The business
Pankha Works Private Limited. A ceiling fan maker in Nashik, Maharashtra.
- Makes ceiling fans in its own factory (real manufacturing).
- Sells to dealers and distributors across India, on credit.
- Sells online across India.
- Runs a small factory outlet at the gate for walk-in buyers.
- Gives a 2-year warranty on every fan. Each fan has a serial number.
- Owner: Farah. Smart, busy, anxious about money and change. Her accountant has used Tally for 15 years.

Why a fan factory: everyone knows a fan and its parts. So the business is easy, and only the ERPNext ideas are new.

## The game: build the company twice
- Company #1: Pankha Works (Learn) in ERPNext. Built on the main path. Accounting is learned here.
- Company #2: Pankha Works in TallyPrime Educational mode. Built on the Tally path, which comes last.
- Finale: migrate Company #2 into a fresh ERPNext company with Frappe's Tally Migrator. Tally TB must equal ERPNext TB to the rupee.

## Entity and GST
- One GSTIN in Maharashtra (state code 27). Use a dummy GSTIN in the right format.
- Advanced: a second GSTIN for an Indore depot (Madhya Pradesh, 23).
- Fiscal year: 1 April to 31 March.

## Locations
- Factory and head office: MIDC Satpur, Nashik
- Pune Depot: stocks fans for dealers in Pune (same state, so CGST + SGST)
- Factory Outlet: a small shop at the factory gate, Nashik

## How a fan is made
1. **Winding:** copper wire is wound on a stator to make the motor coil.
2. **Motor assembly:** the coil, bearings and shaft go together into a Motor Assembly.
3. **Blade painting:** plain blades go to Om Powder Coaters, a job worker, and come back painted.
4. **Fan assembly:** motor, 3 painted blades, capacitor, canopy and down rod.
5. **Testing:** every fan runs on the test bench. A failed fan goes to Rejected.
6. **Packing:** one fan per carton, with a serial number sticker.

## Warehouses (Tally godowns use the same names)
- Factory: Raw Material Store, Work In Progress, Finished Goods, Rejected
- Pune Depot
- Factory Outlet
- Om Powder Coaters (job worker's place, for subcontracting)
- Goods In Transit

## Items (HSN codes: you find them in GST-03)

| Item | UOM | Valuation | Notes |
|---|---|---|---|
| Copper Winding Wire | Kg | Moving average | Raw material. Batch per coil |
| Stator Core | Nos | Moving average | Raw material |
| Ball Bearing 6202 | Nos | Moving average | Raw material. Imported from China |
| Fan Blade (plain) | Nos | Moving average | Raw material. Sent for painting |
| Fan Blade (painted) | Nos | FIFO | Made by the job worker (subcontracting) |
| Capacitor 2.5 mfd | Nos | Moving average | Raw material. Also sold as a spare |
| Canopy and Down Rod Set | Nos | Moving average | Raw material |
| Carton Box | Nos | Moving average | Packaging |
| Motor Assembly | Nos | FIFO | Sub-assembly, made in-house |
| Breeze Ceiling Fan | Nos | FIFO | Finished good. A template with variants: size 900, 1200 or 1400 mm, colour White or Brown. Serial number per fan |
| Wall Bracket | Nos | FIFO | Trading good: bought and sold as is |
| Fan Repair Service | Nos | n/a | Service sale, after warranty |

## Bills of materials (per 1 unit)

| Makes | Needs | Operations |
|---|---|---|
| Motor Assembly | Copper Winding Wire 0.4 kg (about 2% is lost as offcuts, sold as scrap), Stator Core 1, Ball Bearing 6202 2 | Winding, Motor Assembly |
| Breeze 1200 White | Motor Assembly 1, Fan Blade (painted) 3, Capacitor 2.5 mfd 1, Canopy and Down Rod Set 1, Carton Box 1 | Fan Assembly, Testing, Packing |
| Fan Blade (painted) | Fan Blade (plain) 1, plus the job worker's painting charge | Done by Om Powder Coaters |

Workstations: Winding Machine, Assembly Line, Test Bench.

## Price lists
Standard Selling (MRP), Dealer, Distributor, Standard Buying.
Example for Breeze 1200 White: MRP Rs 3,000. Dealer Rs 2,300. Distributor Rs 2,150. (Fictional.)

## Customers

| Customer | Location | GST | Teaches |
|---|---|---|---|
| Patil Electricals | Pune | Registered, intra-state | Distributor. CGST + SGST, credit terms, credit limit |
| Sai Electric Stores | Nashik | Registered, intra-state | Dealer. Small regular orders |
| Kumar Traders | Indore, Madhya Pradesh | Registered, inter-state | IGST, e-way bill |
| Shah Builders | Mumbai | Registered, intra-state | One big order of 500 fans, e-invoice |
| Walk-in Customer | Factory Outlet | Unregistered | POS retail |
| Online Customers | Across India | Unregistered | B2C inter-state |

## Suppliers

| Supplier | Location | Teaches |
|---|---|---|
| Shree Copper Wires | Pune | Intra-state purchase, batches |
| Rajkot Blade Works | Rajkot, Gujarat | Inter-state purchase, IGST input |
| Ningbo Bearing Co | Ningbo, China | Import, landed cost (freight, customs duty) |
| Deccan Capacitors | Pune | Intra-state purchase |
| Om Powder Coaters | Nashik | Job work: paints blades (subcontracting) |
| Nashik Cartons | Nashik | Packaging |
| Satpur Machine Services | Nashik | Machine maintenance, TDS on contract |
| Godavari Estates LLP | Nashik | Factory rent, TDS on rent |

## Employees (15, invented monthly gross in INR)

| Role | Count | Gross | Teaches |
|---|---|---|---|
| Winding Operator | 3 | 15,000 to 17,000 | ESI (VERIFY limit), PF, PT |
| Assembly Worker | 4 | 14,000 to 16,000 | ESI, PF, PT |
| Tester | 1 | 20,000 | ESI, PF, PT slab edge |
| Storekeeper | 1 | 22,000 | PF, PT |
| Production Supervisor | 1 | 38,000 | PF, PT, no ESI |
| Accountant | 1 | 40,000 | PF, PT |
| Sales Executive | 2 | 45,000 | PF, PT, incentives |
| Delivery Driver | 1 | 18,000 | ESI, PF |
| Operations Head | 1 | 1,20,000 | TDS on salary, Form 16 |

## Story hooks for missions
- Copper price jumps (moving average).
- Patil Electricals returns 10 fans with wobbly blades (credit note, quality, Helpdesk ticket).
- A home owner calls: her fan stopped in month 14 (serial number, warranty claim).
- Summer rush: plan April production from dealer orders (production plan).
- Diwali scheme for dealers (pricing rule).
- A winding operator resigns (full and final).
- Farah wants profit by sales channel (cost centres).
- The auditor asks why the TB does not match the bank (BRS).
- Farah's accountant refuses to leave Tally (Farah mode, objection handling).

## Implementation project (L3)
All fictional.
- Farah hires Frappe-style onboarding to take Pankha Works live on ERPNext, on Frappe Cloud.
- **Project champion:** Kiran, Operations Manager. Knows the factory, busy, wants quick wins. Escalates to Farah.
- **Accountant:** has used Tally for 15 years. Worried about losing history and about GST.
- **Today's setup:** Tally for accounts and GST, Excel for stock and production, WhatsApp for dealer orders and warranty calls.
- **Farah's goals:** cut receivables, ship dealer orders on time, see live stock at the factory and Pune Depot, know the real cost of one fan.
- **Problem statements:** "We never know how many fans are at the Pune Depot." "Dealers pay late and nobody chases." "We don't know what one fan really costs us." "Month end takes two weeks." "Warranty calls are lost on WhatsApp." "Payroll is a spreadsheet."
- **Phase 1:** Selling, Buying, Stock, Accounts, GST. **Phase 2:** manufacturing, HR and payroll, Helpdesk for warranty.
- **Go-live date for the exercise:** 1 April 2027 (start of the fiscal year).

### Opening trial balance from Tally, as on 31 March 2027 (fictional)

| Ledger | Debit (Rs) | Credit (Rs) |
|---|---|---|
| HDFC Bank | 7,60,000 | |
| Cash | 40,000 | |
| Sundry Debtors | 9,40,000 | |
| Stock in Hand | 11,20,000 | |
| Plant and Machinery | 16,00,000 | |
| Delivery Van | 6,00,000 | |
| Furniture and Fittings | 2,40,000 | |
| Factory Rent Deposit | 2,00,000 | |
| Farah's Capital | | 25,00,000 |
| Bank Loan (machinery) | | 12,00,000 |
| Sundry Creditors | | 7,10,000 |
| GST Payable | | 1,10,000 |
| TDS Payable | | 20,000 |
| Salary Payable | | 3,40,000 |
| Reserves and Surplus | | 6,20,000 |
| **Total** | **55,00,000** | **55,00,000** |

**Debtors (bill-wise):** Patil Electricals 3,80,000. Sai Electric Stores 1,40,000. Kumar Traders 2,60,000. Shah Builders 1,60,000.
**Creditors (bill-wise):** Shree Copper Wires 3,20,000. Rajkot Blade Works 2,10,000. Om Powder Coaters 90,000. Nashik Cartons 40,000. Satpur Machine Services 50,000.
**Stock:** Copper Winding Wire 400 kg at Rs 850 = 3,40,000. Ball Bearing 6202, 2,000 at Rs 60 = 1,20,000. Fan Blade (plain), 3,000 at Rs 70 = 2,10,000. Capacitor 2.5 mfd, 1,500 at Rs 40 = 60,000. Carton Box, 2,000 at Rs 30 = 60,000. Breeze 1200 White, 200 fans at Rs 1,650 = 3,30,000 (serial numbers BRZ-0001 to BRZ-0200). Total 11,20,000.
