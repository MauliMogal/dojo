"""Build the client files and the expected numbers for IMP-19 Dentiva Dental Clinics.

Three clinics: visits, doctors with a share, consumables, instalments, leave. All patients, doctors, companies and figures are fictional practice data.
Run: python3 imp-19-build.py            (writes files/ and prints the expected numbers)
"""
import os
import random
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'scripts'))
from caselib import *  # noqa: E402,F403

OUT = outdir()
X = {}
rnd = random.Random(1919)
KA = 'Karnataka'
IND, JAY, WHI = 'Indiranagar', 'Jayanagar', 'Whitefield'
CL = [IND, JAY, WHI]
# treatment: (SAC, GST, fee)
CONS, SCAL, FILL, RCT, CRN, EXT, BRA, WHT = 'Consultation', 'Scaling and Polishing', 'Filling', 'Root Canal', 'Crown Zirconia', 'Extraction', 'Braces Instalment', 'Teeth Whitening'
TR = {CONS: ('999312', 0, 500), SCAL: ('999312', 0, 1500), FILL: ('999312', 0, 1800), RCT: ('999312', 0, 6500), CRN: ('999312', 0, 12000), EXT: ('999312', 0, 2200), BRA: ('999312', 0, 5800), WHT: ('999722', 18, 9000)}
KIT, PASTE = 'Brush Kit Dantasukhi', 'Toothpaste Sensitive 100 g'
RETAIL = {KIT: ('96032100', 5, 118, 252), PASTE: ('33061020', 5, 84, 168)}
GLO, ANA, COM, CEM, SUC = 'Gloves Box of 100', 'Anaesthetic Cartridge Box', 'Composite Syringe', 'Dental Cement', 'Suction Tips Pack'
USE = {GLO: ('40151200', 5, 300), ANA: ('30049099', 5, 760), COM: ('30064000', 5, 540), CEM: ('30064000', 5, 880), SUC: ('90184900', 5, 160)}
I = {k: item(k, v[0], v[1], 'Nos', False, price=v[2], group='Treatments', kw={} if v[1] else {'is_nil_exempt': 1}) for k, v in TR.items()}
I.update({k: item(k, v[0], v[1], 'Nos', price=v[3], group='Retail') for k, v in RETAIL.items()})
I.update({k: item(k, v[0], v[1], 'Nos', group='Consumables', inel=1, kw={'is_ineligible_for_itc': 1}) for k, v in USE.items()})
I['Lab Work'] = item('Lab Work', '999312', 18, 'Nos', False, expense='Lab Charges', inel=1, kw={'is_ineligible_for_itc': 1})
I['Doctor Fee Share'] = item('Doctor Fee Share', '999312', 0, 'Nos', False, expense='Visiting Doctors')
MEE, ARV, FAT, ROH, KAV = 'Dr Meera Shenoy', 'Dr Arvind Pai', 'Dr Fathima Noor', 'Dr Rohit Gowda', 'Dr Kavitha Rao'
SHARE = {FAT: 45, ROH: 40}  # visiting doctors: percent of the fee, after lab cost
FN = 'Aruna Basavanna Chitra Deepa Ezhil Farida Gopal Hema Indu Jyothi Kiran Latha Manju Nagesh Omana Prema Ravi Shwetha Uday Vani'.split()
LN = 'Bangera Cariappa Fernandes Gowda Hebbar Iyengar Kulal Murthy Naik Poojary Rai Shetty Upadhya'.split()
pid = 1041
PT = {}


def patient():
    global pid
    while True:
        n = f'{rnd.choice(FN)} {rnd.choice(LN)}'
        if n not in PT.values():
            break
    pid += 1
    PT[f'DT-{pid}'] = n
    return f'DT-{pid}'


