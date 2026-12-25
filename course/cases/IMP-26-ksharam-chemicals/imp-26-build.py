"""Build the client files and the expected numbers for IMP-26 Ksharam Specialty Chemicals.

Batches that a laboratory must pass, a second product, work on a customer's own material, and one bad batch that is already on the road.
Product names are neutral on purpose. All companies, people, GSTINs, recipes and figures are fictional practice data.
Run: python3 imp-26-build.py            (writes files/ and prints the expected numbers)
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'scripts'))
from caselib import *  # noqa: E402,F403

OUT = outdir()
X = {}
GJ, MH, DN, TN = 'Gujarat', 'Maharashtra', 'Dadra and Nagar Haveli and Daman and Diu', 'Tamil Nadu'
d_ = lambda t: datetime.strptime(t, '%d %b %Y').date()
UDH, ICH, ERO, SIL = 'Udhnavika Textiles', 'Ichalika Processors', 'Bhavanika Dyeing Mills', 'Silvassika Colours LLP'
OLE, SOL, ADD, DRU = 'Olevarika Oleo Ltd', 'Dahejika Solvents Pvt Ltd', 'Additika Labs', 'Pardika Drums'
P = {UDH: party('C', GJ, 'Surat', '394210', 'AAGFU3318K'), ICH: party('C', MH, 'Ichalkaranji', '416115', 'ABJFI2290P'), ERO: party('C', TN, 'Erode', '638001', 'AACFB7741R'), SIL: party('C', DN, 'Silvassa', '396230', 'AALFS9032T'),
     OLE: party('S', GJ, 'Ankleshwar', '393002', 'AABCO1186L'), SOL: party('S', GJ, 'Bharuch', '392130', 'AAFCD6603G'), ADD: party('S', MH, 'Thane', '400604', 'AMXPA5528J'), DRU: party('S', GJ, 'Vapi', '396195', 'BRTPD4417N')}
F18, A7, S3, P2, DR, KS, CI, RS = 'Fatty Base F-18', 'Amine Blend A-7', 'Solvent S-3', 'Additive P-2', 'HDPE Drum 50 kg', 'Softener KS-40', 'Inhibitor CI-12', 'Recovered Solvent'
CP, CB, BL = 'Customer Powder SC-9', 'Blended Powder SC-9B', 'Blending Charges'
I = {F18: item(F18, '15180039', 18, 'Kg', group='Raw Material'), A7: item(A7, '38249900', 18, 'Kg', group='Raw Material'), S3: item(S3, '38140010', 18, 'Kg', group='Raw Material'), P2: item(P2, '38249900', 18, 'Kg', group='Raw Material'), DR: item(DR, '39239090', 18, 'Nos', group='Packing'),
     KS: item(KS, '38099190', 18, 'Kg', price=168, group='Finished Goods', batch=1, batches={}), CI: item(CI, '38249900', 18, 'Kg', price=312, group='Finished Goods', batch=1, batches={}), RS: item(RS, '38140010', 18, 'Kg', group='By-Products', income='By-Product Sales'), BL: item(BL, '998898', 18, 'Kg', False, income='Job Work Income'),
     CP: item(CP, '38249900', 18, 'Kg', group='Customer Material', kw={'is_customer_provided_item': 1, 'is_purchase_item': 0}), CB: item(CB, '38249900', 18, 'Kg', group='Customer Material')}
STO, WIP, LAB, FIN, REJ, CUS = 'Raw Material Store', 'Work In Progress', 'Waiting for Lab', 'Finished Goods', 'Blocked Batches', 'Customer Material'
SHOP, BANK = 'Plant Cost Taken In', 'Damangangika Bank CC'
ACC = {BANK: ('Bank Accounts', 'Bank'), 'Reactors and Boiler': ('Fixed Assets', ''), 'Deposits': ('Loans and Advances (Assets)', ''), 'Capital: Paresh Lakhani': ('Equity', 'Equity'), 'Term Loan': ('Loans (Liabilities)', ''), 'By-Product Sales': ('Direct Income', ''), 'Job Work Income': ('Direct Income', ''), SHOP: ('Direct Expenses', ''),
       'Steam and Power': ('Direct Expenses', ''), 'Plant Wages': ('Direct Expenses', ''), 'Effluent Treatment': ('Direct Expenses', ''), 'Batch Losses': ('Direct Expenses', ''), 'Salaries': ('Indirect Expenses', ''), 'Office Expenses': ('Indirect Expenses', ''), 'Freight Outward': ('Indirect Expenses', '')}
F = Firm('Ksharam Specialty Chemicals', 'KSC', GJ, 'Vapi', '396195', 'Plot 1811, GIDC Phase 3', I, P, ACC, pan='AAGFK7718C', wh=FIN, whs=[STO, LAB, REJ, CUS])
F.boms = {KS: dict(qty=1000, rm=[(F18, 430), (S3, 340)], op=11, scrap=[(RS, 60, 40)], stype='By-Product'), CI: dict(qty=500, rm=[(A7, 180), (S3, 260), (P2, 22)], op=18)}
CUT = day('Mon 30 Nov 2026')
MADE = {'KS-1126-09': (KS, '24 Nov 2026'), 'CI-1126-04': (CI, '18 Nov 2026'), 'KS-1226-01': (KS, '1 Dec 2026'), 'CI-1226-01': (CI, '2 Dec 2026'), 'KS-1226-02': (KS, '4 Dec 2026'), 'CI-1226-02': (CI, '9 Dec 2026')}
for b, (k, d) in MADE.items():
    I[k]['batches'][b] = (d_(d).replace(year=2027), d_(d))

# ---------------------------------------------------------------- opening
AR = [(d_('19 Oct 2026'), 'KSC/402', UDH, D(396480), 45), (d_('10 Nov 2026'), 'KSC/431', ICH, D(247800), 45), (d_('12 Nov 2026'), 'KSC/436', ERO, D(368160), 60)]
AP = [(d_('9 Nov 2026'), 'OL/7702', OLE, D(299200), 30), (d_('17 Nov 2026'), 'DS/1188', SOL, D(141600), 30), (d_('6 Nov 2026'), 'AL/318', ADD, D(84960), 45)]
F.open_bills('C', AR)
F.open_bills('S', AP)
X['stock'] = F.open_stock(CUT, [(F18, 1640, 148, {'wh': STO}), (A7, 760, 212, {'wh': STO}), (S3, 2150, 86, {'wh': STO}), (P2, 96, 640, {'wh': STO}), (DR, 140, 410, {'wh': STO}), (KS, 860, 108, {'wh': FIN, 'batch': 'KS-1126-09'}), (CI, 420, 176, {'wh': FIN, 'batch': 'CI-1126-04'}), (RS, 310, 40, {'wh': STO})])
BS = [(BANK, -412800), ('Cash', 14600), ('Reactors and Boiler', 7480000), ('Deposits', 310000), ('Input Tax CGST', 62180), ('Input Tax SGST', 62180), ('Input Tax IGST', 8420), ('Output Tax CGST', -48600), ('Output Tax SGST', -48600), ('Output Tax IGST', -96300), ('Term Loan', -2900000)]
PL = [('Sales', -16480000), ('By-Product Sales', -68400), ('Job Work Income', -412000), ('Cost of Goods Sold', 10264000), ('Steam and Power', 1386000), ('Plant Wages', 1024000), ('Effluent Treatment', 418000), ('Batch Losses', 96200), ('Salaries', 1216000), ('Freight Outward', 384000), ('Office Expenses', 142000)]
X['profit'] = -sum(D(v) for _, v in PL)
X['capital'] = -F.open_rest(CUT, BS + PL, plug='Capital: Paresh Lakhani')
X['open'] = F.snap(CUT, 'open')

# ---------------------------------------------------------------- week 1
TUE, WED, THU, FRI, SAT = [day(x) for x in ('Tue 1 Dec 2026', 'Wed 2 Dec 2026', 'Thu 3 Dec 2026', 'Fri 4 Dec 2026', 'Sat 5 Dec 2026')]
ks = lambda n: [(SHOP, 11 * n)]
W = {}
start_wo(F, TUE, 'KS-1226-01', KS, 1000, [(F18, 430), (S3, 340)], STO)
W['KS-1226-01'] = finish_wo(F, TUE, 'KS-1226-01', KS, 985, [(F18, 430), (S3, 340)], [(SHOP, 11000)], [(RS, 58, 40)], wh=LAB, batch='KS-1226-01', loss=15, scrapwh=STO)
X['s1'] = F.sell(TUE, 'S1 Udhnavika', UDH, [(KS, 600, 168, {'batch': 'KS-1126-09'})])
F.custom('powder in', TUE, item=CP, qty=1500, wh=CUS)
F._add(CP, CUS, 1500, 0)
start_wo(F, WED, 'CI-1226-01', CI, 500, [(A7, 180), (S3, 260), (P2, 22)], STO)
W['CI-1226-01'] = finish_wo(F, WED, 'CI-1226-01', CI, 490, [(A7, 180), (S3, 260), (P2, 22)], [(SHOP, 9000)], wh=LAB, batch='CI-1226-01', loss=10)
F.move(WED, [(KS, 985, 'KS-1226-01')], LAB, FIN)
X['p1'] = F.buy(WED, 'OL/7790', OLE, [(F18, 900, 151, {'wh': STO})])
F.move(THU, [(CI, 300, 'CI-1226-01')], LAB, FIN)  # the van left before the lab was ready
X['s2'] = F.sell(THU, 'S2 Ichalika', ICH, [(CI, 420, 312, {'batch': 'CI-1126-04'}), (CI, 80, 312, {'batch': 'CI-1226-01'})])
X['s3'] = F.sell(THU, 'S3 Bhavanika', ERO, [(CI, 220, 318, {'batch': 'CI-1226-01'}), (KS, 700, 168, {'batch': 'KS-1226-01'})])
F.receive(THU, UDH, 396480, BANK, [('KSC/402', 396480)])
F.move(FRI, [(CI, 190, 'CI-1226-01')], LAB, REJ)
start_wo(F, FRI, 'KS-1226-02', KS, 1000, [(F18, 430), (S3, 340)], STO)
W['KS-1226-02'] = finish_wo(F, FRI, 'KS-1226-02', KS, 990, [(F18, 430), (S3, 340)], [(SHOP, 11000)], [(RS, 61, 40)], wh=LAB, batch='KS-1226-02', loss=10, scrapwh=STO)
F.pay(FRI, OLE, 299200, BANK, [('OL/7702', 299200)])
F._take(CP, CUS, 1500)
F._add(CB, CUS, 1478, 0)
F.custom('powder blend', FRI, src=CP, dst=CB, q1=1500, q2=1478, wh=CUS)
F._take(CB, CUS, 1478)
F.custom('powder out', SAT, item=CB, qty=1478, wh=CUS)
X['s4'] = F.sell(SAT, 'S4 Silvassika', SIL, [(BL, 1500, 14)])
F.move(SAT, [(KS, 990, 'KS-1226-02')], LAB, FIN)
X['s5'] = F.sell(SAT, 'S5 solvent', UDH, [(RS, 300, 52, {'wh': STO})])
X['made'] = W
X['week'] = F.snap(SAT, 'week')

# ---------------------------------------------------------------- hypercare: the bad batch comes home
MON = day('Mon 7 Dec 2026')
X['r2'] = F.sell(MON, 'R2 Ichalika', ICH, [(CI, 80, 312, {'batch': 'CI-1226-01', 'wh': REJ})], ret='S2 Ichalika')
X['r3'] = F.sell(day('Tue 8 Dec 2026'), 'R3 Bhavanika', ERO, [(CI, 206, 318, {'batch': 'CI-1226-01', 'wh': REJ})], ret='S3 Bhavanika')
X['back'] = (80, 206, 14, F.qty(CI, REJ, 'CI-1226-01'), F.value(REJ))
WED9 = day('Wed 9 Dec 2026')
F.move(WED9, [(CI, 150, 'CI-1226-01')], REJ, STO)
start_wo(F, WED9, 'CI-1226-02', CI, 500, [(A7, 180), (S3, 210), (P2, 24), (CI, 60, 'CI-1226-01')], STO)
W['CI-1226-02'] = finish_wo(F, WED9, 'CI-1226-02', CI, 492, [(A7, 180), (S3, 210), (P2, 24), (CI, 60, 'CI-1226-01')], [(SHOP, 9000)], wh=FIN, batch='CI-1226-02', loss=8)
X['s6'] = F.sell(day('Thu 10 Dec 2026'), 'S6 Ichalika', ICH, [(CI, 80, 312, {'batch': 'CI-1226-02'})])
F.move(day('Thu 10 Dec 2026'), [(CI, 90, 'CI-1226-01')], STO, REJ)
X['end'] = F.snap(day('Fri 11 Dec 2026'), 'end')

# ================================================================ client files
LIM = {KS: ('Active 39.0 to 41.0 %', 'pH 4.5 to 5.5', 'Look: milky, no lumps'), CI: ('Active 12.0 to 13.0 %', 'pH 8.0 to 9.0', 'Look: clear')}
qc = [['#Laboratory book, November and December 2026 (Dr Naik)'], [], ['#Batch', 'Product', 'Taken', 'Result ready', 'Active %', 'pH', 'Look', 'Signed'],
      ['KS-1126-09', KS, '24-Nov', '25-Nov', 40.1, 5.0, 'ok', 'GN'], ['CI-1126-04', CI, '18-Nov', '19-Nov', 12.4, 8.4, 'clear', 'GN'], ['KS-1226-01', KS, '1-Dec', '2-Dec', 39.6, 4.9, 'ok', 'GN'], ['CI-1226-01', CI, '2-Dec', '4-Dec', 10.9, 8.6, 'clear', 'GN'], ['KS-1226-02', KS, '4-Dec', '5-Dec', 40.3, 5.1, 'ok', 'GN'], ['CI-1226-02', CI, '9-Dec', '10-Dec', 12.2, 8.5, 'clear', 'GN']]
lim = [['#Limits'], [], ['#Product', 'Active', 'pH', 'Look']] + [[k, *v] for k, v in LIM.items()]
rc = [['#Batch cards (Paresh)'], [], ['#Product', 'Batch size kg', 'Material', 'Kg'], [KS, 1000, F18, 430], ['', '', S3, 340], ['', '', 'Water', 290], ['', '', 'gives back: Recovered Solvent', 60], [CI, 500, A7, 180], ['', '', S3, 260], ['', '', P2, 22], ['', '', 'Water', 38], [], ['#Plant cost per kg'], [KS, 11], [CI, 18], ['Recovered Solvent: value 40 a kg']]
stk = [['#Stock on 30 November 2026'], [], ['#Item', 'Batch', 'Quantity', 'Unit', 'Rate', 'Value']]
for o in F.ops:
    if o['op'] == 'open_stock':
        stk += [[l[0], l[3].get('batch', ''), l[1], I[l[0]]['uom'], l[2], D(l[1]) * D(l[2])] for l in o['lines']]
stk.append(['Powder SC-9', '', 240, 'Kg', 95, 22800])
X['sheet_stock'] = X['stock'] + 22800
stk.append(['#Total', '', '', '', '', X['sheet_stock']])
OPS, PUR = 918000, 10264000 + X['stock'] - 918000
tb_ = [('Sundry Debtors', sum(r[3] for r in AR)), ('Sundry Creditors', -sum(r[3] for r in AP)), ('Opening Stock (1 April)', OPS), ('Purchases', PUR)] + BS + [(a, v) for a, v in PL if a != 'Cost of Goods Sold'] + [('Capital: Paresh Lakhani', -X['capital'])]
assert not sum(D(v) for _, v in tb_)
X['tally_total'] = sum(D(v) for _, v in tb_ if v > 0)
tal = [['#Ksharam Specialty Chemicals: Tally trial balance, 1 April to 30 November 2026'], [], ['#Ledger', 'Debit', 'Credit']] + [[a, v if v > 0 else '', -v if v < 0 else ''] for a, v in tb_] + [['#Total', X['tally_total'], X['tally_total']]]
bl = [['#Open bills'], [], ['#Date', 'Bill', 'Party', 'Amount', 'Credit days', '']] + [[f'{d:%d-%b-%Y}', b, n, a, c, 'they owe'] for d, b, n, a, c in AR] + [[f'{d:%d-%b-%Y}', b, n, a, c, 'we owe'] for d, b, n, a, c in AP]
sheet(os.path.join(OUT, 'Tally 30 November.xlsx'), {'Trial Balance': tal, 'Bills': bl, 'Parties': party_sheet(P)})
sheet(os.path.join(OUT, 'Plant and laboratory.xlsx'), {'Stock': stk, 'Batch cards': rc, 'Limits': lim, 'Lab book November': qc[:5]})
for nm_, r in (('tally-trial-balance', tal), ('open-bills', bl), ('parties', party_sheet(P)), ('stock', stk), ('batch-cards', rc), ('limits-and-lab-book', lim + [[]] + qc[:5])):
    write_csv(os.path.join(OUT, f'imp-26-{nm_}.csv'), plain(r))

if __name__ == '__main__':
    print({k: str(v) if isinstance(v, Decimal) else v for k, v in X.items() if k not in ('open', 'week', 'end') and not (isinstance(v, dict) and 'avg' in v)})
    n = {k: X[k] for k in ('stock', 'profit', 'capital', 'tally_total', 'sheet_stock')}
    n.update({f'{k} total': X[k]['total'] for k in ('s1', 's2', 's3', 's4', 's5', 's6', 'p1', 'r2', 'r3')})
    for s in ('open', 'week', 'end'):
        n.update(nums(s, X[s]))
    check_notes(('imp-26-ksharam-coach-notes.md', n), ('imp-26-ksharam-client-pack.md', {}))
