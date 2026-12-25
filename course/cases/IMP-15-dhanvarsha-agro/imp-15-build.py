"""Build the client files and the expected numbers for IMP-15 Dhanvarsha Agro Inputs.

A full move from Tally: dealers, bills, batches with expiry, wrong GSTINs, e-invoice and e-way bill.
The sheets follow the columns of Tally Prime's own Excel exports. All companies, people, GSTINs and figures are fictional practice data.
Run: python3 imp-15-build.py            (writes files/ and prints the expected numbers)
"""
import os
import random
from datetime import timedelta
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'scripts'))
from caselib import *  # noqa: E402,F403

OUT = outdir()
X = {}
random.seed(15)
d_ = lambda t: datetime.strptime(t, '%d %b %Y').date()
GJ, MP, MH = 'Gujarat', 'Madhya Pradesh', 'Maharashtra'
# ---------------------------------------------------------------- dealers: name, state, city, pin, PAN
DL = [('Khedutmitra Agro', GJ, 'Gondal', '360311', 'AAPFK3816D'), ('Jasdanika Seeds and Pesticides', GJ, 'Jasdan', '360050', 'ABHPV2291Q'), ('Vadvanshi Krushi Kendra', GJ, 'Morbi', '363641', 'AKGPV5503N'), ('Girnarika Agro Centre', GJ, 'Junagadh', '362001', 'AAQFG7120B'),
      ('Halarika Fertilisers', GJ, 'Jamnagar', '361001', 'AAHFH4482M'), ('Bhadarika Khedut Bhandar', GJ, 'Jetpur', '360370', 'BDQPB9034K'), ('Machhundrika Agro', GJ, 'Una', '362560', 'CBTPM1175R'), ('Shetrunjika Krushi Seva', GJ, 'Palitana', '364270', 'AFLPS6628E'),
      ('Ojatika Beej Bhandar', GJ, 'Keshod', '362220', 'DJKPO3347C'), ('Malwika Agro Traders', MP, 'Ratlam', '457001', 'AAMFM8816J'), ('Khandeshika Krushi Kendra', MH, 'Dhule', '424001', 'BNAPK2059T'), ('Raidhara Agro Agency', GJ, 'Upleta', '360490', 'AXCPR7741F'),
      ('Venudhara Khedut Seva', GJ, 'Dhoraji', '360410', 'AGRPV4410H'), ('Sondarika Pesticides', GJ, 'Wankaner', '363621', 'BWEPS8825L'), ('Matsyavedh Krushi Mall', GJ, 'Dwarka', '361335', 'AATFM5593P'), ('Limdiya Vad Agro', GJ, 'Chotila', '363520', 'CCEPL0962A')]
KHE, JAS, VAD, GIR, HAL, BHA, MAC, SHE, OJA, MAL, KHA, RAI, VEN, SON, MAT, LIM = [x[0] for x in DL]
FARM = 'Farmers, counter'
SUPP = [('Beejankur Seeds Ltd', GJ, 'Ahmedabad', '380015', 'AABCB6614Q'), ('Kshetrapala Crop Science Ltd', GJ, 'Ankleshwar', '393002', 'AACCK2937R'), ('Urvarakshi Fertilisers Ltd', GJ, 'Bharuch', '392001', 'AAACU8150D'), ('Phasalika Bio Labs Pvt Ltd', MH, 'Pune', '411045', 'AAGCP7702F'),
        ('Fuvarika Sprayers', 'Punjab', 'Ludhiana', '141003', 'ACGFS3389N')]
