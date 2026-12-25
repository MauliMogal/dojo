"""Build the client files and the expected numbers for IMP-42 Pavanika Home Appliances.

A service desk for a consumer brand: an Excel register with 418 lines becomes a helpdesk with the calls that are really open.
All people, companies and figures are fictional. Mobile numbers start with 5.
Run: python3 imp-42-build.py   (writes files/ and prints the expected numbers)
"""
import os
import random
import sys
from collections import Counter
from datetime import timedelta

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'scripts'))
from caselib import *  # noqa: E402,F403

OUT = outdir()
rnd = random.Random(4242)
X = {}
DAY = date(2026, 12, 5)  # Saturday, the evening of the cutover
PROD = {'Mixer grinder': ('MX', 24), 'Water heater': ('WH', 24), 'Induction cooktop': ('IC', 12), 'Gas stove': ('GS', 24), 'Table fan': ('TF', 12)}  # code, months of warranty
TEAM = {'Hetal Vasani': 'Agent Manager', 'Dimple Raichura': 'Agent', 'Jignesh Sarvaiya': 'Agent', 'Komal Bhalodia': 'Agent', 'Raju Chauhan': 'Agent', 'Mahesh Dabhi': 'Agent'}
CITY = ['Rajkot', 'Ahmedabad', 'Surat', 'Vadodara', 'Bhavnagar', 'Jamnagar', 'Junagadh', 'Morbi', 'Indore', 'Udaipur']
SPELL = {'Mixer grinder': ['Mixer', 'mixer grinder', 'MIXER 750W', 'Mixi'], 'Water heater': ['Geyser', 'geyser 15L', 'Water heater', 'GEYSER', 'Gizer'], 'Induction cooktop': ['Induction', 'induction chulha', 'IND. COOKTOP'], 'Gas stove': ['Gas stove', 'Gas chulha', 'stove 3 burner'], 'Table fan': ['Fan', 'table fan', 'TABLE FAN']}
# what people say: product -> (type, words, priority)
SAY = {
    'Mixer grinder': [('Repair', 'Not starting, motor smell', 'Medium'), ('Repair', 'Too much noise', 'Low'), ('Spare Part', 'Jar lid broken, wants new one', 'Low'), ('Spare Part', 'Blade of small jar loose', 'Medium')],
    'Water heater': [('Repair', 'No hot water', 'High'), ('Repair', 'Water drips from bottom', 'High'), ('Installation', 'New geyser, fitting pending', 'Medium'), ('Installation', 'Demo and fitting not done', 'Medium')],
    'Induction cooktop': [('Repair', 'Shows E3 and stops', 'Medium'), ('Repair', 'Touch buttons not working', 'Medium')],
    'Gas stove': [('Repair', 'Flame yellow on left burner', 'Medium'), ('Spare Part', 'Knob broken', 'Low'), ('Installation', 'Fitting pending', 'Medium')],
    'Table fan': [('Repair', 'Runs slow', 'Low'), ('Spare Part', 'Front guard broken in transport', 'Medium')],
}
SHOCK = ['Light current when touching tap', 'tap gives shock', 'Current aata hai nal mein', 'small shock from geyser water']
F = 'Alpa Bhavna Chetna Darshana Falguni Hansa Jyotsna Kinjal Mittal Nayna Pallavi Rekha Sonal Trupti Vaishali Ashvin Bharat Chirag Dilip Girish Hitesh Jayesh Kalpesh Manish Nilesh Paresh Rakesh Sanjay Tushar Vipul'.split()
L = 'Ambasana Bavishi Chavda Dholakia Gajjar Hirpara Jadeja Kachhadia Lakhani Makwana Nakum Pansuria Rathod Sojitra Thakkar Ukani Vaghela Zala'.split()
TECH = ['Bharat S', 'Imran', 'Vijay Morbi', 'Shailesh', 'Kanu', 'Ravi Surat']
used = set()


def person():
    while True:
        n = f'{rnd.choice(F)} {rnd.choice(L)}'
        if n not in used:
            used.add(n)
            return n


mob = lambda: '5' + ''.join(str(rnd.randrange(10)) for _ in range(9))
work = lambda d: d + timedelta(days=1) if d.weekday() == 6 else d  # closed on Sunday
rday = lambda a, b: work(a + timedelta(days=rnd.randrange((b - a).days)))


