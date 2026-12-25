"""Build the client files and the expected numbers for IMP-32 Sahil Crest General Trading.

Dubai: dirham books, dollar suppliers, VAT, landed cost, dates written the American way, and a tax question that isn't ours to answer.
All companies, people, tax numbers and figures are fictional practice data. The layout of the exports is our guess at QuickBooks.
Run: python3 imp-32-build.py            (writes files/ and prints the expected numbers)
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
d_ = lambda t: datetime.strptime(t, '%d %b %Y').date()
OC = 'Other Countries'
MAR, DEI, SHJ, MUS, JEB = 'Marsa Bridgeway Contracting LLC', 'Deira Lampworks Trading LLC', 'Fixwell Corner Hardware LLC', 'Muscat Harbourline SPC', 'Crestline Storage FZE'
NIN, YIW, CAB, FRE, CUS = 'Ningbo Brightharbour Lighting Co', 'Yiwu Toolspring Import and Export', 'Ras Cablekite Industries LLC', 'Creekside Freight Services LLC', 'Customs'
pt = lambda k, city, em, trn, **kw: party(k, OC, city, '00000', tax_id=trn, emirate=em, **kw)
P = {MAR: pt('C', 'Dubai', 'Dubai', '100482215500003'), DEI: pt('C', 'Dubai', 'Dubai', '100519937700003'), SHJ: pt('C', 'Sharjah', 'Sharjah', '100377120400003'), MUS: pt('C', 'Muscat', '', '', cat='Export', country='Oman'), JEB: pt('C', 'Dubai', 'Dubai', '100660284100003'),
     NIN: pt('S', 'Ningbo', '', '', cur='USD', cat='Overseas', country='China'), YIW: pt('S', 'Yiwu', '', '', cur='USD', cat='Overseas', country='China'), CAB: pt('S', 'Ras Al Khaimah', 'Ras Al Khaimah', '100298846600003'), FRE: pt('S', 'Dubai', 'Dubai', '100745513900003')}
for v in P.values():
    v['state'] = v['emirate'] or v['city']
PAN, DOW, DRI, GRI, TIE, STR = 'LED Panel 60x60 40W', 'LED Downlight 12W', 'Cordless Drill 18V', 'Angle Grinder 115 mm', 'Cable Tie Bag 300 mm', 'LED Strip Roll 5 m'
FRB, LDC = 'Freight and Clearing Bill', 'Landed Cost Clearing'
I = {PAN: item(PAN, None, 5, 'Nos', price=78), DOW: item(DOW, None, 5, 'Nos', price='16.50'), DRI: item(DRI, None, 5, 'Nos', price=265), GRI: item(GRI, None, 5, 'Nos', price=142), TIE: item(TIE, None, 5, 'Nos', price='9.50'), STR: item(STR, None, 5, 'Nos', price=34),
     FRB: item(FRB, None, 5, 'Nos', False, expense=LDC)}
VAT = 'VAT 5%'
BANK, BUSD = 'Khorika Bank AED', 'Khorika Bank USD'
ACC = {BANK: ('Bank Accounts', 'Bank'), 'Delivery Van': ('Fixed Assets', ''), 'Shop Deposit': ('Loans and Advances (Assets)', ''), 'Capital: Farid Rahmani': ('Equity', 'Equity'), 'Drawings: Farid Rahmani': ('Equity', 'Equity'), LDC: ('Direct Expenses', ''), 'Salaries': ('Indirect Expenses', ''), 'Shop and Warehouse Rent': ('Indirect Expenses', ''),
       'Trade Licence and Visas': ('Indirect Expenses', ''), 'Delivery Cost': ('Indirect Expenses', ''), 'Office Expenses': ('Indirect Expenses', ''), 'Customs Duty Paid Cash': ('Indirect Expenses', '')}


def vat(by, q, buying):
    t = money(sum((a * D(r or 0) / 100 for r, a in by.items()), D(0))) if q.get('cat') not in ('Export', 'Overseas') else D(0)
    return {VAT: t} if t else {}


F = Firm('Sahil Crest General Trading', 'SCG', OC, 'Dubai', '00000', 'Warehouse 14, Al Quoz 3', I, P, ACC, wh='Al Quoz Warehouse', whs=['Deira Shop'], tax=vat)
F.cents = True
TRN = '100913357200003'
WAR, SHOP = 'Al Quoz Warehouse', 'Deira Shop'
CUT = day('Mon 30 Nov 2026')
PEG = D('3.6725')

# ---------------------------------------------------------------- opening
AR = [(d_('5 Oct 2026'), 'SC-1182', MAR, D('41580'), 45), (d_('11 Nov 2026'), 'SC-1240', MAR, D('26932.50'), 45), (d_('3 Nov 2026'), 'SC-1228', DEI, D('18564'), 30), (d_('12 Oct 2026'), 'SC-1190', SHJ, D('7350'), 30), (d_('24 Nov 2026'), 'SC-1259', MUS, D('32400'), 30)]
APU = [(d_('8 Oct 2026'), 'NB-26-771', NIN, D(18400), PEG, 60), (d_('12 Nov 2026'), 'YT-4410', YIW, D(9650), PEG, 60)]
AP = [(d_('9 Nov 2026'), 'RC/2207', CAB, D('8872.50'), 30), (d_('20 Nov 2026'), 'CFS-884', FRE, D('5460'), 15)]
F.open_bills('C', AR)
fx_open(F, 'S', APU)
F.open_bills('S', AP)
X['stock'] = F.open_stock(CUT, [(PAN, 820, 46), (DOW, 3150, '8.20'), (DRI, 96, 171), (GRI, 140, 88), (TIE, 1900, '4.60'), (STR, 640, '17.50'), (PAN, 40, 46, {'wh': SHOP}), (DOW, 210, '8.20', {'wh': SHOP}), (DRI, 9, 171, {'wh': SHOP})])
BS = [(BANK, 148260), ('Cash', 6140), ('Delivery Van', 61500), ('Shop Deposit', 25000), (VAT, '-11842.60'), ('Drawings: Farid Rahmani', 96000)]
PL = [('Sales', '-2184300'), ('Cost of Goods Sold', 1312600), ('Salaries', 286000), ('Shop and Warehouse Rent', 178500), ('Trade Licence and Visas', 41200), ('Delivery Cost', 33750), ('Office Expenses', 27430)]
BS, PL = [(a, D(v)) for a, v in BS], [(a, D(v)) for a, v in PL]
X['profit'] = -sum(v for _, v in PL)
X['capital'] = -F.open_rest(CUT, BS + PL, plug='Capital: Farid Rahmani')
X['open'] = F.snap(CUT, 'open')

# ---------------------------------------------------------------- week 1 (2 and 3 December are the national holiday)
TUE, FRI, MON, T8, W9 = [day(x) for x in ('Tue 1 Dec 2026', 'Fri 4 Dec 2026', 'Mon 7 Dec 2026', 'Tue 8 Dec 2026', 'Wed 9 Dec 2026')]
X['s1'] = F.sell(TUE, 'SC-1261', MAR, [(PAN, 240, 78), (DOW, 600, '16.50')])
X['r1'] = F.receive(TUE, DEI, 18564, BANK, [('SC-1228', 18564)])
X['p1'] = fx_bill(F, FRI, 'NB-26-802', NIN, [(PAN, 1000, '12.40'), (DOW, 2000, '2.15')], PEG)
X['f1'] = F.buy(FRI, 'CFS-901', FRE, [(FRB, 1, 6800)])
DUTY = money(X['p1']['total'] * D('0.05'))
X['duty'] = DUTY
F.journal(FRI, 'Customs duty', [(LDC, DUTY), (BANK, -DUTY)])
X['lc'] = landed(F, FRI, 'NB-26-802', [(PAN, 1000, money(D(12400) * PEG)), (DOW, 2000, money(D(4300) * PEG))], [(LDC, 6800 + DUTY)])
X['lcv'] = 6800 + DUTY
X['s2'] = F.sell(MON, 'SC-1262', MUS, [(DRI, 40, 252), (GRI, 60, 135)])
X['pn'] = fx_pay(F, MON, 'PAY Ningbo', NIN, [('NB-26-771', 18400)], '3.6750', BANK, [('Office Expenses', 95)])
F.move(MON, [(PAN, 60), (STR, 80)], WAR, SHOP)
X['s3'] = F.sell(MON, 'SC-1263', SHJ, [(TIE, 400, '9.50'), (STR, 60, 34, {'wh': SHOP})])
P[JEB]['cat'] = 'Export'  # the answer of the tax agent for this one delivery
X['s4'] = F.sell(T8, 'SC-1264', JEB, [(PAN, 300, 74)])
X['s5'] = F.sell(W9, 'SC-1265', DEI, [(DOW, 900, '15.80')])
X['week'] = F.snap(W9, 'week')

# ---------------------------------------------------------------- hypercare
X['cn'] = F.sell(day('Thu 10 Dec 2026'), 'SC-1261-CN', MAR, [(PAN, 12, 78)], ret='SC-1261')
F.receive(day('Mon 14 Dec 2026'), MUS, 32400, BANK, [('SC-1259', 32400)])
F.journal(day('Mon 14 Dec 2026'), 'VAT', [(VAT, D('11842.60')), (BANK, -D('11842.60'))])
X['p2'] = F.buy(day('Tue 15 Dec 2026'), 'RC/2291', CAB, [(TIE, 1000, '4.80')])
END = day('Wed 16 Dec 2026')
X['end'] = F.snap(END, 'end')
sv = [X[k] for k in ('s1', 's3', 's5')]
X['out'] = sum(s['tax'].get(VAT, D(0)) for s in sv) - X['cn']['tax'][VAT]
X['inp'] = X['f1']['tax'][VAT] + X['p2']['tax'][VAT]
X['imp'] = money((X['p1']['total'] + DUTY) * D('0.05'))

# ================================================================ client files (dates the American way)
us = lambda d: f'{d:%m/%d/%Y}'
P[JEB]['cat'] = ''
badtrn = P[SHJ]['tax_id'][:-1]
cl = [['#Customer', 'City', 'Country', 'TRN', 'Terms', 'Type']] + [[n, q['city'], q.get('country', 'United Arab Emirates'), badtrn if n == SHJ else q['tax_id'], 'Net 45' if n == MAR else 'Net 30', 'Free zone' if n == JEB else ''] for n, q in P.items() if q['kind'] == 'C'] + [['Deira Lamp Works', 'Dubai', 'United Arab Emirates', P[DEI]['tax_id'], 'Net 30', '']]
vl = [['#Vendor', 'City', 'Country', 'TRN', 'Currency']] + [[n, q['city'], q.get('country', 'United Arab Emirates'), q['tax_id'], q.get('cur', 'AED')] for n, q in P.items() if q['kind'] == 'S']
oi = [['#Date', 'Num', 'Name', 'Due Date', 'Open Balance (AED)', 'Type']] + [[us(d), b, 'Deira Lamp Works' if b == 'SC-1228' else n, us(d + timedelta(c)), a, 'Invoice'] for d, b, n, a, c in AR] + [[us(r[0]), r[1], r[2], us(r[0] + timedelta(r[5])), -money(r[3] * r[4]), 'Bill'] for r in APU] + [[us(d), b, n, us(d + timedelta(c)), -a, 'Bill'] for d, b, n, a, c in AP]
st = [['#Item', 'Place', 'On Hand', 'Avg Cost', 'Asset Value']]
for o in F.ops:
    if o['op'] == 'open_stock':
        st += [[l[0], F._o(l).get('wh', F.wh), l[1], D(l[2]), money(D(l[1]) * D(l[2]))] for l in o['lines']]
st.append(['#Total', '', '', '', X['stock']])
fxs = sum(money(r[3] * r[4]) for r in APU)
MAP = {VAT: 'VAT Payable', 'Drawings: Farid Rahmani': 'Owner Draws'}
qb = [('Accounts Receivable', sum(r[3] for r in AR)), ('Inventory Asset', X['stock']), ('Accounts Payable', -fxs - sum(r[3] for r in AP))] + [(MAP.get(a, a), D(v) - (1870 if a == 'Office Expenses' else 0)) for a, v in BS + PL]
qb += [('Opening Balance Equity', D('-84250')), ("Owner's Equity", -X['capital'] + 84250), ('Uncategorized Expense', D('1870'))]
assert not sum(D(v) for _, v in qb), sum(D(v) for _, v in qb)
X['qb_total'] = sum(D(v) for _, v in qb if D(v) > 0)
tb_ = [['#Account', 'Debit', 'Credit']] + [[a, v if v > 0 else '', -v if v < 0 else ''] for a, v in qb] + [['#TOTAL', X['qb_total'], X['qb_total']]]
sheet(os.path.join(OUT, 'QuickBooks export.xlsx'), {'Customers': cl, 'Vendors': vl, 'Open invoices and bills': oi, 'Inventory': st, 'Trial Balance': tb_})
for nm_, r in (('qb-customers', cl), ('qb-vendors', vl), ('qb-open-invoices-and-bills', oi), ('qb-inventory', st), ('qb-trial-balance', tb_)):
    write_csv(os.path.join(OUT, f'imp-32-{nm_}.csv'), plain(r))
P[JEB]['cat'] = 'Export'

if __name__ == '__main__':
    print({k: str(v) if isinstance(v, Decimal) else v for k, v in X.items() if k not in ('open', 'week', 'end') and not (isinstance(v, dict) and 'avg' in v)})
    print({k: str(X[k]['total']) for k in ('s1', 's2', 's3', 's4', 's5', 'cn', 'p1', 'p2', 'f1')})
    n = {k: X[k] for k in ('stock', 'profit', 'capital', 'qb_total', 'duty', 'lcv', 'out', 'inp', 'imp')}
    n.update({f'{k} total': X[k]['total'] for k in ('s1', 's2', 's3', 's4', 's5', 'cn', 'p1', 'p2', 'f1')})
    for s in ('open', 'week', 'end'):
        n.update(nums(s, X[s]))
    check_notes(('imp-32-sahil-coach-notes.md', n), ('imp-32-sahil-client-pack.md', {}))
