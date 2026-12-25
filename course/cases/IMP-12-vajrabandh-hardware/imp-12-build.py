"""Build the client files and the expected numbers for IMP-12 Vajrabandh Hardware.

A mid-year move with the Tally Migrator app: what it does alone, what it leaves for you.
The XML follows the tags that the app reads from a Tally Prime masters export. All companies, people, GSTINs and figures are fictional practice data.
Run: python3 imp-12-build.py            (writes files/ and prints the expected numbers)
"""
import os
import sys
from xml.sax.saxutils import escape

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'scripts'))
from caselib import *  # noqa: E402,F403

OUT = outdir()
X = {}
d_ = lambda t: datetime.strptime(t, '%d %b %Y').date()
MH = 'Maharashtra'
KAI, DEV, AJI, VER, HAS, SAT, UDH = 'Kailaspati Infra Pvt Ltd', 'Devgirija Constructions LLP', 'Ajivika Interiors', 'Verulika Furniture Works', 'Harsulika Fabrication', 'Satpurika Hardware Mart', 'Shop Udhaar'
LOK, SUT, CHI, RAN = 'Lokarth Locks Pvt Ltd', 'Sutlavi Fasteners', 'Chikhalika Wire Products', 'Ranjika Tools Agency'
P = {
    KAI: party('C', MH, 'Chhatrapati Sambhajinagar', '431001', 'AAICK5521D'), DEV: party('C', MH, 'Chhatrapati Sambhajinagar', '431005', 'AAPFD3308M'), AJI: party('C', MH, 'Jalna', '431203', 'BKEPA7714R'),
    VER: party('C', MH, 'Chhatrapati Sambhajinagar', '431003', 'CLNPV2260H'), HAS: party('C', MH, 'Chhatrapati Sambhajinagar', '431008', 'ADTFH9045Q'), SAT: party('C', 'Madhya Pradesh', 'Burhanpur', '450331', 'AMUPS4417C'),
    UDH: party('C', MH, 'Chhatrapati Sambhajinagar', '431001', typ='Individual'),
    LOK: party('S', 'Uttar Pradesh', 'Aligarh', '202001', 'AABCL8832P'), SUT: party('S', 'Punjab', 'Ludhiana', '141003', 'AKJFS1196E'), CHI: party('S', MH, 'Chhatrapati Sambhajinagar', '431006', 'AAKFC7705L'), RAN: party('S', MH, 'Pune', '411002', 'BQXPR5583N'),
}
SHOP, GOD = 'Shop', 'Godown'
# item: (HSN, Tally unit, cost, retail, contractor, qty shop, qty godown, stock group)
IT = {
    'Door Hinge SS 4 in': ('830210', 'Pcs', 48, 70, 62, 180, 420, 'Door Fittings'), 'Mortise Lock Set 7 in': ('830140', 'Pcs', 620, 890, 810, 14, 36, 'Locks'), 'Padlock 50 mm': ('83011000', 'Pcs', 145, 210, 190, -6, 90, 'Locks'),
    'Tower Bolt 6 in': ('83024900', 'Pcs', 66, 98, 88, 60, 240, 'Door Fittings'), 'Drawer Channel 18 in': ('83024200', 'Pcs', 160, 235, 215, 25, 75, 'Door Fittings'), 'Wood Screw 35x8 Box': ('73181200', 'Box', 62, 95, 84, 45, 155, 'Fasteners'),
    'Wire Nails 3 in': ('731700', 'Kgs', 78, 105, 96, 40, 310, 'Fasteners'), 'Binding Wire 18 G': ('721720', 'Kgs', 74, 98, 90, 25, 475, 'Wire'), 'GI Wire Mesh 3 ft': ('731449', 'Mtr', 115, 165, 150, 30, 170, 'Wire'),
    'Paint Brush 4 in': ('960340', 'Pcs', 55, 85, 76, 48, 72, 'Tools'), 'Measuring Tape 5 m': ('901780', 'Pcs', 92, 140, 125, 20, 40, 'Tools'), 'Claw Hammer 450 g': ('', 'Pcs', 185, 270, 245, 12, 28, 'Tools'),
    'Hacksaw Blade 12 in': ('820291', 'Pcs', 14, 22, 19, 150, 850, 'Tools'), 'Drill Bit 8 mm': ('82075000', 'Pcs', 38, 60, 54, 40, 160, 'Tools'),
}
HSN_FIX = {'Claw Hammer 450 g': '82052000'}
U = {'Pcs': 'Nos', 'Box': 'Box', 'Kgs': 'Kg', 'Mtr': 'Meter'}
I = {k: item(k, v[0] or HSN_FIX[k], 18, U[v[1]], price=v[3]) for k, v in IT.items()}
ACC = {'SBI Current A/c': ('Bank Accounts', 'Bank'), 'Furniture & Racks': ('Fixed Assets', ''), 'Shop Deposit': ('Loans and Advances (Assets)', ''), 'Capital: Eknath': ('Equity', 'Equity'), 'Drawings: Eknath': ('Equity', 'Equity'),
       'Bajrika Finance Loan': ('Loans (Liabilities)', ''), 'Salaries': ('Indirect Expenses', ''), 'Shop Rent': ('Indirect Expenses', ''), 'Electricity': ('Indirect Expenses', ''), 'Freight Inward': ('Indirect Expenses', '')}
