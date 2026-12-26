"""Build the client files and the expected numbers for IMP-16 Prabal Security Services.

Payroll for 450 guards in two states, started in the middle of the year. All people, ID numbers, bank accounts and figures are fictional practice data.
UAN, ESI and bank numbers start with 0, so they can't be real. Run: python3 imp-16-build.py   (writes files/ and prints the expected numbers)
"""
import math
import os
import random
import sys
from collections import Counter
from datetime import timedelta

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'scripts'))
from caselib import *  # noqa: E402,F403

OUT = outdir()
X = {}
rnd = random.Random(1616)
# ---------------------------------------------------------------- pay rules (practice values, VERIFY)
SPLIT = {'Basic and DA': 75, 'House Rent Allowance': 15, 'Uniform Allowance': 10}
PUNE, BEL = 'Pune', 'Belagavi'
RATE = {(PUNE, 'Guard'): 17400, (PUNE, 'Lady Guard'): 17400, (PUNE, 'Supervisor'): 22800, (PUNE, 'Armed Guard'): 24600, (BEL, 'Guard'): 16200, (BEL, 'Lady Guard'): 16200, (BEL, 'Supervisor'): 21000, (BEL, 'Armed Guard'): 26000,
        (PUNE, 'Field Officer'): 32000, (BEL, 'Field Officer'): 30000, (PUNE, 'Office Assistant'): 26400, (PUNE, 'HR Manager'): 52000, (PUNE, 'Finance Head'): 112000, (PUNE, 'General Manager'): 135000}
PF_OLD, PF_CAP, ESI_LIMIT = 15000, 25000, 21000
in_esi = lambda e: e['rate'] * SPLIT['Basic and DA'] <= ESI_LIMIT * 100  # since 21 Nov 2025 ESI looks at Basic and DA (Code on Social Security, section 2(88))
old_esi = lambda e: e['rate'] <= ESI_LIMIT  # the way before: the whole pay
whole = lambda x: D(x).quantize(D(1), rounding=ROUND_HALF_EVEN)


def pt(state, sex, gross):
    """Professional tax for one month. Maharashtra: women up to 25,000 pay nothing. Karnataka: from 25,000."""
    if state == BEL:
        return D(200 if gross >= 25000 else 0)
    if sex == 'F':
        return D(200 if gross > 25000 else 0)
    return D(200 if gross > 10000 else 175 if gross > 7500 else 0)


def tax_year(gross):
    """New regime, year 2026-27: 75,000 off, no tax up to 12 lakh, and just above it never more than the part above. Plus 4%."""
    inc, t, lo = D(gross) - 75000, D(0), D(0)
    for hi, r in ((400000, 0), (800000, 5), (1200000, 10), (1600000, 15), (2000000, 20), (2400000, 25), (10**9, 30)):
        t += max(D(0), min(inc, D(hi)) - lo) * r / 100
        lo = D(hi)
    t = D(0) if inc <= 1200000 else min(t, inc - 1200000)
    return t * D('1.04')


def slip(e, days, total, extra=0, cap=PF_CAP, tds=0):
    r = {k: whole(D(e['rate']) * p / 100 * D(days) / total) for k, p in SPLIT.items()}
    r['Extra Duty'] = D(extra)
    g = sum(r.values())
    r.update(gross=g, pf=whole(min(r['Basic and DA'], D(cap)) * D('0.12')), esi=D(math.ceil(r['Basic and DA'] * D('0.0075'))) if in_esi(e) else D(0), pt=pt(e['branch'], e['sex'], g), tds=D(tds))
    r['net'] = g - r['pf'] - r['esi'] - r['pt'] - r['tds']
    return r


# ---------------------------------------------------------------- 450 people
M1 = 'Ajay Akash Amol Anil Ashok Avinash Balaji Bharat Dattatray Deepak Dinesh Ganesh Gajanan Hanumant Jitendra Kailas Kiran Laxman Mahadev Mahesh Mangesh Manoj Nilesh Nitin Pandurang Prakash Pramod Raju Ramdas Ravindra Sachin Salim Sandip Sanjay Santosh Shivaji Somnath Sunil Suresh Tukaram Umesh Vijay Vikas Vinod Yogesh Iqbal'.split()
F1 = 'Alka Anita Asha Chhaya Kavita Lata Manisha Meena Nanda Pushpa Rekha Sangita Savita Shobha Sunita Surekha Ujwala Vaishali Vandana Yasmin'.split()
L1 = 'Adsul Babar Bansode Bhandari Bhise Chavan Dabhade Dhole Gavhane Gholap Hande Ingale Jagdale Kale Kamble Karande Khutwad Kokate Landge Lokhande Mhaske Misal Nalawade Ovhal Pansare Pathare Raskar Sable Shelar Sonawane Tambe Thombare Ubale Wagh Waghmare Zende'.split()
LK = 'Angadi Badiger Chalawadi Desai Hosamani Hiremath Kadakol Kumbar Madar Naik Patil Pujari Talawar Uppar Walikar Yaligar'.split()
E, used = [], set()


