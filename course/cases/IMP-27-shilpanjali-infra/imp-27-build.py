"""Build the client files and the expected numbers for IMP-27 Shilpanjali Infra Builders.

Three building sites, each with its own store and its own profit. Running bills by measurement, money kept back by the customers, an advance that is worked off.
All companies, people, GSTINs, rates and figures are fictional practice data.
Run: python3 imp-27-build.py            (writes files/ and prints the expected numbers)
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'scripts'))
from caselib import *  # noqa: E402,F403

OUT = outdir()
X = {}
MH = 'Maharashtra'
d_ = lambda t: datetime.strptime(t, '%d %b %Y').date()
SCH, GOD, CON, OLD = 'Dronika Shikshan Sanstha', 'Varunika Godowns LLP', 'Dindorika Nagar Parishad', 'Sinnarika Agro Mart'
CEM, STE, SAN, LAB, ELE, JCB = 'Cementika Traders', 'Lohapurika Steel', 'Godavarika Sand Supply', 'Kisanrao Gholapkar', 'Vidyutika Electricals', 'Khodkamika Earthmovers'
P = {SCH: party('C', MH, 'Nashik', '422005', 'AABTD4471M'), GOD: party('C', MH, 'Sinnar', '422103', 'AALFV6620C'), CON: party('C', MH, 'Dindori', '422202', 'AAALD0935G'), OLD: party('C', MH, 'Sinnar', '422103', 'AAGFS7718P'),
     CEM: party('S', MH, 'Nashik', '422009', 'AACFC3387D'), STE: party('S', MH, 'Jalna', '431203', 'AAFCL9914R'), SAN: party('S', MH, 'Niphad', '422303', 'BQSPG2206N'), LAB: party('S', MH, 'Nashik', '422003'), ELE: party('S', MH, 'Nashik', '422002', 'AAKFV5529H'), JCB: party('S', MH, 'Ozar', '422206', 'AJTPK8043E')}
RCC, BRK, PLA, EXC, PCC, SHT, BAS, ROA = 'RCC Work', 'Brick Work', 'Plaster Work', 'Excavation', 'Plain Concrete', 'Roof Sheet Work', 'Road Base', 'Concrete Road'
CMT, TMT, SND, AGG, FAB = 'Cement 50 kg Bag', 'TMT Steel 12 mm', 'River Sand', 'Aggregate 20 mm', 'Fly Ash Brick'
W = lambda n, sac, u: item(n, sac, 18, u, False, income='Contract Income')
S = lambda n, sac, exp, u='Nos': item(n, sac, 18, u, False, expense=exp)
LW, EW, MH_ = 'Labour Work', 'Electrical Sub-Contract', 'Excavator Hire'
I = {RCC: W(RCC, '995421', 'Cubic Meter'), BRK: W(BRK, '995421', 'Cubic Meter'), PLA: W(PLA, '995421', 'Square Meter'), EXC: W(EXC, '995433', 'Cubic Meter'), PCC: W(PCC, '995421', 'Cubic Meter'), SHT: W(SHT, '995421', 'Square Meter'), BAS: W(BAS, '995421', 'Cubic Meter'), ROA: W(ROA, '995421', 'Cubic Meter'),
     CMT: item(CMT, '25232930', 18, 'Bag', group='Site Material'), TMT: item(TMT, '72142090', 18, 'Kg', group='Site Material'), SND: item(SND, '25051019', 5, 'Brass', group='Site Material'), AGG: item(AGG, '25171010', 5, 'Brass', group='Site Material'), FAB: item(FAB, '68159910', 5, 'Nos', group='Site Material'),
     LW: S(LW, '995421', 'Labour Contractors'), EW: S(EW, '995421', 'Sub-Contractors'), MH_: S(MH_, '997313', 'Machine Hire', 'Hour')}
YARD, S1, S2, S3 = 'Main Yard', 'Site School', 'Site Godown', 'Site Road'
P1, P2, P3 = 'School Wing', 'Godown Sinnar', 'Road 17'
BANK, TDS, GTDS, CESS, TPAY, USED = 'Gautamika Bank CC', 'TDS Receivable', 'GST TDS Receivable', 'Labour Cess Paid', 'TDS Payable Contractors', 'Site Material Used'
ACC = {BANK: ('Bank Accounts', 'Bank'), 'Site Cash School': ('Cash In Hand', 'Cash'), 'Site Cash Road': ('Cash In Hand', 'Cash'), 'Mixers and Shuttering': ('Fixed Assets', ''), 'Tender Deposits': ('Loans and Advances (Assets)', ''), TDS: ('Loans and Advances (Assets)', ''), GTDS: ('Loans and Advances (Assets)', ''), TPAY: ('Duties and Taxes', ''),
       'Capital: Vilas Aherrao': ('Equity', 'Equity'), 'Machine Loan': ('Loans (Liabilities)', ''), 'Contract Income': ('Direct Income', 'Income Account'), USED: ('Direct Expenses', ''), 'Labour Contractors': ('Direct Expenses', ''), 'Sub-Contractors': ('Direct Expenses', ''), 'Machine Hire': ('Direct Expenses', ''), 'Site Expenses': ('Direct Expenses', ''), CESS: ('Direct Expenses', ''), 'Material Lost': ('Direct Expenses', ''),
       'Salaries': ('Indirect Expenses', ''), 'Office Expenses': ('Indirect Expenses', '')}
F = Firm('Shilpanjali Infra Builders', 'SIB', MH, 'Nashik', '422010', 'Office 6, Untwadi Road', I, P, ACC, pan='AAPFS2261J', wh=YARD, whs=[S1, S2, S3], income='Contract Income')
CUT = day('Mon 30 Nov 2026')
pr = lambda p: {'project': p}

# ---------------------------------------------------------------- the three orders (rate card of each customer)
BOQ = {P1: (SCH, 'DSS/WO/118', {RCC: (640, 7850), BRK: (310, 6240), PLA: (4200, 345)}), P2: (GOD, 'VG/2026/07', {EXC: (1450, 285), PCC: (160, 5900), RCC: (420, 8100), SHT: (2600, 1180)}), P3: (CON, 'DNP/PWD/17', {EXC: (2900, 240), BAS: (860, 2350), ROA: (510, 6950)})}
X['orders'] = {p: sum(D(q) * r for q, r in b[2].values()) for p, b in BOQ.items()}
DONE = {P1: {RCC: 356, BRK: 96, PLA: 0}, P2: {EXC: 1450, PCC: 118, RCC: 64, SHT: 0}, P3: {EXC: 1850, BAS: 420, ROA: 0}}

# ---------------------------------------------------------------- opening
RET = {}
for p, n in ((P1, 3), (P2, 2), (P3, 2)):
    RET[p] = sum(D(q) * BOQ[p][2][i][1] for i, q in DONE[p].items())
X['billed'] = dict(RET)
AR = [(d_('14 Nov 2026'), 'SCH/RA3', SCH, D(779700), 30), (d_('15 Nov 2026'), 'SCH/RET', SCH, money(RET[P1] * D('0.05')), 700), (d_('9 Nov 2026'), 'GOD/RA2', GOD, D(466125), 30), (d_('9 Nov 2026'), 'GOD/RET', GOD, money(RET[P2] * D('0.05')), 560), (d_('20 Nov 2026'), 'ROAD/RA2', CON, D(678000), 45), (d_('20 Nov 2026'), 'ROAD/RET', CON, money(RET[P3] * D('0.05')), 800), (d_('8 Dec 2025'), 'OLD/RET', OLD, D(214600), 365)]
AP = [(d_('6 Nov 2026'), 'CT/2281', CEM, D(188800), 30), (d_('18 Nov 2026'), 'LP/907', STE, D(354000), 45), (d_('12 Nov 2026'), 'GS/144', SAN, D(63000), 15), (d_('10 Nov 2026'), 'VE/66', ELE, D(141600), 30)]
F.open_bills('C', AR)
F.open_bills('S', AP)
STK = [(CMT, 260, 312, YARD), (TMT, 3400, 54, YARD), (CMT, 85, 312, S1), (TMT, 2150, 54, S1), (SND, 6, 7200, S1), (AGG, 5, 3900, S1), (FAB, 9200, 6.5, S1), (CMT, 110, 312, S2), (TMT, 4300, 54, S2), (SND, 4, 7200, S2), (AGG, 7, 3900, S2), (CMT, 60, 312, S3), (AGG, 31, 3900, S3), (SND, 9, 7200, S3)]
X['stock'] = F.open_stock(CUT, [(i, q, r, {'wh': w}) for i, q, r, w in STK])
ADV = 600000
BS = [(BANK, -684200), ('Cash', 21400), ('Site Cash School', 18600), ('Site Cash Road', 12300), ('Mixers and Shuttering', 1840000), ('Tender Deposits', 425000), (TDS, 186400), (GTDS, 34800), ('Input Tax CGST', 48200), ('Input Tax SGST', 48200), ('Output Tax CGST', -96100), ('Output Tax SGST', -96100), (TPAY, -14200), ('Machine Loan', -980000), ('Debtors', -ADV, CON)]
PLP = {P1: [('Contract Income', -RET[P1]), (USED, 1482000), ('Labour Contractors', 846000), ('Sub-Contractors', 240000), ('Machine Hire', 38000), ('Site Expenses', 96400)], P2: [('Contract Income', -RET[P2]), (USED, 742000), ('Labour Contractors', 318000), ('Machine Hire', 214000), ('Site Expenses', 51200)], P3: [('Contract Income', -RET[P3]), (USED, 604000), ('Labour Contractors', 236000), ('Machine Hire', 318000), ('Site Expenses', 44800), (CESS, 14310)]}
PL = [(a, v, None, pr(p)) for p, r in PLP.items() for a, v in r] + [('Salaries', 684000), ('Office Expenses', 143600)]
X['profit'] = -sum(D(l[1]) for l in PL)
X['capital'] = -F.open_rest(CUT, BS + PL, plug='Capital: Vilas Aherrao')
X['open'] = F.snap(CUT, 'open')

# ---------------------------------------------------------------- week 1
TUE, WED, THU, FRI, SAT = [day(x) for x in ('Tue 1 Dec 2026', 'Wed 2 Dec 2026', 'Thu 3 Dec 2026', 'Fri 4 Dec 2026', 'Sat 5 Dec 2026')]


def ra(d, name, p, now, **kw):
    """A running bill: total work so far minus what was billed before."""
    b = BOQ[p]
    l = [(i, D(q) - DONE[p][i], b[2][i][1], pr(p)) for i, q in now.items() if D(q) - DONE[p][i]]
    r = F.sell(d, name, b[0], l, **kw)
    DONE[p].update(now)
    r['ret'], r['tds2'] = money(r['net'] * D('0.05')), money(r['net'] * D('0.02'))
    r['lines'] = [(i, q) for i, q, *_ in l]
    return r


F.move(TUE, [(CMT, 180), (TMT, 1800)], YARD, S1)
X['p1'] = F.buy(TUE, 'CT/2316', CEM, [(CMT, 400, 318, {'wh': YARD})])
X['p2'] = F.buy(TUE, 'GS/151', SAN, [(SND, 5, 7300, {'wh': S1}), (AGG, 12, 3950, {'wh': S3})])
X['s1'] = ra(WED, 'SCH/RA4', P1, {RCC: 412, BRK: 148})
F.move(WED, [(CMT, 120)], YARD, S2)
r = X['ra2'] = {'bill': 708000, 'net': 600000, 'tds': 12000, 'gtds': 12000, 'cess': 6000, 'adv': 60000}
r['ret'] = 30000  # is in the bill ROAD/RET already
r['bank'] = r['bill'] - r['ret'] - r['tds'] - r['gtds'] - r['cess'] - r['adv']
F.receive(THU, CON, r['bank'], BANK, [('ROAD/RA2', r['bill'] - r['ret'] - r['adv'])], ded=[(TDS, r['tds']), (GTDS, r['gtds']), (CESS, r['cess'], pr(P3))])
F.pay(THU, STE, 354000, BANK, [('LP/907', 354000)])
F.pay(THU, SAN, 63000, BANK, [('GS/144', 63000)])
X['l1'] = F.buy(FRI, 'KG/41', LAB, [(LW, 1, 78400, pr(P1)), (LW, 1, 46200, pr(P2)), (LW, 1, 22600, pr(P3))], tds=(TPAY, 1472))
X['e1'] = F.buy(FRI, 'VE/71', ELE, [(EW, 1, 96000, pr(P1))], tds=(TPAY, 1920))
X['j1'] = F.buy(FRI, 'KE/308', JCB, [(MH_, 38, 1150, pr(P3)), (MH_, 9, 1150, pr(P2))], tds=(TPAY, 1081))
F.move(FRI, [(TMT, 900)], S2, S1)
USE = {P1: (S1, [(CMT, 214), (TMT, 3950), (SND, 7), (AGG, 4), (FAB, 6900)]), P2: (S2, [(CMT, 148), (TMT, 1260), (SND, 2.5), (AGG, 4)]), P3: (S3, [(CMT, 32), (AGG, 26), (SND, 3)])}
X['use'] = {p: F.issue(SAT, l, USED, wh=w, dim=pr(p), name=f'Used {p}') for p, (w, l) in USE.items()}
F.journal(SAT, 'School cash', [('Site Expenses', 11850, None, pr(P1)), ('Site Cash School', -11850)])
F.journal(SAT, 'Road cash', [('Site Expenses', 9400, None, pr(P3)), ('Site Cash Road', -9400)])
X['s2'] = ra(SAT, 'ROAD/RA3', P3, {EXC: 2340, BAS: 610})
X['week'] = F.snap(SAT, 'week')

# ---------------------------------------------------------------- hypercare
MON = day('Mon 7 Dec 2026')
X['cn'] = F.sell(MON, 'SCH/RA4-CN', SCH, [(RCC, 12, 7850, pr(P1))], ret='SCH/RA4')
DONE[P1][RCC] -= 12
F.receive(day('Tue 8 Dec 2026'), OLD, 214600, BANK, [('OLD/RET', 214600)])
X['lost'] = F.issue(day('Wed 9 Dec 2026'), [(TMT, 380)], 'Material Lost', wh=S2, dim=pr(P2), name='Steel short')
a = X['s1']['total'] - X['cn']['total']
net = X['s1']['net'] - X['cn']['net']
X['ra4'] = dict(left=a, net=net, ret=(net * D('0.05')).quantize(D(1)), tds=(net * D('0.02')).quantize(D(1)))
X['ra4']['bank'] = a - X['ra4']['ret'] - X['ra4']['tds']
F.receive(day('Thu 10 Dec 2026'), SCH, 779700 - 13800 + X['ra4']['bank'], BANK, [('SCH/RA3', 779700), ('SCH/RA4', a - X['ra4']['ret'])], ded=[(TDS, 13800 + X['ra4']['tds'])])
F.move(day('Thu 10 Dec 2026'), [(CMT, 25)], S3, YARD)
END = day('Fri 11 Dec 2026')
X['end'] = F.snap(END, 'end')
X['proj'] = {}
for p, v in F.by('project', CUT, END).items():
    inc = -v.get('Contract Income', D(0))
    cost = sum((a for k, a in v.items() if k != 'Contract Income'), D(0))
    X['proj'][p] = (inc, cost, inc - cost, D(BOQ[p][2] and sum(D(DONE[p][i]) * r for i, (q, r) in BOQ[p][2].items())), X['orders'][p])
X['ret_all'] = {p: money(sum(D(DONE[p][i]) * r for i, (q, r) in BOQ[p][2].items()) * D('0.05')) for p in BOQ}

# ================================================================ client files
PER = {TMT: ('rods', D('10.66'))}
ss = [['#Store sheets of the three sites, 30 November 2026 (written by the storekeepers)'], [], ['#Place', 'What', 'How much', 'Counted in', 'Rate in the books']]
WR = {(TMT, S1): (202, 'rods of 12 m'), (TMT, S2): (4300, 'kg'), (TMT, YARD): (3400, 'kg'), (SND, S1): (600, 'cubic feet'), (AGG, S3): (31, 'brass'), (CMT, S2): ('5.5', 'tonnes')}
for i, q, r, w in STK:
    v = WR.get((i, w), (q, {'Bag': 'bags', 'Kg': 'kg', 'Brass': 'brass', 'Nos': 'pieces'}[I[i]['uom']]))
    ss.append([w, i, v[0] if not isinstance(v[0], str) else float(v[0]), v[1], r])
ss += [[], ['One 12 m rod of 12 mm: 10.66 kg (from the steel maker\'s table)'], ['1 brass = 100 cubic feet']]
bq = []
for p, (c, wo, b) in BOQ.items():
    bq += [[f'#{p}: {c}, work order {wo}'], ['#Work', 'Unit', 'Ordered', 'Rate', 'Amount', 'Measured till 30 Nov (all bills together)']] + [[i, I[i]['uom'], q, r, D(q) * r, {P1: {RCC: 356, BRK: 96, PLA: 0}, P2: {EXC: 1450, PCC: 118, RCC: 64, SHT: 0}, P3: {EXC: 1850, BAS: 420, ROA: 0}}[p][i]] for i, (q, r) in b.items()] + [['#Total', '', '', '', X['orders'][p]], []]
MS = [['#Measurement book, Engineer Rohit'], [], ['#Date', 'Site', 'Work', 'Total so far'], ['2-Dec', P1, RCC, 412], ['2-Dec', P1, BRK, 148], ['5-Dec', P3, EXC, 2340], ['5-Dec', P3, BAS, 610]]
tl = [('Sundry Debtors', sum(r[3] for r in AR if '/RET' not in r[1])), ('Retention Money', sum(r[3] for r in AR if '/RET' in r[1])), ('Advance from Dindorika', -ADV), ('Sundry Creditors', -sum(r[3] for r in AP)), ('Site Stock', X['stock'])] + [l[:2] for l in BS if l[0] != 'Debtors'] + [('Capital: Vilas Aherrao', -X['capital'])]
agg = {}
for l in PL:
    agg[l[0]] = agg.get(l[0], 0) + D(l[1])
tl += list(agg.items())
assert not sum(D(v) for _, v in tl)
X['tally_total'] = sum(D(v) for _, v in tl if v > 0)
tal = [['#Shilpanjali Infra Builders: Tally trial balance, 1 April to 30 November 2026'], [], ['#Ledger', 'Debit', 'Credit']] + [[a, v if v > 0 else '', -v if v < 0 else ''] for a, v in tl] + [['#Total', X['tally_total'], X['tally_total']]]
KIND = {'RET': 'kept back, due when the guarantee ends'}
bl = [['#Open bills'], [], ['#Date', 'Bill', 'Party', 'Amount', 'Credit days', '']] + [[f'{d:%d-%b-%Y}', b, n, a, c, KIND['RET'] if '/RET' in b else 'they owe'] for d, b, n, a, c in AR] + [[f'{d:%d-%b-%Y}', b, n, a, c, 'we owe'] for d, b, n, a, c in AP]
ps = [['#Income and cost by site, 1 April to 30 November (Mangala\'s own sheet)'], [], ['#', *PLP]] + [[a, *[sum((abs(D(v)) for k, v in PLP[p] if k == a), D(0)) or '' for p in PLP]] for a in ('Contract Income', USED, 'Labour Contractors', 'Sub-Contractors', 'Machine Hire', 'Site Expenses', CESS)]
sheet(os.path.join(OUT, 'Tally 30 November.xlsx'), {'Trial Balance': tal, 'Open bills': bl, 'By site': ps, 'Parties': party_sheet(P)})
sheet(os.path.join(OUT, 'Work orders and site stores.xlsx'), {'Work orders': bq, 'Site stores': ss})
for nm_, r in (('tally-trial-balance', tal), ('open-bills', bl), ('by-site', ps), ('parties', party_sheet(P)), ('work-orders', bq), ('site-stores', ss)):
    write_csv(os.path.join(OUT, f'imp-27-{nm_}.csv'), plain(r))
assert money(D(202) * D('10.66')) - 2150 < 4 and D('5.5') * 1000 / 50 == 110

if __name__ == '__main__':
    print({k: str(v) if isinstance(v, Decimal) else v for k, v in X.items() if k not in ('open', 'week', 'end') and not (isinstance(v, dict) and 'avg' in v)})
    print({k: str(X[k]['total']) for k in ('s1', 's2', 'cn')}, X['s1']['lines'], X['s2']['lines'])
    n = {k: X[k] for k in ('stock', 'profit', 'tally_total')}
    n.update({f'{k} total': X[k]['total'] for k in ('s1', 's2', 'p1', 'p2', 'cn')})
    for s in ('open', 'week', 'end'):
        n.update(nums(s, X[s]))
    check_notes(('imp-27-shilpanjali-coach-notes.md', n), ('imp-27-shilpanjali-client-pack.md', {}))
