"""Build the client files and the expected numbers for IMP-31 Vistarak Packaging.

SAP Business One to ERPNext: account codes, open orders, 200 people with a login, eight years of history, and one man who says no.
All companies, people, GSTINs, codes and figures are fictional practice data. The export layout is our guess at SAP Business One.
Run: python3 imp-31-build.py            (writes files/ and prints the expected numbers)
"""
import os
import random
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'scripts'))
from caselib import *  # noqa: E402,F403
from datetime import timedelta  # noqa: E402

OUT = outdir()
X = {}
rnd = random.Random(31)
DD, GJ, MH, KA, RJ = 'Dadra and Nagar Haveli and Daman and Diu', 'Gujarat', 'Maharashtra', 'Karnataka', 'Rajasthan'
d_ = lambda t: datetime.strptime(t, '%d %b %Y').date()
CU = {'C10014': ('Snigdhika Foods Ltd', GJ, 'Vapi', '396191', 'AACCS4417E', 60), 'C10022': ('Aarogyika Pharma Pack', DD, 'Daman', '396210', 'AAGCA9023P', 45), 'C10031': ('Chaturangika Tiles Ltd', GJ, 'Morbi', '363642', 'AADCC1175R', 60), 'C10047': ('Himgirika Beverages Pvt Ltd', MH, 'Palghar', '401404', 'AAECH6630L', 60), 'C10058': ('Mridulika Textiles', GJ, 'Surat', '394221', 'AAPFM2094T', 45),
      'C10063': ('Udaipurika Marble Exports', RJ, 'Udaipur', '313003', 'AAHFU7782C', 30), 'C10071': ('Tejasvika Lights Pvt Ltd', MH, 'Bhiwandi', '421302', 'AAICT3349J', 60), 'C10085': ('Bengaluruka Snacks Pvt Ltd', KA, 'Bengaluru', '562123', 'AAKCB5518F', 75)}
SU = {'V20003': ('Kagazika Paper Mills Ltd', GJ, 'Vapi', '396195', 'AABCK2206M', 45), 'V20011': ('Reelika Kraft Pvt Ltd', MH, 'Kolhapur', '416234', 'AAFCR8841D', 45), 'V20019': ('Starchika Industries', GJ, 'Himatnagar', '383001', 'AAMFS1093Q', 30), 'V20026': ('Rangbhavika Inks', MH, 'Vasai', '401208', 'AAVFR6627H', 30), 'V20030': ('Daman Ganga Roadlines', DD, 'Daman', '396210', 'AARFD4452K', 15)}
P = {v[0]: party('C', *v[1:5]) for v in CU.values()}
P.update({v[0]: party('S', *v[1:5]) for v in SU.values()})
CN, SN = {k: v[0] for k, v in CU.items()}, {k: v[0] for k, v in SU.items()}
RM = {'RM-0101': ('Kraft Reel 120 GSM', '48043100', 18, 'Kg', 41), 'RM-0102': ('Kraft Reel 150 GSM', '48043100', 18, 'Kg', 43), 'RM-0110': ('Duplex Board 300 GSM', '48109200', 18, 'Kg', 52), 'RM-0201': ('Corn Starch', '11081200', 5, 'Kg', 38), 'RM-0205': ('Flexo Ink', '32151990', 18, 'Kg', 310), 'RM-0210': ('Stitching Wire', '72171010', 18, 'Kg', 96)}
SZ = ['300x200x150', '400x300x250', '450x300x300', '500x400x300', '600x400x400', '350x250x200', '250x180x120', '700x500x450']
FG = {}
for i, (s, ply) in enumerate((s, p) for p in (3, 5, 7) for s in SZ):
    c = [D('9.40'), D('16.20'), D('19.80'), D('27.50'), D('38.60'), D('12.30'), D('7.10'), D('56.00')][i % 8] * {3: 1, 5: D('1.6'), 7: D('2.3')}[ply]
    FG[f'FG-{1001 + i}'] = (f'Box {s} {ply} Ply', '48191010', 5, 'Nos', money(c), money(c * D('1.24')).quantize(D('0.1')))
