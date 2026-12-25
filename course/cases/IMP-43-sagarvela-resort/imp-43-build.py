"""Build the client files and the expected numbers for IMP-43 Sagarvela Resort.

Hiring for a hotel that opens on a fixed day: three lists of applicants, interviews, offers, onboarding. All people and figures are fictional practice data.
Phone numbers start with 5, so they can't be real. Run: python3 imp-43-build.py   (writes files/ and prints the expected numbers)
"""
import os
import random
import sys
from collections import Counter, defaultdict
from datetime import timedelta

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'scripts'))
from caselib import *  # noqa: E402,F403

OUT = outdir()
rnd = random.Random(4343)
X = {}
# ---------------------------------------------------------------- the plan: 62 people
PLAN = {'Room Attendant': (16, 17500), 'Steward': (10, 18500), 'Commis': (8, 21000), 'Kitchen Helper': (8, 17000), 'Front Office Associate': (6, 22000), 'Chef de Partie': (3, 36000), 'Maintenance Technician': (3, 23000),
        'Housekeeping Supervisor': (2, 26000), 'Gardener': (2, 17000), 'Lifeguard': (2, 24000), 'Front Office Manager': (1, 48000), 'Restaurant Supervisor': (1, 30000)}
WORDS = {'Room Attendant': ['Room Attendant', 'Room boy', 'Housekeeping', 'HK staff', 'room cleaning'], 'Steward': ['Steward', 'Waiter', 'F&B service', 'waiter / captain'], 'Commis': ['Commis', 'Cook', 'Commi chef', 'Cook (Indian)'], 'Kitchen Helper': ['Kitchen Helper', 'Utility', 'kitchen helper', 'Dish washing'],
         'Front Office Associate': ['Front Office Associate', 'Reception', 'Receptionist', 'FO'], 'Chef de Partie': ['Chef de Partie', 'CDP', 'Senior cook'], 'Maintenance Technician': ['Maintenance Technician', 'Electrician', 'Plumber'], 'Housekeeping Supervisor': ['Housekeeping Supervisor', 'HK supervisor'],
         'Gardener': ['Gardener', 'Mali'], 'Lifeguard': ['Lifeguard', 'Pool lifeguard'], 'Front Office Manager': ['Front Office Manager', 'FOM'], 'Restaurant Supervisor': ['Restaurant Supervisor', 'F&B supervisor']}
X['positions'] = sum(n for n, _ in PLAN.values())
X['budget'] = sum(n * c for n, c in PLAN.values())
assert X['positions'] == 62

# ---------------------------------------------------------------- 214 people behind 243 lines
F = 'Akshata Alka Amruta Anisha Ashwini Bhagyashree Chaitali Darshana Deepali Dipti Gauri Harshada Jyoti Kajal Karuna Komal Madhuri Manali Mansi Minal Namrata Nilam Pallavi Payal Pooja Pratiksha Priyanka Rasika Rekha Rohini Rubina Sakshi Sana Sharayu Shruti Snehal Sonali Supriya Tanuja Trupti Vaibhavi Yogita Zeba Celine Joanna Merlyn'.split()
M = 'Aditya Ajinkya Akshay Alwyn Aniket Anil Arbaaz Atul Avinash Bhushan Chetan Danish Darshan Dilip Faizan Ganesh Glen Hemant Imran Jayesh Kedar Ketan Kunal Lawrence Mahesh Mangesh Mayur Melvin Nilesh Nitesh Omkar Prasad Prathamesh Rahil Rajendra Roshan Sachin Sagar Sahil Sameer Sandesh Santosh Shailesh Siddhesh Suraj Swapnil Tushar Vaibhav Vikrant Yash'.split()
L = 'Bhagat Bhoir Chavan Dalvi Dandekar Dsouza Fernandes Gharat Ghadge Hambir Jadhav Kadu Kasbe Khatri Koli Kothekar Lobo Madhavi Mhatre Mokashi Mulla Naik Nagaonkar Padte Patil Pawar Pereira Raut Sakpal Sawant Shaikh Shelke Shinde Tandel Thakur Thale Tiwarekar Vartak Waghmare Zemse'.split()
P, seen = [], set()
want = {'Room Attendant': 44, 'Steward': 36, 'Commis': 27, 'Kitchen Helper': 27, 'Front Office Associate': 28, 'Chef de Partie': 9, 'Maintenance Technician': 12, 'Housekeeping Supervisor': 7, 'Gardener': 6, 'Lifeguard': 6, 'Front Office Manager': 6, 'Restaurant Supervisor': 6}
assert sum(want.values()) == 214
for post, n in want.items():
    for _ in range(n):
        while True:
            sex = 'F' if rnd.random() < (.75 if 'Front' in post or 'Room' in post else .3) and post not in ('Gardener', 'Maintenance Technician') else 'M'
            nm = f'{rnd.choice(F if sex == "F" else M)} {rnd.choice(L)}'
            if nm not in seen:
                seen.add(nm)
                break
        P.append(dict(name=nm, sex=sex, post=post, phone='5' + ''.join(str(rnd.randrange(10)) for _ in range(9)), mail=None, src=[], other=None))
