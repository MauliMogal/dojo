"""Build the client files and the expected numbers for IMP-21 Kinetik Fabricators.

Sheet metal: bills of material that live in one man's head, kilos and pieces, scrap, work orders that end short.
All companies, people, GSTINs and figures are fictional practice data.
Run: python3 imp-21-build.py            (writes files/ and prints the expected numbers)
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'scripts'))
from caselib import *  # noqa: E402,F403

OUT = outdir()
X = {}
MH, KA, GJ = 'Maharashtra', 'Karnataka', 'Gujarat'
d_ = lambda t: datetime.strptime(t, '%d %b %Y').date()
SHA, KRA, MAL, SCR = 'Shaktidharika Compressors Pvt Ltd', 'Krantivika Machine Tools', 'Malnadika Switchgear Ltd', 'Loharvadika Metals'
STE, TUB, FAS, POW = 'Dakkhanika Steel Traders', 'Konkanika Tubes Pvt Ltd', 'Fastenrika Stores', 'Rangavalika Coatings'
P = {SHA: party('C', MH, 'Chakan', '410501', 'AAJCS4419K'), KRA: party('C', MH, 'Pimpri Chinchwad', '411026', 'ABFFK7702M'), MAL: party('C', KA, 'Bengaluru', '560058', 'AAFCM3318R'), SCR: party('C', MH, 'Pune', '411019', 'AMZPL5540T'),
     STE: party('S', MH, 'Pune', '411019', 'AAKFD8827H'), TUB: party('S', MH, 'Navi Mumbai', '410218', 'AADCK1163B'), FAS: party('S', MH, 'Pimpri Chinchwad', '411018', 'BJXPS6109E'), POW: party('S', GJ, 'Vapi', '396195', 'AAMFR2284N')}
HR, CR, TB, WI, BO, PO, CA, SC = 'HR Sheet 3 mm', 'CR Sheet 1.2 mm', 'MS Tube 25x25', 'Welding Wire', 'Bolt M8x25', 'Powder Grey', 'Castor Wheel 4 in', 'MS Scrap'
MB, GP, CT, FR, TT = 'Motor Bracket MB-3', 'Guard Panel GP-12', 'Cable Tray 2 m', 'Trolley Frame', 'Tool Trolley TT-1'
R = {HR: 58, CR: 66, TB: 71, WI: 96, BO: D('2.5'), PO: 210, CA: 64, SC: 32}
raw = lambda n, h, u: item(n, h, 18, u, group='Raw Material')
I = {HR: raw(HR, '72085110', 'Kg'), CR: raw(CR, '72091690', 'Kg'), TB: raw(TB, '73066100', 'Kg'), WI: raw(WI, '72292000', 'Kg'), BO: raw(BO, '73181500', 'Nos'), PO: raw(PO, '32089090', 'Kg'), CA: raw(CA, '83022000', 'Nos'), SC: item(SC, '72044900', 18, 'Kg', group='Scrap', income='Scrap Sales')}
SELL = {MB: 268, GP: 452, CT: 326, TT: 2380}
I.update({MB: item(MB, '73269099', 18, 'Nos', price=268, group='Finished Goods'), GP: item(GP, '73269099', 18, 'Nos', price=452, group='Finished Goods'), CT: item(CT, '73089090', 18, 'Nos', price=326, group='Finished Goods'), FR: item(FR, '73269099', 18, 'Nos', group='Sub Assemblies'), TT: item(TT, '87168090', 18, 'Nos', price=2380, group='Finished Goods')})
# for `qty` pieces: material, cost of work per piece, scrap that comes back
BOM = {MB: dict(qty=100, rm=[(HR, 260), (PO, 4)], op=11, scrap=[(SC, 30, 32)]), GP: dict(qty=100, rm=[(CR, 420), (BO, 400), (PO, 12)], op=26, scrap=[(SC, 50, 32)]), CT: dict(qty=100, rm=[(CR, 300), (PO, 8)], op=18, scrap=[(SC, 20, 32)]),
       FR: dict(qty=10, rm=[(TB, 64), (WI, D('1.5'))], op=95, scrap=[(SC, 4, 32)]), TT: dict(qty=10, rm=[(FR, 10), (CR, 55), (BO, 160), (CA, 40), (PO, 3)], op=240, scrap=[(SC, 6, 32)])}
RAW, WIP, FIN, YARD = 'Raw Material', 'Work In Progress', 'Finished Goods', 'Scrap Yard'
BANK, SHOP = 'Bhimashankarika Bank CC', 'Shop Floor Cost Taken In'
ACC = {BANK: ('Bank Accounts', 'Bank'), 'Machines': ('Fixed Assets', ''), 'Deposits MIDC and MSEB': ('Loans and Advances (Assets)', ''), 'Capital: Abhijit Kalbhor': ('Equity', 'Equity'), 'Machine Loan': ('Loans (Liabilities)', ''), 'Scrap Sales': ('Direct Income', ''), SHOP: ('Direct Expenses', ''),
       'Wages Shop Floor': ('Direct Expenses', ''), 'Power': ('Direct Expenses', ''), 'Salaries': ('Indirect Expenses', ''), 'Shed Rent': ('Indirect Expenses', ''), 'Freight Outward': ('Indirect Expenses', ''), 'Office Expenses': ('Indirect Expenses', '')}
F = Firm('Kinetik Fabricators', 'KNF', MH, 'Pimpri Chinchwad', '411026', 'S Block 118, Bhosari MIDC', I, P, ACC, pan='AAKFK5519M', wh=RAW, whs=[YARD, 'Rejected'])
F.boms = BOM
CUT = day('Mon 30 Nov 2026')

# ---------------------------------------------------------------- opening
AR = [(d_('18 Oct 2026'), 'KF/402', SHA, D(214760), 45), (d_('9 Nov 2026'), 'KF/431', SHA, D(158120), 45), (d_('4 Nov 2026'), 'KF/425', KRA, D(96760), 30), (d_('12 Nov 2026'), 'KF/437', MAL, D(187030), 60)]
AP = [(d_('2 Nov 2026'), 'DST/7718', STE, D(341020), 30), (d_('19 Nov 2026'), 'DST/7802', STE, D(174640), 30), (d_('6 Nov 2026'), 'KT/2215', TUB, D(83780), 45), (d_('15 Nov 2026'), 'FS/990', FAS, D(21240), 30)]
F.open_bills('C', AR)
F.open_bills('S', AP)
Q = {HR: 3680, CR: 2940, TB: 1120, WI: 38, BO: 2392, PO: 96, CA: 60}  # 2,392 bolts are 46 kg
FG = {MB: (210, D('166.6')), GP: (64, D('322.4')), CT: (45, D('226.4')), TT: (2, D('1512'))}
FLOOR = [(CR, 504), (BO, 480), (PO, D('14.4'))]  # work order for 120 guard panels, already on the floor
SCRAP = 1850
X['tally_stock'] = D(sum(D(Q[k]) * R[k] for k in Q)) + sum(D(a) * b for a, b in FG.values())
X['floor'], X['scrap'] = sum(D(q) * R[k] for k, q in FLOOR), D(SCRAP * 32)
X['stock'] = F.open_stock(CUT, [(k, q, R[k], {'wh': RAW}) for k, q in Q.items()] + [(k, q, R[k], {'wh': WIP}) for k, q in FLOOR] + [(k, a, b, {'wh': FIN}) for k, (a, b) in FG.items()] + [(SC, SCRAP, 32, {'wh': YARD})])
assert X['stock'] == X['tally_stock'] + X['floor'] + X['scrap']
BS = [(BANK, -486200), ('Cash', 32450), ('Machines', 3840000), ('Deposits MIDC and MSEB', 265000), ('Input Tax CGST', 48320), ('Input Tax SGST', 48320), ('Input Tax IGST', 6140), ('Output Tax CGST', -71240), ('Output Tax SGST', -71240), ('Output Tax IGST', -28530), ('Machine Loan', -1650000)]
OPS, PUR, SAL = 712000, 9846000, 15620000
EXP = [('Wages Shop Floor', 1764000), ('Power', 486000), ('Salaries', 1128000), ('Shed Rent', 440000), ('Freight Outward', 214000), ('Office Expenses', 96800)]
X['cogs'] = OPS + PUR - X['stock']
PL = [('Sales', -SAL), ('Cost of Goods Sold', X['cogs'])] + EXP
X['profit'] = -sum(D(v) for _, v in PL)
X['tally_profit'] = X['profit'] - X['floor'] - X['scrap']
X['capital'] = -F.open_rest(CUT, BS + PL, plug='Capital: Abhijit Kalbhor')
F.custom('open wo', CUT, name='WO GP opening', fg=GP, qty=120)
X['open'] = F.snap(CUT, 'open')

# ---------------------------------------------------------------- week 1
TUE, WED, THU, FRI, SAT = [day(x) for x in ('Tue 1 Dec 2026', 'Wed 2 Dec 2026', 'Thu 3 Dec 2026', 'Fri 4 Dec 2026', 'Sat 5 Dec 2026')]
op = lambda fg, n: [(SHOP, BOM[fg]['op'] * n)]
W = {}
W['GP'] = finish_wo(F, TUE, 'WO GP opening', GP, 120, FLOOR, op(GP, 120), [(SC, 60, 32)])
start_wo(F, TUE, 'WO MB', MB, 400, [(HR, 1040), (PO, 16)], RAW)
X['s1'] = F.sell(TUE, 'S1 Shaktidharika', SHA, [(GP, 150, 452, {'wh': FIN}), (MB, 200, 268, {'wh': FIN})])
X['p1'] = F.buy(WED, 'DST/7866', STE, [(CR, 2355, 67), (HR, 1472, 58)])
W['MB'] = finish_wo(F, WED, 'WO MB', MB, 392, [(HR, 1040), (PO, 16)], op(MB, 400), [(SC, 138, 32)], loss=8)
start_wo(F, WED, 'WO FR', FR, 25, [(TB, 160), (WI, D('3.75'))], RAW)
X['s2'] = F.sell(THU, 'S2 Malnadika', MAL, [(MB, 380, 268, {'wh': FIN})])
W['FR'] = finish_wo(F, THU, 'WO FR', FR, 25, [(TB, 160), (WI, D('3.75'))], op(FR, 25), [(SC, 10, 32)])
start_wo(F, THU, 'WO CT', CT, 200, [(CR, 600), (PO, 16)], RAW)
F.receive(THU, SHA, 214760, BANK, [('KF/402', 214760)])
X['p2'] = F.buy(FRI, 'FS/1021', FAS, [(BO, 1560, D('2.5')), (CA, 40, 66)])  # 30 kg of bolts at 130
W['CT'] = finish_wo(F, FRI, 'WO CT', CT, 200, [(CR, 600), (PO, 16)], op(CT, 200), [(SC, 40, 32)])
start_wo(F, FRI, 'WO TT', TT, 25, [(CR, D('137.5')), (BO, 400), (CA, 100), (PO, D('7.5'))], RAW)
F.move(FRI, [(FR, 25)], FIN, WIP)
F.pay(FRI, STE, 341020, BANK, [('DST/7718', 341020)])
W['TT'] = finish_wo(F, SAT, 'WO TT', TT, 20, [(FR, 20), (CR, 116), (BO, 320), (CA, 80), (PO, 6)], op(TT, 20), [(SC, 18, 32)])
X['s3'] = F.sell(SAT, 'S3 Krantivika', KRA, [(TT, 22, 2380, {'wh': FIN}), (CT, 60, 326, {'wh': FIN})])
X['s4'] = F.sell(SAT, 'S4 scrap', SCR, [(SC, 1500, 34, {'wh': YARD})])
X['week'] = F.snap(SAT, 'week')
X['made'] = {k: (v['rm'], v['extra'], v['scrap'], v['cost'], v['rate']) for k, v in W.items()}
X['wip'] = {k: (F.qty(k, WIP), F.value(WIP, k)) for k in (FR, CR, BO, CA, PO) if F.qty(k, WIP)}
X['wip_total'] = F.value(WIP)

# ---------------------------------------------------------------- hypercare
X['r1'] = F.sell(day('Mon 7 Dec 2026'), 'R1 Malnadika', MAL, [(MB, 14, 268, {'wh': 'Rejected'})], ret='S2 Malnadika')
W['TT2'] = finish_wo(F, day('Tue 8 Dec 2026'), 'WO TT', TT, 5, [(FR, 5), (CR, D('21.5')), (BO, 80), (CA, 20), (PO, D('1.5'))], op(TT, 5), [(SC, 3, 32)])
F.move(day('Tue 8 Dec 2026'), [(CR, F.qty(CR, WIP))], WIP, RAW) if F.qty(CR, WIP) else None
X['s5'] = F.sell(day('Wed 9 Dec 2026'), 'S5 Shaktidharika', SHA, [(CT, 100, 326, {'wh': FIN})])
X['short'] = (F.qty(HR, RAW), F.qty(HR, RAW) - 47)
X['loss'] = F.issue(day('Thu 10 Dec 2026'), [(HR, 47)], 'Stock Adjustment', RAW)
F.journal(day('Fri 11 Dec 2026'), 'Weekly wages', [('Wages Shop Floor', 58600), (BANK, -58600)])
X['end'] = F.snap(day('Fri 11 Dec 2026'), 'end')
X['absorbed'] = -X['end']['tb'][SHOP]

# ================================================================ client files
tb_ = [('Sundry Debtors', sum(r[3] for r in AR)), ('Sundry Creditors', -sum(r[3] for r in AP)), ('Opening Stock (1 April)', OPS), ('Purchases', PUR), ('Sales', -SAL)] + BS + EXP + [('Capital: Abhijit Kalbhor', -X['capital'])]
assert not sum(D(v) for _, v in tb_), sum(D(v) for _, v in tb_)
X['tally_total'] = sum(D(v) for _, v in tb_ if v > 0)
tal = [['#Kinetik Fabricators: Tally trial balance, 1 April to 30 November 2026'], [], ['#Ledger', 'Debit', 'Credit']] + [[a, v if v > 0 else '', -v if v < 0 else ''] for a, v in tb_] + [['#Total', X['tally_total'], X['tally_total']]]
stk = [['#Tally stock summary, 30 November 2026'], [], ['#Item', 'Quantity', 'Unit', 'Rate', 'Value']]
for k, q in Q.items():
    stk.append([k, 46, 'Kg', 130, D(q) * R[k]] if k == BO else [k, q, I[k]['uom'], R[k], D(q) * R[k]])
stk += [[k, a, 'Nos', b, D(a) * b] for k, (a, b) in FG.items()] + [['#Total', '', '', '', X['tally_stock']]]
bills = [['#Open bills, 30 November 2026'], [], ['#Date', 'Bill', 'Party', 'Amount', 'Credit days', '']] + [[f'{d:%d-%b-%Y}', b, n, a, c, 'they owe'] for d, b, n, a, c in AR] + [[f'{d:%d-%b-%Y}', b, n, a, c, 'we owe'] for d, b, n, a, c in AP]
bm = [['#BOM.xlsx, last change 14 Feb 2024 (Suhas)'], [], ['#Product', 'Material', 'Quantity', 'Unit', 'For how many pieces', 'Remark'],
      [MB, HR, 2.3, 'kg', 1, 'weight on the drawing'], ['', PO, 40, 'gram', 1, ''], [GP, CR, 1, 'sheet', 7, 'sheet 1250 x 2500 x 1.2'], ['', BO, 4, 'pcs', 1, ''], ['', PO, 0.12, 'kg', 1, ''],
      [CT, CR, 3, 'kg', 1, ''], [FR, TB, 6.4, 'kg', 1, '6 m tube = 11 kg'], ['', WI, 0.15, 'kg', 1, ''], [TT, FR, 1, 'pcs', 1, ''], ['', TB, 6.4, 'kg', 1, 'for the frame'], ['', CR, 5.5, 'kg', 1, ''], ['', BO, 16, 'pcs', 1, ''], ['', CA, 4, 'pcs', 1, ''], ['', PO, 0.3, 'kg', 1, '']]
wk = [['#Cost of work per piece (Abhijit, 2026): cutting, bending, welding, coating'], [], ['#Product', 'Rs per piece', 'Scrap back per piece, kg']] + [[k, v['op'], D(v['scrap'][0][1]) / v['qty']] for k, v in BOM.items()]
od = [['#Orders in hand, 30 November 2026'], [], ['#Customer', 'Product', 'Pieces', 'Price', 'Wanted by']] + [[SHA, GP, 150, 452, '1 Dec'], [SHA, MB, 200, 268, '1 Dec'], [MAL, MB, 380, 268, '3 Dec'], [KRA, TT, 25, 2380, '5 Dec'], [KRA, CT, 60, 326, '5 Dec'], [SHA, CT, 100, 326, '9 Dec']]
sheet(os.path.join(OUT, 'Tally 30 November.xlsx'), {'Trial Balance': tal, 'Stock': stk, 'Bills': bills, 'Parties': party_sheet(P)})
sheet(os.path.join(OUT, 'BOM and orders.xlsx'), {'BOM': bm, 'Work cost': wk, 'Orders': od})
for nm_, r in (('tally-trial-balance', tal), ('tally-stock', stk), ('open-bills', bills), ('parties', party_sheet(P)), ('bom', bm), ('work-cost', wk), ('orders', od)):
    write_csv(os.path.join(OUT, f'imp-21-{nm_}.csv'), plain(r))

if __name__ == '__main__':
    print({k: str(v) if isinstance(v, Decimal) else v for k, v in X.items() if k not in ('open', 'week', 'end') and not (isinstance(v, dict) and 'avg' in v)})
    n = {k: X[k] for k in ('stock', 'tally_stock', 'floor', 'scrap', 'profit', 'tally_profit', 'capital', 'tally_total', 'loss', 'absorbed', 'wip_total')}
    n.update({f'{k} total': X[k]['total'] for k in ('s1', 's2', 's3', 's4', 's5', 'p1', 'p2', 'r1')})
    n.update({f'made {k}': v[3] for k, v in X['made'].items()})
    for s in ('open', 'week', 'end'):
        n.update(nums(s, X[s]))
    check_notes(('imp-21-kinetik-coach-notes.md', n), ('imp-21-kinetik-client-pack.md', {}))
