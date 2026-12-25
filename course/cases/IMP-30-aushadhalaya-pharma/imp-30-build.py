"""Build the client files and the expected numbers for IMP-30 Aushadhalaya Pharma Distributors.

A medicine distributor leaving Marg: schemes with free strips, batch numbers used twice, licences that end, expired goods that travel back.
All companies, people, brands, batches, licence numbers, GSTINs and figures are fictional practice data. No brand here is a real medicine.
Run: python3 imp-30-build.py            (writes files/ and prints the expected numbers)
"""
import calendar
import os
import random
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'scripts'))
from caselib import *  # noqa: E402,F403
from datetime import timedelta  # noqa: E402

OUT = outdir()
X = {}
rnd = random.Random(30)
MP, GJ, MH, HP = 'Madhya Pradesh', 'Gujarat', 'Maharashtra', 'Himachal Pradesh'
d_ = lambda t: datetime.strptime(t, '%d %b %Y').date()
last = lambda t: date(2000 + int(t[3:]), int(t[:2]), calendar.monthrange(2000 + int(t[3:]), int(t[:2]))[1])
VL, NL, OR, SH, KS = 'Vaidurika Lifecare Pvt Ltd', 'Nirvedika Labs Ltd', 'Ojaskara Remedies', 'Suprabhika Healthcare Ltd', 'Kalpavika Surgicals'
# retailer: city, pin, PAN, licence number, licence valid till, days
RET = {
    'Rajwadika Medicals': ('Indore', '452004', 'AAPFR3318C', '20-21/IND/40417', '31 Mar 2029', 21), 'Palasika Medicos': ('Indore', '452001', 'BCXPP7742K', '20-21/IND/38820', '30 Nov 2026', 21), 'Khajranika Drug House': ('Indore', '452016', 'AAKFK9925E', '20-21/IND/41190', '30 Jun 2028', 30),
    'Bhanwarika Chemists': ('Indore', '452012', 'AFQPB1184L', '20-21/IND/39977', '31 Dec 2027', 21), 'Dewasika Pharmacy': ('Dewas', '455001', 'CNBPD6630A', '20-21/DWS/11208', '30 Sep 2028', 30), 'Mhowika Medical Hall': ('Mhow', '453441', 'AADFM5507R', '20-21/IND/40862', '31 May 2029', 21),
    'Ujjainika Health Store': ('Ujjain', '456001', 'BMKPU2291H', '20-21/UJN/20744', '31 Aug 2027', 30), 'Sanwerika Medico': ('Sanwer', '453551', 'DGTPS4418M', '', '', 21), 'Annapurnika Pharmacy': ('Indore', '452009', 'AAXFA7093J', '20-21/IND/42015', '31 Jan 2030', 21),
    'Ratlamika Drug Centre': ('Ratlam', '457001', 'AHWPR8856B', '20-21/RTM/09331', '30 Apr 2028', 30), 'Pithampurika Medicals': ('Pithampur', '454775', 'AALFP3372N', '20-21/DHR/13380', '31 Jul 2027', 21), 'Navlakhika Chemist': ('Indore', '452001', 'CKJPN1909T', '20-21/IND/40001', '28 Feb 2029', 21)}
