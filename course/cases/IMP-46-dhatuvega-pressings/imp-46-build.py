"""Build the client files and the expected numbers for IMP-46 Dhatuvega Pressings.

A factory with three rotating shifts, a punch machine, overtime and a 26-day wage rule. All people and figures are fictional practice data.
Run: python3 imp-46-build.py   (writes files/ and prints the expected numbers)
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
rnd = random.Random(4646)
X = {}
whole = lambda x: D(x).quantize(D(1), rounding=ROUND_HALF_EVEN)
N = lambda d: date(2026, 11, d)

# ---------------------------------------------------------------- the calendar
CLOSED = {N(9): 'Diwali', N(10): 'Diwali'}
WORK = [N(d) for d in range(1, 31) if N(d).weekday() != 6 and N(d) not in CLOSED]
assert len(WORK) == 23
SHIFT = {'A': (6, 14), 'B': (14, 22), 'C': (22, 30)}
WEEKS = [(N(2), N(7)), (N(11), N(14)), (N(16), N(21)), (N(23), N(28)), (N(30), date(2026, 12, 5))]
ROTA = {'Red': 'ACBAC', 'Blue': 'BACBA', 'Green': 'CBACB'}  # A, then nights, then B
week_of = lambda d: next(i for i, (a, b) in enumerate(WEEKS) if a <= d <= b)

# ---------------------------------------------------------------- 142 people on the roll
RATE = {'Helper': 16640, 'Operator': 18200, 'Welder': 20800, 'Setter': 21840, 'Supervisor': 28600, 'Clerk': 23400, 'Engineer': 36400, 'Manager': 78000}
assert all(r % 26 == 0 for r in RATE.values())
SPLIT = {'Basic and DA': 70, 'House Rent Allowance': 20, 'Conveyance': 10}
MULT = 2  # twice the rate: section 27 of the OSH Code
LWF_CAP = 35  # Haryana, from 1 January 2026
in_esi = lambda e: e['rate'] * SPLIT['Basic and DA'] <= 21000 * 100  # since 21 Nov 2025 ESI looks at Basic and DA (Code on Social Security, section 2(88))
hourly = lambda job: D(RATE[job]) * 70 / 100 / 26 / 8
M1 = 'Ajit Amar Anil Ashok Balbir Bijender Brijesh Chander Deepak Devender Dinesh Gaurav Girish Harish Hari Inder Jagdish Jitender Kamal Karan Kishan Krishan Lalit Mahesh Manoj Mohit Mukesh Naresh Naveen Om Pankaj Parveen Pradeep Rajbir Rajesh Rakesh Ram Ravi Rohtash Sanjay Satish Shyam Sonu Sube Sudhir Sunil Surender Sushil Tara Umesh Vijay Vikas Vinod Virender Yogesh Zakir'.split()
L1 = 'Ahlawat Bhati Chauhan Dahiya Dalal Gahlot Gujjar Hooda Jangra Kadyan Kaushik Khatana Kumar Lohia Malik Nagar Nain Pal Panchal Rawat Saini Sehrawat Sharma Singh Tanwar Tewatia Tomar Tyagi Verma Yadav'.split()
E, used = [], set()


def nm():
    while True:
        n = f'{rnd.choice(M1)} {rnd.choice(L1)}'
        if n not in used:
            used.add(n)
            return n


def add(dept, job, group=None, name=None, doj=None, last=None):
    e = dict(no=f'D{len(E) + 201}', enroll=1001 + len(E), name=name or nm(), dept=dept, job=job, group=group, rate=RATE[job], doj=doj or date(2009 + rnd.randrange(17), rnd.randrange(1, 13), rnd.randrange(1, 28)), dob=date(rnd.randrange(1970, 2004), rnd.randrange(1, 13), rnd.randrange(1, 28)), last=last)
    if e['dob'].year > e['doj'].year - 19:
        e['dob'] = e['dob'].replace(year=e['doj'].year - 19)
    used.add(e['name'])
    E.append(e)
    return e


G = ('Red', 'Blue', 'Green')
k = 0
for dept, job, n in (('Press Shop', 'Helper', 22), ('Press Shop', 'Operator', 24), ('Press Shop', 'Setter', 6), ('Welding', 'Helper', 9), ('Welding', 'Welder', 24), ('Paint Shop', 'Helper', 11), ('Paint Shop', 'Operator', 8), ('Tool Room', 'Setter', 12)):
    for _ in range(n):
        add(dept, job, G[k % 3])
        k += 1
for dept, job, n in (('Press Shop', 'Supervisor', 3), ('Welding', 'Supervisor', 2), ('Paint Shop', 'Supervisor', 1), ('Tool Room', 'Engineer', 3), ('Office', 'Clerk', 8), ('Office', 'Engineer', 4)):
    for _ in range(n):
        add(dept, job)
HRX = add('Office', 'Engineer', name='Kavita Bhardwaj')
PLANT = add('Office', 'Manager', name='Ranbir Dagar')
ACC = add('Office', 'Engineer', name='Pramod Goel')
workers = [e for e in E if e['group']]
staff = [e for e in E if not e['group']]
J1 = add('Press Shop', 'Helper', 'Blue', doj=N(16))
J2 = add('Welding', 'Welder', 'Green', doj=N(23))
GONE = workers[17]
GONE['last'] = N(14)
workers += [J1, J2]
assert len(E) == 142 and Counter(bool(e['group']) for e in E) == {True: 118, False: 24}, (len(E), len(workers))
by = {e['no']: e for e in E}
OLDMAN = dict(enroll=J1['enroll'], name='Roshan Lohia', left=date(2026, 9, 12))  # his number was given to J1

# ---------------------------------------------------------------- who was there
here = lambda e, d: e['doj'] <= d and (e['last'] is None or d <= e['last'])
absent, halfday = {}, {}
for e in E:
    pool = [d for d in WORK if here(e, d) and d != N(30)]
    z = rnd.random()
    if e in (PLANT, HRX, ACC, J1, J2, GONE) or z < .55:
        continue
    absent[e['no']] = sorted(rnd.sample(pool, rnd.choice([1, 1, 1, 2, 2, 3]) if e['group'] else 1))
quiet = [e for e in workers if e['no'] not in absent and e not in (J1, J2, GONE)]
for e, d in zip(quiet[46:50], (N(5), N(13), N(18), N(25))):
    halfday[e['no']] = d  # went home sick after about 4 hours
# punched once only. The gate book explains 9 of them
FORGOT = [(e, d) for e, d in zip(quiet[8:19], (N(3), N(4), N(6), N(12), N(13), N(17), N(19), N(20), N(24), N(26), N(27)))]
NOSLIP = FORGOT[4], FORGOT[8]  # punched in and went away again
SLIP = [x for x in FORGOT if x not in NOSLIP]

# ---------------------------------------------------------------- overtime
sh = lambda e, d: ROTA[e['group']][week_of(d)]
free = lambda e, d: here(e, d) and d not in absent.get(e['no'], []) and halfday.get(e['no']) != d and (e, d) not in FORGOT
OT = []  # employee, date, hours, kind
SUNDAY = N(22)
press = [e for e in workers if e['dept'] == 'Press Shop' and e not in (GONE, J1)]
for e in [x for x in press if x['group'] == 'Green'][:12]:  # the others came home from B or C a few hours before
    OT.append((e, SUNDAY, D(8), 'Sunday, die change'))
DOUBLE = [(e, d) for e, d in ((quiet[21], N(4)), (quiet[24], N(18)), (quiet[27], N(26))) if free(e, d)]
for e, d in DOUBLE:
    OT.append((e, d, D(8), 'Next shift did not come'))
used_ot = {(e['no'], d) for e, d, *_ in OT}
while len(OT) < 66:
    e, d = rnd.choice(workers), rnd.choice(WORK[:-1])
    if free(e, d) and (e['no'], d) not in used_ot and sh(e, d) != 'C' and e not in (GONE, J1, J2) and e['no'] not in halfday:
        used_ot.add((e['no'], d))
        OT.append((e, d, D(rnd.choice([2, 2, 3, 4, 4])), rnd.choice(['Urgent order', 'Machine breakdown', 'Loading', 'Urgent order'])))
FAKE_MAN = next(e for e in quiet[30:] if e['dept'] == 'Welding' and all(free(e, d) and (e['no'], d) not in used_ot for d in (N(12), N(19), N(26))))
FAKE = [(FAKE_MAN, d, D(4), 'Urgent order') for d in (N(12), N(19), N(26))]
BREAK = N(17)
LOST = [(e, BREAK, D(2), 'Press 4 breakdown') for e in [x for x in press if free(x, BREAK) and (x['no'], BREAK) not in used_ot and sh(x, BREAK) == 'A'][:2]]
idle = []  # stayed for a lift home: no work, no entry
for d in (N(13), N(20), N(25)):
    idle.append(next((e, d) for e in quiet[52:] if free(e, d) and sh(e, d) != 'C' and (e['no'], d) not in used_ot and e not in [x for x, _ in idle]))
PAID = OT + LOST
ot_h = Counter()
for e, d, h, w in PAID:
    ot_h[e['no']] += h
stay = {(e['no'], d): h for e, d, h, w in OT + LOST if d != SUNDAY}
stay.update({(e['no'], d): D(2) for e, d in idle})
X['ot_hours'], X['ot_rows_file'], X['ot_people'] = sum(h for *_, h, _ in PAID), len(OT) + len(FAKE), len(ot_h)
X['ot_file_hours'] = sum(h for *_, h, _ in OT + FAKE)

# ---------------------------------------------------------------- punches
P = []  # enroll, datetime, gate


def punch(e, d, h, m, gate=None, twice=False):
    t = datetime(d.year, d.month, d.day) + timedelta(hours=h, minutes=m, seconds=rnd.randrange(60))
    P.append((e['enroll'], t, gate or ('GATE-2' if e['dept'] in ('Paint Shop', 'Welding') else 'GATE-1')))
    if twice:
        P.append((e['enroll'], t + timedelta(seconds=rnd.randrange(4, 50)), P[-1][2]))


late = Counter()
for e in E:
    for d in WORK:
        if not here(e, d) or d in absent.get(e['no'], []):
            continue
        a, b = SHIFT[sh(e, d)] if e['group'] else (9, 17.5)
        came = rnd.choice([-22, -18, -15, -12, -9, -7, -5, -4, -2, 0, 3])
        if rnd.random() < .035:
            came = rnd.randrange(12, 45)
            late[e['no']] += 1
        left = rnd.randrange(1, 13)
        tw = rnd.random() < .02
        punch(e, d, a, came, twice=tw)
        if (e, d) in FORGOT:
            continue
        if halfday.get(e['no']) == d:
            punch(e, d, a + 4, rnd.randrange(5, 40))
        else:
            punch(e, d, float(b) + float(stay.get((e['no'], d), 0)), left)
for e, d, h, w in OT:
    if d == SUNDAY:
        punch(e, d, 6, rnd.randrange(-15, 3))
        punch(e, d, 14, rnd.randrange(1, 10))
for e in [x for x in workers if x['group'] == 'Blue' and x['doj'] < N(1)][:-1]:  # Saturday night 31 October ends on 1 November
    punch(e, N(1), 6, rnd.randrange(1, 12))
CONTRACT = [dict(enroll=9001 + i, dept='Paint Shop' if i % 2 else 'Press Shop', name=f'BM {i + 1:02d}') for i in range(24)]
X['contract_days'] = 0
for c in CONTRACT:
    for d in WORK:
        if rnd.random() < .06:
            continue
        X['contract_days'] += 1
        punch(c, d, 6, rnd.randrange(-20, 5))
        punch(c, d, 14, rnd.randrange(1, 15))
P.sort(key=lambda p: (p[1], p[0]))
END = datetime(2026, 12, 1)
FIRST, LASTN = [p for p in P if p[1] < END], [p for p in P if p[1] >= END]
X['punches'], X['punch_late_file'], X['punch_contract'] = len(FIRST), len(LASTN), sum(p[0] > 9000 for p in P)
X['punch_oct'] = sum(p[1].date() == N(1) for p in P)
X['late_people3'] = sum(v >= 3 for v in late.values())
X['late_marks'] = sum(late.values())

# ---------------------------------------------------------------- attendance and wages
CAN = {}
for e in E:
    if e['group'] and e not in (J2,) and rnd.random() < .7:
        CAN[e['no']] = 30 * rnd.randrange(6, 21)
bad_day = Counter()
for n, L in absent.items():
    bad_day[n] += len(L)
for n in halfday:
    bad_day[n] += D('0.5')
for e, d in NOSLIP:
    bad_day[e['no']] += 1
worked = lambda e: sum(here(e, d) for d in WORK)


def paid_days(e, bad=bad_day):
    """26 less what is missing. Who joined or left in the month gets only the days on the roll."""
    if e['doj'] > N(1) or e['last']:
        return D(worked(e)) - D(bad.get(e['no'], 0))
    return D(26) - D(bad.get(e['no'], 0))


def wage(e, days, ot, lwf=True, canteen=True, esi_old=False):
    """esi_old: the consultant's way, 0.75% of the whole pay for a wage up to 21,000."""
    r = {k: whole(D(e['rate']) * p / 100 * days / 26) for k, p in SPLIT.items()}
    r['Overtime'] = money(ot)
    g = sum(r.values())
    r.update(gross=g, pf=whole(min(r['Basic and DA'], D(25000)) * D('0.12')), esi=D(math.ceil(round((g if esi_old else r['Basic and DA']) * D('0.0075'), 2))) if (e['rate'] <= 21000 if esi_old else in_esi(e)) else D(0),
             lwf=whole(min(D(LWF_CAP), g * D('0.002'))) if lwf else D(0), canteen=D(CAN.get(e['no'], 0)) if canteen else D(0))
    r['net'] = g - r['pf'] - r['esi'] - r['lwf'] - r['canteen']
    return r


