"""Build the client files and the expected numbers for GR-Y, the Yellow Belt grading: Patrankit Stationers.

A small move from Tally and Excel, unseen and solo. All companies, people, GSTINs and figures are fictional.
Run: python3 gr-y-build.py            (writes files/ and prints the expected numbers)
"""
import os
import sys
from datetime import timedelta

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'scripts'))
from caselib import *  # noqa: E402,F403
import openpyxl  # noqa: E402
from openpyxl.styles import Font  # noqa: E402

OUT = outdir()
X = {}
G = {'Patrankit Stationers': gstin('21', 'CGZPM5148B'), 'Ushakothi Book House': gstin('21', 'AAMFU2790J'), 'Dandakvan Traders': gstin('22', 'BPQPD6317M'), 'Hooghlika Paper Mart LLP': gstin('19', 'AAGFH4685T'),
     'Kalinganti Stationery Supplies': gstin('21', 'DNRPK1926S')}
US, USH, DAN, HOO, KAL = G
SAR, NAL = 'Saraswata Vidyapitha', 'Nalabana Public School'
G_USH_WRONG = swap(G[USH], 7)
# item: (HSN, GST %, cost, price, qty in Excel)
I = {'Exercise Book 200 pages': ('48202000', 0, 32, 40, 2400), 'Exercise Book 100 pages': ('48202000', 0, 18, 23, 3000), 'Ball Pen Blue': ('960810', 18, 5, 7, -200), 'Geometry Box': ('90172010', 5, 62, 80, 260),
     'A4 Paper Ream': ('480256', 18, 215, 255, 180), 'Stapler No 10': ('84729010', 18, 45, 60, 90), 'Pencil Box of 10': ('960910', 0, 28, 35, 400)}
E2, E1, PEN, GEO, A4, STA, PCL = I
cost, price = (lambda i: D(I[i][2])), (lambda i: D(I[i][3]))
PEN_COUNT = 800
QTY = {i: (PEN_COUNT if i == PEN else v[4]) for i, v in I.items()}
X['stock_excel'] = sum(cost(i) * I[i][4] for i in I)
X['stock'] = sum(cost(i) * q for i, q in QTY.items())
AR = [('12 Mar 2026', 'PS/131', NAL, 14200), ('6 Sep 2026', 'PS/61', SAR, 26400), ('15 Oct 2026', 'PS/74', USH, 35400), ('11 Nov 2026', 'PS/86', 'Saraswata Vidyapith', 9800), ('24 Nov 2026', 'PS/90', DAN, 21600)]
AP = [('30 Oct 2026', 'HPM/3318', HOO, 53100), ('18 Nov 2026', 'KS/407', KAL, 18900)]
ON_ACC = 5000
X['bills'], X['debtors'], X['creditors'] = D(sum(b[3] for b in AR)), D(sum(b[3] for b in AR) - ON_ACC), D(sum(b[3] for b in AP))
T = {'Cash': 12600, 'Utkal Bank A/c': 186400, 'Sundry Debtors': X['debtors'], 'Shop Deposit': 60000, 'Furniture': 48000, 'Input CGST': 2160, 'Input SGST': 2160, 'Input IGST': 4320, 'Opening Stock': 210000,
     'Purchase A/c': 1520000, 'Salary': 144000, 'Shop Rent': 72000, 'Other Expenses': 18600, 'Sundry Creditors': -X['creditors'], 'Output CGST': -3780, 'Output SGST': -3780, 'Sales A/c': -1860000}
T['Capital A/c'] = -sum(D(v) for v in T.values())
X['tally_total'] = sum(D(v) for v in T.values() if D(v) > 0)
X['capital'] = -T['Capital A/c']
X['cogs'] = D(210000 + 1520000) - X['stock']
X['profit_tally'] = D(1860000) - (D(210000 + 1520000) - X['stock_excel']) - 144000 - 72000 - 18600  # with the Excel stock as it was
X['profit'] = D(1860000) - X['cogs'] - 144000 - 72000 - 18600

BK = Books({i: v[1] for i, v in I.items()})
CUT, BANK = day('Mon 30 Nov 2026'), 'Utkal Bank'
dt = lambda t: datetime.strptime(t, '%d %b %Y').date()
clean = lambda p: SAR if p == 'Saraswata Vidyapith' else p
for d_, r, p, a in AR:
    BK.L.post(dt(d_), f'Opening {r}', [('Debtors', a, clean(p)), ('Temporary Opening', -a)])