F = Firm('Vajrabandh Hardware', 'VBH', MH, 'Chhatrapati Sambhajinagar', '431001', '9 Gulmandi Road', I, P, ACC, pan='AJKPD6029F', wh=GOD, whs=[SHOP])

CUT = day('Mon 30 Nov 2026')
# bill, date, party, amount
AR = [('VH/1164', '9 Feb 2026', KAI, 47200), ('VH/388', '21 Jul 2026', KAI, 82600), ('VH/511', '17 Sep 2026', DEV, 61360), ('VH/702', '12 Nov 2026', DEV, 35400), ('VH/640', '19 Oct 2026', VER, 17700), ('VH/688', '6 Nov 2026', VER, 9440),
      ('VH/597', '3 Oct 2026', HAS, 35400), ('VH/719', '20 Nov 2026', SAT, 29500)]
AP = [('LL/4471', '28 Oct 2026', LOK, 70800), ('SF/2093', '10 Nov 2026', SUT, 53100), ('CWP/818', '16 Nov 2026', CHI, 44840), ('RT/306', '24 Sep 2026', RAN, 23600)]
HAS_GAP, UDH_BAL, ADV = 5900, 12450, 20000
F.open_bills('C', [(d_(b), a, c, n) for a, b, c, n in AR] + [(CUT, 'Harsulika on account', HAS, HAS_GAP), (CUT, 'Shop Udhaar till 30 Nov', UDH, UDH_BAL)])
F.open_bills('S', [(d_(b), a, c, n) for a, b, c, n in AP])
X['ar_bills'] = D(sum(r[3] for r in AR))
X['ar_open'], X['ap_open'] = X['ar_bills'] + HAS_GAP + UDH_BAL, D(sum(r[3] for r in AP))
cost = lambda k: D(IT[k][2])
X['stock'] = F.open_stock(CUT, [(k, v[5] if v[5] > 0 else 0, v[2], {'wh': SHOP}) for k, v in IT.items() if v[5] > 0] + [(k, v[6] + min(v[5], 0), v[2], {'wh': GOD}) for k, v in IT.items()])
assert X['stock'] == sum((v[5] + v[6]) * v[2] for v in IT.values())
BS = [('Cash', 38640), ('SBI Current A/c', 246850), ('Furniture & Racks', 118000), ('Shop Deposit', 150000), ('Drawings: Eknath', 160000), ('Input Tax CGST', 21240), ('Input Tax SGST', 21240), ('Input Tax IGST', 9720),
      ('Output Tax CGST', -31500), ('Output Tax SGST', -31500), ('Output Tax IGST', -4500), ('Bajrika Finance Loan', -240000)]