ot_pay = {n: money(D(h) * hourly(by[n]['job']) * MULT) for n, h in ot_h.items()}
nov = {e['no']: wage(e, paid_days(e), ot_pay.get(e['no'], 0)) for e in E}
KEYS = ('Basic and DA', 'House Rent Allowance', 'Conveyance', 'Overtime', 'gross', 'pf', 'esi', 'lwf', 'canteen', 'net')
T = lambda z: {k: sum(v[k] for v in z.values()) for k in KEYS}
X['nov'] = T(nov)
X['absent_days'] = sum(D(v) for v in bad_day.values())
X['dept'] = {d: (sum(nov[e['no']]['gross'] for e in E if e['dept'] == d), sum(1 for e in E if e['dept'] == d)) for d in ('Press Shop', 'Welding', 'Paint Shop', 'Tool Room', 'Office')}
assert all(2 * v['Basic and DA'] >= v['gross'] for v in nov.values())  # nothing to add back: the rest is never more than half
X['esi_wages'] = sum(v['Basic and DA'] for n, v in nov.items() if in_esi(by[n]))
X['esi_er'], X['esi_n'] = whole(X['esi_wages'] * D('0.0325')), sum(in_esi(e) for e in E)
X['esi_new_n'] = X['esi_n'] - sum(e['rate'] <= 21000 for e in E)

