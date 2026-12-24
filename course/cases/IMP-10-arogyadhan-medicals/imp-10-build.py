"""Build the client files and the expected numbers for IMP-10 Arogyadhan Medicals.

A pharmacy leaving Marg: batches, expiry, loose tablets, no purchase rates.
All companies, people, brands, batches, GSTINs and figures are fictional practice data. No brand here is a real medicine.
Run: python3 imp-10-build.py            (writes files/ and prints the expected numbers)
"""
import calendar
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'scripts'))
from caselib import *  # noqa: E402,F403
import openpyxl  # noqa: E402
from openpyxl.styles import Font  # noqa: E402

OUT = outdir()
X = {}
G = {'Arogyadhan Medicals': gstin('27', 'BNCPW6604L'), 'Sanjivanika Pharma Distributors': gstin('27', 'AAGFS8127R'), 'Aushadhika Agencies': gstin('27', 'CKTPA2958G'),
     'Dhanvira Healthcare LLP': gstin('27', 'AASFD7741P'), 'Kavyanjali Nursing Home': gstin('27', 'AAJTK3306E')}
US, SAN, AUS, DHA, KAV = G
KUL = 'V. P. Kulkarni'

# ---------------------------------------------------------------- items: units in a pack, HSN, GST %, MRP per pack (GST inside), buying rate per pack
I = {
    'Shamolin 650 Tablet': (15, '300490', 5, '31.50', 21), 'Udarex 40 Tablet': (10, '300490', 5, 105, 70), 'Amoxivara 500 Capsule': (10, '300420', 5, 84, 56),
    'Madhumet 500 SR Tablet': (10, '300490', 5, 42, 28), 'Telmivaan 40 Tablet': (10, '300490', 5, '73.50', 49), 'Cetrinaya 10 Tablet': (10, '300490', 5, 21, 14),
    'Kasavex Syrup 100 ml': (1, '300490', 5, 126, 84), 'Dantkosh Toothpaste 100 g': (1, '330610', 5, '94.50', 66), 'Pravahi ORS Sachet': (1, '300490', 5, 21, 14),
    'Insuvaan R 10 ml Vial': (1, '30043110', 5, 168, 118), 'Twachaya Face Cream 50 g': (1, '330499', 18, 236, 140), 'Tapmitra Thermometer': (1, '902519', 5, 210, 130),
}
SHA, UDA, AMO, MAD, TEL, CET, KAS, DAN, ORS, INS, TWA, TAP = I
pack, gst_of, mrp = (lambda i: I[i][0]), (lambda i: I[i][2]), (lambda i: D(I[i][3]))
buy = lambda i: D(I[i][4]) / pack(i)  # per tablet or piece
sell = lambda i: mrp(i) / (1 + D(gst_of(i)) / 100) / pack(i)  # per tablet or piece, before GST
for i in I:
    assert sell(i) == int(sell(i)) and buy(i) < sell(i), i
# batch: (item, expiry MM/YY, packs, loose, in Marg packs, in Marg loose)
B = {
    'PB2311': (SHA, '08/27', 40, 0), 'SH2409': (SHA, '12/26', 6, 5), 'UD118': (UDA, '05/27', 22, 0), 'UD097': (UDA, '10/26', 4, 0), 'PB2311 ': (AMO, '03/27', 15, 0),
    'MM552': (MAD, '01/28', 60, 0), 'TV31': (TEL, '09/27', 35, 2), 'TV28': (TEL, '11/26', 3, 0), 'CT78': (CET, '07/27', 28, 0), 'KX9': (KAS, '04/27', 24, 0), 'DK4': (DAN, '08/28', 18, 0),
    'OR12': (ORS, '02/28', 90, 0), 'IN6': (INS, '03/27', 12, 0), 'TC2': (TWA, '11/27', 10, 0), '': (TAP, '', 7, 0),
}
EXPIRED = ('UD097', 'TV28')
NO_RATE = ('KX9', 'TC2')  # no purchase bill found: 70% of MRP before GST
for b in NO_RATE:
    i = B[b][0]
    assert D(I[i][4]) == mrp(i) / (1 + D(gst_of(i)) / 100) * D('0.7')
units = lambda b: B[b][2] * pack(B[b][0]) + B[b][3]
last = lambda mmyy: date(2000 + int(mmyy[3:]), int(mmyy[:2]), calendar.monthrange(2000 + int(mmyy[3:]), int(mmyy[:2]))[1])
X['mrp_value'] = sum(D(units(b)) / pack(B[b][0]) * mrp(B[b][0]) for b in B)
X['units'] = {b.strip() + ' ' + B[b][0]: units(b) for b in B}

