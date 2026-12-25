"""Build the client files and the expected numbers for IMP-48 Suryavarta Hospitals.

One desk for IT, HR, facility and biomedical in two hospitals. Three registers, two problems that nobody wants, and a team whose tickets nobody else may see.
All people, companies and figures are fictional. Mobile numbers start with 5.
Run: python3 imp-48-build.py   (writes files/ and prints the expected numbers)
"""
import os
import random
import sys
from collections import Counter
from datetime import datetime, time, timedelta

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'scripts'))
from caselib import *  # noqa: E402,F403

OUT = outdir()
rnd = random.Random(4848)
X = {}
DAY = date(2026, 12, 5)
WARD = {'Dhantoli': ['ICU 1', 'ICU 2', 'OT Complex', 'Emergency', 'NICU', 'Ward 1A', 'Ward 1B', 'Ward 2A', 'Ward 2B', 'Ward 3A', 'Ward 3B', 'Maternity', 'Dialysis', 'Radiology', 'Laboratory', 'Pharmacy', 'Reception'], 'Hingna': ['ICU', 'OT', 'Emergency', 'Ward A', 'Ward B', 'Pharmacy', 'Reception']}
PLACE = [(h, w) for h, ws in WARD.items() for w in ws]
HOT = lambda w: w.startswith(('ICU', 'NICU', 'OT', 'Emergency', 'Dialysis'))
# problem: (team, normal priority, who else has it in his register, words)
P = {
    'Printer': ('IT', 'Medium', '', ['printer not working', 'printer prints blank', 'paper jam again']), 'Login': ('IT', 'Medium', '', ['cannot log in', 'password expired', 'login locked']), 'Computer slow': ('IT', 'Low', '', ['computer very slow', 'PC hangs']), 'No network': ('IT', 'High', '', ['no internet', 'network down', 'wifi not working']), 'Barcode printer': ('IT', 'High', '', ['barcode printer dead', 'labels not printing']),
    'Tap or pipe': ('Facility', 'Medium', '', ['tap leaking', 'no water in the bathroom', 'drain blocked']), 'Light': ('Facility', 'Medium', '', ['tube light out', 'light flickers']), 'AC': ('Facility', 'Medium', '', ['AC not cooling', 'AC drips water']), 'Lift': ('Facility', 'High', '', ['lift stopped', 'lift door does not close']), 'Paint or furniture': ('Facility', 'Low', '', ['chair broken', 'wall needs paint', 'cupboard lock broken']), 'Power': ('Facility', 'High', '', ['socket has no power', 'UPS beeping']),
    'Patient monitor': ('Biomedical', 'High', '', ['monitor shows no SpO2', 'monitor screen dark']), 'Infusion pump': ('Biomedical', 'Medium', '', ['pump alarm', 'pump does not hold charge']), 'Bed': ('Biomedical', 'Medium', '', ['bed does not go up', 'bed remote broken']), 'Suction': ('Biomedical', 'High', '', ['suction weak']),
    # the ones that nobody wants: both teams have them in the book
    'Nurse call bell': ('Facility', 'High', 'IT', ['call bell silent', 'call bell rings at the wrong bed']), 'Central monitor': ('Biomedical', 'High', 'IT', ['beds missing on the central screen', 'central screen frozen']), 'Server room AC': ('Facility', 'High', 'IT', ['server room is hot'])}
UP = {'Low': 'Medium', 'Medium': 'High', 'High': 'Urgent'}
prio = lambda k, w: UP[P[k][1]] if HOT(w) and P[k][1] != 'Low' else P[k][1]

