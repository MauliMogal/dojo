"""Build the client files and the expected numbers for IMP-40 Taralipi Software.

Leave, holidays, work from home and expense claims for 46 people. No payroll. All people and figures are fictional practice data.
Run: python3 imp-40-build.py   (writes files/ and prints the expected numbers)
"""
import os
import random
import sys
from collections import Counter
from datetime import timedelta

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'scripts'))
from caselib import *  # noqa: E402,F403

OUT = outdir()
rnd = random.Random(4040)
X = {}
K, P = 'Kochi', 'Pune'
H = D('0.5')
half = lambda x: D(int(D(x) * 2)) / 2  # down to half days
num = lambda x: f'{D(x).normalize():f}' if D(x) else '0'

# ---------------------------------------------------------------- closed days (the client's own list)
dd = lambda t: datetime.strptime(t + ' 2026', '%d %b %Y').date()
CLOSED = {K: {dd(a): b for a, b in (('1 Jan', 'New Year'), ('26 Jan', 'Republic Day'), ('3 Apr', 'Good Friday'), ('15 Apr', 'Vishu'), ('1 May', 'May Day'), ('27 May', 'Bakrid'), ('15 Aug', 'Independence Day'), ('25 Aug', 'First Onam'), ('26 Aug', 'Thiruvonam'), ('2 Oct', 'Gandhi Jayanti'), ('20 Oct', 'Vijaya Dashami'), ('25 Dec', 'Christmas'))},
          P: {dd(a): b for a, b in (('1 Jan', 'New Year'), ('26 Jan', 'Republic Day'), ('4 Mar', 'Dhulivandan'), ('19 Mar', 'Gudi Padwa'), ('1 May', 'Maharashtra Day'), ('15 Aug', 'Independence Day'), ('14 Sep', 'Ganesh Chaturthi'), ('2 Oct', 'Gandhi Jayanti'), ('20 Oct', 'Dussehra'), ('9 Nov', 'Diwali'), ('10 Nov', 'Diwali Padwa'), ('25 Dec', 'Christmas'))}}
GIFT = [dd(t) for t in ('24 Dec', '28 Dec', '29 Dec', '30 Dec', '31 Dec')]  # Kochi closes for Christmas week. Said on 9 December
Y27 = {K: [('2027-01-01', 'New Year'), ('2027-01-26', 'Republic Day'), ('2027-03-26', 'Good Friday'), ('2027-04-15', 'Vishu'), ('2027-10-02', 'Gandhi Jayanti'), ('2027-12-24', 'Christmas Eve')],
       P: [('2027-01-01', 'New Year'), ('2027-01-26', 'Republic Day'), ('2027-03-22', 'Dhulivandan'), ('2027-10-02', 'Gandhi Jayanti'), ('2027-10-29', 'Diwali'), ('2027-12-24', 'Christmas Eve')]}


def works(office, d, gift=False):
    """Monday to Friday. Pune also works on the first Saturday of a month."""
    if d in CLOSED[office] or (gift and office == K and d in GIFT):
        return False
    return d.weekday() < 5 or (office == P and d.weekday() == 5 and d.day <= 7)


def workdays(office, a, b, gift=False):
    return D(sum(works(office, a + timedelta(days=i), gift) for i in range((b - a).days + 1)))