P = {n: party('C', MP, v[0], v[1], v[2]) for n, v in RET.items()}
P.update({VL: party('S', GJ, 'Ahmedabad', '382213', 'AAGCV4471P'), NL: party('S', HP, 'Baddi', '173205', 'AAECN8820D'), OR: party('S', MP, 'Indore', '452015', 'AAMFO2216K'), SH: party('S', MH, 'Thane', '421302', 'AAQCS9053G'), KS: party('S', MP, 'Indore', '452003', 'ALDPK7748F')})
# item: company, HSN, GST, unit, cost, price to the shop, MRP
IT = {
    'Vaidumol 650 Tab': (VL, '30049099', 5, 'Strip', 18, 24, '31.50'), 'Vaidumol Syrup 60 ml': (VL, '30049099', 5, 'Bottle', 34, 44, '57.75'), 'Zyntrel 5 Tab': (VL, '30049099', 5, 'Strip', 26, 34, '44.60'), 'Vaihridin 40 Tab': (VL, '30049099', 5, 'Strip', 62, 80, 105), 'Vaimadhin SR 500 Tab': (VL, '30049099', 5, 'Strip', 22, 29, '38.10'),
    'Nirvaclox 625 Tab': (NL, '30042019', 5, 'Strip', 118, 152, '199.50'), 'Nirvazith 500 Tab': (NL, '30042064', 5, 'Strip', 54, 70, '91.90'), 'Nirvapod 200 Tab': (NL, '30042019', 5, 'Strip', 86, 112, 147), 'Nirvadol SP Tab': (NL, '30049066', 5, 'Strip', 48, 63, '82.70'), 'Nirvapan DSR Cap': (NL, '30049099', 5, 'Strip', 66, 86, '112.90'),
    'Ojasvit Gold Cap': (OR, '30045036', 5, 'Strip', 71, 92, '120.75'), 'Ojascal D3 Tab': (OR, '30045036', 5, 'Strip', 44, 58, '76.10'), 'Ojaferon Syrup 200 ml': (OR, '30045036', 5, 'Bottle', 82, 108, '141.75'), 'Ojazyme Drops 15 ml': (OR, '30049099', 5, 'Bottle', 31, 41, '53.80'),
    'Suprasulin 30 Vial': (SH, '30043110', 5, 'Vial', 124, 146, '191.60'), 'Suprasulin Pen Cart': (SH, '30043110', 5, 'Piece', 262, 308, '404.25'), 'Suprathyro 50 Tab': (SH, '30043911', 5, 'Bottle', 98, 121, '158.80'), 'Supravent Inhaler': (SH, '30049099', 5, 'Piece', 176, 214, '280.90'),
    'Kalpa Gauze Roll': (KS, '30059040', 5, 'Piece', 14, 20, 28), 'Kalpa Syringe 5 ml': (KS, '90183100', 5, 'Piece', 4, 6, 9), 'Kalpa Hand Rub 500 ml': (KS, '38089400', 18, 'Bottle', 88, 124, 175), 'Kalpa Thermometer': (KS, '90251990', 5, 'Piece', 92, 128, 180)}
I = {k: item(k, v[1], v[2], v[3], price=v[5], group=v[0], batch=v[0] != KS, batches={}) for k, v in IT.items()}
ER = 'Expired Goods Returned'
I[ER] = item(ER, '30049099', 5, 'Nos', False, income='Expiry Returns', expense='Expiry Returns')
k_ = list(IT)
# batch in the site: (item, batch in Marg, expiry, quantity)
BT = {}
ID = {'Vaidumol 650 Tab': 'A2601 A2608', 'Vaidumol Syrup 60 ml': 'S114 S121', 'Zyntrel 5 Tab': 'Z77', 'Vaihridin 40 Tab': 'A2601 C905', 'Vaimadhin SR 500 Tab': 'G310 G322', 'Nirvaclox 625 Tab': 'N4410 N4452', 'Nirvazith 500 Tab': 'A2608 N4460', 'Nirvapod 200 Tab': 'N4391', 'Nirvadol SP Tab': 'S121 N4477', 'Nirvapan DSR Cap': 'N4480 N4485',
      'Ojasvit Gold Cap': 'OG61 OG66', 'Ojascal D3 Tab': 'OC20 OC23', 'Ojaferon Syrup 200 ml': 'OF08', 'Ojazyme Drops 15 ml': 'OZ15', 'Suprasulin 30 Vial': 'SU701 SU733', 'Suprasulin Pen Cart': 'SU812', 'Suprathyro 50 Tab': 'N4460', 'Supravent Inhaler': 'SV29 SV34'}
