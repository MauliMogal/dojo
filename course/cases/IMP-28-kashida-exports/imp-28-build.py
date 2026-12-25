"""Build the client files and the expected numbers for IMP-28 Kashida Handicraft Exports.

Bills in dollars and euros, an advance at one rate and a bill at another, packing lists by carton, and a mail with a new bank account.
All companies, people, GSTINs, exchange rates and figures are fictional practice data.
Run: python3 imp-28-build.py            (writes files/ and prints the expected numbers)
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'scripts'))
from caselib import *  # noqa: E402,F403

OUT = outdir()
X = {}
UP, OC, HR = 'Uttar Pradesh', 'Other Countries', 'Haryana'
d_ = lambda t: datetime.strptime(t, '%d %b %Y').date()
PIN, HUS, OST, DEL = 'Pinewick & Daughters', 'Hus og Lampe ApS', 'Osterfeld Wohnen GmbH', 'Gurugramika Living Pvt Ltd'
BR1, BR2, BOX, CHA, WOO = 'Mohd Rashid Brass Works', 'Peetalnagar Udyog', 'Cartonika Packaging', 'Samudrika Clearing Agency', 'Saharanika Wood Crafts'
ov = lambda city, pin, c, cur: party('C', OC, city, pin, cat='Overseas', country=c, cur=cur)
P = {PIN: ov('Portland', '97205', 'United States', 'USD'), HUS: ov('Aarhus', '8000', 'Denmark', 'EUR'), OST: ov('Kassel', '34117', 'Germany', 'EUR'), DEL: party('C', HR, 'Gurugram', '122002', 'AAICG2094B'),
     BR1: party('S', UP, 'Moradabad', '244001'), BR2: party('S', UP, 'Moradabad', '244001', 'AAEFP6117N'), BOX: party('S', UP, 'Moradabad', '244102', 'AFCPC8820H'), CHA: party('S', 'Delhi', 'New Delhi', '110020', 'AAGCS3349E'), WOO: party('S', UP, 'Saharanpur', '247001', 'BKNPW1175L')}
LAN, CAN, PLA, TRA, CTN = 'Lantern KH-101', 'Candle Stand KH-204', 'Planter KH-310', 'Wood Tray KH-415', 'Export Carton 5 Ply'
FRT, CLR, BANKC = 'Sea Freight and Insurance', 'Clearing and Port Charges', 'Bank Charges'
I = {LAN: item(LAN, '94055000', 5, 'Nos', group='Brass'), CAN: item(CAN, '83062990', 5, 'Nos', group='Brass'), PLA: item(PLA, '83062990', 5, 'Nos', group='Brass'), TRA: item(TRA, '44209090', 5, 'Nos', group='Wood'), CTN: item(CTN, '48191010', 5, 'Nos', group='Packing'),
     FRT: item(FRT, '996521', 18, 'Nos', False, income='Freight Charged'), CLR: item(CLR, '996711', 18, 'Nos', False, expense='Freight and Clearing')}
BANK = 'Ramgangika Bank CC'
ACC = {BANK: ('Bank Accounts', 'Bank'), 'Polishing Machines': ('Fixed Assets', ''), 'Fair Deposit Frankfurt': ('Loans and Advances (Assets)', ''), 'GST Refund Due': ('Loans and Advances (Assets)', ''), 'Capital: Nazia Kashif': ('Equity', 'Equity'), 'Packing Credit Loan': ('Loans (Liabilities)', ''),
       'Export Sales': ('Direct Income', 'Income Account'), 'Domestic Sales': ('Direct Income', 'Income Account'), 'Freight Charged': ('Direct Income', 'Income Account'), 'Duty Drawback': ('Indirect Income', ''), 'Freight and Clearing': ('Direct Expenses', ''), 'Packing Used': ('Direct Expenses', ''), 'Finishing Wages': ('Direct Expenses', ''),
       BANKC: ('Indirect Expenses', ''), 'Fairs and Samples': ('Indirect Expenses', ''), 'Salaries': ('Indirect Expenses', ''), 'Office Expenses': ('Indirect Expenses', '')}
F = Firm('Kashida Handicraft Exports', 'KHE', UP, 'Moradabad', '244001', 'Lajpat Nagar 8', I, P, ACC, pan='AARFK5583D', wh='Finished Store', whs=['Packing Hall'], income='Export Sales')
CUT = day('Mon 30 Nov 2026')

# ---------------------------------------------------------------- opening
FX = [(d_('12 Oct 2026'), 'KHE/E/61', PIN, D(18240), D('88.10'), 60), (d_('4 Nov 2026'), 'KHE/E/64', HUS, D(9450), D('101.60'), 45), (d_('17 Nov 2026'), 'KHE/E/66', OST, D(12800), D('102.20'), 60)]
fx_open(F, 'C', FX)
AR = [(d_('6 Nov 2026'), 'KHE/D/19', DEL, D(151200), 30)]
AP = [(d_('14 Nov 2026'), 'MR/88', BR1, D(286400), 30), (d_('9 Nov 2026'), 'PU/412', BR2, D(199500), 30), (d_('20 Nov 2026'), 'CP/77', BOX, D(37800), 30)]
F.open_bills('C', AR)
F.open_bills('S', AP)
X['stock'] = F.open_stock(CUT, [(LAN, 640, 742), (CAN, 1450, 268), (PLA, 520, 486), (TRA, 380, 312), (CTN, 210, 74, {'wh': 'Packing Hall'})])
BS = [(BANK, -1184600), ('Cash', 22400), ('Polishing Machines', 1260000), ('Fair Deposit Frankfurt', 340000), ('GST Refund Due', 418600), ('Input Tax CGST', 92300), ('Input Tax SGST', 92300), ('Packing Credit Loan', -1500000)]
PL = [('Export Sales', -14862000), ('Domestic Sales', -964000), ('Duty Drawback', -186400), (FXG, -74200), ('Cost of Goods Sold', 9384000), ('Freight and Clearing', 712000), ('Packing Used', 318000), ('Finishing Wages', 1148000), (BANKC, 96400), ('Fairs and Samples', 624000), ('Salaries', 936000), ('Office Expenses', 187200)]
X['profit'] = -sum(D(v) for _, v in PL)
X['capital'] = -F.open_rest(CUT, BS + PL, plug='Capital: Nazia Kashif')
X['open'] = F.snap(CUT, 'open')

# ---------------------------------------------------------------- week 1
TUE, WED, THU, FRI, SAT = [day(x) for x in ('Tue 1 Dec 2026', 'Wed 2 Dec 2026', 'Thu 3 Dec 2026', 'Fri 4 Dec 2026', 'Sat 5 Dec 2026')]
X['a1'] = fx_pay(F, TUE, 'ADV Pinewick', PIN, 7200, '88.60', BANK, [(BANKC, 1180)])  # 30% of the order PW-2291
X['b1'] = F.buy(TUE, 'MR/94', BR1, [(LAN, 400, 748)])
X['b2'] = F.buy(TUE, 'CP/81', BOX, [(CTN, 260, 75, {'wh': 'Packing Hall'})])
X['r1'] = fx_pay(F, WED, 'REC Hus', HUS, [('KHE/E/64', 9450)], '102.90', BANK, [(BANKC, 1460)])
PW = [(LAN, 936, 14), (CAN, 1200, '5.60'), (PLA, 240, '9.50')]  # as packed; the buyer ordered 960 lanterns
X['e1'] = fx_bill(F, THU, 'KHE/E/67', PIN, PW + [(FRT, 1, 1896)], '88.40', adv=[('ADV Pinewick', 7200)], site={'port_code': 'INNSA1', 'shipping_bill_number': '4417726', 'shipping_bill_date': THU, 'po_no': 'PW-2291'})
X['c1'] = F.issue(THU, [(CTN, 218)], 'Packing Used', wh='Packing Hall')
X['b3'] = F.buy(FRI, 'SC/1190', CHA, [(CLR, 1, 68400)])
X['d1'] = F.sell(FRI, 'KHE/D/20', DEL, [(TRA, 120, 465, {'acct': 'Domestic Sales'}), (CAN, 150, 390, {'acct': 'Domestic Sales'})])
F.pay(FRI, BR1, 286400, BANK, [('MR/88', 286400)])
F.pay(FRI, BR2, 199500, BANK, [('PU/412', 199500)])
X['r2'] = fx_pay(F, SAT, 'REC Pinewick', PIN, [('KHE/E/61', 18240)], '88.55', BANK, [(BANKC, 1520)])
X['week'] = F.snap(SAT, 'week')
X['left67'] = F.doc['KHE/E/67']['left']

# ---------------------------------------------------------------- hypercare
X['b4'] = F.buy(day('Mon 7 Dec 2026'), 'MR/97', BR1, [(LAN, 60, 748)])
X['e2'] = fx_bill(F, day('Tue 8 Dec 2026'), 'KHE/E/68', OST, [(PLA, 250, '9.20'), (TRA, 200, '6.75')], '102.50', site={'port_code': 'INNSA1', 'shipping_bill_number': '4419031', 'shipping_bill_date': day('Tue 8 Dec 2026'), 'po_no': 'OW-77810'})
X['c2'] = F.issue(day('Tue 8 Dec 2026'), [(CTN, 45)], 'Packing Used', wh='Packing Hall')
X['cn'] = fx_bill(F, day('Wed 9 Dec 2026'), 'KHE/E/67-CN', PIN, [(CAN, 24, '5.60')], '88.40', ret='KHE/E/67')
F.issue(day('Wed 9 Dec 2026'), [(CAN, 24)], 'Fairs and Samples')  # they never came back: broken over there
X['broken'] = money(D(24) * F.doc['KHE/E/67']['avg'][CAN, None])
X['r3'] = F.receive(day('Thu 10 Dec 2026'), DEL, 151200, BANK, [('KHE/D/19', 151200)])
F.journal(day('Fri 11 Dec 2026'), 'Drawback', [(BANK, 31260), ('Duty Drawback', -31260)])
END = day('Fri 11 Dec 2026')
X['end'] = F.snap(END, 'end')
X['open_fc'] = {b: (F.doc[b]['party'], F.doc[b]['left'], F.doc[b]['rate']) for b in ('KHE/E/66', 'KHE/E/67', 'KHE/E/68')}
MRATE = {'USD': D('88.90'), 'EUR': D('103.40')}
X['reval'] = sum(money(l * (MRATE[F.parties[p]['cur']] - r)) for p, l, r in X['open_fc'].values())
X['fxg'] = F.L.move(FXG, TUE, END)

# ================================================================ client files
po = [['#Purchase order PW-2291, Pinewick & Daughters, Portland'], [], ['#Your code', 'Item', 'Quantity', 'Unit', 'Price USD', 'Amount USD'], ['KH-101', LAN, 80, 'dozen', 168, 13440], ['KH-204', CAN, 100, 'dozen', '67.20', 6720], ['KH-310', PLA, 240, 'pieces', '9.50', 2280], ['#Total goods', '', '', '', '', 22440], [], ['Price: delivered to the port of Seattle, freight and insurance on your bill'], ['Payment: 30% now (7,200 with freight), 70% in 45 days after shipping'], ['Order total with freight, about USD 24,000']]
pk = [['#Packing hall, order PW-2291 (Irfan)'], [], ['#Cartons', 'Item', 'Pieces in a carton', 'Net kg each', 'Gross kg each'], ['1 to 78', LAN, 12, '15.60', '17.10'], ['79 to 178', CAN, 12, '10.80', '12.00'], ['179 to 218', PLA, 6, '9.90', '11.40'], [], ['Cartons in all', 218]]
X['pack'] = dict(cartons=218, net=78 * D('15.60') + 100 * D('10.80') + 40 * D('9.90'), gross=78 * D('17.10') + 100 * D('12.00') + 40 * D('11.40'))
ln = [['#Stock on 30 November 2026'], [], ['#Item', 'Place', 'Quantity', 'Unit', 'Rate', 'Value']]
for o in F.ops:
    if o['op'] == 'open_stock':
        ln += [[l[0], F._o(l).get('wh', F.wh), l[1], 'Nos', l[2], D(l[1]) * D(l[2])] for l in o['lines']]
ln.append(['#Total', '', '', '', '', X['stock']])
OPS, PUR = 1284000, 9384000 + X['stock'] - 1284000
fxinr = sum(F.doc[r[1]]['total'] for r in FX)
tb_ = [('Sundry Debtors Foreign', fxinr), ('Sundry Debtors India', sum(r[3] for r in AR)), ('Sundry Creditors', -sum(r[3] for r in AP)), ('Opening Stock (1 April)', OPS), ('Purchases', PUR)] + BS + [(a, v) for a, v in PL if a != 'Cost of Goods Sold'] + [('Capital: Nazia Kashif', -X['capital'])]
assert not sum(D(v) for _, v in tb_)
X['tally_total'] = sum(D(v) for _, v in tb_ if v > 0)
tal = [['#Kashida Handicraft Exports: Tally trial balance, 1 April to 30 November 2026'], [], ['#Ledger', 'Debit', 'Credit']] + [[a, v if v > 0 else '', -v if v < 0 else ''] for a, v in tb_] + [['#Total', X['tally_total'], X['tally_total']]]
bl = [['#Open bills'], [], ['#Date', 'Bill', 'Party', 'Currency', 'Amount', 'Rate on the bill', 'In rupees', 'Credit days', '']] + [[f'{r[0]:%d-%b-%Y}', r[1], r[2], P[r[2]]['cur'] if r[1] != 'KHE/E/64' else 'USD', r[3], r[4], F.doc[r[1]]['total'], r[5], 'they owe'] for r in FX] + [[f'{d:%d-%b-%Y}', b, n, 'INR', a, '', a, c, 'they owe'] for d, b, n, a, c in AR] + [[f'{d:%d-%b-%Y}', b, n, 'INR', a, '', a, c, 'we owe'] for d, b, n, a, c in AP]
sheet(os.path.join(OUT, 'Tally 30 November.xlsx'), {'Trial Balance': tal, 'Open bills': bl, 'Stock': ln, 'Parties': party_sheet(P)})
sheet(os.path.join(OUT, 'Order PW-2291.xlsx'), {'Order': po, 'Packing hall': pk})
for nm_, r in (('tally-trial-balance', tal), ('open-bills', bl), ('stock', ln), ('parties', party_sheet(P)), ('order-pw-2291', po), ('packing-hall', pk)):
    write_csv(os.path.join(OUT, f'imp-28-{nm_}.csv'), plain(r))

if __name__ == '__main__':
    print({k: str(v) if isinstance(v, Decimal) else v for k, v in X.items() if k not in ('open', 'week', 'end') and not (isinstance(v, dict) and 'avg' in v and 0)})
    n = {k: X[k] for k in ('stock', 'profit', 'capital', 'tally_total', 'reval', 'fxg')}
    n.update({f'{k} total': X[k]['total'] for k in ('b1', 'b2', 'b3', 'b4', 'd1', 'e1', 'e2', 'cn')})
    n.update({f'{k} bank': X[k]['bank'] for k in ('a1', 'r1', 'r2')})
    for s in ('open', 'week', 'end'):
        n.update(nums(s, X[s]))
    check_notes(('imp-28-kashida-coach-notes.md', n), ('imp-28-kashida-client-pack.md', {}))
