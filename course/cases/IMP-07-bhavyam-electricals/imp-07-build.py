"""Build the client files and the expected numbers for IMP-07 Bhavyam Electricals Distributors.

Tally to ERPNext in the middle of the year. All companies, people, GSTINs and figures are fictional.
Run: python3 imp-07-build.py            (writes files/ and prints the expected numbers)
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'scripts'))
from datetime import timedelta  # noqa: E402

from caselib import *  # noqa: E402,F403
import openpyxl  # noqa: E402
from openpyxl.styles import Alignment, Font  # noqa: E402

OUT = outdir()
X = {}

# ---------------------------------------------------------------- parties
BHAVYAM = gstin('27', 'CKHPB6219L')
# customer: (PAN or None, state code, state, city, pincode, state as typed in Tally)
CUST = {
    'Diptiman Electricals': ('AFDPD4471R', '27', 'Maharashtra', 'Nagpur', '440002', 'Maharashtra'),
    'Tejorang Lighting House': ('ABGFT2806C', '27', 'Maharashtra', 'Nagpur', '440012', 'Maharashtra'),
    'Wardhini Electric Stores': ('BQWPG7718E', '27', 'Maharashtra', 'Wardha', '442001', 'Maha.'),
    'Gondvan Power Agencies': ('AAHFG9034K', '27', 'Maharashtra', 'Gondia', '441601', 'maharashtra'),
    'Mahanadi Cable Centre': ('CMRPV1185J', '22', 'Chhattisgarh', 'Raipur', '492001', 'Maharashtra'),
    'Nirmalaya Infra Projects Pvt Ltd': ('AAGCN3392B', '27', 'Maharashtra', 'Nagpur', '440010', 'Maharashtra'),
    'Payoshni Electricals': ('DTKPT5526H', '27', 'Maharashtra', 'Amravati', '444601', 'MH'),
    'Kanhan Hardware': (None, '27', 'Maharashtra', 'Kamptee', '441001', 'Maharashtra'),
    'Pench Pump and Motor Works': ('BZLPP8843M', '27', 'Maharashtra', 'Parseoni', '441105', 'Maharashtra'),
    'Satpuda Switch House': ('ADWFS6107Q', '23', 'Madhya Pradesh', 'Betul', '460001', 'Madhya Pradesh'),
}
SUPP = {
    'Suvidyut Wires Pvt Ltd': ('AAMCS4418P', '27', 'Maharashtra', 'Pune', '411026', 'Maharashtra'),
    'Switchora India Pvt Ltd': ('AAPCS7702D', '24', 'Gujarat', 'Ahmedabad', '382330', 'Gujarat'),
    'Jyotirmay Lamps LLP': ('AATFJ1956N', '27', 'Maharashtra', 'Nagpur', '440016', 'Maharashtra'),
    'Vayuputri Fans Pvt Ltd': ('AAFCV6630A', '36', 'Telangana', 'Hyderabad', '500055', 'Telangana'),
    'Kavachit Switchgear Pvt Ltd': ('AAKCK2047F', '27', 'Maharashtra', 'Pune', '411019', 'Maharashtra'),
    'Nagpur Roadlines': (None, '27', 'Maharashtra', 'Nagpur', '440008', 'Maharashtra'),
}
G = {p: gstin(v[1], v[0]) for p, v in {**CUST, **SUPP}.items() if v[0]}
DIP, TEJ, WAR, GON, MAH, NIR, PAY, KAN, PEN, SAT_ = CUST
SUV, SWI, JYO, VAY, KAV, NRL = SUPP
G_TEJ_WRONG = swap(G[TEJ], 7)
G_KAV_SHORT = G[KAV][:14]
LIMITS = {MAH: 150000, NIR: 600000, GON: 100000}

# ---------------------------------------------------------------- items: name in Tally, clean name, group, unit in Tally, HSN, qty, rate, selling price
ITEMS = [
    ('PVC Wire 1.0 sqmm 90m', 'Wires', 'Coil', '854449', 140, 1050, 1200),
    ('PVC Wire 1.5 sqmm 90m', 'Wires', 'Coil', '854449', 180, 1500, 1700),
    ('PVC Wire 2.5 sqmm 90m', 'Wires', 'COIL', '854449', 96, 2400, 2700),
    ('Modular Switch 6A', 'Switches', 'Nos', '853650', 2400, 32, 40),
    ('Modular Socket 6A', 'Switches', 'NOS', '853669', 1500, 58, 72),
    ('MCB 16A Single Pole', 'Switchgear', 'pcs', '853620', 640, 115, 145),
    ('MCB 32A Double Pole', 'Switchgear', 'Nos', '', 210, 340, 420),
    ('Distribution Box 8 Way', 'Switchgear', 'Nos', '', 64, 850, 1050),
    ('LED Batten 20W', 'Lighting', 'Nos', '940511', -6, 220, 275),
    ('LED Bulb 9W', 'Lighting', 'pcs', '853952', 1800, 62, 80),
    ('Ceiling Fan 1200mm', 'Fans', 'Nos', '841451', 85, 1640, 1950),
    ('Exhaust Fan 10 inch', 'Fans', 'Nos', '841451', 28, 1150, 1400),
]
HSN_MISSING = {'MCB 32A Double Pole': '853620', 'Distribution Box 8 Way': '85371000'}
HSN_SITE = {'940511': '94051100', '853952': '85395200'}  # the 6-digit code is not in the list India Compliance installs
OLD_ITEM, OLD_VALUE = 'Tube Light Patti 40W (old)', 3500  # value without quantity
W10, W15, W25, SWT, SOC, M16, M32, DBX, BAT, BUL, FAN, EXH = [i[0] for i in ITEMS]
RATE = {i[0]: i[5] for i in ITEMS}
PRICE = {i[0]: i[6] for i in ITEMS}
for i in ITEMS:
    assert i[6] > i[5]
X['stock_tally'] = D(sum(i[4] * i[5] for i in ITEMS) + OLD_VALUE)

# ---------------------------------------------------------------- bills pending on 30 Nov 2026
dt = lambda t: datetime.strptime(t, '%d %b %Y').date()
AR = [  # date, Tally ref, party as written in Tally, amount, credit days
    ('9 Jun 2025', 'SI/112', WAR, 18880, 30), ('9 Mar 2026', 'SI/548', GON, 23600, 30), ('18 Jun 2026', 'SI/112', NIR, 141600, 30),
    ('3 Sep 2026', 'SI/268', DIP, 27140, 30), ('21 Sep 2026', 'SI/297', DIP, 35400, 30), ('5 Oct 2026', 'SI/318', TEJ, 44840, 30),
    ('14 Oct 2026', 'SI/331', MAH, 94400, 45), ('19 Oct 2026', 'SI/340', SAT_, 18526, 30), ('29 Oct 2026', 'SI/356', NIR, 88500, 30),
    ('6 Nov 2026', 'SI/371', PAY, 31860, 30), ('11 Nov 2026', 'SI/379', GON, 52510, 30), ('17 Nov 2026', 'SI/388', TEJ, 61360, 30),
    ('20 Nov 2026', 'SI/394', WAR, 29736, 30), ('24 Nov 2026', 'SI/402', 'Diptiman Elec.', 14160, 30), ('26 Nov 2026', 'SI/407', MAH, 26550, 45),
    ('28 Nov 2026', 'SI/411', PAY, 21240, 30),
]
ON_ACCOUNT, ADVANCE = (DIP, 10000, '25 Nov 2026'), (PEN, 25000, '27 Nov 2026')
AP = [
    ('22 Sep 2026', 'SWT/25871', SWI, 64900, 60), ('8 Oct 2026', 'VP/7719', VAY, 106200, 60), ('27 Oct 2026', 'SWPL/4402', SUV, 247800, 45),
    ('10 Nov 2026', 'KSG/1190', KAV, 82600, 45), ('12 Nov 2026', 'JL/1129', JYO, 37760, 30), ('23 Nov 2026', 'SWPL/4571', SUV, 129800, 45),
    ('24 Nov 2026', 'NR/NOV', NRL, 8400, 0),
]
MISSING_BILL = ('28 Nov 2026', 'JL/1187', JYO, 20 * 220, 30)  # net, not in Tally on the export date
miss_net = D(MISSING_BILL[3])
miss_tax = miss_net * 18 / 100
X['missing_total'] = miss_net + miss_tax
clean = lambda p: DIP if p == 'Diptiman Elec.' else p
X['ar_bills'] = D(sum(b[3] for b in AR))
X['ar_ledger'] = X['ar_bills'] - ON_ACCOUNT[1] - ADVANCE[1]
X['ap_tally'] = D(sum(b[3] for b in AP))
X['ap_right'] = X['ap_tally'] + X['missing_total']
assert [r for _, r, *_ in AR].count('SI/112') == 2

# ---------------------------------------------------------------- Tally trial balance, 1 Apr to 30 Nov 2026 (debit plus)
TALLY = {
    'Cash': 38450, 'SBI Current A/c': 184300, 'Sundry Debtors': X['ar_ledger'], 'Godown Deposit': 150000, 'MSEDCL Deposit': 4500,
    'Tata Ace': 320000, 'Furniture and Computers': 96000, 'Input CGST': 78300, 'Input SGST': 78300, 'Input IGST': 14400,
    'Opening Stock': 1140000, 'Purchase A/c': 7260000, 'Salaries': 560000, 'Godown Rent': 160000, 'Transport Charges': 96000,
    'Electricity': 28400, 'Bank Interest': 41300, 'Discount Allowed': 12600, 'Nitin Drawings': 180000,
    'Sundry Creditors': -X['ap_tally'], 'HDFC CC A/c': -612500, 'Tata Ace Loan': -210000,
    'Output CGST': -90000, 'Output SGST': -90000, 'Output IGST': -21600, 'Sales A/c': -8420000, 'Difference in opening balances': -4500,
}
TALLY['Nitin Capital A/c'] = -sum(D(v) for v in TALLY.values())
assert sum(D(v) for v in TALLY.values()) == 0
X['tally_total'] = sum(D(v) for v in TALLY.values() if D(v) > 0)
X['capital_tally'] = -TALLY['Nitin Capital A/c']

# ---------------------------------------------------------------- corrections, then the opening in ERPNext
X['stock_right'] = X['stock_tally'] + miss_net - OLD_VALUE
X['cogs'] = D(TALLY['Opening Stock']) + TALLY['Purchase A/c'] + miss_net - X['stock_right']
X['capital'] = X['capital_tally'] + 4500
CUT = day('Mon 30 Nov 2026')
BK = Books({i[0]: 18 for i in ITEMS})
TO = 'Temporary Opening'
for d_, ref, p, a, _ in AR:
    BK.L.post(dt(d_), f'Opening {ref} {d_}', [('Debtors', a, clean(p)), (TO, -a)])
for d_, ref, p, a, _ in AP:
    BK.L.post(dt(d_), f'Opening {ref}', [('Creditors', -a, p), (TO, a)])
BK.L.post(dt(MISSING_BILL[0]), 'Opening JL/1187', [('Creditors', -X['missing_total'], JYO), (TO, X['missing_total'])])
X['open_qty'] = {i[0]: i[4] + (20 if i[0] == BAT else 0) for i in ITEMS}
assert BK.opening_stock(CUT, 'Opening stock', [(i, q, RATE[i]) for i, q in X['open_qty'].items()]) == X['stock_right']
X['to_before_je'] = -BK.L.balance(TO, CUT)
BS = [('Cash', 38450), ('SBI Current', 184300), ('Security Deposit: godown', 150000), ('Security Deposit: MSEDCL', 4500), ('Vehicle: Tata Ace', 320000),
      ('Furniture and Computers', 96000), ('Input Tax CGST', 78300 + miss_tax / 2), ('Input Tax SGST', 78300 + miss_tax / 2), ('Input Tax IGST', 14400),
      ('Drawings: Nitin', 180000), ('HDFC CC', -612500), ('Vehicle Loan', -210000), ('Output Tax CGST', -90000), ('Output Tax SGST', -90000),
      ('Output Tax IGST', -21600), ('Capital: Nitin', -X['capital']), ('Debtors', -10000, DIP), ('Debtors', -25000, PEN)]
X['bs_to'] = -sum(D(l[1]) for l in BS)
BK.journal(CUT, 'Opening Journal Entry', BS + [(TO, X['bs_to'])])
PL = [('Cost of Goods Sold', X['cogs']), ('Salary', 560000), ('Office Rent', 160000), ('Freight and Forwarding Charges', 96000), ('Utility Expenses', 28400),
      ('Interest Expense', 41300), ('Discount Allowed', 12600), ('Sales', -8420000)]
X['profit_open'] = -sum(D(l[1]) for l in PL)
BK.journal(CUT, 'Profit and loss so far', PL + [(TO, X['profit_open'])])
X['open'] = BK.snap(CUT)
assert TO not in X['open']['tb']
X['ar_open'], X['ap_open'] = X['open']['ar'], X['open']['ap']
X['one_line_total'] = X['open']['total'] - sum(D(l[1]) for l in PL if l[1] > 0)  # if the profit goes into one equity line
X['profit_tally'] = D(8420000) - (1140000 + 7260000 - X['stock_tally']) - 898300
assert X['profit_tally'] - X['profit_open'] == OLD_VALUE  # the missing bill changes nothing in profit, the old stock does

# ---------------------------------------------------------------- curveball 2: the CA's late entry, dated 30 Nov
BK.journal(CUT, 'Depreciation', [('Depreciation', 18000), ('Vehicle: Tata Ace', -18000)])
X['open2'] = BK.snap(CUT)

# ---------------------------------------------------------------- week 1
TUE, WED, THU, FRI, SAT = [day(x) for x in ('Tue 1 Dec 2026', 'Wed 2 Dec 2026', 'Thu 3 Dec 2026', 'Fri 4 Dec 2026', 'Sat 5 Dec 2026')]
P = lambda i, q: (i, q, PRICE[i])
X['s_pay'] = BK.sell(TUE, 'SI Payoshni', PAY, [P(W15, 10), P(SWT, 200)])
BK.receive(TUE, DIP, 40000, 'SBI Current')
X['p_suv'] = BK.buy(WED, 'SWPL/4633', SUV, [(W15, 60, 1520), (W25, 40, 2430)])
BK.journal(WED, 'Tempo', [('Freight and Forwarding Charges', 2500), ('Cash', -2500)])
X['s_nir'] = BK.sell(THU, 'SI Nirmalaya', NIR, [P(W25, 100)])
BK.receive(THU, NIR, 141600, 'HDFC CC')
BK.pay(FRI, SWI, 64900, 'HDFC CC')
X['mah_before'] = BK.L.party('Debtors', FRI)[MAH]
X['s_mah'] = BK.sell(FRI, 'SI Mahanadi', MAH, [P(FAN, 20), P(BUL, 300)], inter=True)
X['mah_after'] = X['mah_before'] + X['s_mah']['total']
assert X['mah_before'] < LIMITS[MAH] < X['mah_after'] < 200000
X['s_pen'] = BK.sell(FRI, 'SI Pench', PEN, [P(M32, 40), P(DBX, 10)])
X['s_kan'] = BK.sell(SAT, 'SI Kanhan', KAN, [P(BAT, 10), P(BUL, 50)])
BK.receive(SAT, KAN, X['s_kan']['total'], 'Cash')
X['week'] = BK.snap(SAT)
WEEK = ('s_pay', 's_nir', 's_mah', 's_pen', 's_kan')
X['week_net'], X['week_total'], X['week_cost'] = (sum(X[k][f] for k in WEEK) for f in ('net', 'total', 'cost'))
X['week_qty'] = {i[0]: BK.S.qty(i[0]) for i in ITEMS}

# ---------------------------------------------------------------- hypercare
X['dip_owes'] = X['week']['ar'][DIP]
X['dip_bills'] = X['dip_owes'] + 10000
X['ret'] = BK.sell(day('Tue 8 Dec 2026'), 'Return Tejorang', TEJ, [P(FAN, 5)], ret=True, cost_rate=RATE)
X['tej_owes'] = BK.L.party('Debtors', day('Tue 8 Dec 2026'))[TEJ]
BK.receive(day('Mon 7 Dec 2026'), PAY, X['s_pay']['total'], 'SBI Current')
BK.journal(day('Fri 11 Dec 2026'), 'Cheque returned', [('Debtors', X['s_pay']['total'], PAY), ('SBI Current', -X['s_pay']['total'])])
BK.journal(day('Fri 11 Dec 2026'), 'Bank charges', [('Bank Charges', 236), ('SBI Current', -236)])
X['pay_owes'] = BK.L.party('Debtors', day('Fri 11 Dec 2026'))[PAY]
BK.receive(day('Mon 14 Dec 2026'), SAT_, 18526, 'SBI Current')
X['sbi_statement_30nov'] = D(184300 + 18526)
gst_out, gst_in = {'CGST': D(90000), 'SGST': D(90000), 'IGST': D(21600)}, {'CGST': 78300 + miss_tax / 2, 'SGST': 78300 + miss_tax / 2, 'IGST': D(14400)}
X['gst_pay'] = {k: gst_out[k] - gst_in[k] for k in gst_out}
X['gst_pay_total'] = sum(X['gst_pay'].values())
X['gst_in'], X['gst_in_total'] = gst_in, sum(gst_in.values())
END = day('Thu 17 Dec 2026')
BK.journal(day('Wed 16 Dec 2026'), 'GST for November', [(f'Output Tax {k}', v) for k, v in gst_out.items()] + [(f'Input Tax {k}', -v) for k, v in gst_in.items()]
           + [('SBI Current', -X['gst_pay_total'])])
X['end'] = BK.snap(END)
inc = lambda s: -s['tb']['Sales']
EXP = ('Cost of Goods Sold', 'Salary', 'Office Rent', 'Freight and Forwarding Charges', 'Utility Expenses', 'Interest Expense', 'Discount Allowed', 'Depreciation', 'Bank Charges')
profit = lambda s: inc(s) - sum(s['tb'].get(a, 0) for a in EXP)
X['profit_open2'], X['profit_week'], X['profit_end'] = profit(X['open2']), profit(X['week']), profit(X['end'])
X['week_gross'] = X['week_net'] - X['week_cost']
assert X['profit_week'] - X['profit_open2'] == X['week_gross'] - 2500
X['gstins'] = {'Bhavyam': BHAVYAM, **G, 'Tejorang as typed': G_TEJ_WRONG, 'Kavachit as typed': G_KAV_SHORT}

# ================================================================ files, in the shape of Tally exports
tdate = lambda d_: f'{d_.day}-{d_:%b-%y}'
HEAD = lambda title, period: [['Bhavyam Electricals Distributors'], ['Plot 18, Wadi Transport Nagar, Nagpur 440023'], [f'GSTIN: {BHAVYAM}'], [title], [period], []]
FULL, ASOF = '1-Apr-26 to 30-Nov-26', 'as on 30-Nov-26'


def book(name, sheets):
    wb = openpyxl.Workbook()
    wb.remove(wb.active)
    for title, rows, hdr in sheets:
        ws = wb.create_sheet(title)
        for r in rows:
            ws.append(r if r else [None])
        ws['A1'].font, ws['A4'].font = Font(bold=True, size=12), Font(bold=True)
        for c in ws[hdr]:
            c.font, c.alignment = Font(bold=True), Alignment(wrap_text=False)
        for row in ws.iter_rows(min_row=hdr + 1):
            for c in row:
                if isinstance(c.value, (int, float)):
                    c.number_format = '#,##,##0.00'
        autosize(ws, hdr)
    wb.save(os.path.join(OUT, name))


num = lambda v: int(v) if D(v) == int(D(v)) else float(v)

# 1. list of ledgers (parties and all others)
led = HEAD('List of Ledgers', ASOF) + [['Name of Ledger', 'Under', 'Closing Balance', 'Dr/Cr', 'GSTIN/UIN', 'State', 'City', 'Pincode']]
bal = {}
for _, _, p, a, _ in AR:
    bal[p] = bal.get(p, 0) + a
bal[DIP] -= 10000
bal[PEN] = -25000
for p in list(CUST)[:1] + ['Diptiman Elec.'] + list(CUST)[1:]:
    c = CUST[clean(p)]
    b = bal.get(p, 0)
    g = {TEJ: G_TEJ_WRONG}.get(p, G.get(clean(p), ''))
    led.append([p, 'Sundry Debtors', abs(b), 'Dr' if b >= 0 else 'Cr', g, c[5], c[3], '' if p == GON else c[4]])
bal = {}
for _, _, p, a, _ in AP:
    bal[p] = bal.get(p, 0) + a
for p, c in SUPP.items():
    led.append([p, 'Sundry Creditors', bal[p], 'Cr', G_KAV_SHORT if p == KAV else G.get(p, ''), c[5], c[3], c[4]])
GROUP = {'Cash': 'Cash-in-hand', 'SBI Current A/c': 'Bank Accounts', 'HDFC CC A/c': 'Bank OD A/c', 'Godown Deposit': 'Deposits (Asset)', 'MSEDCL Deposit': 'Deposits (Asset)',
         'Tata Ace': 'Fixed Assets', 'Furniture and Computers': 'Fixed Assets', 'Tata Ace Loan': 'Secured Loans', 'Nitin Capital A/c': 'Capital Account', 'Nitin Drawings': 'Capital Account',
         'Sales A/c': 'Sales Accounts', 'Purchase A/c': 'Purchase Accounts', 'Opening Stock': 'Stock-in-hand', 'Difference in opening balances': '', 'Transport Charges': 'Direct Expenses',
         **{f'{a} {t}': 'Duties & Taxes' for a in ('Input', 'Output') for t in ('CGST', 'SGST', 'IGST')},
         **{a: 'Indirect Expenses' for a in ('Salaries', 'Godown Rent', 'Electricity', 'Bank Interest', 'Discount Allowed')}}
for a, v in TALLY.items():
    if a in GROUP and a not in ('Opening Stock', 'Difference in opening balances'):
        led.append([a, GROUP[a], num(abs(D(v))), 'Dr' if D(v) > 0 else 'Cr', '', '', '', ''])
book('Tally - List of Ledgers.xlsx', [('List of Ledgers', led, 7)])

# 2 and 3. bills receivable and payable
od = lambda d_, days: max(0, (CUT - (d_ + timedelta(days=days))).days)
rec = HEAD('Bills Receivable', ASOF) + [['Date', 'Ref. No.', "Party's Name", 'Pending Amount', 'Due on', 'Overdue by days']]
for d_, ref, p, a, n in AR:
    rec.append([tdate(dt(d_)), ref, p, a, tdate(dt(d_) + timedelta(days=n)), od(dt(d_), n) or ''])
rec.append([tdate(dt(ON_ACCOUNT[2])), 'On Account', DIP, -10000, '', ''])
rec.append([tdate(dt(ADVANCE[2])), 'ADV-07', PEN, -25000, '', ''])
rec.append(['', '', 'Total', num(X['ar_ledger']), '', ''])
book('Tally - Bills Receivable.xlsx', [('Bills Receivable', rec, 7)])
pay_ = HEAD('Bills Payable', ASOF) + [['Date', 'Ref. No.', "Party's Name", 'Pending Amount', 'Due on', 'Overdue by days']]
for d_, ref, p, a, n in AP:
    pay_.append([tdate(dt(d_)), ref, p, a, tdate(dt(d_) + timedelta(days=n)), od(dt(d_), n) or ''])
pay_.append(['', '', 'Total', num(X['ap_tally']), '', ''])
book('Tally - Bills Payable.xlsx', [('Bills Payable', pay_, 7)])

# 4. trial balance
tb = HEAD('Trial Balance', FULL) + [['Particulars', 'Debit', 'Credit']]
order = ['Nitin Capital A/c', 'Nitin Drawings', 'Tata Ace Loan', 'HDFC CC A/c', 'Sundry Creditors', 'Output CGST', 'Output SGST', 'Output IGST', 'Input CGST', 'Input SGST', 'Input IGST',
         'Tata Ace', 'Furniture and Computers', 'Godown Deposit', 'MSEDCL Deposit', 'Opening Stock', 'Sundry Debtors', 'Cash', 'SBI Current A/c', 'Sales A/c', 'Purchase A/c', 'Transport Charges',
         'Salaries', 'Godown Rent', 'Electricity', 'Bank Interest', 'Discount Allowed', 'Difference in opening balances']
assert sorted(order) == sorted(TALLY)
for a in order:
    v = D(TALLY[a])
    tb.append([a, num(v) if v > 0 else '', num(-v) if v < 0 else ''])
tb.append(['Grand Total', num(X['tally_total']), num(X['tally_total'])])
book('Tally - Trial Balance.xlsx', [('Trial Balance', tb, 7)])

# 5. stock summary, with the item list
st = HEAD('Stock Summary', ASOF) + [['Particulars', 'Group', 'Unit', 'Closing Qty', 'Rate', 'Value']]
for n, g, u, h, q, r, s in ITEMS:
    st.append([n, g, u, q, '' if n == EXH else r, q * r])
st.append([OLD_ITEM, 'Lighting', 'Nos', 0, '', OLD_VALUE])
st.append(['Grand Total', '', '', '', '', num(X['stock_tally'])])
il = HEAD('List of Stock Items', ASOF) + [['Name', 'Group', 'Unit', 'HSN Code', 'GST %', 'Selling Price']]
for n, g, u, h, q, r, s in ITEMS:
    il.append([n, g, u, h, 18, s])
il.append([OLD_ITEM, 'Lighting', 'Nos', '940511', 18, ''])
book('Tally - Stock Summary.xlsx', [('Stock Summary', st, 7), ('Stock Items', il, 7)])

for n, rows in (('ledgers', led), ('bills-receivable', rec), ('bills-payable', pay_), ('trial-balance', tb), ('stock-summary', st), ('stock-items', il)):
    write_csv(os.path.join(OUT, f'imp-07-tally-{n}.csv'), rows[3:])

if __name__ == '__main__':
    show({k: v for k, v in X.items() if k not in ('gstins',)})
    nums = {k: X[k] for k in ('stock_tally', 'stock_right', 'missing_total', 'ar_bills', 'ar_ledger', 'ap_tally', 'ap_right', 'tally_total', 'capital_tally', 'capital', 'cogs', 'to_before_je',
                              'bs_to', 'profit_open', 'profit_open2', 'profit_tally', 'week_net', 'week_total', 'week_cost', 'week_gross', 'profit_week', 'profit_end', 'dip_owes', 'dip_bills',
                              'tej_owes', 'pay_owes', 'sbi_statement_30nov', 'gst_pay_total', 'gst_in_total', 'one_line_total', 'mah_before', 'mah_after')}
    for k in WEEK + ('p_suv', 'ret'):
        nums[k], nums[k + ' net'] = X[k]['total'], X[k]['net']
    for s in ('open', 'open2', 'week', 'end'):
        nums[s + ' total'], nums[s + ' debtors'], nums[s + ' creditors'], nums[s + ' stock'] = (X[s][f] for f in ('total', 'debtors', 'creditors', 'stock'))
    for s in ('open', 'week', 'end'):
        nums.update({f'{s} {a}': abs(v) for a, v in X[s]['tb'].items()})
    for s in ('open', 'week', 'end'):
        nums.update({f'{s} ar {a}': abs(v) for a, v in X[s]['ar'].items()})
        nums.update({f'{s} ap {a}': abs(v) for a, v in X[s]['ap'].items()})
    nums.update({f'gstin {k}': v for k, v in X['gstins'].items()})
    check_notes(('imp-07-bhavyam-coach-notes.md', nums), ('imp-07-bhavyam-client-pack.md', {}))
