"""Build the client files and the expected numbers for IMP-14 Vidyankur Public School.

School fees: structures, instalments, sibling discount, free seats, late fees, and a clerk's register.
All children, parents, schools and figures are fictional practice data.
Run: python3 imp-14-build.py            (writes files/ and prints the expected numbers)
"""
import os
import random
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'scripts'))
from caselib import *  # noqa: E402,F403

OUT = outdir()
X = {}
random.seed(14)
MH = 'Maharashtra'
TUI, ACT, CMP, LAB, BUS, LATE = 'Tuition Fee', 'Activity Fee', 'Computer Fee', 'Lab Fee', 'Bus Fee', 'Late Fee'
FEE = {5: {TUI: 9000, ACT: 1200, CMP: 800}, 8: {TUI: 10500, ACT: 1200, CMP: 800}, 10: {TUI: 12500, ACT: 1200, LAB: 1500}}  # per term
ZONE = {1: 2400, 2: 3300, 3: 4200}
OFF = {'General': 0, 'Sibling': 10, 'Staff': 50, 'RTE': 100}  # percent off tuition. RTE pays nothing at all
BOYS = 'Aarav Vihaan Arjun Reyansh Atharv Kabir Ishaan Soham Rudra Zaid Advait Yash Parth Ayaan Omkar Tejas'.split()
GIRLS = 'Anaya Diya Saanvi Myra Aaradhya Ira Kiara Riya Swara Zoya Avani Prisha Gauri Mahi Tanvi Isha'.split()
SUR = 'Shinde Jadhav Pawar Mane Kadam Nikam Salunkhe Bhosle Gaikwad Shaikh Kamble Thorat Yadav Lohar Deshpande Mulla Sawant Phalke Mohite Ghorpade'.split()
ST = []  # adm no, name, class, category, zone, sibling of
used = set()


def name(sur):
    while True:
        n = f'{random.choice(BOYS + GIRLS)} {sur}'
        if n not in used:
            used.add(n)
            return n


for cl, base in ((10, 180), (8, 260), (5, 340)):
    for i in range(20):
        ST.append(dict(adm=f'V{base + i}', cls=cl, sur=SUR[i], cat='General', zone=[0, 1, 0, 2, 0, 3, 1, 0, 2, 0][(i + cl) % 10], sib=''))
S = {s['adm']: s for s in ST}
for s in ST:
    s['name'] = name(s['sur'])
for kid, elder in (('V263', 'V183'), ('V266', 'V186'), ('V271', 'V191'), ('V344', 'V264'), ('V349', 'V269'), ('V352', 'V272')):
    S[kid].update(cat='Sibling', sib=elder, zone=S[elder]['zone'])
for a in ('V188', 'V356'):
    S[a].update(cat='Staff', zone=0)
for a in ('V262', 'V268', 'V275', 'V278', 'V341', 'V346', 'V350', 'V355', 'V358'):
    S[a].update(cat='RTE', zone=0)
S['V340']['name'] = 'Aarav Shinde'
S['V260']['name'] = 'Aarav Shinde'  # two children, one name
LEFT = 'V273'  # left school on 3 October
S[LEFT].update(name='Tanuja Lohar', zone=0)
KEY = {s['adm']: f"{s['name']} ({s['adm']})" for s in ST}


def fee(s, bus=True):
    """Fee items for one term."""
    if s['cat'] == 'RTE':
        return []
    f = [(k, D(v) * (100 - (OFF[s['cat']] if k == TUI else 0)) / 100) for k, v in FEE[s['cls']].items()]
    return f + ([(BUS, D(ZONE[s['zone']]))] if bus and s['zone'] else [])


