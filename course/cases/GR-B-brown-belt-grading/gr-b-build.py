"""Build the client files and the expected numbers for the Brown Belt grading: Karveerika Steel Furniture.

An unseen maker: two levels of parts, coating done outside, an order that must be promised, and a week with rejects.
All companies, people, GSTINs, prices and figures are fictional practice data.
Run: python3 gr-b-build.py            (writes files/ and prints the expected numbers)
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'scripts'))
from caselib import *  # noqa: E402,F403

OUT = outdir()
X = {}
MH, KA = 'Maharashtra', 'Karnataka'
d_ = lambda t: datetime.strptime(t, '%d %b %Y').date()
SCH, CLU, BEL, SCR = 'Ratnika Vidyamandir', 'Panchgangika Sports Club', 'Belagavika Office Mart', 'Shiroli Scrap Merchants'
TUB, SHE, COA, HAR = 'Tubika Steels', 'Patrika Sheet Metals', 'Rangika Powder Coaters', 'Hardwarika Stores'
P = {SCH: party('C', MH, 'Kolhapur', '416003'), CLU: party('C', MH, 'Kolhapur', '416008', 'AACAP6219K'), BEL: party('C', KA, 'Belagavi', '590001', 'AAMFB3387H'), SCR: party('C', MH, 'Shiroli', '416122', 'BWEPS7102D'),
     TUB: party('S', MH, 'Ichalkaranji', '416115', 'AAOFT5561C'), SHE: party('S', MH, 'Kolhapur', '416122', 'AAQFP1290L'), COA: party('S', MH, 'Shiroli', '416122', 'CDNPK4437G'), HAR: party('S', MH, 'Kolhapur', '416001', 'AFZPH2816R')}
TU, SH, WI, PA, TO, SE, LO, SC = 'Steel Tube 25x25', 'Steel Sheet 0.8 mm', 'Welding Wire', 'Powder Paint', 'Laminate Top', 'Screw Set', 'Lock Set', 'Steel Scrap'
FR, FC, DE, LK, CO = 'Desk Frame Raw', 'Desk Frame Coated', 'School Desk SD-2', 'Locker LK-6', 'Powder Coating'
JW, SHOP = 'Coating Charges', 'Workshop Cost Taken In'
r_ = lambda n, h, u: item(n, h, 18, u, group='Raw Material')
I = {TU: r_(TU, '73066100', 'Kg'), SH: r_(SH, '72091790', 'Kg'), WI: r_(WI, '73181500', 'Kg'), PA: r_(PA, '39079990', 'Kg'), TO: r_(TO, '44111200', 'Nos'), SE: r_(SE, '73181500', 'Set'), LO: r_(LO, '83014090', 'Set'), SC: item(SC, '72044900', 18, 'Kg', group='Scrap', income='Scrap Sales'),
     FR: item(FR, '94039900', 18, 'Nos', group='Parts'), FC: item(FC, '94039900', 18, 'Nos', group='Parts'), DE: item(DE, '94032010', 18, 'Nos', price=2450, group='Finished Goods'), LK: item(LK, '94031010', 18, 'Nos', price=4150, group='Finished Goods'), CO: item(CO, '998898', 18, 'Nos', False, expense=JW)}
BOM = {FR: dict(qty=10, rm=[(TU, 92), (WI, D('1.2'))], op=85, scrap=[(SC, 4, 30)]), FC: dict(qty=1, rm=[(FR, 1)]), DE: dict(qty=1, rm=[(FC, 1), (TO, 1), (SE, 1)], op=40), LK: dict(qty=1, rm=[(SH, 22), (LO, 6), (PA, D('0.6'))], op=260, scrap=[(SC, D('1.4'), 30)])}
RAW, PRT, FIN, YARD, OUTS, REJ = 'Raw Store', 'Parts Store', 'Finished Goods', 'Scrap Yard', 'At Coater', 'Rejected'
BANK = 'Rankalika Bank CC'
ACC = {BANK: ('Bank Accounts', 'Bank'), 'Machines': ('Fixed Assets', ''), 'Shed Deposit': ('Loans and Advances (Assets)', ''), 'Capital: Sunetra Mohite': ('Equity', 'Equity'), 'Machine Loan': ('Loans (Liabilities)', ''), 'Scrap Sales': ('Direct Income', ''), JW: ('Direct Expenses', ''), SHOP: ('Direct Expenses', ''),
       'Workshop Wages': ('Direct Expenses', ''), 'Power': ('Direct Expenses', ''), 'Repair Work': ('Direct Expenses', ''), 'Salaries': ('Indirect Expenses', ''), 'Shed Rent': ('Indirect Expenses', ''), 'Office Expenses': ('Indirect Expenses', '')}
F = Firm('Karveerika Steel Furniture', 'KSF', MH, 'Kolhapur', '416122', 'Shed 9, Shiroli MIDC', I, P, ACC, pan='AAIFK9043P', wh=FIN, whs=[RAW, PRT, YARD, OUTS, REJ])
F.boms = BOM
CUT = day('Mon 30 Nov 2026')

# ---------------------------------------------------------------- opening
AR = [(d_('12 Nov 2026'), 'KF/318', CLU, D(97940), 30), (d_('28 Oct 2026'), 'KF/301', BEL, D(144550), 30), (d_('24 Nov 2026'), 'KF/326', SCR, D(10620), 7)]
AP = [(d_('10 Nov 2026'), 'TS/1140', TUB, D(100536), 30), (d_('16 Nov 2026'), 'PS/77', SHE, D(48144), 30), (d_('21 Nov 2026'), 'RP/209', COA, D(9086), 15), (d_('2 Nov 2026'), 'HS/560', HAR, D(26432), 30)]
F.open_bills('C', AR)
F.open_bills('S', AP)
OP = [(TU, 520, 71, RAW), (SH, 610, 68, RAW), (WI, 14, 165, RAW), (PA, 22, 240, RAW), (TO, 80, 540, RAW), (SE, 150, 38, RAW), (LO, 96, 62, RAW), (SC, 120, 30, YARD), (FR, 26, 750, PRT), (FC, 18, 860, PRT), (DE, 11, 1478, FIN), (LK, 9, 2230, FIN)]
X['stock'] = F.open_stock(CUT, [(i, q, r, {'wh': w}) for i, q, r, w in OP])
BS = [(BANK, -212400), ('Cash', 9800), ('Machines', 1180000), ('Shed Deposit', 90000), ('Input Tax CGST', 21460), ('Input Tax SGST', 21460), ('Output Tax CGST', -33280), ('Output Tax SGST', -33280), ('Output Tax IGST', -11900), ('Machine Loan', -420000)]
OPS, PUR, SAL = 214000, 3186000, 6240000
EXP = [(JW, 214000), ('Workshop Wages', 986000), ('Power', 192000), ('Salaries', 624000), ('Shed Rent', 288000), ('Office Expenses', 71500)]
X['cogs'] = OPS + PUR - X['stock']
PL = [('Sales', -SAL), ('Scrap Sales', -41200), ('Cost of Goods Sold', X['cogs'])] + EXP
X['profit'] = -sum(D(v) for _, v in PL)
X['capital'] = -F.open_rest(CUT, BS + PL, plug='Capital: Sunetra Mohite')
X['open'] = F.snap(CUT, 'open')

# ---------------------------------------------------------------- the week
TUE, WED, THU, FRI, SAT = [day(x) for x in ('Tue 1 Dec 2026', 'Wed 2 Dec 2026', 'Thu 3 Dec 2026', 'Fri 4 Dec 2026', 'Sat 5 Dec 2026')]
op = lambda k, n: [(SHOP, D(BOM[k]['op']) * n)]
W = X['made'] = {}
start_wo(F, TUE, 'WO frames', FR, 20, bom_rm(F, FR, 20), RAW)
W['frames'] = finish_wo(F, WED, 'WO frames', FR, 19, bom_rm(F, FR, 20), op(FR, 20), [(SC, 11, 30)], wh=PRT, loss=1, scrapwh=YARD)
jw_send(F, WED, 'Coat 1', COA, CO, 110, [(FC, 40)], PRT, OUTS, due=THU)
X['p1'] = F.buy(WED, 'TS/1188', TUB, [(TU, 600, 73, {'wh': RAW})])
W['coated'] = jw_receive(F, THU, 'Coat 1', [(FC, 38, 2)], 110, JW, OUTS, wh=PRT, rej=REJ)[FC]
X['p2'] = F.buy(THU, 'RP/231', COA, [(CO, 40, 110)])
RMD = [(FC, 50), (TO, 50), (SE, 50)]
F.move(THU, [(FC, 50)], PRT, RAW)
start_wo(F, THU, 'WO desks', DE, 50, RMD, RAW)
W['desks'] = finish_wo(F, FRI, 'WO desks', DE, 50, RMD, op(DE, 50), wh=FIN)
X['s1'] = F.sell(FRI, 'S1 school', SCH, [(DE, 60, 2450)])
start_wo(F, FRI, 'WO lockers', LK, 5, bom_rm(F, LK, 5), RAW)
W['lockers'] = finish_wo(F, SAT, 'WO lockers', LK, 5, bom_rm(F, LK, 5), op(LK, 5), [(SC, 7, 30)], wh=FIN, scrapwh=YARD)
X['s2'] = F.sell(SAT, 'S2 club', CLU, [(LK, 12, 4150)])
F.receive(SAT, BEL, 144550, BANK, [('KF/301', 144550)])
F.pay(SAT, TUB, 100536, BANK, [('TS/1140', 100536)])
X['week'] = F.snap(SAT, 'week')

# ---------------------------------------------------------------- hypercare
X['r1'] = F.sell(day('Mon 7 Dec 2026'), 'R1 school', SCH, [(DE, 6, 2450, {'wh': REJ})], ret='S1 school')
X['s3'] = F.sell(day('Tue 8 Dec 2026'), 'S3 scrap', SCR, [(SC, 130, 34, {'wh': YARD})])
X['short'] = F.issue(day('Wed 9 Dec 2026'), [(TU, 35)], 'Stock Adjustment', RAW)
F.move(day('Thu 10 Dec 2026'), [(DE, 6)], REJ, FIN)  # welded again, good
F.issue(day('Thu 10 Dec 2026'), [(WI, 1)], 'Repair Work', RAW)
X['s4'] = F.sell(day('Thu 10 Dec 2026'), 'S4 school', SCH, [(DE, 6, 2450)])
X['end'] = F.snap(day('Thu 10 Dec 2026'), 'end')

# the promise: 60 desks by Friday
need = 60 - 11
X['plan'] = dict(make=need, coat=need - 18, raw=need - 18 - 26, top=need - 80)

# ================================================================ client files
G = {k: v['gstin'] for k, v in P.items() if v.get('gstin')}
BADG = {CLU: G[CLU][:4] + G[CLU][5] + G[CLU][4] + G[CLU][6:]}
assert BADG[CLU] != G[CLU]
par = [['#Name', 'Type', 'City', 'State', 'Pin', 'GSTIN']] + [[n, 'Customer' if q['kind'] == 'C' else 'Supplier', q['city'], q['state'], q['pin'], BADG.get(n, G.get(n, ''))] for n, q in P.items()] + [['Tubika Steel (Ichalkaranji)', 'Supplier', 'Ichalkaranji', MH, '416115', G[TUB]]]
due = [['#Date', 'Bill', 'Party', 'Amount', 'Days', '']] + [[f'{d:%d-%b-%Y}', b, n, a, c, 'they owe'] for d, b, n, a, c in AR] + [[f'{d:%d-%b-%Y}', b, n if b != 'TS/1140' else 'Tubika Steel (Ichalkaranji)', a, c, 'we owe'] for d, b, n, a, c in AP]
pc = [['#For one piece, by Raghu'], [], ['#Product', 'Needs', 'How much', 'Unit'], [FR, TU, '0.92', 'kg'], ['', WI, '0.12', 'kg'], ['', 'gives scrap', '0.4', 'kg'], [FC, FR, 1, 'piece'], ['', 'coating outside, Rangika, 110 a piece', '', ''], [DE, FC, 1, 'piece'], ['', TO, 1, 'piece'], ['', SE, 1, 'set'], [LK, SH, 22, 'kg'], ['', LO, 6, 'set'], ['', PA, '0.6', 'kg'], ['', 'gives scrap', '1.4', 'kg'], [], ['#Work in our shed, for one piece'], [FR, 85], [DE, 40], [LK, 260], [], ['Last tube order: 920 kg for 100 frames. Scrap counts 30 a kg.']]
stk = [['#Count of 30 Nov 2026', 'Place', 'Quantity', 'Unit', 'Rate', 'Value', 'Remark']] + [[i, w, q, I[i]['uom'], r, D(q) * D(r), ''] for i, q, r, w in OP]
stk += [[LK, 'Club, Kolhapur', 4, 'Nos', 2230, 8920, 'delivered 11 Nov, bill KF/318'], ['#Total', '', '', '', '', X['stock'] + 8920, '']]
X['sheet_stock'] = X['stock'] + 8920
T = [(a, D(v)) for a, v in BS + [('Capital: Sunetra Mohite', -X['capital']), ('Sundry Debtors', sum(r[3] for r in AR)), ('Sundry Creditors', -sum(r[3] for r in AP)), ('Opening Stock 1 April', OPS), ('Purchases', PUR), ('Sales', -SAL), ('Scrap Sales', -41200)] + EXP]
assert not sum(v for _, v in T)
X['tally'] = sum(v for _, v in T if v > 0)
tal = [['#Tally trial balance 30 Nov 2026', 'Dr', 'Cr']] + [[a, v if v > 0 else '', -v if v < 0 else ''] for a, v in T] + [['#Total', X['tally'], X['tally']]]
tabs = {'Parties': par, 'Dues': due, 'Parts list': pc, 'Stock': stk, 'Tally': tal}
sheet(os.path.join(OUT, 'Karveerika - all data 30 Nov.xlsx'), tabs)
write_csv(os.path.join(OUT, 'gr-b-all-data.csv'), sum(([[f'--- {k} ---']] + plain(v) + [[]] for k, v in tabs.items()), []))
open(os.path.join(OUT, 'Mail from Sunetra.txt'), 'w', encoding='utf-8').write(f"""From: Sunetra Mohite, Karveerika Steel Furniture, Kolhapur
Date: Monday 30 November 2026, 7.55 pm
Subject: Our data, and an order I am afraid of