BEE, KSH, URV, PHA, FUV = [x[0] for x in SUPP]
TRANS = 'Gondalika Roadlines'
P = {n: party('C', s, c, p, pan, group='Dealer') for n, s, c, p, pan in DL}
P[FARM] = party('C', GJ, 'Rajkot', '360004', group='Farmer', typ='Individual')
P.update({n: party('S', s, c, p, pan) for n, s, c, p, pan in SUPP})
P[TRANS] = party('S', GJ, 'Rajkot', '360003')
P[MAT]['cat'] = 'Registered Composition'
SEED, FERT, CROP, TOOL = 'Seeds', 'Fertilisers', 'Crop Protection', 'Sprayers'
# item: (group, HSN, GST, Tally unit, cost, dealer price, farmer price with GST, reorder)
IT = {
    'Cotton Seed Kapasvarsha 475 g': (SEED, '12072100', 0, 'Pkt', 640, 735, 790), 'Groundnut Seed Mungvarsha 30 kg': (SEED, '120230', 0, 'Bag', 3150, 3480, 3700), 'Wheat Seed Lokvarsha 40 kg': (SEED, '10019100', 0, 'Bag', 1480, 1640, 1750), 'Sesame Seed Talvarsha 2 kg': (SEED, '12074010', 0, 'Pkt', 520, 610, 660),
    'DAP 18-46-0 50 kg': (FERT, '31053000', 5, 'Bag', 1180, 1240, 1350), 'NPK 12-32-16 50 kg': (FERT, '31052000', 5, 'Bag', 1260, 1330, 1450), 'Organic Manure Dhanya 40 kg': (FERT, '31010099', 5, 'Bag', 360, 440, 500),
    'Imidavarsha 17.8 SL 250 ml': (CROP, '38089199', 18, 'Btl', 165, 210, 280), 'Chlorovarsha 18.5 SC 60 ml': (CROP, '38089199', 18, 'Btl', 540, 655, 850), 'Mancovarsha 75 WP 500 g': (CROP, '38089290', 18, 'Pkt', 228, 285, 370), 'Glyvarsha 41 SL 1 L': (CROP, '38089390', 18, 'Btl', 310, 385, 500),
    'Neemvarsha 1500 ppm 1 L': (CROP, '38089199', 5, 'Btl', 240, 300, 360), 'Knapsack Sprayer 16 L': (TOOL, '84244100', 5, 'Nos', 1650, 1980, 2300),
}
COT, GNT, WHE, SES, DAP, NPK, MAN, IMI, CHL, MNC, GLY, NEE, SPR = list(IT)
U = {'Pkt': 'Packet', 'Bag': 'Bag', 'Btl': 'Bottle', 'Nos': 'Nos'}
# batch: (item, made, expiry, godown qty, shop qty)
BT = {'KV26-118': (COT, '10 Mar 2026', '9 Dec 2026', 260, 12), 'KV26-204': (COT, '2 Jun 2026', '1 Mar 2027', 540, 0), 'MV26-07': (GNT, '15 Sep 2026', '14 Jun 2027', 118, 6), 'LV26-31': (WHE, '1 Oct 2026', '30 Jun 2027', 640, 20), 'TV25-90': (SES, '12 Jan 2026', '11 Oct 2026', 84, 0), 'TV26-15': (SES, '20 Aug 2026', '19 May 2027', 150, 10),
      'DP6-4411': (DAP, '5 Aug 2026', '4 Aug 2029', 820, 40), 'DP6-5120': (DAP, '9 Nov 2026', '8 Nov 2029', 600, 0), 'NK6-2087': (NPK, '22 Sep 2026', '21 Sep 2029', 710, 35), 'OM6-018': (MAN, '3 Oct 2026', '2 Oct 2027', 300, 25),
      'IM5-660': (IMI, '14 Dec 2024', '13 Dec 2026', 144, 0), 'IM6-105': (IMI, '7 Jul 2026', '6 Jul 2028', 480, 36), 'CH6-044': (CHL, '19 Jun 2026', '18 Jun 2028', 260, 20), 'MC6-310': (MNC, '2 May 2026', '1 May 2028', 420, 24), 'MC4-077': (MNC, '6 Nov 2024', '5 Nov 2026', 60, -4),
      'GL6-221': (GLY, '11 Aug 2026', '10 Aug 2028', 330, 18), 'NV6-009': (NEE, '1 Sep 2026', '31 Aug 2027', 190, 15)}