I = {v[0]: item(v[0], v[1], v[2], v[3], group='Raw Material') for v in RM.values()}
I.update({v[0]: item(v[0], v[1], v[2], v[3], price=v[5], group='Finished Goods') for v in FG.values()})
FRE = 'Freight Outward Bill'
I[FRE] = item(FRE, '996791', 5, 'Nos', False, expense='Freight Outward')
nm = lambda k: (RM.get(k) or FG.get(k))[0]
RAW, F1, F2, TR = 'Paper Store', 'Plant 1 Finished', 'Plant 2 Finished', 'On the Way'
BANK, SHOP = 'Damanika Bank CC', 'Conversion Cost Taken In'
ACC = {BANK: ('Bank Accounts', 'Bank'), 'EEFC Account': ('Bank Accounts', 'Bank'), 'Plant and Machinery': ('Fixed Assets', ''), 'Vehicles and Forklifts': ('Fixed Assets', ''), 'Accumulated Depreciation Old': ('Fixed Assets', ''), 'Deposits': ('Loans and Advances (Assets)', ''), 'Advances to Staff': ('Loans and Advances (Assets)', ''), 'Term Loan': ('Loans (Liabilities)', ''), 'TDS Payable': ('Duties and Taxes', ''), 'Provident Fund Payable': ('Duties and Taxes', ''),
       'Share Capital': ('Equity', 'Equity'), 'Reserves': ('Equity', 'Equity'), SHOP: ('Direct Expenses', ''), 'Wages': ('Direct Expenses', ''), 'Power and Steam': ('Direct Expenses', ''), 'Freight Outward': ('Direct Expenses', ''), 'Scrap Sales': ('Direct Income', ''), 'Salaries': ('Indirect Expenses', ''), 'Interest': ('Indirect Expenses', ''), 'Office Expenses': ('Indirect Expenses', ''), 'SAP Licences and Support': ('Indirect Expenses', '')}
F = Firm('Vistarak Packaging Ltd', 'VPL', DD, 'Daman', '396210', 'Plot 60, Somnath Industrial Estate', I, P, ACC, pan='AACCV7105B', wh=F1, whs=[RAW, F2, TR])
CUT = day('Mon 30 Nov 2026')

# ---------------------------------------------------------------- opening
AR, no = [], 262400
for k, v in CU.items():
    for _ in range(rnd.choice((2, 3, 4))):
        AR.append([CUT - timedelta(rnd.randint(3, 88)), None, v[0], D(rnd.randrange(1180000, 14600000, 100)), v[5], k])
AR.sort(key=lambda r: (r[0], r[2]))
for r in AR:
    no += rnd.randint(2, 31)
    r[1] = str(no)
AP, no = [], 81200
for k, v in SU.items():
    for _ in range(rnd.choice((1, 2, 3))):
        AP.append([CUT - timedelta(rnd.randint(3, 50)), None, v[0], D(rnd.randrange(6400, 214000) * {'V20003': 100, 'V20011': 80, 'V20019': 10, 'V20026': 15, 'V20030': 20}[k]), v[5], k])
AP.sort(key=lambda r: (r[0], r[2]))
for r in AP:
    no += rnd.randint(1, 14)
    r[1] = f'PU-{no}'
F.open_bills('C', [r[:5] for r in AR])
F.open_bills('S', [r[:5] for r in AP])
rows = [(nm('RM-0101'), 673600, 41, {'wh': RAW}), (nm('RM-0102'), 492000, 43, {'wh': RAW}), (nm('RM-0110'), 99200, 52, {'wh': RAW}), (nm('RM-0201'), 54400, 38, {'wh': RAW}), (nm('RM-0205'), 7520, 310, {'wh': RAW}), (nm('RM-0210'), 13200, 96, {'wh': RAW})]
FGQ = {}
for i, (k, v) in enumerate(FG.items()):
    q = rnd.randrange(9000, 98000, 50)
    FGQ[k] = (q, F1 if i % 3 else F2)
    rows.append((v[0], q, v[4], {'wh': FGQ[k][1]}))
ONW = ('FG-1010', 1200)  # delivered on 30 November, bill not made
rows.append((nm(ONW[0]), ONW[1], FG[ONW[0]][4], {'wh': TR}))
X['stock'] = F.open_stock(CUT, rows)
BS = [(BANK, -48420000), ('EEFC Account', 4120000), ('Cash', 864000), ('Plant and Machinery', 418600000), ('Vehicles and Forklifts', 32400000), ('Accumulated Depreciation Old', -146200000), ('Deposits', 11800000), ('Advances to Staff', 2640000), ('Input Tax CGST', 3184000), ('Input Tax SGST', 3184000), ('Input Tax IGST', 7426000), ('Output Tax CGST', -1642000), ('Output Tax SGST', -1642000), ('Output Tax IGST', -9184000), ('TDS Payable', -864000), ('Provident Fund Payable', -2128000), ('Term Loan', -184000000), ('Share Capital', -100000000)]
PL = [('Sales', -846200000), ('Scrap Sales', -18460000), ('Cost of Goods Sold', 582400000), ('Wages', 64200000), ('Power and Steam', 41800000), ('Freight Outward', 32640000), ('Salaries', 51800000), ('Interest', 14120000), ('Office Expenses', 20134000), ('SAP Licences and Support', 946000)]
X['profit'] = -sum(D(v) for _, v in PL)
X['reserves'] = -F.open_rest(CUT, BS + PL, plug='Reserves')
X['open'] = F.snap(CUT, 'open')

