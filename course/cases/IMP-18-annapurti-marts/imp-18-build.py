"""Build the client files and the expected numbers for IMP-18 Annapurti Mini Marts.

Four shops and one godown: barcodes, daily closing, cash that is short, stock that moves every morning.
All companies, people, barcodes and figures are fictional practice data. Barcodes start with 2: that range is for use inside a shop.
Run: python3 imp-18-build.py            (writes files/ and prints the expected numbers)
"""
import os
import random
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'scripts'))
from caselib import *  # noqa: E402,F403

OUT = outdir()
X = {}
rnd = random.Random(1818)
MH = 'Maharashtra'


def ean(n):
    """A 13 digit shop barcode with its check digit."""
    s = f'20{n:010d}'
    return s + str(-sum(int(c) * (3 if i % 2 else 1) for i, c in enumerate(s)) % 10)


# item: (HSN, GST, unit, cost, shelf price with GST, carton of, tax rate in Busy)
IT = {
    'Atta Annavarsha 5 kg': ('11010000', 5, 'Nos', 182, 235, 6, 5), 'Basmati Rice 5 kg': ('10063020', 5, 'Nos', 395, 510, 4, 5), 'Toor Dal 1 kg': ('071360', 5, 'Nos', 128, 165, 20, 5), 'Sugar loose': ('17019990', 5, 'Kg', 39, 46, 50, 5),
    'Groundnut Oil 1 L': ('15089091', 5, 'Nos', 158, 199, 12, 5), 'Ghee 500 ml': ('04059020', 5, 'Nos', 268, 340, 12, 12), 'Tea Sahyadrika 250 g': ('09024020', 5, 'Nos', 98, 135, 40, 5), 'Biscuits Khuskhushit 200 g': ('19053100', 5, 'Nos', 21, 30, 48, 18),
    'Noodles Zatpatika 4 pack': ('19023010', 5, 'Nos', 38, 52, 24, 12), 'Chivda Kolhapurika 400 g': ('21069099', 5, 'Nos', 72, 99, 24, 12), 'Cola Fusfusika 750 ml': ('22021010', 40, 'Nos', 22, 40, 24, 28), 'Detergent Shubhrika 1 kg': ('34025000', 18, 'Nos', 78, 125, 12, 18),
    'Bath Soap Mogrika 4 pack': ('34011190', 5, 'Nos', 92, 128, 18, 18), 'Toothpaste Dantika 150 g': ('33061020', 5, 'Nos', 64, 95, 36, 18), 'Milk 1 L': ('04012000', 0, 'Nos', 58, 66, 12, 0), 'Salt 1 kg': ('25010020', 0, 'Nos', 17, 24, 25, 0),
}
K = list(IT)
BAR = {k: ean(4100 + 17 * i) for i, k in enumerate(K)}
RAJ, SHA, TAR, KAS, SHI = 'Rajarampuri', 'Shahupuri', 'Tarabai Park', 'Kasba Bawada', 'Shiroli Godown'
SH = [RAJ, SHA, TAR, KAS]
I = {k: item(k, v[0], v[1], v[2], price=v[4], group='Grocery', kw={'barcodes': [dict(barcode=BAR[k])]}) for k, v in IT.items()}
KRU, SAH, MAN = 'Krushnavati Distributors', 'Sahyagirika Foods Pvt Ltd', 'Mansinghika Agencies'
WALK, HOS, OFFI = 'Walk-in customers', 'Vidyadevi Girls Hostel', 'Panchgangika Engineers Pvt Ltd'
P = {WALK: party('C', MH, 'Kolhapur', '416008', typ='Individual', group='Walk-in'), HOS: party('C', MH, 'Kolhapur', '416003', group='Account customers'), OFFI: party('C', MH, 'Kolhapur', '416122', 'AAJCP5516N', group='Account customers'),
     KRU: party('S', MH, 'Kolhapur', '416002', 'AAMFK2208J'), SAH: party('S', MH, 'Sangli', '416416', 'AAWCS6071B'), MAN: party('S', 'Karnataka', 'Belagavi', '590001', 'AFQPM7743L')}