def nm(sex, br):
    while True:
        n = f"{rnd.choice(F1 if sex == 'F' else M1)} {rnd.choice(LK if br == BEL else L1)}"
        if n not in used:
            used.add(n)
            return n


def add(br, job, sex, name=None, doj=None):
    E.append(dict(no=f'P{len(E) + 101:04d}', name=name or nm(sex, br), sex=sex, branch=br, job=job, rate=RATE[br, job], doj=doj or date(2017 + rnd.randrange(9), rnd.randrange(1, 13), rnd.randrange(1, 28)), dob=date(rnd.randrange(1970, 2004), rnd.randrange(1, 13), rnd.randrange(1, 28)),
                  uan=f'0{rnd.randrange(10**10, 10**11)}', ip=f'0{rnd.randrange(10**8, 10**9)}', bank=f'0{rnd.randrange(10**9, 10**10)}'))
    if E[-1]['dob'].year > E[-1]['doj'].year - 19:
        E[-1]['dob'] = E[-1]['dob'].replace(year=E[-1]['doj'].year - 19)
    return E[-1]


GM = add(PUNE, 'General Manager', 'M', 'Shrikant Bhagwat')
FH = add(PUNE, 'Finance Head', 'M', 'Ramesh Iyengar')
HR = add(PUNE, 'HR Manager', 'F', 'Sneha Ghatage')
FO = add(PUNE, 'Field Officer', 'M', 'Sunil Tapkire')
FB = add(BEL, 'Field Officer', 'M', 'Basavaraj Hiremath')
for _ in range(3):
    add(PUNE, 'Office Assistant', 'F')
for br, job, sex, n in ((PUNE, 'Guard', 'M', 236), (PUNE, 'Lady Guard', 'F', 44), (PUNE, 'Supervisor', 'M', 24), (PUNE, 'Armed Guard', 'M', 12), (BEL, 'Guard', 'M', 98), (BEL, 'Lady Guard', 'F', 14), (BEL, 'Supervisor', 'M', 9), (BEL, 'Armed Guard', 'M', 5)):
    for _ in range(n):
        add(br, job, sex)
assert len(E) == 450
for e in E:
    if e['doj'].year == 2025 and e['doj'].month > 9:
        e['doj'] = e['doj'].replace(month=6)
ghosts = [e for e in E if (e['branch'], e['job']) == (PUNE, 'Guard')][200:203]
for g in ghosts:
    g.update(doj=date(2026, 8, 1), bank=ghosts[0]['bank'], uan='', ip='')
twin = [e for e in E if (e['branch'], e['job']) == (PUNE, 'Guard')][40]
X['sites'] = ['Kalyanika Motors, Chakan', 'Samruddhika Heights, Baner', 'Devrukhi Hospital, Kothrud', 'Udyogika IT Park, Hinjawadi', 'Rutuganga Mall, Hadapsar', 'Malprabha Sugar, Belagavi', 'Kittura Foundry, Belagavi']
CLOSED = 'Tarkesha Warehouse, Wagholi'
for i, e in enumerate(E):
    e['site'] = 'Office' if i < 8 else X['sites'][5 + i % 2] if e['branch'] == BEL else X['sites'][i % 5]
for g in ghosts:
    g['site'] = CLOSED
real = [e for e in E if e not in ghosts]
X['heads'] = Counter((e['branch'], e['job']) for e in E)
X['base'] = D(sum(e['rate'] for e in E))

# ---------------------------------------------------------------- October: old register against the trial
TDS_OLD = {GM['no']: 8000, FH['no']: 5980}
YTD = {e['no']: 7 * e['rate'] for e in (GM, FH)}  # taxable pay April to October
TAX = {e['no']: tax_year(12 * e['rate']) for e in (GM, FH)}
TDS = {k: whole((TAX[k] - 7 * TDS_OLD[k]) / 5) for k in TAX}


