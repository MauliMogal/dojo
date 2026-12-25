"""Build the client files and the expected numbers for the Black Belt final: Nirjharika Pumps.

Unseen, timed, client only: a maker with serial numbers, a branch with its own GSTIN, an export, a recall, wishes that need a partner.
All companies, people, GSTINs, prices, exchange rates and figures are fictional practice data.
Run: python3 gr-k-build.py            (writes files/ and prints the expected numbers)
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'scripts'))
from caselib import *  # noqa: E402,F403
from datetime import timedelta  # noqa: E402

OUT = outdir()
X = {}
GJ, MP, RJ, OC = 'Gujarat', 'Madhya Pradesh', 'Rajasthan', 'Other Countries'
d_ = lambda t: datetime.strptime(t, '%d %b %Y').date()
BHA, UJJ, KOT, DEW, KAM = 'Bhavnagarika Agro Agencies', 'Malwika Borewell Centre', 'Hadotika Pump House', 'Narmadika Irrigation Stores', 'Kampalika Water Works Ltd'
CAS, COP, STM, SEA, PIP = 'Rajkotika Castings', 'Tamraka Wires Pvt Ltd', 'Laminika Stampings', 'Sealika Rubber Works', 'Jalvahika Pipes'
P = {BHA: party('C', GJ, 'Bhavnagar', '364001', 'AAGFB7718L'), UJJ: party('C', MP, 'Ujjain', '456010', 'AKNPU2245R'), KOT: party('C', RJ, 'Kota', '324005', 'AAEFH6630D'), DEW: party('C', MP, 'Dewas', '455001', 'BTWPN9981C'), KAM: party('C', OC, 'Kampala', '00000', cat='Overseas', country='Uganda', cur='USD'),
     CAS: party('S', GJ, 'Rajkot', '360003', 'AAJFR1190K'), COP: party('S', GJ, 'Vadodara', '390010', 'AAHCT5527P'), STM: party('S', GJ, 'Rajkot', '360002', 'ABNFL3304G'), SEA: party('S', GJ, 'Morbi', '363641', 'CEFPS6617H'), PIP: party('S', MP, 'Indore', '452015', 'AANFJ8852E')}
N3, N5, C3, C5, WI, S3, S5, SK, BE, PI, CB = 'Pump NP-3', 'Pump NP-5', 'Casting 3 HP', 'Casting 5 HP', 'Copper Wire', 'Stamping Set 3 HP', 'Stamping Set 5 HP', 'Seal Kit', 'Bearing Pair', 'Riser Pipe 3 m', 'Flat Cable 3 Core'
g18 = lambda n, h, u='Nos', **k: item(n, h, 18, u, **k)
I = {N3: g18(N3, '84137010', price=8900, group='Pumps', serial=1, income='Sales'), N5: g18(N5, '84137010', price=12400, group='Pumps', serial=1, income='Sales'), C3: g18(C3, '73259930', group='Parts'), C5: g18(C5, '73259930', group='Parts'), WI: g18(WI, '74081190', 'Kg', group='Parts'), S3: g18(S3, '85030090', group='Parts'), S5: g18(S5, '85030090', group='Parts'), SK: g18(SK, '84842000', group='Parts'), BE: g18(BE, '84821090', group='Parts'),
     PI: g18(PI, '39172390', price=640, group='Trading'), CB: g18(CB, '85444999', 'Meter', price=78, group='Trading')}
BOM = {N3: dict(qty=1, rm=[(C3, 1), (WI, D('3.2')), (S3, 1), (SK, 1), (BE, 1)], op=420), N5: dict(qty=1, rm=[(C5, 1), (WI, D('4.6')), (S5, 1), (SK, 1), (BE, 1)], op=520)}
MAIN, PARTS, IND, REP = 'Finished Pumps', 'Parts Store', 'Indore Branch', 'Repair and Recall'
BANK, SHOP, BC = 'Ajitika Bank CC', 'Assembly Cost Taken In', 'Bank Charges'
ACC = {BANK: ('Bank Accounts', 'Bank'), 'Winding Machines': ('Fixed Assets', ''), 'Deposits': ('Loans and Advances (Assets)', ''), 'Capital: Hansaben Ribadia': ('Equity', 'Equity'), 'Machine Loan': ('Loans (Liabilities)', ''), 'Export Sales': ('Direct Income', 'Income Account'), SHOP: ('Direct Expenses', ''), 'Workshop Wages': ('Direct Expenses', ''), 'Power': ('Direct Expenses', ''), 'Warranty Cost': ('Direct Expenses', ''),
       'Salaries': ('Indirect Expenses', ''), 'Indore Rent': ('Indirect Expenses', ''), 'Office Expenses': ('Indirect Expenses', ''), BC: ('Indirect Expenses', '')}
F = Firm('Nirjharika Pumps', 'NJP', GJ, 'Rajkot', '360004', 'Plot 52, Aji Vasahat', I, P, ACC, pan='AAMFN9036T', wh=MAIN, whs=[PARTS, REP])
F.boms, F.lots = BOM, {}
F.whs.append(IND)
G2 = branch(F, MP, 'Indore', '452010', 'AAMFN9036T', IND)
CUT = day('Mon 30 Nov 2026')


def sn(lot, pre, a, n):
    F.lots[lot] = [f'{pre}{i}' for i in range(a, a + n)]
    return lot


def pick(lot, a, n, **k):
    s = F.lots[lot][a:a + n]
    assert len(s) == n
    return {'batch': lot, 'sn': s, **k}


# ---------------------------------------------------------------- opening
AR = [(d_('3 Oct 2026'), 'NP/644', BHA, D(210040), 45), (d_('6 Nov 2026'), 'NP/701', BHA, D(146320), 45), (d_('28 Oct 2026'), 'NP/689', KOT, D(263376), 45), (d_('12 Nov 2026'), 'NPI/88', UJJ, D(75520), 30), (d_('19 Aug 2026'), 'NPI/61', DEW, D(41064), 30)]
AP = [(d_('9 Nov 2026'), 'RC/1190', CAS, D(188800), 30), (d_('14 Nov 2026'), 'TW/5528', COP, D(306210), 30), (d_('20 Nov 2026'), 'LS/337', STM, D(94400), 30), (d_('17 Nov 2026'), 'JP/2044', PIP, D(56640), 30)]
F.open_bills('C', AR)
F.open_bills('S', AP)
c3, c5 = D(1450) + D('3.2') * 865 + 1120 + 240 + 310 + 420, D(1980) + D('4.6') * 865 + 1640 + 240 + 310 + 520
X['c3'], X['c5'] = c3, c5
sn('L3', 'NP3-', 40101, 62)
sn('L5', 'NP5-', 50201, 18)
X['stock'] = F.open_stock(CUT, [(N3, 62, c3, {'batch': 'L3'}), (N5, 18, c5, {'batch': 'L5'}), (C3, 45, 1450, {'wh': PARTS}), (C5, 30, 1980, {'wh': PARTS}), (WI, 260, 865, {'wh': PARTS}), (S3, 52, 1120, {'wh': PARTS}), (S5, 24, 1640, {'wh': PARTS}), (SK, 110, 240, {'wh': PARTS}), (BE, 96, 310, {'wh': PARTS}), (PI, 340, 455), (CB, 2600, 52), (PI, 90, 455, {'wh': IND}), (CB, 700, 52, {'wh': IND})])
BS = [(BANK, D(-528600)), ('Cash', D(14300)), ('Winding Machines', D(1980000)), ('Deposits', D(120000)), ('Input Tax CGST', D(48200)), ('Input Tax SGST', D(48200)), ('Output Tax CGST', D(-39600)), ('Output Tax SGST', D(-39600)), ('Output Tax IGST', D(-52800)), ('Machine Loan', D(-740000))]
SAL, PUR, OPS = 14860000, None, 684000
X['cogs'] = D(9742000)
PUR = X['cogs'] - OPS + X['stock']
EXP = [('Workshop Wages', D(1286000)), ('Power', D(264000)), ('Warranty Cost', D(88400)), ('Salaries', D(1092000)), ('Indore Rent', D(192000)), ('Office Expenses', D(147600)), (BC, D(31200))]
PL = [('Sales', D(-SAL)), ('Cost of Goods Sold', X['cogs'])] + EXP
X['profit'] = -sum(v for _, v in PL)
X['capital'] = -F.open_rest(CUT, BS + PL, plug='Capital: Hansaben Ribadia')
X['open'] = F.snap(CUT, 'open')

# ---------------------------------------------------------------- week 1
TUE, WED, THU, FRI, SAT = [day(x) for x in ('Tue 1 Dec 2026', 'Wed 2 Dec 2026', 'Thu 3 Dec 2026', 'Fri 4 Dec 2026', 'Sat 5 Dec 2026')]
need = lambda fg, n: [(i, D(q) * n) for i, q in BOM[fg]['rm']]
X['s1'] = F.sell(TUE, 'NP/731', BHA, [(N3, 20, 8900, pick('L3', 0, 20)), (PI, 60, 640), (CB, 400, 78)])
X['trf'] = transfer(F, WED, [(PI, 100, 455), (CB, 800, 52)], receive=THU)
sn('L3B', 'NP3-', 40163, 24)
F.move(WED, need(N3, 24), PARTS, MAIN)
X['m1'] = F.make(WED, 'Assembly 1', N3, 24, need(N3, 24), extra=[(SHOP, D(420) * 24)], batch='L3B')
X['p1'] = F.buy(WED, 'TW/5590', COP, [(WI, 220, 872, {'wh': PARTS})])
X['s2'] = from_branch(F, F.sell, THU, 'NPI/97', UJJ, [(PI, 80, 640, {'wh': IND}), (CB, 500, 78, {'wh': IND})])
RATE = D('88.40')
X['e1'] = fx_bill(F, FRI, 'NP/E/12', KAM, [(N5, 16, 158, {**pick('L5', 0, 16), 'acct': 'Export Sales'}), (N3, 20, 112, {**pick('L3', 20, 20), 'acct': 'Export Sales'})], RATE, site={'port_code': 'INMUN1', 'shipping_bill_number': '7718204', 'shipping_bill_date': FRI})
F.receive(FRI, KOT, 263376, BANK, [('NP/689', 263376)])
F.pay(FRI, COP, 306210, BANK, [('TW/5528', 306210)])
sn('L5B', 'NP5-', 50219, 12)
F.move(SAT, need(N5, 12), PARTS, MAIN)
X['m2'] = F.make(SAT, 'Assembly 2', N5, 12, need(N5, 12), extra=[(SHOP, D(520) * 12)], batch='L5B')
X['s3'] = F.sell(SAT, 'NP/732', KOT, [(N3, 10, 8900, pick('L3', 40, 10)), (N5, 6, 12400, pick('L5B', 0, 6))])
X['week'] = F.snap(SAT, 'week')

# ---------------------------------------------------------------- hypercare: seals of assembly 1 leak
X['p2'] = F.buy(day('Mon 7 Dec 2026'), 'SR/418', SEA, [(SK, 80, 236, {'wh': PARTS})])
X['s4'] = F.sell(day('Mon 7 Dec 2026'), 'NP/733', BHA, [(N3, 14, 8900, pick('L3B', 0, 14))])
F.move(day('Tue 8 Dec 2026'), [(N3, 10, 'L3B')], MAIN, REP)
X['r1'] = F.sell(day('Wed 9 Dec 2026'), 'NP/733-CN', BHA, [(N3, 14, 8900, pick('L3B', 0, 14, wh=REP))], ret='NP/733')
F.issue(day('Wed 9 Dec 2026'), [(SK, 24)], 'Warranty Cost', PARTS)
X['e1p'] = fx_pay(F, day('Thu 10 Dec 2026'), 'REC Kampalika', KAM, [('NP/E/12', X['e1']['fc'])], '88.75', BANK, [(BC, 1650)])
F.move(day('Thu 10 Dec 2026'), [(N3, 24, 'L3B')], REP, MAIN)
X['s5'] = F.sell(day('Thu 10 Dec 2026'), 'NP/734', BHA, [(N3, 14, 8900, pick('L3B', 0, 14))])
X['end'] = F.snap(day('Fri 11 Dec 2026'), 'end')
X['gst_guj'] = {k: sum((X[s]['tax'].get(f'Output Tax {k}', D(0)) for s in ('s1', 's3', 's4', 's5')), D(0)) - X['r1']['tax'].get(f'Output Tax {k}', D(0)) + (X['trf'][1] if k == 'IGST' else 0) for k in ('CGST', 'SGST', 'IGST')}
X['gst_ind'] = {k: X['s2']['tax'].get(f'Output Tax {k}', D(0)) for k in ('CGST', 'SGST')}

# ================================================================ client files
G = {k: v['gstin'] for k, v in P.items() if v.get('gstin')}
BADG = {KOT: G[KOT][:8] + G[KOT][9] + G[KOT][8] + G[KOT][10:]}
assert BADG[KOT] != G[KOT]
par = [['#Name', 'Type', 'City', 'State', 'Pin', 'GSTIN', 'Days']] + [[n, 'Customer' if q['kind'] == 'C' else 'Supplier', q['city'], q['state'] if n != DEW else GJ, q['pin'] if q['pin'] != '00000' else '', BADG.get(n, G.get(n, '')), 45 if q['kind'] == 'C' else 30] for n, q in P.items()] + [['BHAVNAGARIKA AGRO', 'Customer', 'Bhavnagar', GJ, '364001', G[BHA], 45]]
due = [['#Date', 'Bill', 'Name', 'Amount', '']] + [[f'{d:%d-%b-%Y}', b, n if b != 'NP/701' else 'BHAVNAGARIKA AGRO', a, 'they owe'] for d, b, n, a, c in AR] + [[f'{d:%d-%b-%Y}', b, n, a, 'we owe'] for d, b, n, a, c in AP]
stk = [['#Item', 'Place', 'Quantity', 'Unit', 'Cost', 'Value', 'Serial numbers']]
for o in F.ops:
    if o['op'] == 'open_stock':
        for i, q, r, k in [(l[0], l[1], l[2], F._o(l)) for l in o['lines']]:
            s_ = F.lots.get(k.get('batch'))
            stk.append([i, 'Indore' if k.get('wh') == IND else 'Rajkot', q + (2 if i == N3 else 0), I[i]['uom'], r, (D(q) + (2 if i == N3 else 0)) * D(r), f'{s_[0]} to {s_[-1]}' + (', and NP3-40044, NP3-40071 (in repair)' if i == N3 else '') if s_ else ''])
X['sheet'] = X['stock'] + 2 * c3
stk.append(['#Total', '', '', '', '', X['sheet'], ''])
pl = [['#Parts for one pump (Jayesh)'], [], ['#Pump', 'Part', 'How much']] + [[k if i == 0 else '', a, (q if not (k == N5 and a == WI) else '5.1 kg, or 4.6 kg')] for k, b in BOM.items() for i, (a, q) in enumerate(b['rm'])] + [['Work and power: 420 for NP-3, 520 for NP-5']]
wish = [['#Wishes of the family, collected by Dhruv'], [], ['#No', 'Wish', 'Your basket', 'Why']] + [[i + 1, w, '', ''] for i, w in enumerate(['Two GST numbers in one system', 'Find a pump by its number: who has it, since when, warranty until', 'Our 40 service mechanics get their jobs on a phone app with GPS and photo', 'E-way bill for each truck', 'Price list for dealers, one for farmers', 'The testing bench writes its values into the pump\'s record by itself', 'Ask three suppliers for a price at once', 'Salary for 31 people', 'WhatsApp to the farmer when the pump is sold', 'A web shop for spare parts, with payment', 'Stop dealers who are 60 days late', 'All data since 2009'])]
X['wish'] = ['As Is: company addresses with GSTIN', 'As Is: serial number with warranty date', 'Partner: an app of its own', 'As Is: India Compliance', 'As Is: two price lists', 'Partner: an interface', 'As Is: Request for Quotation', 'As Is: Frappe HR, another app, another project', 'Partner: paid service and a connection. By mail: As Is', 'Partner, or later: the Webshop app exists, with work', 'As Is with a tweak: credit limit in rupees is there, days late need a workflow or a report. Also right: version 16 can stop bills when too much is overdue (Accounts Settings)', 'No: open balances, the rest stays readable in Tally']
T = [(a, D(v)) for a, v in BS + [('Capital: Hansaben Ribadia', -X['capital']), ('Sundry Debtors', sum(r[3] for r in AR)), ('Sundry Creditors', -sum(r[3] for r in AP)), ('Opening Stock 1 April', OPS), ('Purchases', PUR), ('Sales', -SAL)] + EXP]
assert not sum(v for _, v in T)
X['tally'] = sum(v for _, v in T if v > 0)
tal = [['#Tally trial balance 30 Nov 2026, Rajkot and Indore together', 'Dr', 'Cr']] + [[a, v if v > 0 else '', -v if v < 0 else ''] for a, v in T] + [['#Total', X['tally'], X['tally']]]
prc = [['#Prices, plus GST 18%'], [], ['#Item', 'Dealer', 'Farmer at the counter', 'For']] + [[N3, 8900, 9900, 'one'], [N5, 12400, 13800, 'one'], [PI, 640, 720, 'one'], [CB, 78, 90, 'a meter']]
tabs = {'Parties': par, 'Dues': due, 'Prices': prc, 'Stock': stk, 'Parts': pl, 'Tally': tal, 'Wishes': wish}
sheet(os.path.join(OUT, 'Nirjharika - all data 30 Nov.xlsx'), tabs)
write_csv(os.path.join(OUT, 'gr-k-all-data.csv'), sum(([[f'--- {k} ---']] + plain(v) + [[]] for k, v in tabs.items()), []))
open(os.path.join(OUT, 'Mail from Hansaben.txt'), 'w', encoding='utf-8').write(f"""From: Hansaben Ribadia, Nirjharika Pumps, Rajkot
Date: Monday 30 November 2026, 8.10 pm
Subject: Tomorrow