Hello,

Here is everything in one Excel file: parties, dues, Raghu's parts list, today's count, and Tally from Dinkar.

About us. We make school desks and steel lockers. 22 people, one shed. GSTIN {F.gstin}, Shed 9, Shiroli MIDC, Kolhapur 416122. We weld the frames, Rangika coats them outside (one day), we put the desks together. Lockers we make and paint here.

Tomorrow a school will give us an order for 60 desks. They want them on Friday. In October I said yes to such an order and we were nine days late. I want to know the answer before I say yes.

My second wish: I want to know what one desk costs. Raghu says 1,300. Dinkar says 1,700. I sell at 2,450 plus GST.

We start with ERPNext tomorrow. No other system from then on.

Regards,
Sunetra
""")

if __name__ == '__main__':
    print({k: str(v) if isinstance(v, Decimal) else v for k, v in X.items() if k not in ('open', 'week', 'end')})
    n = {k: X[k] for k in ('stock', 'cogs', 'profit', 'capital', 'tally', 'short', 'sheet_stock')}
    n.update({f'{k} {x}': X[k][x] for k in ('s1', 's2', 's3', 's4', 'p1', 'p2', 'r1') for x in ('net', 'total')})
    n.update({'g ' + k: G[k] for k in BADG})
    n.update({f'cost {k}': money(v['rate']) for k, v in W.items()})
    for s in ('open', 'week', 'end'):
        n.update(nums(s, X[s]) if s != 'week' else {'week total': X[s]['total'], **{f'week party {a}': abs(v) for a, v in {**X[s]['ar'], **X[s]['ap']}.items()}})
    check_notes(('gr-b-coach-notes.md', n), ('gr-b-client-pack.md', {}))