key = lambda p: f'{PT[p]} ({p})'
P = {}
LABS, SUPP, CORP = 'Dantamitrika Lab', 'Chikitsika Dental Supplies', 'Nandinika Infotech Pvt Ltd'
P.update({LABS: party('S', KA, 'Bengaluru', '560027', 'AHTPD5528K'), SUPP: party('S', KA, 'Bengaluru', '560002', 'AAQFC3391E'), FAT: party('S', KA, 'Bengaluru', '560045'), ROH: party('S', KA, 'Bengaluru', '560085'),
          CORP: party('C', KA, 'Bengaluru', '560066', 'AAICN7705R', group='Companies')})
BANK, CARD = 'Kaverika Bank CA', 'Card and UPI on the way'
CASH = {c: f'Cash {c}' for c in CL}
ACC = {BANK: ('Bank Accounts', 'Bank'), CARD: ('Bank Accounts', 'Bank'), **{CASH[c]: ('Cash In Hand', 'Cash') for c in CL}, 'Dental Chairs and X-ray': ('Fixed Assets', ''), 'Clinic Deposits': ('Loans and Advances (Assets)', ''), 'Share Capital': ('Equity', 'Equity'), 'Equipment Loan': ('Loans (Liabilities)', ''), 'TDS Payable': ('Current Liabilities', ''),
       'Treatment Fees': ('Direct Income', ''), 'Consumables Used': ('Direct Expenses', ''), 'Lab Charges': ('Direct Expenses', ''), 'Visiting Doctors': ('Direct Expenses', ''), 'Salaries': ('Indirect Expenses', ''), 'Clinic Rent': ('Indirect Expenses', ''), 'Electricity and Water': ('Indirect Expenses', ''), 'Retained Profit': ('Equity', 'Equity')}
F = Firm('Dentiva Dental Clinics Private Limited', 'DDC', KA, 'Bengaluru', '560038', '88 Double Road, Indiranagar', I, P, ACC, pan='AAICD4410M', wh=IND, whs=[JAY, WHI], income='Treatment Fees')
for k in TR:
    I[k]['income'] = 'Treatment Fees'
for k in RETAIL:
    I[k]['income'] = 'Sales'
CUT = day('Mon 30 Nov 2026')

# ---------------------------------------------------------------- opening
old = [patient() for _ in range(9)]
for p in old:
    P[key(p)] = party('C', KA, 'Bengaluru', '560038', typ='Individual', group='Patients')
OWE = [(date(2026, 11, 26), 'DDC/3318', key(old[0]), D(6500), 0), (date(2026, 11, 14), 'DDC/3204', key(old[1]), D(5800), 0), (date(2026, 9, 9), 'DDC/2671', key(old[2]), D(12000), 0), (date(2026, 11, 28), 'DDC/3340', key(old[3]), D(1800), 0), (date(2026, 11, 20), 'DDC/C/18', CORP, D(17500), 30)]
AHEAD = [(key(old[4]), D(11600)), (key(old[5]), D(5800))]  # braces patients who paid ahead
AP = [(date(2026, 11, 22), 'DL/902', LABS, D(37760), 30), (date(2026, 11, 13), 'CDS/4471', SUPP, D(46410), 30)]
NOVFEE = {FAT: (D(64800), D(6480)), ROH: (D(41200), D(4120))}
F.open_bills('C', OWE)
F.open_bills('S', AP + [(CUT, 'Nov share Fathima', FAT, NOVFEE[FAT][0] - NOVFEE[FAT][1], 7), (CUT, 'Nov share Rohit', ROH, NOVFEE[ROH][0] - NOVFEE[ROH][1], 7)])
Q = {GLO: (34, 21, 18), ANA: (12, 7, 5), COM: (16, 9, 10), CEM: (9, 5, 4), SUC: (28, 15, 17), KIT: (40, 25, 25), PASTE: (36, 24, 20)}
cost = {**{k: D(v[2]) * (100 + v[1]) / 100 for k, v in USE.items()}, **{k: D(v[2]) for k, v in RETAIL.items()}}
X['stock'] = F.open_stock(CUT, [(k, q[i], cost[k], {'wh': c}) for i, c in enumerate(CL) for k, q in Q.items()])
BS = [(BANK, 684320), (CARD, 52400), (CASH[IND], 14250), (CASH[JAY], 8600), (CASH[WHI], 11900), ('Dental Chairs and X-ray', 4860000), ('Clinic Deposits', 900000), ('Input Tax CGST', 1840), ('Input Tax SGST', 1840), ('Output Tax CGST', -4860), ('Output Tax SGST', -4860), ('TDS Payable', -10600), ('Equipment Loan', -2350000), ('Share Capital', -2500000)]
PL = [('Treatment Fees', -11486000), ('Sales', -214000), ('Cost of Goods Sold', 98600), ('Consumables Used', 862400), ('Lab Charges', 1048000), ('Visiting Doctors', 1684000), ('Salaries', 3216000), ('Clinic Rent', 1680000), ('Electricity and Water', 246800)]
X['profit'] = -sum(D(v) for _, v in PL)
X['reserve'] = F.open_rest(CUT, BS + [('Debtors', -a, p) for p, a in AHEAD] + PL, plug='Retained Profit')
X['open'] = F.snap(CUT, 'open')