def old_slip(e):
    """How the consultant's Excel does it: PF up to 15,000, Maharashtra's 200 for everybody, ESI on the whole pay and cut to the rupee below."""
    r = slip(e, 31, 31, cap=PF_OLD, tds=TDS_OLD.get(e['no'], 0))
    r['pt'] = D(200)
    r['esi'] = D(math.floor(r['gross'] * D('0.0075'))) if old_esi(e) else D(0)
    r['net'] = r['gross'] - r['pf'] - r['esi'] - r['pt'] - r['tds']
    return r


october = [e for e in E]
old = {e['no']: old_slip(e) for e in october}
new = {e['no']: slip(e, 31, 31, tds=TDS.get(e['no'], 0)) for e in october}
T = lambda d, k: sum(v[k] for v in d.values())
for k in ('gross', 'pf', 'esi', 'pt', 'tds', 'net'):
    X['oct_old_' + k], X['oct_new_' + k], X['oct_diff_' + k] = T(old, k), T(new, k), T(new, k) - T(old, k)
W = lambda f: sum(1 for e in october if f(e))
X['pt_women'], X['pt_bel'] = W(lambda e: old[e['no']]['pt'] > new[e['no']]['pt'] and e['branch'] == PUNE), W(lambda e: old[e['no']]['pt'] > new[e['no']]['pt'] and e['branch'] == BEL)
X['pf_people'] = Counter((e['branch'], e['job'], new[e['no']]['pf'] - old[e['no']]['pf']) for e in october if new[e['no']]['pf'] != old[e['no']]['pf'])
X['esi_groups'] = Counter((e['branch'], e['job'], old[e['no']]['esi'], new[e['no']]['esi']) for e in october if new[e['no']]['esi'] or old[e['no']]['esi'])
X['oct_esi_less'] = -sum(new[e['no']]['esi'] - old[e['no']]['esi'] for e in october if old_esi(e))
X['oct_esi_more'] = sum(new[e['no']]['esi'] for e in october if in_esi(e) and not old_esi(e))
X['esi_new_people'] = W(lambda e: in_esi(e) and not old_esi(e))

# ---------------------------------------------------------------- November
JOIN = []
for br, job, sex, d in ((PUNE, 'Guard', 'M', 9), (PUNE, 'Guard', 'M', 9), (PUNE, 'Lady Guard', 'F', 16), (BEL, 'Guard', 'M', 16), (BEL, 'Guard', 'M', 2), (PUNE, 'Guard', 'M', 23)):
    e = add(br, job, sex, doj=date(2026, 11, d))
    e['site'] = X['sites'][5] if br == BEL else X['sites'][0]
    JOIN.append(E.pop())
for i, e in enumerate(JOIN):
    e['no'] = f'P{551 + i:04d}'
cand = [e for e in real if e['job'] in ('Guard', 'Lady Guard', 'Supervisor') and e is not twin]
LEAVE = dict(zip([e['no'] for e in rnd.sample(cand, 4)], (date(2026, 11, 10), date(2026, 11, 14), date(2026, 11, 20), date(2026, 11, 27))))
rest = [e for e in cand if e['no'] not in LEAVE]
ABS = {}  # no -> dates absent
for e in rnd.sample(rest, 71):
    n = rnd.choice((1, 1, 1, 2, 2, 3, 4))
    ABS[e['no']] = sorted(date(2026, 11, d) for d in rnd.sample(range(1, 31), n))
XD = {}  # no -> extra duties (one duty pays a day of gross)
for e in rnd.sample([e for e in rest if e['no'] not in ABS], 58):
    XD[e['no']] = rnd.choice((1, 2, 2, 3, 4))
XD[twin['no']] = 12  # he stood at two sites: twelve second shifts
duty = lambda e: whole(D(e['rate']) / 30)
staff = real + JOIN
X['nov_n'] = len(staff)


def nov_days(e):
    a, b = max(1, e['doj'].day if e['doj'] >= date(2026, 11, 1) else 1), LEAVE[e['no']].day if e['no'] in LEAVE else 30
    return b - a + 1 - len(ABS.get(e['no'], []))


nov = {e['no']: slip(e, nov_days(e), 30, XD.get(e['no'], 0) * duty(e), tds=TDS.get(e['no'], 0)) for e in staff}
for k in (*SPLIT, 'Extra Duty', 'gross', 'pf', 'esi', 'pt', 'tds', 'net'):
    X['nov_' + k] = T(nov, k)
