"""Build the client files and the expected numbers for IMP-06 Kesarvan Cafe and Bakery.

All companies, people, GSTINs and figures are fictional practice data. Mobile numbers start with 5, so they can't be real.
Run: python3 imp-06-build.py            (writes files/ and prints the expected numbers)
"""
import os
import random
import sys
from collections import Counter

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'scripts'))
from caselib import *  # noqa: E402,F403
from PIL import Image, ImageDraw, ImageFilter, ImageFont  # noqa: E402

OUT = outdir()
X = {}
G = {'kesarvan': gstin('32', 'CMZPK4417D'), 'vembanora': gstin('32', 'AAPFV6120L'), 'palmora': gstin('32', 'AAICP8834J')}

# ---------------------------------------------------------------- menu: price on the card, GST 5% inside
MENU = {  # name: (card price, kind)
    'Filter Coffee': (42, 'drink'), 'Chaya (Tea)': (21, 'drink'), 'Lime Soda': (63, 'drink'), 'Iced Coffee': (105, 'drink'),
    'Veg Sandwich': (126, 'kitchen'), 'Chicken Cutlet (2 pc)': (84, 'kitchen'), 'Egg Omelette Toast': (105, 'kitchen'),
    'Banana Bread Slice': (84, 'bake'), 'Chocolate Cake 500 g': (525, 'bake'), 'Coconut Cookies 200 g': (168, 'bake'),
}
net = lambda gross: money(D(gross) / D('1.05'))
for n, (p, _) in MENU.items():
    assert net(p) * D('1.05') == p, n

# ---------------------------------------------------------------- buying: GST can't be claimed back, so it is part of the cost
BUY = {  # item: (qty, unit, net rate, GST %)
    'Maida': (25, 'Kg', 40, 5), 'Sugar': (15, 'Kg', 40, 5), 'Butter': (10, 'Kg', 500, 5), 'Cocoa Powder': (2, 'Kg', 600, 5),
    'Desiccated Coconut': (5, 'Kg', 200, 5), 'Cookie Pouch': (100, 'Nos', 4, 5), 'Cake Box': (50, 'Nos', 20, 5),
}
MARKET = {'Banana': (12, 'Kg', 50, 0), 'Egg': (100, 'Nos', 6, 0)}
COST = {i: D(r) * (100 + g) / 100 for i, (_, _, r, g) in {**BUY, **MARKET}.items()}
BOM = {
    'Banana Bread Slice': (20, {'Maida': '1', 'Sugar': '0.5', 'Butter': '0.4', 'Banana': '1.4', 'Egg': '7'}),
    'Chocolate Cake 500 g': (4, {'Maida': '0.5', 'Sugar': '0.5', 'Butter': '0.4', 'Cocoa Powder': '0.2', 'Egg': '8', 'Cake Box': '4'}),
    'Coconut Cookies 200 g': (15, {'Maida': '1.5', 'Sugar': '1', 'Butter': '0.8', 'Desiccated Coconut': '0.5', 'Cookie Pouch': '15'}),
}
X['bom'] = {}
for fg, (q, rm) in BOM.items():
    c = sum(D(v) * COST[i] for i, v in rm.items())
    X['bom'][fg] = {'makes': q, 'batch_cost': c, 'cost_each': money(c / q), 'net_price': net(MENU[fg][0]), 'margin_each': net(MENU[fg][0]) - money(c / q)}
    assert money(c / q) * q == c

L, S, W = Ledger(), Stock(), 'Store'
L.post(day('Thu 3 Dec 2026'), 'Opening', [('Federal Bank', 240000), ('Cash', 6000), ('Security Deposit', 150000), ('Kitchen Equipment', 310000), ('Capital: Anitha Paulose', -706000)])
D4 = day('Fri 4 Dec 2026')
bill_net = sum(q * r for q, _, r, _ in BUY.values())
bill_tax = sum(D(q * r) * g / 100 for q, _, r, g in BUY.values())
X['supplier_bill'] = {'net': D(bill_net), 'cgst': bill_tax / 2, 'sgst': bill_tax / 2, 'total': bill_net + bill_tax}
for i, (q, *_r) in {**BUY, **MARKET}.items():
    S.add(i, W, q, COST[i])