# ---------------------------------------------------------------- five days of visits
DAYS = [day(x) for x in ('Tue 1 Dec 2026', 'Wed 2 Dec 2026', 'Thu 3 Dec 2026', 'Fri 4 Dec 2026', 'Sat 5 Dec 2026')]
TUE, WED, THU, FRI, SAT = DAYS
DO = {IND: {MEE: (CONS, SCAL, CRN, WHT), FAT: (RCT, RCT, CONS)}, JAY: {ARV: (BRA, CONS), ROH: (FILL, EXT, SCAL)}, WHI: {KAV: (CONS, SCAL, FILL), FAT: (RCT, CONS)}}
V, n = [], 0
for d in DAYS:
    for c in CL:
        for doc, L in DO[c].items():
            for _ in range(1 + (rnd.random() < .45)):
                n += 1
                t = [rnd.choice(L)]
                if t[0] == CONS and rnd.random() < .5 and doc != ARV:
                    t.append({MEE: SCAL, FAT: RCT, ROH: FILL, KAV: SCAL}[doc])
                V.append(dict(no=f'V{n:03d}', d=d, c=c, doc=doc, t=t, off=0, mode=rnd.choice(('UPI', 'Card', 'Cash', 'UPI')), retail=rnd.choice((KIT, PASTE)) if rnd.random() < .3 else None))
CROWN = [next(v for v in V if v['doc'] == MEE and v['t'] == [CONS] and v['d'] == WED), next(v for v in V if v['doc'] == FAT and v['t'] == [CONS] and v['d'] == THU)]
for v in CROWN:
    v['t'] = [CRN]
for v in V:
    v['p'] = old[6] if v['t'] == [BRA] and v['d'] == TUE else patient()
br = [v for v in V if BRA in v['t']]
if len(br) > 1:
    br[1]['p'] = old[4]  # paid ahead: nothing to pay today
AHEADV = br[1]
AHEADV['mode'] = 'Paid ahead'
disc = next(v for v in V if v['t'][0] in (RCT, FILL) and v['d'] == WED)
disc['off'] = 20
later = next(v for v in V if CRN in v['t'] or RCT in v['t'] and v['d'] >= THU)
later['mode'] = 'Half now'
for v in V:
    k = key(v['p'])
    P.setdefault(k, party('C', KA, 'Bengaluru', '560038', typ='Individual', group='Patients'))
    L = [(t, 1, D(TR[t][2]) * (100 - v['off']) / 100, {'cc': v['c']}) for t in v['t']]
    if v['retail']:
        L.append((v['retail'], 1, D(RETAIL[v['retail']][3]) * 100 / 105, {'cc': v['c'], 'wh': v['c']}))
    gross = sum(D(l[2]) for l in L)
    acct = {'UPI': CARD, 'Card': CARD, 'Cash': CASH[v['c']]}.get(v['mode'])
    r = F.sell(v['d'], v['no'], k, L, pay=acct, site={'sales_team': [{'sales_person': v['doc'], 'allocated_percentage': 100}]})
    v['total'], v['fee'] = r['total'], sum(D(TR[t][2]) * (100 - v['off']) / 100 for t in v['t'])
    v['paid'] = r['total'] if acct else D(0)
    if v is later:
        v['paid'] = D(int(r['total'] / 2))
        F.receive(v['d'], k, v['paid'], CARD, [(v['no'], v['paid'])])