assert len({p['phone'] for p in P}) == 214
order = P[:]
rnd.shuffle(order)
SRC = ['Portal', 'Walk-in', 'Referral']
three, two = order[:3], order[3:26]
for p in three:
    p['src'] = SRC[:]
pairs = [['Portal', 'Walk-in']] * 14 + [['Portal', 'Referral']] * 6 + [['Walk-in', 'Referral']] * 3
for p, s in zip(two, pairs):
    p['src'] = list(s)
left = {'Portal': 121 - 3 - 20, 'Walk-in': 84 - 3 - 17, 'Referral': 38 - 3 - 9}
pool = [s for s, n in left.items() for _ in range(n)]
assert len(pool) == 214 - 26, (len(pool), left)
for p, s in zip(order[26:], pool):
    p['src'] = [s]
near = {'Room Attendant': 'Kitchen Helper', 'Steward': 'Front Office Associate', 'Commis': 'Steward', 'Kitchen Helper': 'Room Attendant', 'Front Office Associate': 'Steward'}
for p in [x for x in two if x['post'] in near][:8]:
    p['other'] = near[p['post']]  # a second application, for another post
for i, p in enumerate(P):
    has = 'Portal' in p['src'] or rnd.random() < .3
    p['mail'] = p['name'].lower().replace(' ', '.') + f'{i % 90 + 10}@mail.example' if has else None
X['people'], X['apps'], X['lines'] = len(P), len(P) + sum(1 for p in P if p['other']), 121 + 84 + 38
X['nomail'] = sum(p['mail'] is None for p in P)
X['by_src_first'] = Counter(p['src'][0] for p in P)

# ---------------------------------------------------------------- short list, interviews, offers
by = defaultdict(list)
for p in P:
    by[p['post']].append(p)
INT, SEL, WAIT = [], [], []
for post, (n, cost) in PLAN.items():
    c = by[post][:]
    rnd.shuffle(c)
    c.sort(key=lambda p: -(('Referral' in p['src']) * .35 + rnd.random()))
    k = min(len(c), {16: 28, 10: 18, 8: 13, 6: 12, 3: 6, 2: 4, 1: 3}[n])
    called = c[:k]
    for i, p in enumerate(called):
        p['score'] = round(4.8 - i * (2.3 / k) - rnd.random() * .2, 1)
        p['result'] = 'Selected' if i < n else 'Waiting list' if i < n + (3 if n >= 8 else 1) else 'No'
        p['pay'] = cost if p['result'] != 'Selected' or rnd.random() < .8 else cost + rnd.choice([500, 1000, 1500])
        INT.append(p)
    SEL += called[:n]
    WAIT += [p for p in called if p['result'] == 'Waiting list']
SAHIL = next(p for p in SEL if p['post'] == 'Kitchen Helper' and p['sex'] == 'M')
if 'Sahil Bhoir' in seen:
    next(p for p in P if p['name'] == 'Sahil Bhoir')['name'] = 'Sahil Kasbe'
