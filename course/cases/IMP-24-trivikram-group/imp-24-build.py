"""Build the client files and the expected numbers for IMP-24 Trivikram Group.

Three companies on one site: three Tally files, balances between them that do not agree, bills to each other, and one consolidated view.
All companies, people, GSTINs and figures are fictional practice data.
Run: python3 imp-24-build.py            (writes files/ and prints the expected numbers)
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'scripts'))
from caselib import *  # noqa: E402,F403

OUT = outdir()
X = {}
MH, GJ, MP = 'Maharashtra', 'Gujarat', 'Madhya Pradesh'
d_ = lambda t: datetime.strptime(t, '%d %b %Y').date()
NV, NF, NH = 'Trivikram Valves Private Limited', 'Trivikram Flow Systems Private Limited', 'Trivikram Ventures Private Limited'
PANS = {NH: 'AAECT1187B', NV: 'AAFCT5520M', NF: 'AAGCT8846Q'}
PLACE = {NH: (MH, 'Nashik', '422010'), NV: (MH, 'Nashik', '422010'), NF: (GJ, 'Vadodara', '390010')}
AB = {NH: 'TVH', NV: 'TVV', NF: 'TFS'}
cu, su = (lambda n: f'{n} (our customer)'), (lambda n: f'{n} (our supplier)')
GOD, STP, NAR, MAL = 'Godavarika Water Works', 'Satpudika Engineers', 'Narmadika Irrigation Ltd', 'Malwavika Process Plants'
CAS, SEA, PUM, POW = 'Deccanika Castings', 'Sealvarika Rubber Works', 'Pumpavalika Pumps Ltd', 'Electrovika Motors'
P = {GOD: party('C', MH, 'Nashik', '422001', 'AAACG7714F'), STP: party('C', MH, 'Chhatrapati Sambhajinagar', '431001', 'AAKFS2238N'), NAR: party('C', GJ, 'Bharuch', '392001', 'AABCN9905H'), MAL: party('C', MP, 'Indore', '452001', 'AAHCM4416R'),
     CAS: party('S', MH, 'Kolhapur', '416001', 'AAEFD6627T'), SEA: party('S', MH, 'Pune', '411019', 'BHTPS3301W'), PUM: party('S', GJ, 'Ahmedabad', '382415', 'AADCP7758C'), POW: party('S', GJ, 'Vadodara', '390016', 'AFLPE8890G')}
for n in (NH, NV, NF):
    o = [x for x in (NH, NV, NF) if x != n]
    P[cu(n)] = party('C', *PLACE[n], PANS[n], group='Group companies', kw=dict(is_internal_customer=1, represents_company=n, default_price_list='Group Prices', companies=[dict(company=x) for x in o]))
    P[su(n)] = party('S', *PLACE[n], PANS[n], kw=dict(is_internal_supplier=1, represents_company=n, default_price_list='Group Prices', companies=[dict(company=x) for x in o]))
V1, V2, V3, K1, U1, U2 = 'Gate Valve 80 mm', 'Butterfly Valve 150 mm', 'Check Valve 100 mm', 'Seal Kit', 'Monoblock Pump 5 HP', 'Dosing Pump'
I = {V1: item(V1, '84818030', 18, 'Nos', price=2450, group='Valves'), V2: item(V2, '84818090', 18, 'Nos', price=4300, group='Valves'), V3: item(V3, '84813000', 18, 'Nos', price=3150, group='Valves'), K1: item(K1, '40169330', 18, 'Nos', price=180, group='Valves'), U1: item(U1, '84137010', 18, 'Nos', price=16800, group='Pumps'), U2: item(U2, '84135010', 18, 'Nos', price=22500, group='Pumps'),
     'Shed Rent': item('Shed Rent', '997212', 18, 'Nos', False, income='Rent Income', expense='Rent Paid')}
COST = {V1: 1640, V2: 2920, V3: 2080, K1: 95, U1: 12400, U2: 17300}  # what B, or C for pumps, pays
ICP = {V1: 2050, V2: 3650, V3: 2600, K1: 130}  # price from Valves to Flow Systems
BK = {NH: 'Triambakika Bank CA', NV: 'Triambakika Bank CC', NF: 'Vishwamitrika Bank CC'}
ACC = {**{b: ('Bank Accounts', 'Bank') for b in BK.values()}, 'Land and Shed': ('Fixed Assets', ''), 'Machines and Tools': ('Fixed Assets', ''), 'Investment in Group Companies': ('Investments', ''), 'Loan to Trivikram Valves': ('Loans and Advances (Assets)', ''), 'Interest Receivable': ('Loans and Advances (Assets)', ''),
       'TDS Receivable': ('Loans and Advances (Assets)', ''), 'Loan from Trivikram Ventures': ('Loans (Liabilities)', ''), 'Interest Payable': ('Current Liabilities', ''), 'TDS Payable': ('Current Liabilities', ''), 'Bank Loan': ('Loans (Liabilities)', ''), 'With Group Companies': ('Current Liabilities', ''), 'Share Capital': ('Equity', 'Equity'), 'Reserves till March': ('Equity', 'Equity'),
       'Rent Income': ('Indirect Income', ''), 'Interest Income': ('Indirect Income', ''), 'Rent Paid': ('Indirect Expenses', ''), 'Interest on Group Loan': ('Indirect Expenses', ''), 'Bank Interest': ('Indirect Expenses', ''), 'Salaries': ('Indirect Expenses', ''), 'Wages and Assembly': ('Direct Expenses', ''), 'Office Expenses': ('Indirect Expenses', ''), 'Transport': ('Indirect Expenses', '')}
mk = lambda n, addr: Firm(n, AB[n], *PLACE[n], addr, I, P, dict(ACC), pan=PANS[n], wh='Stores')
FH, FV, FF = mk(NH, 'Plot 9, Ambad MIDC'), mk(NV, 'Plot 9, Ambad MIDC'), mk(NF, '402 Sayajika Arcade, Alkapuri')
CUT = day('Mon 30 Nov 2026')

# ---------------------------------------------------------------- opening, after the balances between the companies agree
RENT_V, RENT_F = D(45000), D(18000)
g18 = lambda a: D(a) * 118 / 100
FH.open_bills('C', [(d_('1 Oct 2026'), 'TVH/R/19', cu(NV), g18(RENT_V), 15), (d_('1 Nov 2026'), 'TVH/R/22', cu(NV), g18(RENT_V), 15), (d_('1 Nov 2026'), 'TVH/R/23', cu(NF), g18(RENT_F), 15)])
BSH = [(BK[NH], 386400), ('Land and Shed', 14800000), ('Investment in Group Companies', 3000000), ('Loan to Trivikram Valves', 4000000), ('Interest Receivable', 240000), ('TDS Receivable', 14000), ('Output Tax CGST', -4050), ('Output Tax SGST', -4050), ('Output Tax IGST', -3240), ('Bank Loan', -6200000), ('Share Capital', -10000000)]
PLH = [('Rent Income', -(RENT_V + RENT_F) * 8), ('Interest Income', -240000), ('Bank Interest', 372000), ('Office Expenses', 41600)]
FH.open_rest(CUT, BSH + PLH, plug='Reserves till March')
X['H'] = {'open': FH.snap(CUT, 'open')}

DN = D(12 * 2050) * 118 / 100  # 12 gate valves went back in October. Flow Systems took them off the bill, Valves did not
IC = {'TV/441': D(312000), 'TV/455': D(228000), 'TV/468': D(20 * 3650) * 118 / 100}
FV.open_bills('C', [(d_('12 Oct 2026'), 'TV/436', GOD, D(438960), 45), (d_('16 Nov 2026'), 'TV/459', STP, D(261370), 45), (d_('21 Oct 2026'), 'TV/441', cu(NF), IC['TV/441'] - DN, 60), (d_('9 Nov 2026'), 'TV/455', cu(NF), IC['TV/455'], 60), (d_('28 Nov 2026'), 'TV/468', cu(NF), IC['TV/468'], 60)])
FV.open_bills('S', [(d_('6 Nov 2026'), 'DC/2207', CAS, D(584100), 45), (d_('19 Nov 2026'), 'SR/418', SEA, D(47200), 30), (d_('1 Oct 2026'), 'TVH/R/19', su(NH), g18(RENT_V), 15), (d_('1 Nov 2026'), 'TVH/R/22', su(NH), g18(RENT_V), 15)])
X['V'] = {'stock': FV.open_stock(CUT, [(V1, 160 + 12, 1640), (V2, 74, 2920), (V3, 96, 2080), (K1, 420, 95)])}
OPV, PUV, SAV = 1180000, 11462000, 17218000
cogsV = OPV + PUV - X['V']['stock']
BSV = [(BK[NV], -768400), ('Cash', 22600), ('Machines and Tools', 2860000), ('Input Tax CGST', 84620), ('Input Tax SGST', 84620), ('Output Tax CGST', -61240), ('Output Tax SGST', -61240), ('Output Tax IGST', -39680), ('Loan from Trivikram Ventures', -4000000), ('Interest Payable', -240000), ('Share Capital', -2000000)]
PLV = [('Sales', -SAV), ('Cost of Goods Sold', cogsV), ('Wages and Assembly', 1286000), ('Salaries', 1424000), ('Rent Paid', RENT_V * 8), ('Interest on Group Loan', 240000), ('Bank Interest', 64200), ('Transport', 318000), ('Office Expenses', 96400)]
FV.open_rest(CUT, BSV + PLV, plug='Reserves till March')
X['V']['open'] = FV.snap(CUT, 'open')

FF.open_bills('C', [(d_('3 Nov 2026'), 'TF/207', NAR, D(684400), 45), (d_('14 Nov 2026'), 'TF/215', MAL, D(396480), 30)])
FF.open_bills('S', [(d_('5 Nov 2026'), 'PP/3318', PUM, D(438960), 45), (d_('21 Oct 2026'), 'TV/441', su(NV), IC['TV/441'] - DN, 60), (d_('9 Nov 2026'), 'TV/455', su(NV), IC['TV/455'], 60), (d_('28 Nov 2026'), 'TV/468', su(NV), IC['TV/468'], 60), (d_('1 Nov 2026'), 'TVH/R/23', su(NH), g18(RENT_F), 15)])
FROMV = {V1: 48, V2: 26 + 20, V3: 30, K1: 100}  # valves in Vadodara, bought from Valves. 20 of them still on the truck on 30 November
X['F'] = {'stock': FF.open_stock(CUT, [(k, q, ICP[k]) for k, q in FROMV.items()] + [(U1, 14, 12400), (U2, 6, 17300)])}
OPF, PUF, SAF = 640000, 8937000, 12164000
cogsF = OPF + PUF - X['F']['stock']
BSF = [(BK[NF], -214300), ('Cash', 9400), ('Machines and Tools', 412000), ('Input Tax CGST', 28400), ('Input Tax SGST', 28400), ('Input Tax IGST', 61200), ('Output Tax CGST', -52200), ('Output Tax SGST', -52200), ('Output Tax IGST', -30240), ('Share Capital', -1000000)]
PLF = [('Sales', -SAF), ('Cost of Goods Sold', cogsF), ('Salaries', 1536000), ('Rent Paid', RENT_F * 8), ('Bank Interest', 22400), ('Transport', 286000), ('Office Expenses', 118600)]
FF.open_rest(CUT, BSF + PLF, plug='Reserves till March')
X['F']['open'] = FF.snap(CUT, 'open')

# ---------------------------------------------------------------- week 1
TUE, WED, THU, FRI, SAT = [day(x) for x in ('Tue 1 Dec 2026', 'Wed 2 Dec 2026', 'Thu 3 Dec 2026', 'Fri 4 Dec 2026', 'Sat 5 Dec 2026')]
FH.sell(TUE, 'TVH/R/24', cu(NV), [('Shed Rent', 1, RENT_V)])
FH.sell(TUE, 'TVH/R/25', cu(NF), [('Shed Rent', 1, RENT_F)])
FV.buy(TUE, 'TVH/R/24', su(NH), [('Shed Rent', 1, RENT_V)], ic=1)
FF.buy(TUE, 'TVH/R/25', su(NH), [('Shed Rent', 1, RENT_F)], ic=1)
X['v1'] = FV.sell(TUE, 'V1 Godavarika', GOD, [(V1, 60, 2450), (V3, 24, 3150)])
X['vp'] = FV.buy(WED, 'DC/2291', CAS, [(V1, 80, 1655), (V2, 40, 2920)])
X['ic'] = FV.sell(WED, 'TV/470', cu(NF), [(V2, 30, ICP[V2]), (V1, 25, ICP[V1])])
X['f1'] = FF.sell(WED, 'F1 Narmadika', NAR, [(U1, 6, 16800), (V2, 20, 4700)])
FF.buy(THU, 'TV/470', su(NV), [(V2, 30, ICP[V2]), (V1, 25, ICP[V1])], ic=1)
FF.receive(THU, NAR, 684400, BK[NF], [('TF/207', 684400)])
# Godavarika pays the bill of Valves into the bank of Flow Systems
GP = D(438960)
FF.journal(THU, 'Godavarika paid the wrong company', [(BK[NF], GP), ('With Group Companies', -GP)])
FV.journal(THU, 'Godavarika paid the wrong company', [('With Group Companies', GP), ('Debtors', -GP, GOD)], against='TV/436')
FF.journal(FRI, 'Sent on to Valves', [('With Group Companies', GP), (BK[NF], -GP)])
FV.journal(FRI, 'From Flow Systems', [(BK[NV], GP), ('With Group Companies', -GP)])
FF.pay(FRI, su(NV), IC['TV/441'] - DN, BK[NF], [('TV/441', IC['TV/441'] - DN)])
FV.receive(FRI, cu(NF), IC['TV/441'] - DN, BK[NV], [('TV/441', IC['TV/441'] - DN)])
X['f2'] = FF.sell(FRI, 'F2 Malwavika', MAL, [(V1, 40, 2700), (U2, 2, 22500)])
FV.journal(SAT, 'Interest to Ventures', [('Interest Payable', 240000), (BK[NV], -216000), ('TDS Payable', -24000)])
FH.journal(SAT, 'Interest from Valves', [(BK[NH], 216000), ('TDS Receivable', 24000), ('Interest Receivable', -240000)])
for k, f in (('H', FH), ('V', FV), ('F', FF)):
    X[k]['week'] = f.snap(SAT, 'week')

# ---------------------------------------------------------------- the group on 5 December
ALL = {'H': FH, 'V': FV, 'F': FF}
wk = {k: X[k]['week'] for k in ALL}
add = defaultdict(Decimal)
for s in wk.values():
    for a, v in s['tb'].items():
        add[a] += v
X['sum_total'] = sum(v for v in add.values() if v > 0)
own = {k: FF.qty(k) for k in FROMV}
X['fromV'] = {k: (q, ICP[k], ICP[k] - COST[k] if k != V1 else None) for k, q in own.items()}
marg = {V1: ICP[V1] - 1640, V2: ICP[V2] - 2920, V3: ICP[V3] - 2080, K1: ICP[K1] - 95}
X['unreal_rows'] = [(k, own[k], ICP[k], ICP[k] - marg[k], own[k] * marg[k]) for k in own if own[k]]
X['unreal'] = sum(r[4] for r in X['unreal_rows'])
ic_ar = sum(v for s in wk.values() for a, v in s['ar'].items() if a in P and P[a].get('group') == 'Group companies')
ic_ap = -sum(v for s in wk.values() for a, v in s['ap'].items() if 'our supplier' in a)
assert ic_ar == ic_ap, (ic_ar, ic_ap)
SALES_IC_YTD = D(3140000)  # April to November, from the Valves books
X['ic_sales'] = SALES_IC_YTD + X['ic']['net']
rent = (RENT_V + RENT_F) * 9
EL = [('Debtors', -ic_ar), ('Creditors', ic_ap), ('Loan to Trivikram Valves', -4000000), ('Loan from Trivikram Ventures', 4000000), ('Sales', X['ic_sales']), ('Cost of Goods Sold', -X['ic_sales']), ('Rent Income', rent), ('Rent Paid', -rent), ('Interest Income', 240000), ('Interest on Group Loan', -240000),
      ('Investment in Group Companies', -3000000), ('Share Capital', 3000000), ('Stock In Hand', -X['unreal']), ('Cost of Goods Sold', X['unreal'])]
assert not sum(D(v) for _, v in EL)
X['el'] = [(a, D(v)) for a, v in EL]
con = defaultdict(Decimal, add)
for a, v in EL:
    con[a] += D(v)
X['con'] = {a: v for a, v in con.items() if v}
X['con_total'] = sum(v for v in con.values() if v > 0)
PNL = {'Sales', 'Cost of Goods Sold', 'Rent Income', 'Interest Income', 'Rent Paid', 'Interest on Group Loan', 'Bank Interest', 'Salaries', 'Wages and Assembly', 'Office Expenses', 'Transport'}
prof = lambda tb: -sum(v for a, v in tb.items() if a in PNL)
X['profits'] = {**{k: prof(s['tb']) for k, s in wk.items()}, 'con': prof(X['con'])}
X['ic_ar'], X['dn'], X['tv468'] = ic_ar, DN, IC['TV/468']

# ---------------------------------------------------------------- hypercare
X['vr'] = FV.sell(day('Mon 7 Dec 2026'), 'RTV/470', cu(NF), [(V2, 2, ICP[V2])], ret='TV/470')
FF.buy(day('Mon 7 Dec 2026'), 'RTV/470', su(NV), [(V2, 2, ICP[V2])], ret='TV/470')
FV.pay(day('Wed 9 Dec 2026'), su(NH), 2 * g18(RENT_V), BK[NV], [('TVH/R/19', g18(RENT_V)), ('TVH/R/22', g18(RENT_V))])
FH.receive(day('Wed 9 Dec 2026'), cu(NV), 2 * g18(RENT_V), BK[NH], [('TVH/R/19', g18(RENT_V)), ('TVH/R/22', g18(RENT_V))])
FV.receive(day('Thu 10 Dec 2026'), STP, 261370, BK[NV], [('TV/459', 261370)])
END = day('Fri 11 Dec 2026')
for k, f in ALL.items():
    X[k]['end'] = f.snap(END, 'end')

# ================================================================ client files: three Tally books, as they stand, with their mistakes
def tally(f, name, snap, stock, ops, pur, sal, fix, rename):
    """The client's own trial balance: opening stock and purchases, own ledger names, and without our corrections."""
    t = {a: v for a, v in snap['tb'].items() if a not in ('Stock In Hand', 'Cost of Goods Sold', 'Debtors', 'Creditors')}
    for a, v in {**snap['ar'], **{k: v for k, v in snap['ap'].items()}}.items():
        t[a] = t.get(a, D(0)) + v
    if sal:
        t['Opening Stock'], t['Purchases'] = D(ops), D(pur)
    for a, v in fix.items():
        t[a] = t.get(a, D(0)) + D(v)
    t = {rename.get(a, a.replace(' (our customer)', '').replace(' (our supplier)', '')) if a not in rename else rename[a]: v for a, v in t.items() if v}
    assert not sum(t.values()), (name, sum(t.values()))
    tot = sum(v for v in t.values() if v > 0)
    rows = [[f'#{name}: Tally trial balance, 1 April to 30 November 2026'], [], ['#Ledger', 'Debit', 'Credit']] + [[a, v if v > 0 else '', -v if v < 0 else ''] for a, v in t.items()] + [['#Total', tot, tot]]
    return rows, tot