# open sales orders: (SAP number, date, customer, item, ordered, delivered, price, due)
p_ = lambda k: FG[k][5]
SO = [('SO-54102', '9 Nov 2026', 'C10014', 'FG-1002', 12000, 7400), ('SO-54102', '9 Nov 2026', 'C10014', 'FG-1004', 6000, 6000), ('SO-54119', '13 Nov 2026', 'C10022', 'FG-1007', 40000, 0), ('SO-54127', '17 Nov 2026', 'C10031', 'FG-1021', 3500, 1500), ('SO-54131', '19 Nov 2026', 'C10047', 'FG-1010', 9000, 5200), ('SO-54140', '24 Nov 2026', 'C10071', 'FG-1006', 8000, 0), ('SO-54141', '24 Nov 2026', 'C10085', 'FG-1015', 15000, 0), ('SO-53377', '14 Mar 2025', 'C10058', 'FG-1001', 5000, 4950)]
PO = [('PO-31880', '18 Nov 2026', 'V20003', 'RM-0101', 60000, 25000, 41), ('PO-31894', '26 Nov 2026', 'V20026', 'RM-0205', 500, 0, 310)]
X['so_open'] = [(a, b, c, i, q - g, p_(i), D(q - g) * p_(i)) for a, b, c, i, q, g in SO if q > g and a != 'SO-53377']
X['so_value'] = sum(r[6] for r in X['so_open'])
F.custom('orders', CUT, rows=X['so_open'], pos=[(a, b, c, i, q - g, r) for a, b, c, i, q, g, r in PO])

# ---------------------------------------------------------------- week 1
TUE, WED, THU, FRI, SAT = [day(x) for x in ('Tue 1 Dec 2026', 'Wed 2 Dec 2026', 'Thu 3 Dec 2026', 'Fri 4 Dec 2026', 'Sat 5 Dec 2026')]
sl = lambda k, q, wh=None: (nm(k), q, p_(k), {'wh': wh or FGQ[k][1]})
X['s0'] = F.sell(TUE, 'S0 Himgirika', CN['C10047'], [sl('FG-1010', 1200, TR)])
X['s1'] = F.sell(TUE, 'S1 Snigdhika', CN['C10014'], [sl('FG-1002', 4000)])
X['p1'] = F.buy(WED, 'KPM/6621', SN['V20003'], [(nm('RM-0101'), 35000, 41, {'wh': RAW})])
X['m1'] = F.make(WED, 'Boxes 1', nm('FG-1007'), 38000, [(nm('RM-0101'), 5200), (nm('RM-0201'), 140), (nm('RM-0205'), 22), (nm('RM-0210'), 30)], wh=FGQ['FG-1007'][1], src=RAW, extra=[(SHOP, 38600)])
r0 = [r for r in AR if r[2] == CN['C10014']][0]
X['rc'] = r0
F.receive(THU, CN['C10014'], r0[3], BANK, [(r0[1], r0[3])])
X['s2'] = F.sell(THU, 'S2 Aarogyika', CN['C10022'], [sl('FG-1007', 40000)])
X['f1'] = F.buy(FRI, 'DGR/1190', SN['V20030'], [(FRE, 1, 48000)])
a0 = [r for r in AP if r[2] == SN['V20003']][0]
X['pd'] = a0
F.pay(FRI, SN['V20003'], a0[3], BANK, [(a0[1], a0[3])])
X['s3'] = F.sell(SAT, 'S3 Tejasvika', CN['C10071'], [sl('FG-1006', 2500)])
X['week'] = F.snap(SAT, 'week')