CO = {VL: 'VL', NL: 'NL', OR: 'OJ', SH: 'SH', KS: 'KS'}
EXP_BAD = {('Zyntrel 5 Tab', 'Z77'): '10/26', ('Ojazyme Drops 15 ml', 'OZ15'): '11/26'}
EXP_NEAR = {('Vaidumol Syrup 60 ml', 'S114'): '12/26', ('Nirvaclox 625 Tab', 'N4410'): '01/27', ('Suprasulin 30 Vial', 'SU701'): '02/27', ('Ojasvit Gold Cap', 'OG61'): '01/27'}
used = [b for v in ID.values() for b in v.split()]
for it, bs in ID.items():
    for b in bs.split():
        e = EXP_BAD.get((it, b)) or EXP_NEAR.get((it, b)) or f'{rnd.randint(4, 12):02d}/{rnd.choice((27, 27, 28))}'
        q = rnd.randrange(14, 40) if (it, b) in EXP_BAD else rnd.randrange(110, 240) if (it, b) in EXP_NEAR else rnd.randrange(620, 1980, 10)
        site = f'{b}-{CO[IT[it][0]]}' if used.count(b) > 1 else b
        if site in BT:  # the same company used it for two products
            site = f'{b}-{it.split()[0][:4].upper()}'
        BT[site] = (it, b, e, q)
        I[it]['batches'][site] = (last(e), last(e).replace(year=last(e).year - 2, day=1))
PCS = {'Kalpa Gauze Roll': 640, 'Kalpa Syringe 5 ml': 4200, 'Kalpa Hand Rub 500 ml': 96, 'Kalpa Thermometer': 48}
MAIN, EXPW, COLD = 'Main Godown', 'Expired Goods', 'Cold Room'
at = lambda it: COLD if it.startswith('Suprasulin') else MAIN
BANK = 'Kshiprika Bank CC'
ACC = {BANK: ('Bank Accounts', 'Bank'), 'Cheques in Hand': ('Current Assets', 'Bank'), 'Racks and Cold Room': ('Fixed Assets', ''), 'Company Deposits': ('Loans and Advances (Assets)', ''), 'Capital: Hemlata Nagar': ('Equity', 'Equity'), 'Capital: Vinod Nagar': ('Equity', 'Equity'), 'Expiry Returns': ('Direct Expenses', ''), 'Expired Stock': ('Direct Expenses', ''),
       'Salaries': ('Indirect Expenses', ''), 'Delivery Cost': ('Indirect Expenses', ''), 'Shop Rent': ('Indirect Expenses', ''), 'Office Expenses': ('Indirect Expenses', '')}
F = Firm('Aushadhalaya Pharma Distributors', 'APD', MP, 'Indore', '452003', '14 Dawa Bazar', I, P, ACC, pan='AAFFA6680B', wh=MAIN, whs=[COLD, EXPW])
CUT = day('Mon 30 Nov 2026')

# ---------------------------------------------------------------- opening
raw = sorted((CUT - timedelta(rnd.randint(2, 58)), n, rnd.randrange(14100, 148600, 5)) for n in RET for _ in range(rnd.choice((1, 2, 2, 3))))
AR, no = [], 7100
for d, n, a in raw:
    no += rnd.randint(3, 19)
    AR.append((d - timedelta(1) if d.weekday() == 6 else d, f'AP/{no}', n, D(a), RET[n][5]))
