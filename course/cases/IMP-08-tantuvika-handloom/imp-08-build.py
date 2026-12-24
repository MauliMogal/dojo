"""Build the client files and the expected numbers for IMP-08 Tantuvika Handloom Boutique.

A broken stock sheet to ERPNext with item variants, a shop counter and a craft fair.
All companies, people, GSTINs and figures are fictional practice data.
Run: python3 imp-08-build.py            (writes files/ and prints the expected numbers)
"""
import os
import sys
from itertools import cycle

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'scripts'))
from caselib import *  # noqa: E402,F403
import openpyxl  # noqa: E402
from openpyxl.styles import Alignment, Font, PatternFill  # noqa: E402

OUT = outdir()
X = {}
G = {'Tantuvika Handloom Boutique': gstin('08', 'BMQPR4482K'), 'Tanabana Weavers Collective LLP': gstin('23', 'AAQFT6015C'),
     'Chhapakar Prints': gstin('08', 'CLWPS3397D'), 'Rangmala Haveli Hotels Pvt Ltd': gstin('08', 'AAHCR9174B')}
US, TWC, CHP, HOT = G

# ---------------------------------------------------------------- items
KUR, SHI, JAC, SAR, DUP, BAG = 'Cotton Kurta', 'Handloom Shirt', 'Quilted Jacket', 'Block Print Saree', 'Chanderi Dupatta', 'Potli Bag'
# template: (HSN, cost, price before GST, sizes, colours)
T = {
    KUR: ('621142', 950, 1800, ['S', 'M', 'L', 'XL'], ['Indigo', 'Maroon', 'Mustard']),
    SHI: ('620520', 880, 1600, ['M', 'L', 'XL'], ['White', 'Off White']),
    JAC: ('620432', 1650, 2900, ['S', 'M', 'L'], ['Indigo', 'Maroon']),
    SAR: ('520852', 2700, 4600, [], ['Indigo', 'Maroon', 'Mustard', 'Off White']),
    DUP: ('621410', 640, 1200, [], ['Indigo', 'Maroon', 'Mustard', 'White']),
    BAG: ('420222', 190, 400, [], []),
}
IND, MAR, MUS, WHI, OFF = 'Indigo', 'Maroon', 'Mustard', 'White', 'Off White'
SHOP, STORE, FAIR = 'Shop', 'Store Room', 'Fair'
# true stock on the night of 5 Dec: (template, colour, size) -> (shop, store room)
STOCK = {
    (KUR, IND, 'S'): (3, 4), (KUR, IND, 'M'): (5, 8), (KUR, IND, 'L'): (4, 6), (KUR, IND, 'XL'): (2, 3),
    (KUR, MAR, 'S'): (2, 3), (KUR, MAR, 'M'): (4, 6), (KUR, MAR, 'L'): (6, 0), (KUR, MAR, 'XL'): (1, 2),
    (KUR, MUS, 'M'): (3, 5), (KUR, MUS, 'L'): (2, 4), (KUR, MUS, 'XL'): (0, 2),
    (SHI, WHI, 'M'): (4, 3), (SHI, WHI, 'L'): (3, 4), (SHI, WHI, 'XL'): (2, 2), (SHI, OFF, 'M'): (2, 2), (SHI, OFF, 'L'): (2, 3),
    (JAC, IND, 'S'): (2, 1), (JAC, IND, 'M'): (3, 2), (JAC, IND, 'L'): (2, 2), (JAC, MAR, 'M'): (2, 2), (JAC, MAR, 'L'): (1, 2),
    (SAR, IND, ''): (3, 4), (SAR, MAR, ''): (2, 3), (SAR, MUS, ''): (2, 2), (SAR, OFF, ''): (1, 3),
    (DUP, IND, ''): (6, 10), (DUP, MAR, ''): (5, 8), (DUP, MUS, ''): (8, 6), (DUP, WHI, ''): (4, 10), (BAG, '', ''): (20, 30),
}
cost, price = (lambda t: T[t][1]), (lambda t: T[t][2])
X['templates'], X['variants'], X['pieces'] = 5, len(STOCK) - 1, sum(a + b for a, b in STOCK.values())
X['pieces_shop'], X['pieces_store'] = sum(a for a, _ in STOCK.values()), sum(b for _, b in STOCK.values())
X['value_shop'] = D(sum(a * cost(k[0]) for k, (a, _) in STOCK.items()))
X['value_store'] = D(sum(b * cost(k[0]) for k, (_, b) in STOCK.items()))
X['value'] = X['value_shop'] + X['value_store']
X['by_template'] = {t: (sum(a for k, (a, _) in STOCK.items() if k[0] == t), sum(b for k, (_, b) in STOCK.items() if k[0] == t)) for t in T}