def serial(p, made):
    return f'{PROD[p][0]}-{made:%y%m}-{rnd.randrange(1, 9999):04d}'


R = []


def call(kind, day, p=None, **k):
    p = p or rnd.choices(list(PROD), [28, 38, 12, 14, 8])[0]
    t, w, pr = rnd.choice(SAY[p])
    bill = day - timedelta(days=rnd.choice([4, 9, 20, 45, 90, 160, 260, 340, 420, 560, 700, 800, 980]) if t != 'Installation' else rnd.randrange(2, 12))
    made = bill - timedelta(days=rnd.randrange(25, 90))
    if PROD[p][0] == 'WH' and f'{made:%y%m}' == '2609':  # the bad month belongs to the seven only
        made = date(2026, 8, 15)
    r = dict(kind=kind, day=day, p=p, type=t, say=w, prio=pr, bill=bill, sn=serial(p, made), name=person(), mob=mob(), city=rnd.choices(CITY, [30, 14, 12, 8, 7, 7, 6, 8, 4, 4])[0])
    r.update(k)
    R.append(r)
    return r


# ---------------------------------------------------------------- 418 lines since September
for _ in range(300):
    call('done', rday(date(2026, 9, 1), date(2026, 12, 3)))
old = [rday(date(2026, 9, 8), date(2026, 10, 30)) for _ in range(17)]
fresh = [rday(date(2026, 11, 2), date(2026, 12, 5)) for _ in range(68)]
for d in old + fresh:
    call('open', d)
# seven water heaters of one month
for i in range(7):
    d = date(2026, 11, 9) + timedelta(days=[0, 5, 9, 12, 16, 22, 25][i])
    b = d - timedelta(days=rnd.randrange(6, 20))
    call('open', d, 'Water heater', type='Repair', say=SHOCK[i % 4], prio='Urgent', bill=b, sn=f'WH-2609-{[1207, 1213, 1188, 1240, 1219, 1195, 1231][i]:04d}', city=['Rajkot', 'Rajkot', 'Morbi', 'Jamnagar', 'Rajkot', 'Surat', 'Morbi'][i], shock=True)
opens = [r for r in R if r['kind'] == 'open']
for r in rnd.sample([r for r in opens if not r.get('shock')], 11) + [r for r in opens if r.get('shock')][:1]:  # the same person called again
    R.append({**r, 'kind': 'again', 'first': r, 'day': min(work(r['day'] + timedelta(days=rnd.randrange(2, 9))), DAY)})
for _ in range(9):  # done, but the word was never changed
    call('done, not marked', rday(date(2026, 10, 5), date(2026, 11, 28)))
for t in ('Wants dealership in Gondal', 'Asked for price list, wholesale', 'Job for his son', 'Sales call, printer ink', 'Wants dealership, sends photo of shop'):
    call('not a complaint', rday(date(2026, 10, 1), date(2026, 12, 2)), say=t, sn='', bill=None)
R.sort(key=lambda r: r['day'])
clock = 0
for i, r in enumerate(R):
    r['time'] = f'{rnd.randrange(9, 19):02d}:{rnd.randrange(60):02d}'
R.sort(key=lambda r: (r['day'], r['time']))
for i, r in enumerate(R):
    r['no'] = f'PV/{r["day"]:%y%m}/{i + 1:04d}'
assert len(R) == 418, len(R)

# ---------------------------------------------------------------- what is really open
OPEN = [r for r in R if r['kind'] == 'open']
for r in rnd.sample([r for r in OPEN if not r.get('shock') and r['type'] != 'Installation'], 14):
    r['nobill'] = True
for r in OPEN:
    if r['type'] == 'Repair' and not r.get('shock') and rnd.random() < .33:
        r['part'] = True


def add_months(d, n):
    y, m = divmod(d.month - 1 + n, 12)
    return date(d.year + y, m + 1, min(d.day, 28))


for r in OPEN:
    r['war'] = 'Not known' if r.get('nobill') else 'In warranty' if add_months(r['bill'], PROD[r['p']][1]) >= r['day'] else 'Out of warranty'
    r['team'] = 'Spare Parts' if r['type'] == 'Spare Part' or r.get('part') else 'Field Service'
    r['status'] = 'Waiting for Part' if r.get('part') else 'Open'