AP = [(d_('28 Oct 2026'), 'VLP/22018', VL, D(214620), 45), (d_('19 Nov 2026'), 'VLP/22604', VL, D(168440), 45), (d_('6 Nov 2026'), 'NLB/9917', NL, D(302850), 30), (d_('21 Nov 2026'), 'OJ/1530', OR, D(96180), 30), (d_('12 Nov 2026'), 'SHT/44120', SH, D(187900), 21), (d_('24 Nov 2026'), 'KS/809', KS, D(28710), 30)]
F.open_bills('C', AR)
F.open_bills('S', AP)
bad = lambda b: last(BT[b][2]) <= CUT
rows = [(it, q, IT[it][4], {'wh': EXPW if bad(b) else at(it), 'batch': b}) for b, (it, _, _, q) in BT.items()] + [(it, q, IT[it][4], {'wh': MAIN}) for it, q in PCS.items()]
X['stock'] = F.open_stock(CUT, rows)
X['expired_open'] = sum(D(q) * IT[it][4] for b, (it, _, _, q) in BT.items() if bad(b))
BS = [(BANK, -642800), ('Cash', 38400), ('Cheques in Hand', 74650), ('Racks and Cold Room', 486000), ('Company Deposits', 250000), ('Input Tax CGST', 31240), ('Input Tax SGST', 31240), ('Input Tax IGST', 48600), ('Output Tax CGST', -52180), ('Output Tax SGST', -52180), ('Capital: Vinod Nagar', -400000)]
SAL, OPS = 18642000, 2141300
EXP = [('Expiry Returns', 84200), ('Salaries', 1026000), ('Delivery Cost', 312000), ('Shop Rent', 288000), ('Office Expenses', 97400)]
X['cogs'] = D(15486000)
PUR = X['cogs'] - OPS + X['stock']
PL = [('Sales', -SAL), ('Cost of Goods Sold', X['cogs'])] + EXP
X['profit'] = -sum(D(v) for _, v in PL)
X['capital'] = -F.open_rest(CUT, BS + PL, plug='Capital: Hemlata Nagar')
X['open'] = F.snap(CUT, 'open')

# ---------------------------------------------------------------- the weeks
TUE, WED, THU, FRI, SAT = [day(x) for x in ('Tue 1 Dec 2026', 'Wed 2 Dec 2026', 'Thu 3 Dec 2026', 'Fri 4 Dec 2026', 'Sat 5 Dec 2026')]
SCHEME = {VL: 10, OR: 10}  # 10 + 1 free on these companies


def picks(it, q):
    """First out what ends first. Not what has already ended."""
    out, q = [], D(q)
    for b in sorted((b for b in BT if BT[b][0] == it and not bad(b)), key=lambda b: last(BT[b][2])):
        t = min(q, F.qty(it, at(it), b))
        if t:
            out.append((b, t))
            q -= t
    assert not q, it
    return out


def bill(d, name, who, order):
    """order: {item: ordered strips}. Free strips by the scheme."""
    L, free = [], {}
    for it, q in order.items():
        f = q // SCHEME[IT[it][0]] if IT[it][0] in SCHEME else 0
        if not I[it]['batch']:
            L.append((it, q, IT[it][5], {'wh': MAIN}))
            continue
        pk = picks(it, q + f)
        left = D(q)
        for b, t in pk:
            a = min(left, t)
            if a:
                L.append((it, a, IT[it][5], {'wh': at(it), 'batch': b}))
            if t - a:
                L.append((it, t - a, 0, {'wh': at(it), 'batch': b}))
            left -= a
        if f:
            free[it] = f
    r = F.sell(d, name, who, L)
    r.update(order=order, free=free, lines=[(l[0], l[1], l[2], l[3].get('batch', '')) for l in L])
    return r


def expiry_back(d, name, who, rows):
    """Expired strips come back from a shop. rows: (item, batch, strips). Credit at the price to the shop. On 16.60 the goods come in at their old cost. (From 16.61 on, "Allow Zero Valuation Rate" brings them in at 0.)"""
    net = sum(D(q) * IT[it][5] for it, _, q in rows)
    t = gst_split(net, 5, False)
    tot = (net + sum(t.values())).quantize(Decimal(1), rounding=ROUND_HALF_EVEN)
    rd = tot - net - sum(t.values())
    old = sum(D(q) * IT[it][4] for it, _, q in rows)
    F.custom('expiry back', d, [('Debtors', -tot, who), ('Expiry Returns', net), ('Stock In Hand', old), ('Cost of Goods Sold', -old)] + [('Output Tax ' + k, v) for k, v in t.items()] + ([('Round Off', rd)] if rd else []), name=name, who=who, net=net, rows=rows, wh=EXPW, total=tot)
    for it, b, q in rows:
        F._add(it, EXPW, q, IT[it][4], b)
    return dict(net=net, total=tot)