for d_, r, p, a in AP:
    BK.L.post(dt(d_), f'Opening {r}', [('Creditors', -a, p), ('Temporary Opening', a)])
BK.opening_stock(CUT, 'Opening stock', [(i, q, cost(i)) for i, q in QTY.items()])
JE = [('Cash', 12600), (BANK, 186400), ('Security Deposit: shop', 60000), ('Furniture and Fixtures', 48000), ('Input Tax CGST', 2160), ('Input Tax SGST', 2160), ('Input Tax IGST', 4320), ('Output Tax CGST', -3780),
      ('Output Tax SGST', -3780), ('Capital: Subhashree', -X['capital']), ('Profit till 30 Nov 2026', -X['profit']), ('Debtors', -ON_ACC, SAR)]
BK.journal(CUT, 'Opening', JE + [('Temporary Opening', -sum(D(l[1]) for l in JE))])
X['open'] = BK.snap(CUT)
assert 'Temporary Opening' not in X['open']['tb']

P = lambda i, q: (i, q, price(i))
TUE, WED, THU, FRI, SAT = [day(x) for x in ('Tue 1 Dec 2026', 'Wed 2 Dec 2026', 'Thu 3 Dec 2026', 'Fri 4 Dec 2026', 'Sat 5 Dec 2026')]
X['s1'] = BK.sell(TUE, 'SI Saraswata', SAR, [P(E2, 300), P(GEO, 50)])
X['p1'] = BK.buy(WED, 'HPM/3402', HOO, [(PEN, 1000, 5), (STA, 40, 45)], inter=True)
X['s2'] = BK.sell(THU, 'SI Ushakothi', USH, [P(A4, 40), P(PEN, 500)])
BK.receive(FRI, SAR, 20000, BANK)
X['s3'] = BK.sell(FRI, 'SI Dandakvan', DAN, [P(E1, 500), P(STA, 20)], inter=True)
BK.pay(SAT, HOO, 53100, BANK)
sales = lambda s: -s['tb']['Sales']
X['week'] = BK.snap(SAT)
X['week_total'] = X['s1']['total'] + X['s2']['total'] + X['s3']['total']
X['week_net'], X['week_cost'] = sales(X['week']), X['week']['tb']['Cost of Goods Sold']
X['week_gross'] = X['week_net'] - X['week_cost']
X['sar'] = X['week']['ar'][SAR]
X['ret'] = BK.sell(day('Mon 7 Dec 2026'), 'Return Saraswata', SAR, [P(GEO, 10)], ret=True, cost_rate={GEO: 62})
X['wet'] = BK.adjust(day('Tue 8 Dec 2026'), A4, -3)
BK.receive(day('Tue 8 Dec 2026'), USH, 35400, BANK)
END = day('Wed 9 Dec 2026')
X['end'] = BK.snap(END)
X['end_profit'] = sales(X['end']) - X['end']['tb']['Cost of Goods Sold'] - X['wet']
X['qty'] = {i: BK.S.qty(i) for i in I}
# open for more than 60 days on 9 Dec: Nalabana's March bill, and what is left of PS/61 after 5,000 and 20,000
X['ps61_left'] = D(26400 - ON_ACC - 20000)
X['nal_days'], X['sar_days'] = (END - dt('12 Mar 2026')).days, (END - dt('6 Sep 2026')).days
X['gst_out'] = -sum(X['end']['tb'].get(f'Output Tax {k}', D(0)) for k in ('CGST', 'SGST', 'IGST')) - 7560

# ================================================================ files
wb = openpyxl.Workbook()
wb.remove(wb.active)


def sheet(title, rows, hdr=1):
    ws = wb.create_sheet(title)
    for r in rows:
        ws.append(r if r else [None])
    for c in ws[hdr]:
        c.font = Font(bold=True)
    autosize(ws, hdr)