mk = sum(q * r for q, _, r, _ in MARKET.values())
X['market_buy'] = D(mk)
L.post(D4, 'Vembanora bill', [('Stock In Hand', bill_net + bill_tax), ('Creditors', -(bill_net + bill_tax), 'Vembanora Provisions')])
L.post(D4, 'Market', [('Stock In Hand', mk), ('Cash', -mk)])


def bake(d, fg, good=None):
    q, rm = BOM[fg]
    cost = sum(S.issue(i, W, D(v)) for i, v in rm.items())
    S.add(fg, W, good or q, cost / (good or q))
    return cost / (good or q)


bake(D4, 'Banana Bread Slice'), bake(D4, 'Chocolate Cake 500 g'), bake(D4, 'Coconut Cookies 200 g')
SATD, SUND, TUED = day('Sat 5 Dec 2026'), day('Sun 6 Dec 2026'), day('Tue 8 Dec 2026')
C, T_, LS, IC, VS, CC, EO, BB, CH, CK = MENU
BILLS = {
    SATD: [('Table 2', 'UPI', [(C, 2), (BB, 2)]), ('Takeaway', 'Cash', [(CK, 2)]), ('Table 5', 'Card', [(IC, 2), (VS, 1), (CH, 1)]),
           ('Table 1', 'Cash', [(T_, 3), (CC, 1)]), ('Table 7', 'UPI', [(LS, 2), (EO, 2), (BB, 1)]), ('Takeaway', 'UPI', [(CK, 3), (BB, 4)])],
    SUND: [('Table 3', 'UPI', [(C, 4), (VS, 2), (BB, 3)]), ('Takeaway', 'Card', [(CH, 2)]), ('Table 6', 'Cash', [(IC, 1), (LS, 1), (CC, 2)]),
           ('Table 2', 'Cash', [(T_, 2), (BB, 2)]), ('Takeaway', 'UPI', [(CK, 6)]), ('Table 8', 'UPI', [(EO, 3), (C, 3), (CK, 1)])],
    TUED: [('Table 1', 'UPI', [(C, 2), (CC, 1)]), ('Takeaway', 'Cash', [(BB, 5)]), ('Table 4', 'Card', [(VS, 2), (IC, 2), (LS, 1)]),
           ('Table 5', 'Cash', [(T_, 4), (BB, 1)]), ('Takeaway', 'UPI', [(CK, 5), (C, 1)])],
}
ACC = {'UPI': 'Federal Bank', 'Card': 'Card Machine Receivable', 'Cash': 'Cash'}
X['days'], sold, value = {}, Counter(), Counter()
FLOAT = 2000
for d, bills in BILLS.items():
    if d == SUND:
        X['burnt_batch_cost_each'] = bake(d, CK, 12)  # Sunday morning: 3 of 15 packs burnt
        bake(d, BB)
    day_ = {'bills': len(bills), 'gross': D(0), 'net': D(0), 'by_mode': Counter(), 'cogs': D(0), 'list': []}
    for table, mode, lines in bills:
        g = sum(MENU[i][0] * q for i, q in lines)
        n = net(g)
        tax = D(g) - n
        cost = sum(S.issue(i, W, q) for i, q in lines if MENU[i][1] == 'bake')
        for i, q in lines:
            sold[i] += q
            value[i] += MENU[i][0] * q
        L.post(d, f'{table}', [(ACC[mode], g), ('Sales', -n), ('Output Tax CGST', -tax / 2), ('Output Tax SGST', -tax / 2), ('Cost of Goods Sold', cost), ('Stock In Hand', -cost)])
        day_['gross'] += g
        day_['net'] += n
        day_['by_mode'][mode] += g
        day_['cogs'] += cost
        day_['list'].append(f"{table}, {mode}: {', '.join(f'{q} x {i}' for i, q in lines)} = {inr(g)}")
    day_['drawer_should_be'] = FLOAT + day_['by_mode']['Cash']
    X['days'][f'{d:%a %d %b}'] = day_