# ---------------------------------------------------------------- the consultant's register, step by step
raw_bad = Counter(bad_day)
for e, d in SLIP:
    raw_bad[e['no']] += 1  # one punch = absent, for him
con_ot = Counter()
for e, d, h, w in OT + FAKE:
    con_ot[e['no']] += h


def register(slips=False, ot=con_ot, mult=1, lwf=False, joiner=False, esi_old=True):
    return {e['no']: wage(e, paid_days(e, bad_day if slips else raw_bad), money(D(ot.get(e['no'], 0)) * hourly(e['job']) * mult), lwf=lwf, esi_old=esi_old) for e in E if joiner or e is not J2}


steps = [('his register', register()), ('nine forgotten punches', register(slips=True)), ('three overtime entries that no punch supports', register(True, {k: v for k, v in Counter({n: con_ot[n] - (12 if n == FAKE_MAN['no'] else 0) for n in con_ot}).items() if v})),
         ('two overtime entries that were missing', register(True, ot_h)), ('overtime at double rate', register(True, ot_h, 2)), ('the joiner of 23 November', register(True, ot_h, 2, joiner=True)), ('labour welfare fund', register(True, ot_h, 2, True, True)), ('ESI on Basic and DA', register(True, ot_h, 2, True, True, False))]
X['steps'] = [(t, T(z)['gross'], T(z)['net']) for t, z in steps]
assert T(steps[-1][1]) == X['nov']
X['con_gross'], X['con_net'] = X['steps'][0][1:]
con = steps[0][1]

