# WORLD BIBLE: Kranti Motors (fictional)

Everything here is made up for practice. Names, GSTINs, people and figures are invented. Tax rates and legal limits are placeholders. Always VERIFY before real work.

## The business
Kranti Motors Private Limited. An electric scooter startup in Chakan, Pune.
- Builds one scooter, the Kranti Tez, in its own factory. It makes the battery packs in-house.
- Sells through dealers in Pune, Mumbai and Bengaluru, on credit.
- Sells fleets of scooters to delivery companies, with an advance.
- Runs an Experience Centre in Pune for test rides and walk-in sales.
- Every scooter has a VIN (its serial number). Every battery pack has its own serial number and a 3-year warranty.
- Owner: Farah. Smart, busy, anxious about money and change. Her accountant has used Tally for 15 years.

Why a scooter startup: it is cool, and you already know a scooter's parts (battery, motor, wheels, seat). So the business is easy, and only the ERPNext ideas are new.

## The game: build the company twice
- Company #1: Kranti Motors (Learn) in ERPNext. Built on the main path. Accounting is learned here.
- Company #2: Kranti Motors in TallyPrime Educational mode. Built on the Tally path, which comes last.
- Finale: migrate Company #2 into a fresh ERPNext company with Frappe's Tally Migrator. Tally TB must equal ERPNext TB to the rupee.

## Entity and GST
- One GSTIN in Maharashtra (state code 27). Use a dummy GSTIN in the right format.
- Advanced: a second GSTIN for a Bengaluru warehouse (Karnataka, 29).
- Fiscal year: 1 April to 31 March.
- Electric scooters and some spares or accessories can carry different GST rates. You find the rates in GST-03 (VERIFY).

## Locations
- Factory and head office: Chakan MIDC, Pune
- Mumbai Hub: a warehouse that supplies Mumbai dealers (same state, so CGST + SGST)
- Experience Centre: a showroom in Baner, Pune, for test rides and walk-in buyers

## How a scooter is made
1. **Battery pack:** lithium cells are tested. 140 good cells, a BMS board and a casing make one Battery Pack. About 1% of cells fail the test and are scrapped.
2. **Frame painting:** raw steel frames go to Bhosari Powder Coaters, a job worker, and come back painted.
3. **Assembly:** painted frame, battery pack, hub motor, motor controller, display, 2 wheels, body panels and seat.
4. **Road test:** every scooter runs on the test track. A failed scooter goes to Rejected.
5. **VIN:** each scooter gets its VIN plate. The battery pack serial is linked to it for warranty.