X['abs_days'], X['abs_people'], X['xd_n'], X['xd_people'] = sum(map(len, ABS.values())), len(ABS), sum(XD.values()), len(XD)
by = {e['no']: e for e in E + JOIN}
assert all(2 * v['Basic and DA'] >= v['gross'] for v in nov.values())  # nothing to add back: the rest is never more than half
esi_w = {k: v['Basic and DA'] for k, v in nov.items() if in_esi(by[k])}
X['esi_wages'], X['esi_n'] = sum(esi_w.values()), len(esi_w)
X['esi_er'] = whole(X['esi_wages'] * D('0.0325'))
X['pf_wages'] = sum(min(v['Basic and DA'], D(PF_CAP)) for v in nov.values())
X['pf_both'] = X['nov_pf'] * 2
X['pt_by'] = {b: (sum(v['pt'] for k, v in nov.items() if by[k]['branch'] == b), sum(1 for k, v in nov.items() if by[k]['branch'] == b and v['pt'])) for b in (PUNE, BEL)}
X['net_by'] = {b: (sum(v['net'] for k, v in nov.items() if by[k]['branch'] == b), sum(1 for k in nov if by[k]['branch'] == b)) for b in (PUNE, BEL)}
X['ghost_net'] = sum(old[g['no']]['net'] for g in ghosts)
X['ghost_aug_oct'] = X['ghost_net'] * 3
X['twin'] = nov[twin['no']]
X['zero'] = [k for k, v in nov.items() if v['net'] <= 0]
pick = [('full', next(e for e in real if e['job'] == 'Guard' and e['branch'] == PUNE and nov_days(e) == 30 and e['no'] not in XD)), ('lady', next(e for e in real if e['job'] == 'Lady Guard' and e['branch'] == PUNE and nov_days(e) == 30 and e['no'] not in XD)),
        ('belagavi', next(e for e in real if e['job'] == 'Guard' and e['branch'] == BEL and nov_days(e) == 30 and e['no'] not in XD)), ('supervisor', next(e for e in real if e['job'] == 'Supervisor' and e['branch'] == PUNE and nov_days(e) == 30 and e['no'] not in XD)),
        ('armed Belagavi', next(e for e in real if e['job'] == 'Armed Guard' and e['branch'] == BEL)), ('absent 4', next((by[k] for k, v in ABS.items() if len(v) == 4))), ('left', by[next(iter(LEAVE))]), ('joined 23', JOIN[5]), ('twin', twin), ('GM', GM), ('finance', FH), ('HR', HR)]
X['pick'] = [(w, e, nov_days(e), XD.get(e['no'], 0), nov[e['no']]) for w, e in pick]

# ================================================================ client files
SITE_BR = {PUNE: ['Pune', 'PUNE', 'Pune HO'], BEL: ['Belagavi', 'Belgaum', 'BGM']}
dt = lambda d, i: d if i % 3 else d.strftime('%d/%m/%Y')
NO_DOB = [e['no'] for e in rnd.sample(cand, 7)]
rows = [['#Prabal Security Services, staff master as on 31 Oct 2026'], [], ['#Code', 'Name', 'M/F', 'Branch', 'Site', 'Post', 'Gross rate', 'Joined', 'Born', 'UAN', 'ESI No', 'Bank A/c', 'Remark']]
X['dob_missing'] = [(k, by[k]['name'], by[k]['dob']) for k in sorted(NO_DOB)]
for i, e in enumerate(E):
    rows.append([e['no'], e['name'] if i % 7 else e['name'].upper(), {'M': 'M', 'F': 'F'}[e['sex']] if i % 11 else {'M': 'Male', 'F': 'Female'}[e['sex']], SITE_BR[e['branch']][i % 3], e['site'], e['job'], e['rate'], dt(e['doj'], i), '' if e['no'] in NO_DOB else dt(e['dob'], i + 1), e['uan'], e['ip'] if old_esi(e) else '', e['bank'],
                 'new site' if e in ghosts else ''])
a, b = twin['name'].split()
rows.append(['N031', f'{a[0]}. {b}', 'M', 'Pune', X['sites'][3], 'Guard', twin['rate'], '01/07/2026', '', twin['uan'], '', twin['bank'], 'night duty'])
GONE = [('P0098', nm('M', PUNE), 'Guard', date(2026, 9, 12)), ('P0099', nm('M', BEL), 'Guard', date(2026, 9, 30))]
for c, n, j, d in GONE:
    rows.append([c, n, 'M', 'Pune' if c == 'P0098' else 'BGM', '', j, 17400 if c == 'P0098' else 16200, '03/02/2024', '', '', '', '', f'LEFT {d:%d-%m-%Y}'])
