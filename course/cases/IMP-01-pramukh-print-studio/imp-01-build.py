"""Build the data files and expected values for IMP-01 Pramukh Print Studio.

All companies, people, GSTINs and figures are fictional practice data.
Run: python3 build_imp01.py OUTDIR
"""
import csv
import json
import os
import random
import sys
from datetime import date

import openpyxl
from openpyxl.styles import Alignment, Font, PatternFill
from PIL import Image, ImageDraw, ImageFilter, ImageFont

OUT = sys.argv[1] if len(sys.argv) > 1 else 'out'
os.makedirs(OUT, exist_ok=True)

# ---------------------------------------------------------------- GSTIN
CH = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'


def gst_check(first14):
    total = 0
    for i, c in enumerate(first14):
        p = CH.index(c) * (1 if i % 2 == 0 else 2)
        total += p // 36 + p % 36
    return CH[(36 - total % 36) % 36]


def gstin(state, pan, entity='1'):
    s = f'{state}{pan}{entity}Z'
    return s + gst_check(s)


def valid(g):
    return len(g) == 15 and gst_check(g[:14]) == g[14]


G = {
    'pramukh': gstin('27', 'KRVPP6182Q'),        # the shop itself (proprietor, comes later)
    'vistorra': gstin('27', 'AAJCV4471R'),       # Pvt Ltd, Pune
    'annavi': gstin('27', 'ABMFA2093N'),         # LLP, Pune (correct one)
    'utsavika': gstin('29', 'AAKFU8810D'),       # LLP, Bengaluru
    'shivankur': gstin('27', 'CQWPS3368L'),      # supplier, proprietor
}
# Riya typed Annavi's GSTIN with two digits swapped: same check digit, so it fails.
G['annavi_typo'] = G['annavi'][:7] + G['annavi'][8] + G['annavi'][7] + G['annavi'][9:]
assert all(valid(G[k]) for k in ('pramukh', 'vistorra', 'annavi', 'utsavika', 'shivankur'))
assert not valid(G['annavi_typo'])

# ---------------------------------------------------------------- rate card (Google Sheet export)
RATE_CARD = [
    # Item, Size / Spec, Rate (as typed), Per, Remarks
    ('Visiting Card - Standard', '300 gsm, single side, no lamination', 'Rs 650/-', '1000 pcs', ''),
    ('Visiting Card - Premium Matte', '350 gsm, both sides, matte lamination', '1,200', '1000 pcs', ''),
    ('Visiting cards std', '300gsm', '650', 'box', 'same as above?? - Riya'),
    ('Letterhead', 'A4, 100 gsm, single colour', '1800', '500 sheets', ''),
    ('Brochure A4 Tri-fold', '130 gsm art paper, both sides', '1100', '100 nos', ''),
    ('Flex Banner', 'Star flex with eyelets', '18', 'sq ft', 'printing outsourced to Shivankur'),
    ('Vinyl Sticker', 'Glossy, cut to size', '\u20b945', 'sq.ft.', ''),
    ('Wedding Card', 'Design + print + envelope', '35', 'per card', 'min order 200 cards'),
    ('Roll-up Standee', '2.5 x 6 ft, with stand and print', '2200', 'piece', ''),
    ('Lamination', 'A4', '15', 'sheet', ''),
    ('Graphic Design', 'Any design work', '600', 'hour', ''),
    ('Logo Design', '3 concepts, 2 revisions', '4500', 'logo', ''),
    ('Banner Design', '', 'as per quote', '', ''),
]
# The clean list Mauli should end up with (hidden answer: Banner Design = 800 per design).
SERVICES = {
    'Visiting Card - Standard': (650, 'Box'),
    'Visiting Card - Premium Matte': (1200, 'Box'),
    'Letterhead': (1800, 'Pack'),
    'Brochure A4 Tri-fold': (1100, 'Pack'),
    'Flex Banner': (18, 'Square Foot'),
    'Vinyl Sticker': (45, 'Square Foot'),
    'Wedding Card': (35, 'Nos'),
    'Roll-up Standee': (2200, 'Nos'),
    'Lamination': (15, 'Nos'),
    'Graphic Design': (600, 'Hour'),
    'Logo Design': (4500, 'Nos'),
    'Banner Design': (800, 'Nos'),
}
PRINTING = {'Visiting Card - Standard', 'Visiting Card - Premium Matte', 'Letterhead', 'Brochure A4 Tri-fold',
            'Flex Banner', 'Vinyl Sticker', 'Wedding Card', 'Roll-up Standee', 'Lamination'}