# ---------------------------------------------------------------- books. Items are (item, batch), quantities are tablets or pieces
SHOP, BOX = 'Shop', 'Expiry Box'
BK = Books(lambda k, r: gst_of(k[0]), stock_items={(v[0], b) for b, v in B.items()} | {(SHA, 'PB2410'), (MAD, 'MM601')}, warehouse=SHOP)
S6 = day('Sun 6 Dec 2026')
CUST_OPEN = [('18 Nov 2026', 'KB/1180', KAV, 4830), ('28 Nov 2026', 'KB/1204', KAV, 3150), ('30 Nov 2026', 'KB/1209', KUL, 1260)]
SUPP_OPEN = [('14 Nov 2026', 'SP/2291', SAN, 18900), ('28 Nov 2026', 'SP/2377', SAN, 12600), ('20 Nov 2026', 'AA/815', AUS, 9450), ('25 Nov 2026', 'DH/5521', DHA, 23600)]
CN = 1470
dt = lambda t: datetime.strptime(t, '%d %b %Y').date()
for d_, r, p, a in CUST_OPEN:
    BK.L.post(dt(d_), f'Opening {r}', [('Debtors', a, p), ('Temporary Opening', -a)])
for d_, r, p, a in SUPP_OPEN:
    BK.L.post(dt(d_), f'Opening {r}', [('Creditors', -a, p), ('Temporary Opening', a)])
X['stock_shop'] = BK.opening_stock(S6, 'Opening stock', [((v[0], b), units(b), buy(v[0])) for b, v in B.items() if b not in EXPIRED])
X['stock_box'] = BK.opening_stock(S6, 'Opening stock, expired', [((B[b][0], b), units(b), buy(B[b][0]), BOX) for b in EXPIRED])
X['stock'] = X['stock_shop'] + X['stock_box']
BAL = [('Bank of Maharashtra', 312400), ('Cash', 18650), ('Security Deposit: shop', 75000), ('Furniture and Fridge', 185000), ('Input Tax CGST', 2310), ('Input Tax SGST', 2310),
       ('Output Tax CGST', -4180), ('Output Tax SGST', -4180), ('Bank Loan', -120000)]
X['ar_open'], X['ap_bills'] = D(sum(x[3] for x in CUST_OPEN)), D(sum(x[3] for x in SUPP_OPEN))
X['ap_open'] = X['ap_bills'] - CN
X['capital'] = sum(D(v) for _, v in BAL) + X['stock'] + X['ar_open'] - X['ap_open']
BK.journal(S6, 'Opening', BAL + [('Creditors', CN, SAN), ('Capital: Rohini', -X['capital']), ('Temporary Opening', X['capital'] - sum(D(v) for _, v in BAL) - CN)])
X['open'] = BK.snap(S6)
assert 'Temporary Opening' not in X['open']['tb']

# ---------------------------------------------------------------- week 1
MON, TUE, WED, THU, FRI, SAT = [day(x) for x in ('Mon 7 Dec 2026', 'Tue 8 Dec 2026', 'Wed 9 Dec 2026', 'Thu 10 Dec 2026', 'Fri 11 Dec 2026', 'Sat 12 Dec 2026')]
WALK, UPI, CASH = 'Walk-in Customer', 'Bank of Maharashtra', 'Cash'
SALES = []


def bill(d, what, lines, mode, who=WALK):
    """lines: (batch, packs, loose)"""
    ls = [((B[b][0] if b in B else {'PB2410': SHA, 'MM601': MAD}[b], b), p * pack(B[b][0]) + l) for b, p, l in lines]
    r = BK.sell(d, what, who, [(k, q, sell(k[0])) for k, q in ls])
    if mode:
        BK.receive(d, who, r['total'], mode)
    SALES.append((d, what, r, {UPI: 'UPI', CASH: 'Cash', None: 'Credit'}[mode]))
    return r