SPRQ = (42, 5)
GOD, SHOP, BAD = 'Godown', 'Shop', 'Expired and Returns'
I = {k: item(k, v[1], v[2], U[v[3]], price=v[5], group=v[0], batch=v[0] != TOOL, batches={b: (d_(x[2]), d_(x[1])) for b, x in BT.items() if x[0] == k}, kw={'is_nil_exempt': 1} if v[0] == SEED else {}) for k, v in IT.items()}
I['Freight'] = item('Freight', '996511', 0, 'Nos', False, expense='Freight Inward')
BANK = 'Saurashtrika Bank CA'
ACC = {BANK: ('Bank Accounts', 'Bank'), 'Rackings and Computers': ('Fixed Assets', ''), 'Delivery Tempo': ('Fixed Assets', ''), 'Licence Deposits': ('Loans and Advances (Assets)', ''), 'Capital: Bhavin Vekariya': ('Equity', 'Equity'), 'Capital: Kiritbhai Vekariya': ('Equity', 'Equity'),
       'Working Capital Loan': ('Loans (Liabilities)', ''), 'Dealer Deposits': ('Current Liabilities', ''), 'Salaries': ('Indirect Expenses', ''), 'Godown Rent': ('Indirect Expenses', ''), 'Freight Inward': ('Indirect Expenses', ''), 'Tempo Diesel': ('Indirect Expenses', ''), 'Dealer Discount': ('Indirect Expenses', ''),
       'Expired Stock': ('Indirect Expenses', ''), 'Bank Charges': ('Indirect Expenses', ''), 'Interest Paid': ('Indirect Expenses', '')}
F = Firm('Dhanvarsha Agro Inputs', 'DAI', GJ, 'Rajkot', '360004', 'Plot 12, Gondal Road', I, P, ACC, pan='AAQFD4417K', wh=GOD, whs=[SHOP, BAD])
CUT = day('Mon 30 Nov 2026')

# ---------------------------------------------------------------- open bills
AR, no = [], 1180
for n, k, base in ((KHE, 4, 41000), (JAS, 3, 23500), (VAD, 3, 52800), (GIR, 4, 66200), (HAL, 3, 38400), (BHA, 2, 17300), (MAC, 2, 29900), (SHE, 3, 12600), (OJA, 2, 21850), (MAL, 2, 88400), (KHA, 2, 74600), (RAI, 3, 15400), (VEN, 2, 33250), (SON, 2, 27800), (LIM, 1, 9450)):
    for i in range(k):
        AR.append([date(2026, 11, 28) - timedelta(int(random.randrange(3, 32) + 33 * i)), n, D(base + random.randrange(-60, 90) * 50)])
AR.sort()
AR = [(d, f'DA/{no + 7 * i}/26-27', n, a, 45) for i, (d, n, a) in enumerate(AR)]
OLD = (d_('14 Feb 2026'), 'DA/2207/25-26', HAL, D(61200), 45)
AR = [OLD] + AR
AP = [(d_('6 Nov 2026'), 'BSL/3391', BEE, D(486000), 60), (d_('21 Oct 2026'), 'KCS/88120', KSH, D(352820), 45), (d_('12 Nov 2026'), 'KCS/88417', KSH, D(214760), 45), (d_('10 Nov 2026'), 'UFL/G/5502', URV, D(743400), 15), (d_('30 Sep 2026'), 'PBL/1406', PHA, D(100800), 30), (d_('18 Aug 2026'), 'FS/772', FUV, D(83160), 60)]
ONACC, ADV = D(25000), D(40000)  # Girnarika paid without saying for what. Advance to Beejankur
F.open_bills('C', AR)
F.open_bills('S', AP)
X['ar_bills'], X['ap_bills'] = sum(r[3] for r in AR), sum(r[3] for r in AP)
st = [(v[0], v[3] + min(v[4], 0), IT[v[0]][4], {'wh': GOD, 'batch': b}) for b, v in BT.items() if v[3]] + [(SPR, SPRQ[0], IT[SPR][4], {'wh': GOD})]
st += [(v[0], v[4], IT[v[0]][4], {'wh': SHOP, 'batch': b}) for b, v in BT.items() if v[4] > 0] + [(SPR, SPRQ[1], IT[SPR][4], {'wh': SHOP})]
X['stock'] = F.open_stock(CUT, st)
X['expired'] = {b: (v[0], v[3] + min(v[4], 0), (v[3] + min(v[4], 0)) * IT[v[0]][4]) for b, v in BT.items() if d_(v[2]) <= CUT}
X['exp_val'] = D(sum(v[2] for v in X['expired'].values()))
BS = [(BANK, 918460), ('Cash', 64380), ('Rackings and Computers', 412000), ('Delivery Tempo', 586000), ('Licence Deposits', 75000), ('Input Tax CGST', 96420), ('Input Tax SGST', 96420), ('Input Tax IGST', 41280), ('Output Tax CGST', -118350), ('Output Tax SGST', -118350), ('Output Tax IGST', -36900),
      ('Working Capital Loan', -1500000), ('Dealer Deposits', -160000), ('Capital: Kiritbhai Vekariya', -1800000)]