OPSTOCK, PURCH, SALES = 386000, 2964000, 3820000
EXP = [('Salaries', 336000), ('Shop Rent', 144000), ('Electricity', 21600), ('Freight Inward', 34200)]
X['cogs'] = OPSTOCK + PURCH - X['stock']
PL = [('Sales', -SALES), ('Cost of Goods Sold', X['cogs'])] + EXP
X['profit'] = -sum(D(v) for _, v in PL)
X['capital'] = -F.open_rest(CUT, BS + [('Debtors', -ADV, AJI)] + PL, plug='Capital: Eknath')
X['temp_open'] = X['profit']  # what the app leaves in Temporary Opening: the profit so far
X['open'] = F.snap(CUT, 'open')
X['debtors_net'] = X['ar_open'] - ADV
# Tally's own trial balance on 30 Nov: opening stock and purchases, not today's stock
tb_dr = [('Cash', 38640), ('SBI Current A/c', 246850), ('Sundry Debtors', X['debtors_net']), ('Opening Stock (1-Apr-2026)', OPSTOCK), ('Furniture & Racks', 118000), ('Shop Deposit', 150000), ('Drawings - Eknath', 160000), ('CGST Input', 21240), ('SGST Input', 21240),
         ('IGST Input', 9720), ('Purchase A/c', PURCH)] + EXP
tb_cr = [('Capital - Eknath Dabhade', X['capital']), ('Bajrika Finance Loan', 240000), ('Sundry Creditors', X['ap_open']), ('CGST Output', 31500), ('SGST Output', 31500), ('IGST Output', 4500), ('Sales A/c', SALES)]
X['tally_total'] = sum(D(v) for _, v in tb_dr)
assert X['tally_total'] == sum(D(v) for _, v in tb_cr)

# ---------------------------------------------------------------- the first days
TUE, WED, THU, FRI, SAT_ = [day(x) for x in ('Tue 1 Dec 2026', 'Wed 2 Dec 2026', 'Thu 3 Dec 2026', 'Fri 4 Dec 2026', 'Sat 5 Dec 2026')]
con, ret = (lambda k: D(IT[k][4])), (lambda k: D(IT[k][3]))
F.move(TUE, [('Padlock 50 mm', 24), ('Mortise Lock Set 7 in', 10)], GOD, SHOP)
X['s1'] = F.sell(TUE, 'S1 Kailaspati', KAI, [('Door Hinge SS 4 in', 200, con('Door Hinge SS 4 in')), ('Mortise Lock Set 7 in', 20, con('Mortise Lock Set 7 in')), ('Tower Bolt 6 in', 100, con('Tower Bolt 6 in'))])
X['s2'] = F.sell(TUE, 'S2 counter', UDH, [('Padlock 50 mm', 5, ret('Padlock 50 mm'), {'wh': SHOP}), ('Paint Brush 4 in', 10, ret('Paint Brush 4 in'), {'wh': SHOP})], pay='Cash')
F.receive(WED, KAI, 47200, 'SBI Current A/c', [('VH/1164', 47200)])
X['p1'] = F.buy(WED, 'SF/2188', SUT, [('Wood Screw 35x8 Box', 200, 64), ('Wire Nails 3 in', 300, 80)])
X['s3'] = F.sell(THU, 'S3 Satpurika', SAT, [('Binding Wire 18 G', 200, con('Binding Wire 18 G')), ('GI Wire Mesh 3 ft', 80, con('GI Wire Mesh 3 ft'))])
F.pay(FRI, LOK, 70800, 'SBI Current A/c', [('LL/4471', 70800)])
X['s4'] = F.sell(SAT_, 'S4 Ajivika', AJI, [('Drawer Channel 18 in', 60, con('Drawer Channel 18 in')), ('Wood Screw 35x8 Box', 25, con('Wood Screw 35x8 Box'))])
X['week'] = F.snap(SAT_, 'week')
WEEK = ('s1', 's2', 's3', 's4')
X['week_net'], X['week_total'], X['week_cost'] = [sum(X[k][w] for k in WEEK) for w in ('net', 'total', 'cost')]
X['aji_owes'] = X['week']['ar'][AJI]
# ageing on 5 Dec by the real bill dates
X['old'] = {a: (SAT_ - d_(b)).days for a, b, c, n in AR}
X['over60'] = sum(D(n) for a, b, c, n in AR if (SAT_ - d_(b)).days > 60 and a != 'VH/1164')