# what the ready overtime (Allow Overtime on the shift) would pay: every minute between the first and the last punch above 8 hours
span = {}
for a_, t, g_ in P + [(e['enroll'], datetime(d.year, d.month, d.day) + timedelta(hours=SHIFT[sh(e, d)][1], minutes=5), 'book') for e, d in SLIP]:
    if a_ > 9000 or t < datetime(2026, 11, 2, 4):
        continue
    e = E[a_ - 1001]
    if not e['group']:
        continue
    d = next((d for d in ((t - timedelta(days=i)).date() for i in (0, 1)) if d in WORK and here(e, d) and timedelta(hours=-1) <= t - (datetime(d.year, d.month, d.day) + timedelta(hours=SHIFT[sh(e, d)][0])) <= timedelta(hours=16.5)), None)
    if d:
        span.setdefault((e['no'], d), []).append(t)
over = {k: round((max(v) - min(v)).total_seconds() / 3600, 2) - 8 for k, v in span.items() if len(v) > 1}
over = {k: h for k, h in over.items() if h > 0}
paid_key = {(e['no'], d) for e, d, *_ in PAID}
X['auto_days'], X['auto_pay'] = len(over), whole(sum(D(round(h, 4)) * hourly(by[n]['job']) * 2 for (n, d), h in over.items()))
X['auto_free_days'], X['auto_free_pay'] = sum(k not in paid_key for k in over), whole(sum(D(round(h, 4)) * hourly(by[k[0]]['job']) * 2 for k, h in over.items() if k not in paid_key))
X['pf_wages'] = sum(min(v['Basic and DA'], D(25000)) for v in nov.values())
X['pf_both'], X['lwf_er'] = X['nov']['pf'] * 2, X['nov']['lwf'] * 2
X['double_extra'] = X['steps'][4][1] - X['steps'][3][1]
X['fake_pay'] = 12 * hourly(FAKE_MAN['job']) * 2
X['bill_days'] = 24 * 23
X['bill_much'] = X['bill_days'] - X['contract_days']
X['bill_rs'] = X['bill_much'] * 640
pick = lambda c: next(e for e in workers if c(e))
clean = lambda e: e['no'] not in bad_day and e['no'] not in ot_h and here(e, N(2)) and here(e, N(30)) and e['no'] in CAN
X['pick'] = [('Helper, full month', pick(lambda e: clean(e) and e['job'] == 'Helper')), ('Operator, full month', pick(lambda e: clean(e) and e['job'] == 'Operator')), ('Welder, full month', pick(lambda e: clean(e) and e['job'] == 'Welder')), ('Setter, full month', pick(lambda e: clean(e) and e['job'] == 'Setter')),
             ('2 days absent', pick(lambda e: bad_day.get(e['no']) == 2 and e['no'] not in ot_h)), ('half a day', pick(lambda e: bad_day.get(e['no']) == D('0.5') and e['no'] not in ot_h)), ('double shift on the 18th', DOUBLE[1][0]), ('overtime that nobody punched', FAKE_MAN), ('left on the 14th', GONE), ('joined on the 16th', J1), ('joined on the 23rd', J2), ('Plant head', PLANT)]