X['s1'] = bill(TUE, 'S1 Rajwadika', 'Rajwadika Medicals', {'Vaidumol 650 Tab': 100, 'Vaidumol Syrup 60 ml': 60, 'Nirvaclox 625 Tab': 30, 'Suprasulin 30 Vial': 20, 'Kalpa Syringe 5 ml': 200})
X['s2'] = bill(TUE, 'S2 Dewasika', 'Dewasika Pharmacy', {'Vaihridin 40 Tab': 50, 'Vaimadhin SR 500 Tab': 80, 'Nirvazith 500 Tab': 40, 'Ojasvit Gold Cap': 30})
I['Vaidumol 650 Tab']['batches']['A2612'] = (last('10/28'), d_('1 Nov 2026'))
BT['A2612'] = ('Vaidumol 650 Tab', 'A2612', '10/28', 0)
I['Vaihridin 40 Tab']['batches']['C911'] = (last('09/28'), d_('1 Oct 2026'))
BT['C911'] = ('Vaihridin 40 Tab', 'C911', '09/28', 0)
X['p1'] = F.buy(WED, 'VLP/22951', VL, [('Vaidumol 650 Tab', 500, 20, {'batch': 'A2612'}), ('Vaidumol 650 Tab', 50, 0, {'batch': 'A2612'}), ('Vaihridin 40 Tab', 200, 66, {'batch': 'C911'}), ('Vaihridin 40 Tab', 20, 0, {'batch': 'C911'})])
for it, b in (('Vaidumol 650 Tab', 'A2612'), ('Vaihridin 40 Tab', 'C911')):  # paid and free strips of one batch have one cost
    q = F.q[it, MAIN, b]
    F.q[it, MAIN, b] = [[sum(l[0] for l in q), sum(l[0] * l[1] for l in q) / sum(l[0] for l in q)]]
X['real'] = {'Vaidumol 650 Tab': D(500 * 20) / 550, 'Vaihridin 40 Tab': D(200 * 66) / 220}
X['e1'] = expiry_back(WED, 'E1 Khajranika', 'Khajranika Drug House', [('Zyntrel 5 Tab', 'Z77', 12), ('Ojazyme Drops 15 ml', 'OZ15', 6)])
AMT = {n: [r for r in AR if r[2] == n] for n in RET}
r_ = AMT['Rajwadika Medicals'][0]
F.receive(WED, 'Rajwadika Medicals', r_[3], 'Cheques in Hand', [(r_[1], r_[3])])
X['s3'] = bill(THU, 'S3 Ujjainika', 'Ujjainika Health Store', {'Ojascal D3 Tab': 60, 'Ojaferon Syrup 200 ml': 24, 'Nirvapod 200 Tab': 20, 'Supravent Inhaler': 10, 'Kalpa Hand Rub 500 ml': 12})
X['s4'] = bill(THU, 'S4 Mhowika', 'Mhowika Medical Hall', {'Nirvapan DSR Cap': 50, 'Nirvadol SP Tab': 60, 'Suprathyro 50 Tab': 15})
F.pay(FRI, NL, 302850, BANK, [('NLB/9917', 302850)])
F.pay(FRI, SH, 187900, BANK, [('SHT/44120', 187900)])
dep = 74650 + r_[3]
F.journal(FRI, 'Cheques to the bank', [(BANK, dep), ('Cheques in Hand', -dep)])
X['dep'] = dep
X['s5'] = bill(SAT, 'S5 Annapurnika', 'Annapurnika Pharmacy', {'Vaidumol 650 Tab': 200, 'Vaihridin 40 Tab': 40, 'Suprasulin Pen Cart': 12, 'Kalpa Gauze Roll': 60})
X['week'] = F.snap(SAT, 'week')

