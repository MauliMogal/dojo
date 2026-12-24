"""Build the client files and the expected numbers for IMP-02 Rasvanti Kitchenware Traders.

All companies, people, GSTINs and figures are fictional practice data.
Run: python3 imp-02-build.py            (writes files/ and prints the expected numbers)
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'scripts'))
from caselib import *  # noqa: E402,F403
import openpyxl  # noqa: E402
from openpyxl.styles import Alignment, Font, PatternFill  # noqa: E402

OUT = outdir()

# ---------------------------------------------------------------- parties
G = {
    'rasvanti': gstin('23', 'ABGFR7318K'),    # partnership firm, Indore
    'dhatukosh': gstin('23', 'AALCD5526M'),   # Pvt Ltd, Dewas (same state)
    'polyvarna': gstin('24', 'AAVFP2947Q'),   # LLP, Rajkot (other state)
    'shrivalli': gstin('23', 'BKTPS6641H'),   # proprietor, Ujjain
    'mahakosh': gstin('23', 'ABKFM3085D'),    # LLP, Bhopal
    'nandadeep': gstin('27', 'CLRPN7752F'),   # proprietor, Nashik (other state)
}
assert all(valid_gstin(g) for g in G.values())
G_POLY_TYPO = swap(G['polyvarna'], 8)  # printed wrong on Polyvarna's rate sheet

# ---------------------------------------------------------------- items
# name: (6-digit HSN, GST %, pieces per box, buy per piece, sell per piece, sell per box, buy source)
ITEMS = {
    'Steel Kadhai 24 cm': ('732393', 5, 6, 420, 560, 3240, 'dhatukosh'),
    'Steel Tiffin 3 Tier': ('732393', 5, 12, 240, 325, 3720, 'dhatukosh'),
    'Steel Water Bottle 1 L': ('732393', 5, 24, 180, 250, 5760, 'dhatukosh'),
    'Steel Dinner Plate 12 in': ('732393', 5, 48, 75, 105, 4800, 'dhatukosh'),
    'Aluminium Pressure Cooker 5 L': ('761510', 5, 4, 1050, 1400, 5400, 'dhatukosh'),
    'Nonstick Tawa 28 cm': ('761510', 5, 10, 380, 520, 5000, 'dhatukosh'),
    'Plastic Storage Jar Set of 6': ('392410', 5, 20, 150, 215, 4100, 'polyvarna'),
    'Electric Kettle 1.5 L': ('851679', 18, 8, 670, 900, 7000, 'polyvarna'),
}
K, T, B, P, C, W, J, E_ = ITEMS
box = lambda i: ITEMS[i][2]
buy = lambda i: ITEMS[i][3]
for i, v in ITEMS.items():
    assert v[5] < v[2] * v[4], f'{i}: the box should be cheaper than loose pieces'
    assert v[4] > v[3]

GODOWN, SHOP = 'Godown', 'Shop'
L, S = Ledger(), Stock()
X = {}

# ---------------------------------------------------------------- opening, night of Sun 22 Nov 2026
OPEN_DAY = day('Sun 22 Nov 2026')
OPENING = {'Bank of Baroda': 1140000, 'Cash': 20000, 'Security Deposit (godown)': 120000, 'Furniture and Fixtures': 60000}
CAPITAL = {'Capital: Devendra Rathore': 840000, 'Capital: Meghna Rathore': 500000}
assert sum(OPENING.values()) == sum(CAPITAL.values())
L.post(OPEN_DAY, 'Opening', [(a, v) for a, v in OPENING.items()] + [(a, -v) for a, v in CAPITAL.items()])
X['opening_total'] = D(sum(OPENING.values()))


# ---------------------------------------------------------------- posting rules, same as ERPNext perpetual inventory
def tax_lines(net_by_rate, inter):
    out = {}
    for rate, net in net_by_rate.items():
        for k, v in gst_split(net, rate, inter).items():
            out[k] = out.get(k, 0) + v
    return out


def purchase(d, bill, supplier, lines, inter, ret=False):
    """Purchase Receipt plus Purchase Invoice. lines: item -> boxes."""
    sign = -1 if ret else 1
    net, by_rate = D(0), {}
    for i, boxes in lines.items():
        q = boxes * box(i)
        a = D(q * buy(i))
        net += a
        by_rate[ITEMS[i][1]] = by_rate.get(ITEMS[i][1], 0) + a
        if ret:
            assert S.issue(i, GODOWN, q) == a
        else:
            S.add(i, GODOWN, q, buy(i))
    tax = tax_lines(by_rate, inter)
    total = net + sum(tax.values())
    assert total == int(total), f'{bill}: total is not whole rupees'
    L.post(d, bill, [('Stock In Hand', sign * net)] + [(f'Input Tax {k}', sign * v) for k, v in tax.items()]
           + [('Creditors', -sign * total, supplier)])
    return {'net': net, **tax, 'total': total}


def sale(d, name, customer, lines, inter, wh, ret=False):
    """Delivery and Sales Invoice. lines: (item, qty, 'Box' or 'Nos')."""
    sign = -1 if ret else 1
    net, cost, by_rate = D(0), D(0), {}
    for i, q, uom in lines:
        pcs = q * (box(i) if uom == 'Box' else 1)
        a = D(q * ITEMS[i][5 if uom == 'Box' else 4])
        net += a
        by_rate[ITEMS[i][1]] = by_rate.get(ITEMS[i][1], 0) + a
        cost += S.add(i, wh, pcs, buy(i)) if ret else S.issue(i, wh, pcs)
    tax = tax_lines(by_rate, inter)
    total = net + sum(tax.values())
    assert total == int(total), f'{name}: total is not whole rupees'
    L.post(d, name, [('Debtors', sign * total, customer), ('Sales', -sign * net)]
           + [(f'Output Tax {k}', -sign * v) for k, v in tax.items()]
           + [('Cost of Goods Sold', sign * cost), ('Stock In Hand', -sign * cost)])
    return {'net': net, **tax, 'total': total, 'cost': cost}


def receive(d, customer, amount, account):
    L.post(d, f'Receipt {customer}', [(account, amount), ('Debtors', -amount, customer)])


def pay(d, supplier, amount):
    L.post(d, f'Payment {supplier}', [('Creditors', amount, supplier), ('Bank of Baroda', -amount)])


# ---------------------------------------------------------------- the first order
PLAN = {K: 10, T: 10, B: 10, P: 10, C: 10, W: 6, J: 10, E_: 5}
PO1 = {i: n for i, n in PLAN.items() if ITEMS[i][6] == 'dhatukosh'}
PO2 = {i: n for i, n in PLAN.items() if ITEMS[i][6] == 'polyvarna'}
OLD_KETTLE = 5200  # price per box before the revision note
net = lambda po: sum(n * box(i) * buy(i) for i, n in po.items())
X['po1_net'], X['po2_net'] = D(net(PO1)), D(net(PO2))
X['order_net'] = X['po1_net'] + X['po2_net']
X['plan_total_client'] = X['order_net'] - PLAN[E_] * (box(E_) * buy(E_) - OLD_KETTLE)
X['plan_difference'] = X['order_net'] - X['plan_total_client']

# ---------------------------------------------------------------- week 1
SHR, MAH, NAN, GOP, WALK = ('Shrivalli Bartan Bhandar', 'Mahakosh Hotel Supplies LLP', 'Nandadeep Housewares',
                            'Gopal Steel Corner', 'Walk-in Customer')
DHA, POL = 'Dhatukosh Utensils Pvt Ltd', 'Polyvarna Plast LLP'
MON, TUE, WED, THU, FRI, SAT = [day(x) for x in ('Mon 23 Nov 2026', 'Tue 24 Nov 2026', 'Wed 25 Nov 2026',
                                                  'Thu 26 Nov 2026', 'Fri 27 Nov 2026', 'Sat 28 Nov 2026')]
X['pi1'] = purchase(TUE, 'DUP/26-27/0918', DHA, PO1, False)
L.post(TUE, 'Unloading labour', [('Freight and Forwarding Charges', 1200), ('Cash', -1200)])
X['debit_note'] = purchase(WED, 'Return of 1 plate box', DHA, {P: 1}, False, ret=True)
TRANSFER = {K: 1, T: 1, B: 2, P: 1, C: 1, W: 1}
for i, n in TRANSFER.items():
    S.move(i, GODOWN, SHOP, n * box(i))
X['shrivalli'] = sale(WED, 'SI Shrivalli', SHR, [(K, 2, 'Box'), (T, 3, 'Box'), (W, 1, 'Box')], False, GODOWN)
X['pi2'] = purchase(THU, 'PVP/2211', POL, PO2, True)
X['walkin'] = sale(THU, 'SI Walk-in', WALK, [(K, 1, 'Nos'), (B, 2, 'Nos'), (P, 4, 'Nos')], False, SHOP)
receive(THU, WALK, X['walkin']['total'], 'Cash')
X['mahakosh'] = sale(FRI, 'SI Mahakosh', MAH, [(P, 4, 'Box'), (C, 2, 'Box'), (E_, 1, 'Box'), (E_, 4, 'Nos')], False, GODOWN)
pay(FRI, POL, X['pi2']['total'])
ADV = D(35000)
receive(FRI, NAN, ADV, 'Bank of Baroda')
X['nandadeep'] = sale(SAT, 'SI Nandadeep', NAN, [(B, 5, 'Box'), (J, 9, 'Box')], True, GODOWN)
assert X['nandadeep']['total'] > 50000  # over the e-way bill limit set in GST Settings
X['gopal'] = sale(SAT, 'SI Gopal', GOP, [(T, 1, 'Box'), (B, 1, 'Box')], False, SHOP)
receive(SAT, GOP, X['gopal']['total'], 'Bank of Baroda')


def snapshot(asof):
    tb = L.tb(asof)
    inc = -tb.get('Sales', 0)
    exp = sum(v for a, v in tb.items() if a in ('Cost of Goods Sold', 'Freight and Forwarding Charges', 'Stock Adjustment', 'Write Off'))
    assert tb['Stock In Hand'] == S.value()
    return {'tb': tb, 'tb_total': L.tb_total(asof), 'ar': L.party('Debtors', asof), 'ap': L.party('Creditors', asof),
            'income': inc, 'profit': inc - exp, 'stock_godown': S.value(GODOWN), 'stock_shop': S.value(SHOP),
            'qty': {i: (S.qty(i, GODOWN), S.qty(i, SHOP)) for i in ITEMS}}


X['week1'] = snapshot(SAT)
X['week1_sales_incl_gst'] = sum(X[k]['total'] for k in ('shrivalli', 'walkin', 'mahakosh', 'nandadeep', 'gopal'))
REORDER = {i: (2 * box(i), 5 * box(i)) for i in ITEMS}  # godown: at 2 boxes, order 5 boxes
X['reorder_hits'] = {i: S.qty(i, GODOWN) for i in ITEMS if S.qty(i, GODOWN) <= REORDER[i][0]}
assert list(X['reorder_hits']) == [J]
assert S.qty(B, SHOP) <= 24  # shop rule for bottles only: at 24, shift 24 from the godown

# ---------------------------------------------------------------- hypercare
assert S.issue(B, SHOP, 3) == 540  # T1, Mon 30 Nov: three bottles missing in the shop
L.post(day('Mon 30 Nov 2026'), 'Stock Reconciliation', [('Stock Adjustment', 540), ('Stock In Hand', -540)])
NOV = day('Mon 30 Nov 2026')
X['gst_nov'] = {k: L.balance(k, NOV) for k in ('Output Tax CGST', 'Output Tax SGST', 'Output Tax IGST',
                                               'Input Tax CGST', 'Input Tax SGST', 'Input Tax IGST')}
X['gst_nov_output'] = -sum(v for k, v in X['gst_nov'].items() if k[0] == 'O')
X['gst_nov_input'] = sum(v for k, v in X['gst_nov'].items() if k[0] == 'I')
X['gst_nov_credit_left'] = X['gst_nov_input'] - X['gst_nov_output']
X['shrivalli_return'] = sale(day('Tue 1 Dec 2026'), 'Return Shrivalli', SHR, [(K, 1, 'Box')], False, GODOWN, ret=True)  # T2
receive(day('Thu 3 Dec 2026'), SHR, X['shrivalli']['total'] - X['shrivalli_return']['total'], 'Bank of Baroda')  # T4
X['shrivalli_pays'] = X['shrivalli']['total'] - X['shrivalli_return']['total']
S.move(W, GODOWN, SHOP, 10)  # T5, Fri 4 Dec: move one box first, then sell 12
X['tawa_sale'] = sale(day('Fri 4 Dec 2026'), 'SI tawa', WALK, [(W, 1, 'Box'), (W, 2, 'Nos')], False, SHOP)
receive(day('Fri 4 Dec 2026'), WALK, X['tawa_sale']['total'], 'Cash')
X['dhatukosh_pays'] = X['pi1']['total'] - X['debit_note']['total']
pay(day('Tue 8 Dec 2026'), DHA, X['dhatukosh_pays'])  # T7
X['nandadeep_due'] = X['nandadeep']['total'] - ADV
END = day('Wed 9 Dec 2026')
got = X['nandadeep_due'] - 5
L.post(END, 'Receipt Nandadeep', [('Bank of Baroda', got), ('Write Off', 5), ('Debtors', -got - 5, NAN)])  # T8
X['nandadeep_paid'] = got
X['end'] = snapshot(END)
X['po_jar_net'] = D(5 * box(J) * buy(J))
X['gstins'] = {**G, 'polyvarna_printed_wrong': G_POLY_TYPO}

# ---------------------------------------------------------------- file 1: Dhatukosh price list (PDF)
from reportlab.lib import colors  # noqa: E402
from reportlab.lib.pagesizes import A4  # noqa: E402
from reportlab.lib.styles import ParagraphStyle  # noqa: E402
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle  # noqa: E402

DHA_ROWS = [  # as printed: Sr, Item, Packing, HSN, Rate, Per
    ('1', 'S.S. Kadhai 24 cm (Induction)', '6 pc / box', '7323', '2,520', 'box'),
    ('2', 'S.S. Tiffin 3 Tier', '12 pc / box', '7323', '2,880', 'box'),
    ('3', 'S.S. Water Bottle 1 Ltr', '24 pc / box', '7323', '4,320', 'box'),
    ('4', 'S.S. Dinner Plate 12"', '4 doz / box', '7323', '3,600', 'box'),
    ('5', 'Pressure Cooker 5 L Alum.', '4 pc / box', '7615', '4,200', 'box'),
    ('6', 'Tawa Nonstick 28 cm', '10 pc / box', '7615', '380', 'pc'),
    ('7', 'SS Bottle 1000 ml', '24 pc / box', '7323', '4,320', 'box'),
]
doc = SimpleDocTemplate(os.path.join(OUT, 'Dhatukosh price list Nov 2026.pdf'), pagesize=A4, topMargin=36, bottomMargin=36,
                        title='Dhatukosh price list', author='Dhatukosh Utensils Pvt Ltd', invariant=1)
c = lambda s, size, **k: ParagraphStyle('x', fontName=k.get('font', 'Helvetica'), fontSize=size, leading=size * 1.35, alignment=k.get('al', 1))
t = Table([['Sr', 'Item', 'Packing', 'HSN', 'Rate (Rs)', 'Per']] + [list(r) for r in DHA_ROWS], colWidths=[28, 200, 80, 50, 70, 40], rowHeights=24)
t.setStyle(TableStyle([('GRID', (0, 0), (-1, -1), 0.6, colors.grey), ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#e8e3d3')),
                       ('FONT', (0, 0), (-1, 0), 'Helvetica-Bold', 10), ('FONT', (0, 1), (-1, -1), 'Helvetica', 10),
                       ('ALIGN', (4, 0), (4, -1), 'RIGHT'), ('VALIGN', (0, 0), (-1, -1), 'MIDDLE')]))
doc.build([
    Paragraph('DHATUKOSH UTENSILS PVT LTD', c('', 18, font='Helvetica-Bold')),
    Paragraph('Plot 47, Industrial Area No. 3, Dewas 455001 (M.P.)', c('', 10)),
    Paragraph(f'GSTIN {G["dhatukosh"]}  |  Ph 07272 555 018', c('', 10)), Spacer(1, 14),
    Paragraph('DEALER PRICE LIST w.e.f. 1 November 2026', c('', 12, font='Helvetica-Bold')), Spacer(1, 10), t, Spacer(1, 12),
    Paragraph('* Rates are before GST. GST extra as applicable.', c('', 9, al=0)),
    Paragraph('* Delivery free within Indore, Dewas and Ujjain. Unloading by buyer.', c('', 9, al=0)),
    Paragraph('* Payment 30 days from bill date. Breakage or dents: inform within 24 hours.', c('', 9, al=0)),
    Paragraph('* Minimum order 5 boxes per item.', c('', 9, al=0))])

# ---------------------------------------------------------------- file 2: Polyvarna rate sheet (xlsx)
POL_ROWS = [
    ('POLYVARNA PLAST LLP, RAJKOT',), (f'GST: {G_POLY_TYPO}   Mob: 55250 41177',), (),
    ('Product', 'Pack', 'HSN Code', 'Price', 'Tax'),
    ('Storage Jar Set (6 jars in 1 set)', '20 sets/ctn', '39241090', 'Rs 3,000/- per ctn', '5%'),
    ('Kettle Electric 1.5L', '8 pcs/ctn', '851679', 'Rs 5,200/- per ctn', '18 %'),
    (), ('Note: from 1/11/26 kettle rate is 5,360 per ctn (copper price up). Jar same.',),
    ('100% payment on delivery. Transport free above 10 cartons.',),
]
wb = openpyxl.Workbook()
ws = wb.active
ws.title = 'Rate sheet'
for r in POL_ROWS:
    ws.append(list(r) if r else [None])
ws.merge_cells('A1:E1')
ws['A1'].font = Font(bold=True, size=14)
ws['A1'].alignment = Alignment(horizontal='center')
for cell in ws[4]:
    cell.font = Font(bold=True)
    cell.fill = PatternFill('solid', fgColor='D9EAD3')
ws['A8'].font = Font(italic=True, size=8, color='808080')
autosize(ws, 4)
ws.column_dimensions['A'].width = 34
wb.save(os.path.join(OUT, 'Polyvarna rate sheet.xlsx'))

# ---------------------------------------------------------------- file 3: first order plan (xlsx)
ALIAS = {K: 'Kadhai 24', T: 'Tiffin 3 dabba', B: 'Paani bottle 1L', P: 'Thali 12 inch', C: 'Cooker 5 ltr', W: 'Tawa', J: 'Dabba set (6)', E_: 'Kettle'}
wb = openpyxl.Workbook()
ws = wb.active
ws.title = 'First order'
plan_rows = [['Rasvanti first order (Meghna)'], [], ['Item', 'Boxes', 'Rate per box', 'Amount', 'Sell per piece', 'Sell per box']]
tot = 0
for i, n in PLAN.items():
    rate = OLD_KETTLE if i == E_ else box(i) * buy(i)
    tot += n * rate
    plan_rows.append([ALIAS[i], n, rate, n * rate, ITEMS[i][4], ITEMS[i][5]])
assert D(tot) == X['plan_total_client']
plan_rows += [[], ['Total order (before GST)', '', '', tot], ['Selling prices are before GST. Same price for everyone. - Devendra']]
for r in plan_rows:
    ws.append(r if r else [None])
ws['A1'].font = Font(bold=True, size=13)
for cell in ws[3]:
    cell.font = Font(bold=True)
    cell.fill = PatternFill('solid', fgColor='FCE4D6')
for row in ws.iter_rows(min_row=4, min_col=3, max_col=6):
    for cell in row:
        cell.number_format = '#,##0'
autosize(ws, 3, 30)
wb.save(os.path.join(OUT, 'First order plan - Meghna.xlsx'))

# ---------------------------------------------------------------- file 4: WhatsApp export (txt)
CHAT = f"""19/11/26, 6:42 pm - Messages and calls are end-to-end encrypted.
19/11/26, 6:42 pm - Devendra Rathore created group "Rasvanti Orders"
19/11/26, 6:44 pm - Devendra Rathore: All orders in this group only. No paper chits
19/11/26, 6:51 pm - Balram Godown: ok bhaiya
20/11/26, 9:03 am - Devendra Rathore: <Media omitted>
20/11/26, 11:17 am - Devendra Rathore: Shrivalli Bartan Bhandar Ujjain. Rakesh ji. 2 peti kadhai, 2 peti tiffin, 10 nag tawa. GST {G['shrivalli']}
20/11/26, 11:19 am - Meghna Rathore: Peti = full box na?
20/11/26, 11:20 am - Devendra Rathore: Haan peti = box
20/11/26, 11:32 am - Devendra Rathore: Rakesh ji called again. Tiffin 3 peti, not 2
20/11/26, 4:08 pm - Devendra Rathore: Mahakosh Hotel Supplies Bhopal: thali 4 box, cooker 2 box, kettle 1 dozen. Bill to Mahakosh Hotel Supplies LLP {G['mahakosh']}. Payment 30 days, old friend
20/11/26, 4:11 pm - Balram Godown: thali matlab dinner plate 12 inch?
20/11/26, 4:12 pm - Devendra Rathore: yes
21/11/26, 8:15 am - Balram Godown: Good morning \U0001F64F
21/11/26, 12:26 pm - Devendra Rathore: New party! Nandadeep Housewares, Nashik. Sunita madam. Bottle 5 box, dabba set 9 box. GST {G['nandadeep']}. She will send advance 35000
21/11/26, 12:27 pm - Devendra Rathore: Box rate for everybody, loose pieces at piece rate
21/11/26, 12:40 pm - Meghna Rathore: Bhaiya Nashik is Maharashtra. I will ask about GST
21/11/26, 5:55 pm - Devendra Rathore: Gopal bhai (Gopal Steel Corner, Siyaganj) may come to shop Saturday. He has no GST number. Cash or UPI only
"""
open(os.path.join(OUT, 'WhatsApp orders - Rasvanti group.txt'), 'w', encoding='utf-8').write(CHAT)

# text copy of the two price lists, for the practice chat
write_csv(os.path.join(OUT, 'imp-02-price-lists.csv'),
          [['DHATUKOSH UTENSILS PVT LTD, Dewas', f'GSTIN {G["dhatukosh"]}', 'w.e.f. 1 November 2026'], ['Sr', 'Item', 'Packing', 'HSN', 'Rate (Rs)', 'Per']]
          + [list(r) for r in DHA_ROWS] + [['Rates before GST. Payment 30 days. Dents: inform within 24 hours. Minimum order 5 boxes per item.'], []] + [list(r) for r in POL_ROWS])
write_csv(os.path.join(OUT, 'imp-02-first-order-plan.csv'), plan_rows)

if __name__ == '__main__':
    show(X)
    w, e = X['week1'], X['end']
    nums = {'opening': X['opening_total'], 'po1': X['po1_net'], 'po2': X['po2_net'], 'order': X['order_net'], 'plan': X['plan_total_client'],
            'plan diff': X['plan_difference'], 'pi1': X['pi1']['total'], 'pi2': X['pi2']['total'], 'dn': X['debit_note']['total'],
            'w1 sales': w['income'], 'w1 incl': X['week1_sales_incl_gst'], 'w1 profit': w['profit'], 'w1 tb': w['tb_total'], 'w1 stock': w['tb']['Stock In Hand'],
            'w1 godown': w['stock_godown'], 'w1 shop': w['stock_shop'], 'nov out': X['gst_nov_output'], 'nov in': X['gst_nov_input'], 'nov left': X['gst_nov_credit_left'],
            'shr pays': X['shrivalli_pays'], 'dha pays': X['dhatukosh_pays'], 'nan due': X['nandadeep_due'], 'nan paid': X['nandadeep_paid'],
            'end tb': e['tb_total'], 'end profit': e['profit'], 'end sales': e['income'], 'end stock': e['tb']['Stock In Hand'], 'end godown': e['stock_godown'], 'end shop': e['stock_shop']}
    for k in ('shrivalli', 'walkin', 'mahakosh', 'nandadeep', 'gopal', 'shrivalli_return', 'tawa_sale'):
        nums[k], nums[k + ' net'] = X[k]['total'], X[k]['net']
    for s, snap in (('w1', w), ('end', e)):
        nums.update({f'{s} {a}': abs(v) for a, v in snap['tb'].items()})
    nums.update({f'gstin {k}': v for k, v in X['gstins'].items()})
    check_notes(('imp-02-rasvanti-coach-notes.md', nums), ('imp-02-rasvanti-client-pack.md', {}))