AMX = 'PB2311 '  # Amoxivara's batch has the same number as Shamolin's
bill(MON, '2 strips Shamolin, 1 strip Cetrinaya', [('SH2409', 2, 0), ('CT78', 1, 0)], CASH)
bill(MON, '4 loose Udarex tablets', [('UD118', 0, 4)], UPI)
bill(MON, '2 strips Telmivaan, 2 strips Udarex', [('TV31', 2, 0), ('UD118', 2, 0)], UPI)
X['scheme_rate'] = D(1100) / 440  # 40 strips paid at 27.50, 4 free, 440 tablets
X['p1'] = BK.buy(MON, 'SP/2431', SAN, [((SHA, 'PB2410'), 1500, buy(SHA)), ((MAD, 'MM601'), 440, X['scheme_rate'])])
X['kav'] = bill(TUE, 'Kavyanjali: 5 strips Amoxivara, 4 Kasavex, 20 Pravahi', [(AMX, 5, 0), ('KX9', 4, 0), ('OR12', 20, 0)], None, KAV)
bill(TUE, '1 Twachaya cream, 2 Dantkosh', [('TC2', 1, 0), ('DK4', 2, 0)], UPI)
bill(WED, '2 Insuvaan vials', [('IN6', 2, 0)], CASH)
bill(WED, '2 strips Telmivaan, 3 strips Madhumet', [('TV31', 2, 0), ('MM552', 3, 0)], UPI)
BK.receive(WED, KAV, 4830, 'Bank of Maharashtra')
X['san_pay'] = D(18900 - CN)
BK.pay(THU, SAN, X['san_pay'], 'Bank of Maharashtra')
bill(THU, '3 strips Cetrinaya, 5 Pravahi', [('CT78', 3, 0), ('OR12', 5, 0)], CASH)
bill(FRI, '4 strips Shamolin, long expiry', [('PB2311', 4, 0)], CASH)
bill(SAT, '1 thermometer, 1 Kasavex', [('', 1, 0), ('KX9', 1, 0)], UPI)


def full(asof):
    s = BK.snap(asof)
    s.update({w: BK.S.value(w) for w in (SHOP, BOX)})
    s['net'], s['cogs'] = -s['tb']['Sales'], s['tb']['Cost of Goods Sold']
    s['gross'] = s['net'] - s['cogs']
    return s


X['week'] = full(SAT)
X['week_incl'] = sum(r['total'] for *_, r, _ in SALES)
X['week_mode'] = {m: sum(r['total'] for *_, r, mm in SALES if mm == m) for m in ('UPI', 'Cash', 'Credit')}
X['week_gst'] = {k: -X['week']['tb'][f'Output Tax {k}'] - 4180 for k in ('CGST', 'SGST')}
stock_now = lambda: {f'{i} {b.strip()}'.strip(): BK.S.qty((i, b)) for i, b in BK.stock_items if BK.S.qty((i, b))}
X['week_stock'] = stock_now()

# ---------------------------------------------------------------- hypercare
COST = lambda k: buy(k[0])
T1 = [((CET, 'CT78'), 10, sell(CET))]
X['t1'] = BK.sell(day('Mon 14 Dec 2026'), 'Return Cetrinaya', WALK, T1, ret=True, cost_rate={T1[0][0]: buy(CET)})
BK.journal(day('Mon 14 Dec 2026'), 'Refund', [('Debtors', X['t1']['total'], WALK), ('Cash', -X['t1']['total'])])
R15 = day('Tue 15 Dec 2026')
X['recall_left'] = BK.S.qty((AMO, AMX))
X['recall_back'] = BK.sell(R15, 'Return Kavyanjali', KAV, [((AMO, AMX), 50, sell(AMO))], ret=True, cost_rate={(AMO, AMX): buy(AMO)})
X['recall_supplier'] = BK.buy(R15, 'Debit note, recall', SAN, [((AMO, AMX), 150, buy(AMO))], ret=True)
X['near_expiry'] = BK.S.qty((SHA, 'SH2409'))
X['near_expiry_value'] = X['near_expiry'] * buy(SHA)
R17 = day('Thu 17 Dec 2026')
X['udarex_back'] = BK.buy(R17, 'Debit note, expired Udarex', SAN, [((UDA, 'UD097'), 40, buy(UDA), BOX)], ret=True)
X['writeoff'] = BK.adjust(R17, (TEL, 'TV28'), -30, BOX, against='Expired Stock')
assert BK.S.value(BOX) == 0
R18 = day('Fri 18 Dec 2026')
X['stock_18'] = BK.snap(R18)['stock']
X['rule_value'] = sum(BK.S.qty((B[b][0], b)) * buy(B[b][0]) for b in NO_RATE)
X['kul'] = bill(day('Mon 21 Dec 2026'), 'Kulkarni', [('UD118', 1, 0), ('MM552', 1, 0)], None, KUL)
X['kul_pays'] = 1260 + X['kul']['total']
BK.receive(day('Mon 21 Dec 2026'), KUL, X['kul_pays'], UPI)
END = day('Wed 23 Dec 2026')
X['end'] = full(END)
X['end_stock'] = stock_now()
X['end_profit'] = X['end']['gross'] - X['writeoff']