# ---------------------------------------------------------------- 46 people
CEO, COO, HRM = 'Thomas Kuruvilla', 'Neethu Mathew', 'Sneha Pillai'
LEADS = {'Engineering': 'Arun Varghese', 'Design': 'Fathima Rasheed', 'Testing': 'Joseph Kurian', 'Support': 'Meera Nambiar', 'Pune': 'Rohan Kulkarni'}
TEAM = [
    (K, 'Management', 'Chief Executive', [CEO]), (K, 'Management', 'Chief Operating Officer', [COO]), (K, 'Office', 'Office and People Manager', [HRM]),
    (K, 'Engineering', 'Engineering Lead', ['Arun Varghese']), (K, 'Design', 'Design Lead', ['Fathima Rasheed']), (K, 'Testing', 'Testing Lead', ['Joseph Kurian']), (K, 'Support', 'Support Lead', ['Meera Nambiar']),
    (K, 'Engineering', 'Software Engineer', 'Arjun Menon,Kiran Das,Anagha Nair,Sandeep Warrier,Jisha George,Nikhil Thampi,Reshma Babu,Vivek Shenoi,Aswin Krishnan,Gayathri Unni'.split(',')),
    (K, 'Design', 'Product Designer', 'Devika Raveendran,Alan Sebastian,Parvathy Iype,Shahana Kareem'.split(',')),
    (K, 'Testing', 'Test Engineer', 'Bibin Chacko,Lakshmi Prasad,Midhun Raj,Sruthi Haridas'.split(',')),
    (K, 'Support', 'Support Engineer', 'Vishnu Namboothiri,Aleena Paul,Harikrishnan Pai,Najma Salim,Jerin Abraham,Keerthana Suresh'.split(',')),
    (P, 'Pune', 'Pune Lead', ['Rohan Kulkarni']),
    (P, 'Pune', 'Software Engineer', 'Nikita Deshpande,Rahul Pisal,Aditi Gokhale,Sanjana Bhosale,Omkar Jagtap,Tejas Shirke,Mrunal Pathak,Saurabh Dixit,Ketaki Joglekar,Pranav Bapat'.split(',')),
    (P, 'Pune', 'Test Engineer', 'Swapnil Gaikwad,Isha Marathe,Yash Kadam,Rutuja Salvi'.split(',')),
]
FEM = set('Neethu Sneha Fathima Meera Anagha Jisha Reshma Gayathri Devika Parvathy Shahana Lakshmi Sruthi Aleena Najma Keerthana Nikita Aditi Sanjana Mrunal Ketaki Isha Rutuja'.split())
JOINED = {'Keerthana Suresh': '6 Apr', 'Shahana Kareem': '18 May', 'Yash Kadam': '1 Jul', 'Jerin Abraham': '20 Jul', 'Rutuja Salvi': '14 Sep'}  # this year
E = []
for office, team, job, names in TEAM:
    for n in names:
        doj = dd(JOINED[n]) if n in JOINED else date(2015 + rnd.randrange(11), rnd.randrange(1, 13), rnd.randrange(1, 28))
        lead = {CEO: COO, COO: CEO, HRM: COO}.get(n) or (LEADS[team] if n != LEADS[team] else COO if office == K else CEO)
        E.append(dict(no=f'T{len(E) + 11:03d}', name=n, office=office, team=team, job=job, doj=doj, dob=date(rnd.randrange(1980, 2003), rnd.randrange(1, 13), rnd.randrange(1, 28)), sex='F' if n.split()[0] in FEM else 'M', lead=lead,
                      mail=n.lower().replace(' ', '.') + '@taralipi.example'))
E[0]['doj'], E[1]['doj'] = date(2014, 6, 2), date(2014, 6, 2)
by = {e['name']: e for e in E}
assert len(E) == 46 and Counter(e['office'] for e in E) == {K: 31, P: 15}

# ---------------------------------------------------------------- the rules
EL_YEAR, EL_MONTH, SL_YEAR, CARRY = 18, D('1.5'), 8, 10


def months(e, upto=11):
    """Months with a credit. Joined by the 15th: that month counts. Later: from the next month."""
    if e['doj'].year < 2026:
        return upto
    return max(0, upto - e['doj'].month + (1 if e['doj'].day <= 15 else 0))


def sick_given(e):
    return D(SL_YEAR) if e['doj'].year < 2026 else half(D(SL_YEAR) * months(e, 12) / 12)


# ---------------------------------------------------------------- the leave register, January to November
OPEN = {e['name']: D(0) if e['doj'].year == 2026 else D(rnd.randrange(0, 21)) / 2 for e in E}
OPEN.update({'Vivek Shenoi': D('14.5'), 'Rahul Pisal': D(1), 'Thomas Kuruvilla': D(10), 'Neethu Mathew': D(10), 'Arun Varghese': D('9.5'), 'Joseph Kurian': D(8), 'Rohan Kulkarni': D(9), 'Sandeep Warrier': D(7), 'Omkar Jagtap': D('8.5'), 'Lakshmi Prasad': D(9)})
R = []  # name, type, from, to, half, days typed, remark


def add(n, t, a, b=None, h=False, typed=None, note=''):
    a, b = (dd(a) if isinstance(a, str) else a), (dd(b) if isinstance(b, str) else b or (dd(a) if isinstance(a, str) else a))
    right = H if h else workdays(by[n]['office'], a, b)
    assert right > 0, (n, a, b)
    R.append(dict(n=n, t=t, a=a, b=b, h=h, right=right, typed=D(typed) if typed is not None else right, note=note))


