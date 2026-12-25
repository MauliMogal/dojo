"""Build the client files and the expected numbers for IMP-37 Haritkranti Farmer Producer Company.

Farmers sell to their own company: scale slips, moisture, lots, cotton under reverse charge, and an input shop where the same farmers owe money.
All companies, people, GSTINs, rates and figures are fictional practice data.
Run: python3 imp-37-build.py            (writes files/ and prints the expected numbers)
"""
import os
import random
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'scripts'))
from caselib import *  # noqa: E402,F403
from datetime import timedelta  # noqa: E402

OUT = outdir()
X = {}
rnd = random.Random(37)
MH, TG = 'Maharashtra', 'Telangana'
d_ = lambda t: datetime.strptime(t, '%d %b %Y').date()
FN = 'Dnyanoba Sakharam Vithoba Rukmini Kondiba Parvati Ganpat Janabai Tukaram Sojarbai Baliram Anjana Namdeo Kerabai Shrimant Yamuna Haribhau Laxmibai Maroti Sundarabai'.split()
LN = 'Karle Suryatale Bhise Lomte Mundhe Kadre Ghodke Jogdande Wakle Sonwane'.split()
VIL = ['Ausa', 'Bhada', 'Kasar Balkunda', 'Matola', 'Lohata']
FA, seen = [], set()
while len(FA) < 36:
    n = f'{rnd.choice(FN)} {rnd.choice(LN)}'
    if n not in seen:
        seen.add(n)
        FA.append((f'M-{101 + len(FA)}', n, VIL[len(FA) % 5], rnd.choice((5, 10, 10, 20))))
NAME = {m: n for m, n, _, _ in FA}
MIL, TOO, GIN = 'Manjarika Oil Mills Pvt Ltd', 'Nizamika Dal Industries', 'Parlika Ginning and Pressing'
FER, SEE = 'Khatika Fertilisers', 'Beejika Seeds Ltd'
P = {MIL: party('C', MH, 'Latur', '413531', 'AAFCM7731D'), TOO: party('C', TG, 'Nizamabad', '503001', 'AAJFN4406P'), GIN: party('C', MH, 'Parbhani', '431401', 'AAKFP9120T'), FER: party('S', MH, 'Latur', '413512', 'ABRFK2218G'), SEE: party('S', MH, 'Jalna', '431203', 'AAGCB6635N')}
SOY, TUR, COT, URE, SED, SPR = 'Soybean', 'Tur', 'Raw Cotton', 'Urea 45 kg Bag', 'Soybean Seed 26 kg Bag', 'Crop Spray 1 Litre'
I = {SOY: item(SOY, '12019000', 5, 'Quintal', group='Crop', batch=1, batches={}), TUR: item(TUR, '07136000', 0, 'Quintal', group='Crop', batch=1, batches={}), COT: item(COT, '52010019', 5, 'Quintal', group='Crop', batch=1, batches={}),
     URE: item(URE, '31021000', 5, 'Bag', price=266, group='Input Shop', income='Input Shop Sales'), SED: item(SED, '12011000', 0, 'Bag', price=2340, group='Input Shop', income='Input Shop Sales'), SPR: item(SPR, '38089199', 18, 'Nos', price=720, group='Input Shop', income='Input Shop Sales')}
for v in I.values():
    v['expiry'] = 0
GOD, SHOP, BANK = 'Crop Godown', 'Input Shop', 'Manjrabank Current'
BANK = 'Manjarika Gramin Bank'
ACC = {BANK: ('Bank Accounts', 'Bank'), 'Weighbridge and Shed': ('Fixed Assets', ''), 'Fixed Deposit': ('Loans and Advances (Assets)', ''), 'Share Capital of Members': ('Equity', 'Equity'), 'Reserve': ('Equity', 'Equity'), 'Working Capital Loan': ('Loans (Liabilities)', ''), 'Input Shop Sales': ('Direct Income', 'Income Account'), 'Grant Received': ('Indirect Income', ''),
       'Labour and Bags': ('Direct Expenses', ''), 'Weight Loss': ('Direct Expenses', ''), 'Transport to Buyers': ('Direct Expenses', ''), 'Salaries': ('Indirect Expenses', ''), 'Office Expenses': ('Indirect Expenses', ''), 'Input Tax CGST RCM': ('Duties and Taxes', 'Tax'), 'Input Tax SGST RCM': ('Duties and Taxes', 'Tax')}