# ---------------------------------------------------------------- the true problems
R = []
N = {'Printer': 17, 'Login': 15, 'Computer slow': 9, 'No network': 7, 'Barcode printer': 8, 'Tap or pipe': 34, 'Light': 27, 'AC': 26, 'Lift': 6, 'Paint or furniture': 23, 'Power': 15, 'Patient monitor': 17, 'Infusion pump': 14, 'Bed': 13, 'Suction': 6, 'Nurse call bell': 8, 'Central monitor': 5, 'Server room AC': 1}
F = 'Rasika Anagha Sayali Dipali Kavita Nutan Swati Archana Vaishali Pournima Ketki Harshal Amol Nilesh Sagar Bhushan Roshan Yogita Minal Trupti Shilpa Rutuja Ashwini Pratiksha Sonal'.split()
L = 'Bawankar Chaudhari Dongre Gaikwad Hedau Ingole Jambhulkar Kosare Lanjewar Moon Nandanwar Patle Raipure Selokar Tembhurne Ukey Wasnik Zade Barapatre Dhakate'.split()
staff = []
while len(staff) < 214:
    n = f'{rnd.choice(F)} {rnd.choice(L)}'
    if n not in [s[0] for s in staff]:
        h, w = rnd.choice(PLACE)
        staff.append((n, h, w))
used_ = {}
for k, c in N.items():
    for _ in range(c):
        while True:
            h, w = rnd.choice(PLACE)
            if k == 'Server room AC':
                h, w = 'Dhantoli', 'Reception'
            if k in ('Suction', 'Infusion pump', 'Bed', 'Patient monitor', 'Central monitor', 'Nurse call bell') and w in ('Radiology', 'Laboratory', 'Pharmacy', 'Reception'):
                continue
            if used_.get((k, h, w), 0) < 2:
                break
        used_[(k, h, w)] = used_.get((k, h, w), 0) + 1
        t = datetime.combine(date(2026, 11, 2) + timedelta(days=int(33 * rnd.random() ** .8)), time(rnd.randrange(7, 22), rnd.randrange(60)))
        R.append(dict(k=k, h=h, w=w, t=t, say=rnd.choice(P[k][3]), team=P[k][0], pr=prio(k, w), who=rnd.choice([s for s in staff if s[1] == h])[0]))
R.sort(key=lambda r: r['t'])
for r in R:
    age = (DAY - r['t'].date()).days
    r['open'] = rnd.random() < (.86 if P[r['k']][2] else max(.12, .72 - age * .035))
    r['books'] = [r['team']] + ([P[r['k']][2]] if P[r['k']][2] else [])
    r['fin'] = '' if r['open'] else min(r['t'].date() + timedelta(days=rnd.randrange(0, 9)), DAY)
X['true'] = len(R)
O = [r for r in R if r['open']]
X['open'] = len(O)
X['open_team'] = Counter(r['team'] for r in O)
X['open_pr'] = Counter(r['pr'] for r in O)
X['open_h'] = Counter(r['h'] for r in O)
X['open_k'] = Counter(r['k'] for r in O)
X['nobody'] = sum(bool(P[r['k']][2]) for r in O)
X['urgent'] = [(r['say'], r['h'], r['w'], r['team'], f"{r['t']:%d %b}") for r in O if r['pr'] == 'Urgent']
X['old'] = sum((DAY - r['t'].date()).days > 14 for r in O)
X['oldest'] = [(r['say'], r['h'], r['w'], r['team'], (DAY - r['t'].date()).days) for r in O][:2]

# ================================================================ client files
slug = lambda n: n.lower().replace(' ', '.')
# IT: a mailbox. Every answer is one more line
mails = []
for r in [r for r in R if 'IT' in r['books']]:
    sub = f"{r['say'].capitalize()}, {r['w']}" + (', Hingna' if r['h'] == 'Hingna' else '')
    me = f"{slug(r['who'])}@suryavarta.example"
    mails.append((r['t'], me, sub, f"Please help. {r['who']}"))
    t = r['t']
    for i in range(rnd.choices([0, 1, 2, 3], [30, 35, 22, 13])[0]):
        t += timedelta(hours=rnd.randrange(1, 40), minutes=rnd.randrange(60))
        mails.append((t, me if i % 2 else 'it@suryavarta.example', ('RE: ' * (i + 1)) + sub, rnd.choice(['Any news?', 'Still the same', 'Please, somebody']) if i % 2 else rnd.choice(['Will look', 'Which bed?', 'Tomorrow'])))
    if P[r['k']][2] == 'IT':
        mails.append((t + timedelta(hours=5), 'it@suryavarta.example', 'RE: ' + sub, 'Not IT. Please ask ' + ('facility' if r['team'] == 'Facility' else 'biomedical')))
    elif not r['open']:
        mails.append((datetime.combine(r['fin'], time(18, rnd.randrange(60))) if datetime.combine(r['fin'], time(18, 0)) > t else t + timedelta(hours=2), rnd.choice([me, 'it@suryavarta.example']), 'RE: ' + sub, rnd.choice(['Done', 'Working now, thank you', 'Solved', 'OK now'])))
