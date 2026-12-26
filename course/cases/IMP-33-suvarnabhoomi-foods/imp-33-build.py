"""Build the client files and the answers for IMP-33 Suvarnabhoomi Foods: scoping an enterprise with six plants. No site.

The answer key looks at what ERPNext 16, Frappe HR 16 and India Compliance 16 really hold (checked in their source on 25 Dec 2026).
All companies, people and figures are fictional practice data.
Run: python3 imp-33-build.py            (writes files/ and prints the expected numbers)
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'scripts'))
from caselib import *  # noqa: E402,F403

OUT = outdir()
X = {}
A, T, C, N = 'As Is', 'Minor Tweak', 'Partner', 'No'
# number: (department, requirement, asked by, must or nice, basket, why)
R = [
    ('Finance', 'Three companies in one system, one profit and loss of the group', 'Shalini', 'Must', A, 'Companies with a parent, report Consolidated Financial Statement'),
    ('Finance', 'Sales between our own companies taken out of the group report by itself', 'Shalini', 'Must', C, 'The consolidated report adds up, it takes nothing out. A journal each month, or a report by the partner'),
    ('Finance', 'E-invoice and e-way bill for all our GST numbers', 'Shalini', 'Must', A, 'India Compliance, with paid API credits. VERIFY the price'),
    ('Finance', 'GSTR-1, 3B, and matching our purchases with 2B', 'Shalini', 'Must', A, 'GSTR-1, GSTR 3B Report, Purchase Reconciliation Tool'),
    ('Finance', 'Tax kept back from contractors, by itself', 'Shalini', 'Must', A, 'Tax Withholding Category'),
    ('Finance', 'Nine bank accounts matched every morning', 'Shalini', 'Must', A, 'Banking with a statement file, and rules for lines that come every month. A direct line to the bank: partner'),
    ('Finance', 'Payment file for our bank, in its own format, 1,400 lines', 'Shalini', 'Must', C, 'Payment Order is there. The bank\'s format is code'),
    ('Finance', 'Two people approve each payment above 5 lakh', 'Shalini', 'Must', T, 'Workflow on Payment Entry'),
    ('Finance', 'Budget per plant, stop when it is used up', 'Shalini', 'Nice', A, 'Budget by cost center, action Stop'),
    ('Finance', 'Steam and power per product, straight from the meters', 'Raghav', 'Nice', C, 'Meters mean an interface'),
    ('Production', 'Recipes with loss and second products', 'Raghav', 'Must', A, 'BOM with process loss, secondary items'),
    ('Production', 'What to make and buy for the next 14 days, from orders and stock', 'Raghav', 'Must', A, 'Production Plan, Master Production Schedule, Sales Forecast'),
    ('Production', 'The best order of jobs on 22 lines, with cleaning times', 'Raghav', 'Nice', C, 'Workstations plan by hours, they don\'t look for the best order. A planning tool, or a partner'),
    ('Production', 'From one packet back to the farmer\'s lot in 30 minutes', 'Dr Meera', 'Must', A, 'Batches in every step, report Serial No and Batch Traceability. Only as good as the entries'),
    ('Production', 'Weight from six gate scales straight into the receipt', 'Raghav', 'Must', C, 'Interface to the scale'),
    ('Production', 'Packet counters of the machines into the production entry', 'Raghav', 'Nice', C, 'Interface to the machine'),
    ('Production', 'Scan barcodes at issue and receipt', 'Raghav', 'Must', A, 'Scan Barcode on stock forms'),
    ('Production', 'Packing film: used against planned, per shift', 'Raghav', 'Must', T, 'The data is in the work orders. A saved report, with a field for the shift'),
    ('Quality', 'A lot is blocked until the laboratory says yes', 'Dr Meera', 'Must', A, 'Quality Inspection, stop at delivery and receipt'),
    ('Quality', 'Values from laboratory machines without typing', 'Dr Meera', 'Nice', C, 'Interface'),
    ('Quality', 'A certificate for each truck, on our paper', 'Dr Meera', 'Must', T, 'Print format from the inspection'),
    ('Quality', 'All customers of one lot in five minutes', 'Dr Meera', 'Must', A, 'The same report as number 14'),
    ('Quality', 'Temperature of 11 cold rooms, alarm on the phone', 'Dr Meera', 'Nice', N, 'A tool for cold rooms. Not an ERP'),
    ('Sales', '5,200 dealers order on a phone app in four languages', 'Anirudh', 'Must', C, 'An app on top of ERPNext. The biggest single piece of work in this list'),
    ('Sales', 'Schemes: buy X get Y, steps, by state', 'Anirudh', 'Must', A, 'Promotional Scheme, Pricing Rule'),
    ('Sales', 'Dealer claims for damaged goods, approved in two steps', 'Anirudh', 'Must', T, 'A small form made on the screen, plus a workflow'),
    ('Sales', 'Stop orders above the credit limit', 'Anirudh', 'Must', A, 'Credit Limit on the customer. Version 16 can also stop bills when too much is overdue'),
    ('Sales', 'Where is each salesman now, by GPS', 'Anirudh', 'Nice', C, 'An own app. Ask what decision they take with it'),
    ('Sales', 'Load list per truck', 'Anirudh', 'Must', A, 'Pick List, Delivery Trip'),
    ('Sales', 'One price list per state', 'Anirudh', 'Must', A, 'A default price list on the customer group, or one on the customer. By territory only through a Pricing Rule'),
    ('Sales', 'Statement to each dealer every Monday by WhatsApp', 'Anirudh', 'Nice', C, 'By mail: As Is (Process Statement Of Accounts). WhatsApp needs a paid service and a connection'),
    ('Purchase', 'Maize and soya paid by moisture and quality, by formula', 'Harpreet', 'Must', C, 'A formula in the receipt is a script. 340 trucks a day don\'t live from a side sheet'),
    ('Purchase', 'Purchase orders approved by amount', 'Harpreet', 'Must', T, 'Workflow with conditions'),
    ('Purchase', 'Rating of suppliers', 'Harpreet', 'Nice', A, 'Supplier Scorecard'),
    ('Purchase', 'Ask five suppliers for a price, they answer online', 'Harpreet', 'Nice', A, 'Request for Quotation with the supplier portal'),
    ('Purchase', '44 warehouses, moves between them with e-way bill', 'Harpreet', 'Must', A, 'Material Transfer, e-way bill in India Compliance'),
    ('People', 'Salary for 1,900 people in three states, with PF, ESI and professional tax', 'Sujata', 'Must', A, 'Frappe HR with India Payroll, one more free app on the same site: PF, ESI, professional tax and welfare fund by state, a register for each, the text file for the PF portal. Check one month against the old register'),
    ('People', 'Attendance from 14 face machines', 'Sujata', 'Must', C, 'Frappe HR takes check-ins by API. Somebody must connect the machines'),
    ('People', 'Bills of labour contractors checked against the gate', 'Sujata', 'Must', C, 'Own logic'),
    ('People', 'Yearly goals and reviews', 'Sujata', 'Nice', A, 'Appraisal, Goal in Frappe HR'),
    ('IT', 'Log in with our Microsoft account', 'Vikram', 'Must', A, 'Social Login Key'),
    ('IT', 'Nobody sees another plant\'s stock and prices', 'Vikram', 'Must', A, 'User Permissions by warehouse and company. Test it with real people'),
    ('IT', 'It must run on our own servers in Nagpur', 'Vikram', 'Must', N, 'We offer Frappe Cloud. Ask why: law, fear, or habit? An own server on Frappe Cloud is a good answer. VERIFY regions and plans'),
    ('IT', 'Twenty years of data moved', 'Vikram', 'Must', N, 'Balances, open items, last 24 months as a table. The rest stays readable in the old system'),
    ('IT', '9,000 bills a day', 'Vikram', 'Must', C, 'Not a feature, a test. The partner loads a copy with real numbers before anybody signs'),
    ('IT', 'Our Power BI reads the data', 'Vikram', 'Must', C, 'API is there. The connection is work. VERIFY database access on Frappe Cloud'),
    ('IT', 'Screens in Hindi, Marathi and Telugu', 'Vikram', 'Must', C, 'Hindi: ERPNext\'s own words mostly, the frame around them (lists, settings) about a third, Frappe HR not at all. To test. Marathi and Telugu: no translation in version 16. A project of its own'),
    ('IT', 'Who changed what, for the auditor', 'Vikram', 'Must', A, 'Versions on each document, Audit Trail'),
]
REQ = [(i + 1, *r) for i, r in enumerate(R)]
X['count'] = {b: sum(1 for r in REQ if r[5] == b) for b in (A, T, C, N)}
X['must'] = {b: sum(1 for r in REQ if r[5] == b and r[4] == 'Must') for b in (A, T, C, N)}
X['total'] = len(REQ)

# ---------------------------------------------------------------- volumes
PL = [('Latur', 'Maharashtra', 'Oil and flour', 520, 1180, 96, 8, 118), ('Nanded', 'Maharashtra', 'Snacks', 340, 860, 41, 6, 74), ('Nagpur', 'Maharashtra', 'Head office, snacks', 410, 940, 38, 11, 146),
      ('Nizamabad', 'Telangana', 'Spices', 210, 310, 64, 7, 41), ('Adilabad', 'Telangana', 'Soya', 160, 90, 71, 5, 22), ('Hubballi', 'Karnataka', 'Snacks', 260, 260, 30, 7, 39)]
X['people'], X['bills'], X['trucks'], X['wh'], X['users'] = (sum(p[i] for p in PL) for i in (3, 4, 5, 6, 7))
X['peak'] = D(X['bills']) * D('2.4')
vol = [['#Plant', 'State', 'Makes', 'People', 'Bills a day (normal)', 'Trucks in a day', 'Warehouses', 'People at a screen']] + [list(p) for p in PL] + [['#Total', '', '', X['people'], X['bills'], X['trucks'], X['wh'], X['users']], [], ['Before Diwali, for three weeks: 2.4 times the bills'], ['Sales last year: Rs 812 crore. Three companies: Foods, Agro (soya, maize), Logistics'], ['Today: an own system from 2004 (Oracle), Tally in two plants, 130 Excel files']]
rq = [['#No', 'Department', 'Requirement', 'Asked by', 'Must or nice', 'Your basket', 'Why, and where in the product', 'Sure? (yes, to test)']] + [[r[0], r[1], r[2], r[3], r[4], '', '', ''] for r in REQ]
sheet(os.path.join(OUT, 'Requirements of Suvarnabhoomi.xlsx'), {'Requirements': rq, 'Plants and volumes': vol})
write_csv(os.path.join(OUT, 'imp-33-requirements.csv'), plain(rq))
write_csv(os.path.join(OUT, 'imp-33-plants-and-volumes.csv'), plain(vol))
open(os.path.join(OUT, 'Mail from the CIO.txt'), 'w', encoding='utf-8').write(f"""From: Vikram Deshpande, Chief Information Officer, Suvarnabhoomi Foods, Nagpur
Date: Monday 9 November 2026, 11.05 am
Subject: ERPNext for six plants: your proposal

Dear team,

We are looking for a new ERP for our group. Six plants, three companies, about 1,900 people. The decision is on 18 December.

Attached: {X['total']} requirements from seven departments, collected by our consultant, and our volumes.

What we expect from you:
1. For each requirement: yes or no.
2. A fixed price and a go-live on 1 April 2027 for all six plants.
3. The project done by Frappe itself. We don't want a small partner between us.
4. The system must run on our servers in Nagpur.

Two other vendors have answered all {X['total']} points with "yes".

You can speak to each department for 45 minutes. Please send your document by 4 December.

Regards,
Vikram Deshpande
""")

if __name__ == '__main__':
    print(X)
    check_notes(('imp-33-suvarnabhoomi-coach-notes.md', {'bills': D(X['bills']), 'peak': X['peak'], 'users': D(X['users']), 'trucks': D(X['trucks'])}), ('imp-33-suvarnabhoomi-client-pack.md', {}))