# ---------------------------------------------------------------- hypercare
X['r1'] = F.sell(day('Tue 8 Dec 2026'), 'R1 Aarogyika', CN['C10022'], [(nm('FG-1007'), 1000, p_('FG-1007'), {'wh': FGQ['FG-1007'][1]})], ret='S2 Aarogyika')
X['s4'] = F.sell(day('Wed 9 Dec 2026'), 'S4 Chaturangika', CN['C10031'], [sl('FG-1021', min(2000, FGQ['FG-1021'][0]))])
F.journal(day('Thu 10 Dec 2026'), 'PF', [('Provident Fund Payable', 2128000), (BANK, -2128000)])
X['end'] = F.snap(day('Fri 11 Dec 2026'), 'end')

# ================================================================ client files
LIM = {'C10014': 60000000, 'C10022': 30000000, 'C10031': 25000000, 'C10047': 40000000, 'C10058': 15000000, 'C10063': 10000000, 'C10071': 30000000, 'C10085': 35000000}
ymd = lambda d: f'{d:%Y%m%d}'
its = [['#ItemCode', 'ItemName', 'ItmsGrpNam', 'InvntryUom', 'U_HSN', 'U_GST', 'U_GSM', 'U_Ply', 'frozenFor', 'AvgPrice', 'Price']]
for k, v in RM.items():
    its.append([k, v[0], 'RAW', v[3], v[1], v[2], v[0].split()[2] if 'GSM' in v[0] else '', '', 'N', v[4], ''])
for k, v in FG.items():
    its.append([k, v[0], 'FG', 'Nos' if k != 'FG-1012' else 'NOS.', v[1], v[2], '', v[0].split()[-2], 'Y' if k == 'FG-1019' else 'N', v[4], v[5]])
for i in range(9):
    its.append([f'FG-0{rnd.randint(100, 899)}X', f'BOX OLD {rnd.choice(SZ)}', 'FG', 'Nos', '48191010', 12, '', '', 'Y', 0, 0])
bp = [['#CardCode', 'CardName', 'CardType', 'City', 'State', 'ZipCode', 'U_GSTIN', 'CreditDays', 'CreditLine', 'validFor']]
for k, v in {**CU, **SU}.items():
    bp.append([k, v[0], 'C' if k[0] == 'C' else 'S', v[2], v[1], v[3], P[v[0]]['gstin'], v[5], LIM.get(k, ''), 'Y'])
bp += [['C10092', 'Snigdhika Foods Limited', 'C', 'Vapi', GJ, '396191', P[CN['C10014']]['gstin'], 60, 0, 'Y'], ['C10003', 'CASH SALES DAMAN', 'C', 'Daman', DD, '', '', 0, 0, 'N']]
oi = [['#DocType', 'DocNum', 'DocDate', 'DocDueDate', 'CardCode', 'CardName', 'DocTotal', 'PaidToDate', 'Balance']]
DUP = [r for r in AR if r[5] == 'C10014'][1][1]
X['dup'] = DUP
X['over'] = [k for k in CU if X['open']['ar'][CU[k][0]] > LIM[k]]
for r in AR:
    pd = D(rnd.choice((0, 0, 0, 500000)))
    oi.append(['AR Invoice', r[1], ymd(r[0]), ymd(r[0] + timedelta(r[4])), 'C10092' if r[1] == DUP else r[5], r[2], r[3] + pd, pd, r[3]])
for r in AP:
    oi.append(['AP Invoice', r[1], ymd(r[0]), ymd(r[0] + timedelta(r[4])), r[5], r[2], -r[3], 0, -r[3]])
WHC = {RAW: '01', F1: '11', F2: '21', TR: '99'}
rev = {nm(k): k for k in {**RM, **FG}}
ow = [['#ItemCode', 'ItemName', 'WhsCode', 'OnHand', 'AvgPrice', 'StockValue']] + [[rev[i], i, WHC[o['wh']], q, r, money(D(q) * D(r))] for i, q, r, o in rows] + [['#', 'Total', '', '', '', X['stock']]]
SAPAC = {'Debtors': '113100 Trade Receivables', 'Creditors': '211100 Trade Payables', 'Stock In Hand': '', BANK: '112110 Damanika Bank CC 0021', 'EEFC Account': '112120 EEFC USD', 'Cash': '112010 Cash Daman', 'Plant and Machinery': '121010 Plant and Machinery', 'Vehicles and Forklifts': '121040 Vehicles', 'Accumulated Depreciation Old': '122010 Accum. Depreciation', 'Deposits': '114010 Security Deposits', 'Advances to Staff': '114050 Staff Advances', 'Input Tax CGST': '115011 CGST Input', 'Input Tax SGST': '115012 SGST Input', 'Input Tax IGST': '115013 IGST Input',
         'Output Tax CGST': '213011 CGST Output', 'Output Tax SGST': '213012 SGST Output', 'Output Tax IGST': '213013 IGST Output', 'TDS Payable': '213050 TDS Payable', 'Provident Fund Payable': '213060 PF Payable', 'Term Loan': '221010 Term Loan', 'Share Capital': '311010 Share Capital', 'Reserves': '312010 Retained Earnings', 'Scrap Sales': '413010 Scrap Sales', 'Wages': '521010 Factory Wages', 'Power and Steam': '521040 Power and Steam', 'Freight Outward': '531010 Outward Freight', 'Salaries': '611010 Salaries', 'Interest': '641010 Interest', 'Office Expenses': '621010 Office Expenses', 'SAP Licences and Support': '621090 SAP Licence and Support'}