# ---------------------------------------------------------------- books
LIMIT = 2500  # price per piece: up to this 5%, above it 18% (jackets here). Practice value.
gst = lambda item, rate: 18 if item[0] == JAC and rate > LIMIT else 5
BK = Books(gst, stock_items=list(STOCK) + [(DUP, 'Rani Pink', '')], warehouse=SHOP)
S5 = day('Sat 5 Dec 2026')
BK.L.post(day('Sat 21 Nov 2026'), 'Opening TWC/311', [('Creditors', -26880, TWC), ('Temporary Opening', 26880)])
BK.L.post(day('Thu 26 Nov 2026'), 'Opening CP/87', [('Creditors', -18900, CHP), ('Temporary Opening', 18900)])
lines = [(k, a, cost(k[0]), SHOP) for k, (a, _) in STOCK.items() if a] + [(k, b, cost(k[0]), STORE) for k, (_, b) in STOCK.items() if b]
assert BK.opening_stock(S5, 'Opening stock', lines) == X['value']
BAL = [('HDFC Bank', 285000), ('Cash', 22400), ('Security Deposit: shop', 90000), ('Furniture and Fixtures', 120000), ('Input Tax CGST', 3150), ('Input Tax SGST', 3150),
       ('Input Tax IGST', 2480), ('Output Tax CGST', -5940), ('Output Tax SGST', -5940), ('Loan: R. K. Rathi', -150000)]
X['capital'] = sum(D(v) for _, v in BAL) + X['value'] - 26880 - 18900
BK.journal(S5, 'Opening', BAL + [('Capital: Vasudha', -X['capital']), ('Temporary Opening', X['capital'] - sum(D(v) for _, v in BAL))])
X['open'] = BK.snap(S5)
assert 'Temporary Opening' not in X['open']['tb']

WALK, UPI, CARD, CASH = 'Walk-in Customer', 'HDFC Bank', 'Card Receivable', 'Cash'
MON, TUE, WED, THU, FRI, SAT = [day(x) for x in ('Mon 7 Dec 2026', 'Tue 8 Dec 2026', 'Wed 9 Dec 2026', 'Thu 10 Dec 2026', 'Fri 11 Dec 2026', 'Sat 12 Dec 2026')]
SALES = []


def till(d, what, lines, mode, wh=SHOP, disc=None):
    ls = [(k, q, disc or price(k[0]), wh) for k, q in lines]
    r = BK.sell(d, what, WALK, ls)
    BK.receive(d, WALK, r['total'], mode)
    SALES.append((d, what, r, {UPI: 'UPI', CARD: 'Card', CASH: 'Cash'}[mode], ls))
    return r


v = lambda t, c='', s='': (t, c, s)
till(MON, 'Kurta Indigo M, dupatta Mustard', [(v(KUR, IND, 'M'), 1), (v(DUP, MUS), 1)], UPI)
till(MON, 'Jacket Maroon L', [(v(JAC, MAR, 'L'), 1)], CARD)
till(MON, '3 potli bags', [(v(BAG), 3)], CASH)
PINK = v(DUP, 'Rani Pink')
X['twc'] = BK.buy(TUE, 'TWC/327', TWC, [(PINK, 12, 660, STORE), (v(DUP, IND), 10, 660, STORE)], inter=True)
till(TUE, 'Saree Mustard', [(v(SAR, MUS), 1)], CARD)
X['exchange_back'] = BK.sell(WED, 'Exchange, kurta M back', WALK, [(v(KUR, IND, 'M'), 1, 1800, SHOP)], ret=True, cost_rate={v(KUR, IND, 'M'): 950})
X['exchange_out'] = BK.sell(WED, 'Exchange, kurta L out', WALK, [(v(KUR, IND, 'L'), 1, 1800, SHOP)])
assert X['exchange_back']['total'] == X['exchange_out']['total']
till(WED, '2 shirts White L', [(v(SHI, WHI, 'L'), 2)], CASH)
TO_FAIR = {v(DUP, IND): 8, v(DUP, MAR): 6, v(DUP, MUS): 6, v(DUP, WHI): 6, v(BAG): 20, v(SAR, IND): 3, v(SAR, OFF): 2}
for k, q in TO_FAIR.items():
    BK.S.move(k, STORE, FAIR, q)