mails = sorted(m for m in mails if m[0].date() <= DAY)
write_csv(os.path.join(OUT, 'imp-48-it-mailbox.csv'), plain([['Received', 'From', 'Subject', 'First line']] + [[f'{t:%d-%m-%Y %H:%M}', a, s, x] for t, a, s, x in mails]))
X['mails'] = len(mails)
X['it_threads'] = sum('IT' in r['books'] for r in R)
# facility: a register
fac = [['#No', 'Date', 'Hospital', 'Place', 'Problem', 'Told by', 'Done on', 'Remark']]
fr = [r for r in R if 'Facility' in r['books'] or r['k'] == 'Central monitor' and rnd.random() < 0]
for i, r in enumerate(fr):
    rem = '' if not P[r['k']][2] else 'not ours, IT'
    done = '' if r['open'] else f"{r['fin']:%d/%m}"
    if done and rnd.random() < .16:
        done, rem = '', f"ok {r['fin']:%d/%m}"
    fac.append([i + 1, f"{r['t']:%d/%m}", {'Dhantoli': 'D', 'Hingna': 'H'}[r['h']], r['w'], r['say'], r['who'].split()[0], done, rem])
sheet(os.path.join(OUT, 'Facility register.xlsx'), {'November': fac, 'Who does what': [['#Problem', 'Team', 'Normal priority', 'Note']] + [[k, v[0] if not v[2] else f'{v[0]}? {v[2]}?', v[1], 'both say: not ours' if v[2] else ''] for k, v in P.items()] + [[], ['ICU, NICU, OT, Emergency, Dialysis: one step higher (but not for Low)']]})
write_csv(os.path.join(OUT, 'imp-48-facility-register.csv'), plain(fac))
write_csv(os.path.join(OUT, 'imp-48-who-does-what.csv'), plain([['Problem', 'Team', 'Normal priority', 'Note']] + [[k, v[0] if not v[2] else f'{v[0]}? {v[2]}?', v[1], 'both say: not ours' if v[2] else ''] for k, v in P.items()] + [['ICU, NICU, OT, Emergency, Dialysis: one step higher (but not for Low)', '', '', '']]))
X['fac_rows'], X['fac_ok'] = len(fac) - 1, sum(str(x[-1]).startswith('ok') for x in fac[1:])
bio = [['No', 'Date', 'Hospital', 'Place', 'Machine', 'Problem', 'Told by', 'Status']]
for i, r in enumerate([r for r in R if 'Biomedical' in r['books']]):
    bio.append([f'B{501 + i}', f"{r['t']:%d-%b-%Y}", r['h'], r['w'], r['k'], r['say'], r['who'], 'open' if r['open'] else rnd.choice(['closed', 'Closed', 'done'])])
write_csv(os.path.join(OUT, 'imp-48-biomedical.csv'), plain(bio))
X['bio_rows'] = len(bio) - 1
ppl = [['Name', 'Hospital', 'Place', 'Email']] + [[n, h, w, f'{slug(n)}@suryavarta.example'] for n, h, w in staff]
write_csv(os.path.join(OUT, 'imp-48-staff.csv'), plain(ppl))
X['staff'], X['wards'] = len(staff), len(PLACE)
X['rows'] = X['mails'] + X['fac_rows'] + X['bio_rows']

