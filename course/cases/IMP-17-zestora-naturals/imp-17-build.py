"""Build the client files and the expected numbers for IMP-17 Zestora Naturals.

An online brand: website orders, cash on delivery, a marketplace, returns, and a second GSTIN in the middle of week 1.
The order file follows the columns of Shopify's own order export. All companies, people and figures are fictional practice data.
Run: python3 imp-17-build.py            (writes files/ and prints the expected numbers)
"""
import os
import random
import sys
from collections import Counter

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'scripts'))
from caselib import *  # noqa: E402,F403

OUT = outdir()
X = {}
rnd = random.Random(1717)
KA, MH, TN, KL, TS, DL, GJ = 'Karnataka', 'Maharashtra', 'Tamil Nadu', 'Kerala', 'Telangana', 'Delhi', 'Gujarat'
CODE = {KA: 'KA', MH: 'MH', TN: 'TN', KL: 'KL', TS: 'TS', DL: 'DL', GJ: 'GJ'}
CITY = {KA: ('Bengaluru', '560001'), MH: ('Mumbai', '400001'), TN: ('Chennai', '600001'), KL: ('Kochi', '682001'), TS: ('Hyderabad', '500001'), DL: ('New Delhi', '110001'), GJ: ('Ahmedabad', '380001')}
# SKU: (name, HSN, GST, cost, price with GST, Zoho stock, counted)
IT = {'ZN-FS30': ('Face Serum Kesarika 30 ml', '33049990', 18, 118, 590, 1240, 1228), 'ZN-SN50': ('Sunscreen Chhayika 50 g', '33049990', 18, 96, 450, 860, 860), 'ZN-FW100': ('Face Wash Nimbika 100 ml', '340130', 18, 52, 280, 735, 741), 'ZN-LB10': ('Lip Balm Jaswandika 10 g', '33041000', 18, 31, 190, 410, 410),
      'ZN-SH200': ('Shampoo Shikakaya 200 ml', '33051090', 5, 64, 350, 980, 980), 'ZN-HO100': ('Hair Oil Bhringika 100 ml', '33059019', 5, 78, 380, 645, 621), 'ZN-SB75': ('Soap Bar Tulsika 75 g', '34011190', 5, 22, 110, 2150, 2150)}
SK = list(IT)
web, baz = lambda s: f'Website {s}', lambda s: f'Bazarika {s}'
P = {web(s): party('C', s, *CITY[s], typ='Individual', group='Website') for s in CODE}
P.update({baz(s): party('C', s, *CITY[s], typ='Individual', group='Marketplace') for s in (KA, MH, TN, DL)})
LAB, BOX, PAY, COU, BAZ = 'Rasoushadhi Labs Pvt Ltd', 'Petarika Packaging', 'Payvahini Payments Pvt Ltd', 'Vegavahini Couriers Pvt Ltd', 'Bazarika Marketplace Pvt Ltd'
P.update({LAB: party('S', KA, 'Tumakuru', '572102', 'AAGCR4418L'), BOX: party('S', KA, 'Bengaluru', '560058', 'BKZPP7720E'), PAY: party('S', KA, 'Bengaluru', '560034', 'AAICP9035B'), COU: party('S', 'Haryana', 'Gurugram', '122016', 'AAFCV6612N'), BAZ: party('S', KA, 'Bengaluru', '560103', 'AAHCB2247D')})
I = {k: item(v[0], v[1], v[2], 'Nos', price=v[4], group='Finished Goods') for k, v in IT.items()}
I['Shipping Box'] = item('Shipping Box', '48191010', 5, 'Nos', False, expense='Packing Material')
I['Marketplace Commission'] = item('Marketplace Commission', '998599', 18, 'Nos', False, expense='Marketplace Fees')
BANK = 'Kaverika Bank CA'
GWAY, COD, UNR = 'Payvahini Clearing', 'COD with Courier', 'Unrealized Profit on Transfers'
ACC = {BANK: ('Bank Accounts', 'Bank'), GWAY: ('Bank Accounts', 'Bank'), COD: ('Bank Accounts', 'Bank'), UNR: ('Current Liabilities', ''), 'GST TCS Receivable': ('Loans and Advances (Assets)', ''), 'TDS Receivable': ('Loans and Advances (Assets)', ''), 'Office and Studio Equipment': ('Fixed Assets', ''),
       'Loan from Founders': ('Loans (Liabilities)', ''), 'Share Capital': ('Equity', 'Equity'), 'Profit till March': ('Equity', 'Equity'), 'Packing Material': ('Direct Expenses', ''), 'Marketplace Fees': ('Indirect Expenses', ''), 'Courier Charges': ('Indirect Expenses', ''), 'Gateway Fees': ('Indirect Expenses', ''),
       'Advertising': ('Indirect Expenses', ''), 'Salaries': ('Indirect Expenses', ''), 'Studio Rent': ('Indirect Expenses', ''), 'Lost Parcels': ('Indirect Expenses', '')}