prev = D(52400)
for i, d in enumerate(DAYS):
    F.journal(d, f'Card and UPI, {d}', [(BANK, prev), (CARD, -prev)])
    prev = sum(v['paid'] for v in V if v['d'] == d and v['mode'] in ('UPI', 'Card', 'Half now')) + (6500 if d == WED else 0)  # and an old bill, paid by UPI on Wednesday
X['card_sat'] = prev
F.receive(WED, OWE[0][2], 6500, CARD, [(OWE[0][1], 6500)])
F.receive(THU, CORP, 17500, BANK, [(OWE[4][1], 17500)])
X['crowns'] = [v for v in V if CRN in v['t']]
X['lab'] = F.buy(THU, 'DL/957', LABS, [('Lab Work', max(1, len(X['crowns'])), 3200)])
X['sup'] = F.buy(WED, 'CDS/4530', SUPP, [(GLO, 40, 300), (ANA, 10, 760), (KIT, 30, 118)])
F.move(WED, [(GLO, 12), (ANA, 3)], IND, JAY)
F.move(WED, [(GLO, 12), (ANA, 4)], IND, WHI)
F.pay(FRI, FAT, NOVFEE[FAT][0] - NOVFEE[FAT][1], BANK, [('Nov share Fathima', NOVFEE[FAT][0] - NOVFEE[FAT][1])])
F.pay(FRI, ROH, NOVFEE[ROH][0] - NOVFEE[ROH][1], BANK, [('Nov share Rohit', NOVFEE[ROH][0] - NOVFEE[ROH][1])])
LEFT = {IND: {GLO: 41, ANA: 12, COM: 13, CEM: 8, SUC: 22}, JAY: {GLO: 27, ANA: 8, COM: 8, CEM: 5, SUC: 12}, WHI: {GLO: 25, ANA: 7, COM: 9, CEM: 3, SUC: 13}}
X['used'] = {}
for c in CL:
    L = [(k, F.qty(k, c) - q) for k, q in LEFT[c].items() if F.qty(k, c) - q]
    assert all(q > 0 for _, q in L), (c, L)
    X['used'][c] = (L, F.issue(SAT, L, 'Consumables Used', c, dim={'cc': c}))
X['week'] = F.snap(SAT, 'week')
X['by_doc'] = {x: (sum(1 for v in V if v['doc'] == x), sum(v['fee'] for v in V if v['doc'] == x)) for x in (MEE, ARV, FAT, ROH, KAV)}
X['by_cl'] = {c: sum(v['fee'] for v in V if v['c'] == c) for c in CL}
X['fees'] = sum(X['by_cl'].values())
X['visits'] = len(V)
LABC = D(3776)  # one crown from the lab, with the GST that nobody can claim
X['share'] = {}
for x, s in SHARE.items():
    f, lab = X['by_doc'][x][1], LABC * sum(1 for v in X['crowns'] if v['doc'] == x)
    sh = ((f - lab) * s / 100).quantize(D(1))
    X['share'][x] = (f, lab, sh, (sh / 10).quantize(D(1)))
X['disc'], X['later'] = (disc['no'], disc['fee'], sum(D(TR[t][2]) for t in disc['t'])), (later['no'], later['total'], later['total'] - later['paid'])

# ---------------------------------------------------------------- hypercare
F.journal(day('Mon 7 Dec 2026'), 'Card and UPI of Saturday', [(BANK, prev + 0), (CARD, -prev)])
for x, (f, _, s, t) in X['share'].items():
    F.buy(day('Fri 11 Dec 2026'), f'Share 1 to 5 Dec {x}', x, [('Doctor Fee Share', 1, s)], tds=('TDS Payable', t))