# ---------------------------------------------------------------- hypercare
q_ = AMT['Ratlamika Drug Centre'][0]
MON = day('Mon 7 Dec 2026')
F.receive(MON, 'Ratlamika Drug Centre', q_[3], BANK, [(q_[1], q_[3])])
X['ratl'] = q_
CB = [('S1 Rajwadika', 'Vaidumol 650 Tab', 10)]
b0 = [l for l in X['s1']['lines'] if l[0] == 'Vaidumol 650 Tab' and l[2]][0]
X['r1'] = F.sell(day('Tue 8 Dec 2026'), 'R1 Rajwadika', 'Rajwadika Medicals', [('Vaidumol 650 Tab', 10, 24, {'batch': b0[3]})], ret='S1 Rajwadika')
CL = [('Zyntrel 5 Tab', 'Z77'), ('Ojazyme Drops 15 ml', 'OZ15')]
z = F.qty('Zyntrel 5 Tab', EXPW, 'Z77')
X['z'] = z
own = D(BT['Z77'][3]) * 26
net = z * 26
t = gst_split(net, 5, True)
tot = (net + sum(t.values())).quantize(Decimal(1), rounding=ROUND_HALF_EVEN)
F.custom('claim', day('Wed 9 Dec 2026'), [('Creditors', tot, VL), ('Expiry Returns', -net)] + [('Input Tax ' + k, -v) for k, v in t.items()] + ([('Round Off', -(tot - net - sum(t.values())))] if tot != net + sum(t.values()) else []), name='CLM/VL/1', who=VL, net=net, total=tot)
X['claim'] = dict(net=net, total=tot)
v = F._take('Zyntrel 5 Tab', EXPW, z, 'Z77')
F._post(day('Wed 9 Dec 2026'), 'Expired out', [('Expired Stock', money(v)), ('Stock In Hand', -money(v))])
F.ops.append(dict(op='issue', d=day('Wed 9 Dec 2026'), lines=[('Zyntrel 5 Tab', z, 'Z77')], account='Expired Stock', wh=EXPW, dim=None))
X['zval'] = money(v)
X['s6'] = bill(day('Thu 10 Dec 2026'), 'S6 Palasika', 'Palasika Medicos', {'Vaimadhin SR 500 Tab': 60, 'Nirvazith 500 Tab': 20})
X['end'] = F.snap(day('Fri 11 Dec 2026'), 'end')

# ================================================================ client files
dl = [['#Marg: party list with drug licence'], [], ['#Name', 'City', 'Pin', 'GSTIN', 'Drug licence', 'Valid till', 'Credit days', 'Salesman']]
SM = ['Mukesh', 'Farhan', 'Deepak']
X['sman'] = {}
for i, (n, v) in enumerate(RET.items()):
    X['sman'][n] = SM[i % 3]
    dl.append([n, v[0], v[1], P[n]['gstin'], v[3], v[4], v[5], SM[i % 3]])
dl.append(['RAJWADIKA MEDICAL (OLD)', 'Indore', '452004', P['Rajwadika Medicals']['gstin'], '20-21/IND/30112', '31 Mar 2024', 21, 'Mukesh'])
sp = [['#Marg: companies'], [], ['#Name', 'City', 'State', 'Pin', 'GSTIN', 'Scheme']] + [[n, q['city'], q['state'], q['pin'], q['gstin'], '10+1 on tablets, capsules, bottles' if n in SCHEME else 'none'] for n, q in P.items() if q['kind'] == 'S']
im = [['#Marg: item list'], [], ['#Item', 'Company', 'HSN', 'GST %', 'Unit', 'Purchase rate', 'Price to shop', 'MRP']] + [[k, v[0], v[1], 12 if k in ('Nirvaclox 625 Tab', 'Nirvazith 500 Tab', 'Ojaferon Syrup 200 ml') else v[2], v[3], v[4], v[5], v[6]] for k, v in IT.items()]
NEG = 'N4480'
st = [['#Marg: stock by batch, 30 November 2026'], [], ['#Item', 'Batch', 'Expiry', 'MRP', 'Quantity', 'Purchase rate', 'Value']]
val = D(0)
for b, (it, mb, e, q) in BT.items():
    if b in ('A2612', 'C911'):
        continue
    qq = q + 40 if b == 'N4485' else q - 40 if False else q
    st.append([it, mb, e, IT[it][6], qq, IT[it][4], D(qq) * IT[it][4]])
    val += D(qq) * IT[it][4]
    if b == 'N4485':
        st.append([it, 'N4470', '06/27', IT[it][6], -40, IT[it][4], D(-40) * IT[it][4]])
        val -= 40 * IT[it][4]