BLR, BHW, RET = 'Bengaluru', 'Bhiwandi', 'Returns Check'
F = Firm('Zestora Naturals Private Limited', 'ZNP', KA, 'Bengaluru', '560068', '27 Hosa Road', I, P, ACC, pan='AAACZ7310K', wh=BLR, whs=[BHW, RET])
G2 = gstin(STATES[MH], 'AAACZ7310K')
CUT = day('Mon 30 Nov 2026')

# ---------------------------------------------------------------- opening
AP = [(date(2026, 11, 9), 'RL/2611', LAB, D(286400), 45), (date(2026, 11, 24), 'RL/2688', LAB, D(133900), 45), (date(2026, 11, 18), 'PP/907', BOX, D(38640), 15)]
F.open_bills('S', AP)
F.open_bills('C', [(CUT, 'Bazarika Nov', baz(KA), D(112400), 15)])
X['stock'] = F.open_stock(CUT, [(k, v[6], v[3]) for k, v in IT.items()])
X['zoho_stock'] = D(sum(v[5] * v[3] for v in IT.values()))
X['count_diff'] = {k: (v[6] - v[5], (v[6] - v[5]) * v[3]) for k, v in IT.items() if v[5] != v[6]}
X['prov'] = {'gate': D(84300), 'cod': D(61250), 'lost': D(9450)}
BS = [(BANK, 742860), (GWAY, 84300), (COD, 61250), ('Office and Studio Equipment', 385000), ('Input Tax CGST', 41330), ('Input Tax SGST', 41330), ('Input Tax IGST', 28140), ('Output Tax CGST', -22410), ('Output Tax SGST', -22410), ('Output Tax IGST', -96700), ('GST TCS Receivable', 3180), ('TDS Receivable', 1960),
      ('Loan from Founders', -900000), ('Share Capital', -1000000)]
SAL, COGS = 21480000, 5262000
PL = [('Sales', -SAL), ('Cost of Goods Sold', COGS), ('Packing Material', 618000), ('Marketplace Fees', 1214000), ('Courier Charges', 2968000), ('Gateway Fees', 262000), ('Advertising', 7140000), ('Salaries', 2310000), ('Studio Rent', 480000)]
X['profit'] = -sum(D(v) for _, v in PL)
X['reserve'] = F.open_rest(CUT, BS + PL, plug='Profit till March')
X['open'] = F.snap(CUT, 'open')

# ---------------------------------------------------------------- website orders, 1 to 5 December
DAYS = [day(x) for x in ('Tue 1 Dec 2026', 'Wed 2 Dec 2026', 'Thu 3 Dec 2026', 'Fri 4 Dec 2026', 'Sat 5 Dec 2026')]
TUE, WED, THU, FRI, SAT = DAYS
FN = 'Aditi Bhavana Charan Divya Eshwar Farah Girish Harini Irfan Janhavi Kavya Lohit Meghana Naveen Oviya Pallavi Rohan Sahana Tanya Vikram Yamini Zubin'.split()
LN = 'Acharya Bhat Chettiar Dsouza Eapen Gowda Hegde Iyer Joshi Kini Lobo Menon Nambiar Pai Rao Shenoy Thomas Varma'.split()
WGT = [(KA, 8), (MH, 6), (TN, 4), (KL, 2), (TS, 3), (DL, 4), (GJ, 2)]
O, no = [], 4101
for d, n in zip(DAYS, (11, 12, 10, 12, 9)):
    for i in range(n):
        st = rnd.choices([w[0] for w in WGT], [w[1] for w in WGT])[0]
        ks = rnd.sample(SK, rnd.choice((1, 1, 2, 2, 3)))
        O.append(dict(no=f'#Z{no}', d=d, t=f'{9 + i}:{rnd.randrange(10, 60)}', st=st, name=f'{rnd.choice(FN)} {rnd.choice(LN)}', L=[(k, rnd.choice((1, 1, 1, 2))) for k in ks], cod=rnd.random() < .38, off=rnd.random() < .25, status='paid'))
        no += 1