L.post(SUND, 'Cash short', [('Cash Over and Short', 50), ('Cash', -50)])  # curveball: drawer short by 50
L.post(TUED, 'Pay Vembanora', [('Creditors', bill_net + bill_tax, 'Vembanora Provisions'), ('Federal Bank', -(bill_net + bill_tax))])
X['net_sales'], X['gross_sales'] = sum(v['net'] for v in X['days'].values()), sum(v['gross'] for v in X['days'].values())
X['gst'] = X['gross_sales'] - X['net_sales']
X['cogs'] = sum(v['cogs'] for v in X['days'].values())
tb = L.tb(TUED)
assert tb['Stock In Hand'] == money(S.value()), (tb['Stock In Hand'], S.value())
X['tb'], X['tb_total'] = tb, L.tb_total(TUED)
X['profit'] = X['net_sales'] - X['cogs'] - 50
X['stock'] = {i: [S.qty(i), sum(a * b for a, b in S.q[i, W])] for i in [*BUY, *MARKET, *BOM]}
X['top_by_qty'], X['top_by_value'] = sold.most_common(3), value.most_common(3)
BUTTER_REAL = D('6.9')
X['butter_system'] = S.qty('Butter')
X['butter_loss'] = (S.qty('Butter') - BUTTER_REAL) * COST['Butter']
X['gstins'] = G
X['sunday_drawer_counted'] = X['days']['Sun 06 Dec']['drawer_should_be'] - 50

# ---------------------------------------------------------------- file 1: photo of the menu card
F = '/usr/share/fonts/truetype/dejavu/'
font = lambda name, size: ImageFont.truetype(F + name, size)
W_, H_ = 1000, 1400
page = Image.new('RGB', (W_, H_), (247, 240, 222))
d = ImageDraw.Draw(page)
random.seed(6)
for _ in range(7000):
    x, y = random.randrange(W_), random.randrange(H_)
    g = random.randint(222, 242)
    d.point((x, y), fill=(g, g - 6, g - 20))