# ================================================================ client files
jobs = [['#Dhatuvega Pressings - people on the roll, 30 November 2026'], [], ['#Code', 'Punch no', 'Name', 'Department', 'Post', 'Group', 'Monthly wage', 'Joined', 'Born', 'Left']]
sty = lambda d, i: '' if d is None else d if i % 4 else d.strftime('%d/%m/%Y')
for i, e in enumerate(E):
    jobs.append([e['no'], e['enroll'], e['name'] if i % 8 else e['name'].upper(), {'Press Shop': ['Press Shop', 'PRESS', 'Press shop'], 'Welding': ['Welding', 'Weld', 'Welding']}.get(e['dept'], [e['dept']] * 3)[i % 3], e['job'], e['group'] or 'General', e['rate'], sty(e['doj'], i), sty(e['dob'], i + 1), sty(e['last'], 1)])
jobs.append(['D118', OLDMAN['enroll'], OLDMAN['name'], 'Press Shop', 'Helper', 'Blue', 16640, date(2021, 2, 8), date(1988, 5, 14), OLDMAN['left']])
rota = [['#Shift plan'], ['A 06:00 to 14:00, B 14:00 to 22:00, C 22:00 to 06:00. General 09:00 to 17:30'], ['#From', 'To', 'Red', 'Blue', 'Green']] + [[a, b, *[ROTA[g][i] for g in G]] for i, (a, b) in enumerate(WEEKS)]
otr = [['#Overtime register November 2026 (written by the supervisors)'], [], ['#Date', 'Code', 'Name', 'Hours', 'Reason', 'Supervisor']]
SUP = {'Press Shop': 'Satbir', 'Welding': 'Tej Pal', 'Paint Shop': 'Mahipal', 'Tool Room': 'Satbir'}
for e, d, h, w in sorted(OT + FAKE, key=lambda r: (r[1], r[0]['no'])):
    otr.append([d, e['no'], e['name'], h, w, SUP[e['dept']]])