for o in O:
    if o['cod']:
        o['status'] = 'pending'
    o['mail'] = o['name'].lower().replace(' ', '.') + f"{o['no'][-2:]}@mail.example"
B = {o['no']: o for o in O}
prepaid = [o for o in O if not o['cod']]
codo = [o for o in O if o['cod']]
twin = [o for o in prepaid if o['d'] == WED][0]
dup = dict(twin, no='#Z4198', t=twin['t'][:-1] + ('9' if twin['t'][-1] != '9' else '8'), dup=1)
test = dict(no='#Z4199', d=TUE, t='8:05', st=KA, name='Test Test', L=[('ZN-FS30', 1)], cod=False, off=False, status='paid', mail='nikhil@zestora.example', test=1)
void = dict(no='#Z4197', d=THU, t='18:44', st=TN, name='Kavya Iyer', L=[('ZN-SB75', 2), ('ZN-HO100', 1)], cod=True, off=False, status='voided', mail='kavya.iyer97@mail.example')
price = lambda o, k: D(IT[k][4]) * (90 if o['off'] else 100) / 100
amt = lambda o: sum(price(o, k) * q for k, q in o['L'])
ORDER_FILE = sorted(O + [dup, test, void], key=lambda o: (o['d'], int(o['t'].split(':')[0]), o['t']))
gst2 = defaultdict(lambda: defaultdict(Decimal))


def sell2(d, name, cust, lines, wh, **kw):
    """A sale under the GSTIN of the place that sends the goods."""
    F.state = MH if wh == BHW else KA
    r = F.sell(d, name, cust, [(k, q, p, {'wh': kw.get('back', wh)}) for k, q, p in lines], incl=True, site={'gst2': wh == BHW}, **{a: b for a, b in kw.items() if a != 'back'})
    F.state = KA
    s = -1 if kw.get('ret') else 1
    gst2[wh]['net'] += s * r['net']
    for t, v in r['tax'].items():
        gst2[wh][t] += s * v
    return r


WEST = (MH, GJ, DL)
for o in O:
    o['wh'] = BHW if o['d'] >= THU and o['st'] in WEST else BLR


def post(o):
    o['doc'] = sell2(o['d'], o['no'], web(o['st']), [(k, q, price(o, k)) for k, q in o['L']], o['wh'], pay=COD if o['cod'] else GWAY)


TRF = [('ZN-FS30', 240), ('ZN-SN50', 160), ('ZN-FW100', 120), ('ZN-LB10', 80), ('ZN-SH200', 180), ('ZN-HO100', 120), ('ZN-SB75', 400)]
fee = lambda a: (money(a * D('0.02')), money(money(a * D('0.02')) * D('0.18')))
X['settle'], X['day'] = {}, {}
for d in DAYS:
    if d == THU:
        tv = {r: sum(D(q * IT[k][3]) for k, q in TRF if IT[k][2] == r) for r in (5, 18)}
        X['trf_val'], X['trf_tax'] = sum(tv.values()), sum(money(v * r / 100) for r, v in tv.items())
        F.move(WED, TRF, BLR, BHW)
        F.ops.pop()  # on the site this is an invoice to ourselves, not a stock entry
        F.custom('transfer out', WED, [('Output Tax IGST', -X['trf_tax']), (UNR, X['trf_tax'])])
        F.custom('transfer in', THU, [('Input Tax IGST', X['trf_tax']), (UNR, -X['trf_tax'])])
    for o in [o for o in O if o['d'] == d]:
        post(o)
    t = [o for o in O if o['d'] == d]
    X['day'][d] = (len(t), sum(amt(o) for o in t if not o['cod']), sum(amt(o) for o in t if o['cod']))
    if d == TUE:  # November's last days arrive
        f, g = fee(D(84300))
        F.journal(d, 'Payvahini, November', [(BANK, D(84300) - f - g), ('Creditors', f + g, PAY), (GWAY, -84300)])
        X['settle']['nov'] = (D(84300), f + g, D(84300) - f - g)
    if d in (THU, FRI, SAT):  # two days later. The double payment and the test order sit in the money too
        src = DAYS[DAYS.index(d) - 2]
        a = X['day'][src][1] + (amt(dup) if src == WED else 0) + (amt(test) if src == TUE else 0)
        f, g = fee(a)
        F.journal(d, f'Payvahini, {src}', [(BANK, a - f - g), ('Creditors', f + g, PAY), (GWAY, -a)])
        X['settle'][src] = (a, f + g, a - f - g)