OPS, PUR, SAL = 3864000, 39275000, 44186500
EXP = [('Salaries', 1184000), ('Godown Rent', 440000), ('Freight Inward', 318600), ('Tempo Diesel', 146200), ('Dealer Discount', 212400), ('Interest Paid', 97500), ('Bank Charges', 8740)]
X['cogs'] = OPS + PUR - X['stock']
PL = [('Sales', -SAL), ('Cost of Goods Sold', X['cogs'])] + EXP
X['profit'] = -sum(D(v) for _, v in PL)
X['capital'] = -F.open_rest(CUT, BS + [('Debtors', -ONACC, GIR), ('Creditors', ADV, BEE)] + PL, plug='Capital: Bhavin Vekariya')
X['open'] = F.snap(CUT, 'open')
X['ar_net'], X['ap_net'] = X['ar_bills'] - ONACC, X['ap_bills'] - ADV

# ---------------------------------------------------------------- week 1
TUE, WED, THU, FRI, SAT = [day(x) for x in ('Tue 1 Dec 2026', 'Wed 2 Dec 2026', 'Thu 3 Dec 2026', 'Fri 4 Dec 2026', 'Sat 5 Dec 2026')]
pr = lambda k: D(IT[k][5])
L = lambda k, q, b, wh=GOD, p=None: (k, q, pr(k) if p is None else p, {'wh': wh, 'batch': b} if b else {'wh': wh})
for b, v in X['expired'].items():
    F.move(TUE, [(v[0], v[1], b)], GOD, BAD)
X['s1'] = F.sell(TUE, 'S1 Khedutmitra', KHE, [L(DAP, 120, 'DP6-4411'), L(IMI, 48, 'IM6-105'), L(MNC, 60, 'MC6-310')])
X['s2'] = F.sell(TUE, 'S2 Malwika', MAL, [L(CHL, 100, 'CH6-044'), L(GLY, 120, 'GL6-221')])
X['s3'] = F.sell(WED, 'S3 Ojatika seeds', OJA, [L(WHE, 200, 'LV26-31')])
X['s4'] = F.sell(WED, 'S4 counter', FARM, [(NPK, 4, D(IT[NPK][6]), {'wh': SHOP, 'batch': 'NK6-2087'}), (IMI, 6, D(IT[IMI][6]), {'wh': SHOP, 'batch': 'IM6-105'}), (SES, 3, D(IT[SES][6]), {'wh': SHOP, 'batch': 'TV26-15'})], incl=True, pay='Cash')
oldest = [r for r in AR if r[2] == GIR][:2]
X['gir'] = oldest
F.receive(WED, GIR, sum(r[3] for r in oldest) - ONACC, BANK, [(oldest[0][1], oldest[0][3]), (oldest[1][1], oldest[1][3] - ONACC)])
X['p1'] = F.buy(THU, 'KCS/88602', KSH, [(IMI, 400, 168, {'batch': 'IM6-212'}), (CHL, 120, 545, {'batch': 'CH6-097'})])
I[IMI]['batches']['IM6-212'] = (d_('19 Oct 2028'), d_('20 Oct 2026'))
I[CHL]['batches']['CH6-097'] = (d_('4 Nov 2028'), d_('5 Nov 2026'))
X['fr'] = F.buy(THU, 'GR/1190', TRANS, [('Freight', 1, 6400)])
X['s5'] = F.sell(THU, 'S5 Vadvanshi', VAD, [L(NPK, 150, 'NK6-2087'), L(SPR, 10, None), L(NEE, 40, 'NV6-009')])
vb = [r for r in AR if r[2] == VAD][0]
X['vad_bill'] = vb
F.receive(THU, VAD, vb[3], BANK, [(vb[1], vb[3])])
X['s6'] = F.sell(FRI, 'S6 Halarika', HAL, [L(DAP, 60, 'DP6-4411'), L(GLY, 24, 'GL6-221')])
X['r1'] = F.sell(FRI, 'R1 Khedutmitra', KHE, [L(MNC, 12, 'MC6-310')], ret='S1 Khedutmitra')
F.journal(FRI, 'Vadvanshi cheque came back', [('Debtors', vb[3], VAD), (BANK, -vb[3])])
F.journal(FRI, 'Bank charge, cheque', [('Bank Charges', 354), (BANK, -354)])
F.pay(SAT, URV, 743400, BANK, [('UFL/G/5502', 743400)])
F.journal(SAT, 'November salaries', [('Salaries', 148000), (BANK, -148000)])
X['week'] = F.snap(SAT, 'week')

