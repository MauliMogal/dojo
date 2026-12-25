"""Build the client files and the expected numbers for IMP-39 Lautan Biru Seafood Trading.

Penang: frozen lots, three currencies, one product with two names, and a freezer that stops at night.
All companies, people, tax numbers, exchange rates and figures are fictional practice data.
Run: python3 imp-39-build.py            (writes files/ and prints the expected numbers)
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
MER, HAR, GUR, NAS = 'Merrylion Seafood Pte Ltd', 'Harbourfragrance Trading Ltd', 'Gurneyside Hotel Sdn Bhd', 'Kedai Laut Mak Jah'
CAM, BOA, PAC, LOR = 'Camauwind Seafood JSC', 'Teluk Kumbar Boat Owners', 'Kotakmas Packaging Sdn Bhd', 'Sejukcepat Cold Transport'
pt = lambda k, city, **kw: party(k, OC, city, '11900', **kw)
P = {MER: pt('C', 'Singapore', cur='SGD', country='Singapore'), HAR: pt('C', 'Hong Kong', cur='USD', country='Hong Kong'), GUR: pt('C', 'George Town', tax_id='C20881934050'), NAS: pt('C', 'Bayan Lepas', tax_id=''),
     CAM: pt('S', 'Ca Mau', cur='USD', country='Vietnam'), BOA: pt('S', 'Teluk Kumbar'), PAC: pt('S', 'Bukit Mertajam', tax_id='C11200873060'), LOR: pt('S', 'Butterworth', tax_id='C24910022080')}
for v in P.values():
    v['state'] = v['city']
TIG, SQW, SQC, GRO, HEA, BOX = 'Tiger Prawn 16/20 frozen', 'Squid whole, fresh', 'Squid cleaned, frozen', 'Grouper Fillet frozen', 'Squid Heads frozen', 'Foam Box'
LOG, LC = 'Cold Transport', 'Import Cost Clearing'
b_ = lambda n, p: item(n, None, 0, 'Kg', price=p, group='Frozen', batch=1, batches={})
I = {TIG: b_(TIG, 52), SQW: item(SQW, None, 0, 'Kg', group='Fresh'), SQC: b_(SQC, 34), GRO: b_(GRO, 68), HEA: item(HEA, None, 0, 'Kg', group='Fresh'), BOX: item(BOX, None, 0, 'Nos', group='Packing'), LOG: item(LOG, None, 0, 'Nos', False, expense=LC)}
BANK, HAND = 'Pulau Bank MYR', 'Cleaning Cost Taken In'
ACC = {BANK: ('Bank Accounts', 'Bank'), 'Freezers and Van': ('Fixed Assets', ''), 'Deposits': ('Loans and Advances (Assets)', ''), 'Share Capital': ('Equity', 'Equity'), 'Retained Profit Old': ('Equity', 'Equity'), 'Freezer Loan': ('Loans (Liabilities)', ''), 'Amount due to Director': ('Loans (Liabilities)', ''), HAND: ('Direct Expenses', ''), LC: ('Direct Expenses', ''), 'Lost and Spoiled Goods': ('Direct Expenses', ''),
       'Packing Used': ('Direct Expenses', ''), 'Electricity': ('Direct Expenses', ''), 'Wages': ('Direct Expenses', ''), 'Salaries': ('Indirect Expenses', ''), 'Office Expenses': ('Indirect Expenses', ''), 'Bank Charges': ('Indirect Expenses', '')}
F = Firm('Lautan Biru Seafood Trading', 'LBS', OC, 'Penang', '11900', 'Lot 23, Jalan Batu Maung', I, P, ACC, wh='Cold Store 1', whs=['Cold Store 2', 'Fresh Hall', 'On Hold'], tax=lambda by, q, buying: {})
F.cents = True
CUT = day('Mon 30 Nov 2026')
SGD, USD = D('3.32'), D('4.24')

# ---------------------------------------------------------------- opening
FXC = [(d_('2 Nov 2026'), 'LB-0918', MER, D(14850), D('3.30'), 30), (d_('16 Nov 2026'), 'LB-0941', MER, D(9720), D('3.31'), 30), (d_('11 Nov 2026'), 'LB-0933', HAR, D(18400), D('4.26'), 45)]
FXS = [(d_('6 Nov 2026'), 'CM-26-319', CAM, D(12600), D('4.27'), 45)]
AR = [(d_('20 Nov 2026'), 'LB-0948', GUR, D('6120'), 30), (d_('25 Nov 2026'), 'LB-0953', NAS, D('1386'), 14)]
AP = [(d_('27 Nov 2026'), 'TK-48', BOA, D('8940'), 7), (d_('12 Nov 2026'), 'KM-3307', PAC, D('1740'), 30)]
fx_open(F, 'C', FXC)
fx_open(F, 'S', FXS)
F.open_bills('C', AR)
F.open_bills('S', AP)
B0 = {'TP-2608': (TIG, '18 Aug 2026', 540), 'TP-2610': (TIG, '12 Oct 2026', 540), 'SQ-2611': (SQC, '9 Nov 2026', 365), 'GR-2512': (GRO, '14 Dec 2025', 365), 'GR-2609': (GRO, '21 Sep 2026', 365)}
for b, (i, t, n) in B0.items():
    I[i]['batches'][b] = (d_(t) + timedelta(n), d_(t))
CS2 = 'Cold Store 2'
X['stock'] = F.open_stock(CUT, [(TIG, 640, '33.40', {'batch': 'TP-2608', 'wh': CS2}), (TIG, 1120, '34.10', {'batch': 'TP-2610'}), (SQC, 380, '21.60', {'batch': 'SQ-2611'}), (GRO, 42, '41', {'batch': 'GR-2512'}), (GRO, 290, '43.50', {'batch': 'GR-2609'}), (BOX, 860, '4.20', {'wh': 'Fresh Hall'})])
BS = [(BANK, D(64280)), ('Cash', D(4150)), ('Freezers and Van', D(386000)), ('Deposits', D(12000)), ('Freezer Loan', D(-142000)), ('Amount due to Director', D(-60000)), ('Share Capital', D(-100000))]
PL = [('Sales', D(-6284500)), ('Cost of Goods Sold', D(5128300)), (FXG, D(8420)), ('Packing Used', D(61400)), ('Electricity', D(148600)), ('Wages', D(312000)), ('Lost and Spoiled Goods', D(38900)), ('Salaries', D(264000)), ('Office Expenses', D(41700)), ('Bank Charges', D(9180))]
X['profit'] = -sum(v for _, v in PL)
X['old'] = -F.open_rest(CUT, BS + PL, plug='Retained Profit Old')
X['open'] = F.snap(CUT, 'open')

# ---------------------------------------------------------------- week 1
TUE, WED, THU, FRI, SAT = [day(x) for x in ('Tue 1 Dec 2026', 'Wed 2 Dec 2026', 'Thu 3 Dec 2026', 'Fri 4 Dec 2026', 'Sat 5 Dec 2026')]
FH = 'Fresh Hall'
I[SQC]['batches']['SQ-2612'] = (d_('1 Dec 2026') + timedelta(365), d_('1 Dec 2026'))
I[TIG]['batches']['CMV-5521'] = (d_('30 Apr 2028'), d_('6 Nov 2026'))
X['b1'] = F.buy(TUE, 'TK-49', BOA, [(SQW, 620, '14.80', {'wh': FH})])
X['m1'] = F.make(TUE, 'Squid cleaned', SQC, 446, [(SQW, 620)], src=FH, extra=[(HAND, 1160)], scrap=[(HEA, 58, 3, FH)], batch='SQ-2612')
X['s1'] = fx_bill(F, WED, 'LB-0961', MER, [(TIG, 400, '19.80', {'batch': 'TP-2608', 'wh': CS2}), (SQC, 380, '12.60', {'batch': 'SQ-2611'})], SGD)
X['c1'] = F.issue(WED, [(BOX, 78)], 'Packing Used', wh=FH)
X['i1'] = fx_bill(F, THU, 'CM-26-344', CAM, [(TIG, 1500, '7.60', {'batch': 'CMV-5521'})], USD)
X['f1'] = F.buy(THU, 'SC-1190', LOR, [(LOG, 1, 2850)])
X['lc'] = landed(F, THU, 'CM-26-344', [(TIG, 1500, X['i1']['total'], 'CMV-5521')], [(LC, 2850)])[TIG]
X['s2'] = F.sell(FRI, 'LB-0962', GUR, [(GRO, 60, 68, {'batch': 'GR-2609'}), (TIG, 80, 52, {'batch': 'TP-2610'})])
F.pay(FRI, BOA, 8940, BANK, [('TK-48', 8940)])
X['r1'] = fx_pay(F, SAT, 'REC Merrylion', MER, [('LB-0918', 14850)], '3.325', BANK, [('Bank Charges', 45)])
X['s3'] = F.sell(SAT, 'LB-0963', NAS, [(HEA, 58, '6.50', {'wh': FH}), (SQC, 24, 36, {'batch': 'SQ-2612'})])
X['week'] = F.snap(SAT, 'week')

# ---------------------------------------------------------------- hypercare: the night of Cold Store 2
MON = day('Mon 7 Dec 2026')
F.move(MON, [(TIG, 240, 'TP-2608')], CS2, 'On Hold')
X['hold'] = F.value('On Hold')
X['loss'] = F.issue(day('Tue 8 Dec 2026'), [(TIG, 90, 'TP-2608')], 'Lost and Spoiled Goods', 'On Hold')
F.move(day('Tue 8 Dec 2026'), [(TIG, 150, 'TP-2608')], 'On Hold', 'Cold Store 1')
X['s4'] = F.sell(day('Wed 9 Dec 2026'), 'LB-0964', NAS, [(TIG, 150, 30, {'batch': 'TP-2608', 'wh': 'Cold Store 1'})])
X['old_gro'] = F.issue(day('Wed 9 Dec 2026'), [(GRO, 42, 'GR-2512')], 'Lost and Spoiled Goods') if False else D(42) * 41
X['s5'] = F.sell(day('Thu 10 Dec 2026'), 'LB-0965', GUR, [(GRO, 42, 45, {'batch': 'GR-2512'})])
X['p1'] = fx_pay(F, day('Thu 10 Dec 2026'), 'PAY Camauwind', CAM, [('CM-26-319', 12600)], '4.235', BANK, [('Bank Charges', 60)])
X['r2'] = fx_pay(F, day('Fri 11 Dec 2026'), 'REC Harbour', HAR, [('LB-0933', 18400)], '4.225', BANK, [('Bank Charges', 80)])
END = day('Fri 11 Dec 2026')
X['end'] = F.snap(END, 'end')
X['fxg'] = F.L.move(FXG, TUE, END)

# ================================================================ client files
MAL = {TIG: 'Udang Harimau 16/20', SQC: 'Sotong bersih', GRO: 'Kerapu filet', BOX: 'Kotak foam'}
dm = lambda d: f'{d:%d-%m-%y}'
st = [['#Stok 30.11 (Azlan)'], [], ['#Barang / Item', 'Lot', 'Tarikh / frozen on', 'Bilik / Room', 'Qty', 'Unit', 'Cost RM', 'Value RM'],
      [TIG, 'TP-2610', dm(d_('12 Oct 2026')), 'Cold Store 1', 700, 'kg', '34.10', 700 * D('34.10')], [MAL[TIG], 'TP2610', dm(d_('12 Oct 2026')), 'CS1', 42, 'ctn', '341.00', 42 * 341], [MAL[TIG], 'TP-2608', dm(d_('18 Aug 2026')), 'CS2', 640, 'kg', '33.40', 640 * D('33.40')],
      [MAL[SQC], 'SQ-2611', dm(d_('9 Nov 2026')), 'CS1', 380, 'kg', '21.60', 380 * D('21.60')], [GRO, 'GR-2609', dm(d_('21 Sep 2026')), 'CS1', 290, 'kg', '43.50', 290 * D('43.50')], [MAL[GRO], 'GR-2512', dm(d_('14 Dec 2025')), 'CS1', 42, 'kg', '41.00', 42 * 41], [MAL[BOX], '', '', 'Fresh Hall', 860, 'pcs', '4.20', 860 * D('4.20')]]
assert sum(D(r[7]) for r in st[3:]) == X['stock'], (sum(D(r[7]) for r in st[3:]), X['stock'])
st.append(['#Total', '', '', '', '', '', '', X['stock']])
iv = [['#Invoices and bills not paid (Siew Ling)'], [], ['#Date', 'No', 'Name', 'Currency', 'Amount', 'Rate used', 'RM', 'Days', '']] + [[dm(r[0]), r[1], r[2], P[r[2]]['cur'], r[3], r[4], money(r[3] * r[4]), r[5], 'they owe'] for r in FXC] + [[dm(d), b, n, 'RM', a, '', a, c, 'they owe'] for d, b, n, a, c in AR] + [[dm(r[0]), r[1], r[2], 'USD', r[3], r[4], money(r[3] * r[4]), r[5], 'we owe'] for r in FXS] + [[dm(d), b, n, 'RM', a, '', a, c, 'we owe'] for d, b, n, a, c in AP]
tb0 = X['open']['tb']
tl = [('Trade debtors', sum(v for k, v in tb0.items() if k.startswith('Debtors'))), ('Trade creditors', sum(v for k, v in tb0.items() if k.startswith('Creditors'))), ('Stock', X['stock'])] + BS + PL + [('Retained profit', -X['old'])]
assert not sum(D(v) for _, v in tl)
X['tb_total'] = sum(D(v) for _, v in tl if v > 0)
tal = [['#Trial balance from the accountant, 1 January to 30 November 2026 (RM)'], [], ['#Account', 'Debit', 'Credit']] + [[a, v if v > 0 else '', -v if v < 0 else ''] for a, v in tl] + [['#Total', X['tb_total'], X['tb_total']]]
nm = [['#Name', 'Kind', 'Town', 'Country', 'Tax number (TIN)', 'Currency']] + [[n, 'Customer' if q['kind'] == 'C' else 'Supplier', q['city'], q.get('country', 'Malaysia'), q.get('tax_id', ''), q.get('cur', 'MYR')] for n, q in P.items()] + [['MERRY LION S/FOOD', 'Customer', 'S\'pore', 'Singapore', '', 'SGD']]
tp = [['#Temperature log, Cold Store 2 (degrees C)'], [], ['#Date', 'Time', 'Reading'], ['6-Dec', '20:00', '-19'], ['7-Dec', '00:00', '-12'], ['7-Dec', '04:00', '-5'], ['7-Dec', '07:30', '-6'], ['7-Dec', '10:00', '-15'], ['7-Dec', '12:00', '-19']]
sheet(os.path.join(OUT, 'Stock and invoices 30 November.xlsx'), {'Stok': st, 'Invoices': iv, 'Trial balance': tal, 'Names': nm})
sheet(os.path.join(OUT, 'Temperature log.xlsx'), {'Cold Store 2': tp})
for nm_, r in (('stock', st), ('invoices', iv), ('trial-balance', tal), ('names', nm)):
    write_csv(os.path.join(OUT, f'imp-39-{nm_}.csv'), plain(r))

if __name__ == '__main__':
    print({k: str(v) if isinstance(v, Decimal) else v for k, v in X.items() if k not in ('open', 'week', 'end') and not (isinstance(v, dict) and 'avg' in v)})
    print({k: (str(X[k].get('fc')), str(X[k]['total'])) for k in ('s1', 'i1', 's2', 's3', 's4', 's5', 'b1', 'f1')})
    n = {k: X[k] for k in ('stock', 'profit', 'old', 'tb_total', 'hold', 'loss', 'fxg')}
    n.update({f'{k} total': X[k]['total'] for k in ('s1', 'i1', 's2', 's3', 's4', 's5', 'b1', 'f1')})
    for s in ('open', 'week', 'end'):
        n.update(nums(s, X[s]))
    check_notes(('imp-39-lautan-coach-notes.md', n), ('imp-39-lautan-client-pack.md', {}))