X['dup'], X['test'] = amt(dup), amt(test)
# refund of the double payment on Friday, of the test order on Saturday, both from the gateway's next days
F.journal(WED, 'Second payment of one order', [(GWAY, X['dup']), ('Debtors', -X['dup'], web(twin['st']))])
F.journal(FRI, 'Refund, second payment', [('Debtors', X['dup'], web(twin['st'])), (GWAY, -X['dup'])])
F.journal(TUE, 'Test order paid by Nikhil', [(GWAY, X['test']), ('Loan from Founders', -X['test'])])
# Friday: the marketplace statement for 26 November to 2 December
MKT = [(KA, [('ZN-FS30', 5), ('ZN-SH200', 4)]), (MH, [('ZN-SN50', 4), ('ZN-SB75', 10)]), (TN, [('ZN-HO100', 6)]), (DL, [('ZN-FS30', 3), ('ZN-LB10', 6)])]
BACK = [(MH, [('ZN-SN50', 1)]), (DL, [('ZN-FS30', 1), ('ZN-LB10', 2)])]
mk = {}
for s, L in MKT:
    mk[s] = sell2(FRI, f'BZ {CODE[s]} 49', baz(s), [(k, q, D(IT[k][4])) for k, q in L], BLR)
for s, L in BACK:
    mk[s, 'ret'] = sell2(FRI, f'BZR {CODE[s]} 49', baz(s), [(k, q, D(IT[k][4])) for k, q in L], BLR, ret=f'BZ {CODE[s]} 49', back=RET)
g_ = sum(mk[s]['total'] for s, _ in MKT)
r_ = sum(mk[s, 'ret']['total'] for s, _ in BACK)
n_ = sum(mk[s]['net'] for s, _ in MKT) - sum(mk[s, 'ret']['net'] for s, _ in BACK)
com = ((g_ - r_) * D('0.15')).quantize(D(1))
cb = F.buy(FRI, 'BZK/COM/49', BAZ, [('Marketplace Commission', 1, com)])
tcs, tds = money(n_ * D('0.005')), money(g_ * D('0.001'))
X['bz'] = dict(sales=g_, ret=r_, com=com, comgst=cb['gst'], tcs=tcs, tds=tds, net=g_ - r_ - cb['total'] - tcs - tds, rnd=cb['round'])
F.journal(FRI, 'Bazarika settlement', [(BANK, X['bz']['net']), ('Creditors', cb['total'], BAZ), ('GST TCS Receivable', tcs), ('TDS Receivable', tds)] + [('Debtors', -(mk[s]['total'] - (mk[s, 'ret']['total'] if (s, 'ret') in mk else 0)), baz(s)) for s, _ in MKT])
F.receive(TUE, baz(KA), 112400, BANK, [('Bazarika Nov', 112400)])
# Saturday: returns, and parcels that nobody took
rt = [o for o in prepaid if o['d'] in (TUE, WED) and len(o['L']) > 1 and o is not twin][:2]
rto = [o for o in codo if o['d'] in (TUE, WED)][:2]
X['ret'], X['rto'] = [], []
for o in rt:
    k, q = o['L'][0]
    r = sell2(SAT, 'R' + o['no'], web(o['st']), [(k, q, price(o, k))], o['wh'], ret=o['no'], pay=GWAY, back=RET)
    X['ret'].append((o['no'], o['name'], IT[k][0], q, r['total']))
for o in rto:
    r = sell2(SAT, 'RTO' + o['no'], web(o['st']), [(k, q, price(o, k)) for k, q in o['L']], o['wh'], ret=o['no'], pay=COD, back=RET)
    X['rto'].append((o['no'], o['name'], r['total']))