for it, q in PCS.items():
    bx = it == 'Kalpa Syringe 5 ml'
    st.append([it, '', '', IT[it][6], q // 100 if bx else q, 400 if bx else IT[it][4], D(q) * IT[it][4]])
    val += D(q) * IT[it][4]
assert val == X['stock']
st.append(['#Total', '', '', '', '', '', X['stock']])
ou = [['#Marg: open bills, 30 November 2026'], [], ['#Date', 'Bill', 'Name', 'Amount', '']] + [[f'{d:%d-%b-%Y}', b, n if b != AMT['Rajwadika Medicals'][0][1] else 'RAJWADIKA MEDICAL (OLD)', a, 'they owe'] for d, b, n, a, c in AR] + [['#', '', 'Total', sum(r[3] for r in AR), '']] + [[f'{d:%d-%b-%Y}', b, n, a, 'we owe'] for d, b, n, a, c in AP] + [['#', '', 'Total', sum(r[3] for r in AP), '']]
tb_ = [('Sundry Debtors', sum(r[3] for r in AR)), ('Sundry Creditors', -sum(r[3] for r in AP))] + BS + [('Capital: Hemlata Nagar', -X['capital']), ('Opening Stock 1 April', OPS), ('Purchases', PUR), ('Sales', -SAL)] + EXP
assert not sum(D(v) for _, v in tb_), sum(D(v) for _, v in tb_)
X['tally_total'] = sum(D(v) for _, v in tb_ if v > 0)
tal = [['#Trial balance from Marg, 1 April to 30 November 2026'], [], ['#Ledger', 'Debit', 'Credit']] + [[a, v if v > 0 else '', -v if v < 0 else ''] for a, v in tb_] + [['#Total', X['tally_total'], X['tally_total']]]
sheet(os.path.join(OUT, 'Marg export 30 November.xlsx'), {'Items': im, 'Stock': st, 'Shops': dl, 'Companies': sp, 'Open bills': ou, 'Trial Balance': tal})
for nm_, r in (('marg-items', im), ('marg-stock', st), ('marg-shops', dl), ('marg-companies', sp), ('marg-open-bills', ou), ('marg-trial-balance', tal)):
    write_csv(os.path.join(OUT, f'imp-30-{nm_}.csv'), plain(r))
X['twice'] = sorted({b for b in used if used.count(b) > 1})
X['ar_total'], X['ap_total'] = sum(r[3] for r in AR), sum(r[3] for r in AP)

if __name__ == '__main__':
    print({k: str(v) if isinstance(v, Decimal) else v for k, v in X.items() if k not in ('open', 'week', 'end') and not (isinstance(v, dict) and 'avg' in v)})
    print({k: (str(X[k]['total']), {a: str(b) for a, b in X[k].get('free', {}).items()}) for k in ('s1', 's2', 's3', 's4', 's5', 's6')})
    n = {k: X[k] for k in ('stock', 'expired_open', 'cogs', 'profit', 'capital', 'tally_total', 'ar_total', 'ap_total', 'dep', 'zval')}
    n.update({f'{k} total': X[k]['total'] for k in ('s1', 's2', 's3', 's4', 's5', 's6', 'p1', 'r1', 'e1', 'claim')})
    for s in ('open', 'week', 'end'):
        n.update(nums(s, X[s]))
    check_notes(('imp-30-aushadhalaya-coach-notes.md', n), ('imp-30-aushadhalaya-client-pack.md', {}))