F = Firm('Haritkranti Farmer Producer Company', 'HFP', MH, 'Latur', '413520', 'Gat 77, Ausa Road', I, P, ACC, pan='AAECH5571Q', wh=GOD, whs=[SHOP, 'Rejected Crop'])
CUT = day('Mon 30 Nov 2026')
# farmers: a supplier each, and a customer when they buy in the shop
SL = [  # date, member, crop, gross quintals, moisture %, rate
    ('1 Dec 2026', 'M-104', SOY, '18.40', 10, 4620), ('1 Dec 2026', 'M-111', SOY, '26.00', 13, 4620), ('1 Dec 2026', 'M-117', SOY, '9.50', 12, 4620), ('1 Dec 2026', 'M-102', SOY, '31.20', 11, 4620),
    ('2 Dec 2026', 'M-120', TUR, '12.80', 10, 7350), ('2 Dec 2026', 'M-108', SOY, '22.50', 14, 4600), ('2 Dec 2026', 'M-131', COT, '16.00', 8, 7400), ('3 Dec 2026', 'M-104', SOY, '15.00', 10, 4600),
    ('3 Dec 2026', 'M-125', TUR, '20.00', 10, 7350), ('3 Dec 2026', 'M-133', COT, '24.00', 8, 7400), ('4 Dec 2026', 'M-111', SOY, '14.00', 15, 4600), ('4 Dec 2026', 'M-129', SOY, '40.00', 10, 4600)]
LIMIT = {SOY: 10, TUR: 10, COT: 8}


def net_q(g, moist, crop):
    """One kilo less a quintal for each point of moisture above the limit."""
    over = max(0, moist - LIMIT[crop])
    return (D(g) * (100 - over) / 100).quantize(D('0.01'))


BUY = sorted({m for _, m, *_ in SL} | {'M-106', 'M-114'})
SHP = ['M-104', 'M-111', 'M-120', 'M-108', 'M-122']
C_ = lambda m: f'{NAME[m]} (shop {m})'
S_ = lambda m: f'{NAME[m]} {m}'
VOF = {m: v for m, _, v, _ in FA}
for m in BUY:
    P[S_(m)] = party('S', MH, VOF[m], '413520')
for m in SHP:
    P[C_(m)] = party('C', MH, VOF[m], '413520', group='Members', typ='Individual')

# ---------------------------------------------------------------- opening
AR = [(d_('18 Nov 2026'), 'HFP/S/41', MIL, D(693000), 15), (d_('24 Nov 2026'), 'HFP/S/43', GIN, D(388500), 21)] + [(d_(t), f'SHOP/{n}', C_(m), D(a), 90) for t, n, m, a in (('12 Jun 2026', 211, 'M-104', 14620), ('19 Jun 2026', 228, 'M-111', 22340), ('2 Jul 2026', 260, 'M-120', 9280), ('8 Jul 2026', 271, 'M-122', 6410))]
AP = [(d_('27 Nov 2026'), 'SLIP/902', S_('M-106'), D(83160), 7), (d_('28 Nov 2026'), 'SLIP/907', S_('M-114'), D(120250), 7), (d_('14 Oct 2026'), 'KF/3340', FER, D(212800), 45)]
F.open_bills('C', AR)
F.open_bills('S', AP)
lot = lambda t, crop: f"{ {SOY: 'SOY', TUR: 'TUR', COT: 'COT'}[crop]}-{d_(t):%d%m}"
for t, c in (('30 Nov 2026', SOY), ('30 Nov 2026', TUR)):
    I[c]['batches'][lot(t, c)] = (None, d_(t))
for t, m, c, *_ in SL:
    I[c]['batches'][lot(t, c)] = (None, d_(t))
X['stock'] = F.open_stock(CUT, [(SOY, 412, 4540, {'batch': 'SOY-3011'}), (TUR, 86, 7210, {'batch': 'TUR-3011'}), (URE, 640, 242, {'wh': SHOP}), (SED, 38, 2110, {'wh': SHOP}), (SPR, 112, 585, {'wh': SHOP})])
BS = [(BANK, 1214600), ('Cash', 31800), ('Weighbridge and Shed', 2260000), ('Fixed Deposit', 500000), ('Input Tax CGST', 14280), ('Input Tax SGST', 14280), ('Output Tax CGST', -21140), ('Output Tax SGST', -21140), ('Working Capital Loan', -2400000), ('Share Capital of Members', -1560000)]
PL = [('Sales', -28640000), ('Input Shop Sales', -3184000), ('Grant Received', -600000), ('Cost of Goods Sold', 29420000), ('Labour and Bags', 612000), ('Weight Loss', 184000), ('Transport to Buyers', 468000), ('Salaries', 720000), ('Office Expenses', 96400)]
X['profit'] = -sum(D(v) for _, v in PL)
X['reserve'] = -F.open_rest(CUT, BS + PL, plug='Reserve')
X['open'] = F.snap(CUT, 'open')

