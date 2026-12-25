"""Build the client files and the expected numbers for IMP-29 Nirmiti Ceramics: rescue of a half-built site.

The mess itself is a site backup in files/, made with imp-29-mess.py on a private test site. This script holds the truth: the books of the accountant,
the count in the yard, and what comes after the rescue.
All companies, people, GSTINs and figures are fictional practice data.
Run: python3 imp-29-build.py            (writes files/ and prints the expected numbers)
"""
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'scripts'))
from caselib import *  # noqa: E402,F403

OUT = outdir()
X = {}
GJ, MH, RJ = 'Gujarat', 'Maharashtra', 'Rajasthan'
d_ = lambda t: datetime.strptime(t, '%d %b %Y').date()
AGA, PUN, JAI, NAG = 'Agarika Tiles', 'Punerika Floors', 'Jaipurika Stone House', 'Nagarika Bath Gallery'
CLY, FRT = 'Gujaratika Clay Mines', 'Fritika Glazes Pvt Ltd'
P = {AGA: party('C', GJ, 'Ahmedabad', '380015', 'AAXFA5120K'), PUN: party('C', MH, 'Pune', '411037', 'AAKFP7734D'), JAI: party('C', RJ, 'Jaipur', '302013', 'ACRPJ2098M'), NAG: party('C', GJ, 'Rajkot', '360004', 'BDTPN6641C'),
     CLY: party('S', GJ, 'Wankaner', '363621', 'AAECG4406B'), FRT: party('S', GJ, 'Morbi', '363642', 'AADCF8213L')}
IVO, SLA, WAL, PAR = 'Floor Tile 600x600 Ivory', 'Floor Tile 600x600 Slate', 'Wall Tile 300x450 White', 'Parking Tile 400x400 Grey'
CLAY, FEL, FRI, CTN = 'Ball Clay', 'Feldspar', 'Glaze Frit', 'Tile Carton'
t_ = lambda n, h, p: item(n, h, 18, 'Box', price=p, group='Finished Goods')
I = {IVO: t_(IVO, '69072100', 340), SLA: t_(SLA, '69072100', 365), WAL: t_(WAL, '69072200', 215), PAR: t_(PAR, '69072100', 190), CLAY: item(CLAY, '25084090', 5, 'Tonne', group='Raw Material'), FEL: item(FEL, '25291010', 5, 'Tonne', group='Raw Material'),
     FRI: item(FRI, '32074000', 18, 'Kg', group='Raw Material'), CTN: item(CTN, '48191010', 5, 'Nos', group='Raw Material')}
BANK, KILN = 'Machhuka Bank CC', 'Kiln Cost Taken In'
ACC = {BANK: ('Bank Accounts', 'Bank'), 'Kiln and Presses': ('Fixed Assets', ''), 'Gas Company Deposit': ('Loans and Advances (Assets)', ''), 'Capital: Bharat Detroja': ('Equity', 'Equity'), 'Term Loan': ('Loans (Liabilities)', ''), KILN: ('Direct Expenses', ''), 'Gas and Fuel': ('Direct Expenses', ''),
       'Plant Wages': ('Direct Expenses', ''), 'Power': ('Direct Expenses', ''), 'Breakage': ('Direct Expenses', ''), 'Salaries': ('Indirect Expenses', ''), 'Transport Outward': ('Indirect Expenses', ''), 'Office Expenses': ('Indirect Expenses', '')}
F = Firm('Nirmiti Ceramics', 'NIR', GJ, 'Morbi', '363642', 'Survey 88, Lakhdhirpur Road', I, P, ACC, pan='AAMFN3357H', wh='Stores')
CUT = day('Mon 30 Nov 2026')