# ---------------------------------------------------------------- hypercare
X['ret'] = F.sell(day('Mon 7 Dec 2026'), 'Return Kailaspati', KAI, [('Mortise Lock Set 7 in', 2, con('Mortise Lock Set 7 in'))], ret='S1 Kailaspati')
F.journal(day('Wed 9 Dec 2026'), 'Electricity bill', [('Electricity', 2950), ('SBI Current A/c', -2950)])
X['short'] = F.issue(day('Thu 10 Dec 2026'), [('Wire Nails 3 in', 6)], 'Stock Adjustment')
END = day('Fri 11 Dec 2026')
X['end'] = F.snap(END, 'end')
sal, cg = -X['end']['tb']['Sales'], X['end']['tb']['Cost of Goods Sold']
X['dec_profit'] = -sum(v for a, v in X['end']['tb'].items() if a in dict(PL) or a == 'Stock Adjustment') - X['profit']

# ================================================================ the Tally files
G = {p: v['gstin'] for p, v in P.items()}
G['firm'] = F.gstin
G_DEV_WRONG = swap(G[DEV], 8)
VER2 = 'VERULIKA FURNITURE'
GROUPS = [('Capital Account', ''), ('Current Assets', ''), ('Current Liabilities', ''), ('Fixed Assets', ''), ('Loans (Liability)', ''), ('Direct Expenses', ''), ('Direct Incomes', ''), ('Indirect Expenses', ''), ('Indirect Incomes', ''),
          ('Purchase Accounts', ''), ('Sales Accounts', ''), ('Bank Accounts', 'Current Assets'), ('Cash-in-Hand', 'Current Assets'), ('Deposits (Asset)', 'Current Assets'), ('Loans & Advances (Asset)', 'Current Assets'), ('Stock-in-Hand', 'Current Assets'),
          ('Sundry Debtors', 'Current Assets'), ('Duties & Taxes', 'Current Liabilities'), ('Provisions', 'Current Liabilities'), ('Sundry Creditors', 'Current Liabilities'), ('Secured Loans', 'Loans (Liability)'), ('Unsecured Loans', 'Loans (Liability)')]
tag = lambda t, v: f'<{t}>{escape(str(v))}</{t}>' if v not in (None, '') else ''
amt = lambda v: f'{-D(v):.2f}'  # Tally: debit is minus, credit is plus


def ledger(name, parent, bal, gst=None, state=None, pin=None, addr=None, bills=()):
    b = ''.join(f"<BILLALLOCATIONS.LIST>{tag('BILLDATE', dt.strftime('%Y%m%d'))}{tag('NAME', n)}{tag('ISADVANCE', 'Yes' if a else 'No')}{tag('OPENINGBALANCE', amt(v))}</BILLALLOCATIONS.LIST>" for n, dt, v, a in bills)
    g = f"<LEDGSTREGDETAILS.LIST><APPLICABLEFROM>20250401</APPLICABLEFROM><GSTREGISTRATIONTYPE>{'Regular' if gst else 'Unregistered/Consumer'}</GSTREGISTRATIONTYPE>{tag('GSTIN', gst)}</LEDGSTREGDETAILS.LIST>" if state else ''
    m = f"<LEDMAILINGDETAILS.LIST><ADDRESS.LIST TYPE=\"String\">{tag('ADDRESS', addr)}</ADDRESS.LIST><APPLICABLEFROM>20250401</APPLICABLEFROM>{tag('PINCODE', pin)}{tag('MAILINGNAME', name)}{tag('STATE', state)}<COUNTRY>India</COUNTRY></LEDMAILINGDETAILS.LIST>" if state else ''
    return f"""<TALLYMESSAGE xmlns:UDF="TallyUDF"><LEDGER NAME="{escape(name)}" RESERVEDNAME=""><ISBILLWISEON>{'Yes' if bills else 'No'}</ISBILLWISEON>{tag('PARENT', parent)}{tag('OPENINGBALANCE', amt(bal) if bal else '')}{g}{m}<LANGUAGENAME.LIST><NAME.LIST TYPE="String"><NAME>{escape(name)}</NAME></NAME.LIST></LANGUAGENAME.LIST>{b}</LEDGER></TALLYMESSAGE>\n"""