# ---------------------------------------------------------------- week 1
DAY = {f'{i} Dec 2026': day(f'{w} {i} Dec 2026') for i, w in ((1, 'Tue'), (2, 'Wed'), (3, 'Thu'), (4, 'Fri'), (5, 'Sat'))}
X['slips'], no = [], 910


def slips(t):
    global no
    for tt, m, c, g, mo, r in SL:
        if tt != t:
            continue
        no += 1
        q = net_q(g, mo, c)
        l = [(c, q, r, {'batch': lot(t, c)})]
        b = reverse(F, F.buy, DAY[t], f'SLIP/{no}', S_(m), l) if c == COT else F.buy(DAY[t], f'SLIP/{no}', S_(m), l, tax=False)
        X['slips'].append((t, f'SLIP/{no}', m, NAME[m], c, D(g), mo, q, r, b['total'], b.get('rcm', D(0))))


slips('1 Dec 2026')
X['s1'] = F.sell(DAY['1 Dec 2026'], 'HFP/S/45', MIL, [(SOY, 300, 4860, {'batch': 'SOY-3011'})])
slips('2 Dec 2026')
F.receive(DAY['2 Dec 2026'], MIL, 693000, BANK, [('HFP/S/41', 693000)])
X['i1'] = F.sell(DAY['2 Dec 2026'], 'SHOP/402', C_('M-108'), [(URE, 12, 266, {'wh': SHOP}), (SPR, 2, 720, {'wh': SHOP})])
slips('3 Dec 2026')
X['s2'] = F.sell(DAY['3 Dec 2026'], 'HFP/S/46', TOO, [(TUR, 86, 7640, {'batch': 'TUR-3011'})])
F.pay(DAY['3 Dec 2026'], S_('M-106'), 83160, BANK, [('SLIP/902', 83160)])
F.pay(DAY['3 Dec 2026'], S_('M-114'), 120250, BANK, [('SLIP/907', 120250)])
slips('4 Dec 2026')
sp = {b[1]: b for b in X['slips']}
# Saturday: what a farmer owes the shop is taken from his crop money, the rest goes to his bank
owe = {'M-104': 14620, 'M-111': 22340, 'M-120': 9280}
X['pay'] = {}
SAT = DAY['5 Dec 2026']
for m, a in owe.items():
    ref = next(b for b in X['slips'] if b[2] == m)
    F.journal(SAT, f'Shop against crop {m}', [('Creditors', a, S_(m)), ('Debtors', -a, C_(m))])
    mine = [b for b in X['slips'] if b[2] == m]
    X['pay'][m] = sum(b[9] for b in mine) - a
    F.pay(SAT, S_(m), X['pay'][m], BANK)
for m in ('M-117', 'M-102'):
    X['pay'][m] = sum(b[9] for b in X['slips'] if b[2] == m)
    F.pay(SAT, S_(m), X['pay'][m], BANK)
X['week'] = F.snap(SAT, 'week')

# ---------------------------------------------------------------- hypercare
cq = F.qty(COT, GOD, 'COT-0212')
X['s3'] = F.sell(day('Mon 7 Dec 2026'), 'HFP/S/47', GIN, [(COT, cq, 7720, {'batch': 'COT-0212'})])
X['cn'] = F.sell(day('Tue 8 Dec 2026'), 'HFP/S/45-CN', MIL, [(SOY, 2, 4860, {'batch': 'SOY-3011', 'wh': 'Rejected Crop'})], ret='HFP/S/45')
X['loss'] = F.issue(day('Tue 8 Dec 2026'), [(SOY, 2, 'SOY-3011')], 'Weight Loss', 'Rejected Crop')
X['s4'] = F.sell(day('Wed 9 Dec 2026'), 'HFP/S/48', MIL, [(SOY, 112, 4880, {'batch': 'SOY-3011'}), (SOY, F.qty(SOY, GOD, 'SOY-0112'), 4880, {'batch': 'SOY-0112'})])
F.pay(day('Thu 10 Dec 2026'), FER, 212800, BANK, [('KF/3340', 212800)])
X['end'] = F.snap(day('Fri 11 Dec 2026'), 'end')
X['rcm'] = sum(b[10] for b in X['slips'])
X['paid_crop'] = sum(b[9] for b in X['slips'])