# ---------------------------------------------------------------- the truth on 30 November (accountant's Tally and the count)
AR = [(d_('8 Oct 2026'), 'NC/231', AGA, D(160480), 45), (d_('22 Oct 2026'), 'NC/240', JAI, D(96406), 45), (d_('3 Nov 2026'), 'NC/247', AGA, D(140420), 45), (d_('12 Nov 2026'), 'NC/251', PUN, D(60888), 45), (d_('19 Nov 2026'), 'NC/255', NAG, D(94164), 30), (d_('26 Nov 2026'), 'NC/258', JAI, D(111982), 45)]
AP = [(d_('14 Sep 2026'), 'SF/512', FRT, D(224200), 75), (d_('10 Oct 2026'), 'GC/91', CLY, D(62160), 60), (d_('5 Nov 2026'), 'SF/540', FRT, D(152220), 60)]
F.open_bills('C', AR)
F.open_bills('S', AP)
CNT = [(IVO, 1310, 246), (SLA, 640, 262), (WAL, 410, 149), (PAR, 980, 131), (CLAY, 71, 1465), (FEL, 29, 1900), (FRI, 1640, 86), (CTN, 3900, 9)]
X['stock'] = F.open_stock(CUT, CNT)
BS = [(BANK, -1864200), ('Cash', 31500), ('Kiln and Presses', 14850000), ('Gas Company Deposit', 640000), ('Input Tax CGST', 84310), ('Input Tax SGST', 84310), ('Input Tax IGST', 12600), ('Output Tax CGST', -118420), ('Output Tax SGST', -118420), ('Output Tax IGST', -96240), ('Term Loan', -6200000)]
PL = [('Sales', -18640000), ('Cost of Goods Sold', 9120000), ('Gas and Fuel', 3360000), ('Plant Wages', 1486000), ('Power', 1124000), ('Breakage', 74000), ('Salaries', 1012000), ('Transport Outward', 486000), ('Office Expenses', 138000)]
X['profit'] = -sum(D(v) for _, v in PL)
X['capital'] = -F.open_rest(CUT, BS + PL, plug='Capital: Bharat Detroja')
X['open'] = F.snap(CUT, 'open')

# ---------------------------------------------------------------- what stands in the messy site (entered by the old consultant and the office)
SLA2, PUN2 = 'FT 600 SLATE', 'Punerika Floor'
M_OPEN_AR = [('NC/201', AGA, 412000), ('NC/208', PUN, 286000), ('NC/208-A', PUN2, 286000)]
M_OPEN_AP = [('GC/77', CLY, 188000), ('SF/512', FRT, 224200)]
M_STOCK = [(IVO, 1240, 14736), (SLA, 640, 262), (SLA2, 220, 262), (WAL, 540, 148), (PAR, 700, 132), (CLAY, 62, 1450), (FEL, 38, 1900), (FRI, 48, 85), (CTN, 5200, 9)]
M_BILLS = [('8 Oct 2026', 'NC/231', AGA, IVO, 400, 340, 1), ('15 Oct 2026', 'NC/236', PUN, SLA, 300, 365, 1), ('22 Oct 2026', 'NC/240', JAI, WAL, 380, 215, 0), ('3 Nov 2026', 'NC/247', AGA, IVO, 350, 340, 1), ('12 Nov 2026', 'NC/251', PUN, WAL, 240, 215, 1), ('19 Nov 2026', 'NC/255', NAG, PAR, 420, 190, 0), ('26 Nov 2026', 'NC/258', JAI, SLA, 260, 360, 1)]
M_BUYS = [('10 Oct 2026', 'GC/91', CLY, CLAY, 40, 1480), ('5 Nov 2026', 'SF/540', FRT, FRI, 1500, 86)]
GAS = [('31 Oct 2026', 1240000), ('30 Nov 2026', 1168000)]
try:
    X['mess'] = json.load(open(os.path.join(OUT, '..', 'imp-29-mess-numbers.json')))
except FileNotFoundError:
    X['mess'] = {}

# ---------------------------------------------------------------- week 1 after the rescue
TUE, WED, THU, FRI_, SAT = [day(x) for x in ('Tue 1 Dec 2026', 'Wed 2 Dec 2026', 'Thu 3 Dec 2026', 'Fri 4 Dec 2026', 'Sat 5 Dec 2026')]
X['k1'] = F.make(TUE, 'Kiln lot 1', IVO, 900, [(CLAY, 16), (FEL, 7), (FRI, 430), (CTN, 900)], extra=[(KILN, 135000)])
X['s1'] = F.sell(TUE, 'S1 Agarika', AGA, [(IVO, 500, 340)])
X['p1'] = F.buy(WED, 'GC/104', CLY, [(CLAY, 50, 1490)])
F.receive(WED, AGA, 160480, BANK, [('NC/231', 160480)])
X['s2'] = F.sell(THU, 'S2 Punerika', PUN, [(SLA, 320, 365), (PAR, 200, 190)])
X['k2'] = F.make(FRI_, 'Kiln lot 2', WAL, 700, [(CLAY, 8), (FEL, 3), (FRI, 260), (CTN, 700)], extra=[(KILN, 54600)])
F.pay(FRI_, FRT, 224200, BANK, [('SF/512', 224200)])
X['s3'] = F.sell(SAT, 'S3 Jaipurika', JAI, [(WAL, 500, 215)])
F.receive(SAT, JAI, 96406, BANK, [('NC/240', 96406)])
X['b1'] = F.issue(SAT, [(IVO, 22)], 'Breakage')
X['week'] = F.snap(SAT, 'week')