X['lines'], X['open'] = len(R), len(OPEN)
X['say_open'] = sum(r['kind'] in ('open', 'again', 'done, not marked', 'not a complaint') for r in R)
X['again'], X['hid'], X['other'] = (sum(r['kind'] == k for r in R) for k in ('again', 'done, not marked', 'not a complaint'))
assert X['say_open'] - X['again'] - X['hid'] - X['other'] == X['open']
tab = lambda k: Counter(r[k] for r in OPEN)
for k in ('p', 'type', 'prio', 'war', 'team', 'status', 'city'):
    X[k] = tab(k)
X['old30'] = sum((DAY - r['day']).days > 30 for r in OPEN)
X['oldest'] = min(OPEN, key=lambda r: (r['day'], r['no']))
X['shock'] = [r for r in OPEN if r.get('shock')]
X['avg_age'] = round(sum((DAY - r['day']).days for r in OPEN) / len(OPEN))
X['rows_people'] = len({r['mob'] for r in OPEN})

plate = lambda r: date(2000 + int(r['sn'][3:5]), int(r['sn'][5:7]), 1)  # the month on the plate
for r in OPEN:  # Hetal's rule: no bill, then the month on the plate counts
    r['war2'] = r['war'] if r['war'] != 'Not known' else 'In warranty' if add_months(plate(r), PROD[r['p']][1]) >= r['day'] else 'Out of warranty'
X['war2'] = tab('war2')
real = [r for r in R if r['kind'] not in ('again', 'not a complaint')]
X['real'], X['real_p'], X['oct'] = len(real), Counter(r['p'] for r in real), Counter(f"{r['day']:%b}" for r in real)

# ---------------------------------------------------------------- week 1, 7 to 11 December
INST = [r for r in OPEN if r['type'] == 'Installation' and r['city'] in ('Rajkot', 'Ahmedabad')]
PART = [r for r in OPEN if r['status'] == 'Waiting for Part' and r['p'] == 'Water heater']
NEW = [dict(name='Kanta Solanki', mob='5120098841', city='Rajkot', p='Mixer grinder', sn='MX-2602-1187', bill=date(2026, 5, 12), say='Jar lid broken, wants new one', type='Spare Part', prio='Low', team='Spare Parts', war='In warranty'),
       dict(name='Harshad Bhimani', mob='5377410926', city='Jamnagar', p='Water heater', sn='WH-2607-3345', bill=date(2026, 8, 20), say='No hot water', type='Repair', prio='High', team='Field Service', war='In warranty'),
       dict(name='Ila Rupareliya', mob='5618842075', city='Junagadh', p='Gas stove', sn='GS-2610-0872', bill=date(2026, 12, 5), say='Fitting pending', type='Installation', prio='Medium', team='Field Service', war='In warranty')]
gone = {id(r) for r in INST + X['shock']}
AFTER = [dict(r) for r in OPEN if id(r) not in gone]
part_no = {r['no'] for r in PART}
for r in AFTER:
    if r['no'] in part_no:
        r.update(status='Open', team='Field Service')
AFTER += [dict(r, status='Open', day=date(2026, 12, 8), no='') for r in NEW]
X['inst'], X['parts'], X['w_n'] = len(INST), len(PART), len(AFTER)
for k in ('status', 'team', 'type', 'prio'):
    X['w_' + k] = Counter(r[k] for r in AFTER)
X['w_done'] = len(INST) + 7
X['w_old30'] = sum((date(2026, 12, 11) - r['day']).days > 30 for r in AFTER)
X['wait_left'] = [r for r in AFTER if r['status'] == 'Waiting for Part']
X['old_names'] = [(r['no'], r['name'], r['city'], (DAY - r['day']).days) for r in sorted(OPEN, key=lambda r: r['day'])[:3]]