term = lambda s, bus=True: sum(v for _, v in fee(s, bus))
fi = lambda n: item(n, '999210', 0, 'Nos', False, income='School Fees' if n != BUS else 'Bus Fees', kw={'is_nil_exempt': 0})
I = {n: fi(n) for n in (TUI, ACT, CMP, LAB, BUS)}
I[LATE] = item(LATE, '999210', 0, 'Nos', False, income='Late Fees')
ZP = 'Zilla Parishad Satara'
P = {KEY[s['adm']]: party('C', MH, 'Satara', '415001', typ='Individual', group='Student', student=s) for s in ST}
P[ZP] = party('C', MH, 'Satara', '415001', group='Government', typ='Company')
BANK, CASH = 'Bank of Maharashtra', 'Cash'
ACC = {BANK: ('Bank Accounts', 'Bank'), 'Furniture and Computers': ('Fixed Assets', ''), 'School Buses': ('Fixed Assets', ''), 'Caution Money': ('Current Liabilities', ''), 'School Fund': ('Equity', 'Equity'), 'Salaries Payable': ('Current Liabilities', ''),
       'School Fees': ('Direct Income', ''), 'Bus Fees': ('Direct Income', ''), 'Late Fees': ('Direct Income', ''), 'RTE Grant': ('Direct Income', ''), 'Teacher Salaries': ('Indirect Expenses', ''), 'Bus Running Cost': ('Indirect Expenses', ''), 'School Running Cost': ('Indirect Expenses', '')}
F = Firm('Vidyankur Public School', 'VPS', MH, 'Satara', '415001', 'Survey 42, Godoli', I, P, ACC)
CUT = day('Mon 30 Nov 2026')
T1, T2 = date(2026, 6, 10), date(2026, 10, 10)

# ---------------------------------------------------------------- who still owes on 30 November
pay = [s for s in ST if s['cat'] != 'RTE' and s['adm'] != LEFT]
DUE = {}  # adm -> [(term, amount)]
half = {'V184': 1, 'V193': 2, 'V198': 1, 'V265': 1, 'V276': 1, 'V342': 1, 'V347': 1, 'V357': 2}
for a, n in half.items():
    DUE[a] = ([('T1', term(S[a]))] if n == 2 else []) + [('T2', term(S[a]))]
DUE['V187'] = [('T2', D(5000))]
DUE['V260'] = [('T2', term(S['V260']))]
DUE['V340'] = [('T2', D(4000))]
BOUNCED = 'V197'
DUE[BOUNCED] = [('T2', term(S[BOUNCED]))]  # his cheque came back, the register still says paid
ADV = {'V181': term(S['V181']), 'V351': term(S['V351'])}  # paid the whole year in June
rows = [({'T1': T1, 'T2': T2}[t], f'{t}/{a}', KEY[a], v) for a, l in DUE.items() for t, v in l]
F.open_bills('C', rows)
X['due_open'], X['adv'] = sum(r[3] for r in rows), sum(ADV.values())
BS = [(BANK, 1184600), (CASH, 21350), ('Furniture and Computers', 640000), ('School Buses', 1850000), ('Caution Money', -60000), ('Salaries Payable', -312000)]
billed = sum(term(s, False) for s in ST if s['cat'] != 'RTE') * 2 - term(S[LEFT], False) - 5000  # two elder children got the discount as well
busb = sum(D(ZONE[s['zone']]) for s in ST if s['zone'] and s['cat'] != 'RTE') * 2
X['fees_ytd'], X['bus_ytd'] = billed, busb
PL = [('School Fees', -billed), ('Bus Fees', -busb), ('Late Fees', -7400), ('Teacher Salaries', 756000), ('Bus Running Cost', 148500), ('School Running Cost', 186200)]
F.open_rest(CUT, BS + [('Debtors', -v, KEY[a]) for a, v in ADV.items()] + PL, plug='School Fund')
X['open'] = F.snap(CUT, 'open')
X['fund'] = -X['open']['tb']['School Fund']

# ---------------------------------------------------------------- term 3: billed on Tuesday, due on 10 December
TUE, WED, THU, FRI, SAT = [day(x) for x in ('Tue 1 Dec 2026', 'Wed 2 Dec 2026', 'Thu 3 Dec 2026', 'Fri 4 Dec 2026', 'Sat 5 Dec 2026')]
lines = []
for s in pay:
    k, b = KEY[s['adm']], D(ZONE[s['zone']]) if s['zone'] else D(0)
    lines += [('Debtors', term(s), k), ('School Fees', -term(s, False))] + ([('Bus Fees', -b)] if b else [])