DESIGN = {'Graphic Design', 'Logo Design', 'Banner Design'}
assert PRINTING | DESIGN == set(SERVICES) and not PRINTING & DESIGN

# ---------------------------------------------------------------- customer diary (Riya's Excel)
DIARY = [
    # Sr, Customer, Contact person, Mobile, City, GST No, Type, Credit, Remarks
    (1, 'Vistorra Tech Solutions Pvt Ltd', 'Ankita Rao (Admin)', '98201 45567', 'Pune', G['vistorra'], 'Company', '30 days', 'Always sends PO. Pays by NEFT.'),
    (2, 'Annavi Organics LLP', 'Rohan Mehta', '+91-9765012230', 'PUNE', G['annavi_typo'], 'Company', '30 days', 'Brochures every month'),
    (3, 'Sandeep Kale', '', '9922334455', 'Pimpri', '', 'Individual', 'Cash', 'Wedding in Dec, cards order'),
    (4, 'Gyanjyot Coaching Classes', 'Prof. Deshpande', '9890011223', 'Pune', '', 'Institute', '7 days', 'Banners every admission season'),
    (5, 'Hotel Nivantara', 'Mr. Shetty / Mrs. Shetty', '020-24451234, 9881100220', 'pune', '', 'Hotel', '15 days', 'Menu cards, standees'),
    (6, 'Utsavika Events LLP', 'Kavya N', '9845098450', 'Bengaluru', G['utsavika'], 'Company', '30 days', 'Orders on WhatsApp, we courier'),
    (7, 'Vistorra Technology Solutions', 'Ankita', '9820145567', 'pune', G['vistorra'], '', '', ''),
    (8, 'Dr. Meera Joshi Clinic', 'Dr. Meera Joshi', '9767001122', 'Kothrud, Pune', '', 'Clinic', 'Cash', 'Prescription pads'),
    (9, 'Walk-in', '', '', '', '', '', 'Cash', 'for counter customers'),
]
CUSTOMERS = {  # clean answer: name -> (gst category, state, credit days)
    'Vistorra Tech Solutions Pvt Ltd': ('Registered Regular', 'Maharashtra', 30),
    'Annavi Organics LLP': ('Registered Regular', 'Maharashtra', 30),
    'Sandeep Kale': ('Unregistered', 'Maharashtra', 0),
    'Gyanjyot Coaching Classes': ('Unregistered', 'Maharashtra', 7),
    'Hotel Nivantara': ('Unregistered', 'Maharashtra', 15),
    'Utsavika Events LLP': ('Registered Regular', 'Karnataka', 30),
    'Dr. Meera Joshi Clinic': ('Unregistered', 'Maharashtra', 0),
    'Walk-in Customer': ('Unregistered', 'Maharashtra', 0),
}

# ---------------------------------------------------------------- story transactions
OPEN = {'bank': 185000, 'cash': 12000}  # as on 6 Dec 2026 night
OLD_DUES = [  # paper bills still unpaid (Curveball 1)
    ('Gyanjyot Coaching Classes', '448', date(2026, 11, 12), 6000),
    ('Hotel Nivantara', '456', date(2026, 12, 5), 2750),
]


def amt(lines):
    return sum(q * SERVICES[i][0] for i, q in lines)