# ---------------------------------------------------------------- hypercare
X['s7'] = F.sell(day('Mon 7 Dec 2026'), 'S7 Khandeshika', KHA, [L(SES, 120, 'TV26-15')])
X['r2'] = F.sell(day('Wed 9 Dec 2026'), 'R2 Khandeshika', KHA, [L(SES, 20, 'TV26-15')], ret='S7 Khandeshika')
F.move(day('Thu 10 Dec 2026'), [(COT, F.qty(COT, GOD, 'KV26-118'), 'KV26-118')], GOD, BAD)
F.move(day('Thu 10 Dec 2026'), [(COT, F.qty(COT, SHOP, 'KV26-118'), 'KV26-118')], SHOP, BAD)
SES_B, MNC_B = 'TV25-90', 'MC4-077'
X['loss'] = F.issue(day('Thu 10 Dec 2026'), [(SES, X['expired'][SES_B][1], SES_B)], 'Expired Stock', BAD)
F.receive(day('Fri 11 Dec 2026'), MAL, X['s2']['total'], BANK, [('S2 Malwika', X['s2']['total'])])
X['end'] = F.snap(day('Fri 11 Dec 2026'), 'end')
X['gst_dec'] = {a: -(X['end']['tb'][a] - X['open']['tb'][a]) for a in ('Output Tax CGST', 'Output Tax SGST', 'Output Tax IGST')}
X['taxable_b2b'] = {k: X[k]['net'] for k in ('s1', 's2', 's5', 's6')}

# ================================================================ client files
G = {n: P[n]['gstin'] for n in P if P[n].get('gstin')}
T = dict(G)
T[HAL] = G[HAL][:5] + G[HAL][6] + G[HAL][5] + G[HAL][7:]          # two letters changed places: check digit fails
T[MAC] = G[MAC][:14]                                             # 14 characters
T[SON] = '27' + G[SON][2:]                                       # Maharashtra's code for a dealer in Wankaner
T[LIM] = ''                                                      # not given: he sells below the limit
assert not re.match(r'^\d{2}[A-Z]{5}\d{4}[A-Z][A-Z\d]Z[A-Z\d]$', T[HAL]) or gstin(T[HAL][:2], T[HAL][2:12]) != T[HAL]
P[LIM]['gstin'], P[LIM]['pan'] = None, None
DUP = 'KHEDUT MITRA AGRO.'
led = [['#Dhanvarsha Agro Inputs'], ['List of Ledgers'], ['1-Apr-2026 to 30-Nov-2026'], [], ['#Name', 'Under', 'Address', 'State', 'Pincode', 'Registration Type', 'GSTIN/UIN', 'PAN', 'Credit Period', 'Closing Balance', 'Dr/Cr']]
bal = dict(X['open']['ar'])
dupbill = [r for r in AR if r[2] == KHE][0]
rows = []
for n, s, c, p, pan in DL:
    b, reg = bal.get(n, D(0)), 'Composition' if n == MAT else 'Regular'
    if n == LIM:
        reg, pan = 'Unregistered/Consumer', ''
    if n == KHE:
        b -= dupbill[3]
    rows.append([n, 'Sundry Debtors', c, s, p, reg, T[n], pan, '45 Days', b, 'Dr' if b else ''])