BUSY = {'Thomas Kuruvilla': 4, 'Neethu Mathew': 6, 'Arun Varghese': 8, 'Joseph Kurian': 8, 'Rohan Kulkarni': 9, 'Sandeep Warrier': 7, 'Omkar Jagtap': 8, 'Vivek Shenoi': 9, 'Lakshmi Prasad': 9, 'Rahul Pisal': 17}
for e in E:
    n, used = e['name'], set()
    left = D(BUSY.get(n) or max(3, int(OPEN[n] + months(e) * EL_MONTH) - rnd.randrange(3, 10)))
    first = max(date(2026, 1, 5), e['doj'] + timedelta(days=25))
    tries = 0
    while left > 0 and tries < 60:
        tries += 1
        a = first + timedelta(days=rnd.randrange(max(1, (date(2026, 11, 24) - first).days)))
        b = min(a + timedelta(days=rnd.choice([0, 0, 1, 2, 3, 4, 7])), date(2026, 11, 28))
        w = workdays(e['office'], a, b)
        if not w or w > left or not works(e['office'], a) or not works(e['office'], b) or any(a - timedelta(days=3) <= u <= b + timedelta(days=3) for u in used):
            continue
        used |= {a, b}
        add(n, 'EL', a, b)
        left -= w
    for _ in range(rnd.choice([0, 1, 1, 2, 2, 3])):
        a = first + timedelta(days=rnd.randrange(max(1, (date(2026, 11, 27) - first).days)))
        b = a + timedelta(days=rnd.choice([0, 0, 1]))
        if works(e['office'], a) and works(e['office'], b) and not any(a - timedelta(days=2) <= u <= b + timedelta(days=2) for u in used):
            used |= {a, b}
            h = a == b and rnd.random() < .4
            add(n, 'SL', a, b, h)


# what the office typed wrong
def spoil(cond, k=1):
    return [r for r in R if cond(r)][:k]


errs = []
for r in spoil(lambda r: r['t'] == 'EL' and by[r['n']]['office'] == K and (r['b'] - r['a']).days + 1 > r['right'] and r['right'] >= 2 and not any(r['a'] <= c <= r['b'] for c in CLOSED[K]) and r['n'] not in BUSY, 4):
    r['typed'] = D((r['b'] - r['a']).days + 1)
    errs.append(('weekend counted', r))
r = spoil(lambda r: r['t'] == 'EL' and r['right'] == 3 and by[r['n']]['office'] == K and r['n'] not in BUSY and r['typed'] == 3)[0]
R.append({**r, 'note': '', 'twice': True, 'right': D(0)})
errs.append(('entered twice', R[-1]))
R = [r for r in R if not (r['n'] == 'Reshma Babu' and dd('15 Aug') < r['a'] < dd('8 Sep'))]
add('Reshma Babu', 'EL', '24 Aug', '27 Aug', typed=4)
errs.append(('Onam days counted', R[-1]))
R = [r for r in R if not (r['n'] == 'Saurabh Dixit' and dd('25 Aug') < r['a'] < dd('15 Sep'))]
add('Saurabh Dixit', 'EL', '4 Sep', '7 Sep', typed=2)
errs.append(('first Saturday forgotten, Pune', R[-1]))
R = [r for r in R if not (r['n'] == 'Alan Sebastian' and dd('10 Jun') < r['a'] < dd('30 Jun'))]
add('Alan Sebastian', 'EL', '17 Jun', '19 Jun', typed=3, note='at client Bengaluru, workshop')
R[-1]['right'] = D(0)
errs.append(('work, not leave', R[-1]))
# Fathima heard "you are in minus" in the first week of November. So all her leave must lie before that
for old_a, a, b in (('29 Oct', '23 Jul', '27 Jul'), ('19 Nov', '10 Sep', '14 Sep')):
    r, = [r for r in R if r['n'] == 'Fathima Rasheed' and r['a'] == dd(old_a)]
    assert workdays(K, dd(a), dd(b)) == r['right'] and (dd(b) - dd(a)).days + 1 == r['typed']
    r['a'], r['b'] = dd(a), dd(b)
R.sort(key=lambda r: (r['a'], r['n']))
X['rows'] = len(R)