X['urgent_n'] = X['open_pr']['Urgent']
X['urgent_nobody'] = sum(r['pr'] == 'Urgent' and bool(P[r['k']][2]) for r in O)
X['twice'] = sum(len(r['books']) > 1 for r in R)
X['requests'] = X['it_threads'] + X['fac_rows'] + X['bio_rows']
X['it_closed'] = sum(r['team'] == 'IT' and not r['open'] for r in R)
X['bell_old'] = max((DAY - r['t'].date()).days for r in O if r['k'] == 'Nurse call bell')
TM = ('IT', 'Facility', 'Biomedical')
X['team_pr'] = {t: [sum(r['team'] == t and r['pr'] == p for r in O) for p in ('Urgent', 'High', 'Medium', 'Low')] for t in TM}
# ---------------------------------------------------------------- week 1
DONE = [r for r in O if r['k'] in ('Nurse call bell', 'Patient monitor', 'Central monitor', 'Login')]
X['w_done'] = len(DONE)
X['w_kinds'] = Counter(r['k'] for r in DONE)
LEFT = [r for r in O if r not in DONE]
X['w_team'] = Counter(r['team'] for r in LEFT)
X['w_team']['IT'] += 2  # the printer in Hingna, the login for the new pharmacist
X['w_team']['HR'] = 1  # the night allowance
X['w_open'] = sum(X['w_team'].values())
X['w_urgent'] = [(r['say'], r['h'], r['w'], r['team']) for r in LEFT if r['pr'] == 'Urgent']

if __name__ == '__main__':
    for k, v in X.items():
        print(k, dict(v) if isinstance(v, Counter) else v)
    c = X['open_team']
    q = X['open_pr']
    F_ = dict(rows=f'From {X["rows"]} rows to {X["open"]} open problems', mails=f'| {X["mails"]} | {X["it_threads"]} |', fac=f'| Facility register | {X["fac_rows"]} | {X["fac_rows"]} |', bio=f'| Biomedical | {X["bio_rows"]} | {X["bio_rows"]} |', twice=f'| -{X["twice"]} |', true=f'**{X["true"]}**', fin=f'-{X["true"] - X["open"]}', open=f'**{X["open"]}**', ok=f'{X["fac_ok"]} lines of the facility register', team=f'**Facility {c["Facility"]}, Biomedical {c["Biomedical"]}, IT {c["IT"]}.**', hosp=f'Dhantoli {X["open_h"]["Dhantoli"]}, Hingna {X["open_h"]["Hingna"]}',
              pr=f'**Urgent {q["Urgent"]}, High {q["High"]}, Medium {q["Medium"]}, Low {q["Low"]}.**', nob=f'**{X["nobody"]} of the {X["open"]} are of the kind that nobody wants** ({X["open_k"]["Nurse call bell"]} call bells, {X["open_k"]["Central monitor"]} central monitors, {X["open_k"]["Server room AC"]} server room)', nobu=f'**And {X["urgent_nobody"]} of the {X["urgent_n"]} urgent ones.**', old=f'{X["old"]} are older than two weeks', bell=f'silent for {X["bell_old"]} days', logins=f'{X["staff"] + X["wards"]} in all: {X["staff"]} people and {X["wards"]} wards',
              week=f'**{X["w_open"]}** open: Facility {X["w_team"]["Facility"]}, IT {X["w_team"]["IT"]}, Biomedical {X["w_team"]["Biomedical"]}, HR {X["w_team"]["HR"]}', done=f'**{X["w_done"]}** of the old ones')
    for t_ in TM:
        F_[f'row_{t_}'] = f'| {t_} | ' + ' | '.join(map(str, X['team_pr'][t_])) + ' |'
    assert len(X['w_urgent']) == 3 and sum(r['k'] == 'Nurse call bell' and r['w'] == 'Emergency' for r in O) == 3, [(r['w'], r['h']) for r in O if r['k'] == 'Nurse call bell']
    check_notes(('imp-48-suryavarta-coach-notes.md', F_), ('imp-48-suryavarta-client-pack.md', dict(mails=f'{X["mails"]} mails', fac=f'{X["fac_rows"]} lines', bio=f'{X["bio_rows"]} lines', staff=f'{X["staff"]} people', rows=f'From {X["rows"]} rows')))
