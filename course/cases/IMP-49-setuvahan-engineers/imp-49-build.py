"""Build the client files and the expected numbers for IMP-49 Setuvahan Consulting Engineers.

A new payroll in the middle of the tax year: two months beside the old vendor, two tax regimes, rent, arrears, a last day.
All people, companies and figures are fictional. Mobile numbers start with 5.
Run: python3 imp-49-build.py   (writes files/ and prints the expected numbers)
"""
import os
import random
import sys
from collections import Counter
from datetime import timedelta
from decimal import ROUND_HALF_EVEN, Decimal

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'scripts'))
from caselib import *  # noqa: E402,F403

OUT = outdir()
rnd = random.Random(4949)
X = {}
D_ = Decimal
r0 = lambda v: int(D_(str(v)).quantize(D_(1), ROUND_HALF_EVEN))
DAYS = {'oct': 31, 'nov': 30, 'dec': 31}
LEFT_M = {'oct': 6, 'nov': 5, 'dec': 4}  # payroll months left in the tax year, this one included


# ================================================================ the rules
def pt(state, sex, gross):
    """Professional tax for a normal month."""
    if state == 'Karnataka':
        return 200 if gross >= 25000 else 0
    if state == 'Telangana':
        return 200 if gross > 20000 else 150 if gross > 15000 else 0
    return (200 if gross > 25000 else 0) if sex == 'F' else 200 if gross > 10000 else 175 if gross > 7500 else 0


def slab(x, steps):
    t = D_(0)
    for a, b, p in steps:
        if x > a:
            t += (min(x, b) - a) * D_(p) / 100
    return t


NEW = [(400000, 800000, 5), (800000, 1200000, 10), (1200000, 1600000, 15), (1600000, 2000000, 20), (2000000, 2400000, 25), (2400000, 10 ** 12, 30)]
OLD = [(250000, 500000, 5), (500000, 1000000, 20), (1000000, 10 ** 12, 30)]


def tax_new(gross):
    x = max(D_(0), D_(gross) - 75000)
    if x <= 1200000:
        return D_(0)
    return min(slab(x, NEW), x - 1200000 if x <= 1275000 else D_(10 ** 12)) * D_('1.04')


def tax_old(gross, off):
    x = max(D_(0), D_(gross) - 50000 - off)
    return D_(0) if x <= 500000 else slab(x, OLD) * D_('1.04')


def parts(g):
    return g * D_('.5'), g * D_('.25'), g * D_('.25')  # basic, rent allowance, special


def hra(g, rent, city):
    """What of a year's rent allowance is free: the smallest of three."""
    b, h, _ = parts(D_(g))
    return max(D_(0), min(12 * h, 12 * D_(rent) - D_('.1') * 12 * b, D_(city) * 12 * b))


# ================================================================ 60 people
F_ = 'Aditi Ajinkya Ameya Amruta Anirudh Arundhati Ashutosh Chinmay Devyani Gauri Girish Hrishikesh Isha Kaustubh Ketaki Madhura Mandar Mrunal Mukta Nachiket Neeraja Omkar Pallavi Parag Pradnya Prajakta Rohan Rucha Saket Salil Sameer Sharayu Shreyas Sonali Tanmay Tejas Urmila Vaidehi Varad Yash'.split()
FK = 'Akshatha Ananth Bhavya Chethan Deekshith Kavya Manjunath Nagesh Pavithra Raghavendra Sahana Srinidhi Sumanth Vidya Vinayak'.split()
FT = 'Anusha Bhargavi Chaitanya Harish Kranthi Lavanya Mahathi Naresh Sirisha Sreekanth Vamshi'.split()
FEM = set('Aditi Amruta Arundhati Devyani Gauri Isha Ketaki Madhura Mrunal Mukta Neeraja Pallavi Pradnya Prajakta Rucha Sharayu Sonali Urmila Vaidehi Akshatha Bhavya Kavya Pavithra Sahana Vidya Anusha Bhargavi Lavanya Mahathi Sirisha'.split())
LM = 'Agashe Athavale Bedekar Chiplunkar Dandekar Gadgil Hirve Jejurikar Karandikar Khare Lele Modak Nagarkar Oak Paranjape Ranade Sathaye Tilekar Upasani Vartak'.split()
LK = 'Acharya Bhatta Hegde Kamath Nayaka Pai Shetty Upadhya'.split()
LT = 'Bandaru Chilaka Gurram Kolla Mandadi Pasupula Vemireddy'.split()
E = []
names = set()


