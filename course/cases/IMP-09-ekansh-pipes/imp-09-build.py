"""Build the client files and the expected numbers for IMP-09 Ekansh Pipes and Fittings.

Busy to ERPNext: alias codes, HSN gaps, minus stock, and goods that are in the middle on cutover night.
The Busy file layout is a guess. All companies, people, GSTINs and figures are fictional practice data.
Run: python3 imp-09-build.py            (writes files/ and prints the expected numbers)
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'scripts'))
from caselib import *  # noqa: E402,F403
import openpyxl  # noqa: E402
from openpyxl.styles import Font  # noqa: E402

OUT = outdir()
X = {}
# party: (PAN, state code, state, city, pin, type)
P = {
    'Satlujdhara Sanitary House': ('ACMFS5520B', '03', 'Punjab', 'Ludhiana', '141008', 'Dealer'), 'Himdhara Buildcon LLP': ('AAJFH7106M', '02', 'Himachal Pradesh', 'Solan', '173212', 'Contractor'),
    'Kharar Plumbing Point': ('BTRPS9043D', '03', 'Punjab', 'Kharar', '140301', 'Dealer'), 'Harmilap Builders': ('AAKFH2050E', '03', 'Punjab', 'Ludhiana', '141002', 'Contractor'),
    'Ambalika Pipe Syndicate': ('AAUFA3818H', '06', 'Haryana', 'Ambala', '134003', 'Dealer'), 'Doaba Tubewell Service': (None, '03', 'Punjab', 'Jalandhar', '144001', 'Contractor'),
    'Lohvira Tubes Pvt Ltd': ('AABCL6409R', '03', 'Punjab', 'Jalandhar', '144004', 'Supplier'), 'Plastivan Polymers LLP': ('AATFP2267K', '02', 'Himachal Pradesh', 'Baddi', '173205', 'Supplier'),
    'Pittalika Brass Works': ('CQNPP4871S', '24', 'Gujarat', 'Jamnagar', '361004', 'Supplier'),
}
G = {p: gstin(v[1], v[0]) for p, v in P.items() if v[0]}
EKANSH = gstin('03', 'BWMPK3329J')
SAL, HIM, KHA, HAR, AMB, DOA, LOH, PLA, PIT = P
i0 = G[HAR].index('0', 2)
G_HAR_WRONG = G[HAR][:i0] + 'O' + G[HAR][i0 + 1:]  # letter O typed for zero
assert not valid_gstin(G_HAR_WRONG)

# ---------------------------------------------------------------- items: code: (name, HSN, stock unit, metres in a length, cost, contractor price, stock in ERPNext units per Busy)
I = {
    'GIP15': ('GI Pipe 15 mm', '73063090', 'Meter', 6, 95, 120), 'GIP25': ('GI Pipe 25 mm', '73063090', 'Meter', 6, 165, 210), 'UP20': ('UPVC Pipe 20 mm', '391723', 'Meter', 3, 32, 45),
    'CP25': ('CPVC Pipe 25 mm', '391723', 'Meter', 3, 74, 100), 'GE15': ('GI Elbow 15 mm', '730792', 'Nos', 0, 18, 26), 'GT25': ('GI Tee 25 mm', '730799', 'Nos', 0, 46, 64),
    'CE25': ('CPVC Elbow 25 mm', '39174000', 'Nos', 0, 14, 20), 'BV20': ('Brass Ball Valve 20 mm', '848180', 'Nos', 0, 210, 290), 'GV25': ('Brass Gate Valve 25 mm', '848180', 'Nos', 0, 340, 460),
    'SC118': ('Solvent Cement 118 ml', '350691', 'Nos', 0, 58, 80), 'TT12': ('Teflon Tape 12 mm', '391990', 'Nos', 0, 12, 18), 'PC25': ('Pipe Clamp 25 mm', '732690', 'Nos', 0, 9, 14),
}
BUSY_QTY = {'GIP15': 1260, 'GIP25': 840, 'UP20': 900, 'CP25': 420, 'GE15': 1100, 'GT25': 460, 'CE25': 1500, 'BV20': 60, 'GV25': 48, 'SC118': 210, 'TT12': -30, 'PC25': 900}
cost, con = (lambda c: D(I[c][4])), (lambda c: D(I[c][5]))
dea = lambda c: con(c) * D('0.9')
COUNT_TAPE = 150
MID_IN = {'CP25': 150, 'CE25': 500}  # came from Plastivan on 29 Nov, no bill yet. Busy has them in stock
MID_OUT = {'GIP25': 60, 'GV25': 5, 'BV20': 10}  # challan CH/771 to Himdhara, 27 Nov, not billed. Busy has them out of stock
val = lambda d: sum(D(q) * cost(c) for c, q in d.items())
X['stock_busy'], X['tape_fix'], X['mid_in'], X['mid_out'] = val(BUSY_QTY), (COUNT_TAPE + 30) * cost('TT12'), val(MID_IN), val(MID_OUT)
OPEN_QTY = {c: (COUNT_TAPE if c == 'TT12' else q) - MID_IN.get(c, 0) + MID_OUT.get(c, 0) for c, q in BUSY_QTY.items()}
X['open_qty'] = OPEN_QTY
X['stock_open'] = val(OPEN_QTY)
assert X['stock_open'] == X['stock_busy'] + X['tape_fix'] - X['mid_in'] + X['mid_out']

# ---------------------------------------------------------------- balances in Busy, 30 Nov 2026
AR = [('10 Oct 2026', 'BS/2150', HAR, 82600), ('2 Nov 2026', 'BS/2188', KHA, 28320), ('12 Nov 2026', 'BS/2201', SAL, 35400), ('20 Nov 2026', 'BS/2215', AMB, 47200), ('25 Nov 2026', 'BS/2222', 'Kharar Plumbing Pt.', 5900),
      ('14 Jul 2026', 'BS/1987', DOA, 11800)]
AP = [('30 Oct 2026', 'LT/5512', LOH, 94400), ('6 Nov 2026', 'PB/760', PIT, 59000), ('9 Nov 2026', 'PP/1790', PLA, 41300)]
X['ar_open'], X['ap_open'] = D(sum(x[3] for x in AR)), D(sum(x[3] for x in AP))
OTHER = [('Cash', 26300), ('PNB Current Account', 342600), ('Security Deposit: godown', 100000), ('Furniture and Racks', 145000), ('Vehicle: Mahindra Pickup', 280000),
         ('Input Tax CGST', 9180), ('Input Tax SGST', 9180), ('Input Tax IGST', 14220), ('Output Tax CGST', -21600), ('Output Tax SGST', -21600), ('Output Tax IGST', -8100),
         ('Loan: Kuldeep Kaur', -300000), ('Capital: Harleen', -950000), ('Drawings: Harleen', 120000)]
other = sum(D(v) for _, v in OTHER)
X['profit_busy'] = other + X['ar_open'] - X['ap_open'] + X['stock_busy']
X['retained'] = other + X['ar_open'] - X['ap_open'] + X['stock_open']
X['profit_diff'] = X['retained'] - X['profit_busy']

CUT = day('Mon 30 Nov 2026')
BK = Books({c: 18 for c in I})
clean = lambda p: KHA if p == 'Kharar Plumbing Pt.' else p
dt = lambda t: datetime.strptime(t, '%d %b %Y').date()
for d_, r, p, a in AR:
    BK.L.post(dt(d_), f'Opening {r}', [('Debtors', a, clean(p)), ('Temporary Opening', -a)])
for d_, r, p, a in AP:
    BK.L.post(dt(d_), f'Opening {r}', [('Creditors', -a, p), ('Temporary Opening', a)])
assert BK.opening_stock(CUT, 'Opening stock', [(c, q, cost(c)) for c, q in OPEN_QTY.items()]) == X['stock_open']
BK.journal(CUT, 'Opening', OTHER + [('Retained Earnings', -X['retained']), ('Temporary Opening', X['retained'] - other)])
X['open'] = BK.snap(CUT)
assert 'Temporary Opening' not in X['open']['tb']

# ---------------------------------------------------------------- week 1
TUE, WED, THU, FRI, SAT = [day(x) for x in ('Tue 1 Dec 2026', 'Wed 2 Dec 2026', 'Thu 3 Dec 2026', 'Fri 4 Dec 2026', 'Sat 5 Dec 2026')]
SRB = 'Stock Received But Not Billed'
c771 = sum(BK.S.issue(c, 'Stores', q) for c, q in MID_OUT.items())
assert c771 == X['mid_out']
BK.journal(TUE, 'DN Himdhara, CH/771', [('Cost of Goods Sold', c771), ('Stock In Hand', -c771)])
for c, q in MID_IN.items():
    BK.S.add(c, 'Stores', q, cost(c))
BK.journal(TUE, 'PR Plastivan', [('Stock In Hand', X['mid_in']), (SRB, -X['mid_in'])])
L_ = lambda c, lengths: lengths * I[c][3]
X['s_sal'] = BK.sell(TUE, 'SI Satlujdhara', SAL, [('GIP15', L_('GIP15', 25), dea('GIP15')), ('GE15', 250, dea('GE15')), ('SC118', 25, dea('SC118'))])
t = X['mid_in'] * 18 / 100
X['p_pla'] = {'net': X['mid_in'], 'gst': t, 'total': X['mid_in'] + t}
BK.journal(WED, 'PP/1884', [(SRB, X['mid_in']), ('Input Tax IGST', t), ('Creditors', -X['mid_in'] - t, PLA)])
X['s_har'] = BK.sell(WED, 'SI Harmilap', HAR, [('GIP25', L_('GIP25', 20), con('GIP25')), ('GT25', 50, con('GT25')), ('PC25', 100, con('PC25'))])
hn = D(60 * 205 + 5 * 460 + 10 * 290)
X['s_him'] = {'net': hn, 'gst': hn * 18 / 100, 'total': hn * 118 / 100, 'cost': c771}
BK.journal(THU, 'SI Himdhara', [('Debtors', X['s_him']['total'], HIM), ('Sales', -hn), ('Output Tax IGST', -X['s_him']['gst'])])
BK.receive(THU, SAL, 35400, 'PNB Current Account')
X['s_amb'] = BK.sell(FRI, 'SI Ambalika', AMB, [('UP20', L_('UP20', 100), dea('UP20')), ('CP25', L_('CP25', 50), dea('CP25')), ('CE25', 500, dea('CE25'))], inter=True)
X['p_loh'] = BK.buy(FRI, 'LT/5688', LOH, [('GIP15', L_('GIP15', 100), 97)])
BK.pay(FRI, LOH, 94400, 'PNB Current Account')
X['s_doa'] = BK.sell(SAT, 'SI Doaba', DOA, [('GIP15', L_('GIP15', 2) + 3, con('GIP15')), ('TT12', 25, con('TT12')), ('SC118', 5, con('SC118'))])
BK.receive(SAT, DOA, X['s_doa']['total'], 'Cash')


def full(asof):
    s = BK.snap(asof)
    s['net'], s['cogs'] = -s['tb']['Sales'], s['tb']['Cost of Goods Sold']
    s['gross'] = s['net'] - s['cogs']
    return s


X['week'] = full(SAT)
WEEK = ('s_sal', 's_har', 's_him', 's_amb', 's_doa')
X['week_total'] = sum(X[k]['total'] for k in WEEK)
assert sum(X[k]['net'] for k in WEEK) == X['week']['net'] and sum(X[k]['cost'] for k in WEEK) == X['week']['cogs']
X['week_qty'] = {c: BK.S.qty(c) for c in I}
X['week_len'] = {c: X['week_qty'][c] / I[c][3] for c in I if I[c][3]}

# ---------------------------------------------------------------- hypercare
X['ret'] = BK.sell(day('Mon 7 Dec 2026'), 'Return Satlujdhara', SAL, [('SC118', 25, dea('SC118'))], ret=True, cost_rate={'SC118': 58})
BK.receive(day('Thu 10 Dec 2026'), HAR, 50000, 'PNB Current Account')
X['har_owes'] = BK.L.party('Debtors', day('Thu 10 Dec 2026'))[HAR]
BK.journal(day('Fri 11 Dec 2026'), 'Doaba write off', [('Bad Debts', 11800), ('Debtors', -11800, DOA)])
X['offcut'] = BK.adjust(day('Mon 14 Dec 2026'), 'GIP15', -6, against='Cutting Loss')
END = day('Wed 16 Dec 2026')
X['end'] = full(END)
X['end_profit'] = X['end']['gross'] - 11800 - X['offcut']

# ================================================================ files, in a guessed Busy layout
hsn_file = {'UP20': '', 'GT25': '', 'PC25': '', 'GE15': '7307', 'CE25': '391740'}
tax_file = {'GIP15': 'GST 18%', 'GIP25': 'GST 18%', 'UP20': '18', 'CP25': 'GST18', 'GE15': 'GST 18%', 'GT25': '18%', 'CE25': '18', 'BV20': 'GST 12%', 'GV25': 'GST 12%', 'SC118': 'GST 18%', 'TT12': '18', 'PC25': 'GST 18%'}
GRP = {'GIP15': 'GI PIPE', 'GIP25': 'GI PIPE', 'UP20': 'PLASTIC PIPE', 'CP25': 'PLASTIC PIPE', 'GE15': 'GI FITTING', 'GT25': 'GI FITTING', 'CE25': 'PLASTIC FITTING', 'BV20': 'VALVE', 'GV25': 'VALVE', 'SC118': 'MISC', 'TT12': 'MISC', 'PC25': 'MISC'}
num = lambda v: int(v) if D(v) == int(D(v)) else float(v)
items = [['EKANSH PIPES AND FITTINGS, LUDHIANA'], ['ITEM MASTER WITH STOCK AS ON 30-11-2026'], [], ['Item Name', 'Alias', 'Group', 'Unit', 'HSN', 'Tax Category', 'Cl. Qty', 'Cost', 'Cl. Value', 'Sale Price', 'Dealer Price']]
tot = D(0)


def row(name, alias, c, unit, q, k=1):
    global tot
    v = D(q) * cost(c) * k
    tot += v
    items.append([name, alias, GRP[c], unit, hsn_file.get(c, I[c][1]), tax_file[c], q, num(cost(c) * k), num(v), num(con(c) * k), num(dea(c) * k)])


for c, (n, h, u, ln, co, pr) in I.items():
    if c == 'UP20':
        row('UPVC PIPE 20MM', 'UP20', c, 'Pcs', 300, 3)
    elif c == 'BV20':
        row('BRASS BALL VALVE 20MM', 'BV20', c, 'Pcs', 64)
        row('BALL VALVE BRASS 3/4"', 'BV-20', c, 'Nos', -4)
    else:
        row({'GE15': 'GI ELBOW 1/2"'}.get(c, n.upper().replace(' MM', 'MM').replace(' ML', 'ML')), {'GT25': 'GT-25'}.get(c, c), c, 'Mtr' if u == 'Meter' else {'GE15': 'Pc', 'CE25': 'Nos'}.get(c, 'Pcs'), BUSY_QTY[c])
assert tot == X['stock_busy']
items += [[], ['TOTAL', '', '', '', '', '', '', '', num(tot)]]
acc = [['EKANSH PIPES AND FITTINGS, LUDHIANA'], ['ACCOUNT MASTER WITH BALANCES AS ON 30-11-2026'], [], ['Account', 'Group', 'City', 'State', 'GSTIN', 'Price Category', 'Balance', 'D/C']]
bal = {}
for _, _, p, a in AR + AP:
    bal[p] = bal.get(p, 0) + a
STATE = {SAL: 'PUNJAB', HIM: 'H.P.', KHA: 'Pb', HAR: 'PUNJAB', AMB: 'HARYANA', DOA: 'PUNJAB', LOH: 'PUNJAB', PLA: 'HP', PIT: 'GUJARAT'}
gf = {HAR: G_HAR_WRONG, AMB: G[AMB].lower(), SAL: G[SAL][:2] + ' ' + G[SAL][2:12] + ' ' + G[SAL][12:]}
for p in [SAL, HIM, KHA, 'Kharar Plumbing Pt.', HAR, AMB, DOA, LOH, PLA, PIT]:
    q = clean(p)
    sup = P[q][5] == 'Supplier'
    acc.append([p.upper(), 'Sundry Creditors' if sup else 'Sundry Debtors', P[q][3], STATE[q], '' if p != q else gf.get(q, G.get(q, '')), '' if sup or p != q else {KHA: 'dealer', DOA: ''}.get(q, P[q][5]), bal.get(p, 0), 'Cr' if sup else 'Dr'])
BN = {'Cash': ('CASH', 'Cash in Hand'), 'PNB Current Account': ('PNB CURRENT A/C', 'Bank Accounts'), 'Security Deposit: godown': ('GODOWN SECURITY', 'Securities & Deposits'), 'Furniture and Racks': ('FURNITURE & RACKS', 'Fixed Assets'),
      'Vehicle: Mahindra Pickup': ('MAHINDRA PICKUP', 'Fixed Assets'), 'Input Tax CGST': ('CGST INPUT', 'Duties & Taxes'), 'Input Tax SGST': ('SGST INPUT', 'Duties & Taxes'), 'Input Tax IGST': ('IGST INPUT', 'Duties & Taxes'),
      'Output Tax CGST': ('CGST OUTPUT', 'Duties & Taxes'), 'Output Tax SGST': ('SGST OUTPUT', 'Duties & Taxes'), 'Output Tax IGST': ('IGST OUTPUT', 'Duties & Taxes'), 'Loan: Kuldeep Kaur': ('KULDEEP KAUR LOAN', 'Unsecured Loans'),
      'Capital: Harleen': ('HARLEEN KAUR CAPITAL', 'Capital Account'), 'Drawings: Harleen': ('HARLEEN KAUR DRAWINGS', 'Capital Account')}
for a, v in OTHER:
    acc.append([BN[a][0], BN[a][1], '', '', '', '', abs(v), 'Dr' if v > 0 else 'Cr'])
acc.append(['CLOSING STOCK', 'Stock in Hand', '', '', '', '', num(X['stock_busy']), 'Dr'])
acc.append(['PROFIT TILL DATE (01-04-2026 TO 30-11-2026)', 'Profit & Loss', '', '', '', '', num(X['profit_busy']), 'Cr'])
dr = sum(D(r[6]) for r in acc[4:] if r[7] == 'Dr')
assert dr == sum(D(r[6]) for r in acc[4:] if r[7] == 'Cr')
X['busy_total'] = dr
acc += [[], ['TOTAL DR = TOTAL CR', '', '', '', '', '', num(dr), '']]
out = [['EKANSH PIPES AND FITTINGS, LUDHIANA'], ['OUTSTANDING BILLS AS ON 30-11-2026'], [], ['Party', 'Bill No', 'Date', 'Amount', 'D/C', 'Remark']]
for d_, r, p, a in AR:
    out.append([p.upper(), r, dt(d_).strftime('%d-%m-%Y'), a, 'Dr', {'BS/2150': 'PDC recd 50,000 dt 10-12-26', 'BS/1987': 'not picking phone'}.get(r, '')])
out.append(['TOTAL RECEIVABLE', '', '', num(X['ar_open']), 'Dr', ''])
for d_, r, p, a in AP:
    out.append([p.upper(), r, dt(d_).strftime('%d-%m-%Y'), a, 'Cr', ''])
out.append(['TOTAL PAYABLE', '', '', num(X['ap_open']), 'Cr', ''])
ch = [['PENDING CHALLANS AS ON 30-11-2026'], [], ['Type', 'Challan', 'Date', 'Party', 'Item', 'Qty', 'Unit', 'Remark'],
      ['Material Issued', 'CH/771', '27-11-2026', HIM.upper(), 'GI PIPE 25MM', 60, 'Mtr', 'rate not final, bill not made'], ['Material Issued', 'CH/771', '27-11-2026', HIM.upper(), 'BRASS GATE VALVE 25MM', 5, 'Pcs', ''],
      ['Material Issued', 'CH/771', '27-11-2026', HIM.upper(), 'BRASS BALL VALVE 20MM', 10, 'Pcs', ''],
      ['Material Received', 'PLASTIVAN 3390', '29-11-2026', PLA.upper(), 'CPVC PIPE 25MM', 150, 'Mtr', 'bill to come'], ['Material Received', 'PLASTIVAN 3390', '29-11-2026', PLA.upper(), 'CPVC ELBOW 25MM', 500, 'Nos', '']]


def book(name, sheet, rows, hdr):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = sheet
    for r in rows:
        ws.append(r if r else [None])
    ws['A1'].font = Font(bold=True, size=12)
    for c in ws[hdr]:
        c.font = Font(bold=True)
    autosize(ws, hdr)
    wb.save(os.path.join(OUT, name))


book('Busy - Item Master.xlsx', 'Items', items, 4)
book('Busy - Account Master.xlsx', 'Accounts', acc, 4)
book('Busy - Outstanding.xlsx', 'Outstanding', out, 4)
book('Busy - Pending Challans.xlsx', 'Challans', ch, 3)
for n, r in (('items', items), ('accounts', acc), ('outstanding', out), ('challans', ch)):
    write_csv(os.path.join(OUT, f'imp-09-busy-{n}.csv'), r)

if __name__ == '__main__':
    show(X)
    X['profit_diff'] = abs(X['profit_diff'])
    nums = {k: X[k] for k in ('stock_busy', 'tape_fix', 'mid_in', 'mid_out', 'stock_open', 'ar_open', 'ap_open', 'profit_busy', 'retained', 'profit_diff', 'busy_total', 'week_total', 'har_owes', 'offcut', 'end_profit')}
    for k in WEEK + ('p_pla', 'p_loh', 'ret'):
        nums[k], nums[k + ' net'], nums[k + ' gst'] = X[k]['total'], X[k]['net'], X[k]['gst']
    for s in ('open', 'week', 'end'):
        nums[s + ' total'], nums[s + ' stock'] = X[s]['total'], X[s]['stock']
        nums.update({f'{s} {a}': abs(b) for a, b in X[s]['tb'].items()})
        nums.update({f'{s} ar {a}': abs(b) for a, b in {**X[s]['ar'], **X[s]['ap']}.items()})
    for s in ('week', 'end'):
        nums.update({f'{s} {w}': X[s][w] for w in ('net', 'cogs', 'gross')})
    nums.update({f'gstin {k}': g for k, g in {**G, 'Ekansh': EKANSH, 'Harmilap as typed': G_HAR_WRONG}.items()})
    check_notes(('imp-09-ekansh-coach-notes.md', nums), ('imp-09-ekansh-client-pack.md', {}))