INVOICES = [  # customer, date, lines, terms days, tax ('' none, 'in' CGST+SGST, 'out' IGST)
    ('Walk-in Customer', date(2026, 12, 7), [('Lamination', 40), ('Graphic Design', 1)], 0, ''),
    ('Gyanjyot Coaching Classes', date(2026, 12, 9), [('Flex Banner', 120)], 7, ''),
    ('Vistorra Tech Solutions Pvt Ltd', date(2026, 12, 10), [('Visiting Card - Premium Matte', 5), ('Roll-up Standee', 1)], 30, ''),
    ('Annavi Organics LLP', date(2026, 12, 11), [('Logo Design', 1), ('Brochure A4 Tri-fold', 2)], 30, ''),
    ('Sandeep Kale', date(2026, 12, 12), [('Wedding Card', 300)], 0, ''),
]
RECEIPTS = [  # customer, date, amount, account
    ('Walk-in Customer', date(2026, 12, 7), 1200, 'bank'),        # UPI to HDFC
    ('Sandeep Kale', date(2026, 12, 8), 5000, 'bank'),            # advance, UPI
    ('Gyanjyot Coaching Classes', date(2026, 12, 11), 2160, 'bank'),  # NEFT
    ('Sandeep Kale', date(2026, 12, 12), 5500, 'cash'),           # balance in cash
]
SUPPLIER_BILL = ('Shivankur Flex Printers', date(2026, 12, 9), 1200, 216)  # base + GST the shop cannot claim
SUPPLIER_PAY = (date(2026, 12, 12), 1416, 'bank')

GST_INVOICES = [  # after registration (effective 21 Dec 2026)
    ('Vistorra Tech Solutions Pvt Ltd', date(2026, 12, 22), [('Visiting Card - Standard', 2)], 30, 'in'),
    ('Utsavika Events LLP', date(2026, 12, 23), [('Vinyl Sticker', 100)], 30, 'out'),
]
CREDIT_NOTE = ('Vistorra Tech Solutions Pvt Ltd', date(2026, 12, 24), [('Visiting Card - Premium Matte', 1)])
TDS_RATE = 0.02

# ---------------------------------------------------------------- expected values
def r(x):
    return int(round(x))


E = {}
inv_totals = [(c, d, amt(l), t) for c, d, l, t, _ in INVOICES]
E['week1_sales'] = sum(a for _, _, a, _ in inv_totals)
E['week1_invoices'] = [(c, d.isoformat(), a, t) for c, d, a, t in inv_totals]
recv = {}
for c, _, a, _ in inv_totals:
    recv[c] = recv.get(c, 0) + a
for c, _, a, _ in RECEIPTS:
    recv[c] -= a
E['week1_ar'] = {c: v for c, v in recv.items() if v}
E['week1_ar_total'] = sum(E['week1_ar'].values())
bill_total = SUPPLIER_BILL[2] + SUPPLIER_BILL[3]
assert bill_total == SUPPLIER_PAY[1]
bank = OPEN['bank'] + sum(a for _, _, a, acc in RECEIPTS if acc == 'bank') - SUPPLIER_PAY[1]
cash = OPEN['cash'] + sum(a for _, _, a, acc in RECEIPTS if acc == 'cash')
E['week1_bank'], E['week1_cash'] = bank, cash
E['expense_outsourced'] = bill_total
E['week1_profit'] = E['week1_sales'] - bill_total
E['capital_opening'] = OPEN['bank'] + OPEN['cash']
old = sum(a for *_, a in OLD_DUES)
E['old_dues_total'] = old
E['ar_after_cb1'] = E['week1_ar_total'] + old
E['equity_after_cb1'] = E['capital_opening'] + old
# balance sheet check
assert bank + cash + E['ar_after_cb1'] == E['equity_after_cb1'] + E['week1_profit']
E['tb_week1'] = {
    'HDFC Bank (Dr)': bank, 'Cash (Dr)': cash, 'Debtors (Dr)': E['ar_after_cb1'],
    'Outsourced printing expense (Dr)': bill_total,
    'Capital / owner equity (Cr)': E['equity_after_cb1'], 'Service income (Cr)': E['week1_sales'],
    'Temporary Opening': 0,
}
dr = bank + cash + E['ar_after_cb1'] + bill_total
cr = E['equity_after_cb1'] + E['week1_sales']
assert dr == cr
E['tb_week1_total'] = dr

