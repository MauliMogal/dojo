"""Build the client files and the expected numbers for IMP-11 Saptak Digital Agency.

Zoho Books to ERPNext for a service firm: projects, timesheets, dollars, monthly fees and advances.
The Zoho file layout is a guess. Exchange rates are practice values. All companies, people, GSTINs and figures are fictional.
Run: python3 imp-11-build.py            (writes files/ and prints the expected numbers)
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'scripts'))
from caselib import *  # noqa: E402,F403

OUT = outdir()
X = {}
G = {'Saptak Digital Agency LLP': gstin('27', 'AEOFS4172N'), 'Tejasvini Foods Pvt Ltd': gstin('27', 'AAJCT5083L'), 'Nilparna Realty LLP': gstin('29', 'AAPFN2916C'), 'Vanraji Resorts Pvt Ltd': gstin('30', 'AAICV7740R'),
     'Sparshika Salon': gstin('27', 'DLMPS3851T'), 'Chitrapat Studio Rentals': gstin('27', 'BXAPC6627J')}
US, TEJ, NIL, VAN, SPA, CHI = G
KAL, MAP, NOR, MIH = 'Kalashri Academy', 'Maplewick Studio Inc', 'Northlake Outfitters LLC', 'Mihir Sathe'
dt = lambda t: datetime.strptime(t, '%Y-%m-%d').date()

# ---------------------------------------------------------------- Zoho invoices: number, date, due, customer, status, currency, rate, lines (item, net), GST %, balance
INV = [
    ('INV-000298', '2025-12-05', '2025-12-20', SPA, 'Overdue', 'INR', 1, [('Social media, monthly', 10000)], 18, 11800),
    ('INV-000412', '2026-09-14', '2026-10-14', NIL, 'PartiallyPaid', 'INR', 1, [('Website design', 100000), ('Hosting setup', 50000)], 18, 77000),
    ('INV-000431', '2026-10-20', '2026-11-19', VAN, 'Overdue', 'INR', 1, [('Video production', 200000)], 18, 236000),
    ('INV-000438', '2026-11-01', '2026-11-08', TEJ, 'Paid', 'INR', 1, [('Social media, monthly', 60000)], 18, 0),
    ('INV-000439', '2026-11-03', '2026-11-18', KAL, 'Overdue', 'INR', 1, [('Brochure design', 20000)], 18, 23600),
    ('INV-000441', '2026-11-10', '2026-12-10', MAP, 'Sent', 'USD', 89, [('Design work, October', 2000), ('Ads management', 1000)], 0, 3000),
    ('INV-000443', '2026-11-18', '2026-12-18', VAN, 'Void', 'INR', 1, [('Video production', 50000)], 18, 59000),
    ('INV-000444', '2026-11-25', '2026-12-25', NIL, 'Draft', 'INR', 1, [('Website design', 75000)], 18, 88500),
    ('INV-000447', '2026-11-28', '2026-12-13', TEJ, 'Sent', 'INR', 1, [('Festive campaign', 30000)], 18, 35400),
]
LIVE = [i for i in INV if i[4] not in ('Void', 'Draft') and i[9]]
X['open_bills'] = {i[0]: (i[3], D(i[9]) * i[6]) for i in LIVE}
X['ar_bills'] = sum(D(i[9]) * i[6] for i in LIVE)
X['csv_sum'] = D(sum(i[9] * len(i[7]) for i in INV))  # what you get by adding the Balance column
X['advance'] = D(1000) * D('89.5')

# ---------------------------------------------------------------- opening, 30 Nov 2026
CUT = day('Mon 30 Nov 2026')
L = Ledger()
TO, BANK, DUSD = 'Temporary Opening', 'HDFC Current Account', 'Debtors USD'
acct = lambda p: DUSD if p in (MAP, NOR) else 'Debtors'
for i in LIVE:
    v = D(i[9]) * i[6]
    L.post(dt(i[1]), f'Opening {i[0]}', [(acct(i[3]), v, i[3]), (TO, -v)])
AP = [('2026-11-05', 'CSR/118', CHI, 29500), ('2026-11-27', 'MS-Nov', MIH, 18000)]
for d_, r, p, a in AP:
    L.post(dt(d_), f'Opening {r}', [('Creditors', -a, p), (TO, a)])
OTHER = [(BANK, 684500), ('Cash', 4200), ('TDS Receivable', 48600), ('Security Deposit: office', 180000), ('Laptops and Cameras', 320000), ('Input Tax CGST', 11250), ('Input Tax SGST', 11250),
         ('Output Tax CGST', -34200), ('Output Tax SGST', -34200), ('Output Tax IGST', -18900), ('Capital: Rucha', -400000), ('Capital: Neeraj', -400000)]
X['profit_open'] = sum(D(v) for _, v in OTHER) + X['ar_bills'] - X['advance'] - 47500
L.post(CUT, 'Opening', OTHER + [(DUSD, -X['advance'], NOR), ('Profit till 30 Nov 2026', -X['profit_open']), (TO, -(sum(D(v) for _, v in OTHER) - X['advance'] - X['profit_open']))])


def snap(asof):
    tb = L.tb(asof)
    ar = {**L.party('Debtors', asof), **L.party(DUSD, asof)}
    income = -tb.get('Service', D(0))
    exp = sum(tb.get(a, D(0)) for a in ('Studio and Equipment Rent', 'Freelancers', 'Bank Charges'))
    fx = tb.get('Exchange Gain/Loss', D(0))
    return {'tb': tb, 'total': L.tb_total(asof), 'ar': ar, 'ap': L.party('Creditors', asof), 'income': income, 'profit': income - exp - fx, 'fx': -fx}


X['open'] = snap(CUT)
assert TO not in X['open']['tb']

# ---------------------------------------------------------------- week 1
TUE, WED, THU, FRI, SAT = [day(x) for x in ('Tue 1 Dec 2026', 'Wed 2 Dec 2026', 'Thu 3 Dec 2026', 'Fri 4 Dec 2026', 'Sat 5 Dec 2026')]


def bill(d, name, cust, net, inter=False, usd=None, sign=1):
    net = D(net)
    if usd:
        v = net * D(usd)
        L.post(d, name, [(DUSD, sign * v, cust), ('Service', -sign * v)])
        return {'usd': net, 'net': v, 'total': v, 'gst': D(0)}
    tax = gst_split(net, 18, inter)
    tot = net + sum(tax.values())
    L.post(d, name, [('Debtors', sign * tot, cust), ('Service', -sign * net)] + [(f'Output Tax {k}', -sign * v) for k, v in tax.items()])
    return {'net': net, 'total': tot, 'gst': sum(tax.values()), **tax}


X['tej_dec'] = bill(TUE, 'Tejasvini December', TEJ, 60000)
X['nil_tds'], X['nil_bank'] = D(15000), D(77000 - 15000)
L.post(TUE, 'Nilparna pays', [(BANK, X['nil_bank']), ('TDS Receivable', X['nil_tds']), ('Debtors', -77000, NIL)])
L.post(WED, 'CSR/126', [('Studio and Equipment Rent', 25000), ('Input Tax CGST', 2250), ('Input Tax SGST', 2250), ('Creditors', -29500, CHI)])
L.post(THU, 'MS-Dec1', [('Freelancers', 30000), ('TDS Payable', -3000), ('Creditors', -27000, MIH)])
L.post(THU, 'Pay November bills', [('Creditors', 29500, CHI), ('Creditors', 18000, MIH), (BANK, -47500)])
X['map_value'], X['map_charge'] = D(3000) * D('90.2'), D(1000)
X['map_bank'] = X['map_value'] - X['map_charge']
X['map_gain'] = X['map_value'] - 267000
L.post(FRI, 'Maplewick pays', [(BANK, X['map_bank']), ('Bank Charges', X['map_charge']), (DUSD, -267000, MAP), ('Exchange Gain/Loss', -X['map_gain'])])
HOURS = {('Omkar Deshmukh', 'Maplewick growth team'): (22, 450), ('Tanya Dsouza', 'Maplewick growth team'): (18, 600)}
X['hours'] = D(sum(h for h, _ in HOURS.values()))
X['hours_cost'] = D(sum(h * c for h, c in HOURS.values()))
X['map_dec'] = bill(SAT, 'Maplewick timesheets', MAP, X['hours'] * 35, usd=90)
X['map_margin'] = X['map_dec']['net'] - X['hours_cost']
X['week'] = snap(SAT)

# ---------------------------------------------------------------- hypercare
L.post(day('Mon 7 Dec 2026'), 'Kalashri pays', [(BANK, 23600), ('Debtors', -23600, KAL)])
X['cn'] = bill(day('Tue 8 Dec 2026'), 'Credit note Maplewick', MAP, 8 * 35, usd=90, sign=-1)
X['map_owes'] = L.party(DUSD, day('Tue 8 Dec 2026'))[MAP]
D10 = day('Thu 10 Dec 2026')
X['nor'] = bill(D10, 'Northlake lookbook', NOR, 2500, usd='90.1')
X['nor_loss'] = D(1000) * D('90.1') - X['advance']
L.post(D10, 'Exchange on advance', [('Exchange Gain/Loss', X['nor_loss']), (DUSD, -X['nor_loss'], NOR)])
X['nor_owes'] = L.party(DUSD, D10)[NOR]
assert X['nor_owes'] == 1500 * D('90.1')
X['van_final'] = bill(day('Wed 16 Dec 2026'), 'Vanraji film, final', VAN, 200000, inter=True)
X['van_tds'], X['van_bank'] = D(20000), D(236000 - 20000)
END = day('Thu 17 Dec 2026')
L.post(END, 'Vanraji pays first half', [(BANK, X['van_bank']), ('TDS Receivable', X['van_tds']), ('Debtors', -236000, VAN)])
X['end'] = snap(END)
X['van_margin'] = D(400000 - 25000 - 30000)
X['tds_total'] = X['end']['tb']['TDS Receivable']

# ================================================================ files in a guessed Zoho layout
cust = [['Contact ID', 'Display Name', 'Company Name', 'Status', 'Currency Code', 'GST Treatment', 'GST Identification Number (GSTIN)', 'Place of Contact', 'Billing City', 'Billing State', 'Billing Country', 'Billing Code', 'Payment Terms'],
        ['1001', 'Tejasvini Foods', TEJ, 'Active', 'INR', 'business_gst', G[TEJ], 'MH', 'Pune', 'Maharashtra', 'India', '411001', '15'],
        ['1002', 'Nilparna Realty LLP', NIL, 'Active', 'INR', 'business_gst', G[NIL], 'MH', 'Bengaluru', 'Karnataka', 'India', '560001', '30'],
        ['1003', 'Vanraji Resorts', VAN, 'Active', 'INR', 'business_gst', G[VAN], 'GA', 'Panaji', 'Goa', 'India', '403001', '30'],
        ['1004', 'Kalashri Academy', '', 'Active', 'INR', 'business_none', '', 'MH', 'Pune', 'Maharashtra', 'India', '411004', '15'],
        ['1005', 'Maplewick Studio', MAP, 'Active', 'USD', 'overseas', '', '', 'Portland', 'Oregon', 'United States', '97205', '30'],
        ['1006', 'Northlake Outfitters', NOR, 'Active', 'USD', 'overseas', '', '', 'Duluth', 'Minnesota', 'United States', '55802', '30'],
        ['1007', 'Sparshika Salon', SPA, 'Inactive', 'INR', 'business_gst', G[SPA], 'MH', 'Pune', 'Maharashtra', 'India', '411038', '15'],
        ['1008', 'Zephyrine Cafe', '', 'Inactive', 'INR', 'business_none', '', 'MH', 'Pune', 'Maharashtra', 'India', '411045', '0'],
        ['1009', 'Test customer', '', 'Active', 'INR', 'consumer', '', 'MH', '', '', 'India', '', '0'],
        ['1010', 'Tejasvini Foods (new)', '', 'Active', 'INR', 'business_none', '', 'MH', 'Pune', '', 'India', '', '0']]
write_csv(os.path.join(OUT, 'Zoho - Contacts.csv'), cust)
items = [['Item Name', 'SKU', 'HSN/SAC', 'Rate', 'Product Type', 'Status', 'Intra State Tax Name'],
         ['Website design', '', '998314', 'INR 100000.00', 'service', 'Active', 'GST18'], ['Hosting setup', '', '998315', 'INR 50000.00', 'service', 'Active', 'GST18'], ['Social media, monthly', '', '', 'INR 60000.00', 'service', 'Active', 'GST18'],
         ['Social Media Monthly', '', '998365', 'INR 10000.00', 'service', 'Inactive', 'GST18'], ['Video production', '', '999612', 'INR 200000.00', 'service', 'Active', 'GST18'], ['Brochure design', '', '998391', 'INR 20000.00', 'service', 'Active', 'GST18'],
         ['Design hours', '', '998391', 'USD 35.00', 'service', 'Active', ''], ['Ads management', '', '998365', 'USD 1000.00', 'service', 'Active', ''], ['Festive campaign', '', '', 'INR 30000.00', 'service', 'Active', 'GST18']]
write_csv(os.path.join(OUT, 'Zoho - Items.csv'), items)
show_name = {TEJ: 'Tejasvini Foods', NIL: 'Nilparna Realty LLP', VAN: 'Vanraji Resorts', KAL: KAL, MAP: 'Maplewick Studio', NOR: 'Northlake Outfitters', SPA: 'Sparshika Salon'}
inv = [['Invoice Date', 'Invoice Number', 'Invoice Status', 'Customer Name', 'Due Date', 'Currency Code', 'Exchange Rate', 'Item Name', 'Quantity', 'Item Price', 'Item Total', 'Tax %', 'Total', 'Balance']]
for n, d_, due, c, st, cur, rate, lines, g, bal in INV:
    tot = sum(a for _, a in lines) * (100 + g) / 100
    for it, a in lines:
        inv.append([d_, n, st, show_name[c], due, cur, f'{rate:.2f}', it, 1, a, f'{a:.2f}', g, f'{tot:.2f}', f'{bal:.2f}'])
write_csv(os.path.join(OUT, 'Zoho - Invoices.csv'), inv)
num = lambda v: f'{D(v):.2f}'
tb = [['Trial Balance', 'Saptak Digital Agency LLP'], ['As of 30 Nov 2026', 'Basis: Accrual'], [], ['Account', 'Net Debit', 'Net Credit']]
ZN = {BANK: 'HDFC Current', 'Cash': 'Petty Cash', 'TDS Receivable': 'TDS Receivable', 'Security Deposit: office': 'Office Deposit', 'Laptops and Cameras': 'Laptops and Cameras', 'Input Tax CGST': 'Input CGST', 'Input Tax SGST': 'Input SGST',
      'Output Tax CGST': 'Output CGST', 'Output Tax SGST': 'Output SGST', 'Output Tax IGST': 'Output IGST', 'Capital: Rucha': 'Partner Capital, Rucha Phadke', 'Capital: Neeraj': 'Partner Capital, Neeraj Kamat'}
rows = [(ZN[a], D(v)) for a, v in OTHER]
rows.insert(2, ('Accounts Receivable', X['ar_bills']))
rows += [('Accounts Payable', D(-47500)), ('Retainer Payments (Unearned Revenue)', -X['advance']), ('Net Income (Apr to Nov 2026)', -X['profit_open'])]
assert sum(v for _, v in rows) == 0
for a, v in rows:
    tb.append([a, num(v) if v > 0 else '', num(-v) if v < 0 else ''])
X['zoho_total'] = sum(v for _, v in rows if v > 0)
tb.append(['Total', num(X['zoho_total']), num(X['zoho_total'])])
tb += [[], ['Accounts Payable detail', 'Bill', 'Date', 'Amount']] + [[p, r, d_, num(a)] for d_, r, p, a in AP]
tb += [[], ['Retainer invoices', 'Number', 'Date', 'Customer', 'Amount', 'Status'], ['', 'RET-00012', '2026-11-24', 'Northlake Outfitters', 'USD 1000.00 @ 89.50', 'Paid']]
tb += [[], ['Recurring invoices', 'Profile', 'Customer', 'Amount', 'Every', 'Next date'], ['', 'Tejasvini monthly', 'Tejasvini Foods', '70800.00', 'month', '2026-12-01']]
write_csv(os.path.join(OUT, 'Zoho - Trial Balance and lists 30 Nov.csv'), tb)
TEAM = [['Name', 'Role', 'Cost per hour (INR)', 'Bills on'], ['Omkar Deshmukh', 'Designer', 450, 'Maplewick, Northlake'], ['Tanya Dsouza', 'Developer', 600, 'Maplewick, Nilparna'], ['Devika Rane', 'Project manager', 700, 'not billed'], ['Mihir Sathe', 'Freelance editor', '', 'per project, sends his own bill']]
PROJ = [['Project', 'Client', 'Type', 'Price', 'Status on 30 Nov'], ['Winter film', 'Vanraji Resorts', 'Fixed', 'INR 4,00,000 + GST, half at start, half on delivery', 'first half billed (INV-000431), shooting in December'],
        ['Maplewick growth team', 'Maplewick Studio', 'By the hour', 'USD 35 an hour', 'running'], ['Website phase 2', 'Nilparna Realty', 'Fixed', 'INR 75,000 + GST on delivery', 'not delivered'],
        ['Lookbook', 'Northlake Outfitters', 'Fixed', 'USD 2,500, 1,000 paid in advance', 'delivery on 10 December'], ['Monthly care', 'Tejasvini Foods', 'Monthly fee', 'INR 60,000 + GST on the 1st', 'running']]
write_csv(os.path.join(OUT, 'Projects and team - Devika.csv'), PROJ + [[]] + TEAM)

if __name__ == '__main__':
    show(X)
    nums = {k: X[k] for k in ('ar_bills', 'csv_sum', 'advance', 'profit_open', 'zoho_total', 'nil_bank', 'nil_tds', 'map_value', 'map_bank', 'map_gain', 'hours_cost', 'map_margin', 'map_owes', 'nor_loss', 'nor_owes', 'van_bank', 'van_margin', 'tds_total')}
    for k in ('tej_dec', 'map_dec', 'cn', 'nor', 'van_final'):
        nums[k] = X[k]['total']
    for s in ('open', 'week', 'end'):
        nums[s + ' total'], nums[s + ' profit'] = X[s]['total'], X[s]['profit']
        nums.update({f'{s} {a}': abs(b) for a, b in X[s]['tb'].items()})
        nums.update({f'{s} ar {a}': abs(b) for a, b in {**X[s]['ar'], **X[s]['ap']}.items()})
    nums.update({f'gstin {k}': g for k, g in G.items()})
    check_notes(('imp-11-saptak-coach-notes.md', nums), ('imp-11-saptak-client-pack.md', {}))
