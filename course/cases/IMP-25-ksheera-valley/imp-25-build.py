"""Build the client files and the expected numbers for IMP-25 Ksheera Valley Milk Producers.

A village dairy: milk paid by fat and SNF, products that live two days, cream as a second product, vans that bring back unsold pouches.
All companies, people, GSTINs and figures are fictional practice data.
Run: python3 imp-25-build.py            (writes files/ and prints the expected numbers)
"""
import os
import random
import sys
from datetime import timedelta

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'scripts'))
from caselib import *  # noqa: E402,F403

OUT = outdir()
X = {}
rnd = random.Random(2525)
GJ = 'Gujarat'
d_ = lambda t: datetime.strptime(t, '%d %b %Y').date()
C1, C2, C3 = 'Milk Centre Valasan', 'Milk Centre Sarsa', 'Milk Centre Vadod'
CEN = [C1, C2, C3]
RT = ['Route 1 Anand City', 'Route 2 Vidyanagar', 'Route 3 Karamsad']
HOT, SWE = 'Hotel Charotarika', 'Mithaivala Sweets'
FILM, JAR = 'Petlika Packfilms', 'Umretika Containers'
P = {**{c: party('S', GJ, 'Anand', '388001') for c in CEN}, FILM: party('S', GJ, 'Petlad', '388450', 'AAIFP4472N'), JAR: party('S', GJ, 'Umreth', '388220', 'BNSPU6638Q'), **{r: party('C', GJ, 'Anand', '388001', typ='Individual', group='Routes') for r in RT},
     HOT: party('C', GJ, 'Anand', '388001', 'AAHFC2219K', group='Hotels and shops'), SWE: party('C', GJ, 'Nadiad', '387001', 'ABNPM9964T', group='Hotels and shops')}
RAW, POU, CUR, GHE, CRE = 'Raw Milk', 'Toned Milk Pouch 500 ml', 'Curd Cup 400 g', 'Ghee Jar 1 L', 'Cream'
FI, CU, JA = 'Milk Film', 'Curd Cup empty', 'Ghee Jar empty'
nil = {'is_nil_exempt': 1}
I = {RAW: item(RAW, '04012000', 0, 'Litre', group='Raw Material', kw=dict(nil)), POU: item(POU, '04012000', 0, 'Nos', price=27, group='Finished Goods', batch=1, batches={}, kw=dict(nil)), CUR: item(CUR, '04039010', 5, 'Nos', price=38, group='Finished Goods', batch=1, batches={}), GHE: item(GHE, '04059020', 5, 'Nos', price=640, group='Finished Goods', batch=1, batches={}),
     CRE: item(CRE, '04015000', 0, 'Kg', group='Raw Material', kw=dict(nil)), FI: item(FI, '39202090', 18, 'Kg', group='Packing'), CU: item(CU, '39239090', 18, 'Nos', group='Packing'), JA: item(JA, '39239090', 18, 'Nos', group='Packing')}
SILO, WIP, COLD, STO, SPO = 'Milk Silo', 'Work In Progress', 'Cold Room', 'Packing Store', 'Spoiled'
SHOP, BANK = 'Plant Cost Taken In', 'Charotarika Sahakari Bank'
ACC = {BANK: ('Bank Accounts', 'Bank'), 'Plant and Chillers': ('Fixed Assets', ''), 'Deposits': ('Loans and Advances (Assets)', ''), 'Crates with Agents': ('Loans and Advances (Assets)', ''), 'Member Share Capital': ('Equity', 'Equity'), 'Reserves': ('Equity', 'Equity'), 'NDDB Loan': ('Loans (Liabilities)', ''), SHOP: ('Direct Expenses', ''),
       'Power and Fuel': ('Direct Expenses', ''), 'Plant Wages': ('Direct Expenses', ''), 'Van Hire': ('Direct Expenses', ''), 'Milk Spoiled': ('Direct Expenses', ''), 'Salaries': ('Indirect Expenses', ''), 'Office Expenses': ('Indirect Expenses', ''), 'Route Shortage': ('Indirect Expenses', '')}