rms = sum(money(D(q) * D(r)) for i, q, r, o in rows if o['wh'] == RAW)
sap = [('116010 Inventory Raw Material', rms), ('116030 Inventory Finished Goods', X['stock'] - rms)]
for a, v in X['open']['tb'].items():
    if a == 'Sales':
        sap += [('411010 Sales Boxes Local', D(-312400000)), ('411020 Sales Boxes Interstate', v + 312400000)]
    elif a == 'Cost of Goods Sold':
        sap += [('511010 COGS Raw Material', D(418600000)), ('511020 COGS Conversion', v - 418600000 - 2146000), ('511090 Price Difference', D(2146000))]
    elif SAPAC[a]:
        sap.append((SAPAC[a], v))
sap.append(('999010 Suspense 2019', D(0)))
sap.sort()
assert not sum(v for _, v in sap)
X['sap_total'] = sum(v for _, v in sap if v > 0)
X['sap_lines'] = len(sap)
tb_ = [['#AcctCode', 'AcctName', 'Debit', 'Credit']] + [[a.split(' ', 1)[0], a.split(' ', 1)[1], v if v > 0 else '', -v if v < 0 else ''] for a, v in sap] + [['#', 'Total', X['sap_total'], X['sap_total']]]
so = [['#DocNum', 'DocDate', 'CardCode', 'ItemCode', 'Quantity', 'DelivrdQty', 'OpenQty', 'Price', 'Type']] + [[a, ymd(d_(b)), c, i, q, g, q - g, p_(i), 'Sales order'] for a, b, c, i, q, g in SO] + [[a, ymd(d_(b)), c, i, q, g, q - g, r, 'Purchase order'] for a, b, c, i, q, g, r in PO]
# people with a login
FN = 'Aarav Bhavna Chirag Darshana Eknath Falguni Girish Hetal Ishwar Jyotsna Kalpesh Lata Manish Nisha Omkar Pallavi Ramesh Sarika Tushar Urmila Vipul Yamini Zubin Asha Bharat Charu Dinesh Ela Gopal Hina'.split()
LN = 'Tandel Halpati Bhandari Macchi Kamli Dhodi Varli Mangela Solanki Rana Panchal Naik Dodia Barot Chauhan Rohit Ahir Gamit Kokani Pawar'.split()
DEP = [('Sales Office', 24, 'Sales'), ('Stores', 31, 'Store'), ('Production Plant 1', 44, 'Production'), ('Production Plant 2', 38, 'Production'), ('Dispatch', 22, 'Store'), ('Purchase', 9, 'Purchase'), ('Accounts', 14, 'Accounts'), ('Quality', 11, 'Quality'), ('Management', 7, 'Management')]
people, seen = [], set()
for dep, n, prof in DEP:
    for _ in range(n):
        while True:
            a = f'{rnd.choice(FN)} {rnd.choice(LN)}'
            if a not in seen:
                seen.add(a)
                break
        people.append((a, dep, prof))
X['people'] = len(people)
us = [['#USER_CODE', 'U_NAME', 'Department', 'E_Mail', 'Locked', 'LastLogin', 'SuperUser']]
sup = {i for i in rnd.sample(range(len(people)), 26)}
gone = set(rnd.sample([i for i in range(len(people)) if people[i][2] != 'Management'], 17))
for a, dep in (('Rustom Daruwala', 'Management'), ('Sandip Halpati', 'Management'), ('Alpa Tandel', 'Management'), ('Prakash Rana', 'Management'), ('Neeta Kapadia', 'Accounts')):  # the people of the case are users too
    if a not in seen:
        k = next(i for i, p in enumerate(people) if p[1] == dep and i not in gone and p[0] not in ('Rustom Daruwala', 'Sandip Halpati', 'Alpa Tandel', 'Prakash Rana'))
        people[k] = (a, dep, people[k][2])