took = lambda n, t, k: sum((r[k] for r in R if r['n'] == n and r['t'] == t), D(0))
true, old = {}, {}
for e in E:
    n = e['name']
    m_old = 12 - e['doj'].month if e['doj'].year == 2026 else 11  # the office gives the joining month to everybody
    true[n] = dict(open=min(OPEN[n], D(CARRY)), credit=months(e) * EL_MONTH, el=took(n, 'EL', 'right'), sg=sick_given(e), sl=took(n, 'SL', 'right'))
    old[n] = dict(open=OPEN[n], credit=m_old * EL_MONTH, el=took(n, 'EL', 'typed'), sg=D(SL_YEAR), sl=took(n, 'SL', 'typed'))
    for z in (true[n], old[n]):
        z['EL'], z['SL'] = z['open'] + z['credit'] - z['el'], z['sg'] - z['sl']
    assert true[n]['EL'] >= 0 and true[n]['SL'] >= 0, (n, true[n])
tot = lambda z, k: sum((v[k] for v in z.values()), D(0))
X['old_EL'], X['old_SL'], X['EL'], X['SL'] = tot(old, 'EL'), tot(old, 'SL'), tot(true, 'EL'), tot(true, 'SL')
X['diff'] = [(n, old[n]['EL'], true[n]['EL'], old[n]['SL'], true[n]['SL']) for n in true if (old[n]['EL'], old[n]['SL']) != (true[n]['EL'], true[n]['SL'])]

# ---------------------------------------------------------------- 1 December: what goes into the site
DEC = {n: dict(EL=v['EL'] + EL_MONTH, SL=v['SL']) for n, v in true.items()}
X['alloc_EL'], X['alloc_SL'] = tot(DEC, 'EL'), tot(DEC, 'SL')
X['n_EL'], X['n_SL'] = sum(v['EL'] > 0 for v in DEC.values()), sum(v['SL'] > 0 for v in DEC.values())
PLANS = [('Sandeep Warrier', '21 Dec', '24 Dec'), ('Jisha George', '28 Dec', '30 Dec'), ('Aditi Gokhale', '28 Dec', '31 Dec'), ('Najma Salim', '14 Dec', '16 Dec'), ('Bibin Chacko', '23 Dec', '24 Dec'), ('Omkar Jagtap', '21 Dec', '22 Dec')]
L = [dict(n=n, t='EL', a=dd(a), b=dd(b), days=workdays(by[n]['office'], dd(a), dd(b)), src='plan') for n, a, b in PLANS]
week = [('Arjun Menon', 'EL', '3 Dec', '7 Dec', False), ('Rohan Kulkarni', 'EL', '4 Dec', '7 Dec', False), ('Fathima Rasheed', 'SL', '1 Dec', '1 Dec', True)]
L += [dict(n=n, t=t, a=dd(a), b=dd(b), h=h, days=H if h else workdays(by[n]['office'], dd(a), dd(b)), src='week') for n, t, a, b, h in week]
RAHUL = dict(EL=DEC['Rahul Pisal']['EL'], ask=workdays(P, dd('14 Dec'), dd('21 Dec')))
RAHUL['lwp'] = RAHUL['ask'] - RAHUL['EL']
assert RAHUL['ask'] == 6 and RAHUL['lwp'] > 0
L.append(dict(n='Rahul Pisal', t='EL', a=dd('14 Dec'), b=None, days=RAHUL['EL'], src='week'))
L.append(dict(n='Nikita Deshpande', t='EL', a=dd('30 Dec'), b=dd('31 Dec'), days=workdays(P, dd('30 Dec'), dd('31 Dec')), src='ticket'))  # ticket T1, first half
for l in L:
    l['after'] = workdays(by[l['n']]['office'], l['a'], l['b'], gift=True) if l['src'] == 'plan' else l['days']
JOINER = dict(name='Nived Suresh', office=K, doj=dd('14 Dec'), EL=EL_MONTH, SL=half(D(SL_YEAR) / 12))
DEC[JOINER['name']] = dict(EL=JOINER['EL'], SL=JOINER['SL'])
END = {n: {t: v[t] - sum((l['after'] for l in L if l['n'] == n and l['t'] == t), D(0)) for t in ('EL', 'SL')} for n, v in DEC.items()}
X['taken_EL'], X['taken_SL'] = [sum((l['after'] for l in L if l['t'] == t), D(0)) for t in ('EL', 'SL')]
X['end_EL'], X['end_SL'] = tot(END, 'EL'), tot(END, 'SL')
assert X['end_EL'] == X['alloc_EL'] + JOINER['EL'] - X['taken_EL']
GONE = 'Sanjana Bhosale'  # last day 18 December: her days are paid out or not, but they don't go to 2027
X['gone_EL'] = END[GONE]['EL']
STAY = {n: v for n, v in END.items() if n != GONE}
MOVE = {n: min(v['EL'], D(CARRY)) for n, v in STAY.items()}
LOSE = {n: v['EL'] - CARRY for n, v in STAY.items() if v['EL'] > CARRY}
X['carry'], X['lapse'], X['lose_n'], X['carry_n'] = sum(MOVE.values()), sum(LOSE.values()), len(LOSE), sum(v > 0 for v in MOVE.values())
assert X['carry'] + X['lapse'] == X['end_EL'] - X['gone_EL']