# ---------------------------------------------------------------- hypercare
X['s4'] = F.sell(day('Mon 7 Dec 2026'), 'S4 Nagarika', NAG, [(PAR, 300, 190)])
X['r1'] = F.sell(day('Wed 9 Dec 2026'), 'R1 Nagarika', NAG, [(PAR, 40, 190)], ret='S4 Nagarika')
F.receive(day('Thu 10 Dec 2026'), NAG, 94164, BANK, [('NC/255', 94164)])
F.journal(day('Fri 11 Dec 2026'), 'Gas', [('Gas and Fuel', 412000), (BANK, -412000)])
X['end'] = F.snap(day('Fri 11 Dec 2026'), 'end')

# ================================================================ client files
NOTE = {IVO: '', FRI: '65 bags of 25 kg and one open bag, 15 kg', CTN: ''}
cn = [['#Count in the yard, 30 November 2026, evening (Jignesh, with two witnesses)'], [], ['#Item', 'Quantity', 'Unit', 'Cost per unit (accountant)', 'Value', 'Remark']] + [[i, q, I[i]['uom'], r, D(q) * D(r), NOTE.get(i, '')] for i, q, r in CNT] + [['#Total', '', '', '', X['stock'], '']]
tb_ = [('Sundry Debtors', sum(r[3] for r in AR)), ('Sundry Creditors', -sum(r[3] for r in AP)), ('Closing Stock', X['stock'])] + BS + PL + [('Capital: Bharat Detroja', -X['capital'])]
assert not sum(D(v) for _, v in tb_)
X['tally_total'] = sum(D(v) for _, v in tb_ if v > 0)
tal = [['#Nirmiti Ceramics: trial balance of the accountant (Tally), 1 April to 30 November 2026, stock counted'], [], ['#Ledger', 'Debit', 'Credit']] + [[a, v if v > 0 else '', -v if v < 0 else ''] for a, v in tb_] + [['#Total', X['tally_total'], X['tally_total']]]
bl = [['#Open bills by the accountant'], [], ['#Date', 'Bill', 'Party', 'Amount', 'Credit days', '']] + [[f'{d:%d-%b-%Y}', b, n, a, c, 'they owe'] for d, b, n, a, c in AR] + [[f'{d:%d-%b-%Y}', b, n, a, c, 'we owe'] for d, b, n, a, c in AP] + [[], ['#Paid in October and November (accountant)'], ['20-Oct-2026', 'NC/201', AGA, 412000, '', 'bank'], ['2-Nov-2026', 'GC/77', CLY, 188000, '', 'bank, paid by us'], ['10-Nov-2026', 'NC/208', PUN, 286000, '', 'bank'], ['18-Nov-2026', 'NC/236', PUN, 129210, '', 'bank']]
sheet(os.path.join(OUT, 'Accountant and yard 30 November.xlsx'), {'Trial Balance': tal, 'Bills': bl, 'Yard count': cn, 'Parties': party_sheet(P)})
for nm_, r in (('accountant-trial-balance', tal), ('accountant-bills', bl), ('yard-count', cn), ('parties', party_sheet(P))):
    write_csv(os.path.join(OUT, f'imp-29-{nm_}.csv'), plain(r))
open(os.path.join(OUT, 'Mail from Bharatbhai.txt'), 'w', encoding='utf-8').write(f"""From: Bharat Detroja, Nirmiti Ceramics, Morbi
Date: Friday 20 November 2026, 9.20 pm
Subject: Please look at our ERPNext, I am tired

Hello,

In September we gave our ERPNext to a freelancer, Hemal. He came with a laptop and a big smile. He took 1,60,000 and worked for five weeks. Since 9 November he doesn't pick up the phone.

What I have now:
- The site says I lost more than one crore in two months. I did not. I would have noticed.
- Since this morning nobody can save a bill. It asks for a second truck number. We have one truck for one bill!
- My accountant Paras has not looked at it once. He says: "I have Tally, I sleep well."
- I don't know who has a login.

Hemal left no paper. Nothing. My son says throw it away and start new. My office girl Komal cried last Friday, because she typed two months into it.

Tell me the truth: can this be saved, or not? And how long? From 1 December I want one system.

Bharat Detroja
GSTIN {F.gstin}
""")

if __name__ == '__main__':
    print({k: str(v) if isinstance(v, Decimal) else v for k, v in X.items() if k not in ('open', 'week', 'end', 'mess')})
    n = {k: X[k] for k in ('stock', 'profit', 'capital', 'tally_total', 'b1')}
    n.update({f'{k} total': X[k]['total'] for k in ('s1', 's2', 's3', 's4', 'p1', 'r1')})
    n.update({f'{k} cost': X[k]['cost'] for k in ('k1', 'k2')})
    for s in ('open', 'week', 'end'):
        n.update(nums(s, X[s]))
    check_notes(('imp-29-nirmiti-coach-notes.md', n), ('imp-29-nirmiti-client-pack.md', {}))