X['rows'] = len(rows) - 3
cols = ['Code', 'Name', 'Days', 'Basic and DA', 'HRA', 'Uniform', 'Gross', 'PF', 'ESI', 'PT', 'TDS', 'Net paid']
octr = [['#Salary register October 2026 (31 days). Paid 7 Nov'], [], ['#' + cols[0]] + cols[1:]]
for e in october:
    v = old[e['no']]
    octr.append([e['no'], e['name'], 31, *[v[k] for k in (*SPLIT, 'gross', 'pf', 'esi', 'pt', 'tds', 'net')]])
octr += [[], ['#TOTAL', '', '', *[T(old, k) for k in (*SPLIT, 'gross', 'pf', 'esi', 'pt', 'tds', 'net')]], ['PF 12% of basic, max 1,800. ESI 0.75% of gross, for gross up to 21,000. PT 200 for all.']]
ytd = [['#April to October 2026, staff with income tax'], [], ['#Code', 'Name', 'Taxable salary 7 months', 'Tax deducted 7 months', 'Regime']] + [[e['no'], e['name'], YTD[e['no']], 7 * TDS_OLD[e['no']], 'New'] for e in (GM, FH)] + [[HR['no'], HR['name'], 7 * HR['rate'], 0, 'New']]
X['ytd'] = [(e['name'], D(YTD[e['no']]), D(7 * TDS_OLD[e['no']]), TAX[e['no']], TDS[e['no']]) for e in (GM, FH)]
ab = [['#Muster November 2026: absent days (all other days present, weekly off is paid)'], [], ['#Code', 'Name', 'Branch', 'Absent on', 'Days']]
for k in sorted(ABS):
    ab.append([k, by[k]['name'], by[k]['branch'], ', '.join(str(d.day) for d in ABS[k]), len(ABS[k])])
xd = [['#Extra duties November 2026. One duty = one day of gross (gross / 30)'], [], ['#Code', 'Name', 'Site', 'Duties']]
for k in sorted(XD):
    xd.append(['N031' if k == twin['no'] else k, f'{a[0]}. {b}' if k == twin['no'] else by[k]['name'], X['sites'][3] if k == twin['no'] else by[k]['site'], XD[k]])
jl = [['#Joined and left, November 2026'], [], ['#Code', 'Name', 'M/F', 'Branch', 'Site', 'Post', 'Gross rate', 'Born', 'UAN', 'ESI No', 'Bank A/c', 'Joined', 'Last day']]
jl += [[e['no'], e['name'], e['sex'], e['branch'], e['site'], e['job'], e['rate'], e['dob'], e['uan'], e['ip'], e['bank'], e['doj'], ''] for e in JOIN] + [[k, by[k]['name'], by[k]['sex'], by[k]['branch'], by[k]['site'], by[k]['job'], by[k]['rate'], '', '', '', '', '', d] for k, d in LEAVE.items()]
sheet(os.path.join(OUT, 'Staff master and October register.xlsx'), {'Staff': rows, 'October': octr, 'Income tax': ytd})
sheet(os.path.join(OUT, 'November muster.xlsx'), {'Absent': ab, 'Extra duties': xd, 'Joined and left': jl})
txt = lambda R: [[(f'{v:%d-%b-%Y}' if isinstance(v, date) else v) for v in r] for r in plain(R)]
for n_, r in (('staff-master', rows), ('october-register', octr), ('income-tax-ytd', ytd), ('november-absent', ab), ('november-extra-duties', xd), ('november-joined-left', jl)):
    write_csv(os.path.join(OUT, f'imp-16-{n_}.csv'), txt(r))

if __name__ == '__main__':
    print({k: str(v) if isinstance(v, Decimal) else v for k, v in X.items() if k != 'pick'})
    for w, e, d, x, v in X['pick']:
        print(w, e['no'], e['name'], e['rate'], d, x, {k: str(z) for k, z in v.items()})
    n = {k: v for k, v in X.items() if isinstance(v, Decimal) and k[:4] in ('oct_', 'nov_', 'pf_b', 'esi_') and v > 0}
    check_notes(('imp-16-prabal-coach-notes.md', n), ('imp-16-prabal-client-pack.md', {}))