rows.insert(9, [DUP, 'Sundry Debtors', 'Gondal', GJ, '360311', 'Regular', T[KHE], '', '', dupbill[3], 'Dr'])
rows.append([FARM, 'Sundry Debtors', 'Rajkot', GJ, '360004', 'Unregistered/Consumer', '', '', '', 0, ''])
for n, s, c, p, pan in SUPP:
    b = -X['open']['ap'].get(n, D(0))
    under = 'Sundry Debtors' if n == FUV else 'Sundry Creditors'
    rows.append([n, under, c, s, p, 'Regular', T[n], pan, '', b, 'Cr'])
rows.append([TRANS, 'Sundry Creditors', 'Rajkot', GJ, '360003', 'Unregistered/Consumer', '', '', '', 0, ''])
grp = {BANK: 'Bank Accounts', 'Cash': 'Cash-in-Hand', 'Rackings and Computers': 'Fixed Assets', 'Delivery Tempo': 'Fixed Assets', 'Licence Deposits': 'Deposits (Asset)', 'Working Capital Loan': 'Secured Loans', 'Dealer Deposits': 'Current Liabilities'}
for a, v in BS + [('Capital: Bhavin Vekariya', -X['capital'])]:
    rows.append([a, grp.get(a, 'Duties & Taxes' if 'Tax' in a else 'Capital Account'), '', '', '', '', '', '', '', abs(D(v)), 'Dr' if v > 0 else 'Cr'])
for a, v in [('Sales', -SAL), ('Purchases', PUR)] + EXP:
    rows.append([a, {'Sales': 'Sales Accounts', 'Purchases': 'Purchase Accounts', 'Freight Inward': 'Direct Expenses'}.get(a, 'Indirect Expenses'), '', '', '', '', '', '', '', abs(D(v)), 'Dr' if v > 0 else 'Cr'])
rows.append(['Stock-in-Hand', 'Stock-in-Hand', '', '', '', '', '', '', '', OPS, 'Dr'])
led += rows
td = lambda d: f'{d.day}-{d.strftime("%b-%Y")}'
bill = lambda t, R, on: [['#Dhanvarsha Agro Inputs'], [t], ['As on 30-Nov-2026'], [], ['#Date', 'Ref. No.', "Party's Name", 'Pending Amount', 'Due on', 'Overdue by days']] + [[td(r[0]), r[1], DUP if r[1] == dupbill[1] else r[2], r[3], td(r[0] + timedelta(r[4])), max(0, (CUT - r[0]).days - r[4])] for r in R] + on
rec = bill('Bills Receivable', AR, [['30-Nov-2026', 'On Account', GIR, -ONACC, '', '']])
rec.append(['#', '', 'Total', X['ar_net']])
payb = bill('Bills Payable', AP, [['12-Nov-2026', 'Advance', BEE, -ADV, '', '']])
payb.append(['#', '', 'Total', X['ap_net']])
items = [['#Dhanvarsha Agro Inputs'], ['Stock Items'], [], ['#Name', 'Under', 'Units', 'HSN/SAC', 'GST Rate', 'Maintain in Batches', 'Dealer Price', 'Farmer Price (with GST)']]
for k, v in IT.items():
    items.append([k, v[0], v[3], '' if k == MAN else ('3808' if k == NEE else v[1]), 18 if k == NEE else (12 if k == SPR else v[2]), 'No' if v[0] == TOOL else 'Yes', v[5], v[6]])
