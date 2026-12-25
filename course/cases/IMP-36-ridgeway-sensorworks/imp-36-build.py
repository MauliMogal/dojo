"""Build the client files and the expected numbers for IMP-36 Ridgeway Sensorworks.

Colorado: dollars, serial numbers with a warranty, a stock sheet that doesn't match the books, and sales tax that we leave to others.
All companies, people, serial numbers and figures are fictional practice data. The layout of the exports is our guess at QuickBooks Online.
Run: python3 imp-36-build.py            (writes files/ and prints the expected numbers)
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
CED, FRO, BLU, PRA, KLI = 'Cedar Mesa Water District', 'Longgrass Agronomy Co-op', 'Blue Kettle Aquatics Inc', 'Prairie Lantern University', 'Kitimat Lakes Monitoring Ltd'
CIR, CAS, CAB, FRE = 'Silverthread Circuit Assembly', 'Boxelder Case Company', 'Tamarack Cable Supply', 'High Plains Parcel'
pt = lambda k, city, st, z, **kw: party(k, OC, city, z, st=st, **kw)
P = {CED: pt('C', 'Montrose', 'CO', '81401', note='Tax exempt, certificate on file'), FRO: pt('C', 'Greeley', 'CO', '80631', cat='CO', note=''), BLU: pt('C', 'Boise', 'ID', '83702', note='Reseller'), PRA: pt('C', 'Lincoln', 'NE', '68508', note='Tax exempt, certificate?'), KLI: pt('C', 'Kitimat', 'BC', 'V8C 1A1', country='Canada', note='Export, pays in US dollars'),
     CIR: pt('S', 'Loveland', 'CO', '80537'), CAS: pt('S', 'Salt Lake City', 'UT', '84104'), CAB: pt('S', 'Duluth', 'MN', '55802'), FRE: pt('S', 'Fort Collins', 'CO', '80524')}
for v in P.values():
    v['state'] = v['st']
SP, WL, KIT, PSP, PWL, HOU, CBL, BAT, CSE = 'Soil Probe SP-200', 'Water Logger WL-40', 'Mount Kit MK-1', 'Board SP rev C', 'Board WL rev B', 'Sealed Housing', 'Sensor Cable 5 m', 'Battery Pack', 'Carry Case'
SHI = 'Shipping Out'
I = {SP: item(SP, None, 0, 'Nos', price=389, group='Instruments', serial=1), WL: item(WL, None, 0, 'Nos', price=1240, group='Instruments', serial=1), KIT: item(KIT, None, 0, 'Nos', price=58, group='Accessories'), PSP: item(PSP, None, 0, 'Nos', group='Parts'), PWL: item(PWL, None, 0, 'Nos', group='Parts'), HOU: item(HOU, None, 0, 'Nos', group='Parts'), CBL: item(CBL, None, 0, 'Nos', group='Parts'), BAT: item(BAT, None, 0, 'Nos', group='Parts'), CSE: item(CSE, None, 0, 'Nos', group='Parts'),
     SHI: item(SHI, None, 0, 'Nos', False, expense='Shipping and Freight', income='Shipping Charged')}
TAX, BANK, LAB = 'Sales Tax Payable', 'Poudre Valley Checking', 'Assembly Labor Taken In'
ACC = {BANK: ('Bank Accounts', 'Bank'), 'Checks in the Drawer': ('Current Assets', 'Bank'), 'Card Payments on the Way': ('Current Assets', 'Bank'), 'Lab Equipment': ('Fixed Assets', ''), 'Credit Card 7718': ('Current Liabilities', ''), 'Equipment Loan': ('Loans (Liabilities)', ''), "Members' Equity": ('Equity', 'Equity'), 'Distributions': ('Equity', 'Equity'), 'Shipping Charged': ('Direct Income', 'Income Account'), LAB: ('Direct Expenses', ''),
       'Shipping and Freight': ('Direct Expenses', ''), 'Warranty Repairs': ('Direct Expenses', ''), 'Payroll': ('Indirect Expenses', ''), 'Rent': ('Indirect Expenses', ''), 'Software and Office': ('Indirect Expenses', ''), 'Card Fees': ('Indirect Expenses', ''), 'Contract Engineer': ('Indirect Expenses', ''), TAX: ('Duties and Taxes', 'Tax')}
RATE = D('7.01')


def stax(by, q, buying):
    if buying or q.get('cat') != 'CO':
        return {}
    return {TAX: money(sum(by.values()) * RATE / 100)}


F = Firm('Ridgeway Sensorworks', 'RSW', OC, 'Fort Collins', '80524', '2210 Mulberry Annex', I, P, ACC, wh='Shop', whs=['On Loan', 'Repair Bench'], tax=stax)
F.cents = True
F.lots = {}


def sn(lot, pre, a, n):
    F.lots[lot] = [f'{pre}{i:04d}' for i in range(a, a + n)]
    return lot


CUT = day('Mon 30 Nov 2026')
# ---------------------------------------------------------------- opening
AR = [(d_('14 Oct 2026'), '3087', CED, D('14880'), 45), (d_('28 Oct 2026'), '3095', BLU, D('9336'), 30), (d_('9 Nov 2026'), '3102', PRA, D('3890'), 30), (d_('18 Nov 2026'), '3108', FRO, D('4162.69'), 30)]
AP = [(d_('6 Nov 2026'), 'SCA-7740', CIR, D('8450'), 30), (d_('19 Nov 2026'), 'BX-2219', CAS, D('1656'), 30), (d_('12 Nov 2026'), 'TCS-0911', CAB, D('738'), 30)]
F.open_bills('C', AR)
F.open_bills('S', AP)
sn('SP-A', 'SP26-', 301, 34)
sn('WL-A', 'WL26-', 118, 11)
sn('WL-L', 'WL26-', 90, 3)
X['stock'] = F.open_stock(CUT, [(SP, 34, '152', {'batch': 'SP-A'}), (WL, 11, '486', {'batch': 'WL-A'}), (WL, 3, '486', {'batch': 'WL-L', 'wh': 'On Loan'}), (KIT, 92, '21.50'), (PSP, 120, '64'), (PWL, 38, '238'), (HOU, 140, '31'), (CBL, 260, '9.40'), (BAT, 95, '27.50'), (CSE, 44, '46')])
X['qbo_inv'] = X['stock'] + D('2118.40')
BS = [(BANK, D('48216.55')), ('Checks in the Drawer', D('3420')), ('Card Payments on the Way', D('1862.30')), ('Lab Equipment', D('36500')), ('Credit Card 7718', D('-4218.90')), (TAX, D('-1184.22')), ('Equipment Loan', D('-18750')), ('Distributions', D('42000'))]
PL = [('Sales', D('-486320')), ('Shipping Charged', D('-7412')), ('Cost of Goods Sold', D('198640')), ('Shipping and Freight', D('9866')), ('Warranty Repairs', D('3214')), ('Payroll', D('168400')), ('Rent', D('26400')), ('Software and Office', D('11384')), ('Card Fees', D('5127')), ('Contract Engineer', D('22500')), ('Stock Adjustment', D('2118.40'))]
X['profit'] = -sum(v for _, v in PL)
X['equity'] = -F.open_rest(CUT, BS + PL, plug="Members' Equity")
X['open'] = F.snap(CUT, 'open')

# ---------------------------------------------------------------- week 1
TUE, WED, THU, FRI = [day(x) for x in ('Tue 1 Dec 2026', 'Wed 2 Dec 2026', 'Thu 3 Dec 2026', 'Fri 4 Dec 2026')]


def pick(lot, a, n=1):
    s = F.lots[lot][a:a + n]
    assert len(s) == n
    return {'batch': lot, 'sn': s}


X['s1'] = F.sell(TUE, '3115', BLU, [(SP, 12, 311, pick('SP-A', 0, 12)), (KIT, 12, 46), (SHI, 1, 64)])
sn('SP-B', 'SP26-', 335, 20)
X['k1'] = F.make(WED, 'Assembly SP', SP, 20, [(PSP, 20), (HOU, 20), (CBL, 20), (BAT, 20)], extra=[(LAB, 440)], batch='SP-B')
X['p1'] = F.buy(WED, 'SCA-7802', CIR, [(PWL, 25, 244)])
F.journal(WED, 'Bank deposit', [(BANK, D('3420')), ('Checks in the Drawer', D('-3420'))])
X['s2'] = F.sell(THU, '3116', FRO, [(SP, 8, 389, pick('SP-A', 12, 8)), (WL, 1, 1240, pick('WL-A', 0)), (KIT, 9, 58)])
F.receive(THU, CED, 14880, BANK, [('3087', 14880)])
sn('WL-B', 'WL26-', 129, 6)
X['k2'] = F.make(FRI, 'Assembly WL', WL, 6, [(PWL, 6), (HOU, 6), (CBL, 12), (BAT, 12), (CSE, 6)], extra=[(LAB, 330)], batch='WL-B')
X['s3'] = F.sell(FRI, '3117', KLI, [(WL, 4, 1240, {'batch': 'WL-A', 'sn': [F.lots['WL-A'][i] for i in (1, 2, 4, 5)]}), (SHI, 1, 148)])
F.pay(FRI, CIR, 8450, BANK, [('SCA-7740', 8450)])
X['week'] = F.snap(day('Sat 5 Dec 2026'), 'week')

# ---------------------------------------------------------------- hypercare
X['s4'] = F.sell(day('Mon 7 Dec 2026'), '3118', PRA, [(WL, 2, 1116, {'wh': 'On Loan', 'batch': 'WL-L', 'sn': F.lots['WL-L'][:2]})])
X['r1'] = F.sell(day('Tue 8 Dec 2026'), '3115-CM', BLU, [(SP, 1, 311, {**pick('SP-A', 5), 'wh': 'Repair Bench'})], ret='3115')
X['s5'] = F.sell(day('Tue 8 Dec 2026'), '3119', BLU, [(SP, 1, 311, pick('SP-B', 0))])
F.journal(day('Wed 9 Dec 2026'), 'Card payout', [(BANK, D('1802.70')), ('Card Fees', D('59.60')), ('Card Payments on the Way', D('-1862.30'))])
X['f1'] = F.buy(day('Thu 10 Dec 2026'), 'HPP-3391', FRE, [(SHI, 1, '412.80')])
F.pay(day('Fri 11 Dec 2026'), CAS, 1656, BANK, [('BX-2219', 1656)])
F.journal(day('Fri 11 Dec 2026'), 'Sales tax', [(TAX, D('1184.22')), (BANK, D('-1184.22'))])
X['end'] = F.snap(day('Fri 11 Dec 2026'), 'end')

# ================================================================ client files
us = lambda d: f'{d:%m/%d/%Y}'
NOTE = {CED: ('Net 45', ''), FRO: ('Net 30', ''), BLU: ('Net 30', ''), PRA: ('Net 30', ''), KLI: ('Net 30', '')}
cu = [['#Customer', 'City', 'State', 'ZIP', 'Country', 'Terms', 'Tax note']] + [[n, q['city'], q['st'], q['pin'], q.get('country', 'United States'), NOTE[n][0], q['note']] for n, q in P.items() if q['kind'] == 'C'] + [['Blue Kettle Aquatics', 'Boise', 'ID', '83702', 'United States', 'Net 30', '']]
ve = [['#Vendor', 'City', 'State', 'ZIP']] + [[n, q['city'], q['st'], q['pin']] for n, q in P.items() if q['kind'] == 'S']
oi = [['#Date', 'Num', 'Name', 'Due date', 'Open balance', 'Type']] + [[us(d), b, n, us(d + timedelta(c)), a, 'Invoice'] for d, b, n, a, c in AR] + [[us(d), b, n, us(d + timedelta(c)), -a, 'Bill'] for d, b, n, a, c in AP]
MAP = {TAX: 'Colorado Department of Revenue Payable', 'Checks in the Drawer': 'Undeposited Funds', 'Card Payments on the Way': 'Card Clearing', 'Shipping Charged': 'Shipping Income'}
qb = [('Accounts Receivable (A/R)', sum(r[3] for r in AR)), ('Inventory Asset', X['qbo_inv']), ('Accounts Payable (A/P)', -sum(r[3] for r in AP))] + [(MAP.get(a, a), v) for a, v in BS + PL if a != 'Stock Adjustment'] + [("Members' Equity", -X['equity'])]
assert not sum(D(v) for _, v in qb), sum(D(v) for _, v in qb)
X['qb_total'] = sum(D(v) for _, v in qb if D(v) > 0)
tb_ = [['#Account', 'Debit', 'Credit']] + [[a, v if v > 0 else '', -v if v < 0 else ''] for a, v in qb] + [['#TOTAL', X['qb_total'], X['qb_total']]]
iv = [['#Shop sheet, 30 November (Dana)'], [], ['#Item', 'Where', 'Count', 'Cost', 'Serial numbers']]
for o in F.ops:
    if o['op'] == 'open_stock':
        for l in o['lines']:
            q = F._o(l)
            s_ = F.lots.get(q.get('batch'))
            iv.append([l[0], 'at Prairie Lantern, for testing' if q.get('wh') == 'On Loan' else 'Shop', l[1], D(l[2]), f'{s_[0]} to {s_[-1]}' if s_ else ''])
iv += [[], ['Old boards SP rev A', 'Shelf 9', 41, 0, 'nobody wants them'], ['WL26-0121 has a cracked display. Works.']]
sheet(os.path.join(OUT, 'QuickBooks Online export.xlsx'), {'Customers': cu, 'Vendors': ve, 'Open items': oi, 'Trial Balance': tb_})
sheet(os.path.join(OUT, 'Shop inventory.xlsx'), {'Inventory': iv})
for nm_, r in (('qbo-customers', cu), ('qbo-vendors', ve), ('qbo-open-items', oi), ('qbo-trial-balance', tb_), ('shop-inventory', iv)):
    write_csv(os.path.join(OUT, f'imp-36-{nm_}.csv'), plain(r))

if __name__ == '__main__':
    print({k: str(v) if isinstance(v, Decimal) else v for k, v in X.items() if k not in ('open', 'week', 'end') and not (isinstance(v, dict) and 'avg' in v)})
    print({k: (str(X[k]['total']), {a: str(b) for a, b in X[k]['tax'].items()}) for k in ('s1', 's2', 's3', 's4', 's5', 'r1', 'p1', 'f1')})
    n = {k: X[k] for k in ('stock', 'qbo_inv', 'profit', 'qb_total')}
    n.update({f'{k} total': X[k]['total'] for k in ('s1', 's2', 's3', 's4', 's5', 'r1', 'p1', 'f1')})
    n.update({f'{k} rate': money(X[k]['rate']) for k in ('k1', 'k2')})
    for s in ('open', 'week', 'end'):
        n.update(nums(s, X[s]))
    check_notes(('imp-36-ridgeway-coach-notes.md', n), ('imp-36-ridgeway-client-pack.md', {}))