if SAHIL['mail']:
    SAHIL['mail'] = 'sahil.bhoir10@mail.example'
SAHIL['name'] = 'Sahil Bhoir'
FOM = next(p for p in SEL if p['post'] == 'Front Office Manager')
FOM['score'] = 4.7
X['interviewed'], X['wait'] = len(INT), len(WAIT)
declined = [p for p in SEL if p['post'] in ('Room Attendant', 'Steward', 'Commis') and p is not SAHIL][3::6][:5]
silent = [p for p in SEL if p['post'] in ('Kitchen Helper', 'Front Office Associate') and p is not SAHIL][5::7][:2]
second = []
for p in declined + silent:
    w = next((q for q in WAIT if q['post'] == p['post'] and q not in second), None)
    second.append(w)
assert all(second) and len(second) == 7
no2 = second[4]
for p in SEL + second:
    p['answer'] = 'Declined' if p in declined or p is no2 else 'No answer' if p in silent else 'Accepted'
    p['offer'] = date(2026, 12, 4) if p in second else date(2026, 11, 30)
ACC = [p for p in SEL + second if p['answer'] == 'Accepted']
X['offers'], X['accepted'], X['declined'], X['silent'] = len(SEL) + len(second), len(ACC), sum(p['answer'] == 'Declined' for p in SEL + second), len(silent)
assert (X['offers'], X['accepted']) == (69, 61)
late = [p for p in ACC if p in second] + [p for p in ACC if p['post'] in ('Room Attendant', 'Steward', 'Gardener', 'Kitchen Helper') and p not in second][::2][:16]
for p in ACC:
    p['join'] = date(2026, 12, 14) if p in late else date(2026, 12, 7)
B1, B2 = [p for p in ACC if p['join'].day == 7], [p for p in ACC if p['join'].day == 14]
SAHIL['join'] = date(2026, 12, 14)
B1, B2 = [p for p in ACC if p['join'].day == 7], [p for p in ACC if p['join'].day == 14]
NOSHOW = [next(p for p in B1 if p['post'] == 'Room Attendant'), next(p for p in B1 if p['post'] == 'Commis')]
for p in ACC:
    p['came'] = p not in NOSHOW and p is not SAHIL
TEAM = [p for p in ACC if p['came']]
X['b1'], X['b1_came'], X['b2'], X['b2_came'], X['team'] = len(B1), sum(p['came'] for p in B1), len(B2), sum(p['came'] for p in B2), len(TEAM)
have = Counter(p['post'] for p in TEAM)
X['open'] = {post: n - have[post] for post, (n, _) in PLAN.items() if n > have[post]}
X['cost'] = sum(p['pay'] for p in TEAM)
X['cost_plan'] = sum(PLAN[p['post']][1] for p in TEAM)
X['above'] = [(p['name'], p['post'], p['pay'], PLAN[p['post']][1]) for p in TEAM if p['pay'] > PLAN[p['post']][1]]
X['src'] = {s: (sum(s in p['src'] for p in P), sum(p['src'][0] == s and p['came'] for p in TEAM)) for s in SRC}
X['src_list'] = {s: (sum(s in p['src'] for p in P), sum(s in p['src'] for p in TEAM)) for s in SRC}
X['status'] = dict(Open=len(P) - len(INT) + 8 - 0, Shortlisted=len(SEL), Hold=len(WAIT), Rejected=len(INT) - len(SEL) - len(WAIT))

# joining forms
for p in ACC:
    p['dob'] = date(rnd.randrange(1985, 2006), rnd.randrange(1, 13), rnd.randrange(1, 28))
SAHIL['dob'] = date(2009, 3, 14)
FOOD = ('Commis', 'Kitchen Helper', 'Chef de Partie', 'Steward', 'Restaurant Supervisor')
food = [p for p in ACC if p['post'] in FOOD]
NOMED = [p for p in B1 if p['came'] and p['post'] in ('Commis', 'Kitchen Helper', 'Chef de Partie')][2::4][:4]
for p in food:
    p['med'] = '' if p in NOMED else (date(2026, 11, 2) + timedelta(days=rnd.randrange(30)))