F.receive(day('Wed 9 Dec 2026'), key(later['p']), later['total'] - later['paid'], BANK, [(later['no'], later['total'] - later['paid'])])
F.journal(day('Thu 10 Dec 2026'), 'TDS of November', [('TDS Payable', 10600), (BANK, -10600)])
X['end'] = F.snap(day('Fri 11 Dec 2026'), 'end')

# ---------------------------------------------------------------- people: name, clinic, job, joined, casual left, sick left
STAFF = [('Kavitha Rao', WHI, 'Dentist', '2023-02-01', 6, 5), ('Arvind Pai', JAY, 'Orthodontist', '2021-08-02', 4, 6), ('Shilpa Bhandary', IND, 'Clinic Manager', '2020-01-06', 3, 6), ('Lokesh Kumar', IND, 'Reception', '2022-04-04', 5, 4), ('Mary Dsouza', JAY, 'Reception', '2021-11-15', 2, 6), ('Sandhya Prabhu', WHI, 'Reception', '2024-01-08', 7, 6), ('Asha Kotian', IND, 'Dental Assistant', '2020-07-01', 1, 3), ('Rekha Salian', IND, 'Dental Assistant', '2023-06-05', 5, 6),
         ('Nethra Suvarna', JAY, 'Dental Assistant', '2022-09-12', 0, 5), ('Pavithra Amin', JAY, 'Dental Assistant', '2024-10-01', 6, 6), ('Divya Mendon', WHI, 'Dental Assistant', '2023-03-20', 4, 2), ('Sowmya Karkera', WHI, 'Dental Assistant', '2025-05-05', 7, 6), ('Umesh Puthran', IND, 'Accounts and Stores', '2021-02-01', 6, 6), ('Raghu Devadiga', IND, 'Attendant', '2020-01-06', 5, 5)]
LEAVES = [('Nethra Suvarna', 'Casual Leave', THU, THU, 'none left: without pay'), ('Pavithra Amin', 'Sick Leave', THU, FRI, '2 days'), ('Asha Kotian', 'Casual Leave', SAT, SAT, '1 day'), ('Divya Mendon', 'Sick Leave', WED, WED, '1 day')]

# ================================================================ client files
RMK = ['', '', 'BP tablets', '', 'diabetic, check sugar', '', 'heart valve 2019', '', 'afraid of needle', '', 'epilepsy, call Dr first', '', '', 'on blood thinner']
FAKE = lambda: '5' + ''.join(str(rnd.randrange(10)) for _ in range(9))
ap = [['#Dentiva, visits 1 to 5 December 2026'], [], ['#Visit', 'Date', 'Clinic', 'Patient ID', 'Patient', 'Phone', 'Doctor', 'Treatment', 'Fee', 'Discount %', 'Also bought', 'Price', 'Paid today', 'How', 'Medical note']]
SHORT = {MEE: ['Dr Meera', 'MS'], ARV: ['Dr Pai', 'Arvind'], FAT: ['Dr Fathima', 'Dr. F Noor'], ROH: ['Dr Rohit', 'rohit g'], KAV: ['Dr Kavitha', 'KR']}
for i, v in enumerate(V):
    for j, t in enumerate(v['t']):
        ap.append([v['no'] if j == 0 else '', f"{v['d']:%d/%m/%Y}" if j == 0 else '', v['c'] if j == 0 else '', v['p'] if j == 0 else '', PT[v['p']] if j == 0 else '', FAKE() if j == 0 else '', SHORT[v['doc']][i % 2], {RCT: 'RCT', SCAL: 'Scaling', CRN: 'Crown Zr', BRA: 'Braces EMI'}.get(t, t) if i % 2 else t, TR[t][2], v['off'] or '', v['retail'] if j == 0 and v['retail'] else '', RETAIL[v['retail']][3] if j == 0 and v['retail'] else '', v['paid'] if j == 0 else '', v['mode'].replace('Half now', 'Half, by card') if j == 0 else '', RMK[i % len(RMK)] if j == 0 else ''])