ACC['Dairy Board Loan'] = ACC.pop('NDDB Loan')
F = Firm('Ksheera Valley Milk Producer Company Limited', 'KVM', GJ, 'Anand', '388001', 'Plot 14, Vithal Udyognagar', I, P, ACC, pan='AAGCK7731D', wh=COLD, whs=[SILO, STO, SPO])
# for `qty` pieces: material, plant cost per piece, second product
F.boms = BOM = {POU: dict(qty=1000, rm=[(RAW, 512), (FI, D('3.2'))], op=D('0.9'), scrap=[(CRE, 11, 230)], stype='By-Product'), CUR: dict(qty=100, rm=[(RAW, 42), (CU, 102)], op=D('3.5')), GHE: dict(qty=10, rm=[(CRE, D('22')), (JA, 10)], op=14)}
CUT = day('Mon 30 Nov 2026')
DAYS = [day(x) for x in ('Tue 1 Dec 2026', 'Wed 2 Dec 2026', 'Thu 3 Dec 2026', 'Fri 4 Dec 2026', 'Sat 5 Dec 2026')]
TUE, WED, THU, FRI, SAT = DAYS
bt = lambda k, d: {POU: 'TM', CUR: 'CD', GHE: 'GH'}[k] + f'{d:%d%m}'
LIFE = {POU: 2, CUR: 8, GHE: 270}
for d in [CUT] + DAYS + [day('Mon 7 Dec 2026')]:
    for k in (POU, CUR, GHE):
        I[k]['batches'][bt(k, d)] = (d + timedelta(LIFE[k]), d)

# ---------------------------------------------------------------- opening
AP = [(d_('30 Nov 2026'), 'Milk 21 to 30 Nov V', C1, D(286420), 5), (d_('30 Nov 2026'), 'Milk 21 to 30 Nov S', C2, D(241380), 5), (d_('30 Nov 2026'), 'Milk 21 to 30 Nov D', C3, D(198760), 5), (d_('12 Nov 2026'), 'PF/644', FILM, D(82600), 30)]
AR = [(d_('30 Nov 2026'), 'R1 30 Nov', RT[0], D(38420), 1), (d_('30 Nov 2026'), 'R2 30 Nov', RT[1], D(29160), 1), (d_('30 Nov 2026'), 'R3 30 Nov', RT[2], D(21870), 1), (d_('15 Nov 2026'), 'KV/B/88', HOT, D(46200), 30), (d_('31 Oct 2026'), 'KV/B/71', SWE, D(134400), 30)]
F.open_bills('S', AP)
F.open_bills('C', AR)
X['stock'] = F.open_stock(CUT, [(POU, 620, D('23.5'), {'wh': COLD, 'batch': bt(POU, CUT)}), (CUR, 340, D('24.4'), {'wh': COLD, 'batch': bt(CUR, CUT)}), (GHE, 96, 520, {'wh': COLD, 'batch': bt(GHE, CUT)}), (CRE, 148, 230, {'wh': COLD}), (FI, 210, 195, {'wh': STO}), (CU, 5200, D('2.4'), {'wh': STO}), (JA, 640, 14, {'wh': STO})])
BS = [(BANK, 1284600), ('Cash', 18640), ('Plant and Chillers', 9860000), ('Deposits', 420000), ('Crates with Agents', 86400), ('Input Tax CGST', 24180), ('Input Tax SGST', 24180), ('Output Tax CGST', -9360), ('Output Tax SGST', -9360), ('Dairy Board Loan', -5400000), ('Member Share Capital', -4200000)]
PL = [('Sales', -26840000), ('Cost of Goods Sold', 21960000), ('Power and Fuel', 1286000), ('Plant Wages', 968000), ('Van Hire', 742000), ('Milk Spoiled', 96400), ('Salaries', 1184000), ('Office Expenses', 214000)]
X['profit'] = -sum(D(v) for _, v in PL)
X['reserve'] = F.open_rest(CUT, BS + PL, plug='Reserves')
X['open'] = F.snap(CUT, 'open')