RH = {'Loan to Trivikram Valves': 'TVPL Loan A/c', 'Interest Receivable': 'Int. Recble TVPL', 'Reserves till March': 'P&L A/c', 'Output Tax CGST': 'CGST Payable', 'Output Tax SGST': 'SGST Payable', 'Output Tax IGST': 'IGST Payable', cu(NV): 'Trivikram Valves P Ltd', cu(NF): 'TFS Baroda'}
RV = {'Loan from Trivikram Ventures': 'Unsecured Loan - Ventures', 'Reserves till March': 'Reserves & Surplus', cu(NF): 'Flow Systems', su(NH): 'Ventures (Rent)', 'Rent Paid': 'Factory Rent', 'Bank Interest': 'Bank Int & Charges', 'Wages and Assembly': 'Wages', 'Office Expenses': 'Misc Expenses'}
RF = {'Reserves till March': 'Profit & Loss A/c', su(NV): 'Trivikram Valves', su(NH): 'Rent Payable', 'Bank Interest': 'CC Interest', 'Office Expenses': 'Office Exp', 'Transport': 'Freight & Cartage', 'Rent Paid': 'Office Rent'}
# what is missing in each book: Valves has no interest, no November rent and no debit note of October. Flow Systems has not entered TV/468
FIXV = {cu(NF): DN, 'Sales': -D(24600), 'Output Tax IGST': -D(4428), 'Interest on Group Loan': -240000, 'Interest Payable': 240000, su(NH): g18(RENT_V), 'Rent Paid': -RENT_V, 'Input Tax CGST': -RENT_V * 9 / 100, 'Input Tax SGST': -RENT_V * 9 / 100}
FIXF = {su(NV): IC['TV/468'], 'Purchases': -73000, 'Input Tax IGST': -13140}
tH, X['tallyH'] = tally(FH, NH, X['H']['open'], 0, 0, 0, 0, {}, RH)
tV, X['tallyV'] = tally(FV, NV, X['V']['open'], X['V']['stock'], OPV, PUV, SAV, FIXV, RV)
tF, X['tallyF'] = tally(FF, NF, X['F']['open'], X['F']['stock'], OPF, PUF, SAF, FIXF, RF)
stk = lambda n, L: [[f'#{n}: stock on 30 November 2026, counted'], [], ['#Item', 'Quantity', 'Rate', 'Value']] + [[k, q, r, q * r] for k, q, r in L] + [['#Total', '', '', sum(q * r for _, q, r in L)]]
sV = stk(NV, [(V1, 160, 1640), (V2, 74, 2920), (V3, 96, 2080), (K1, 420, 95)])
sF = stk(NF, [(k, q - (20 if k == V2 else 0), ICP[k]) for k, q in FROMV.items()] + [(U1, 14, 12400), (U2, 6, 17300)])
bills = [['#Open bills, all three books, 30 November 2026'], [], ['#Book', 'Date', 'Bill', 'Party', 'Amount', 'Days', '']]
for n, f, skip in ((NH, FH, ()), (NV, FV, ('TVH/R/22',)), (NF, FF, ('TV/468',))):
    for o in f.ops:
        if o['op'] == 'open_bills':
            for r in o['rows']:
                if o['kind'] == 'S' and r[1] in skip:
                    continue
                a = r[3] + (DN if (n, o['kind'], r[1]) == (NV, 'C', 'TV/441') else 0)
                bills.append([AB[n], f'{r[0]:%d-%b-%Y}', r[1], r[2].replace(' (our customer)', '').replace(' (our supplier)', ''), a, r[4], 'they owe' if o['kind'] == 'C' else 'we owe'])