def xml(when):
    """when 'nov': closing of 30 Nov as opening. when 'apr': the export with that setting on No, so the balances of 1 April."""
    nov = when == 'nov'
    k = lambda v: v if nov else 0
    s = ['<ENVELOPE><HEADER><TALLYREQUEST>Import Data</TALLYREQUEST></HEADER><BODY><IMPORTDATA><REQUESTDESC><REPORTNAME>All Masters</REPORTNAME><STATICVARIABLES><SVCURRENTCOMPANY>Vajrabandh Hardware</SVCURRENTCOMPANY></STATICVARIABLES></REQUESTDESC><REQUESTDATA>\n']
    for g, par in GROUPS:
        s.append(f'<TALLYMESSAGE xmlns:UDF="TallyUDF"><GROUP NAME="{escape(g)}" RESERVEDNAME="{escape(g)}">{tag("PARENT", par or "Primary")}<LANGUAGENAME.LIST><NAME.LIST TYPE="String"><NAME>{escape(g)}</NAME></NAME.LIST></LANGUAGENAME.LIST></GROUP></TALLYMESSAGE>\n')
    for u, uqc in (('Pcs', 'PCS-PIECES'), ('Box', 'BOX-BOX'), ('Kgs', 'KGS-KILOGRAMS'), ('Mtr', 'MTR-METERS')):
        s.append(f'<TALLYMESSAGE xmlns:UDF="TallyUDF"><UNIT NAME="{u}"><NAME>{u}</NAME><ISSIMPLEUNIT>Yes</ISSIMPLEUNIT><REPORTINGUQCDETAILS.LIST><APPLICABLEFROM>20250401</APPLICABLEFROM><REPORTINGUQCNAME>{uqc}</REPORTINGUQCNAME></REPORTINGUQCDETAILS.LIST></UNIT></TALLYMESSAGE>\n')
    for g in (SHOP, GOD):
        s.append(f'<TALLYMESSAGE xmlns:UDF="TallyUDF"><GODOWN NAME="{g}" RESERVEDNAME=""><PARENT/><LANGUAGENAME.LIST><NAME.LIST TYPE="String"><NAME>{g}</NAME></NAME.LIST></LANGUAGENAME.LIST></GODOWN></TALLYMESSAGE>\n')
    for g in dict.fromkeys(v[7] for v in IT.values()):
        s.append(f'<TALLYMESSAGE xmlns:UDF="TallyUDF"><STOCKGROUP NAME="{g}" RESERVEDNAME=""><PARENT/><LANGUAGENAME.LIST><NAME.LIST TYPE="String"><NAME>{g}</NAME></NAME.LIST></LANGUAGENAME.LIST></STOCKGROUP></TALLYMESSAGE>\n')
    apr = {n: v for n, v in (('Cash', 21400), ('SBI Current A/c', 88350), ('Furniture & Racks', 118000), ('Shop Deposit', 150000), ('Bajrika Finance Loan', -320000))}
    L = [('Cash', 'Cash-in-Hand'), ('SBI Current A/c', 'Bank Accounts'), ('Furniture & Racks', 'Fixed Assets'), ('Shop Deposit', 'Deposits (Asset)'), ('Bajrika Finance Loan', 'Secured Loans')]
    now = dict(BS)
    for n, g in L:
        s.append(ledger(n, g, now[n] if nov else apr[n]))
    s.append(ledger('Capital - Eknath Dabhade', 'Capital Account', -(X['capital'] if nov else sum(apr.values()) + 47200 + OPSTOCK - 61000)))
    s.append(ledger('Drawings - Eknath', 'Capital Account', k(160000)))
    for n, a in (('CGST Input', 'Input Tax CGST'), ('SGST Input', 'Input Tax SGST'), ('IGST Input', 'Input Tax IGST'), ('CGST Output', 'Output Tax CGST'), ('SGST Output', 'Output Tax SGST'), ('IGST Output', 'Output Tax IGST')):
        s.append(ledger(n, 'Duties & Taxes', k(now[a])))
    s.append(ledger('Sales A/c', 'Sales Accounts', k(-SALES)))
    s.append(ledger('Purchase A/c', 'Purchase Accounts', k(PURCH)))
    for n, v in EXP:
        s.append(ledger(n, 'Indirect Expenses', k(v)))
    for p, v in P.items():
        cust = v['kind'] == 'C'
        bills = [(a, d_(b), n if cust else -n, False) for a, b, c, n in (AR if cust else AP) if c == p and (nov or d_(b) < date(2026, 4, 1))]
        bal = sum(b[2] for b in bills)
        if p == VER and nov:  # the November bill sits under the second name
            s.append(ledger(VER2, 'Sundry Debtors', 9440, None, 'Maharashtra', '431003', 'Osmanpura', [b for b in bills if b[0] == 'VH/688']))
            bills = [b for b in bills if b[0] != 'VH/688']
            bal = 17700
        if p == HAS:
            bal += k(HAS_GAP)
        if p == UDH:
            bal = k(UDH_BAL)
        if p == AJI and nov:
            bills, bal = [('Advance 26 Nov', d_('26 Nov 2026'), -ADV, True)], -ADV
        if p == LOK and not nov:
            bills, bal = [('LL/3006', d_('11 Mar 2026'), -61000, False)], -61000
        st = 'Maharashtra' if p == SAT else v['state']
        s.append(ledger(p, 'Sundry Debtors' if cust else 'Sundry Creditors', bal, {DEV: G_DEV_WRONG}.get(p, v['gstin']), st, v['pin'], v['city'], bills))
    for n, (h, u, c, r, ct, a, b, g) in IT.items():
        f = D(1) if nov else D('0.8')
        q, qa, qb = [int(x * f) for x in (a + b, a, b)]
        qa = q - qb
        al = ''.join(f'<BATCHALLOCATIONS.LIST><GODOWNNAME>{w}</GODOWNNAME><BATCHNAME>Primary Batch</BATCHNAME><OPENINGBALANCE> {z} {u}</OPENINGBALANCE><OPENINGVALUE>{-z * c:.2f}</OPENINGVALUE><OPENINGRATE>{c:.2f}/{u}</OPENINGRATE></BATCHALLOCATIONS.LIST>' for w, z in ((SHOP, qa), (GOD, qb)) if z)
        pl = ''.join(f'<FULLPRICELIST.LIST><DATE>20260401</DATE><PRICELEVEL>{lv}</PRICELEVEL><PRICELEVELLIST.LIST><RATE>{x:.2f}/{u}</RATE></PRICELEVELLIST.LIST></FULLPRICELIST.LIST>' for lv, x in (('Retail', r), ('Contractor', ct)))
        gst = f"<GSTDETAILS.LIST><APPLICABLEFROM>20250922</APPLICABLEFROM><TAXABILITY>Taxable</TAXABILITY><STATEWISEDETAILS.LIST><STATENAME>&#4; Any</STATENAME>{''.join(f'<RATEDETAILS.LIST><GSTRATEDUTYHEAD>{hd}</GSTRATEDUTYHEAD><GSTRATEVALUATIONTYPE>Based on Value</GSTRATEVALUATIONTYPE><GSTRATE> {rt}</GSTRATE></RATEDETAILS.LIST>' for hd, rt in (('CGST', 9), ('SGST/UTGST', 9), ('IGST', 18)))}</STATEWISEDETAILS.LIST></GSTDETAILS.LIST>"
        hs = f'<HSNDETAILS.LIST><APPLICABLEFROM>20250401</APPLICABLEFROM><HSNCODE>{h}</HSNCODE></HSNDETAILS.LIST>' if h else ''
        s.append(f'<TALLYMESSAGE xmlns:UDF="TallyUDF"><STOCKITEM NAME="{escape(n)}" RESERVEDNAME=""><PARENT>{g}</PARENT><GSTAPPLICABLE>&#4; Applicable</GSTAPPLICABLE><BASEUNITS>{u}</BASEUNITS><OPENINGBALANCE> {q} {u}</OPENINGBALANCE><OPENINGVALUE>{-q * c:.2f}</OPENINGVALUE><OPENINGRATE>{c:.2f}/{u}</OPENINGRATE>{gst}{hs}<LANGUAGENAME.LIST><NAME.LIST TYPE="String"><NAME>{escape(n)}</NAME></NAME.LIST></LANGUAGENAME.LIST>{al}{pl}</STOCKITEM></TALLYMESSAGE>\n')
    s.append('</REQUESTDATA></IMPORTDATA></BODY></ENVELOPE>\n')
    return ''.join(s)