# ================================================================ file 1: batch stock from Marg
PACKS = {SHA: '1x15 TAB', UDA: '10T', AMO: '1*10 CAP', MAD: '10 TAB', TEL: '1x10', CET: '10T', KAS: '100ML', DAN: '100GM', ORS: 'SACHET', INS: 'VIAL', TWA: '50GM', TAP: 'PC'}
COMP = {SHA: 'NAVJYOTA LABS', UDA: 'VIDHARA PHARMA', AMO: 'VIDHARA PHARMA', MAD: 'NAVJYOTA LABS', TEL: 'KAIVALYA REMEDIES', CET: 'KAIVALYA REMEDIES', KAS: 'NAVJYOTA LABS', DAN: 'DANTKOSH CARE',
        ORS: 'KAIVALYA REMEDIES', INS: 'VIDHARA PHARMA', TWA: 'TWACHAYA', TAP: 'TAPMITRA'}
rows = [['AROGYADHAN MEDICALS, NASHIK'], ['BATCH WISE STOCK AS ON 06-12-2026'], [], ['ITEM', 'COMPANY', 'PACK', 'BATCH', 'EXPIRY', 'QTY', 'MRP', 'MRP VALUE']]
total = D(0)
for b, (i, e, p, l) in B.items():
    name = 'SHAMOLIN-650 TAB' if b == 'SH2409' else i.upper().replace(' TABLET', ' TAB').replace(' CAPSULE', ' CAP')
    e = {'MM552': 'Jan-28', 'KX9': '0427'}.get(b, e)
    if b == 'CT78':
        rows.append([name, COMP[i], PACKS[i], 'CT77', '06/27', '-2', float(mrp(i)), -42.0])
        total -= 42
        p = 30
    val = (D(p) + D(l) / pack(i)) * mrp(i)
    total += val
    rows.append([name, COMP[i], PACKS[i], b.strip(), e, f'{p}:{l}' if l else str(p), float(mrp(i)), float(val)])
assert total == X['mrp_value']
rows += [[], ['TOTAL STOCK VALUE (AT MRP)', '', '', '', '', '', '', float(total)]]
wb = openpyxl.Workbook()
ws = wb.active
ws.title = 'Batch Stock'
for r in rows:
    ws.append(r if r else [None])
ws['A1'].font = Font(bold=True, size=12)
for c in ws[4]:
    c.font = Font(bold=True)
autosize(ws, 4)
for r in ws.iter_rows(min_row=5, min_col=7, max_col=8):
    for c in r:
        c.number_format = '0.00'
wb.save(os.path.join(OUT, 'Marg - Batch Stock 06-12-2026.xlsx'))
write_csv(os.path.join(OUT, 'imp-10-marg-batch-stock.csv'), rows)

# ================================================================ file 2: party outstanding from Marg
DL = {SAN: 'MH-NZ-118204, 118205', AUS: '', DHA: 'MH-MZ-220917, 220918', KAV: '', KUL: ''}
AREA = {SAN: 'NASHIK ROAD', AUS: 'PANCHAVATI', DHA: 'MUMBAI', KAV: 'COLLEGE ROAD', KUL: 'GANGAPUR ROAD'}
out = [['AROGYADHAN MEDICALS, NASHIK'], ['PARTY OUTSTANDING AS ON 06-12-2026'], [], ['TYPE', 'PARTY', 'AREA', 'DL NO', 'GSTIN', 'BILL NO', 'DATE', 'AMOUNT']]
g_out = {**G, AUS: ''}
for d_, r, p, a in SUPP_OPEN:
    out.append(['PAYABLE', p.upper(), AREA[p], DL[p], g_out.get(p, ''), r, dt(d_).strftime('%d-%m-%Y'), a])
out.insert(6, ['PAYABLE', SAN.upper(), AREA[SAN], DL[SAN], G[SAN], 'CN/44', '30-11-2026', -CN])
out.append(['', 'TOTAL PAYABLE (BILLS)', '', '', '', '', '', int(X['ap_bills'])])
for d_, r, p, a in CUST_OPEN:
    out.append(['RECEIVABLE', p.upper(), AREA[p], DL[p], g_out.get(p, ''), r, dt(d_).strftime('%d-%m-%Y'), a])