BANK = 'Panhalika Sahakari Bank'
CASH = {s: f'Cash {s}' for s in SH}
UPI = 'UPI on the way'
ACC = {BANK: ('Bank Accounts', 'Bank'), UPI: ('Bank Accounts', 'Bank'), **{CASH[s]: ('Cash In Hand', 'Cash') for s in SH}, 'Shop Fittings and Tills': ('Fixed Assets', ''), 'Shop Deposits': ('Loans and Advances (Assets)', ''), 'Capital: Jaysingh Bhosale': ('Equity', 'Equity'), 'Term Loan': ('Loans (Liabilities)', ''),
       'Cash Shortage': ('Indirect Expenses', ''), 'Stock Loss': ('Indirect Expenses', ''), 'Salaries': ('Indirect Expenses', ''), 'Shop Rent': ('Indirect Expenses', ''), 'Electricity': ('Indirect Expenses', ''), 'Shop Expenses': ('Indirect Expenses', ''), 'UPI and Card Charges': ('Indirect Expenses', '')}
F = Firm('Annapurti Mini Marts', 'AMM', MH, 'Kolhapur', '416008', '214 Rajarampuri 5th Lane', I, P, ACC, pan='AATPB6604G', wh=SHI, whs=SH)
CUT = day('Mon 30 Nov 2026')

# ---------------------------------------------------------------- opening
QTY = {}
for k, v in IT.items():
    big = 3 if v[3] < 60 else 1
    QTY[k] = {SHI: v[5] * rnd.randrange(6, 15) * big, **{s: rnd.randrange(18, 60) * big for s in SH}}
QTY['Cola Fusfusika 750 ml'][SHA] = 96
AP = [(date(2026, 11, 12), 'KD/5521', KRU, D(184300), 21), (date(2026, 11, 19), 'KD/5604', KRU, D(96450), 21), (date(2026, 11, 16), 'SF/2207', SAH, D(141750), 30), (date(2026, 11, 3), 'MA/318', MAN, D(63840), 30)]
AR = [(date(2026, 11, 30), 'Hostel November', HOS, D(38620), 10), (date(2026, 11, 21), 'AM/B/104', OFFI, D(12480), 15)]
F.open_bills('S', AP)
F.open_bills('C', AR)
X['stock'] = F.open_stock(CUT, [(k, q, IT[k][3], {'wh': w}) for w in [SHI] + SH for k in K for q in [QTY[k][w]]])
X['stock_by'] = {w: F.value(w) for w in [SHI] + SH}
FLOAT = 3000
BS = [(BANK, 486230), (UPI, 41870), *[(CASH[s], FLOAT) for s in SH], ('Shop Fittings and Tills', 1240000), ('Shop Deposits', 600000), ('Input Tax CGST', 31260), ('Input Tax SGST', 31260), ('Input Tax IGST', 4480), ('Output Tax CGST', -38940), ('Output Tax SGST', -38940), ('Term Loan', -900000)]
SALES, COGS = 21640000, 17742000
PL = [('Sales', -SALES), ('Cost of Goods Sold', COGS), ('Salaries', 1488000), ('Shop Rent', 912000), ('Electricity', 318400), ('Shop Expenses', 146900), ('UPI and Card Charges', 21300), ('Cash Shortage', 38450), ('Stock Loss', 64200)]
X['profit'] = -sum(D(v) for _, v in PL)
X['capital'] = -F.open_rest(CUT, BS + PL, plug='Capital: Jaysingh Bhosale')
X['open'] = F.snap(CUT, 'open')