X['fair_value'] = BK.S.value(FAIR)
BK.pay(THU, TWC, 26880, UPI)
till(FRI, 'Fair: 7 dupattas', [(v(DUP, IND), 3), (v(DUP, MAR), 2), (v(DUP, MUS), 2)], UPI, FAIR)
till(FRI, 'Fair: 8 potli bags', [(v(BAG), 8)], CASH, FAIR)
till(FRI, 'Fair: saree Indigo', [(v(SAR, IND), 1)], UPI, FAIR)
X['jackets'] = till(SAT, '2 jackets Indigo M at 20% off', [(v(JAC, IND, 'M'), 2)], UPI, disc=2320)
till(SAT, 'Fair: 7 dupattas', [(v(DUP, WHI), 4), (v(DUP, MUS), 3)], UPI, FAIR)
till(SAT, 'Fair: saree Off White', [(v(SAR, OFF), 1)], UPI, FAIR)
X['jackets_wrong'] = D(2 * 2320) * 18 / 100


def full(asof):
    s = BK.snap(asof)
    s.update({w: BK.S.value(w) for w in (SHOP, STORE, FAIR)})
    s['net'] = -s['tb'].get('Sales', D(0))
    s['cogs'] = s['tb'].get('Cost of Goods Sold', D(0))
    s['gross'] = s['net'] - s['cogs']
    return s


X['week'] = full(SAT)
X['week_gst'] = {k: -X['week']['tb'][f'Output Tax {k}'] - 5940 for k in ('CGST', 'SGST')}
X['week_incl'] = sum(r['total'] for _, _, r, _, _ in SALES)
assert X['week_incl'] == X['week']['net'] + sum(X['week_gst'].values())
X['week_mode'] = {m: sum(r['total'] for _, _, r, mm, _ in SALES if mm == m) for m in ('UPI', 'Card', 'Cash')}
X['fair_net'] = sum(r['net'] for _, w, r, _, _ in SALES if w.startswith('Fair'))
X['shop_net'] = X['week']['net'] - X['fair_net']
X['fair_left'] = {k: BK.S.qty(k, FAIR) for k in TO_FAIR}

# ---------------------------------------------------------------- hypercare
BACK = dict(X['fair_left'])
BACK[v(BAG)] -= 1  # one potli bag is missing
X['missing'] = BK.adjust(day('Mon 14 Dec 2026'), v(BAG), -1, FAIR)
for k, q in BACK.items():
    BK.S.move(k, FAIR, STORE, q)
assert BK.S.value(FAIR) == 0
X['hotel'] = BK.sell(day('Thu 17 Dec 2026'), 'SI Rangmala', HOT, [(v(DUP, IND), 16, 1080, STORE)])
X['delhi'] = BK.sell(day('Fri 18 Dec 2026'), 'SI Delhi', 'Online customer, Delhi', [(v(SAR, MAR), 1, 4600, STORE)], inter=True)
BK.receive(day('Fri 18 Dec 2026'), 'Online customer, Delhi', X['delhi']['total'], UPI)
BK.journal(day('Fri 18 Dec 2026'), 'Courier', [('Freight and Forwarding Charges', 180), ('Cash', -180)])
X['card'] = BK.L.balance(CARD, day('Fri 18 Dec 2026'))
CHARGE = 99
X['card_got'] = X['card'] - CHARGE
BK.journal(day('Sat 19 Dec 2026'), 'Card settlement', [('HDFC Bank', X['card_got']), ('Bank Charges', CHARGE), ('Card Receivable', -X['card'])])
END = day('Tue 22 Dec 2026')
X['end'] = full(END)
X['end_profit'] = X['end']['gross'] - 180 - CHARGE - X['missing']
net18 = sum(r['net'] for _, w, r, _, _ in SALES if w == 'Jacket Maroon L')
X['net18'], X['net5'] = net18, X['end']['net'] - net18
X['gst18'], X['gst5'] = net18 * 18 / 100, (X['end']['net'] - net18) * 5 / 100
sold = {}
for _, _, _, _, ls in SALES:
    for k, q, *_ in ls:
        if k[0] == DUP:
            sold[k[1]] = sold.get(k[1], 0) + q