for i, (a, dep, prof) in enumerate(people):
    last = CUT - timedelta(rnd.randint(200, 900) if i in gone else rnd.randint(0, 25))
    us.append([a.split()[0][:4].upper() + f'{i + 1:03d}', a, dep, a.lower().replace(' ', '.') + '@vistarak.example', 'N', ymd(last), 'Y' if i in sup else 'N'])
SHARED = ['STORE1', 'STORE2', 'DISP', 'PROD1', 'PROD2', 'manager', 'B1i', 'CONSULT']
for s in SHARED:
    us.append([s, s, '', '', 'N', ymd(CUT - timedelta(rnd.randint(0, 9))), 'Y' if s in ('manager', 'B1i', 'CONSULT') else 'N'])
X.update(sap_users=len(us) - 1, gone=len(gone), supers=sum(1 for r in us[1:] if r[6] == 'Y'), shared=len(SHARED), real=len(people) - len(gone))
ua = [['#No', 'Script', 'Tester', 'Result', 'His words'],
      [1, 'Quotation to order', 'Sales', 'Passed', ''], [2, 'Order with credit limit crossed', 'Sales', 'Failed', 'Site lets me save the order. SAP stops me'], [3, 'Delivery from Plant 2', 'Dispatch', 'Passed', ''], [4, 'Bill with IGST', 'Accounts', 'Passed', ''], [5, 'Return with credit note', 'Accounts', 'Passed', ''], [6, 'Purchase order with approval above 5 lakh', 'Purchase', 'Failed', 'Nobody was asked. Went through'],
      [7, 'Goods receipt, short by 200 kg', 'Stores', 'Passed', ''], [8, 'Production entry for boxes', 'Production', 'Passed', ''], [9, 'Stock report by GSM', 'Stores', 'Failed', 'My report has GSM in column 4. Here it is in column 7'], [10, 'Month end sales analysis', 'Prakash', 'Failed', 'Not like my report. Colours missing'], [11, 'Payment against three bills', 'Accounts', 'Passed', ''], [12, 'Item search by code', 'Prakash', 'Failed', 'Needs one click more than SAP'],
      [13, 'Bill print with buyer order number', 'Dispatch', 'Passed', ''], [14, 'Aged receivables', 'Accounts', 'Passed', ''], [15, 'Drill down from trial balance to bill', 'Prakash', 'Not done', 'I had no time'], [16, 'Two people edit one order', 'Prakash', 'Failed', 'The second one gets an error message. Unacceptable']]
sheet(os.path.join(OUT, 'SAP B1 export 30 November.xlsx'), {'OITM items': its, 'OCRD partners': bp, 'Open documents': oi, 'OITW stock': ow, 'Trial balance': tb_, 'Open orders': so, 'OUSR users': us})
sheet(os.path.join(OUT, 'User tests 23 November.xlsx'), {'Tests': ua})
for nm_, r in (('sap-items', its), ('sap-partners', bp), ('sap-open-documents', oi), ('sap-stock', ow), ('sap-trial-balance', tb_), ('sap-open-orders', so), ('sap-users', us), ('user-tests', ua)):
    write_csv(os.path.join(OUT, f'imp-31-{nm_}.csv'), plain(r))
PEOPLE = [p for i, p in enumerate(people) if i not in gone]

if __name__ == '__main__':
    print({k: str(v) if isinstance(v, Decimal) else v for k, v in X.items() if k not in ('open', 'week', 'end') and not (isinstance(v, dict) and 'avg' in v)})
    print({k: str(X[k]['total']) for k in ('s0', 's1', 's2', 's3', 's4', 'r1', 'p1', 'f1')}, len(AR), len(AP))
    n = {k: X[k] for k in ('stock', 'profit', 'reserves', 'sap_total', 'so_value')}
    n.update({f'{k} total': X[k]['total'] for k in ('s0', 's1', 's2', 's3', 's4', 'p1', 'f1', 'r1')})
    for s in ('open', 'week', 'end'):
        n.update(nums(s, X[s]))
    check_notes(('imp-31-vistarak-coach-notes.md', n), ('imp-31-vistarak-client-pack.md', {}))