# ---------------------------------------------------------------- week 1: transfers in the morning, closing at night
DAYS = [day(x) for x in ('Tue 1 Dec 2026', 'Wed 2 Dec 2026', 'Thu 3 Dec 2026', 'Fri 4 Dec 2026', 'Sat 5 Dec 2026')]
TUE, WED, THU, FRI, SAT = DAYS
CASHIER = {RAJ: {TUE: 'Shubhangi', WED: 'Nitin', THU: 'Shubhangi', FRI: 'Nitin', SAT: 'Shubhangi'}, SHA: dict.fromkeys(DAYS, 'Imran'), TAR: {TUE: 'Pooja', WED: 'Pooja', THU: 'Akshay', FRI: 'Pooja', SAT: 'Akshay'}, KAS: dict.fromkeys(DAYS, 'Vaishali')}
SHORT = {(RAJ, WED): 480, (RAJ, FRI): 520, (SHA, TUE): 10, (SHA, SAT): -20, (TAR, THU): 5, (TAR, FRI): -10, (KAS, WED): 20}
MOVES = {TUE: [(RAJ, [('Atta Annavarsha 5 kg', 24), ('Milk 1 L', 48), ('Sugar loose', 100)]), (KAS, [('Milk 1 L', 48), ('Groundnut Oil 1 L', 24)])], THU: [(SHA, [('Milk 1 L', 36), ('Toor Dal 1 kg', 40)]), (TAR, [('Milk 1 L', 36), ('Ghee 500 ml', 12), ('Atta Annavarsha 5 kg', 18)])], SAT: [(RAJ, [('Milk 1 L', 36), ('Biscuits Khuskhushit 200 g', 96)])]}
Z, X['short'] = {}, {}
cashbal = {s: D(FLOAT) for s in SH}
upi_prev = D(41870)
for d in DAYS:
    if d == WED:
        F.buy(d, 'KD/5688', KRU, [('Milk 1 L', 240, 58), ('Sugar loose', 500, '39.60'), ('Groundnut Oil 1 L', 60, 161)])
    if d == FRI:
        F.buy(d, 'MA/341', MAN, [('Cola Fusfusika 750 ml', 240, 21), ('Chivda Kolhapurika 400 g', 48, 72)])
    for s, L in MOVES.get(d, []):
        F.move(d, L, SHI, s)
    today = D(0)
    for s in SH:
        ks = ['Milk 1 L'] + rnd.sample([k for k in K if k != 'Milk 1 L'], 5)
        L = []
        for k in ks:
            q = min(int(F.qty(k, s)) - 2, rnd.randrange(3, 15) * (2 if IT[k][3] < 60 else 1))
            if q > 0:
                L.append((k, D(q) + (D('0.5') if k == 'Sugar loose' and q % 2 else 0), D(IT[k][4]), {'wh': s}))
        tot = sum(q * p for _, q, p, _ in L)
        upi = D(int(tot * rnd.randrange(42, 66) / 100))
        r = F.sell(d, f'POS {s} {d.day}', WALK, L, incl=True, pay=[(CASH[s], tot - upi), (UPI, upi)])
        sh = D(SHORT.get((s, d), 0))
        Z[s, d] = dict(lines=L, total=tot, cash=tot - upi, upi=upi, counted=tot - upi + FLOAT - sh, short=sh, who=CASHIER[s][d])
        if sh:
            F.journal(d, f'Count {s}', [('Cash Shortage', sh), (CASH[s], -sh)])
        dep = tot - upi - sh
        F.journal(d, f'Cash to bank {s}', [(BANK, dep), (CASH[s], -dep)])
        today += upi
    F.journal(d, 'UPI of yesterday', [(BANK, upi_prev), (UPI, -upi_prev)])
    upi_prev = today
F.receive(THU, HOS, 38620, BANK, [('Hostel November', 38620)])
X['b2b'] = F.sell(FRI, 'AM/B/111', OFFI, [('Tea Sahyadrika 250 g', 20, D(135), {'wh': SHA}), ('Biscuits Khuskhushit 200 g', 30, D(30), {'wh': SHA})], incl=True)
F.pay(SAT, KRU, 184300, BANK, [('KD/5521', 184300)])
X['week'] = F.snap(SAT, 'week')
X['shop'] = {s: (sum(Z[s, d]['total'] for d in DAYS), sum(Z[s, d]['cash'] for d in DAYS), sum(Z[s, d]['upi'] for d in DAYS), sum(Z[s, d]['short'] for d in DAYS)) for s in SH}
X['shop_total'] = sum(v[0] for v in X['shop'].values())
X['short_total'] = sum(v[3] for v in X['shop'].values())
X['who'] = {}
for (s, d), z in Z.items():
    X['who'].setdefault((s, z['who']), D(0))
    X['who'][s, z['who']] += z['short']