# ---------------------------------------------------------------- expenses
CL = {'Nikita Deshpande': [('1 Dec', 'Travel', 'Train to Bengaluru and back', 2940, 2940), ('2 Dec', 'Travel', 'Hotel, 2 nights at 5,200', 10400, 9000), ('3 Dec', 'Food', 'Food, 3 days', 2310, 2310), ('3 Dec', 'Travel', 'Cabs', 1480, 1480)],
      'Kiran Das': [('2 Dec', 'Travel', 'Cab to the airport, bill AK-4471', 1180, 1180)],
      CEO: [('4 Dec', 'Food', 'Team lunch after the release', 8640, 8640)]}
ADV = 20000
X['claims'] = {n: (sum(r[3] for r in v), sum(r[4] for r in v)) for n, v in CL.items()}
X['ex_total'] = sum(v[1] for v in X['claims'].values())
X['ex_travel'] = sum(r[4] for v in CL.values() for r in v if r[1] == 'Travel')
X['ex_food'] = X['ex_total'] - X['ex_travel']
X['adv_back'] = ADV - X['claims']['Nikita Deshpande'][1]
X['ex_pay'] = X['ex_total'] - X['claims']['Nikita Deshpande'][1]

# ================================================================ client files
NICK = {CEO: ['Thomas sir', 'TK', 'Thomas Kuruvilla'], COO: ['Neethu', 'Neethu Mathew', 'NM'], 'Arun Varghese': ['Arun', 'Arun V', 'Arun Varghese'], 'Rohan Kulkarni': ['Rohan', 'Rohan K (Pune)', 'Rohan Kulkarni']}
style = lambda d, i: d if i % 4 else d.strftime('%d/%m/%Y') if i % 8 else d.strftime('%d.%m.%y')
rows = [['#Taralipi Software - people, November 2026'], [], ['#No', 'Name', 'M/F', 'Office', 'Team', 'Role', 'Reports to', 'Joined', 'Born', 'Work email', 'Health note (only for Sneha)']]
health = {'Jerin Abraham': 'asthma, inhaler in desk', 'Mrunal Pathak': 'expecting, due in April. She has not told her team', 'Midhun Raj': 'back operation 2024'}
for i, e in enumerate(E):
    nick = NICK.get(e['lead'], [e['lead']])
    rows.append([e['no'], e['name'] if i % 9 else e['name'].upper(), e['sex'], {K: ['Kochi', 'KOCHI', 'Cochin'], P: ['Pune', 'PNQ', 'Pune']}[e['office']][i % 3], e['team'], e['job'], nick[i % len(nick)], style(e['doj'], i + 1), style(e['dob'], i + 2),
                 '' if e['name'] in ('Swapnil Gaikwad', 'Aleena Paul') else e['mail'].replace('.example', '.exmaple') if e['name'] == 'Tejas Shirke' else e['mail'], health.get(e['name'], '')])
a_ = by['Aswin Krishnan']
rows.append(['T' + str(len(E) + 11), 'Ashwin K.', 'M', 'Cochin', 'Engineering', 'Software Engineer', 'Arun', a_['doj'].strftime('%d/%m/%Y'), '', a_['mail'], ''])
rows.append(['T003', 'Deepak Mohan', 'M', 'Kochi', 'Support', 'Support Engineer', 'Meera Nambiar', date(2019, 3, 4), date(1991, 7, 22), '', 'left 31 August'])
rows.append(['T058', 'Riya Francis', 'F', 'Kochi', 'Design', 'Intern', 'Fathima Rasheed', date(2026, 5, 4), date(2004, 2, 11), 'riya.francis@taralipi.example', 'internship ended 31 October'])
X['people_rows'] = len(rows) - 3
TN = {'EL': ['EL', 'Earned', 'EL'], 'SL': ['SL', 'Sick', 'SL']}
reg = [['#Leave register 2026 (January to November). Days typed by the office'], [], ['#Name', 'Type', 'From', 'To', 'Days', 'Remark']]
for i, r in enumerate(R):
    f = (lambda d: d.strftime('%d/%m/%Y')) if r.get('twice') or i % 5 == 0 else (lambda d: d)
    reg.append([r['n'], TN[r['t']][i % 3], f(r['a']), f(r['b']), r['typed'], 'half day' if r['h'] else r['note']])