gst_rows = []
for c, d, l, t, kind in GST_INVOICES:
    base = amt(l)
    tax = r(base * 0.18)
    row = {'customer': c, 'date': d.isoformat(), 'net': base, 'grand': base + tax}
    if kind == 'in':
        row['cgst'] = row['sgst'] = r(base * 0.09)
    else:
        row['igst'] = tax
    gst_rows.append(row)
E['gst_invoices'] = gst_rows
cn = amt(CREDIT_NOTE[2])
E['credit_note'] = cn
vist_jan = amt(INVOICES[2][2]) - cn
tds = r(vist_jan * TDS_RATE)
E['vistorra_after_cn'] = vist_jan
E['tds'] = tds
E['vistorra_paid'] = vist_jan - tds
ar_end = {
    'Vistorra Tech Solutions Pvt Ltd': gst_rows[0]['grand'],
    'Annavi Organics LLP': E['week1_ar']['Annavi Organics LLP'],
    'Hotel Nivantara': 2750,
    'Gyanjyot Coaching Classes': 6000,
    'Utsavika Events LLP': gst_rows[1]['grand'],
}
E['ar_end'] = ar_end
E['ar_end_total'] = sum(ar_end.values())
E['bank_end'] = bank + E['vistorra_paid']
E['gstins'] = {k: v for k, v in G.items()}
# final trial balance as on 24 Dec 2026 (after GST invoices, credit note, TDS payment)
income_end = E['week1_sales'] + sum(g['net'] for g in gst_rows) - cn
out_gst = sum(g.get('cgst', 0) + g.get('sgst', 0) + g.get('igst', 0) for g in gst_rows)
E['income_end'] = income_end
E['output_gst_end'] = out_gst
E['profit_end'] = income_end - bill_total
assets = E['bank_end'] + cash + E['ar_end_total'] + tds
assert assets == E['equity_after_cb1'] + out_gst + E['profit_end'], (assets,)
E['tb_end'] = {
    'HDFC Bank (Dr)': E['bank_end'], 'Cash (Dr)': cash, 'Debtors (Dr)': E['ar_end_total'], 'TDS Receivable (Dr)': tds,
    'Outsourced printing expense (Dr)': bill_total,
    'Capital / owner equity (Cr)': E['equity_after_cb1'], 'Output GST, CGST+SGST+IGST (Cr)': out_gst,
    'Service income, net of credit note (Cr)': income_end, 'Temporary Opening': 0,
}
E['tb_end_total'] = E['bank_end'] + cash + E['ar_end_total'] + tds + bill_total
assert E['tb_end_total'] == E['equity_after_cb1'] + out_gst + income_end

# ---------------------------------------------------------------- write files
def autosize(ws):
    from openpyxl.utils import get_column_letter
    for i, col in enumerate(ws.iter_cols(min_row=2), 1):
        width = max(len(str(c.value)) if c.value is not None else 0 for c in col)
        ws.column_dimensions[get_column_letter(i)].width = min(max(10, width + 2), 48)


# Rate card: Google Sheets look (plain, header bold, frozen row)
wb = openpyxl.Workbook()
ws = wb.active
ws.title = 'Rate Card'
hdr = ['Item', 'Size / Spec', 'Rate', 'Per', 'Remarks']
ws.append(hdr)
for row in RATE_CARD:
    ws.append(list(row))
for c in ws[1]:
    c.font = Font(bold=True)
    c.fill = PatternFill('solid', fgColor='FFF2CC')