# ---------------------------------------------------------------- hypercare
SHELF = {'Cola Fusfusika 750 ml': -14, 'Ghee 500 ml': -3}
X['count'] = {k: (F.qty(k, SHA), F.qty(k, SHA) + v) for k, v in SHELF.items()}
X['loss'] = F.issue(day('Tue 8 Dec 2026'), [(k, -v) for k, v in SHELF.items()], 'Stock Loss', SHA)
F.journal(day('Mon 7 Dec 2026'), 'Loader paid from the till', [('Shop Expenses', 1000), ('Cash Shortage', -1000)])
F.journal(day('Mon 7 Dec 2026'), 'UPI of Saturday', [(BANK, upi_prev), (UPI, -upi_prev)])
F.buy(day('Wed 9 Dec 2026'), 'SF/2290', SAH, [('Atta Annavarsha 5 kg', 120, 184), ('Basmati Rice 5 kg', 60, 398)])
F.journal(day('Thu 10 Dec 2026'), 'Shop rent December', [('Shop Rent', 114000), (BANK, -114000)])
X['end'] = F.snap(day('Fri 11 Dec 2026'), 'end')

# ================================================================ client files
hdr = ['#Item', 'Barcode', 'HSN', 'GST %', 'Unit', 'Carton of', 'Cost', 'Shelf price (with GST)', *[f'Qty {w}' for w in [SHI] + SH]]
SAME = ('Biscuits Khuskhushit 200 g', 'Noodles Zatpatika 4 pack')
rows = [['#Annapurti Mini Marts, item list from Busy, 30 Nov 2026'], [], hdr]
for k, v in IT.items():
    b = BAR[SAME[0]] if k == SAME[1] else '' if k in ('Sugar loose', 'Salt 1 kg') else BAR[k]
    q = dict(QTY[k])
    rows.append([k, b, v[0] if k != 'Detergent Shubhrika 1 kg' else '3402', v[6], v[2] if k != 'Sugar loose' else 'Bag', v[5], v[3] if k != 'Sugar loose' else 1950, v[4], *[(D(q[w]) / 50 if k == 'Sugar loose' else q[w]) for w in [SHI] + SH]])
rows += [['#', '', '', '', '', '', '', 'Stock value', *[X['stock_by'][w] for w in [SHI] + SH]], ['#', '', '', '', '', '', '', 'All places', X['stock']]]
bal = [['#Balances on 30 Nov 2026 (CA)'], [], ['#Account', 'Amount', 'Side']] + [[a, abs(D(v)), 'Dr' if v > 0 else 'Cr'] for a, v in BS + [('Capital: Jaysingh Bhosale', -X['capital'])] + PL]
bal += [[f'Payable: {n} {b} of {d:%d %b %Y}', a, 'Cr'] for d, b, n, a, _ in AP] + [[f'Receivable: {n} ({b}) of {d:%d %b %Y}', a, 'Dr'] for d, b, n, a, _ in AR]
cl = [['#Closing sheets, 1 to 5 December 2026. Prices with GST. Float in each till: 3,000'], []]
for d in DAYS:
    for s in SH:
        z = Z[s, d]
        cl += [[f'#{d:%a %d %b}', s, f"Cashier: {z['who']}"]] + [['', k, q, p, q * p] for k, q, p, _ in z['lines']] + [['', 'Sales', '', '', z['total']], ['', 'UPI and card', '', '', z['upi']], ['', 'Cash counted with float', '', '', z['counted']], []]
sheet(os.path.join(OUT, 'Busy items and balances.xlsx'), {'Items': rows, 'Balances': bal, 'Parties': party_sheet(P, skip=(WALK,))})
sheet(os.path.join(OUT, 'Closing sheets 1 to 5 Dec.xlsx'), {'Closing': cl})
write_csv(os.path.join(OUT, 'imp-18-items.csv'), plain(rows))
write_csv(os.path.join(OUT, 'imp-18-balances.csv'), plain(bal))
write_csv(os.path.join(OUT, 'imp-18-parties.csv'), plain(party_sheet(P, skip=(WALK,))))
write_csv(os.path.join(OUT, 'imp-18-closing-sheets.csv'), plain(cl))

if __name__ == '__main__':
    print({k: str(v) if isinstance(v, Decimal) else v for k, v in X.items() if k not in ('open', 'week', 'end', 'b2b')}, X['b2b']['total'])
    n = {k: X[k] for k in ('stock', 'profit', 'capital', 'shop_total', 'short_total', 'loss')}
    n.update({f'shop {s} {i}': v[i] for s, v in X['shop'].items() for i in (0, 1, 2)})
    for s in ('open', 'week', 'end'):
        n.update(nums(s, X[s]))
    check_notes(('imp-18-annapurti-coach-notes.md', n), ('imp-18-annapurti-client-pack.md', {}))