Jai Shri Krishna,

Dhruv, my grandson, put everything into one Excel file. I looked at it. There are mistakes in it. I will not tell you where.

We make borewell pumps since 1987. Rajkot makes, Indore sells pipes and cables to our dealers there.
- Rajkot: {F.gstin}, Plot 52, Aji Vasahat, Rajkot 360004
- Indore: {G2}, Nemawar Road, Indore 452010

This week our first export leaves, to Kampala. Thirty-six pumps. If the papers are wrong, they stand in Mundra and I pay for each day.

I have seen three software men. The first said yes to everything. The second spoke English for two hours. The third never came back. You are the fourth.

From tomorrow only one system. I don't need a colourful one. I need to know where each pump is.

Hansaben
""")

if __name__ == '__main__':
    print({k: str(v) if isinstance(v, Decimal) else v for k, v in X.items() if k not in ('open', 'week', 'end') and not (isinstance(v, dict) and 'avg' in v)})
    n = {k: X[k] for k in ('stock', 'sheet', 'cogs', 'profit', 'capital', 'tally')}
    n.update({f'{k} total': X[k]['total'] for k in ('s1', 's2', 's3', 's4', 's5', 'e1', 'p1', 'p2', 'r1')})
    n.update({'trf': X['trf'][0], 'trf tax': X['trf'][1], **{f'gg {k}': v for k, v in X['gst_guj'].items()}, **{f'gi {k}': v for k, v in X['gst_ind'].items()}, **{'g ' + k: G[k] for k in BADG}})
    for s in ('open', 'week', 'end'):
        n.update(nums(s, X[s]) if s != 'week' else {'week total': X[s]['total'], **{f'week party {a}': abs(v) for a, v in {**X[s]['ar'], **X[s]['ap']}.items()}})
    check_notes(('gr-k-coach-notes.md', n), ('gr-k-client-pack.md', {}))