ws.freeze_panes = 'A2'
autosize(ws)
wb.save(os.path.join(OUT, 'Pramukh Rate Card - Google Sheet export.xlsx'))
with open(os.path.join(OUT, 'Pramukh Rate Card - Google Sheet export.csv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerow(hdr)
    w.writerows(RATE_CARD)

# Customer diary: messy Excel with merged title, blank row, footer
wb = openpyxl.Workbook()
ws = wb.active
ws.title = 'Regulars'
ws.append(['PRAMUKH PRINT STUDIO - REGULAR CUSTOMERS (updated by Riya)'])
ws.merge_cells('A1:I1')
ws['A1'].font = Font(bold=True, size=13)
ws['A1'].alignment = Alignment(horizontal='center')
ws.append([])
dh = ['Sr', 'Customer', 'Contact person', 'Mobile', 'City', 'GST No', 'Type', 'Credit', 'Remarks']
ws.append(dh)
for c in ws[3]:
    c.font = Font(bold=True)
    c.fill = PatternFill('solid', fgColor='DDEBF7')
for row in DIARY:
    ws.append(list(row))
ws.append([])
ws.append(['', 'Total customers: 9'])
autosize(ws)
wb.save(os.path.join(OUT, 'Customer list - Riya.xlsx'))
with open(os.path.join(OUT, 'Customer list - Riya.csv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerow(['PRAMUKH PRINT STUDIO - REGULAR CUSTOMERS (updated by Riya)'])
    w.writerow([])
    w.writerow(dh)
    w.writerows(DIARY)
    w.writerow([])
    w.writerow(['', 'Total customers: 9'])

# ---------------------------------------------------------------- paper bill photo (#456)
F = '/usr/share/fonts/truetype/dejavu/'
def font(name, size):
    return ImageFont.truetype(F + name, size)


W, H = 1100, 1500
page = Image.new('RGB', (W, H), (250, 246, 232))
d = ImageDraw.Draw(page)
random.seed(7)
for _ in range(9000):  # paper grain
    x, y = random.randrange(W), random.randrange(H)
    g = random.randint(228, 246)
    d.point((x, y), fill=(g, g - 3, g - 14))
red = (176, 40, 40)
d.rectangle([40, 40, W - 40, H - 40], outline=red, width=3)
d.text((W // 2, 95), 'PRAMUKH PRINT STUDIO', font=font('DejaVuSerif-Bold.ttf', 50), fill=red, anchor='mm')
d.text((W // 2, 150), 'Visiting Cards  |  Letterheads  |  Flex  |  Wedding Cards  |  Design', font=font('DejaVuSans.ttf', 22), fill=red, anchor='mm')
d.text((W // 2, 185), 'Shop 4, Kesar Chambers, Laxmi Road, Pune 411030   Ph: 98220 41178', font=font('DejaVuSans.ttf', 20), fill=red, anchor='mm')
d.line([60, 215, W - 60, 215], fill=red, width=2)
d.text((W // 2, 245), 'CASH / CREDIT MEMO', font=font('DejaVuSans-Bold.ttf', 26), fill=red, anchor='mm')
d.text((80, 290), 'No.', font=font('DejaVuSans-Bold.ttf', 28), fill=red)
d.text((140, 284), '456', font=font('DejaVuSansMono-Bold.ttf', 40), fill=(30, 30, 140))
d.text((700, 290), 'Date:', font=font('DejaVuSans.ttf', 26), fill=red)
hand = font('DejaVuSerif-Italic.ttf', 34)
blue = (32, 48, 150)
d.text((790, 284), '05/12/2026', font=hand, fill=blue)
d.text((80, 360), 'M/s.', font=font('DejaVuSans.ttf', 26), fill=red)
d.line([150, 395, W - 80, 395], fill=red, width=1)
d.text((165, 350), 'Hotel Nivantara, Pune', font=hand, fill=blue)
# table
top, bottom = 430, 1180
cols = [60, 140, 640, 790, 930, W - 60]
d.rectangle([60, top, W - 60, bottom], outline=red, width=2)
for x in cols[1:-1]:
    d.line([x, top, x, bottom], fill=red, width=2)
d.line([60, top + 50, W - 60, top + 50], fill=red, width=2)
for x0, x1, t in zip(cols, cols[1:], ['Sr', 'Particulars', 'Qty', 'Rate', 'Amount']):
    d.text(((x0 + x1) // 2, top + 25), t, font=font('DejaVuSans-Bold.ttf', 24), fill=red, anchor='mm')
rows = [('1', 'Menu card printing (A4)', '50', '40', '2000'),
        ('2', 'Lamination', '50', '15', '750')]
y = top + 80
for sr, p, q, rt, a in rows:
    d.text((100, y), sr, font=hand, fill=blue, anchor='mm')
    d.text((160, y - 20), p, font=hand, fill=blue)
    d.text((715, y), q, font=hand, fill=blue, anchor='mm')
    d.text((860, y), rt, font=hand, fill=blue, anchor='mm')
    d.text((W - 80, y), a, font=hand, fill=blue, anchor='rm')
    y += 75
d.line([60, bottom - 60, W - 60, bottom - 60], fill=red, width=2)
d.text((cols[3] + 10, bottom - 45), 'TOTAL', font=font('DejaVuSans-Bold.ttf', 26), fill=red)
d.text((W - 80, bottom - 30), '2750', font=font('DejaVuSerif-BoldItalic.ttf', 38), fill=blue, anchor='rm')
d.text((80, 1210), 'Rupees', font=font('DejaVuSans.ttf', 24), fill=red)
d.text((190, 1200), 'Two thousand seven hundred fifty only', font=hand, fill=blue)
d.text((80, 1290), 'Credit - 15 days', font=hand, fill=blue)
d.text((W - 90, 1400), 'For PRAMUKH PRINT STUDIO', font=font('DejaVuSans.ttf', 22), fill=red, anchor='rm')
d.text((W - 160, 1350), 'B. Patel', font=font('DejaVuSerif-Italic.ttf', 40), fill=blue, anchor='rm')
d.text((80, 1400), 'E. & O.E.', font=font('DejaVuSans.ttf', 20), fill=red)
# make it look like a phone photo: rotate, shadow, warm light
photo = page.rotate(-2.2, resample=Image.BICUBIC, expand=True, fillcolor=(92, 74, 58))
bg = Image.new('RGB', (photo.width + 120, photo.height + 120), (92, 74, 58))
shadow = Image.new('L', photo.size, 0)
ImageDraw.Draw(shadow).rectangle([10, 10, photo.width - 10, photo.height - 10], fill=150)
shadow = shadow.filter(ImageFilter.GaussianBlur(18))
bg.paste((40, 30, 22), (78, 84), shadow)
mask = Image.new('L', page.size, 255).rotate(-2.2, expand=True)
bg.paste(photo, (60, 60), mask)
vignette = Image.new('L', bg.size, 0)
ImageDraw.Draw(vignette).ellipse([-200, -200, bg.width + 200, bg.height + 200], fill=255)
vignette = vignette.filter(ImageFilter.GaussianBlur(160))
bg = Image.composite(bg, Image.new('RGB', bg.size, (30, 24, 18)), vignette)
bg = bg.resize((bg.width * 3 // 4, bg.height * 3 // 4), Image.LANCZOS)
bg.save(os.path.join(OUT, 'Photo of last paper bill 456.jpg'), quality=86)

# ---------------------------------------------------------------- logo
logo = Image.new('RGBA', (840, 270), (255, 255, 255, 0))
d = ImageDraw.Draw(logo)
for i, colr in enumerate([(0, 174, 239), (236, 0, 140), (255, 222, 0), (35, 31, 32)]):
    cx = 70 + i * 52
    d.ellipse([cx, 80, cx + 110, 190], fill=colr + (215,))
d.text((372, 105), 'PRAMUKH', font=font('DejaVuSans-Bold.ttf', 74), fill=(35, 31, 32))
d.text((376, 190), 'PRINT  STUDIO', font=font('DejaVuSans.ttf', 40), fill=(236, 0, 140))
logo.save(os.path.join(OUT, 'Pramukh logo.png'))

with open(os.path.join(OUT, 'expected.json'), 'w') as f:
    json.dump(E, f, indent=2, default=str)
print(json.dumps(E, indent=2, default=str))
