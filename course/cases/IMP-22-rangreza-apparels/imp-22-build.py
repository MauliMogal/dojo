"""Build the client files and the expected numbers for IMP-22 Rangreza Apparels.

Knitwear: 2,016 possible sizes and colours, stitching by a job worker, short returns, GST that depends on the price.
All companies, people, GSTINs and figures are fictional practice data.
Run: python3 imp-22-build.py            (writes files/ and prints the expected numbers)
"""
import os
import random
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'scripts'))
from caselib import *  # noqa: E402,F403

OUT = outdir()
X = {}
rnd = random.Random(2222)
TN, KA, DL = 'Tamil Nadu', 'Karnataka', 'Delhi'
d_ = lambda t: datetime.strptime(t, '%d %b %Y').date()
SIZE = ['S', 'M', 'L', 'XL', 'XXL', '3XL']
COL = {'White': 'WHT', 'Black': 'BLK', 'Navy': 'NVY', 'Indigo': 'IND', 'Maroon': 'MAR', 'Olive': 'OLV', 'Mustard': 'MUS', 'Grey Melange': 'GRM', 'Sky Blue': 'SKY', 'Bottle Green': 'BTG', 'Coral': 'COR', 'Lavender': 'LAV'}
KIND = [('Round Neck Tee', '61091000', 118, 189), ('Polo', '61051010', 196, 329), ('Henley', '61091000', 142, 239), ('Joggers', '61034200', 232, 399), ('Hoodie', '61102000', 388, 699), ('Shorts', '61034200', 124, 219), ('Bomber Jacket', '61012000', 1480, 2650)]
ST = {}
for i in range(28):
    n, h, c, p = KIND[i % 7]
    ST[f'RG-{201 + i}'] = (n, h, D(c + 4 * (i // 7)), D(p + 10 * (i // 7) if n != 'Bomber Jacket' else p), i)
slab = lambda r: 5 if r <= 2500 else 18
Q = {}  # (style, colour, size) -> pieces
for s in ST:
    live = rnd.sample(list(COL), rnd.choice((3, 4, 4, 5)))
    if s == 'RG-201':
        live = ['White', 'Black', 'Navy', 'Indigo']
    if s == 'RG-202':
        live = ['White', 'Navy', 'Maroon']
    for c in live:
        for j, z in enumerate(SIZE):
            q = rnd.randrange(0, 60) * (2 if j in (1, 2) else 1) // (4 if ST[s][0] == 'Bomber Jacket' else 1)
            if z == '3XL' and rnd.random() < .7:
                q = 0
            if q:
                Q[s, c, z] = q
Q['RG-201', 'White', 'M'], Q['RG-201', 'White', 'L'], Q['RG-202', 'Navy', 'L'], Q['RG-202', 'Navy', 'M'] = 140, 160, 120, 110
Q['RG-207', 'Black', 'L'] = 24
sku = lambda s, c, z: f'{s}-{COL[c]}-{z}'
FAB, FMA, LAB = 'Fabric Cotton Indigo 180 GSM', 'Fabric Pique Maroon 220 GSM', 'Label and Tag Set'
ST_C, ST_P = 'Stitching Tee', 'Stitching Polo'
KAD, MEE, URB, YAM = 'Kadalkarika Retail Pvt Ltd', 'Vaigaika Garments', 'Urbavika Brands LLP', 'Yamunavika Traders'
NOY, ETI, PAL, SAR = 'Noyyalika Knits', 'Etiketika Labels', 'Palanivelika Stitching Unit', 'Saradhika Garment Works'
P = {KAD: party('C', TN, 'Chennai', '600017', 'AAKCK3316N'), MEE: party('C', TN, 'Madurai', '625001', 'AFWPM8820J'), URB: party('C', KA, 'Bengaluru', '560025', 'AAGFU5517R'), YAM: party('C', DL, 'New Delhi', '110006', 'BHKPY2294C'),
     NOY: party('S', TN, 'Tiruppur', '641604', 'AAMFN7703E'), ETI: party('S', TN, 'Tiruppur', '641601', 'CDEPE1148K'), PAL: party('S', TN, 'Tiruppur', '641607', 'ALUPP6625D'), SAR: party('S', TN, 'Avinashi', '641654', 'BQRPS3390M')}
I = {FAB: item(FAB, '60062200', 5, 'Kg', group='Fabric'), FMA: item(FMA, '60062200', 5, 'Kg', group='Fabric'), LAB: item(LAB, '58071020', 5, 'Nos', group='Trims'), ST_C: item(ST_C, '998822', 5, 'Nos', False, expense='Job Work Charges'), ST_P: item(ST_P, '998822', 5, 'Nos', False, expense='Job Work Charges')}
LOT1 = [(('RG-201', 'Indigo', z), n) for z, n in zip(SIZE[:5], (200, 300, 340, 240, 120))]
LOT2 = [(('RG-202', 'Maroon', z), n) for z, n in zip(SIZE[1:5], (160, 200, 160, 80))]
for k in list(Q) + [k for k, _ in LOT1 + LOT2] + [('RG-201', 'Coral', z) for z in ('M', 'L')]:
    s = ST[k[0]]
    I[sku(*k)] = item(sku(*k), s[1], slab, 'Nos', price=s[3], group='Garments', slab=(5, 18, 2500), kw=dict(variant_of=k[0], attributes=[dict(attribute='Colour', attribute_value=k[1]), dict(attribute='Size', attribute_value=k[2])]))
    I[sku(*k)]['name'] = f'{s[0]} {k[1]} {k[2]}'
STORE, AT, RJ, FIN = 'Fabric Store', 'At Job Worker', 'Rejected', 'Finished Goods'
BANK, JW = 'Noyyalika Bank CC', 'Job Work Charges'
JW = 'Job Work Charges'
BANK = 'Kongunadika Bank CC'
ACC = {BANK: ('Bank Accounts', 'Bank'), 'Cutting Tables and Machines': ('Fixed Assets', ''), 'Shed Deposit': ('Loans and Advances (Assets)', ''), 'Capital: Ilango Subramaniam': ('Equity', 'Equity'), 'Capital: Revathi Ilango': ('Equity', 'Equity'), 'Term Loan': ('Loans (Liabilities)', ''), JW: ('Direct Expenses', ''),
       'Dyeing and Printing': ('Direct Expenses', ''), 'Cutting and Packing Wages': ('Direct Expenses', ''), 'Cloth Recovered': ('Direct Expenses', ''), 'Salaries': ('Indirect Expenses', ''), 'Shed Rent': ('Indirect Expenses', ''), 'Transport': ('Indirect Expenses', ''), 'Office Expenses': ('Indirect Expenses', '')}
F = Firm('Rangreza Apparels', 'RGA', TN, 'Tiruppur', '641602', '44 Kangeyam Road', I, P, ACC, pan='AAXFR4470H', wh=FIN, whs=[STORE, AT, RJ])
use = {'S': 17, 'M': 18, 'L': 19, 'XL': 20, 'XXL': 22}
F.boms = {sku(*k): dict(qty=100, rm=[(FAB, use[k[2]]), (LAB, 100)]) for k, _ in LOT1}
F.boms.update({sku(*k): dict(qty=100, rm=[(FMA, use[k[2]] + 6), (LAB, 100)]) for k, _ in LOT2})
CUT = day('Mon 30 Nov 2026')

# ---------------------------------------------------------------- opening
AR = [(d_('2 Oct 2026'), 'RA/881', KAD, D(486200), 60), (d_('11 Nov 2026'), 'RA/962', KAD, D(312480), 60), (d_('24 Oct 2026'), 'RA/917', MEE, D(141750), 45), (d_('6 Nov 2026'), 'RA/949', URB, D(268800), 45), (d_('18 Nov 2026'), 'RA/977', YAM, D(194250), 30)]
AP = [(d_('28 Oct 2026'), 'NK/3301', NOY, D(412650), 45), (d_('20 Nov 2026'), 'NK/3388', NOY, D(236250), 45), (d_('13 Nov 2026'), 'EL/772', ETI, D(18900), 30), (d_('25 Nov 2026'), 'PS/118', PAL, D(44100), 15)]
F.open_bills('C', AR)
F.open_bills('S', AP)
MAT = [(FAB, 140, 325), (FMA, 260, 348), (LAB, 6400, D('2.25'))]
X['garments'] = D(sum(q * ST[k[0]][2] for k, q in Q.items()))
X['pieces'], X['skus'] = sum(Q.values()), len(Q)
X['stock'] = F.open_stock(CUT, [(sku(*k), q, ST[k[0]][2], {'wh': FIN}) for k, q in Q.items()] + [(k, q, r, {'wh': STORE}) for k, q, r in MAT])
BS = [(BANK, -734600), ('Cash', 41200), ('Cutting Tables and Machines', 1265000), ('Shed Deposit', 300000), ('Input Tax CGST', 61240), ('Input Tax SGST', 61240), ('Input Tax IGST', 4120), ('Output Tax CGST', -28160), ('Output Tax SGST', -28160), ('Output Tax IGST', -31440), ('Term Loan', -800000), ('Capital: Revathi Ilango', -600000)]
OPS, PUR, SAL = 2140000, 15862000, 21486000
EXP = [(JW, 2284000), ('Dyeing and Printing', 1346000), ('Cutting and Packing Wages', 1218000), ('Salaries', 864000), ('Shed Rent', 384000), ('Transport', 292000), ('Office Expenses', 118400)]
X['cogs'] = OPS + PUR - X['stock']
PL = [('Sales', -SAL), ('Cost of Goods Sold', X['cogs'])] + EXP
X['profit'] = -sum(D(v) for _, v in PL)
X['capital'] = -F.open_rest(CUT, BS + PL, plug='Capital: Ilango Subramaniam')
X['open'] = F.snap(CUT, 'open')

# ---------------------------------------------------------------- week 1
TUE, WED, THU, FRI, SAT = [day(x) for x in ('Tue 1 Dec 2026', 'Wed 2 Dec 2026', 'Thu 3 Dec 2026', 'Fri 4 Dec 2026', 'Sat 5 Dec 2026')]
pr = lambda s: ST[s][3]
X['p1'] = F.buy(TUE, 'NK/3420', NOY, [(FAB, 300, 325, {'wh': STORE})])
F1 = [(sku(*k), n) for k, n in LOT1]
X['sent1'] = jw_send(F, TUE, 'Lot 1', PAL, ST_C, 14, F1, STORE, AT, due=THU)
O1 = [(('RG-201', 'White', 'M'), 120), (('RG-201', 'White', 'L'), 140), (('RG-202', 'Navy', 'M'), 80), (('RG-202', 'Navy', 'L'), 100)]
X['s1'] = F.sell(WED, 'S1 Urbavika', URB, [(sku(*k), n, pr(k[0])) for k, n in O1])
F2 = [(sku(*k), n) for k, n in LOT2]
X['sent2'] = jw_send(F, WED, 'Lot 2', SAR, ST_P, 26, F2, STORE, AT, due=day('Wed 9 Dec 2026'))
GOT = {'S': (196, 2), 'M': (292, 4), 'L': (331, 5), 'XL': (232, 2), 'XXL': (117, 1)}
R1 = [(sku(*k), *GOT[k[2]]) for k, _ in LOT1]
X['back1'] = jw_receive(F, THU, 'Lot 1', R1, 14, JW, AT)
X['good'], X['bad'] = sum(r[1] for r in R1), sum(r[2] for r in R1)
X['miss'] = 1200 - X['good'] - X['bad']
X['missz'] = {k[2]: n - sum(GOT[k[2]]) for k, n in LOT1}
F.receive(THU, KAD, 486200, BANK, [('RA/881', 486200)])
X['jb'] = F.buy(FRI, 'PS/131', PAL, [(ST_C, X['good'], 14)])
rest = [(FAB, sum(D(use[z]) * n / 100 for z, n in X['missz'].items())), (LAB, X['miss'])]
X['cloth'] = F.issue(FRI, rest, 'Cloth Recovered', AT)
X['debit'] = D(X['miss'] * 100)
F.journal(FRI, 'Missing pieces, Palanivelika', [('Creditors', X['debit'], PAL), ('Cloth Recovered', -X['debit'])])
X['s2'] = F.sell(FRI, 'S2 Yamunavika', YAM, [(sku('RG-201', 'Indigo', 'M'), 200, pr('RG-201')), (sku('RG-201', 'Indigo', 'L'), 220, pr('RG-201'))])
JK = sku('RG-207', 'Black', 'L')
X['s3'] = F.sell(SAT, 'S3 Kadalkarika', KAD, [(JK, 10, 2650), (sku('RG-201', 'Indigo', 'XL'), 120, pr('RG-201'))])
X['s4'] = F.sell(SAT, 'S4 Vaigaika', MEE, [(JK, 8, D('2385'))])
F.pay(SAT, NOY, 412650, BANK, [('NK/3301', 412650)])
X['week'] = F.snap(SAT, 'week')

# ---------------------------------------------------------------- hypercare
X['r1'] = F.sell(day('Mon 7 Dec 2026'), 'R1 Urbavika', URB, [(sku('RG-201', 'White', 'L'), 40, pr('RG-201'))], ret='S1 Urbavika')
X['back2'] = jw_receive(F, day('Wed 9 Dec 2026'), 'Lot 2', [(a, n - {0: 2, 1: 0, 2: 2, 3: 0}[i], {0: 2, 1: 0, 2: 2, 3: 0}[i]) for i, (a, n) in enumerate(F2)], 26, JW, AT)
X['jb2'] = F.buy(day('Thu 10 Dec 2026'), 'SG/64', SAR, [(ST_P, 596, 26)])
X['end'] = F.snap(day('Fri 11 Dec 2026'), 'end')
X['bad_pcs'] = sum(q for (i, w, b), l in F.q.items() if w == RJ for q, _ in l)

# ================================================================ client files
WR = {'Navy': ['Navy', 'NAVY BLUE', 'Nevy'], 'Grey Melange': ['Grey Melange', 'Grey Mel', 'GREY'], 'White': ['White', 'WHITE', 'Wht'], 'Bottle Green': ['Bottle Green', 'B.Green', 'Bottle Green']}
mx = [['#Rangreza: stock by style, colour and size. 30 November 2026 (Karthika)'], [], ['#Style', 'Kind', 'Colour', *['2XL' if z == 'XXL' else z for z in SIZE], 'Total', 'Cost', 'Price']]
typed = 0
for i, (s, v) in enumerate(ST.items()):
    for j, c in enumerate(COL):
        row = [Q.get((s, c, z), '') for z in SIZE]
        t = sum(q or 0 for q in row)
        if s == 'RG-214' and t:
            row = [f'{q} pcs' if q and k == 1 else q for k, q in enumerate(row)]
        mx.append([s if j == 0 else '', v[0] if j == 0 else '', WR.get(c, [c] * 3)[i % 3], *row, t or '', v[2], v[3]])
        typed += t
skip = sum(q for (s, c, z), q in Q.items() if s == 'RG-214' and z == 'M')
X['sheet_total'] = typed - skip
mx.append(['#', '', '', '', '', '', '', '', 'Total', X['sheet_total'], '', ''])
mt = [['#Fabric and trims'], [], ['#Item', 'Quantity', 'Unit', 'Rate']] + [[k, q, I[k]['uom'], r] for k, q, r in MAT] + [[], ['#Fabric for 100 pieces, kg', *SIZE[:5]], ['Round neck tee', *use.values()], ['Polo', '', *[use[z] + 6 for z in SIZE[1:5]]], ['Labels', 'one set for each piece'], [], ['#Stitching rate for a piece'], ['Tee', 14], ['Polo', 26]]
tb_ = [('Sundry Debtors', sum(r[3] for r in AR)), ('Sundry Creditors', -sum(r[3] for r in AP)), ('Opening Stock (1 April)', OPS), ('Purchases', PUR), ('Sales', -SAL)] + BS + EXP + [('Capital: Ilango Subramaniam', -X['capital'])]
assert not sum(D(v) for _, v in tb_)
X['tally_total'] = sum(D(v) for _, v in tb_ if v > 0)
tal = [['#Rangreza Apparels: Tally trial balance, 1 April to 30 November 2026'], [], ['#Ledger', 'Debit', 'Credit']] + [[a, v if v > 0 else '', -v if v < 0 else ''] for a, v in tb_] + [['#Total', X['tally_total'], X['tally_total']]]
bl = [['#Open bills'], [], ['#Date', 'Bill', 'Party', 'Amount', 'Credit days', '']] + [[f'{d:%d-%b-%Y}', b, n, a, c, 'they owe'] for d, b, n, a, c in AR] + [[f'{d:%d-%b-%Y}', b, n, a, c, 'we owe'] for d, b, n, a, c in AP]
sheet(os.path.join(OUT, 'Size colour stock.xlsx'), {'Garments': mx, 'Fabric and rates': mt})
sheet(os.path.join(OUT, 'Tally 30 November.xlsx'), {'Trial Balance': tal, 'Bills': bl, 'Parties': party_sheet(P)})
for nm_, r in (('size-colour-stock', mx), ('fabric-and-rates', mt), ('tally-trial-balance', tal), ('open-bills', bl), ('parties', party_sheet(P))):
    write_csv(os.path.join(OUT, f'imp-22-{nm_}.csv'), plain(r))

if __name__ == '__main__':
    print({k: str(v) if isinstance(v, Decimal) else v for k, v in X.items() if k not in ('open', 'week', 'end', 'back2') and not (isinstance(v, dict) and 'avg' in v)})
    n = {k: X[k] for k in ('stock', 'garments', 'profit', 'capital', 'tally_total', 'cloth', 'debit')}
    n.update({f'{k} total': X[k]['total'] for k in ('s1', 's2', 's3', 's4', 'p1', 'jb', 'jb2', 'r1')})
    for s in ('open', 'week', 'end'):
        n.update(nums(s, X[s]))
    check_notes(('imp-22-rangreza-coach-notes.md', n), ('imp-22-rangreza-client-pack.md', {}))