# ---------------------------------------------------------------- the milk sheet: litres, fat, SNF. Price: 7.00 x fat + 1.50 x SNF
rate = lambda f, s: (D(f) * 7 + D(s) * D('1.5')).quantize(D('0.01'))
MILK = {}
for i, d in enumerate(DAYS):
    for j, c in enumerate(CEN):
        MILK[d, c] = (rnd.randrange(52, 74) * 10, D(rnd.randrange(42, 52)) / 10, D(rnd.randrange(84, 90)) / 10)
def oldest(item, q):  # the older batch leaves first
    L = []
    for b in sorted((b for b in I[item]['batches'] if F.qty(item, COLD, b)), key=lambda b: (I[item]['batches'][b], b)):
        a = min(int(F.qty(item, COLD, b)), q)
        if a: L.append((b, a)); q -= a
    assert not q, (item, q)
    return L
MILK[THU, C3] = (640, D('3.4'), D('7.2'))  # thin milk: somebody added water
X['milk'] = {}
PROD = {}
SALE = {}
for d in DAYS:
    tot = 0
    for c in CEN:
        q, f, s = MILK[d, c]
        F.custom('milk', d, [('Stock In Hand', q * rate(f, s)), ('Creditors', -q * rate(f, s), c)], sup=c, item=RAW, qty=q, rate=rate(f, s), wh=SILO, bill=f'{c[12:15]}/{d:%d%m}')
        F._add(RAW, SILO, q, rate(f, s))
        tot += q
    X['milk'][d] = (tot, sum(MILK[d, c][0] * rate(*MILK[d, c][1:]) for c in CEN))
    cups = 300 if d in (TUE, THU, SAT) else 200
    use_c = cups * 42 // 100
    pou = (tot + int(F.qty(RAW, SILO)) - tot - use_c) * 1000 // 512 // 50 * 50
    film = D(pou) * D('3.2') / 1000
    milk = D(pou) * 512 / 1000
    start_wo(F, d, f'Milk {d:%d%m}', POU, pou, [(RAW, milk)], SILO)
    F.move(d, [(FI, film)], STO, WIP)
    bad = {WED: 40}.get(d, 0)
    r = finish_wo(F, d, f'Milk {d:%d%m}', POU, pou - bad, [(RAW, milk), (FI, film)], [(SHOP, D('0.9') * pou)], [(CRE, D(pou) * 11 / 1000, 230)], loss=bad, wh=COLD, batch=bt(POU, d), scrapwh=COLD)
    start_wo(F, d, f'Curd {d:%d%m}', CUR, cups, [(RAW, use_c)], SILO)
    F.move(d, [(CU, cups * 102 // 100)], STO, WIP)
    r2 = finish_wo(F, d, f'Curd {d:%d%m}', CUR, cups, [(RAW, use_c), (CU, cups * 102 // 100)], [(SHOP, D('3.5') * cups)], wh=COLD, batch=bt(CUR, d))
    PROD[d] = (milk, pou - bad, r['rate'], cups, r2['rate'], D(pou) * 11 / 1000)
    # vans leave in the evening with the older batch first
    prev = CUT if d == TUE else DAYS[DAYS.index(d) - 1]
    left = F.qty(POU, COLD, bt(POU, prev))
    give = [int(pou * p / 100) // 10 * 10 for p in (44, 31, 21)]
    SALE[d] = {}
    for i, rt in enumerate(RT):
        L, q = [], give[i]
        if left:
            a = min(left, D(q))
            L.append((POU, a, 27, {'batch': bt(POU, prev)}))
            left -= a
            q -= int(a)
        if q:
            L.append((POU, q, 27, {'batch': bt(POU, d)}))
        c_ = (90, 60, 40)[i]
        L += [(CUR, a, 38, {'batch': b}) for b, a in oldest(CUR, c_)]
        doc = F.sell(d, f'R{i + 1} {d:%d%m}', rt, L)
        SALE[d][rt] = (give[i], c_, doc['total'])
        for x in L:
            if x[0] == CUR and x[3]['batch'] == bt(CUR, WED):
                X.setdefault('cd', []).append((d, rt, x[1]))
    if d == WED:
        F.sell(WED, 'KV/B/93', HOT, [(CUR, a, 36, {'batch': b}) for b, a in oldest(CUR, 60)] + [(GHE, 12, 610, {'batch': bt(GHE, CUT)})])
    # money of yesterday
    for i, rt in enumerate(RT):
        amt = AR[i][3] if d == TUE else SALE[prev][rt][2]
        sh = {(WED, 1): 81, (FRI, 1): 108}.get((d, i), 0)
        F.receive(d, rt, amt - sh, 'Cash', [(AR[i][1] if d == TUE else f'R{i + 1} {prev:%d%m}', amt)], ded=[('Route Shortage', sh)] if sh else ())
    F.journal(d, 'Cash to bank', [(BANK, 60000), ('Cash', -60000)])
X['prod'], X['sale'] = PROD, SALE
F.sell(THU, 'KV/B/94', SWE, [(CRE, 90, 262, {'wh': COLD})])
F.receive(THU, SWE, 134400, BANK, [('KV/B/71', 134400)])
for b, _, c, a, _ in [(r[0], 0, r[2], r[3], 0) for r in AP[:3]]:
    F.pay(SAT, c, a, BANK, [([r[1] for r in AP if r[2] == c][0], a)])
F.buy(FRI, 'PF/661', FILM, [(FI, 150, 198, {'wh': STO})])
F.move(FRI, [(JA, 60)], STO, WIP)
F.move(FRI, [(CRE, 132)], COLD, WIP)
F.custom('ghee wo', FRI, name='Ghee 0412', fg=GHE, qty=60)
X['ghee'] = finish_wo(F, SAT, 'Ghee 0412', GHE, 60, [(CRE, 132), (JA, 60)], [(SHOP, 14 * 60)], wh=COLD, batch=bt(GHE, SAT))
X['week'] = F.snap(SAT, 'week')

# ---------------------------------------------------------------- hypercare
MON = day('Mon 7 Dec 2026')
old = [(POU, F.qty(POU, COLD, b), b) for b in list(I[POU]['batches']) if F.qty(POU, COLD, b)]
X['old'] = old
F.move(MON, old, COLD, SPO)
X['spoiled'] = F.issue(MON, old, 'Milk Spoiled', SPO)
for i, rt in enumerate(RT):
    F.receive(MON, rt, SALE[SAT][rt][2], 'Cash', [(f'R{i + 1} {SAT:%d%m}', SALE[SAT][rt][2])])
F.receive(day('Wed 9 Dec 2026'), HOT, 46200, BANK, [('KV/B/88', 46200)])
X['cut'] = (D(640) * rate(D('3.4'), D('7.2')), D(640) * rate(D('4.6'), D('8.6')))
X['end'] = F.snap(day('Fri 11 Dec 2026'), 'end')
X['ten'] = {c: sum(MILK[d, c][0] * rate(*MILK[d, c][1:]) for d in DAYS) for c in CEN}

# ================================================================ client files
ms = [['#Milk collection, 1 to 5 December 2026. Price per litre = 7.00 x fat + 1.50 x SNF'], [], ['#Date', 'Centre', 'Litres', 'Fat %', 'SNF %', 'Price', 'Amount']]
tot = D(0)
for d in DAYS:
    for c in CEN:
        q, f, s = MILK[d, c]
        ff, r = f, rate(f, s)
        if (d, c) == (WED, C2):
            ff, r = f * 10, rate(f * 10, s)
        ms.append([f'{d:%d-%b-%Y}', c.replace('Milk Centre ', ''), q, ff, s, r, q * r])
        tot += q * r
X['sheet_milk'] = tot
X['true_milk'] = sum(v[1] for v in X['milk'].values())
ms.append(['#Total', '', '', '', '', '', tot])
pl_ = [['#Plant sheet, 1 to 5 December 2026 (Kanubhai)'], [], ['#Date', 'Milk for pouches, L', 'Good pouches', 'Leaking', 'Cream, kg', 'Curd cups']] + [[f'{d:%d-%b-%Y}', v[0], v[1], {WED: 40}.get(d, ''), v[5], v[3]] for d, v in PROD.items()]
vn = [['#Van sheet, 1 to 5 December 2026 (Imtiyaz). Pouch 27, curd 38 + GST'], [], ['#Date', 'Route', 'Pouches', 'Curd cups']] + [[f'{d:%d-%b-%Y}', rt, v[0], v[1]] for d in DAYS for rt, v in SALE[d].items()]
rc = [['#Recipes (Dr Solanki)'], [], ['#Product', 'Needs', 'Gives also', 'Plant cost']] + [['1,000 pouches', '512 L milk, 3.2 kg film', '11 kg cream (230 a kg)', '0.90 a pouch'], ['100 curd cups', '42 L milk, 102 empty cups', '', '3.50 a cup'], ['10 ghee jars', '22 kg cream, 10 jars', '', '14 a jar'], [], ['Good for: pouch 2 days, curd 8 days, ghee 9 months']]
stk = [['#Stock on 30 November 2026, night'], [], ['#Item', 'Batch', 'Quantity', 'Unit', 'Rate', 'Value']]
for o in F.ops:
    if o['op'] == 'open_stock':
        stk += [[l[0], l[3].get('batch', ''), l[1], I[l[0]]['uom'], l[2], D(l[1]) * D(l[2])] for l in o['lines']]
stk.append(['#Total', '', '', '', '', X['stock']])
bal = [['#Balances on 30 Nov 2026 (Hetvi)'], [], ['#Account', 'Amount', 'Side']] + [[a, abs(D(v)), 'Dr' if v > 0 else 'Cr'] for a, v in BS + [('Reserves', X['reserve'])] + PL] + [[f'We owe: {n}, {b}', a, 'Cr'] for _, b, n, a, _ in AP] + [[f'Owes us: {n}, {b} of {d:%d %b %Y}', a, 'Dr'] for d, b, n, a, _ in AR] + [['Stock', X['stock'], 'Dr']]
sheet(os.path.join(OUT, 'Opening 30 November.xlsx'), {'Balances': bal, 'Stock': stk, 'Recipes': rc, 'Parties': party_sheet(P, skip=RT)})
sheet(os.path.join(OUT, 'Daily sheets 1 to 5 Dec.xlsx'), {'Milk': ms, 'Plant': pl_, 'Vans': vn})
for nm_, r in (('balances', bal), ('stock', stk), ('recipes', rc), ('parties', party_sheet(P, skip=RT)), ('milk-sheet', ms), ('plant-sheet', pl_), ('van-sheet', vn)):
    write_csv(os.path.join(OUT, f'imp-25-{nm_}.csv'), plain(r))

if __name__ == '__main__':
    print({k: str(v) if isinstance(v, Decimal) else v for k, v in X.items() if k not in ('open', 'week', 'end')})
    n = {k: X[k] for k in ('stock', 'profit', 'sheet_milk', 'true_milk', 'spoiled')}
    n.update({f'milk {d}': v[1] for d, v in X['milk'].items()})
    for s in ('open', 'week', 'end'):
        n.update(nums(s, X[s]) if s != 'week' else {f'week {a}': abs(v) for a, v in X[s]['tb'].items()})
    check_notes(('imp-25-ksheera-coach-notes.md', n), ('imp-25-ksheera-client-pack.md', {}))