otr += [[], ['#TOTAL', '', '', X['ot_file_hours']]]
gate = [['#Gate book: forgot to punch'], [], ['#Date', 'Code', 'Name', 'Came', 'Left', 'Signed by']]
for e, d in sorted(SLIP, key=lambda r: r[1]):
    a, b = SHIFT[sh(e, d)]
    gate.append([d, e['no'], e['name'], 'punched', f'{b % 24:02d}:05', SUP[e['dept']]])
ctn = [['#Canteen November 2026: 30 a meal, cut from the wage'], [], ['#Code', 'Name', 'Meals', 'Amount']] + [[n, by[n]['name'], v // 30, v] for n, v in CAN.items()]
ctn += [[], ['#TOTAL', '', sum(CAN.values()) // 30, sum(CAN.values())]]
sheet(os.path.join(OUT, 'Dhatuvega people and registers.xlsx'), {'People': jobs, 'Shift plan': rota, 'Overtime': otr, 'Gate book': gate, 'Canteen': ctn})
cr = [['#Wage register November 2026 - R K Consultants'], ['Computed from the machine. Overtime at single rate. PF 12% of basic. ESI 0.75% of the gross, for wages up to 21,000'], ['#Code', 'Name', 'Wage', 'Days paid', 'OT hours', 'Basic and DA', 'HRA', 'Conveyance', 'Overtime', 'Gross', 'PF', 'ESI', 'Canteen', 'Net']]
for e in E:
    if e is J2:
        continue
    v = con[e['no']]
    cr.append([e['no'], e['name'], e['rate'], paid_days(e, raw_bad), con_ot.get(e['no'], 0), *[v[k] for k in ('Basic and DA', 'House Rent Allowance', 'Conveyance', 'Overtime', 'gross', 'pf', 'esi', 'canteen', 'net')]])
tc = T(con)
cr += [[], ['#TOTAL', '', '', '', sum(con_ot.values()), *[tc[k] for k in ('Basic and DA', 'House Rent Allowance', 'Conveyance', 'Overtime', 'gross', 'pf', 'esi', 'canteen', 'net')]]]
sheet(os.path.join(OUT, 'Wage register November - consultant.xlsx'), {'November': cr})
pr = lambda L: [['Punch no', 'Date and time', 'Machine']] + [[a, t.strftime('%Y-%m-%d %H:%M:%S'), g] for a, t, g in L]
write_csv(os.path.join(OUT, 'imp-46-punches-november.csv'), pr(FIRST))
write_csv(os.path.join(OUT, 'imp-46-punches-1-december.csv'), pr(LASTN))
txt = lambda R: [[(f'{v:%d-%b-%Y}' if isinstance(v, date) else v) for v in r] for r in plain(R)]
for n_, r in (('people', jobs), ('shift-plan', rota), ('overtime-register', otr), ('gate-book', gate), ('canteen', ctn), ('consultant-register', cr)):
    write_csv(os.path.join(OUT, f'imp-46-{n_}.csv'), txt(r))

if __name__ == '__main__':
    print({k: (str(v) if isinstance(v, Decimal) else v) for k, v in X.items() if k not in ('pick', 'steps', 'nov', 'dept')})
    print('NOV', {k: str(v) for k, v in X['nov'].items()})
    print('DEPT', {k: (str(a), b) for k, (a, b) in X['dept'].items()})
    for t, g, n in X['steps']:
        print('STEP', t, g, n)
    for w, e in X['pick']:
        print(w, e['no'], e['name'], e['job'], e['group'], 'days', paid_days(e), 'ot', ot_h.get(e['no'], 0), {k: str(v) for k, v in nov[e['no']].items()})
    print('FAKE', FAKE_MAN['no'], FAKE_MAN['name'], 'LOST', [(e['no'], e['name']) for e, *_ in LOST], 'IDLE', [(e['no'], e['name'], str(d)) for e, d in idle], 'NOSLIP', [(e['no'], e['name'], str(d)) for e, d in NOSLIP], 'DOUBLE', [(e['no'], e['name'], str(d), sh(e, d)) for e, d in DOUBLE])
    n = {f'nov {k}': v for k, v in X['nov'].items()}
    n.update({f'step {t} {i}': v for t, *z in X['steps'] for i, v in enumerate(z)})
    n.update({f'shop {k}': v[0] for k, v in X['dept'].items()})
    n.update({f'{w} {k}': nov[e['no']][k] for w, e in X['pick'] for k in ('gross', 'pf', 'esi', 'net')})
    n.update({k: X[k] for k in ('punches', 'punch_late_file', 'punch_contract', 'punch_oct', 'ot_hours', 'ot_file_hours', 'esi_wages', 'esi_er', 'pf_wages', 'pf_both', 'lwf_er', 'double_extra', 'fake_pay', 'bill_days', 'contract_days', 'bill_rs', 'auto_days', 'auto_pay', 'auto_free_pay')})
    check_notes(('imp-46-dhatuvega-coach-notes.md', n), ('imp-46-dhatuvega-client-pack.md', {}))
    print('HALF', {k: str(v) for k, v in halfday.items()}, 'SLIP', [(e['no'], str(d), sh(e, d)) for e, d in SLIP])