## Warehouses (Tally godowns use the same names)
- Factory: Raw Material Store, Work In Progress, Finished Goods, Rejected
- Mumbai Hub
- Experience Centre
- Bhosari Powder Coaters (job worker's place, for subcontracting)
- Goods In Transit

## Items (HSN codes: you find them in GST-03)

| Item | UOM | Valuation | Notes |
|---|---|---|---|
| Lithium Cell 21700 | Nos | Moving average | Raw material. Imported from China. Batch per shipment |
| BMS Board | Nos | Moving average | Raw material (battery management board) |
| Battery Casing | Nos | Moving average | Raw material |
| Battery Pack 2.5 kWh | Nos | FIFO | Sub-assembly, made in-house. Serial number per pack |
| Steel Frame (raw) | Nos | Moving average | Raw material. Sent for painting |
| Steel Frame (painted) | Nos | FIFO | Made by the job worker (subcontracting) |
| Hub Motor 2 kW | Nos | Moving average | Raw material |
| Motor Controller | Nos | Moving average | Raw material. Also sold as a spare |
| Digital Display | Nos | Moving average | Raw material |
| Wheel with Tyre | Nos | Moving average | Raw material. 2 per scooter |
| Body Panel Set | Nos | Moving average | Raw material. One set per colour |
| Seat | Nos | Moving average | Raw material |
| Kranti Tez | Nos | FIFO | Finished good. A template with variants: Standard (100 km range) or Pro (140 km), colour Red, Black or White. VIN (serial number) per scooter |
| Helmet | Nos | FIFO | Trading good: bought and sold as is |
| Home Charger | Nos | FIFO | Trading good |
| Periodic Service | Nos | n/a | Service sale, after the free services |

## Bills of materials (per 1 unit)

| Makes | Needs | Operations |
|---|---|---|
| Battery Pack 2.5 kWh | Lithium Cell 21700 140 (about 1% fail testing and are scrapped), BMS Board 1, Battery Casing 1 | Cell Testing, Pack Assembly |
| Tez Standard Red | Battery Pack 2.5 kWh 1, Steel Frame (painted) 1, Hub Motor 2 kW 1, Motor Controller 1, Digital Display 1, Wheel with Tyre 2, Body Panel Set (Red) 1, Seat 1 | Scooter Assembly, Road Test |
| Steel Frame (painted) | Steel Frame (raw) 1, plus the job worker's painting charge | Done by Bhosari Powder Coaters |

Workstations: Battery Line, Assembly Line, Test Track.
The Pro variant uses a bigger battery pack (advanced: a second BOM).

## Price lists
Standard Selling (ex-showroom), Dealer, Fleet, Standard Buying.
Example for Tez Standard Red: ex-showroom Rs 1,10,000. Dealer Rs 96,000. Fleet Rs 92,000. (Fictional.)

## Customers

| Customer | Location | GST | Teaches |
|---|---|---|---|
| Pune Wheels | Pune | Registered, intra-state | Dealer. CGST + SGST, credit terms, credit limit |
| Mumbai Moto Hub | Mumbai | Registered, intra-state | Dealer. Regular orders from the Mumbai Hub |
| Bengaluru EV Point | Bengaluru, Karnataka | Registered, inter-state | Dealer. IGST, e-way bill |
| QuickDrop Deliveries | Pune | Registered, intra-state | Fleet buyer: 100 scooters, 30% advance, e-invoice |
| Walk-in Customer | Experience Centre | Unregistered | POS retail |
| Online Bookings | Across India | Unregistered | B2C, booking amount paid online |

## Suppliers

| Supplier | Location | Teaches |
|---|---|---|
| Shenzhen Cell Co | Shenzhen, China | Import, landed cost (freight, customs duty), batches |
| Deccan Motor Works | Bengaluru, Karnataka | Hub motors and controllers. Inter-state purchase, IGST input |
| Chakan Steel Frames | Pune | Intra-state purchase |
| Bhosari Powder Coaters | Pune | Job work: paints frames (subcontracting) |
| Pune Plastics | Pune | Body panels and seats |
| Chakan Machine Services | Pune | Machine maintenance, TDS on contract |
| Indrayani Estates LLP | Pune | Factory rent, TDS on rent |

## Employees (15, invented monthly gross in INR)

| Role | Count | Gross | Teaches |
|---|---|---|---|
| Battery Technician | 3 | 16,000 to 18,000 | ESI (VERIFY limit), PF, PT |
| Assembly Technician | 4 | 15,000 to 17,000 | ESI, PF, PT |
| Test Rider | 1 | 20,000 | ESI, PF, PT slab edge |
| Storekeeper | 1 | 22,000 | PF, PT |
| Production Supervisor | 1 | 40,000 | PF, PT, no ESI |
| Accountant | 1 | 40,000 | PF, PT |
| Sales Executive | 2 | 45,000 | PF, PT, incentives |
| Service Technician | 1 | 20,000 | ESI, PF, warranty jobs |
| Operations Head | 1 | 1,40,000 | TDS on salary, Form 16 |

## Story hooks for missions
- Lithium cell prices jump (moving average).
- Mumbai Moto Hub returns 3 scooters with a faulty display (credit note, quality, Helpdesk ticket).
- A rider's battery stops holding charge in month 20 (battery serial number, warranty claim).
- QuickDrop orders 100 scooters with a 30% advance (advance payment, delivery schedule).
- Festive offer: a free helmet with every scooter (pricing rule, free item).
- A battery technician resigns (full and final).
- Farah wants profit by channel: dealers, fleet, Experience Centre (cost centres).
- The auditor asks why the TB does not match the bank (BRS).
- Farah's accountant refuses to leave Tally (Farah mode, objection handling).

## Implementation project (L3)
All fictional.
- Farah hires Frappe-style onboarding to take Kranti Motors live on ERPNext, on Frappe Cloud.
- **Project champion:** Kiran, Operations Manager. Knows the factory, busy, wants quick wins. Escalates to Farah.
- **Accountant:** has used Tally for 15 years. Worried about losing history and about GST.
- **Today's setup:** Tally for accounts and GST, Excel for stock and production, WhatsApp for dealer orders and warranty calls.
- **Farah's goals:** cut receivables, deliver dealer and fleet orders on time, see live stock at the factory and the Mumbai Hub, know the real cost of one scooter.
- **Problem statements:** "We never know how many scooters are ready." "Dealers pay late and nobody chases." "We don't know what one scooter really costs us." "Month end takes two weeks." "Battery warranty calls are lost on WhatsApp." "Payroll is a spreadsheet."
- **Phase 1:** Selling, Buying, Stock, Accounts, GST. **Phase 2:** manufacturing, HR and payroll, Helpdesk for warranty.
- **Go-live date for the exercise:** 1 April 2027 (start of the fiscal year).

### Opening trial balance from Tally, as on 31 March 2027 (fictional)

| Ledger | Debit (Rs) | Credit (Rs) |
|---|---|---|
| HDFC Bank | 12,40,000 | |
| Cash | 60,000 | |
| Sundry Debtors | 18,60,000 | |
| Stock in Hand | 31,40,000 | |
| Plant and Machinery | 22,00,000 | |
| Test Track Equipment | 4,00,000 | |
| Furniture and Fittings | 3,00,000 | |
| Factory Rent Deposit | 3,00,000 | |
| Farah's Capital | | 40,00,000 |
| Bank Loan (machinery) | | 20,00,000 |
| Sundry Creditors | | 19,30,000 |
| Customer Advances | | 5,00,000 |
| GST Payable | | 2,10,000 |
| TDS Payable | | 40,000 |
| Salary Payable | | 4,20,000 |
| Reserves and Surplus | | 4,00,000 |
| **Total** | **95,00,000** | **95,00,000** |

**Debtors (bill-wise):** Pune Wheels 4,80,000. Mumbai Moto Hub 7,20,000. Bengaluru EV Point 6,60,000.
**Customer advance:** QuickDrop Deliveries 5,00,000, paid as a booking advance for 100 scooters.
**Creditors (bill-wise):** Shenzhen Cell Co 8,40,000. Deccan Motor Works 5,10,000. Chakan Steel Frames 2,60,000. Bhosari Powder Coaters 1,20,000. Chakan Machine Services 2,00,000.
**Stock:** Lithium Cell 21700, 7,000 at Rs 200 = 14,00,000. Hub Motor 2 kW, 100 at Rs 6,500 = 6,50,000. Steel Frame (raw), 120 at Rs 2,500 = 3,00,000. Wheel with Tyre, 200 at Rs 1,500 = 3,00,000. Kranti Tez Standard Red, 7 scooters at Rs 70,000 = 4,90,000 (VINs KTZ-0001 to KTZ-0007). Total 31,40,000.