out.append(['', 'TOTAL RECEIVABLE', '', '', '', '', '', int(X['ar_open'])])
wb = openpyxl.Workbook()
ws = wb.active
ws.title = 'Outstanding'
for r in out:
    ws.append(r if r else [None])
for c in ws[4]:
    c.font = Font(bold=True)
autosize(ws, 4)
wb.save(os.path.join(OUT, 'Marg - Party Outstanding 06-12-2026.xlsx'))
write_csv(os.path.join(OUT, 'imp-10-marg-outstanding.csv'), out)

# ================================================================ file 3: purchase bills Amol typed from paper
reg = [['Bill date', 'Distributor', 'Bill no', 'Item', 'Batch', 'Packs', 'Rate per pack (before GST)']]
SRC = {'PB2311': ('12/10/2026', SAN, 'SP/2104', 50), 'SH2409': ('22/06/2026', SAN, 'SP/1217', 40), 'UD118': ('28/11/2026', SAN, 'SP/2377', 25), 'UD097': ('09/03/2026', SAN, 'SP/0388', 20), AMX: ('28/11/2026', SAN, 'SP/2377', 20),
       'MM552': ('20/11/2026', AUS, 'AA/815', 70), 'TV31': ('20/11/2026', AUS, 'AA/815', 40), 'TV28': ('15/04/2026', AUS, 'AA/102', 20), 'CT78': ('25/11/2026', DHA, 'DH/5521', 40), 'DK4': ('25/11/2026', DHA, 'DH/5521', 24),
       'OR12': ('25/11/2026', DHA, 'DH/5521', 100), 'IN6': ('25/11/2026', DHA, 'DH/5521', 15), '': ('25/11/2026', DHA, 'DH/5521', 10)}
for b, (d_, p, n, q) in SRC.items():
    reg.append([d_, p, n, B[b][0], b.strip(), q, I[B[b][0]][4]])
reg.append(['', '', '', 'Kasavex and Twachaya: bill not found. Sorry. - Amol'])
write_csv(os.path.join(OUT, 'Purchase rates from bills - Amol.csv'), reg)

# ================================================================ file 4: balances
open(os.path.join(OUT, 'CA message - balances 6 Dec.txt'), 'w', encoding='utf-8').write(f"""CA Nikhil Kasar, WhatsApp, 6 December 2026, 9:15 pm

Rohini madam, balances tonight:
Bank of Maharashtra 3,12,400
Cash in counter 18,650
Shop deposit 75,000
Furniture and medicine fridge 1,85,000
Bank loan 1,20,000 (to pay)
GST: input CGST 2,310 and SGST 2,310. Output CGST 4,180 and SGST 4,180, not yet paid.

Stock: please take at purchase rate, not MRP. If a bill is not found, take 70% of MRP before GST. I have agreed this with you for last year also.
Capital: whatever balances. Tell me the figure.
April to today's profit stays in my file. New software starts from balance sheet.
""")

if __name__ == '__main__':
    show({k: v for k, v in X.items()})
    nums = {k: X[k] for k in ('mrp_value', 'stock_shop', 'stock_box', 'stock', 'ar_open', 'ap_bills', 'ap_open', 'capital', 'week_incl', 'san_pay', 'near_expiry', 'near_expiry_value', 'writeoff', 'stock_18', 'rule_value',
                              'kul_pays', 'end_profit', 'recall_left')}
    for n, (_, w, r, _) in enumerate(SALES[:-1]):
        nums[f'sale {n} {w}'], nums[f'sale {n} net'] = r['total'], r['net']
    for k in ('p1', 'recall_back', 'recall_supplier', 'udarex_back', 'kul', 't1'):
        nums[k] = X[k]['total']
    for s in ('open', 'week', 'end'):
        nums[s + ' total'], nums[s + ' stock'] = X[s]['total'], X[s]['stock']
        nums.update({f'{s} {a}': abs(b) for a, b in X[s]['tb'].items()})
    for s in ('week', 'end'):
        nums.update({f'{s} {w}': X[s][w] for w in (SHOP, 'net', 'cogs', 'gross')})
    nums.update({f'gstin {k}': g for k, g in G.items()})
    check_notes(('imp-10-arogyadhan-coach-notes.md', nums), ('imp-10-arogyadhan-client-pack.md', {}))