F.custom('term 3 fees', TUE, lines)
cnt = lambda c, t: len([s for s in pay if s['cls'] == c and s['cat'] == t])
X['groups'] = {(c, t): (cnt(c, t), sum(v for _, v in fee(dict(cls=c, cat=t, zone=0)))) for c in (5, 8, 10) for t in ('General', 'Sibling', 'Staff') if cnt(c, t)}
X['bus'] = {z: (len([s for s in pay if s['zone'] == z]), D(ZONE[z])) for z in (1, 2, 3)}
X['t3_fee'], X['t3_bus'] = sum(n * v for n, v in X['groups'].values()), sum(n * v for n, v in X['bus'].values())
X['t3'], X['t3_n'] = X['t3_fee'] + X['t3_bus'], len(pay)
assert X['t3'] == sum(term(s) for s in pay)
for a, v in ADV.items():
    F.custom('match advance', TUE, party=KEY[a], amount=v)
REC = []  # (day, adm, amount, how)


def got(d, a, amt, acct, what=''):
    F.receive(d, KEY[a], amt, acct)
    REC.append((d, a, D(amt), acct))


for a in ('V180', 'V189', 'V261', 'V267', 'V343', 'V348'):
    got(WED, a, term(S[a]), BANK)
got(WED, 'V187', 5000, CASH)
got(THU, 'V260', term(S['V260']), BANK)
F.sell(FRI, 'LF1', KEY['V193'], [(LATE, 1, 500)])
got(FRI, 'V193', 2 * term(S['V193']) + 500, BANK)
got(FRI, 'V352', term(S['V352']), CASH)
RTE_N = len([s for s in ST if s['cat'] == 'RTE'])
F.sell(SAT, 'RTE claim', ZP, [(TUI, RTE_N, 8835, {'acct': 'RTE Grant'})])
F.journal(SAT, 'November salaries', [('Salaries Payable', 312000), (BANK, -312000)])
X['week'] = F.snap(SAT, 'week')
X['collected'] = sum(r[2] for r in REC)
X['rte'] = D(RTE_N * 8835)

# ---------------------------------------------------------------- hypercare
F.journal(day('Tue 8 Dec 2026'), 'Second child discount', [('School Fees', 900), ('Debtors', -900, KEY['V359'])])
got(day('Wed 9 Dec 2026'), 'V184', term(S['V184']), CASH)
F.journal(day('Thu 10 Dec 2026'), 'Diesel', [('Bus Running Cost', 18600), (BANK, -18600)])
END = day('Fri 11 Dec 2026')
X['end'] = F.snap(END, 'end')
X['v359'] = X['end']['ar'][KEY['V359']]
X['old_dues'] = X['due_open'] - 5000 - term(S['V260']) - 2 * term(S['V193']) - term(S['V184'])
X['by_class'] = {c: sum(v for k, v in X['end']['ar'].items() if k != ZP and P[k]['student']['cls'] == c and v > 0) for c in (5, 8, 10)}
X['parents_owe'] = sum(v for k, v in X['end']['ar'].items() if k != ZP)