# ================================================================ client file
WORD = {'done': ['Done', 'done', 'closed', 'Close', 'OK', 'Complete'], 'open': ['Pending', 'pending', 'PENDING', 'open', 'With technician', 'in process'], 'part': ['Part awaited', 'part not come', 'Pending part']}
ph = lambda p, i: [p, f'0{p}', f'+91 {p[:5]} {p[5:]}', f'{p[:5]}-{p[5:]}'][i % 4]
sn_ = lambda s, i: [s, s.replace('-', ''), s.lower(), s.replace('-', ' '), s.replace('0', 'O', 1)][i % 5] if s else ''
bills = [lambda d: f'{d:%d/%m/%Y}', lambda d: f'{d:%d-%m-%y}', lambda d: f'{d:%d %b %Y}', lambda d: d]
rows = [['#PAVANIKA HOME APPLIANCES, SERVICE REGISTER 2026-27'], [], ['#Sr', 'Complaint No', 'Date', 'Time', 'Customer', 'Mobile', 'City', 'Product', 'Serial no', 'Bill date', 'Complaint', 'Status', 'Given to', 'Remarks']]
for i, r in enumerate(R):
    k = r['kind']
    st = rnd.choice(WORD['done']) if k == 'done' else rnd.choice(WORD['part']) if r.get('part') or (k == 'again' and r['first'].get('part')) else rnd.choice(WORD['open'])
    rem = ''
    if k == 'done, not marked':
        rem = rnd.choice([f"done {r['day'] + timedelta(days=5):%d/%m}, customer ok", f"repaired on {r['day'] + timedelta(days=4):%d/%m}, bill given", f"new jar given {r['day'] + timedelta(days=6):%d/%m}"])
    elif k == 'again':
        rem = rnd.choice(['called again', 'second call, angry', 'calls every day', 'same as before'])
    elif k == 'open' and rnd.random() < .2:
        rem = rnd.choice(['not at home', 'calls after 5 pm only', 'house locked', 'wants Sunday'])
    b = '' if r['bill'] is None or r.get('nobill') or (k == 'again' and r['first'].get('nobill')) else bills[i % 4](r['bill'])
    rows.append([i + 1, r['no'], r['day'], r['time'], r['name'].upper() if i % 7 == 0 else r['name'], ph(r['mob'], i), r['city'], rnd.choice(SPELL[r['p']]) if k != 'not a complaint' else '', sn_(r['sn'], i), b, r['say'], st, rnd.choice(TECH) if k in ('done', 'done, not marked') or (k == 'open' and r['status'] == 'Open' and r['team'] == 'Field Service' and rnd.random() < .6) else '', rem])
war = [['#Warranty, from the bill date'], [], ['#Product', 'Code on the plate', 'Months', 'What is free'], ['Mixer grinder', 'MX', 24, 'Motor and work. Jars and blades are never free'], ['Water heater', 'WH', 24, 'All parts and work. Fitting is free once'], ['Induction cooktop', 'IC', 12, 'Parts and work, not the glass'], ['Gas stove', 'GS', 24, 'Parts and work'], ['Table fan', 'TF', 12, 'Motor'], [], ['The serial number: code, year and month of production, running number. WH-2608-0417 was made in August 2026.']]
sheet(os.path.join(OUT, 'Service register - Pavanika.xlsx'), {'Register': rows, 'Warranty': war})
write_csv(os.path.join(OUT, 'imp-42-register.csv'), plain(rows))
write_csv(os.path.join(OUT, 'imp-42-warranty.csv'), plain(war))

if __name__ == '__main__':
    print({k: v for k, v in X.items() if k not in ('oldest', 'shock', 'wait_left')}, 'OLDEST', X['oldest']['no'], X['oldest']['name'], X['oldest']['say'], X['oldest']['p'])
    print('WEEK', 'installed', X['inst'], [(r['no'], r['city']) for r in INST], 'parts', X['parts'], [r['no'] for r in PART])
    n = {k: X[k] for k in ('lines', 'open', 'say_open', 'again', 'hid', 'other', 'old30', 'real', 'inst', 'parts', 'w_n', 'w_done', 'w_old30', 'avg_age')}
    n.update({f'{a} {k}': v for a in ('p', 'type', 'prio', 'war', 'war2', 'team', 'status', 'real_p', 'w_status', 'w_team', 'w_prio') for k, v in X[a].items()})
    check_notes(('imp-42-pavanika-coach-notes.md', n), ('imp-42-pavanika-client-pack.md', {}))
    print('SHOCK', [(r['no'], r['name'], r['city'], r['sn'], str(r['day'])) for r in X['shock']])