summ = [['#Leave summary on 30 November 2026'], ['EL: 1.5 a month. SL: 8 a year'], ['#Name', 'EL from 2025', 'EL credit', 'EL taken', 'EL balance', 'SL given', 'SL taken', 'SL balance']]
for e in E:
    z = old[e['name']]
    summ.append([e['name'], z['open'], z['credit'], z['el'], z['EL'], z['sg'], z['sl'], z['SL']])
summ += [[], ['#TOTAL', *[tot(old, k) for k in ('open', 'credit', 'el', 'EL', 'sg', 'sl', 'SL')]]]
plans = [['#December leave, already agreed with the leads'], [], ['#Name', 'Office', 'Type', 'From', 'To']] + [[n, by[n]['office'], 'EL', dd(a), dd(b)] for n, a, b in PLANS]
cl = [['#Closed days'], [], ['#Date', 'Day', 'Kochi', 'Pune']]
for y in (2026, 2027):
    days = {}
    for o in (K, P):
        for d, t in (CLOSED[o].items() if y == 2026 else [(datetime.strptime(a, '%Y-%m-%d').date(), t) for a, t in Y27[o]]):
            days.setdefault(d, {})[o] = t
    cl += [[d, f'{d:%a}', v.get(K, ''), v.get(P, '')] for d, v in sorted(days.items())]
cl += [['', '', 'Onam 2027: Thomas sir decides in January', ''], [], ['#Optional days 2027 (choose two)'], [date(2027, 1, 14), 'Thu', 'Pongal'], [date(2027, 3, 10), 'Wed', 'Ramzan Eid'], [date(2027, 5, 17), 'Mon', 'Bakrid']]
X['closed_n'] = (len(CLOSED[K]), len(CLOSED[P]))
sheet(os.path.join(OUT, 'People and leave - Taralipi.xlsx'), {'People': rows, 'Leave register': reg, 'Summary': summ, 'December': plans, 'Closed days': cl})
txt = lambda R_: [[(f'{v:%d-%b-%Y}' if isinstance(v, date) else v) for v in r] for r in plain(R_)]
for n_, r in (('people', rows), ('leave-register', reg), ('leave-summary', summ), ('december-leave', plans), ('closed-days', cl)):
    write_csv(os.path.join(OUT, f'imp-40-{n_}.csv'), txt(r))

if __name__ == '__main__':
    for k in ('people_rows', 'rows', 'old_EL', 'EL', 'old_SL', 'SL', 'alloc_EL', 'alloc_SL', 'n_EL', 'n_SL', 'taken_EL', 'taken_SL', 'end_EL', 'end_SL', 'gone_EL', 'carry', 'carry_n', 'lapse', 'lose_n', 'ex_total', 'ex_travel', 'ex_food', 'adv_back', 'ex_pay'):
        print(k, X[k])
    print('RAHUL', {k: str(v) for k, v in RAHUL.items()}, 'JOINER', {k: str(v) for k, v in JOINER.items()})
    for w, r in errs:
        print('ERR', w, r['n'], r['a'], r['b'], 'typed', r['typed'], 'right', r['right'])
    for d in X['diff']:
        print('DIFF', d[0], *map(str, d[1:]))
    for l in L:
        print('LEAVE', l['n'], l['t'], l['a'], l['b'], l['days'], '->', l['after'], l['src'])
    print('LOSE', {k: str(v) for k, v in LOSE.items()})
    print('END', {k: (str(v['EL']), str(v['SL'])) for k, v in END.items()})
    n = {k: num(X[k]) for k in ('old_EL', 'EL', 'old_SL', 'SL', 'alloc_EL', 'alloc_SL', 'taken_EL', 'end_EL', 'carry', 'lapse')}
    n.update({f'{a} old EL': num(b).replace('-', '') for a, b, *_ in X['diff']})
    n.update({f'{a} EL': num(c) for a, _, c, *_ in X['diff']})
    n.update({f'loses {k}': num(v) for k, v in LOSE.items()})
    n.update({k: X[k] for k in ('ex_total', 'ex_travel', 'ex_food', 'adv_back', 'ex_pay', 'rows')})
    check_notes(('imp-40-taralipi-coach-notes.md', n), ('imp-40-taralipi-client-pack.md', {}))