num = lambda v: int(D(v))
parties = [['Name', 'Type', 'City', 'State', 'GST No', 'Phone'], [SAR, 'School', 'Cuttack', 'Odisha', '', '55261 40418'], ['Saraswata Vidyapith', 'School', 'Cuttack', 'ODISHA', '', '55261 40418'], [NAL, 'School', 'Puri', 'Orissa', 'no gst', '55267 11290'],
           [USH, 'Shop', 'Sambalpur', 'Odisha', G_USH_WRONG, '55266 73002'], [DAN, 'Shop', 'Jagdalpur', 'Odisha', G[DAN], '55778 20946'], [HOO, 'Supplier', 'Kolkata', 'W.B.', G[HOO], '55332 61875'], [KAL, 'Supplier', 'Bhubaneswar', 'Odisha', G[KAL], '55674 38120']]
dues = [['Bill date', 'Bill no', 'Party', 'Amount', 'We get / We pay']] + [[dt(d_).strftime('%d-%m-%Y'), r, p, a, 'We get'] for d_, r, p, a in AR] + [['', '', 'Total we get', num(X['bills']), '']] \
    + [[dt(d_).strftime('%d-%m-%Y'), r, p, a, 'We pay'] for d_, r, p, a in AP] + [['', '', 'Total we pay', num(X['creditors']), '']]
stock = [['Item', 'HSN', 'GST', 'Qty', 'Cost', 'Value', 'Selling price before GST']] + [[i, v[0] if i != STA else '', {0: 'Nil', 5: '5%', 18: '18%'}[v[1]], v[4], v[2], v[4] * v[2], v[3]] for i, v in I.items()] + [['Total', '', '', '', '', num(X['stock_excel']), '']]
tb = [['Patrankit Stationers - Trial Balance 1-Apr-26 to 30-Nov-26'], ['Ledger', 'Debit', 'Credit']] + [[a, num(v) if D(v) > 0 else '', num(-v) if D(v) < 0 else ''] for a, v in T.items()] + [['Total', num(X['tally_total']), num(X['tally_total'])]]
sheet('Parties', parties)
sheet('Dues', dues)
sheet('Stock', stock)
sheet('Trial Balance (Tally)', tb, 2)
wb.save(os.path.join(OUT, 'Patrankit - all data 30 Nov.xlsx'))
write_csv(os.path.join(OUT, 'gr-y-all-data.csv'), [['SHEET: Parties']] + parties + [[], ['SHEET: Dues']] + dues + [[], ['SHEET: Stock']] + stock + [[], ['SHEET: Trial Balance (Tally)']] + tb)
open(os.path.join(OUT, 'Mail from Subhashree.txt'), 'w', encoding='utf-8').write(f"""From: Subhashree Mohanty, Patrankit Stationers
Date: Mon, 30 Nov 2026, 9:48 pm
Subject: All data for tomorrow

Dear sir,

As we spoke, from tomorrow we bill in the new software. Everything is in one Excel, 4 sheets. Pradeep took the trial balance from Tally tonight. The other three sheets are mine.

Our GST number is {G[US]}. Shop is at Kharvel Nagar, Bhubaneswar 751001.

Schools buy from us, and some shops. Exercise books have no GST, as you know.

I will send you the work every day on WhatsApp. If something is not clear, please ask me. Pradeep is only here in the evening.

Subhashree
""")

if __name__ == '__main__':
    show(X)
    nums = {k: X[k] for k in ('stock_excel', 'stock', 'bills', 'debtors', 'creditors', 'tally_total', 'capital', 'cogs', 'profit', 'profit_tally', 'week_total', 'week_net', 'week_cost', 'week_gross', 'sar', 'wet', 'end_profit', 'gst_out', 'ps61_left')}
    for k in ('s1', 'p1', 's2', 's3', 'ret'):
        nums[k], nums[k + ' net'] = X[k]['total'], X[k]['net']
    for s in ('open', 'week', 'end'):
        nums[s + ' total'], nums[s + ' stock'] = X[s]['total'], X[s]['stock']
    for s in ('open', 'end'):
        nums.update({f'{s} {a}': abs(b) for a, b in X[s]['tb'].items()})
    nums.update({f'week ar {a}': abs(b) for a, b in {**X['week']['ar'], **X['week']['ap']}.items()})
    nums.update({f'gstin {k}': g for k, g in {**G, 'Ushakothi as typed': G_USH_WRONG}.items()})
    check_notes(('gr-y-coach-notes.md', nums), ('gr-y-client-pack.md', {}))
