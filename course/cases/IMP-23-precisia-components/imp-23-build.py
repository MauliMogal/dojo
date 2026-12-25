"""Build the client files and the expected numbers for IMP-23 Precisia Auto Components.

Turned parts: bar to pin in the house, bush at an outside turner who sends the scrap back, both to a plater. A challan register that nobody reconciled.
All companies, people, GSTINs and figures are fictional practice data.
Run: python3 imp-23-build.py            (writes files/ and prints the expected numbers)
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'scripts'))
from caselib import *  # noqa: E402,F403

OUT = outdir()
X = {}
MH, GJ = 'Maharashtra', 'Gujarat'
d_ = lambda t: datetime.strptime(t, '%d %b %Y').date()
CHA, SAN, SCR = 'Chakanika Auto Systems Pvt Ltd', 'Sanandika Drives Ltd', 'Khedika Metal Traders'
BAR, PLA, TUR, TOO = 'Dehurika Bright Bars Pvt Ltd', 'Zincorika Platers', 'Alandika Turning Works', 'Moshika Tools Centre'
P = {CHA: party('C', MH, 'Chakan', '410501', 'AAKCC8814N'), SAN: party('C', GJ, 'Sanand', '382110', 'AAJCS2207Q'), SCR: party('C', MH, 'Khed', '410505', 'BEHPK6031L'), BAR: party('S', MH, 'Dehu Road', '412101', 'AAFCD4498T'), PLA: party('S', MH, 'Chakan', '410501', 'AAIFZ7715E'),
     TUR: party('S', MH, 'Alandi', '412105', 'CKUPT3340G'), TOO: party('S', MH, 'Moshi', '412105', 'AQSPM5582H')}
EN, HX, SC = 'EN8 Bright Bar 20 mm', 'Hex Bar 19 mm', 'Turning Scrap'
PM, PZ, BM, BZ = 'Pin PN-1104 machined', 'Pin PN-1104 zinc', 'Bush BX-220 machined', 'Bush BX-220 zinc'
PLT, TRN = 'Zinc Plating', 'CNC Turning Job Work'
JW, SHOP = 'Job Work Charges', 'Shop Floor Cost Taken In'
I = {EN: item(EN, '72155090', 18, 'Kg', group='Raw Material'), HX: item(HX, '72155090', 18, 'Kg', group='Raw Material'), SC: item(SC, '72044100', 18, 'Kg', group='Scrap', income='Scrap Sales'),
     PM: item(PM, '87089900', 18, 'Nos', group='Machined Parts'), BM: item(BM, '87089900', 18, 'Nos', group='Machined Parts'), PZ: item(PZ, '87089900', 18, 'Nos', price=D('24.5'), group='Finished Goods'), BZ: item(BZ, '87089900', 18, 'Nos', price=38, group='Finished Goods'),
     PLT: item(PLT, '998898', 18, 'Nos', False, expense=JW), TRN: item(TRN, '998898', 18, 'Nos', False, expense=JW), 'Inserts and Drills': item('Inserts and Drills', '82090090', 18, 'Nos', False, expense='Tools Used')}
BOM = {PM: dict(qty=100, rm=[(EN, 18)], op=3, scrap=[(SC, 5, 26)]), BM: dict(qty=100, rm=[(HX, 26)], scrap=[(SC, 9, 26)]), PZ: dict(qty=100, rm=[(PM, 100)]), BZ: dict(qty=100, rm=[(BM, 100)])}
RAW, MAC, WIP, FIN, YARD, ATP, ATT, REJ = 'Bar Store', 'Machined Store', 'Work In Progress', 'Finished Goods', 'Scrap Yard', 'At Plater', 'At Turner', 'Rejected'
BANK = 'Indrayanika Bank CC'
ACC = {BANK: ('Bank Accounts', 'Bank'), 'CNC Machines': ('Fixed Assets', ''), 'MIDC Deposit': ('Loans and Advances (Assets)', ''), 'Capital: Madhavi Deshmane': ('Equity', 'Equity'), 'Capital: Nikhil Deshmane': ('Equity', 'Equity'), 'Machine Loans': ('Loans (Liabilities)', ''), 'Scrap Sales': ('Direct Income', ''),
       SHOP: ('Direct Expenses', ''), JW: ('Direct Expenses', ''), 'Wages': ('Direct Expenses', ''), 'Power': ('Direct Expenses', ''), 'Tools Used': ('Direct Expenses', ''), 'Parts Lost Outside': ('Direct Expenses', ''), 'Salaries': ('Indirect Expenses', ''), 'Shed Rent': ('Indirect Expenses', ''), 'Office Expenses': ('Indirect Expenses', '')}
F = Firm('Precisia Auto Components', 'PAC', MH, 'Chakan', '410501', 'Gat 214, Nighoje Road', I, P, ACC, pan='AAVFP2290C', wh=RAW, whs=[MAC, YARD, ATP, ATT, REJ])
F.boms = BOM
CUT = day('Mon 30 Nov 2026')
PMC, BMC, PZC, BZC = D('15.2'), D('23.96'), D('16.35'), D('25.56')

# ---------------------------------------------------------------- opening
AR = [(d_('6 Oct 2026'), 'PA/511', CHA, D(346920), 60), (d_('10 Nov 2026'), 'PA/568', CHA, D(289100), 60), (d_('27 Oct 2026'), 'PA/540', SAN, D(224200), 45)]
AP = [(d_('12 Nov 2026'), 'DBB/2290', BAR, D(318600), 30), (d_('18 Nov 2026'), 'ZP/774', PLA, D(27140), 15), (d_('20 Nov 2026'), 'AT/91', TUR, D(38940), 15), (d_('9 Nov 2026'), 'MT/1180', TOO, D(24780), 30)]
F.open_bills('C', AR)
F.open_bills('S', AP)
ATPL, HEXT, OLDHEX, LOST = 4200, 520, 40, 300
OPQ = [(EN, 1460, 75, RAW), (HX, 390, 80, RAW), (HX, HEXT + OLDHEX, 80, ATT), (PM, 2600 + ATPL, PMC, MAC), (BM, 900, BMC, MAC), (PZ, 5200, PZC, FIN), (BZ, 1850, BZC, FIN), (SC, 640, 26, YARD)]
X['stock'] = F.open_stock(CUT, [(a, q, r, {'wh': w}) for a, q, r, w in OPQ])
BS = [(BANK, -388400), ('Cash', 18250), ('CNC Machines', 6240000), ('MIDC Deposit', 180000), ('Input Tax CGST', 38760), ('Input Tax SGST', 38760), ('Output Tax CGST', -44320), ('Output Tax SGST', -44320), ('Output Tax IGST', -34200), ('Machine Loans', -3150000), ('Capital: Nikhil Deshmane', -900000)]
OPS, PUR, SAL = 486000, 6248000, 13180000
EXP = [(JW, 1186000), ('Wages', 1452000), ('Power', 684000), ('Tools Used', 512000), ('Salaries', 936000), ('Shed Rent', 560000), ('Office Expenses', 84600)]
X['cogs'] = OPS + PUR - X['stock']
PL = [('Sales', -SAL), ('Cost of Goods Sold', X['cogs'])] + EXP
X['profit'] = -sum(D(v) for _, v in PL)
X['capital'] = -F.open_rest(CUT, BS + PL, plug='Capital: Madhavi Deshmane')
jw_send(F, CUT, 'Plater 1', PLA, PLT, D('1.15'), [(PZ, ATPL)], MAC, ATP, due=day('Wed 2 Dec 2026'))
X['open'] = F.snap(CUT, 'open')

# ---------------------------------------------------------------- week 1
TUE, WED, THU, FRI, SAT = [day(x) for x in ('Tue 1 Dec 2026', 'Wed 2 Dec 2026', 'Thu 3 Dec 2026', 'Fri 4 Dec 2026', 'Sat 5 Dec 2026')]
X['p1'] = F.buy(TUE, 'DBB/2341', BAR, [(EN, 1800, 75), (HX, 600, 82)])
start_wo(F, TUE, 'WO pins', PM, 6000, [(EN, 1080)], RAW)
jw_send(F, TUE, 'Plater 2', PLA, PLT, D('1.60'), [(BZ, 900)], MAC, ATP, due=FRI)
X['s1'] = F.sell(TUE, 'S1 Chakanika', CHA, [(PZ, 4000, D('24.5'), {'wh': FIN}), (BZ, 1000, 38, {'wh': FIN})])
X['b1'] = jw_receive(F, WED, 'Plater 1', [(PZ, 4140, 60)], D('1.15'), JW, ATP)
X['wo'] = finish_wo(F, THU, 'WO pins', PM, 5940, [(EN, 1080)], [(SHOP, 3 * 6000)], [(SC, 310, 26)], loss=60, wh=MAC)
jw_send(F, THU, 'Turner 1', TUR, TRN, D('5.50'), [(BM, 1500)], RAW, ATT, due=SAT)
X['s2'] = F.sell(THU, 'S2 Sanandika', SAN, [(PZ, 3000, D('24.5'), {'wh': FIN}), (BZ, 800, 38, {'wh': FIN})])
F.receive(THU, CHA, 346920, BANK, [('PA/511', 346920)])
jw_send(F, FRI, 'Plater 3', PLA, PLT, D('1.15'), [(PZ, 6000)], MAC, ATP, due=day('Tue 8 Dec 2026'))
X['b2'] = jw_receive(F, FRI, 'Plater 2', [(BZ, 896, 4)], D('1.60'), JW, ATP)
X['pb'] = F.buy(FRI, 'ZP/802', PLA, [(PLT, 4140, D('1.15')), (PLT, 896, D('1.60'))])
F.pay(FRI, BAR, 318600, BANK, [('DBB/2290', 318600)])
X['b3'] = jw_receive(F, SAT, 'Turner 1', [(BM, 1500, 0)], D('5.50'), JW, ATT, wh=MAC)
X['s3'] = F.sell(SAT, 'S3 scrap', SCR, [(SC, 900, 28, {'wh': YARD})])
X['tool'] = F.buy(SAT, 'MT/1204', TOO, [('Inserts and Drills', 1, 12600)])
X['week'] = F.snap(SAT, 'week')
X['at'] = {(w, k): (F.qty(k, w), F.value(w, k)) for w in (ATP, ATT) for k in (PM, BM, HX) if F.qty(k, w)}

# ---------------------------------------------------------------- hypercare
F.move(day('Mon 7 Dec 2026'), [(HX, OLDHEX)], ATT, RAW)
X['b4'] = jw_receive(F, day('Tue 8 Dec 2026'), 'Plater 3', [(PZ, 5976, 24)], D('1.15'), JW, ATP)
F.journal(day('Tue 8 Dec 2026'), '300 pins lost at the plater', [('Creditors', 300 * PMC, PLA), ('Parts Lost Outside', -300 * PMC)])
X['r1'] = F.sell(day('Wed 9 Dec 2026'), 'R1 Chakanika', CHA, [(PZ, 200, D('24.5'), {'wh': REJ})], ret='S1 Chakanika')
X['tb'] = F.buy(day('Thu 10 Dec 2026'), 'AT/104', TUR, [(TRN, 1500, D('5.50'))])
F.pay(day('Fri 11 Dec 2026'), PLA, 27140, BANK, [('ZP/774', 27140)])
X['end'] = F.snap(day('Fri 11 Dec 2026'), 'end')

# ================================================================ client files
CH = [  # challan, date, party, item, sent, unit, returns: (date, good, bad, scrap kg)
    ('C/1141', '14 Nov 2025', TUR, HX, 280, 'kg', [('29 Nov 2025', 900, 12, 81)]), ('C/1302', '6 Jul 2026', PLA, PM, 5000, 'pcs', [('10 Jul 2026', 4962, 38, '')]), ('C/1355', '18 Aug 2026', PLA, BM, 1600, 'pcs', [('24 Aug 2026', 1590, 10, '')]),
    ('C/1388', '11 Sep 2026', PLA, PM, 6000, 'pcs', [('17 Sep 2026', 5660, 40, '')]), ('C/1401', '24 Sep 2026', TUR, HX, 520, 'kg', [('6 Oct 2026', 2000, 0, 180)]), ('C/1436', '15 Oct 2026', PLA, PM, 5500, 'pcs', [('21 Oct 2026', 5460, 40, '')]),
    ('C/1470', '9 Nov 2026', PLA, BM, 1400, 'pcs', [('14 Nov 2026', 1392, 8, '')]), ('C/1488', '21 Nov 2026', TUR, HX, 520, 'kg', []), ('C/1495', '26 Nov 2026', PLA, PM, 4200, 'pcs', [])]
reg = [['#Job work challans, April 2026 to now (with one older). Kept by Ashok, stores'], [], ['#Challan', 'Date', 'To', 'Item', 'Sent', 'Unit', 'Back on', 'Good', 'Bad', 'Scrap back kg', 'Pending (Ashok)']]
for c, d, p, it, q, u, R in CH:
    pend = {'C/1141': '', 'C/1388': 300, 'C/1488': 520, 'C/1495': 4200}.get(c, 0)
    r = R[0] if R else ('', '', '', '')
    reg.append([c, d_(d).strftime('%d-%b-%Y'), 'Zincorika' if p == PLA else 'Alandi turner', it.replace(' machined', ''), q, u, d_(r[0]).strftime('%d-%b-%Y') if r[0] else '', r[1], r[2], r[3], pend])
stmt = [['#Stock of Precisia with us, 30 Nov 2026'], [], ['#From', 'Item', 'Quantity'], [PLA, 'PN-1104 pins, challan 1495', 4200], [TUR, 'Hex bar 19 mm, challan 1488', '520 kg'], [TUR, 'Hex bar 19 mm, old', '40 kg, since last year']]
bm = [['#Parts and material (Nikhil)'], [], ['#Part', 'Made from', 'For 100 pieces', 'Scrap back', 'Cost of work for a piece', 'Where'], ['PN-1104 machined', EN, '18 kg', '5 kg', 3, 'our CNC'], ['PN-1104 zinc', 'PN-1104 machined', '100', '', 1.15, PLA], ['BX-220 machined', HX, '26 kg', '9 kg', 5.5, TUR], ['BX-220 zinc', 'BX-220 machined', '100', '', 1.6, PLA], [], ['#Price', 'Rs'], ['PN-1104 zinc', 24.5], ['BX-220 zinc', 38]]
stk = [['#Stock count, 30 Nov 2026, in our own shed (Ashok)'], [], ['#Item', 'Quantity', 'Unit', 'Rate', 'Value']]
own = [(EN, 1460, 75), (HX, 390, 80), (PM, 2600, PMC), (BM, 900, BMC), (PZ, 5200, PZC), (BZ, 1850, BZC), (SC, 640, 26)]
X['own'] = sum(D(q) * D(r) for _, q, r in own)
stk += [[a, q, I[a]['uom'], r, D(q) * D(r)] for a, q, r in own] + [['#Total', '', '', '', X['own']]]
X['outside'] = X['stock'] - X['own']
tb_ = [('Sundry Debtors', sum(r[3] for r in AR)), ('Sundry Creditors', -sum(r[3] for r in AP)), ('Opening Stock (1 April)', OPS), ('Purchases', PUR), ('Sales', -SAL)] + BS + EXP + [('Capital: Madhavi Deshmane', -X['capital'])]
assert not sum(D(v) for _, v in tb_)
X['tally_total'] = sum(D(v) for _, v in tb_ if v > 0)
tal = [['#Precisia Auto Components: Tally trial balance, 1 April to 30 November 2026'], [], ['#Ledger', 'Debit', 'Credit']] + [[a, v if v > 0 else '', -v if v < 0 else ''] for a, v in tb_] + [['#Total', X['tally_total'], X['tally_total']]]
bl = [['#Open bills'], [], ['#Date', 'Bill', 'Party', 'Amount', 'Credit days', '']] + [[f'{d:%d-%b-%Y}', b, n, a, c, 'they owe'] for d, b, n, a, c in AR] + [[f'{d:%d-%b-%Y}', b, n, a, c, 'we owe'] for d, b, n, a, c in AP]
sheet(os.path.join(OUT, 'Tally 30 November.xlsx'), {'Trial Balance': tal, 'Bills': bl, 'Parties': party_sheet(P)})
sheet(os.path.join(OUT, 'Stock parts and challans.xlsx'), {'Stock': stk, 'Parts': bm, 'Challans': reg, 'From outside': stmt})
for nm_, r in (('tally-trial-balance', tal), ('open-bills', bl), ('parties', party_sheet(P)), ('stock', stk), ('parts', bm), ('challans', reg), ('stock-outside', stmt)):
    write_csv(os.path.join(OUT, f'imp-23-{nm_}.csv'), plain(r))

if __name__ == '__main__':
    print({k: str(v) if isinstance(v, Decimal) else v for k, v in X.items() if k not in ('open', 'week', 'end') and not (isinstance(v, dict) and 'avg' in v)})
    n = {k: X[k] for k in ('stock', 'own', 'outside', 'profit', 'capital', 'tally_total')}
    n.update({f'{k} total': X[k]['total'] for k in ('s1', 's2', 's3', 'p1', 'pb', 'tool', 'r1', 'tb')})
    for s in ('open', 'week', 'end'):
        n.update(nums(s, X[s]))
    check_notes(('imp-23-precisia-coach-notes.md', n), ('imp-23-precisia-client-pack.md', {}))