OLD = next(p for p in food if p['came'] and p not in NOMED and p['join'].day == 14)
OLD['med'] = date(2025, 11, 20)  # more than a year old
X['food'], X['nomed'] = len(food), len(NOMED)
ACT = [('Photo ID and bank details', 0, 1, 1), ('Medical certificate seen (food posts)', 0, 1, 1), ('Uniform and locker', 0, 1, 0), ('House rules and guest safety', 0, 1, 0), ('Fire drill', 2, 1, 0), ('First week talk with the supervisor', 6, 1, 0)]
X['tasks'] = len(ACT) * len(ACC)

# ================================================================ client files
f_ph = lambda p, i: [f"+91 {p[:5]} {p[5:]}", p, f"0{p}", f"{p[:5]}-{p[5:]}", f"91{p}"][i % 5]
plan = [['#Sagarvela Resort, Alibag - people we need for the opening on 18 December 2026'], [], ['#Post', 'Positions', 'Cost a month for one', 'Total']] + [[k, n, c, n * c] for k, (n, c) in PLAN.items()]
plan += [[], ['#TOTAL', X['positions'], '', X['budget']]]
team = [['#Team so far'], [], ['#Name', 'Post', 'Since']] + [[n, t, d] for n, t, d in (('Nandkumar Sarnobat', 'Owner', date(2025, 1, 6)), ('Renuka Thakurdesai', 'General Manager', date(2026, 6, 1)), ('Prajakta Mokal', 'People Manager', date(2026, 9, 1)), ('Anselm Rebello', 'Head Chef', date(2026, 10, 1)), ('Farida Kazi', 'Executive Housekeeper', date(2026, 10, 12)), ('Dinkar Pednekar', 'Chief Engineer', date(2026, 7, 1)), ('Lorna Menezes', 'Sales Manager', date(2026, 9, 14)), ('Ashok Hule', 'Accountant', date(2026, 4, 1)), ('Baban Gawand', 'Head of Security', date(2026, 8, 3)))]
walk = [['#Walk-in register, main gate (written by security)'], [], ['#Day', 'Name', 'Phone', 'Email', 'For what', 'Remark']]
ref = [['#People our team knows'], [], ['#Name', 'Phone', 'Email', 'Post', 'Sent by']]
port = [['applied_on', 'candidate_name', 'email', 'mobile', 'applied_for', 'experience_years', 'current_city', 'expected_salary']]
staff = [r[0] for r in team[4:]]
i = 0
W = {s: [p for p in P if s in p['src']] for s in SRC}
for s in SRC:
    rnd.shuffle(W[s])
for p in W['Portal']:
    i += 1
    port.append([(date(2026, 11, 11) + timedelta(days=rnd.randrange(11))).isoformat(), p['name'] if i % 9 else p['name'].upper(), p['mail'], f_ph(p['phone'], i), rnd.choice(WORDS[p['post']]), rnd.randrange(0, 9), rnd.choice(['Alibag', 'Pen', 'Panvel', 'Mumbai', 'Roha', 'Uran']), PLAN[p['post']][1] + rnd.choice([0, 0, 1000, 2000, 3000])])
for p in W['Walk-in']:
    i += 1
    post = p['other'] if p['other'] and p['src'][0] != 'Walk-in' else p['post']
    a, b = p['name'].split()
    walk.append([date(2026, 11, 10) + timedelta(days=rnd.randrange(12)), f'{b} {a}' if i % 7 == 0 else p['name'], f_ph(p['phone'], i), p['mail'] if p['mail'] and i % 2 else '', rnd.choice(WORDS[post]), rnd.choice(['', '', 'can start now', 'has own bike', 'asks for room'])])
walk[3:] = sorted(walk[3:], key=lambda r: r[0])
for p in W['Referral']:
    i += 1
    post = p['other'] if p['other'] and p['src'][0] != 'Referral' and 'Walk-in' not in p['src'] else p['post']
    ref.append([p['name'], f_ph(p['phone'], i), p['mail'] if p['mail'] and i % 3 else '', rnd.choice(WORDS[post]), rnd.choice(staff)])