fl = [['#Fee list 2026'], [], ['#Treatment', 'Fee', 'GST']] + [[k, v[2], '18% extra' if v[1] else 'none'] for k, v in TR.items()] + [['Whitening: price is without GST'], [], ['#For sale at the desk', 'Price with GST']] + [[k, v[3]] for k, v in RETAIL.items()]
bal = [['#Balances on 30 Nov 2026 (CA)'], [], ['#Account', 'Amount', 'Side']] + [[a, abs(D(v)), 'Dr' if v > 0 else 'Cr'] for a, v in BS + [('Retained Profit', X['reserve'])] + PL] + [['Stock', X['stock'], 'Dr']]
bal += [[f'Owes us: {n} {b} of {d:%d %b %Y}', a, 'Dr'] for d, b, n, a, _ in OWE] + [[f'Paid ahead: {n}', a, 'Cr'] for n, a in AHEAD] + [[f'Payable: {n} {b} of {d:%d %b %Y}', a, 'Cr'] for d, b, n, a, _ in AP] + [[f'Visiting doctor, November: {x}, share {inr(a)} less TDS {inr(b)}', a - b, 'Cr'] for x, (a, b) in NOVFEE.items()]
stk = [['#Stock count 30 Nov 2026'], [], ['#Item', 'HSN', 'GST', *CL, 'Cost each, GST inside for things we use up']] + [[k, {**USE, **RETAIL}[k][0], {**USE, **RETAIL}[k][1], *q, cost[k]] for k, q in Q.items()] + [['#Value', '', '', '', '', '', X['stock']], [], ['#Count Saturday 5 Dec', '', '', *CL]] + [[k, '', '', *[LEFT[c][k] for c in CL]] for k in USE]
hr = [['#Staff and leave left on 30 Nov 2026'], [], ['#Name', 'Clinic', 'Job', 'Joined', 'Casual left', 'Sick left']] + [list(s) for s in STAFF]
sheet(os.path.join(OUT, 'Visits 1 to 5 December.xlsx'), {'Visits': ap})
sheet(os.path.join(OUT, 'Fees stock staff balances.xlsx'), {'Fees': fl, 'Stock': stk, 'Staff': hr, 'Balances': bal, 'Suppliers': party_sheet({k: P[k] for k in (LABS, SUPP, FAT, ROH, CORP)}, 'Suppliers, visiting doctors, companies')})
for nm_, r in (('visits', ap), ('fees', fl), ('stock', stk), ('staff', hr), ('balances', bal), ('suppliers', party_sheet({k: P[k] for k in (LABS, SUPP, FAT, ROH, CORP)}, 'Suppliers, visiting doctors, companies'))):
    write_csv(os.path.join(OUT, f'imp-19-{nm_}.csv'), plain(r))

if __name__ == '__main__':
    print({k: str(v) if isinstance(v, Decimal) else v for k, v in X.items() if k not in ('open', 'week', 'end', 'crowns')})
    print(len(X['crowns']), [(v['no'], v['t'], v['doc'], v['mode'], str(v['total'])) for v in V][:40])
    n = {k: X[k] for k in ('stock', 'profit', 'fees')}
    n.update({f'doc {k}': v[1] for k, v in X['by_doc'].items()})
    n.update({f'share {k} {i}': v[i] for k, v in X['share'].items() for i in (0, 2, 3)})
    n.update({f'used {c}': v[1] for c, v in X['used'].items()})
    for s in ('open', 'week', 'end'):
        n.update({f'{s} total': X[s]['total'], **{f'{s} {a}': abs(v) for a, v in X[s]['tb'].items()}})
    check_notes(('imp-19-dentiva-coach-notes.md', n), ('imp-19-dentiva-client-pack.md', {}))