ptab = party_sheet({k: v for k, v in P.items() if 'our' not in k}) + [[], ['#Our three companies']] + [[n, AB[n], PLACE[n][1], PLACE[n][0], PLACE[n][2], gstin(STATES[PLACE[n][0]], PANS[n])] for n in (NH, NV, NF)]
pr_ = [['#Prices from Valves to Flow Systems'], [], ['#Item', 'Price to Flow Systems', 'Price to others']] + [[k, v, I[k]['price']] for k, v in ICP.items()]
sheet(os.path.join(OUT, 'Tally - Ventures.xlsx'), {'Trial Balance': tH})
sheet(os.path.join(OUT, 'Tally - Valves.xlsx'), {'Trial Balance': tV, 'Stock': sV})
sheet(os.path.join(OUT, 'Tally - Flow Systems.xlsx'), {'Trial Balance': tF, 'Stock': sF})
sheet(os.path.join(OUT, 'Bills parties prices.xlsx'), {'Bills': bills, 'Parties': ptab, 'Group prices': pr_})
for nm_, r in (('ventures-trial-balance', tH), ('valves-trial-balance', tV), ('valves-stock', sV), ('flow-trial-balance', tF), ('flow-stock', sF), ('open-bills', bills), ('parties', ptab), ('group-prices', pr_)):
    write_csv(os.path.join(OUT, f'imp-24-{nm_}.csv'), plain(r))

if __name__ == '__main__':
    print({k: str(v) if isinstance(v, Decimal) else v for k, v in X.items() if k not in ALL and not (isinstance(v, dict) and 'avg' in v)})
    n = {k: X[k] for k in ('sum_total', 'con_total', 'unreal', 'ic_ar', 'ic_sales', 'tallyH', 'tallyV', 'tallyF')}
    n.update({f'{k} total': X[k]['total'] for k in ('v1', 'vp', 'ic', 'f1', 'f2', 'vr')})
    for k in ALL:
        n.update({f'{k} stock': X[k].get('stock', X[k]['open']['total'])})
        for s in ('open', 'week', 'end'):
            n.update({f'{k} {s} total': X[k][s]['total'], **({f'{k} {s} {a}': abs(v) for a, v in X[k][s]['tb'].items()} if s != 'end' else {})})
    n.update({f'con {a}': abs(v) for a, v in X['con'].items()})
    check_notes(('imp-24-trivikram-coach-notes.md', n), ('imp-24-trivikram-client-pack.md', {}))