assert (len(port) - 1, len(walk) - 3, len(ref) - 3) == (121, 84, 38)
iv = [['#Interviews on Friday 27 and Saturday 28 November'], ['Score 1 to 5. Panel: post lead and Prajakta'], ['#Phone', 'Name', 'Post', 'Score', 'Result', 'Pay agreed', 'Can join']]
for p in sorted(INT, key=lambda p: (list(PLAN).index(p['post']), -p['score'])):
    iv.append([p['phone'], p['name'], p['post'], p['score'], p['result'], p['pay'] if p['result'] != 'No' else '', (f"{p['join']:%d %b}" if p.get('join') else 'any day') if p['result'] != 'No' else ''])
ans = [['#Answers to the offers, Friday 4 December, evening'], [], ['#Phone', 'Name', 'Post', 'Offer of', 'Answer']] + [[p['phone'], p['name'], p['post'], p['offer'], p['answer']] for p in SEL + second]
jf = [['Phone', 'Name', 'Post', 'Joins on', 'Born', 'Gender', 'Medical certificate of', 'Emergency contact']]
for p in sorted(ACC, key=lambda p: (p['join'], p['post'], p['name'])):
    jf.append([p['phone'], p['name'], p['post'], f"{p['join']:%Y-%m-%d}", f"{p['dob']:%d/%m/%Y}", 'Female' if p['sex'] == 'F' else 'Male', (f"{p['med']:%d/%m/%Y}" if p.get('med') else '') if p['post'] in FOOD else 'not needed', '5' + ''.join(str(rnd.randrange(10)) for _ in range(9))])
sheet(os.path.join(OUT, 'Hiring plan and lists - Sagarvela.xlsx'), {'Plan': plan, 'Team so far': team, 'Walk-in register': walk, 'Referrals': ref})
sheet(os.path.join(OUT, 'Interviews 27 and 28 November.xlsx'), {'Interviews': iv, 'Answers': ans})
txt = lambda R: [[(f'{v:%d-%b-%Y}' if isinstance(v, date) else v) for v in r] for r in plain(R)]
write_csv(os.path.join(OUT, 'imp-43-portal-export.csv'), port)
write_csv(os.path.join(OUT, 'imp-43-joining-forms.csv'), jf)
for n_, r in (('hiring-plan', plan), ('team-so-far', team), ('walk-in-register', walk), ('referrals', ref), ('interviews', iv), ('answers', ans)):
    write_csv(os.path.join(OUT, f'imp-43-{n_}.csv'), txt(r))

if __name__ == '__main__':
    print({k: v for k, v in X.items() if k != 'above'})
    print('ABOVE', X['above'])
    n = {k: X[k] for k in ('positions', 'budget', 'people', 'apps', 'lines', 'nomail', 'interviewed', 'offers', 'accepted', 'team', 'cost', 'cost_plan', 'tasks')}
    n.update({f'status {k}': v for k, v in X['status'].items()})
    n.update({f'list {k} {i}': v for k, t in X['src_list'].items() for i, v in enumerate(t)})
    check_notes(('imp-43-sagarvela-coach-notes.md', n), ('imp-43-sagarvela-client-pack.md', {}))
    print('POST', {post: (n, sum(p['post'] == post for p in P), sum(p['post'] == post for p in INT), sum(p['post'] == post for p in SEL + second), sum(p['post'] == post for p in ACC), have[post]) for post, (n, _) in PLAN.items()})
    print('DECL', [(p['name'], p['post']) for p in declined], 'SILENT', [(p['name'], p['post']) for p in silent], 'SECOND', [(p['name'], p['post'], p['answer']) for p in second])
    print('NOSHOW', [(p['name'], p['post']) for p in NOSHOW], 'NOMED', [(p['name'], p['post']) for p in NOMED], 'OLD', OLD['name'], OLD['post'], 'FOM', FOM['name'], 'OTHER', [(p['name'], p['post'], p['other'], p['src']) for p in P if p['other']], 'THREE', [p['name'] for p in three])
