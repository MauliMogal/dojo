"""Build the client files and the expected numbers for IMP-34 Ushmak Boilers.

Every boiler is the first of its kind: cost by order, money at milestones, and a feature that somebody promised.
All companies, people, GSTINs and figures are fictional practice data. No technical value here is real engineering.
Run: python3 imp-34-build.py            (writes files/ and prints the expected numbers)
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'scripts'))
from caselib import *  # noqa: E402,F403
from datetime import timedelta  # noqa: E402

OUT = outdir()
X = {}
TN, KA, KL, AP_ = 'Tamil Nadu', 'Karnataka', 'Kerala', 'Andhra Pradesh'
d_ = lambda t: datetime.strptime(t, '%d %b %Y').date()
KON, RIC, LAU, SCR = 'Kongunadika Spinners Ltd', 'Davangerika Rice Mills', 'Palakkadika Laundry Services', 'Singanallurika Scrap'
PLT, TUB, BUR, CTL, XRA = 'Plateika Steel Yard', 'Seamlessika Tubes Pvt Ltd', 'Flamika Burners', 'Panelika Controls', 'Weldtestika Laboratory'
P = {KON: party('C', TN, 'Tiruppur', '641604', 'AACCK8814T'), RIC: party('C', KA, 'Davangere', '577004', 'AAGFD2290N'), LAU: party('C', KL, 'Palakkad', '678007', 'AAJFP6673B'), SCR: party('C', TN, 'Coimbatore', '641005', 'BXKPS9914J'),
     PLT: party('S', TN, 'Coimbatore', '641014', 'AAFFP3318H'), TUB: party('S', TN, 'Chennai', '600098', 'AAMCS7750L'), BUR: party('S', KA, 'Bengaluru', '560058', 'AABFF4482C'), CTL: party('S', TN, 'Coimbatore', '641021', 'AUWPP5501R'), XRA: party('S', TN, 'Coimbatore', '641004', 'AACFW1167E')}
PL_, TU, BR, PU, CP, RF, IN_, SC = 'Boiler Plate', 'Boiler Tube', 'Burner Set', 'Feed Pump', 'Control Panel', 'Refractory Brick', 'Insulation Wool', 'Steel Scrap'
B3, B5, B7, ERE, TST = 'Boiler B-203', 'Boiler B-205', 'Boiler B-207', 'Erection and Commissioning', 'Weld Test'
r_ = lambda n, h, u, g=18: item(n, h, g, u, group='Raw Material')
I = {PL_: r_(PL_, '72085210', 'Kg'), TU: r_(TU, '73041910', 'Meter'), BR: r_(BR, '84162000', 'Nos'), PU: r_(PU, '84137010', 'Nos'), CP: r_(CP, '90328990', 'Nos'), RF: r_(RF, '69021090', 'Nos'), IN_: r_(IN_, '68061000', 'Roll'), SC: item(SC, '72044900', 18, 'Kg', group='Scrap', income='Scrap Sales'),
     B5: item(B5, '84021990', 18, 'Nos', group='Boilers'), B7: item(B7, '84021990', 18, 'Nos', group='Boilers'), ERE: item(ERE, '998739', 18, 'Nos', False, income='Erection Income'), TST: item(TST, '998346', 18, 'Nos', False, expense='Tests and Certificates')}
STO, BAY5, BAY7, YARD = 'Stores', 'Bay B-205', 'Bay B-207', 'Scrap Yard'
BANK, SHOP = 'Noyyalika Bank CC', 'Shop Cost Taken In'
ACC = {BANK: ('Bank Accounts', 'Bank'), 'Cranes and Welding Sets': ('Fixed Assets', ''), 'Tender Deposits': ('Loans and Advances (Assets)', ''), 'Capital: Murugesan family': ('Equity', 'Equity'), 'Machine Loan': ('Loans (Liabilities)', ''), 'Erection Income': ('Direct Income', 'Income Account'), 'Scrap Sales': ('Direct Income', ''), SHOP: ('Direct Expenses', ''),
       'Workshop Wages': ('Direct Expenses', ''), 'Tests and Certificates': ('Direct Expenses', ''), 'Power and Gas': ('Direct Expenses', ''), 'Delay Deductions': ('Direct Expenses', ''), 'Salaries': ('Indirect Expenses', ''), 'Travel to Sites': ('Indirect Expenses', ''), 'Office Expenses': ('Indirect Expenses', '')}
F = Firm('Ushmak Boilers', 'USB', TN, 'Coimbatore', '641021', 'SF 118, SIDCO Phase 2', I, P, ACC, pan='AAEFU7726M', wh=STO, whs=[BAY5, BAY7, YARD, 'Ready Boilers'])
CUT = day('Mon 30 Nov 2026')
# the orders: value without GST, what was agreed
ORD = {'B-203': (LAU, 2850000), 'B-205': (RIC, 3600000), 'B-207': (KON, 4800000)}
MIL = [('with the order', 30), ('material in the workshop', 40), ('before dispatch, with all GST', 20), ('after commissioning', 10)]

# ---------------------------------------------------------------- opening
AR = [(d_('14 Sep 2026'), 'UB/26-27/019', LAU, D(285000), 75), (d_('26 Oct 2026'), 'UB/26-27/024', SCR, D(41300), 15)]
AP = [(d_('11 Nov 2026'), 'PSY/3381', PLT, D(436600), 30), (d_('18 Nov 2026'), 'SLT/9071', TUB, D(312700), 45), (d_('20 Nov 2026'), 'FB/266', BUR, D(247800), 30)]
F.open_bills('C', AR)
F.open_bills('S', AP)
B5R = [(PL_, 8200, 61), (TU, 940, 385), (BR, 1, 210000), (PU, 2, 46500), (RF, 1800, 38), (IN_, 34, 1450)]
X['stock'] = F.open_stock(CUT, [(PL_, 2600, 61, {'wh': STO}), (TU, 210, 385, {'wh': STO}), (PU, 1, 46500, {'wh': STO}), (CP, 1, 128000, {'wh': STO}), (RF, 640, 38, {'wh': STO}), (IN_, 22, 1450, {'wh': STO}), (SC, 1900, 31, {'wh': YARD})] + [(i, q, r, {'wh': BAY5}) for i, q, r in B5R])
X['bay5'] = sum(D(q) * r for _, q, r in B5R)
ADV = D(3600000) * 70 / 100
BS = [(BANK, -936400), ('Cash', 14800), ('Cranes and Welding Sets', 5860000), ('Tender Deposits', 240000), ('Input Tax CGST', 148200), ('Input Tax SGST', 148200), ('Input Tax IGST', 66400), ('Machine Loan', -1180000), ('Debtors', -ADV, RIC)]
PL = [('Sales', -11640000), ('Erection Income', -720000), ('Scrap Sales', -84300), ('Cost of Goods Sold', 7462000), ('Workshop Wages', 1684000), ('Tests and Certificates', 236000), ('Power and Gas', 348000), ('Salaries', 1192000), ('Travel to Sites', 214600), ('Office Expenses', 131800)]
X['profit'] = -sum(D(v) for _, v in PL)
X['capital'] = -F.open_rest(CUT, BS + PL, plug='Capital: Murugesan family')
X['open'] = F.snap(CUT, 'open')

# ---------------------------------------------------------------- week 1
TUE, WED, THU, FRI, SAT = [day(x) for x in ('Tue 1 Dec 2026', 'Wed 2 Dec 2026', 'Thu 3 Dec 2026', 'Fri 4 Dec 2026', 'Sat 5 Dec 2026')]
X['a7'] = D(4800000) * 30 / 100
F.receive(TUE, KON, X['a7'], BANK)
F.move(TUE, [(CP, 1), (IN_, 6)], STO, BAY5)
X['p1'] = F.buy(WED, 'PSY/3420', PLT, [(PL_, 12500, 63)])
X['t1'] = F.buy(WED, 'WTL/508', XRA, [(TST, 1, 64000)])
F.pay(WED, PLT, 436600, BANK, [('PSY/3381', 436600)])
RM5 = [(PL_, 8200), (TU, 940), (BR, 1), (PU, 2), (CP, 1), (RF, 1800), (IN_, 40)]
X['m5'] = F.make(THU, 'B-205 finished', B5, 1, RM5, wh='Ready Boilers', src=BAY5, extra=[(SHOP, 486000)], scrap=[(SC, 540, 31, YARD)])
F.move(THU, [(PL_, 9800)], STO, BAY7)
X['s5'] = F.sell(FRI, 'UB/26-27/031', RIC, [(B5, 1, 3600000, {'wh': 'Ready Boilers', 'project': 'B-205'})])
X['before'] = X['s5']['total'] - ADV - D(360000)
F.receive(SAT, RIC, X['before'], BANK, [('UB/26-27/031', X['before'])])
X['week'] = F.snap(SAT, 'week')

# ---------------------------------------------------------------- hypercare
X['e3'] = F.sell(day('Mon 7 Dec 2026'), 'UB/26-27/032', LAU, [(ERE, 1, 220000, {'project': 'B-203'})])
F.receive(day('Tue 8 Dec 2026'), LAU, 285000 - 57000, BANK, [('UB/26-27/019', 285000)], ded=[('Delay Deductions', 57000)])
X['s6'] = F.sell(day('Wed 9 Dec 2026'), 'UB/26-27/033', SCR, [(SC, 2000, 34, {'wh': YARD})])
X['p2'] = F.buy(day('Wed 9 Dec 2026'), 'SLT/9133', TUB, [(TU, 700, 392)])
F.move(day('Thu 10 Dec 2026'), [(TU, 850)], STO, BAY7)
X['a72'] = D(4800000) * 40 / 100
F.receive(day('Fri 11 Dec 2026'), KON, X['a72'], BANK)
X['end'] = F.snap(day('Fri 11 Dec 2026'), 'end')
X['bay7'] = F.value(BAY7)

# ================================================================ client files
QT = [(PL_, 8500, 62), (TU, 900, 385), (BR, 1, 195000), (PU, 2, 46500), (CP, 1, 128000), (RF, 1800, 38), (IN_, 36, 1450)]
X['quoted_mat'] = sum(D(q) * r for _, q, r in QT)
X['quoted'] = X['quoted_mat'] + 420000
pj = [['#Orders in the workshop, by Engineer Kavin'], [], ['#Boiler', 'Customer', 'Value without GST', 'Stage', 'Promised']] + [['B-203', LAU, 2850000, 'Running since 4 November. Commissioning paper not signed', '15 Sep 2026'], ['B-205', RIC, 3600000, 'In the bay. Control panel missing', '5 Dec 2026'], ['B-207', KON, 4800000, 'Order signed 27 November', '31 Mar 2027'], [], ['#Money, the same in each order'], ['#When', 'Percent of the value']] + [[a, b] for a, b in MIL]
qs = [['#Quotation sheet of B-205 (April 2026)'], [], ['#Material', 'Quantity', 'Unit', 'Rate', 'Amount']] + [[i, q, I[i]['uom'], r, D(q) * r] for i, q, r in QT] + [['Work, tests, power', '', '', '', 420000], ['#Cost', '', '', '', X['quoted']], ['#Price', '', '', '', 3600000]]
bt = [['#Parts list of B-207, first draft (Kavin)'], [], ['#Material', 'Quantity', 'Unit', 'For']] + [[PL_, 10800, 'Kg', 'Shell, ends'], [TU, 1240, 'Meter', 'Tube bundle'], [BR, 1, 'Nos', ''], [PU, 2, 'Nos', ''], [CP, 1, 'Nos', ''], [RF, 2400, 'Nos', ''], [IN_, 48, 'Roll', '']]
st = [['#Stock on 30 November 2026'], [], ['#Item', 'Place', 'Quantity', 'Unit', 'Rate', 'Value']]
for o in F.ops:
    if o['op'] == 'open_stock':
        st += [[l[0], l[3]['wh'] if l[3]['wh'] != BAY5 else 'in boiler B-205', l[1], I[l[0]]['uom'], l[2], D(l[1]) * D(l[2])] for l in o['lines']]
st.append(['#Total', '', '', '', '', X['stock']])
tl = [('Sundry Debtors', sum(r[3] for r in AR)), ('Advance from Customers', -ADV), ('Sundry Creditors', -sum(r[3] for r in AP)), ('Closing Stock', X['stock'] - X['bay5']), ('Boilers in Work', X['bay5'])] + [l[:2] for l in BS if l[0] != 'Debtors'] + PL + [('Capital: Murugesan family', -X['capital'])]
assert not sum(D(v) for _, v in tl)
X['tally_total'] = sum(D(v) for _, v in tl if v > 0)
tal = [['#Ushmak Boilers: Tally trial balance, 1 April to 30 November 2026'], [], ['#Ledger', 'Debit', 'Credit']] + [[a, v if v > 0 else '', -v if v < 0 else ''] for a, v in tl] + [['#Total', X['tally_total'], X['tally_total']]]
bl = [['#Open bills'], [], ['#Date', 'Bill', 'Party', 'Amount', 'Credit days', '']] + [[f'{d:%d-%b-%Y}', b, n, a, c, 'they owe'] for d, b, n, a, c in AR] + [['', 'advance 30% + 40% for B-205', RIC, -ADV, '', 'they paid']] + [[f'{d:%d-%b-%Y}', b, n, a, c, 'we owe'] for d, b, n, a, c in AP]
sheet(os.path.join(OUT, 'Tally 30 November.xlsx'), {'Trial Balance': tal, 'Open bills': bl, 'Parties': party_sheet(P)})
sheet(os.path.join(OUT, 'Workshop.xlsx'), {'Orders': pj, 'Stock': st, 'Quotation B-205': qs, 'Parts B-207': bt})
for nm_, r in (('tally-trial-balance', tal), ('open-bills', bl), ('parties', party_sheet(P)), ('orders', pj), ('stock', st), ('quotation-b-205', qs), ('parts-b-207', bt)):
    write_csv(os.path.join(OUT, f'imp-34-{nm_}.csv'), plain(r))
X['short7'] = {PL_: 10800 - 2600, TU: 1240 - 210, BR: 1, PU: 1, CP: 1, RF: 2400 - 640, IN_: 48 - 22 + 6}

if __name__ == '__main__':
    print({k: str(v) if isinstance(v, Decimal) else v for k, v in X.items() if k not in ('open', 'week', 'end') and not (isinstance(v, dict) and 'avg' in v)})
    print({k: str(X[k]['total']) for k in ('s5', 's6', 'e3', 'p1', 'p2', 't1')})
    n = {k: X[k] for k in ('stock', 'profit', 'capital', 'tally_total', 'bay5', 'bay7', 'before', 'a7', 'a72', 'quoted')}
    n.update({f'{k} total': X[k]['total'] for k in ('s5', 's6', 'e3', 'p1', 'p2', 't1')})
    for s in ('open', 'week', 'end'):
        n.update(nums(s, X[s]))
    check_notes(('imp-34-ushmak-coach-notes.md', n), ('imp-34-ushmak-client-pack.md', {}))