# the courier pays November's cash, keeps 3 lost parcels aside and his charges
CH = D(7840)
F.journal(SAT, 'Vegavahini, COD of November', [(BANK, D(61250) - X['prov']['lost'] - CH), ('Creditors', CH, COU), (COD, -(D(61250) - X['prov']['lost']))])
X['cod_nov'] = D(61250) - X['prov']['lost'] - CH
X['week'] = F.snap(SAT, 'week')
X['gst_week'] = {w: dict(v) for w, v in gst2.items()}
X['orders'], X['order_file'] = len(O), len(ORDER_FILE)
X['web_total'] = sum(amt(o) for o in O)
X['gway'] = X['week']['tb'][GWAY]
assert X['gway'] == sum(X['day'][d][1] for d in (FRI, SAT)) + 0 - sum(r[4] for r in X['ret']) - X['dup'], (X['gway'],)

# ---------------------------------------------------------------- hypercare
X['p_lab'] = F.buy(day('Mon 7 Dec 2026'), 'RL/2741', LAB, [('ZN-FS30', 500, 124), ('ZN-SB75', 1000, 22)])
X['late'] = {}
for d, src, less in ((day('Mon 7 Dec 2026'), FRI, X['dup']), (day('Tue 8 Dec 2026'), SAT, sum(r[4] for r in X['ret']))):
    a = X['day'][src][1] - less
    f, g = fee(a)
    F.journal(d, f'Payvahini, {src}', [(BANK, a - f - g), ('Creditors', f + g, PAY), (GWAY, -a)])
    X['late'][src] = (a, a - f - g)
F.move(day('Tue 8 Dec 2026'), [(k, F.qty(k, RET)) for k in SK if F.qty(k, RET)], RET, BLR)
F.issue(day('Tue 8 Dec 2026'), [('ZN-SN50', 1)], 'Lost Parcels')
F.journal(day('Wed 9 Dec 2026'), 'Three lost parcels, courier pays 6,000', [(BANK, 6000), ('Lost Parcels', X['prov']['lost'] - 6000), (COD, -X['prov']['lost'])])
F.pay(day('Thu 10 Dec 2026'), BOX, 38640, BANK, [('PP/907', 38640)])
X['end'] = F.snap(day('Fri 11 Dec 2026'), 'end')

# ================================================================ client files
SHOP = {'ZN-SH200': 'ZN-SH-200', 'ZN-SB75': 'ZN-SB75 '}  # the website spells two SKUs its own way
BZ = {'ZN-FS30': 'BZK-77120', 'ZN-SN50': 'BZK-77121', 'ZN-LB10': 'BZK-77188', 'ZN-SH200': 'BZK-80014', 'ZN-HO100': 'BZK-80015', 'ZN-SB75': 'BZK-80030'}
hd = ['Name', 'Email', 'Financial Status', 'Fulfillment Status', 'Currency', 'Subtotal', 'Shipping', 'Taxes', 'Total', 'Discount Code', 'Discount Amount', 'Created at', 'Lineitem quantity', 'Lineitem name', 'Lineitem price', 'Lineitem sku', 'Billing Name', 'Shipping City', 'Shipping Zip', 'Shipping Province', 'Payment Method', 'Tags']
rows = [hd]
for o in ORDER_FILE:
    full = sum(D(IT[k][4]) * q for k, q in o['L'])
    tax = sum(money(price(o, k) * q * IT[k][2] / (100 + IT[k][2])) for k, q in o['L'])
    h, mi = o['t'].split(':')
    for j, (k, q) in enumerate(o['L']):
        base = [o['no'], o['mail'], o['status'], 'fulfilled' if o['status'] != 'voided' and not o.get('test') and not o.get('dup') else 'unfulfilled', 'INR', amt(o), 0, tax, amt(o), 'WELCOME10' if o['off'] else '', full - amt(o), f"{o['d']} {int(h):02d}:{mi}:00 +0530"] if j == 0 else [o['no'], o['mail']] + [''] * 10
        rows.append(base + [q, IT[k][0], IT[k][4], SHOP.get(k, k)] + ([o['name'], *CITY[o['st']], CODE[o['st']], 'Cash on Delivery (COD)' if o['cod'] else 'Payvahini', 'test' if o.get('test') else ''] if j == 0 else [''] * 6))