bs = [['#Dhanvarsha Agro Inputs'], ['Batch Summary, all godowns'], ['As on 30-Nov-2026'], [], ['#Item', 'Batch', 'Mfg. Date', 'Expiry', 'Godown', 'Quantity', 'Unit', 'Rate', 'Value']]
tot = D(0)
for b, v in BT.items():
    for g, q in (('Main Godown', v[3]), ('Shop', v[4])):
        if q:
            val = D(q * IT[v[0]][4])
            tot += val
            bs.append([v[0], b, td(d_(v[1])), td(d_(v[2])), g, q, IT[v[0]][3], IT[v[0]][4], val])
for g, q in (('Main Godown', SPRQ[0]), ('Shop', SPRQ[1])):
    bs.append([SPR, 'Primary Batch', '', '', g, q, 'Nos', IT[SPR][4], q * IT[SPR][4]])
    tot += q * IT[SPR][4]
bs.append(['#', '', '', '', '', '', '', 'Total', tot])
assert tot == X['stock']
g2 = lambda s: sum(D(r[9]) for r in rows if r[10] == s)
debt = sum(D(r[9]) if r[10] == 'Dr' else -D(r[9]) for r in rows if r[1] == 'Sundry Debtors')
cred = sum(D(r[9]) if r[10] == 'Cr' else -D(r[9]) for r in rows if r[1] == 'Sundry Creditors')
X['tally_debtors'], X['tally_creditors'] = debt, cred
tb = [['#Dhanvarsha Agro Inputs'], ['Trial Balance'], ['1-Apr-2026 to 30-Nov-2026'], [], ['#Particulars', 'Debit', 'Credit'], ['Sundry Debtors', debt, ''], ['Sundry Creditors', '', cred], ['Stock-in-Hand (Opening)', OPS, '']]
for r in rows:
    if r[1] not in ('Sundry Debtors', 'Sundry Creditors', 'Stock-in-Hand'):
        tb.append([r[0], r[9] if r[10] == 'Dr' else '', r[9] if r[10] == 'Cr' else ''])
X['tally_tb'] = sum(D(r[1] or 0) for r in tb[5:])
assert X['tally_tb'] == sum(D(r[2] or 0) for r in tb[5:]), (X['tally_tb'], sum(D(r[2] or 0) for r in tb[5:]))
tb.append(['#Grand Total', X['tally_tb'], X['tally_tb']])
for name, tabs in (('Tally - List of Ledgers.xlsx', {'Ledgers': led}), ('Tally - Bills.xlsx', {'Receivable': rec, 'Payable': payb}), ('Tally - Stock Items and Batches.xlsx', {'Items': items, 'Batches': bs}), ('Tally - Trial Balance.xlsx', {'Trial Balance': tb})):
    sheet(os.path.join(OUT, name), tabs)
for name, r in (('ledgers', led), ('bills-receivable', rec), ('bills-payable', payb), ('stock-items', items), ('batches', bs), ('trial-balance', tb)):
    write_csv(os.path.join(OUT, f'imp-15-tally-{name}.csv'), plain(r))

if __name__ == '__main__':
    n = {k: X[k] for k in ('ar_bills', 'ap_bills', 'ar_net', 'ap_net', 'stock', 'exp_val', 'cogs', 'capital', 'profit', 'tally_tb', 'tally_debtors', 'tally_creditors', 'loss')}
    for s in ('s1', 's2', 's3', 's4', 's5', 's6', 's7', 'r1', 'r2', 'p1'):
        n[s + ' total'] = X[s]['total']
    for s in ('open', 'week', 'end'):
        n.update(nums(s, X[s], skip=()))
    for g in T:
        if T[g] != G[g] and G[g] and T[g]:
            n['gstin ' + g] = G[g]
    print({k: str(v) if isinstance(v, Decimal) else v for k, v in X.items() if k not in ('open', 'week', 'end')})
    check_notes(('imp-15-dhanvarsha-coach-notes.md', n), ('imp-15-dhanvarsha-client-pack.md', {}))