sold[IND] += 16
X['dupattas_sold'] = sold
X['pink_left'] = BK.S.qty(PINK)

# ================================================================ file 1: the stock sheet
NAMES = {KUR: ['Cotton Kurta', 'Kurta cotton', 'cotton kurta '], SHI: ['Handloom Shirt', 'Shirt handloom'], JAC: ['Quilted Jacket', 'Quilt jacket'], SAR: ['Block Print Saree', 'Saree BP'],
         DUP: ['Chanderi Dupatta', 'Dupatta Chanderi'], BAG: ['Potli Bag']}
COLS = {IND: ['Indigo', 'indigo blue', 'Neel'], MAR: ['Maroon', 'Mehroon', 'maroon '], MUS: ['Mustard', 'Haldi'], WHI: ['White', 'white'], OFF: ['Off White', 'Cream', 'offwhite'], '': ['']}
SIZES = {'S': ['S', 'Small', '36'], 'M': ['M', 'Medium', '38'], 'L': ['L', '40', 'Large'], 'XL': ['XL', '42'], '': ['', 'Free', '-']}
cyc = {**{('n', k): cycle(a) for k, a in NAMES.items()}, **{('c', k): cycle(a) for k, a in COLS.items()}, **{('s', k): cycle(a) for k, a in SIZES.items()}}
nx = lambda kind, k: next(cyc[kind, k])
HDR = ['Item', 'Size', 'Colour', 'Qty', 'Cost', 'Value', 'Note']
tabs = {'Shop': [HDR], 'Store room': [HDR]}
extra = D(0)
for idx, tab in ((0, 'Shop'), (1, 'Store room')):
    for k, q in STOCK.items():
        t, c, s = k
        row = [nx('n', t), nx('s', s) if t in (KUR, SHI, JAC) else ('' if t == BAG else nx('s', '')), nx('c', c), q[idx], cost(t), q[idx] * cost(t), '']
        if not q[idx]:
            if k == (KUR, MAR, 'L') and idx == 1:  # already moved, still in the tab
                row = ['Cotton Kurta', 'L', 'Maroon', 6, 950, 5700, 'moved to shop 28/11 (K)']
                extra += 5700
            else:
                continue
        if k == (DUP, MUS, '') and idx == 0:  # cost typed as text, so the sheet did not count it
            row[4], row[5] = 'Rs 640/-', '#VALUE!'
            extra -= 8 * 640
        if k == (JAC, IND, 'L') and idx == 1:
            row[5] = '#REF!'
        tabs[tab].append(row)
        if k == (SHI, WHI, 'M') and idx == 0:  # typed twice, by two people
            tabs[tab].append(['shirt handloom', 'Medium', 'white', 4, 880, 3520, 'P'])
            extra += 3520
    if tab == 'Store room':
        tabs[tab].append(['Paper carry bag with logo', '', '', 300, 8, 2400, ''])
        extra += 2400
X['client_total'] = X['value'] + extra
X['client_diff'] = extra
FAIR25 = [['Craft fair Nov 2025, what we took'], HDR[:4] + ['Note'], ['Dupatta', 'Free', 'Neel', 15, 'all balance came back, added in Store room'], ['Dupatta', 'Free', 'Mehroon', 10, ''],
          ['Saree BP', '', 'Cream', 4, ''], ['Potli Bag', '', '', 40, '']]
PRICES = [['Item', 'Price', 'Remark'], ['Cotton Kurta', 1800, '+ GST'], ['Handloom Shirt', 1600, '+ GST'], ['Quilted Jacket', 2900, '+ GST'], ['Block Print Saree', 4600, '+ GST'],
          ['Chanderi Dupatta', 1200, '+ GST'], ['Potli Bag', 'Rs. 400', '+ GST'], ['Colour names: Neel = Indigo, Haldi = Mustard, Cream = Off White']]