for name, when in (('Master.xml', 'apr'), ('Master 30 Nov.xml', 'nov')):
    with open(os.path.join(OUT, name), 'w', encoding='utf-8') as f:
        f.write(xml(when))
tb = [['#Vajrabandh Hardware'], ['Trial Balance, 1-Apr-2026 to 30-Nov-2026'], [], ['#Particulars', 'Debit', 'Credit']] + [[a, D(v), ''] for a, v in tb_dr] + [[a, '', D(v)] for a, v in tb_cr] + [['#Grand Total', X['tally_total'], X['tally_total']]]
bills = [['#Vajrabandh Hardware'], ['Bills Receivable as at 30-Nov-2026'], [], ['#Date', 'Ref No', 'Party', 'Pending Amount', 'Days']] + [[d_(b).strftime('%d-%b-%y'), a, VER2 if a == 'VH/688' else c, n, (CUT - d_(b)).days] for a, b, c, n in sorted(AR, key=lambda r: d_(r[1]))]
bills += [['', '', AJI, -ADV, ''], ['', 'On Account', HAS, HAS_GAP, ''], ['', '(no bill detail)', UDH, UDH_BAL, ''], ['#', '', 'Total', X['debtors_net'], '']]
stk = [['#Vajrabandh Hardware'], ['Stock Summary as at 30-Nov-2026, godown-wise'], [], ['#Item', 'Unit', 'Shop', 'Godown', 'Closing Qty', 'Rate', 'Value']] + [[k, v[1], v[5], v[6], v[5] + v[6], v[2], (v[5] + v[6]) * v[2]] for k, v in IT.items()] + [['#Grand Total', '', '', '', '', '', X['stock']]]
sheet(os.path.join(OUT, 'Tally reports 30 Nov.xlsx'), {'Trial Balance': tb, 'Bills Receivable': bills, 'Stock Summary': stk})
write_csv(os.path.join(OUT, 'imp-12-tally-reports.csv'), plain(tb) + [[]] + plain(bills) + [[]] + plain(stk))

if __name__ == '__main__':
    print({k: str(v) if isinstance(v, Decimal) else v for k, v in X.items() if not isinstance(v, dict)})
    n = {k: X[k] for k in ('stock', 'cogs', 'profit', 'capital', 'tally_total', 'debtors_net', 'ap_open', 'week_net', 'week_total', 'week_cost', 'over60', 'short', 'dec_profit')}
    n['aji'] = abs(X['aji_owes'])
    n.update({k: X[k]['total'] for k in WEEK + ('p1', 'ret')})
    n.update(nums('open', X['open'])), n.update(nums('week', X['week'])), n.update(nums('end', X['end']))
    n.update({f'gstin {k}': g for k, g in G.items() if g}), n.update({'wrong': G_DEV_WRONG})
    check_notes(('imp-12-vajrabandh-coach-notes.md', n), ('imp-12-vajrabandh-client-pack.md', {}))
