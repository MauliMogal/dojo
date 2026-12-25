"""Build the client files and the expected numbers for IMP-35 Mlima Fresh Exporters.

Nairobi: beans and avocados that fly at night, prices that are fixed after the sale, farmers without tax numbers, and an invoice that must exist at the tax office first.
All companies, people, tax numbers, exchange rates and figures are fictional practice data.
Run: python3 imp-35-build.py            (writes files/ and prints the expected numbers)
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'scripts'))
from caselib import *  # noqa: E402,F403
import caselib  # noqa: E402
from datetime import timedelta  # noqa: E402

caselib.western()
OUT = outdir()
X = {}
OC = 'Other Countries'
d_ = lambda t: datetime.strptime(t, '%d %b %Y').date()
VEL, THO, HOT = 'Veldkade Fresh BV', 'Thornbury Lane Produce Ltd', 'Ngongview Hotels Ltd'
KIA, MUR, CTN_, SKY, COL = 'Kiambere Growers Group', 'Ridgeline Farmers Group', 'Savannah Carton Packers Ltd', 'Karibia Sky Cargo', 'Riftside Cold Chain Ltd'
pt = lambda k, city, **kw: party(k, OC, city, '00100', **kw)
P = {VEL: pt('C', 'Rotterdam', cur='EUR', cat='Overseas', country='Netherlands'), THO: pt('C', 'Bristol', cur='GBP', cat='Overseas', country='United Kingdom'), HOT: pt('C', 'Nairobi', tax_id='P051384416K'),
     KIA: pt('S', 'Embu', cat='Farmer'), MUR: pt('S', 'Muranga', cat='Farmer'), CTN_: pt('S', 'Nairobi', tax_id='P051209983T'), SKY: pt('S', 'Nairobi', cur='USD', cat='Overseas', country='Kenya'), COL: pt('S', 'Nairobi', tax_id='P051772045H')}
for v in P.values():
    v['state'] = v['city']
RAV, RBE, AVO, BEA, LOC, BOX = 'Avocado Hass from Farm', 'French Beans from Farm', 'Avocado Hass Box 4 kg', 'French Beans Box 3 kg', 'Second Grade, local', 'Export Box'
AIR, COO = 'Air Freight', 'Cold Room Hire'
I = {RAV: item(RAV, None, 0, 'Kg', group='From Farm'), RBE: item(RBE, None, 0, 'Kg', group='From Farm'), AVO: item(AVO, None, 0, 'Box', group='Packed', batch=1, batches={}), BEA: item(BEA, None, 0, 'Box', group='Packed', batch=1, batches={}), LOC: item(LOC, None, 16, 'Kg', group='Packed', income='Local Sales'), BOX: item(BOX, None, 16, 'Nos', group='Packing'),
     AIR: item(AIR, None, 0, 'Kg', False, expense='Air Freight Out'), COO: item(COO, None, 16, 'Nos', False, expense='Cold Chain')}
VAT, BANK, PACK = 'VAT', 'Mlimani Bank KES', 'Packhouse Cost Taken In'
ACC = {BANK: ('Bank Accounts', 'Bank'), 'Mobile Money': ('Bank Accounts', 'Bank'), 'Packhouse Equipment': ('Fixed Assets', ''), 'VAT Refund Due': ('Loans and Advances (Assets)', ''), 'Farmer Advances': ('Loans and Advances (Assets)', ''), 'Share Capital': ('Equity', 'Equity'), 'Retained Earnings Old': ('Equity', 'Equity'), 'Export Sales': ('Direct Income', 'Income Account'), 'Local Sales': ('Direct Income', 'Income Account'),
       PACK: ('Direct Expenses', ''), 'Air Freight Out': ('Direct Expenses', ''), 'Cold Chain': ('Direct Expenses', ''), 'Packhouse Wages': ('Direct Expenses', ''), 'Quality Claims': ('Direct Expenses', ''), 'Salaries': ('Indirect Expenses', ''), 'Certificates and Audits': ('Indirect Expenses', ''), 'Office Expenses': ('Indirect Expenses', ''), 'Bank Charges': ('Indirect Expenses', '')}


def vat(by, q, buying):
    t = money(sum((a * D(r or 0) / 100 for r, a in by.items()), D(0))) if q.get('cat') not in ('Overseas', 'Farmer') else D(0)
    return {VAT: t} if t else {}


F = Firm('Mlima Fresh Exporters', 'MFE', OC, 'Nairobi', '00100', 'Cargo Road 11, Embakasi', I, P, ACC, wh='Cold Room', whs=['Receiving', 'Packing Store'], income='Export Sales', tax=vat)
F.cents = True
PIN = 'P051998230M'
CUT = day('Mon 30 Nov 2026')
EUR, GBP, USD = D('151.40'), D('174.20'), D('129.30')

# ---------------------------------------------------------------- opening
FXC = [(d_('9 Nov 2026'), 'MF/1127', VEL, D(18360), D('150.90'), 21), (d_('20 Nov 2026'), 'MF/1134', VEL, D(14280), D('151.10'), 21), (d_('16 Nov 2026'), 'MF/1131', THO, D(9720), D('173.60'), 30)]
FXS = [(d_('22 Nov 2026') - timedelta(1), 'KSC/5520', SKY, D(7350), D('129.10'), 14)]
AR = [(d_('12 Nov 2026'), 'MF/L/88', HOT, D(69600), 30)]
AP = [(d_('26 Nov 2026'), 'KIA/W47', KIA, D(412500), 7), (d_('26 Nov 2026'), 'RID/W47', MUR, D(286000), 7), (d_('17 Nov 2026'), 'SCP/2208', CTN_, D(174000), 30)]
fx_open(F, 'C', FXC)
fx_open(F, 'S', FXS)
F.open_bills('C', AR)
F.open_bills('S', AP)
yr = lambda t, n=12: (d_(t) + timedelta(n), d_(t))
I[AVO]['batches']['A-3011-RID'] = yr('30 Nov 2026', 21)
X['stock'] = F.open_stock(CUT, [(RAV, 1200, 84, {'wh': 'Receiving'}), (AVO, 260, 452, {'batch': 'A-3011-RID'}), (BOX, 7400, 46, {'wh': 'Packing Store'})])
BS = [(BANK, D(2864300)), ('Mobile Money', D(148200)), ('Cash', D(26500)), ('Packhouse Equipment', D(6420000)), ('VAT Refund Due', D(1864000)), ('Farmer Advances', D(320000)), (VAT, D(86400)), ('Share Capital', D(-1000000))]
PL = [('Export Sales', D(-98640000)), ('Local Sales', D(-2148000)), ('Cost of Goods Sold', D(54260000)), ('Air Freight Out', D(26180000)), ('Cold Chain', D(2946000)), ('Packhouse Wages', D(5120000)), ('Quality Claims', D(1874000)), (FXG, D(-312400)), ('Salaries', D(4236000)), ('Certificates and Audits', D(684000)), ('Office Expenses', D(512000)), ('Bank Charges', D(148600))]
X['profit'] = -sum(v for _, v in PL)
X['retained'] = -F.open_rest(CUT, BS + PL, plug='Retained Earnings Old')
X['open'] = F.snap(CUT, 'open')

# ---------------------------------------------------------------- week 1
TUE, WED, THU, FRI, SAT = [day(x) for x in ('Tue 1 Dec 2026', 'Wed 2 Dec 2026', 'Thu 3 Dec 2026', 'Fri 4 Dec 2026', 'Sat 5 Dec 2026')]
for b, i, t, n in (('B-0112-KIA', BEA, '1 Dec 2026', 12), ('A-0212-RID', AVO, '2 Dec 2026', 21), ('B-0412-KIA', BEA, '4 Dec 2026', 12), ('B-0812-KIA', BEA, '8 Dec 2026', 12)):
    I[i]['batches'][b] = yr(t, n)
REC = 'Receiving'


def pack(d, name, fg, boxes, raw, kilos, second, batch):
    """Grading: kilos from the farm become boxes, second grade (18 a kilo) and waste."""
    F.move(d, [(BOX, boxes)], 'Packing Store', REC)
    return F.make(d, name, fg, boxes, [(raw, kilos), (BOX, boxes)], src=REC, extra=[(PACK, boxes * (26 if fg == BEA else 31))], scrap=[(LOC, second, 18)], batch=batch)


X['f1'] = F.buy(TUE, 'KIA/W49-1', KIA, [(RBE, 3150, 112, {'wh': REC})])
X['k1'] = pack(TUE, 'Beans 1', BEA, 960, RBE, 3150, 190, 'B-0112-KIA')
X['e1'] = fx_bill(F, TUE, 'MF/1140', THO, [(BEA, 960, '8.40', {'batch': 'B-0112-KIA'})], GBP)
X['f2'] = F.buy(WED, 'RID/W49-1', MUR, [(RAV, 4600, 86, {'wh': REC})])
X['k2'] = pack(WED, 'Avocado 1', AVO, 1340, RAV, 5800, 330, 'A-0212-RID')
X['a1'] = fx_bill(F, WED, 'KSC/5561', SKY, [(AIR, 3260, '1.95')], USD)
X['r1'] = fx_pay(F, WED, 'REC Veldkade', VEL, [('MF/1127', 18360)], '151.60', BANK, [('Bank Charges', 2850)])
X['e2'] = fx_bill(F, THU, 'MF/1141', VEL, [(AVO, 260, '9.20', {'batch': 'A-3011-RID'}), (AVO, 1300, '9.20', {'batch': 'A-0212-RID'})], EUR)
F.pay(THU, KIA, 412500, 'Mobile Money' if False else BANK, [('KIA/W47', 412500)])
F.pay(THU, MUR, 286000, BANK, [('RID/W47', 286000)])
X['f3'] = F.buy(FRI, 'KIA/W49-2', KIA, [(RBE, 2600, 112, {'wh': REC})])
X['k3'] = pack(FRI, 'Beans 2', BEA, 790, RBE, 2600, 170, 'B-0412-KIA')
X['a2'] = fx_bill(F, FRI, 'KSC/5570', SKY, [(AIR, 6900, '1.90')], USD)
X['l1'] = F.sell(SAT, 'MF/L/91', HOT, [(LOC, 500, 65)])
X['e3'] = fx_bill(F, SAT, 'MF/1142', VEL, [(BEA, 790, '9.60', {'batch': 'B-0412-KIA'})], EUR)
X['week'] = F.snap(SAT, 'week')

# ---------------------------------------------------------------- hypercare
X['cn'] = fx_bill(F, day('Tue 8 Dec 2026'), 'MF/1141-CN', VEL, [(AIR, 1, '1076.40', {'acct': 'Quality Claims'})], EUR) if False else None
CL = D('1076.40')
b = F.doc['MF/1141']
v = money(CL * EUR)
F._post(day('Tue 8 Dec 2026'), 'MF/1141-CN', [('Debtors EUR', -v, VEL), ('Export Sales', v)])
b['left'] -= CL
F._op('custom', kind='price cut', d=day('Tue 8 Dec 2026'), lines=(), kw=dict(name='MF/1141-CN', bill='MF/1141', party=VEL, fc=CL, rate=EUR, per_box='0.69'))
X['cut'] = dict(fc=CL, base=v)
X['r2'] = fx_pay(F, day('Wed 9 Dec 2026'), 'REC Thornbury', THO, [('MF/1131', 9720)], '174.90', BANK, [('Bank Charges', 2600)])
X['ps'] = fx_pay(F, day('Thu 10 Dec 2026'), 'PAY Sky', SKY, [('KSC/5520', 7350)], '129.60', BANK, [('Bank Charges', 1200)])
X['c1'] = F.buy(day('Thu 10 Dec 2026'), 'RCC/771', COL, [(COO, 1, 86000)])
END = day('Fri 11 Dec 2026')
X['end'] = F.snap(END, 'end')
X['fc_left'] = {b: (F.doc[b]['party'], F.doc[b]['left']) for b in ('MF/1134', 'MF/1140', 'MF/1141', 'MF/1142')}
X['fxg'] = F.L.move(FXG, TUE, END)

# ================================================================ client files
fl = [['#Receiving book of the packhouse, week 49 (Wanjiru)'], [], ['#Date', 'Group', 'Product', 'Crates', 'Kilos', 'Last spray', 'Remark'], ['1 Dec', KIA, 'Beans', 175, 3150, '20 Nov', ''], ['2 Dec', MUR, 'Avocado', '', 4600, '28 Oct', ''], ['4 Dec', KIA, 'Beans', '144 + 8 kg', '', '24 Nov', 'scale off, crates counted'], ['5 Dec', KIA, 'Beans', 80, 1440, '3 Dec', 'plot 14']]
X['crate'] = 18
assert 175 * 18 == 3150 and 144 * 18 + 8 == 2600
us = lambda d: f'{d:%d/%m/%Y}'
oi = [['#Date', 'No', 'Name', 'Currency', 'Open Balance', 'In KES (QuickBooks)', 'Days']] + [[us(r[0]), r[1], r[2], P[r[2]]['cur'], r[3], money(r[3] * r[4]), r[5]] for r in FXC] + [[us(d), b, n, 'KES', a, a, c] for d, b, n, a, c in AR] + [[us(r[0]), r[1], r[2], 'USD', -r[3], -money(r[3] * r[4]), r[5]] for r in FXS] + [[us(d), b, n, 'KES', -a, -a, c] for d, b, n, a, c in AP]
st = [['#Item', 'Place', 'Lot', 'On Hand', 'Unit', 'Cost', 'Value']]
for o in F.ops:
    if o['op'] == 'open_stock':
        st += [[l[0], F._o(l).get('wh', F.wh), F._o(l).get('batch', ''), l[1], I[l[0]]['uom'], l[2], D(l[1]) * D(l[2])] for l in o['lines']]
st.append(['#Total', '', '', '', '', '', X['stock']])
tb0 = X['open']['tb']
qb = [('Accounts Receivable', tb0['Debtors'] + tb0['Debtors EUR'] + tb0['Debtors GBP']), ('Accounts Payable', tb0['Creditors'] + tb0['Creditors USD']), ('Inventory Asset', X['stock'])] + BS + PL + [('Retained Earnings', -X['retained'])]
assert not sum(D(v) for _, v in qb)
X['qb_total'] = sum(D(v) for _, v in qb if D(v) > 0)
tb_ = [['#Account', 'Debit', 'Credit']] + [[a, v if v > 0 else '', -v if v < 0 else ''] for a, v in qb] + [['#TOTAL', X['qb_total'], X['qb_total']]]
pl = [['#Name', 'Kind', 'Town', 'Country', 'KRA PIN', 'Currency']] + [[n, 'Customer' if q['kind'] == 'C' else 'Supplier', q['city'], q.get('country', 'Kenya'), q.get('tax_id', 'group of farmers, no PIN on the slip' if q.get('cat') == 'Farmer' else ''), q.get('cur', 'KES')] for n, q in P.items()]
sheet(os.path.join(OUT, 'QuickBooks export.xlsx'), {'Trial Balance': tb_, 'Open items': oi, 'Stock': st, 'Names': pl})
sheet(os.path.join(OUT, 'Receiving book week 49.xlsx'), {'Receiving': fl})
for nm_, r in (('qb-trial-balance', tb_), ('qb-open-items', oi), ('qb-stock', st), ('qb-names', pl), ('receiving-book', fl)):
    write_csv(os.path.join(OUT, f'imp-35-{nm_}.csv'), plain(r))

if __name__ == '__main__':
    print({k: str(v) if isinstance(v, Decimal) else v for k, v in X.items() if k not in ('open', 'week', 'end') and not (isinstance(v, dict) and 'avg' in v)})
    print({k: (str(X[k]['fc']), str(X[k]['total']), str(X[k].get('cost'))) for k in ('e1', 'e2', 'e3', 'a1', 'a2')}, {k: str(X[k]['total']) for k in ('f1', 'f2', 'f3', 'l1', 'c1')})
    n = {k: X[k] for k in ('stock', 'profit', 'qb_total', 'fxg')}
    n.update({f'{k} total': X[k]['total'] for k in ('e1', 'e2', 'e3', 'a1', 'a2', 'f1', 'f2', 'f3', 'l1', 'c1')})
    for s in ('open', 'week', 'end'):
        n.update(nums(s, X[s]))
    check_notes(('imp-35-mlima-coach-notes.md', n), ('imp-35-mlima-client-pack.md', {}))
