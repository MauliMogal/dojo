"""Build the client files and the expected numbers for IMP-38 Suryadhara Solar EPC.

Rooftops: many small projects, a subsidy that goes to the customer, stage payments, and money that is disputed.
All companies, people, GSTINs, subsidy amounts, rates and figures are fictional practice data.
Run: python3 imp-38-build.py            (writes files/ and prints the expected numbers)
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'scripts'))
from caselib import *  # noqa: E402,F403
from datetime import timedelta  # noqa: E402

OUT = outdir()
X = {}
RJ, GJ, HR = 'Rajasthan', 'Gujarat', 'Haryana'
d_ = lambda t: datetime.strptime(t, '%d %b %Y').date()
H1, H2, H3, H4, HOT, SCH, WAR = 'Mahendra Shekhawat', 'Kamla Meena', 'Dr Sunil Mathur', 'Pushpa Kumawat', 'Amerika Garden Hotel', 'Sanganerika Public School', 'Bagruka Cold Storage'
PAN_, INV_, STR, INS = 'Suryakiranika Modules Ltd', 'Vidyutparika Inverters', 'Lohagarhika Structures', 'Ramkishor Fitting Team'
P = {H1: party('C', RJ, 'Jaipur', '302012', typ='Individual', group='Home'), H2: party('C', RJ, 'Chomu', '303702', typ='Individual', group='Home'), H3: party('C', RJ, 'Jaipur', '302017', typ='Individual', group='Home'), H4: party('C', RJ, 'Bassi', '303301', typ='Individual', group='Home'),
     HOT: party('C', RJ, 'Jaipur', '302028', 'AAJFA5520N', group='Business'), SCH: party('C', RJ, 'Jaipur', '302029', 'AAETS3318K', group='Business'), WAR: party('C', RJ, 'Bagru', '303007', 'AAMCB8809D', group='Business'),
     PAN_: party('S', GJ, 'Ahmedabad', '382170', 'AAFCS6604R'), INV_: party('S', HR, 'Gurugram', '122050', 'AADCV9912J'), STR: party('S', RJ, 'Jaipur', '302013', 'ABKFL2277T'), INS: party('S', RJ, 'Jaipur', '302020')}
MOD, IV5, I50, FRM, CAB, NET = 'Solar Module 540 W', 'Inverter 5 kW', 'Inverter 50 kW', 'Roof Structure per kW', 'DC Cable 4 sq mm', 'Net Meter Box'
SYS, FIT = 'Rooftop Plant, supply', 'Rooftop Plant, installation'
FT, AMC = 'Fitting Work', 'Yearly Service'
I = {MOD: item(MOD, '85414300', 5, 'Nos', group='Material'), IV5: item(IV5, '85044090', 5, 'Nos', group='Material', serial=0), I50: item(I50, '85044090', 5, 'Nos', group='Material'), FRM: item(FRM, '73089090', 18, 'Nos', group='Material'), CAB: item(CAB, '85444999', 18, 'Meter', group='Material'), NET: item(NET, '85365090', 18, 'Nos', group='Material'),
     SYS: item(SYS, '85414300', 5, 'Nos', False, group='Plants', income='Plant Sales'), FIT: item(FIT, '995442', 18, 'Nos', False, group='Plants', income='Installation Income'), FT: item(FT, '995442', 18, 'Nos', False, expense='Fitting Teams'), AMC: item(AMC, '998719', 18, 'Nos', False, group='Plants', income='Service Income')}
STO, VAN, BANK, USED = 'Stores', 'Van', 'Dravyavatika Bank CC', 'Site Material Used'
ACC = {BANK: ('Bank Accounts', 'Bank'), 'Vans and Tools': ('Fixed Assets', ''), 'Deposits': ('Loans and Advances (Assets)', ''), 'Capital: Ritu Rathore': ('Equity', 'Equity'), 'Van Loan': ('Loans (Liabilities)', ''), 'Plant Sales': ('Direct Income', 'Income Account'), 'Installation Income': ('Direct Income', 'Income Account'), 'Service Income': ('Direct Income', 'Income Account'),
       USED: ('Direct Expenses', ''), 'Fitting Teams': ('Direct Expenses', ''), 'Permits and Meter Fees': ('Direct Expenses', ''), 'Salaries': ('Indirect Expenses', ''), 'Marketing': ('Indirect Expenses', ''), 'Office Expenses': ('Indirect Expenses', ''), 'Doubtful Customers': ('Indirect Expenses', '')}
F = Firm('Suryadhara Solar EPC', 'SSE', RJ, 'Jaipur', '302006', '7 Chandpole Yard', I, P, ACC, pan='AAQFS7743G', wh=STO, whs=[VAN], income='Plant Sales')
CUT = day('Mon 30 Nov 2026')
pr = lambda p: {'project': p}
PJ = {'R-118': (H1, 5, 285000), 'R-121': (H2, 3, 178000), 'R-124': (H3, 5, 292000), 'R-126': (H4, 3, 176000), 'C-31': (HOT, 50, 2250000), 'C-33': (SCH, 40, 1860000), 'C-29': (WAR, 60, 2640000)}
SUB = {3: 78000, 5: 78000}

# ---------------------------------------------------------------- opening
AR = [(d_('6 Oct 2026'), 'SSE/R/118', H1, D(78000), 45), (d_('28 Oct 2026'), 'SSE/R/121', H2, D(53400), 30), (d_('3 Aug 2026'), 'SSE/C/29', WAR, D(528000), 30), (d_('19 Nov 2026'), 'SSE/C/31A', HOT, D(945000), 15)]
AP = [(d_('9 Nov 2026'), 'SKM/4471', PAN_, D(1186500), 30), (d_('17 Nov 2026'), 'VPI/882', INV_, D(338100), 30), (d_('24 Nov 2026'), 'LGS/214', STR, D(94400), 21)]
F.open_bills('C', AR)
F.open_bills('S', AP)
X['stock'] = F.open_stock(CUT, [(MOD, 214, 7900), (IV5, 7, 31500), (I50, 1, 186000), (FRM, 96, 3150), (CAB, 1850, 42), (NET, 11, 3600)])
BS = [(BANK, -812400), ('Cash', 16200), ('Vans and Tools', 1940000), ('Deposits', 180000), ('Input Tax CGST', 24300), ('Input Tax SGST', 24300), ('Input Tax IGST', 61800), ('Output Tax CGST', -43800), ('Output Tax SGST', -43800), ('Van Loan', -460000), ('Debtors', -88000, H3), ('Debtors', -35200, H4), ('Debtors', -558000, SCH)]
PLP = {'C-29': [('Plant Sales', -1848000), ('Installation Income', -792000), (USED, 1702000), ('Fitting Teams', 188000), ('Permits and Meter Fees', 24000)], 'C-31': [('Plant Sales', -900000), (USED, 612000), ('Permits and Meter Fees', 18000)]}
PL = [(a, v, None, pr(p)) for p, r in PLP.items() for a, v in r] + [('Plant Sales', -8640000), ('Installation Income', -3704000), ('Service Income', -186000), (USED, 7914000), ('Fitting Teams', 1026000), ('Permits and Meter Fees', 148000), ('Salaries', 1684000), ('Marketing', 412000), ('Office Expenses', 196500)]
X['profit'] = -sum(D(l[1]) for l in PL)
X['capital'] = -F.open_rest(CUT, BS + PL, plug='Capital: Ritu Rathore')
X['open'] = F.snap(CUT, 'open')

# ---------------------------------------------------------------- week 1
TUE, WED, THU, FRI, SAT = [day(x) for x in ('Tue 1 Dec 2026', 'Wed 2 Dec 2026', 'Thu 3 Dec 2026', 'Fri 4 Dec 2026', 'Sat 5 Dec 2026')]


def use(d, p, l):
    return F.issue(d, l, USED, wh=STO, name=f'Used {p}', dim=pr(p))


def plant(d, name, p, stage=1):
    """A plant is one supply line and one installation line: 70 to 30 of the value."""
    who, kw, val = PJ[p]
    v = D(val) * stage
    return F.sell(d, name, who, [(SYS, 1, v * 70 / 100, pr(p)), (FIT, 1, v * 30 / 100, pr(p))])


X['u124'] = use(TUE, 'R-124', [(MOD, 10), (IV5, 1), (FRM, 5), (CAB, 60), (NET, 1)])
X['p1'] = F.buy(TUE, 'SKM/4530', PAN_, [(MOD, 180, 7750)])
X['s1'] = plant(WED, 'SSE/R/124', 'R-124')
X['f1'] = F.buy(WED, 'RK/77', INS, [(FT, 1, 14000, pr('R-124')), (FT, 1, 9000, pr('R-126'))], tax=False)
F.receive(THU, HOT, 945000, BANK, [('SSE/C/31A', 945000)])
X['u31'] = use(THU, 'C-31', [(MOD, 93), (I50, 1), (FRM, 50), (CAB, 600), (NET, 1)])
X['u126'] = use(FRI, 'R-126', [(MOD, 6), (IV5, 1), (FRM, 3), (CAB, 45), (NET, 1)])
X['s2'] = F.sell(SAT, 'SSE/C/31B', HOT, [(SYS, 1, 675000, pr('C-31')), (FIT, 1, 540000, pr('C-31'))])
F.pay(SAT, INV_, 338100, BANK, [('VPI/882', 338100)])
F.receive(SAT, H1, 78000, BANK, [('SSE/R/118', 78000)])
X['week'] = F.snap(SAT, 'week')

# ---------------------------------------------------------------- hypercare
X['s3'] = plant(day('Mon 7 Dec 2026'), 'SSE/R/126', 'R-126')
X['a126'] = X['s3']['total'] - 35200 - 78000
F.receive(day('Tue 8 Dec 2026'), H4, X['a126'], BANK, [('SSE/R/126', X['a126'])])
F.receive(day('Wed 9 Dec 2026'), WAR, 396000, BANK, [('SSE/C/29', 396000)])
X['amc'] = F.sell(day('Thu 10 Dec 2026'), 'SSE/S/61', HOT, [(AMC, 1, 45000, pr('C-31'))])
END = day('Fri 11 Dec 2026')
X['end'] = F.snap(END, 'end')
X['proj'] = {}
for p, v in F.by('project', CUT, END).items():
    inc = -sum((v.get(a, D(0)) for a in ('Plant Sales', 'Installation Income', 'Service Income')), D(0))
    cost = sum((a for k, a in v.items() if k not in ('Plant Sales', 'Installation Income', 'Service Income')), D(0))
    X['proj'][p] = (inc, cost, inc - cost)

# ================================================================ client files
ps = [['#Projects (Ritu\'s sheet)'], [], ['#No', 'Customer', 'Size kW', 'Value without GST', 'Stage', 'Paid so far', 'Subsidy Rs', 'Portal status']] + [
    ['R-118', H1, 5, 285000, 'Running since 30 Sep', 'all but 78000', 78000, 'Paid to customer 27 Nov'], ['R-121', H2, 3, 178000, 'Running since 20 Oct', 'all but 53400', 78000, 'Inspection open'], ['R-124', H3, 5, 292000, 'Material on 1 Dec', 88000, 78000, 'Applied'], ['R-126', H4, 3, 176000, 'Material on 4 Dec', 35200, 78000, 'Applied'],
    ['C-29', WAR, 60, 2640000, 'Running since July. Customer says 52 kW, not 60', 'all but 528000', '', ''], ['C-31', HOT, 50, 2250000, '40% billed. Material on 3 Dec', 'nothing', '', ''], ['C-33', SCH, 40, 1860000, 'Order signed 20 Nov', 558000, '', ''], ['R-124', 'Dr. S. Mathur', 5, 292000, 'same roof, old line', '', '', '']]
cs = [['#Stages for business customers'], [], ['#Stage', 'Percent'], ['Order', 30], ['Structure on the roof', 10], ['Material on the roof', 54], ['Running, papers signed', 6], [], ['Homes: 20 to 30% before, the rest when it runs. The subsidy comes to the customer, not to us.']]
st = [['#Stock on 30 November 2026'], [], ['#Item', 'Quantity', 'Unit', 'Rate', 'Value']]
for o in F.ops:
    if o['op'] == 'open_stock':
        st += [[l[0], l[1], I[l[0]]['uom'], l[2], D(l[1]) * D(l[2])] for l in o['lines']]
st.append(['#Total', '', '', '', X['stock']])
agg = {}
for l in PL:
    agg[l[0]] = agg.get(l[0], 0) + D(l[1])
adv = -sum(D(l[1]) for l in BS if l[0] == 'Debtors')
tl = [('Sundry Debtors', sum(r[3] for r in AR)), ('Advances from Customers', -adv), ('Sundry Creditors', -sum(r[3] for r in AP)), ('Closing Stock', X['stock'])] + [l[:2] for l in BS if l[0] != 'Debtors'] + list(agg.items()) + [('Capital: Ritu Rathore', -X['capital'])]
assert not sum(D(v) for _, v in tl)
X['tally_total'], X['adv'] = sum(D(v) for _, v in tl if v > 0), adv
tal = [['#Suryadhara Solar EPC: Tally trial balance, 1 April to 30 November 2026'], [], ['#Ledger', 'Debit', 'Credit']] + [[a, v if v > 0 else '', -v if v < 0 else ''] for a, v in tl] + [['#Total', X['tally_total'], X['tally_total']]]
bl = [['#Open bills'], [], ['#Date', 'Bill', 'Name', 'Amount', 'Days', '']] + [[f'{d:%d-%b-%Y}', b, n, a, c, 'they owe'] for d, b, n, a, c in AR] + [['', 'advance', l[2], l[1], '', 'they paid'] for l in BS if l[0] == 'Debtors'] + [[f'{d:%d-%b-%Y}', b, n, a, c, 'we owe'] for d, b, n, a, c in AP]
pq = [['#Cost and income of the two big projects till 30 November'], [], ['#', *PLP]] + [[a, *[abs(dict(PLP[p]).get(a, 0)) or '' for p in PLP]] for a in ('Plant Sales', 'Installation Income', USED, 'Fitting Teams', 'Permits and Meter Fees')]
sheet(os.path.join(OUT, 'Tally 30 November.xlsx'), {'Trial Balance': tal, 'Open bills': bl, 'Stock': st, 'Parties': party_sheet(P)})
sheet(os.path.join(OUT, 'Projects.xlsx'), {'Projects': ps, 'Stages': cs, 'Big projects': pq})
for nm_, r in (('tally-trial-balance', tal), ('open-bills', bl), ('stock', st), ('parties', party_sheet(P)), ('projects', ps), ('stages', cs), ('big-projects', pq)):
    write_csv(os.path.join(OUT, f'imp-38-{nm_}.csv'), plain(r))

if __name__ == '__main__':
    print({k: str(v) if isinstance(v, Decimal) else v for k, v in X.items() if k not in ('open', 'week', 'end') and not (isinstance(v, dict) and 'avg' in v)})
    print({k: str(X[k]['total']) for k in ('s1', 's2', 's3', 'p1', 'f1', 'amc')})
    n = {k: X[k] for k in ('stock', 'profit', 'capital', 'tally_total', 'adv', 'u124', 'u31', 'u126', 'a126')}
    n.update({f'{k} total': X[k]['total'] for k in ('s1', 's2', 's3', 'p1', 'f1', 'amc')})
    for s in ('open', 'week', 'end'):
        n.update(nums(s, X[s]))
    check_notes(('imp-38-suryadhara-coach-notes.md', n), ('imp-38-suryadhara-client-pack.md', {}))