write_csv(os.path.join(OUT, 'orders_export_1_to_5_Dec.csv'), [[int(v) if isinstance(v, Decimal) and v == int(v) else v for v in r] for r in rows])
zi = [['#Item ID', 'Item Name', 'SKU', 'HSN/SAC', 'Purchase Rate', 'Rate (incl. tax)', 'Intra State Tax Rate', 'Inter State Tax Rate', 'Stock On Hand', 'Status']]
for i, (k, v) in enumerate(IT.items()):
    r = {'ZN-SH200': 18, 'ZN-HO100': 18}.get(k, v[2])
    zi.append([f'46000{i + 11}', v[0], k, '' if k == 'ZN-FW100' else v[1], v[3], v[4], f'GST{r}', f'IGST{r}', v[5], 'Active'])
zi += [['4600041', 'Face Serum Kesarika 30ml (old label)', 'ZN-FS30-OLD', '33049990', 118, 540, 'GST18', 'IGST18', 0, 'Active'], ['4600042', 'Gift Box Ritu', 'ZN-GB01', '33049990', '', 990, 'GST18', 'IGST18', -12, 'Active']]
cnt = [['#Count, Bengaluru godown, Mon 30 Nov 2026, 8 pm (Manjula)'], [], ['#SKU', 'Pieces']] + [[k, v[6]] for k, v in IT.items()]
bal = [['#Balances on 30 Nov 2026 (CA office)'], [], ['#Account', 'Amount', 'Side']] + [[a, abs(D(v)), 'Dr' if v > 0 else 'Cr'] for a, v in BS + [('Profit till March', X['reserve'])] + PL]
bal += [['Receivable: Bazarika Marketplace (November)', 112400, 'Dr']] + [[f'Payable: {n} {b} of {d:%d %b %Y}', a, 'Cr'] for d, b, n, a, _ in AP] + [['Stock as per Zoho Inventory', X['zoho_stock'], 'Dr']]
st = [['#Bazarika Marketplace: settlement 49, orders 26 Nov to 2 Dec 2026'], [], ['#Type', 'Listing ID', 'Ship to', 'Qty', 'Price incl. GST', 'Amount']]
for s, L in MKT:
    st += [['Sale', BZ[k], CODE[s], q, IT[k][4], q * IT[k][4]] for k, q in L]
for s, L in BACK:
    st += [['Return', BZ[k], CODE[s], -q, IT[k][4], -q * IT[k][4]] for k, q in L]
b = X['bz']
st += [[], ['#Sales', '', '', '', '', b['sales']], ['Returns', '', '', '', '', -b['ret']], ['Commission 15%', '', '', '', '', -b['com']], ['GST on commission 18%', '', '', '', '', -b['comgst'] - b['rnd']], ['TCS (GST) 0.5%', '', '', '', '', -b['tcs']], ['TDS 0.1%', '', '', '', '', -b['tds']], ['#Paid to bank on 4 Dec', '', '', '', '', b['net']]]
sheet(os.path.join(OUT, 'Zoho and balances 30 Nov.xlsx'), {'Zoho Inventory items': zi, 'Count': cnt, 'Balances': bal, 'Suppliers': party_sheet({k: v for k, v in P.items() if v['kind'] == 'S'}, 'Suppliers')})
sheet(os.path.join(OUT, 'Bazarika settlement 49.xlsx'), {'Settlement': st})
write_csv(os.path.join(OUT, 'imp-17-zoho-items-and-count.csv'), plain(zi) + [[]] + plain(cnt))
write_csv(os.path.join(OUT, 'imp-17-balances.csv'), plain(bal))
write_csv(os.path.join(OUT, 'imp-17-suppliers.csv'), plain(party_sheet({k: v for k, v in P.items() if v['kind'] == 'S'}, 'Suppliers')))
write_csv(os.path.join(OUT, 'imp-17-bazarika-settlement.csv'), plain(st))

if __name__ == '__main__':
    print({k: str(v) if isinstance(v, Decimal) else v for k, v in X.items() if k not in ('open', 'week', 'end')})
    n = {k: X[k] for k in ('stock', 'zoho_stock', 'profit', 'trf_val', 'trf_tax', 'web_total', 'dup', 'test', 'cod_nov', 'gway')}
    n.update({f'bz {k}': v for k, v in X['bz'].items() if v and k != 'rnd'})
    n.update({f'settle {k} {i}': v[i] for k, v in X['settle'].items() for i in (0, 2)})
    for s in ('open', 'week', 'end'):
        n.update(nums(s, X[s]))
    check_notes(('imp-17-zestora-coach-notes.md', n), ('imp-17-zestora-client-pack.md', {}))