def add(state, job, g, sex=None, doj=None, **k):
    f, l = {'Maharashtra': (F_, LM), 'Karnataka': (FK, LK), 'Telangana': (FT, LT)}[state]
    while True:
        a, b = rnd.choice(f), rnd.choice(l)
        if f'{a} {b}' not in names and (sex is None or (a in FEM) == (sex == 'F')):
            names.add(f'{a} {b}')
            break
    E.append(dict(no=f'SCE{len(E) + 101}', name=f'{a} {b}', sex='F' if a in FEM else 'M', state=state, city={'Maharashtra': 'Pune', 'Karnataka': 'Bengaluru', 'Telangana': 'Hyderabad'}[state], job=job, g=g, doj=doj or date(rnd.randrange(2017, 2026), rnd.randrange(1, 13), rnd.randrange(1, 28)), dob=date(rnd.randrange(1972, 2002), rnd.randrange(1, 13), rnd.randrange(1, 28)), reg='New', rent=0, c80=0, d80=0, nps=0, loan=0, **k))
    return E[-1]


step = lambda a, b: rnd.randrange(a // 500, b // 500 + 1) * 500
for st, plan in (('Maharashtra', [('Trainee Engineer', 3, 26000, 31000), ('Draughtsperson', 7, 33000, 46000), ('Design Engineer', 10, 56000, 94000), ('Senior Engineer', 7, 112000, 148000), ('Project Manager', 3, 162000, 196000)]), ('Karnataka', [('Draughtsperson', 3, 34000, 45000), ('Design Engineer', 5, 58000, 92000), ('Senior Engineer', 3, 114000, 144000), ('Project Manager', 2, 166000, 190000)]), ('Telangana', [('Trainee Engineer', 1, 27000, 30000), ('Draughtsperson', 2, 35000, 42000), ('Design Engineer', 4, 60000, 90000), ('Senior Engineer', 2, 116000, 140000)])):
    for job, n, a, b in plan:
        for _ in range(n):
            add(st, job, step(a, b))
PF1, PF2 = add('Maharashtra', 'Trainee Engineer', 24000, 'F'), add('Maharashtra', 'Trainee Engineer', 22500, 'F')  # women in Pune up to 25,000: no professional tax
KA1, KA2 = add('Karnataka', 'Trainee Engineer', 23000), add('Karnataka', 'Trainee Engineer', 24500)  # Karnataka below 25,000: none
DIR = add('Maharashtra', 'Director Design', 260000, 'M', date(2009, 6, 1))
MR = add('Maharashtra', 'Senior Engineer', 107000)  # just above 12 lakh
SHA = add('Maharashtra', 'Senior Engineer', 130000, 'F', date(2019, 8, 1))  # leaves on 15 December
NIK = add('Maharashtra', 'Senior Engineer', 125000, 'M', date(2026, 8, 10))  # another employer until July, and nobody asked
PREV = (540000, 21000)
assert len(E) == 60, len(E)
by = {e['no']: e for e in E}
# regimes: 14 in the old one, all pay rent or have papers
low = [e for e in E if 60000 <= e['g'] <= 100000 and e['job'] == 'Design Engineer']
high = [e for e in E if e['g'] >= 112000 and e not in (MR, SHA, NIK, DIR)]
OLDS = rnd.sample(low, 4) + rnd.sample(high, 10)
for e in OLDS:
    b = e['g'] * .5
    e.update(reg='Old', rent=rnd.choice([r0(b * .66 / 500) * 500, r0(b * .72 / 500) * 500, r0(b * .85 / 500) * 500]), c80=rnd.choice([90000, 120000, 150000]), d80=rnd.choice([18000, 25000]), nps=rnd.choice([0, 50000]), loan=0)
for e in OLDS[4:7]:  # own flat with a loan, no rent
    e.update(rent=0, loan=200000, nps=50000)
SWAP = max(OLDS[:4], key=lambda e: e['g'])  # chose the old one by mail, the vendor has the new one
RAISED = next(e for e in E if e['job'] == 'Design Engineer' and e['reg'] == 'New' and e['state'] == 'Maharashtra')  # raise in August, the master sheet is older
RAISED['g_old'] = RAISED['g']
RAISED['g'] += 6000
UP = [e for e in E if e['job'] == 'Design Engineer' and e['reg'] == 'New' and e is not RAISED and e['g'] >= 56000][:9]  # 8% from 1 October, decided on 4 December
for e in E:
    e['pf'] = lambda b: r0(min(b, 25000) * D_('.12'))


def papers(e, city, reg=None):
    """What the old regime takes off besides the 50,000: PF and savings up to 1.5 lakh, health, rent."""
    pf = 12 * r0(min(parts(D_(e['g']))[0], 25000) * D_('.12'))
    return min(150000, D_(pf + e['c80'])) + e['d80'] + e['nps'] + e['loan'] + (hra(e['g'], e['rent'], city) if e['rent'] else 0)


def year_tax(e, gross, months_pt, reg, city, g=None):
    if reg == 'New':
        return tax_new(gross)
    return tax_old(D_(gross) - months_pt, papers(e, city))


# ---------------------------------------------------------------- April to September, by the vendor: rent at 40%, and his own mistakes
for e in E:
    e['vreg'] = 'New' if e is SWAP else e['reg']
    m0 = 4 if e['doj'] < date(2026, 4, 1) else e['doj'].month
    share = D_(1) if e['doj'] < date(2026, 4, 2) else D_(31 - e['doj'].day + 1) / 31  # August has 31 days
    n = 10 - m0
    g6 = D_(0)
    for k in range(m0, 10):
        gg = e.get('g_old', e['g']) if ('g_old' in e and k < 8) else e['g']
        g6 += r0(gg * D_('.5') * (share if k == m0 else 1)) + 2 * r0(gg * D_('.25') * (share if k == m0 else 1))
    e['ytd'] = g6
    pt6 = n * pt(e['state'], e['sex'], e['g'])
    e['vpt_wrong'] = e in (PF1, PF2, KA1, KA2)
    e['ytd_pt'] = n * 200 if e['vpt_wrong'] else pt6
    yr = g6 + 6 * D_(e['g'])
    t = year_tax(e, yr, 12 * pt(e['state'], e['sex'], e['g']), e['vreg'], '.4')
    e['vm'] = r0(t / (n + 6))
    e['ytd_tax'] = n * e['vm']

# ---------------------------------------------------------------- October and November: days without pay
LOP = {'oct': {}, 'nov': {}, 'dec': {}}
pool = [e for e in E if e not in (SHA, DIR, NIK) and e['g'] > 40000]
for k, n in (('oct', 4), ('nov', 3), ('dec', 3)):
    for e in rnd.sample([p for p in pool if p not in UP], n):
        LOP[k][e['no']] = rnd.choice([1, 2, 3])


def slip(e, mon, paid_gross, paid_pt, paid_tax, g=None, vendor=False, extra=0, city='.5', reg=None, days=None, months=None, pt_wrong=False):
    """One month on one slip. paid_*: what stands before this month in the tax year."""
    g = D_(g or e['g'])
    reg = reg or e['reg']
    tot = 30 if vendor and mon == 'oct' else DAYS[mon]  # the vendor counts each month as 30 days
    lop = LOP[mon].get(e['no'], 0)
    pd_ = days if days is not None else tot - lop
    f = D_(pd_) / tot
    b, h, s = [r0(p * f) for p in parts(g)]
    gross = b + h + s + extra
    pf = r0(min(D_(b), 25000) * D_('.12'))
    p = 200 if pt_wrong else pt(e['state'], e['sex'], gross)
    left = months or LEFT_M[mon]
    yr = paid_gross + gross + (left - 1) * sum(r0(q) for q in parts(g))
    if vendor:
        t = r0(max(D_(0), year_tax(e, yr, paid_pt + p + (left - 1) * p, reg, city) - paid_tax) / left)
    else:
        t = r0(max(D_(0), year_tax(e, yr, paid_pt + p + (left - 1) * p, reg, city) - paid_tax) / left)
    return dict(no=e['no'], g=int(g), days=pd_, basic=b, hra=h, spec=s, extra=extra, gross=gross, pf=pf, pt=p, tds=t, net=gross - pf - p - t)


V, S = {}, {}
V['oct'] = {e['no']: slip(e, 'oct', e['ytd'], e['ytd_pt'], e['ytd_tax'], vendor=True, city='.4', reg=e['vreg'], pt_wrong=e['vpt_wrong']) for e in E}
S['oct'] = {e['no']: slip(e, 'oct', e['ytd'], e['ytd_pt'], e['ytd_tax']) for e in E}
# November: the vendor has repaired days and professional tax, but not the rent and not the regime
V['nov'] = {e['no']: slip(e, 'nov', e['ytd'] + V['oct'][e['no']]['gross'], e['ytd_pt'] + V['oct'][e['no']]['pt'], e['ytd_tax'] + V['oct'][e['no']]['tds'], vendor=True, city='.4', reg=e['vreg']) for e in E}
S['nov'] = {e['no']: slip(e, 'nov', e['ytd'] + S['oct'][e['no']]['gross'], e['ytd_pt'] + S['oct'][e['no']]['pt'], e['ytd_tax'] + S['oct'][e['no']]['tds']) for e in E}
K = ('gross', 'pf', 'pt', 'tds', 'net')
tot = lambda d: {k: sum(s[k] for s in d.values()) for k in K}
X['oct_v'], X['oct_s'], X['nov_v'], X['nov_s'] = tot(V['oct']), tot(S['oct']), tot(V['nov']), tot(S['nov'])
diff = lambda m: {n: {k: S[m][n][k] - V[m][n][k] for k in K} for n in S[m] if any(S[m][n][k] != V[m][n][k] for k in K)}
X['oct_d'], X['nov_d'] = len(diff('oct')), len(diff('nov'))

# which regime would have been the cheaper one for the 14, for the whole year
X['regime'] = []
for e in OLDS:
    yr = 12 * D_(e['g'])
    o, n = r0(tax_old(yr - 12 * pt(e['state'], e['sex'], e['g']), papers(e, '.5'))), r0(tax_new(yr))
    X['regime'].append((e['no'], e['name'], e['g'], o, n, o - n))
X['better_new'] = [r for r in X['regime'] if r[5] > 0]
X['better_old'] = [r for r in X['regime'] if r[5] < 0]
X['habit'] = sum(r[5] for r in X['better_new'])

# ================================================================ December, for real. What was paid by the vendor until November is the truth
PAID = {e['no']: dict(gross=e['ytd'] + V['oct'][e['no']]['gross'] + V['nov'][e['no']]['gross'], pt=e['ytd_pt'] + V['oct'][e['no']]['pt'] + V['nov'][e['no']]['pt'], tds=e['ytd_tax'] + V['oct'][e['no']]['tds'] + V['nov'][e['no']]['tds']) for e in E}
for e in UP:
    e['g_new'] = r0(D_(e['g']) * D_('1.08') / 500) * 500
    e['arr'] = 2 * (e['g_new'] - e['g'])
JOIN = [add('Maharashtra', 'Design Engineer', 64000, doj=date(2026, 12, 1)), add('Karnataka', 'Senior Engineer', 118000, doj=date(2026, 12, 14))]
for e in JOIN:
    PAID[e['no']] = dict(gross=0, pt=0, tds=0)
    by[e['no']] = e
REG_DEC = {SWAP['no']: 'New'}  # after a talk
S['dec'] = {}
for e in E:
    q = PAID[e['no']]
    dd = 15 if e is SHA else 18 if e is JOIN[1] else None
    pg, pq = (PREV if e is NIK else (0, 0))  # his paper from the last employer came on 10 December
    s_ = slip(e, 'dec', q['gross'] + pg, q['pt'], q['tds'] + pq, g=e.get('g_new'), extra=e.get('arr', 0), reg=REG_DEC.get(e['no']), days=dd, months=1 if e is SHA else None)
    S['dec'][e['no']] = s_
X['dec'] = tot({k: v for k, v in S['dec'].items() if k != SHA['no']})
X['dec_n'] = len(S['dec']) - 1
X['sha'] = S['dec'][SHA['no']]
X['sha_paid_tax'] = PAID[SHA['no']]['tds']
X['grat'] = r0(D_(SHA['g']) / 2 * 15 / 26 * 7)
X['leave'] = r0(D_(SHA['g']) / 30 * 14)
X['ff'] = X['sha']['net'] + X['grat'] + X['leave']
X['arr'] = sum(e['arr'] for e in UP)
X['nik'] = (S['dec'][NIK['no']]['tds'], r0(tax_new(PAID[NIK['no']]['gross'] + 4 * D_(NIK['g']) + PREV[0])) - PREV[1])
X['back'] = [(e['no'], e['name'], V['nov'][e['no']]['tds'], S['dec'][e['no']]['tds']) for e in OLDS]

# ================================================================ client files
fd = lambda d: f'{d:%d-%b-%Y}'
rows = [['#Setuvahan Consulting Engineers, staff list, September 2026'], [], ['#Code', 'Name', 'M/F', 'Office', 'Designation', 'Joined', 'Born', 'Gross a month', 'Bank account', 'IFSC']]
acc = {}
for e in E:
    acc[e['no']] = '0' + ''.join(str(rnd.randrange(10)) for _ in range(11))
for e in [e for e in E if e not in JOIN]:
    rows.append([e['no'], e['name'], e['sex'], e['city'], e['job'], e['doj'], e['dob'], e.get('g_old', e['g']), acc[e['no']], 'EXMP0000411'])
sheet(os.path.join(OUT, 'Staff list.xlsx'), {'Staff': rows})
write_csv(os.path.join(OUT, 'imp-49-staff.csv'), [[(fd(v) if isinstance(v, date) else v) for v in r] for r in plain(rows[2:])])
now = [e for e in E if e not in JOIN]
reg_ = lambda m: [[f'#Vetanika Payroll Services, register {m}'], [], ['#Code', 'Name', 'Office', 'Days', 'Basic', 'House rent allowance', 'Special allowance', 'Gross', 'PF', 'Professional tax', 'Income tax', 'Net']] + [[e['no'], e['name'], e['city'], v['days'], v['basic'], v['hra'], v['spec'], v['gross'], v['pf'], v['pt'], v['tds'], v['net']] for e in now for v in [V[{'October 2026': 'oct', 'November 2026': 'nov'}[m]][e['no']]]]
ytd = [['#Vetanika Payroll Services, April to September 2026'], [], ['#Code', 'Name', 'Gross', 'Professional tax', 'Income tax', 'Tax regime']] + [[e['no'], e['name'], int(e['ytd']), e['ytd_pt'], e['ytd_tax'], e['vreg']] for e in now]
sheet(os.path.join(OUT, 'Vendor registers.xlsx'), {'April to September': ytd, 'October': reg_('October 2026'), 'November': reg_('November 2026')})
write_csv(os.path.join(OUT, 'imp-49-vendor-april-september.csv'), plain(ytd[2:]))
write_csv(os.path.join(OUT, 'imp-49-vendor-october.csv'), plain(reg_('October 2026')[2:]))
write_csv(os.path.join(OUT, 'imp-49-vendor-november.csv'), plain(reg_('November 2026')[2:]))
dec_ = [['Code', 'Name', 'Regime they told HR', 'Rent a month', 'Savings (PPF, insurance, funds)', 'Health insurance', 'Pension scheme', 'Interest on home loan']] + [[e['no'], e['name'], 'old', e['rent'] or '', e['c80'], e['d80'], e['nps'] or '', e['loan'] or ''] for e in sorted(OLDS, key=lambda e: e['no'])]
write_csv(os.path.join(OUT, 'imp-49-old-regime-papers.csv'), plain(dec_))
lp = [['Month', 'Code', 'Name', 'Days without pay']] + [[{'oct': 'October', 'nov': 'November'}[m], n, by[n]['name'], d] for m in ('oct', 'nov') for n, d in sorted(LOP[m].items())]
write_csv(os.path.join(OUT, 'imp-49-days-without-pay.csv'), plain(lp))
dq = [['What', 'Code', 'Name', 'Detail', 'From']] + [['Days without pay', n, by[n]['name'], d, 'December'] for n, d in sorted(LOP['dec'].items())] + [['Raise', e['no'], e['name'], e['g_new'], '01-Oct-2026'] for e in UP] + [['New', e['no'], e['name'], f"{e['job']}, {e['city']}, {'female' if e['sex'] == 'F' else 'male'}, born {fd(e['dob'])}, gross {e['g']}, new regime", fd(e['doj'])] for e in JOIN] + [['Leaves', SHA['no'], SHA['name'], '14 days of leave left', '15-Dec-2026']]
write_csv(os.path.join(OUT, 'imp-49-december.csv'), plain(dq))

# ---------------------------------------------------------------- why October differs
do, dn = diff('oct'), diff('nov')
why = lambda n: 'swap' if n == SWAP['no'] else 'pt' if by[n]['vpt_wrong'] else 'rent' if by[n]['rent'] and by[n]['reg'] == 'Old' and n not in LOP['oct'] else 'both' if by[n]['rent'] and by[n]['reg'] == 'Old' else 'days'
X['why'] = Counter(why(n) for n in do)
X['why_nov'] = {n: (by[n]['name'], d['tds']) for n, d in dn.items()}
X['oct_net'], X['nov_net'] = X['oct_s']['net'] - X['oct_v']['net'], X['nov_s']['net'] - X['nov_v']['net']
X['oct_tds'], X['nov_tds'] = X['oct_s']['tds'] - X['oct_v']['tds'], X['nov_s']['tds'] - X['nov_v']['tds']
X['rent_n'] = X['why']['rent'] + X['why']['both']
X['rent_month'] = -sum(d['tds'] for n, d in dn.items() if by[n]['rent'] and n != SWAP['no'])
X['rent_over'] = {}
for e in OLDS:
    if e['rent'] and e is not SWAP:
        yr = 12 * D_(e['g'])
        X['rent_over'][e['no']] = (e['name'], PAID[e['no']]['tds'], r0(tax_old(yr - 12 * pt(e['state'], e['sex'], e['g']), papers(e, '.5'))), r0(tax_old(yr - 12 * pt(e['state'], e['sex'], e['g']), papers(e, '.4'))))
X['rent_year'] = sum(v[3] - v[2] for v in X['rent_over'].values())
X['pt_wrong'] = sum(e['ytd_pt'] + V['oct'][e['no']]['pt'] for e in E if e.get('vpt_wrong'))
X['master'] = (RAISED['no'], RAISED['name'], RAISED['g_old'], RAISED['g'])
X['jan'] = dict(corr=LOP['dec'] and next(iter(LOP['dec'])), day=D_(by[next(iter(LOP['dec']))]['g']) / 31)

if __name__ == '__main__':
    for k, v in X.items():
        print(k, v)
    for m in ('oct', 'nov'):
        for n, d in diff(m).items():
            print(m, n, by[n]['name'], by[n]['state'][:3], by[n]['g'], by[n]['reg'], by[n]['rent'], 'lop', LOP[m].get(n), d, 'site', S[m][n]['tds'], 'vendor', V[m][n]['tds'])
    for r in X['back']:
        print('BACK', r)
    print('LOP', LOP, 'raise', [e['no'] for e in UP], RAISED['no'], SWAP['no'], NIK['no'], SHA['no'], MR['no'])
    n_ = inr
    o_, v_ = X['oct_s'], X['oct_v']
    lab = {'gross': 'Gross', 'pf': 'Provident fund', 'pt': 'Professional tax', 'tds': 'Income tax'}
    N_ = {f'oct_{k}': f'| {lab[k]} | {n_(v_[k])} | {n_(o_[k])} | {n_(o_[k] - v_[k])} |' for k in lab}
    N_.update(oct_net=f'| **{n_(v_["net"])}** | **{n_(o_["net"])}** | **{n_(X["oct_net"])}** |', oct_n=f'**{X["oct_d"]} people differ. Four reasons:**', rent=f'| {X["rent_n"]} | The site |', pt_=f'{n_(X["pt_wrong"])} in all', nov_g=f'Gross {n_(X["nov_s"]["gross"])}, provident fund {n_(X["nov_s"]["pf"])}, professional tax {n_(X["nov_s"]["pt"])}', nov_t=f'vendor {n_(X["nov_v"]["tds"])}, site {n_(X["nov_s"]["tds"])}', nov_n=f'vendor {n_(X["nov_v"]["net"])}, site {n_(X["nov_s"]["net"])}', nov_d=f'**{X["nov_d"]} differ:**', rent_month=f'{n_(X["rent_month"])} a month together', rent_year=f'For the whole year {n_(X["rent_year"])} too much', habit=f'**{n_(X["habit"])}** a year',
              dec_g=f'| Gross | {n_(X["dec"]["gross"])} |', dec_pf=f'| Provident fund, staff share | {n_(X["dec"]["pf"])} |', dec_pt=f'| Professional tax | {n_(X["dec"]["pt"])} |', dec_t=f'| Income tax | {n_(X["dec"]["tds"])} |', dec_n=f'| **To the bank** | **{n_(X["dec"]["net"])}** |', dec_p=f'December, {X["dec_n"]} people', sha=f'gross {n_(X["sha"]["gross"])}', sha_n=f'| {n_(X["sha"]["net"])} |', grat=f'| {n_(X["grat"])} |', leave=f'| {n_(X["leave"])} |', ff=f'| **{n_(X["ff"])}** |', sha_t=n_(X['sha_paid_tax']), arr=n_(X['arr']), nik=f'**{n_(X["nik"][0])}**', nik2=n_(X['nik'][1]), prev=n_(PREV[0]),
              open_=n_(sum(e['ytd_tax'] for e in E if e not in JOIN)), paid=n_(sum(v['tds'] for v in PAID.values())), corr='4,645.16', master=f'stands with {n_(X["master"][2])}. The register pays {n_(X["master"][3])}', mr=f'{S["dec"][MR["no"]]["tds"]} a month', kv=f'Kavya Shetty {n_(PAID["SCE141"]["tds"])}, for Deekshith Acharya {n_(PAID["SCE143"]["tds"])}', kv2=f'Kavya Shetty\'s tax is {n_(S["dec"]["SCE141"]["tds"])} (November: {n_(V["nov"]["SCE141"]["tds"])}). Deekshith Acharya {n_(S["dec"]["SCE143"]["tds"])} ({n_(V["nov"]["SCE143"]["tds"])})')
    for r in X['better_new']:
        N_[f'hab_{r[0]}'] = f'| {r[1]} | {n_(r[3])} | {n_(r[4])} | {n_(r[5])} |'
    for k_, r in X['rent_over'].items():
        if r[3] > r[2]:
            N_[f'rent_{k_}'] = r[0]
    assert str(round(X['jan']['day'], 2)) == '4645.16'
    check_notes(('imp-49-setuvahan-coach-notes.md', N_), ('imp-49-setuvahan-client-pack.md', {}))