# ================================================================ the clerk's register
hdr = ['#Adm No', 'Name', 'Class', 'Category', 'Brother/Sister', 'Bus Zone', 'Term fee', 'T1 paid', 'T2 paid', 'Balance']
reg, typed, last3 = [], D(0), D(0)
BOTH = {'V183': 'V263', 'V186': 'V266'}  # the elder child got the discount too
for i, s in enumerate(ST):
    t = term(s)
    if s['adm'] in BOTH:
        t -= D(FEE[10][TUI]) / 10
    owed = dict(DUE.get(s['adm'], []))
    p1 = t - owed.get('T1', 0) if s['cat'] != 'RTE' else 0
    p2 = t - owed.get('T2', 0) if s['cat'] != 'RTE' else 0
    if s['adm'] == BOUNCED:
        p2 = t
    if s['adm'] == LEFT:
        p1, p2 = t, 0
    if s['adm'] in ADV:
        p2 = t + ADV[s['adm']]
    b = 2 * t - p1 - p2
    typed += b
    if i >= len(ST) - 3:
        last3 += b
    cat = {'General': ['', 'Gen', 'General'][i % 3], 'Sibling': ['Sibling', 'sib 10%'][i % 2], 'Staff': 'Staff ward', 'RTE': ['RTE', 'R.T.E.', '25%'][i % 3]}[s['cat']]
    note = S[s['sib']]['name'] if s['sib'] else ''
    c = {5: ['V', '5th', 'Std 5'], 8: ['VIII', '8th', 'Std 8'], 10: ['X', '10th', 'Std 10']}[s['cls']][i % 3]
    show_t = f'{inr(t)}/-' if s['adm'] == 'V194' else t
    reg.append([s['adm'], s['name'], c, cat, note, s['zone'] or '', show_t if s['cat'] != 'RTE' else 0, p1, p2, b])
# plant: a balance in the last rows, so that the clerk's short SUM matters
X['reg_all'] = typed
X['reg_shown'] = typed - last3
X['last3'] = last3
assert X['reg_all'] == X['due_open'] - X['adv'] - term(S[BOUNCED]) + term(S[LEFT])
head = [['#Vidyankur Public School, Satara'], ['Fee register 2026-27, classes V, VIII and X. As on 30 Nov 2026'], [], hdr]
out = head + reg + [[], ['#', '', '', '', '', '', '', '', 'Total balance', X['reg_shown']]]
fees = [['#Fee card 2026-27 (one term, three terms a year)'], [], ['#Fee', 'Class V', 'Class VIII', 'Class X']] + [[k, FEE[5].get(k, ''), FEE[8].get(k, ''), FEE[10].get(k, '')] for k in (TUI, ACT, CMP, LAB)]
fees += [[], ['#Bus, one term'], ['Zone 1, up to 3 km', ZONE[1]], ['Zone 2, up to 8 km', ZONE[2]], ['Zone 3, above 8 km', ZONE[3]], [], ['Second child: 10% off tuition'], ['Children of staff: 50% off tuition'], ['Late fee: Rs 500 for a term, once it is more than 60 days late'], ['Due dates: 10 June, 10 October, 10 December']]
bal = [['#Balances on 30 Nov 2026 (Mr Gaikwad)'], [], ['#Account', 'Amount', 'Side']] + [[a, abs(D(v)), 'Dr' if v > 0 else 'Cr'] for a, v in BS + PL]
sheet(os.path.join(OUT, 'Fee register 2026-27.xlsx'), {'Register': out, 'Fee card': fees})
sheet(os.path.join(OUT, 'Balances 30 Nov.xlsx'), {'Balances': bal})
write_csv(os.path.join(OUT, 'imp-14-fee-register.csv'), plain(out))
write_csv(os.path.join(OUT, 'imp-14-fee-card-and-balances.csv'), plain(fees) + [[]] + plain(bal))

if __name__ == '__main__':
    print({k: str(v) if isinstance(v, Decimal) else v for k, v in X.items() if k not in ('open', 'week', 'end')})
    n = {k: X[k] for k in ('due_open', 'adv', 'fund', 't3_fee', 't3_bus', 't3', 'rte', 'v359', 'old_dues', 'parents_owe', 'reg_all', 'reg_shown', 'last3', 'fees_ytd', 'bus_ytd')}
    for s in ('open', 'week', 'end'):
        n[s + ' total'] = X[s]['total']
        n.update({f'{s} {a}': abs(v) for a, v in X[s]['tb'].items()})
    n.update({f'due {r[1]}': r[3] for r in rows})
    n.update({f'grp {k}': v[1] for k, v in X['groups'].items()})
    check_notes(("imp-14-vidyankur-coach-notes.md", n), ("imp-14-vidyankur-client-pack.md", {}))