green, ink = (38, 84, 62), (40, 40, 40)
d.rectangle([36, 36, W_ - 36, H_ - 36], outline=green, width=4)
d.text((W_ // 2, 100), 'KESARVAN', font=font('DejaVuSerif-Bold.ttf', 64), fill=green, anchor='mm')
d.text((W_ // 2, 155), 'cafe and bakery  |  Fort Kochi', font=font('DejaVuSerif-Italic.ttf', 28), fill=green, anchor='mm')
y = 220
for head, items in (('Drinks', [C, T_, LS, IC]), ('Kitchen', [VS, CC, EO]), ('Bakery', [BB, CH, CK])):
    d.text((80, y), head, font=font('DejaVuSerif-Bold.ttf', 36), fill=green)
    y += 62
    for i in items:
        shown = {CH: 'Choclate Cake (half kg)', CK: 'Coconut Cookies (pack)', BB: 'Banana Bread'}.get(i, i)
        d.text((100, y), shown, font=font('DejaVuSans.ttf', 29), fill=ink)
        price = str(MENU[i][0])
        if i == IC:
            d.text((W_ - 210, y), '95', font=font('DejaVuSans.ttf', 29), fill=ink, anchor='ra')
            d.line([W_ - 258, y + 20, W_ - 205, y + 14], fill=(30, 50, 160), width=4)
            d.text((W_ - 100, y - 4), '105', font=font('DejaVuSerif-BoldItalic.ttf', 36), fill=(30, 50, 160), anchor='ra')
        else:
            d.text((W_ - 100, y), price, font=font('DejaVuSans.ttf', 29), fill=ink, anchor='ra')
        d.line([100, y + 42, W_ - 100, y + 42], fill=(200, 190, 165), width=1)
        y += 60
    y += 30
d.text((W_ // 2, H_ - 125), 'Prices in rupees, GST included. No service charge.', font=font('DejaVuSans.ttf', 19), fill=(110, 110, 100), anchor='mm')
d.text((W_ // 2, H_ - 90), 'Closed on Mondays   |   55471 20916', font=font('DejaVuSans.ttf', 19), fill=(110, 110, 100), anchor='mm')
photo = page.rotate(1.8, resample=Image.BICUBIC, expand=True, fillcolor=(70, 58, 48))
photo = photo.filter(ImageFilter.GaussianBlur(0.6)).resize((photo.width * 4 // 5, photo.height * 4 // 5), Image.LANCZOS)
photo.save(os.path.join(OUT, 'Menu card photo.jpg'), quality=84)
write_csv(os.path.join(OUT, 'imp-06-menu.csv'), [['Item on the card', 'Price (Rs)', 'Note']] + [
    [{CH: 'Choclate Cake (half kg)', CK: 'Coconut Cookies (pack)', BB: 'Banana Bread'}.get(i, i), p, '95 struck out, 105 in pen' if i == IC else ''] for i, (p, _) in MENU.items()]
    + [['small print', '', 'Prices in rupees, GST included. No service charge. Closed on Mondays']])

# ---------------------------------------------------------------- file 2: recipe notes, file 3: supplier bill
open(os.path.join(OUT, 'Recipe notes - Anitha.txt'), 'w', encoding='utf-8').write("""ANITHA'S RECIPE NOTES (copied from my kitchen book)

BANANA BREAD
2 loaves. I cut 10 slices from each.
maida 1 kg
sugar 500 gm
butter 400 gm (2 big packs)
ripe bananas 1.4 kg
eggs 7
pinch of salt, soda, cinnamon

CHOCO CAKE half kg
this makes 4
maida 1/2 kg, sugar 1/2 kg
butter 400
cocoa 200
eggs 8
each cake in its own box

COCONUT COOKIES
one tray lot = 15 packs, 200 gm pack
maida 1.5 kg
sugar 1 kg
butter 800 gm
coconut (dry) half kg
1 pouch for each pack

Butter is now 500 a kg + tax!! Amma's recipe had only 300 gm for bread, dont use that.
""")
write_csv(os.path.join(OUT, 'imp-06-supplier-bill.csv'), [['VEMBANORA PROVISIONS, Kochi', f'GSTIN {G["vembanora"]}', 'Bill VP/3307', '4 Dec 2026'], ['Item', 'Qty', 'Unit', 'Rate', 'Amount', 'GST %']]
          + [[i, q, u, r, q * r, g] for i, (q, u, r, g) in BUY.items()] + [['Taxable value', '', '', '', bill_net], ['CGST', '', '', '', f'{bill_tax / 2:.2f}'], ['SGST', '', '', '', f'{bill_tax / 2:.2f}'], ['Total', '', '', '', int(bill_net + bill_tax)]])

if __name__ == '__main__':
    show(X)
    n = {'gross': X['gross_sales'], 'net': X['net_sales'], 'gst': X['gst'], 'cogs': X['cogs'], 'profit': X['profit'], 'tb': X['tb_total'], 'bill': X['supplier_bill']['total'],
         'butter': X['butter_loss'], 'drawer': X['sunday_drawer_counted'], 'burnt': X['burnt_batch_cost_each']}
    for k, v in X['days'].items():
        n.update({f'{k} gross': v['gross'], f'{k} drawer': v['drawer_should_be'], **{f'{k} {m}': a for m, a in v['by_mode'].items()}})
    for k, v in X['bom'].items():
        n.update({f'{k} batch': v['batch_cost'], f'{k} each': v['cost_each']})
    n.update({f'tb {a}': abs(v) for a, v in tb.items()})
    n.update({f'gstin {k}': v for k, v in G.items() if k != 'palmora'})
    check_notes(('imp-06-kesarvan-coach-notes.md', n), ('imp-06-kesarvan-client-pack.md', {}))