wb = openpyxl.Workbook()
wb.remove(wb.active)
for name, rows in (('Shop', tabs['Shop']), ('Store room', tabs['Store room'] + [[], ['TOTAL (Shop + Store room)', '', '', '', '', '#REF!', 'was fine last week??']]), ('Exhibition', FAIR25), ('Prices', PRICES)):
    ws = wb.create_sheet(name)
    for r in rows:
        ws.append(r if r else [None])
    h = 2 if name == 'Exhibition' else 1
    for c in ws[h]:
        c.font, c.fill = Font(bold=True), PatternFill('solid', fgColor='FFE599')
    autosize(ws, h, 40)
    for row in ws.iter_rows(min_row=h + 1):
        for c in row:
            if isinstance(c.value, str) and c.value.startswith('#'):
                c.data_type, c.font = 's', Font(color='CC0000')
            if c.column == 2:
                c.alignment = Alignment(horizontal='left')
wb.save(os.path.join(OUT, 'Tantuvika stock - Google Sheet export.xlsx'))
write_csv(os.path.join(OUT, 'imp-08-stock-sheet.csv'), [['TAB: Shop']] + tabs['Shop'] + [[], ['TAB: Store room']] + tabs['Store room'] + [['TOTAL (Shop + Store room)', '', '', '', '', '#REF!', 'was fine last week??'], [], ['TAB: Exhibition']]
          + FAIR25 + [[], ['TAB: Prices']] + PRICES)

# ================================================================ file 2: the CA's mail
MAIL = f"""From: CA Dinesh Khandal
To: Vasudha Rathi
Date: Sat, 5 Dec 2026, 8:40 pm
Subject: Balances for new software

Vasudha ji,

Balances as on tonight, 5 December 2026, as per my books:

HDFC Bank                      2,85,000.00
Cash                              22,400.00
Shop deposit                      90,000.00
Furniture and fixtures          1,20,000.00
Input GST: CGST 3,150, SGST 3,150, IGST 2,480
Output GST not yet paid: CGST 5,940, SGST 5,940
Loan from your father (R. K. Rathi)   1,50,000.00

Supplier bills not yet paid:
Tanabana Weavers Collective LLP, Chanderi (GSTIN {G[TWC]}), bill TWC/311 dated 21 Nov, 26,880
Chhapakar Prints, Sanganer (GSTIN {G[CHP]}), bill CP/87 dated 26 Nov, 18,900

Stock I don't have. Use your own count at cost price, and tell me the value.
Your capital is whatever balances it. Send me that number also.
Profit from April till today stays in my books. Start the new software with balance sheet only.

Regards,
Dinesh Khandal
"""
open(os.path.join(OUT, 'CA mail - balances 5 Dec.txt'), 'w', encoding='utf-8').write(MAIL)

lab = lambda k: ' '.join(x for x in k if x)
if __name__ == '__main__':
    show({k: ({lab(a) if isinstance(a, tuple) else a: b for a, b in x.items()} if isinstance(x, dict) else x) for k, x in X.items()})
    nums = {k: X[k] for k in ('value_shop', 'value_store', 'value', 'client_total', 'client_diff', 'capital', 'pieces', 'pieces_shop', 'pieces_store', 'fair_value', 'week_incl', 'fair_net', 'shop_net',
                              'card', 'card_got', 'net18', 'net5', 'gst18', 'gst5', 'end_profit')}
    for i, (_, w, r, _, _) in enumerate(SALES):
        nums[f'sale {i} {w}'], nums[f'sale {i} net'] = r['total'], r['net']
    for k in ('twc', 'hotel', 'delhi', 'exchange_out'):
        nums[k], nums[k + ' net'] = X[k]['total'], X[k]['net']
    nums.update({f'mode {m}': a for m, a in X['week_mode'].items()})
    for s in ('open', 'week', 'end'):
        nums[s + ' total'], nums[s + ' stock'] = X[s]['total'], X[s]['stock']
        nums.update({f'{s} {a}': abs(b) for a, b in X[s]['tb'].items()})
    for s in ('week', 'end'):
        nums.update({f'{s} {w}': X[s][w] for w in (SHOP, STORE, 'net', 'cogs', 'gross')})
    nums.update({f'gstin {k}': g for k, g in G.items()})
    check_notes(('imp-08-tantuvika-coach-notes.md', nums), ('imp-08-tantuvika-client-pack.md', {}))