# ================================================================ client files
fl = [['#Members (first 36 of 412)'], [], ['#Member', 'Name', 'Village', 'Shares of Rs 500']] + [list(f) for f in FA]
DUPL = ('M-137', NAME['M-111'].upper(), VOF['M-111'], 0)
fl.append(list(DUPL))
rg = [['#Scale register, 1 to 4 December (Kiran, at the weighbridge)'], [], ['#Date', 'Slip', 'Member', 'Name', 'Crop', 'Weight', 'Moisture %', 'Rate per quintal']]
for t, s, m, n, c, g, mo, q, r, tot, rc in X['slips']:
    w = f'{int(g * 100)} kg' if s in ('SLIP/913', 'SLIP/919') else f'{g} q'
    rg.append([t[:-5], s, 'M-137' if s == 'SLIP/921' else m, n, c, w, mo, r])
st = [['#Stock on 30 November 2026'], [], ['#Item', 'Lot', 'Place', 'Quantity', 'Unit', 'Rate', 'Value']]
for o in F.ops:
    if o['op'] == 'open_stock':
        st += [[l[0], F._o(l).get('batch', ''), F._o(l).get('wh', GOD), l[1], I[l[0]]['uom'], l[2], D(l[1]) * D(l[2])] for l in o['lines']]
st.append(['#Total', '', '', '', '', '', X['stock']])
st += [[], ['#Prices in the input shop, plus GST'], [URE, '', '', 266, 'a bag'], [SPR, '', '', 720, 'a bottle'], [SED, '', '', 2340, 'a bag']]
tl = [('Sundry Debtors', sum(r[3] for r in AR)), ('Sundry Creditors', -sum(r[3] for r in AP)), ('Closing Stock', X['stock'])] + BS + PL + [('Reserve', -X['reserve'])]
assert not sum(D(v) for _, v in tl)
X['tally_total'] = sum(D(v) for _, v in tl if v > 0)
tal = [['#Haritkranti FPC: Tally trial balance, 1 April to 30 November 2026'], [], ['#Ledger', 'Debit', 'Credit']] + [[a, v if v > 0 else '', -v if v < 0 else ''] for a, v in tl] + [['#Total', X['tally_total'], X['tally_total']]]
bl = [['#Open bills'], [], ['#Date', 'Bill', 'Name', 'Amount', 'Days', '']] + [[f'{d:%d-%b-%Y}', b, n, a, c, 'they owe'] for d, b, n, a, c in AR] + [[f'{d:%d-%b-%Y}', b, n, a, c, 'we owe'] for d, b, n, a, c in AP]
sheet(os.path.join(OUT, 'Office 30 November.xlsx'), {'Trial Balance': tal, 'Open bills': bl, 'Stock': st, 'Buyers and suppliers': party_sheet({k: v for k, v in P.items() if v['gstin']})})
sheet(os.path.join(OUT, 'Members and scale register.xlsx'), {'Members': fl, 'Scale 1 to 4 Dec': rg})
for nm_, r in (('tally-trial-balance', tal), ('open-bills', bl), ('stock', st), ('buyers-and-suppliers', party_sheet({k: v for k, v in P.items() if v['gstin']})), ('members', fl), ('scale-register', rg)):
    write_csv(os.path.join(OUT, f'imp-37-{nm_}.csv'), plain(r))

if __name__ == '__main__':
    for b in X['slips']:
        print([str(x) for x in b])
    print({k: str(v) if isinstance(v, Decimal) else v for k, v in X.items() if k not in ('open', 'week', 'end', 'slips') and not (isinstance(v, dict) and 'avg' in v)})
    print({k: str(X[k]['total']) for k in ('s1', 's2', 's3', 's4', 'i1', 'cn')})
    n = {k: X[k] for k in ('stock', 'profit', 'reserve', 'tally_total', 'rcm', 'paid_crop', 'loss')}
    n.update({f'{k} total': X[k]['total'] for k in ('s1', 's2', 's3', 's4', 'i1', 'cn')})
    n.update({b[1]: b[9] for b in X['slips']})
    for s in ('open', 'week', 'end'):
        n.update(nums(s, X[s]))
    check_notes(('imp-37-haritkranti-coach-notes.md', n), ('imp-37-haritkranti-client-pack.md', {}))
