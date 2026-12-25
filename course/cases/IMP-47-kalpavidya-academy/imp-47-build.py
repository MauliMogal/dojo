"""Build the client files and the expected numbers for IMP-47 Kalpavidya Animation Academy.

Thousands of leads from three portals, six counsellors, one phone number for a family. Which leads brought students, and what did they cost?
All people, companies and figures are fictional. Mobile numbers start with 5.
Run: python3 imp-47-build.py   (writes files/ and prints the expected numbers)
"""
import os
import random
import sys
from collections import Counter, defaultdict
from datetime import datetime, time, timedelta

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'scripts'))
from caselib import *  # noqa: E402,F403

OUT = outdir()
rnd = random.Random(4747)
X = {}
A, Z = date(2026, 6, 1), date(2026, 11, 28)
FEE = {'3D Animation': 145000, 'VFX': 120000, 'Game Art': 160000, 'Motion Graphics': 48000}
PRICE = {'Vidyapanthika': 210, 'Jivikamela': 95, 'Social Ads': 140}
C6 = ['Lavanya Addanki', 'Ravi Teja Muppala', 'Mounika Gaddam', 'Sai Kiran Bandi', 'John Prakash Yerra', 'Divya Racharla']
LEAD_ = {'Srikanth Nalla': C6[:3], 'Farheen Sultana': C6[3:]}
STAT = {'New': 'Open', 'No Answer': 'Ongoing', 'Interested': 'Ongoing', 'Visited': 'Ongoing', 'Joined': 'Won', 'Not Interested': 'Lost', 'Wrong Number': 'Lost', 'Do Not Call': 'Lost'}
WORDS = {'no ans': ('No Answer', ''), 'NA': ('No Answer', ''), 'not lifting': ('No Answer', ''), 'ringing': ('No Answer', ''), 'int': ('Interested', ''), 'call after exams': ('Interested', ''), 'interested, call dec': ('Interested', ''), 'asked fees, will tell': ('Interested', ''),
         'visited': ('Visited', ''), 'came with father': ('Visited', ''), 'campus visit done': ('Visited', ''), 'joined': ('Joined', ''), 'JOINED!!': ('Joined', ''), 'fees paid': ('Joined', ''), 'not int': ('Not Interested', 'No Interest'), 'fees high': ('Not Interested', 'Fees'), 'joined other inst': ('Not Interested', 'Another Institute'), 'too far': ('Not Interested', 'Distance'),
         'wrong no': ('Wrong Number', 'Wrong Number'), 'number not in use': ('Wrong Number', 'Wrong Number'), 'dont call again': ('Do Not Call', 'Asked Not To Be Called'), 'very angry, no more calls': ('Do Not Call', 'Asked Not To Be Called')}
F = 'Aarav Abhinav Aishwarya Akhil Ananya Anjali Anusha Arjun Bhargav Bhavana Chaitanya Charan Deepthi Dhanush Faizan Ganesh Gayatri Harika Harsha Hasini Imran Jahnavi Karthik Keerthana Kiran Kushal Likitha Madhuri Mahesh Manasa Manoj Meghana Naveen Neha Nikhil Nithin Pallavi Pavan Pooja Pranav Praneeth Preethi Rahul Rakesh Ramya Rohit Ruchitha Sahithi Sameer Sandeep Sanjana Santosh Shravya Sneha Sowmya Sruthi Suhas Swathi Tarun Tejaswini Uday Vaishnavi Varun Vinay Yashwanth Zoya'.split()
L = 'Achanta Akula Alluri Ande Bandaru Bathula Boddu Chilukuri Chinta Dasari Devineni Edara Gudipati Guntur Jonnala Kancherla Kandula Karanam Kasturi Kodali Kolli Komma Kota Mandava Maram Medisetti Mekala Merugu Mohammed Nadella Nimmala Oruganti Palle Parvathaneni Peddi Penumatsa Pothula Pulipati Rayapati Sajja Shaik Sunkara Talluri Thota Tummala Uppala Vadlamudi Vattikuti Vemula Yalamanchili'.split()
AREA = 'Ameerpet Kukatpally Miyapur Madhapur Uppal Dilsukhnagar Secunderabad Nizampet Warangal Karimnagar Nalgonda Khammam'.split()

# ---------------------------------------------------------------- the families
used = set()


def phone():
    while True:
        p = '5' + ''.join(str(rnd.randrange(10)) for _ in range(9))
        if p not in used:
            used.add(p)
            return p


day = lambda: A + timedelta(days=int(181 * rnd.random() ** .8))
stamp = lambda d: datetime.combine(d, time(rnd.choices(range(24), [1, 1, 0, 0, 0, 1, 2, 3, 4, 5, 6, 6, 6, 5, 5, 6, 7, 8, 9, 10, 10, 9, 6, 3])[0], rnd.randrange(60), rnd.randrange(60)))
FAM = []
for i in range(3480):
    src = rnd.choices(['Vidyapanthika', 'Jivikamela', 'Social Ads', 'Walk-in', 'Friend'], [30, 33, 33, 2, 2])[0]
    f, l = rnd.choice(F), rnd.choice(L)
    age = rnd.choices([15, 16, 17, 18, 19, 20, 21, 22, 24, 26, 29], [1, 6, 14, 18, 17, 14, 11, 8, 5, 4, 2])[0]
    m = dict(id=i, ph=phone(), first=f, last=l, age=age, area=rnd.choice(AREA), course=rnd.choices(list(FEE), [38, 26, 22, 14])[0], src=src, t=stamp(day()), rows=[], sib='')
    m['mail'] = f'{f}.{l}{rnd.randrange(10, 99)}@mail.example'.lower()
    if src in PRICE:
        m['rows'].append((src, m['t'], f, m['course']))
        if rnd.random() < .17:  # the same person fills in the next portal too
            m['rows'].append((rnd.choice([s for s in PRICE if s != src]), m['t'] + timedelta(days=rnd.randrange(0, 12), minutes=rnd.randrange(5, 900)), f, m['course']))
        if rnd.random() < .10:  # and the same portal sells the person twice
            m['rows'].append((src, m['t'] + timedelta(days=rnd.randrange(1, 60), minutes=rnd.randrange(5, 900)), f, m['course']))
    FAM.append(m)
for m in rnd.sample([m for m in FAM if len(m['rows']) == 1 and m['t'].date() < date(2026, 11, 10)], 26):  # two children, one phone of the father
    s = rnd.choice([x for x in F if x != m['first']])
    m['sib'] = s
    m['rows'].append((rnd.choice(list(PRICE)), m['t'] + timedelta(days=rnd.randrange(0, 15), minutes=7), s, rnd.choice(list(FEE))))
for m in FAM:
    m['rows'] = [r for r in m['rows'] if r[1].date() <= Z]

# ---------------------------------------------------------------- what the counsellors did with them
P_CALL = {'Vidyapanthika': .74, 'Jivikamela': .52, 'Social Ads': .60, 'Walk-in': 1, 'Friend': 1}
GOOD = {'Vidyapanthika': 1.0, 'Jivikamela': .16, 'Social Ads': .55, 'Walk-in': 3.2, 'Friend': 3.6}
for m in FAM:
    m['called'] = rnd.random() < P_CALL[m['src']]
    m['st'], m['why'], m['who'] = 'New', '', ''
    if not m['called']:
        continue
    d = rnd.choices([0, 1, 2, 3, 5, 8, 14, 22], [24, 20, 14, 11, 10, 9, 7, 5])[0] if m['src'] in PRICE else 0
    m['delay'] = d
    m['fc'] = min(m['t'].date() + timedelta(days=d), Z)
    m['delay'] = (m['fc'] - m['t'].date()).days
    m['n'] = rnd.choices([1, 2, 3, 4, 5, 6], [38, 24, 16, 11, 7, 4])[0]
    m['lc'] = min(m['fc'] + timedelta(days=rnd.randrange(0, 6) * (m['n'] - 1)), Z)
    m['who'] = rnd.choice(C6)
    g = GOOD[m['src']] * (1.5 if m['delay'] <= 1 else .7 if m['delay'] <= 3 else .3)
    p = [.090 * g, .055 * g, .17 * min(1, .5 + g / 2), .34, .235, .052, .018]
    m['st'] = rnd.choices(['Joined', 'Visited', 'Interested', 'No Answer', 'Not Interested', 'Wrong Number', 'Do Not Call'], p)[0]
    if m['st'] == 'Joined':
        m['batch'] = 'July 2026' if m['t'].date() < date(2026, 7, 14) else 'October 2026' if m['t'].date() < date(2026, 10, 5) else 'January 2027'
    if m['st'] == 'Visited' and m['t'].date() < date(2026, 9, 20):  # nobody thinks about it since September
        m['st'] = 'Not Interested'
J = [m for m in FAM if m['st'] == 'Joined']
for m in rnd.sample([m for m in FAM if m['st'] in ('No Answer', 'New') and m['src'] in PRICE and m['t'].date() < date(2026, 10, 1)], 17):  # joined, and no list says so
    m['old'], m['st'], m['why'] = m['st'], 'Joined', ''
    m['batch'] = 'October 2026'
FALSE = rnd.sample([m for m in FAM if m['st'] == 'Interested'], 6)  # "joined" for the bonus, but no receipt
for m in FAM:
    m['raw'] = m.get('old', m['st'])
    if m in FALSE:
        m['raw'] = 'Joined'
    m['word'] = rnd.choice([w for w, (s, _) in WORDS.items() if s == m['raw']]) if m['raw'] != 'New' else ''
    if m['st'] in ('Not Interested', 'Wrong Number', 'Do Not Call'):
        m['why'] = WORDS[m['word']][1]
    m['touched'] = bool(m['word'])

# ================================================================ client files
ROWS = {s: sorted([(t, m, n, c) for m in FAM for (src, t, n, c) in m['rows'] if src == s], key=lambda r: r[0]) for s in PRICE}
SP = {'3D Animation': 'Diploma in 3D Animation', 'VFX': 'VFX & Compositing', 'Game Art': 'Game Art and Design', 'Motion Graphics': 'Motion Graphics (Short)'}
CM = {'3D Animation': ['ANIMATION', '3D', '3D ANIMATION'], 'VFX': ['VFX', 'VFX COURSE'], 'Game Art': ['GAMING', 'GAME DESIGN'], 'Motion Graphics': ['MOTION GRAPHICS', 'EDITING']}
AD = {'3D Animation': 'animation', 'VFX': 'vfx', 'Game Art': 'game_art', 'Motion Graphics': 'motion_graphics'}
out = [['Lead ID', 'Received', 'Student', 'Mobile', 'Email', 'Course', 'City', 'Age']] + [[f'SP{70001 + i}', f'{t:%Y-%m-%dT%H:%M:%S}', f'{n} {m["last"]}', f'+91 {m["ph"][:5]} {m["ph"][5:]}', m['mail'], SP[c], m['area'], m['age']] for i, (t, m, n, c) in enumerate(ROWS['Vidyapanthika'])]
write_csv(os.path.join(OUT, 'imp-47-vidyapanthika.csv'), plain(out))
out = [['DATE', 'NAME', 'MOBILE', 'COURSE OF INTEREST', 'PLACE']] + [[f'{t:%d/%m/%Y %H:%M}', f'{n} {m["last"]}'.upper(), f'0{m["ph"]}', rnd.choice(CM[c]), m['area'].upper()] for t, m, n, c in ROWS['Jivikamela']]
write_csv(os.path.join(OUT, 'imp-47-jivikamela.csv'), plain(out))
out = [['created_time', 'full_name', 'phone_number', 'email', 'which_course', 'your_age']] + [[f'{t:%Y-%m-%dT%H:%M:%S}+05:30', f'{n} {m["last"]}', f'p:+91{m["ph"]}', m['mail'], AD[c], m['age']] for t, m, n, c in ROWS['Social Ads']]
write_csv(os.path.join(OUT, 'imp-47-social-ads.csv'), plain(out))

sheets, flat = {}, [['Counsellor', 'Mobile', 'Name', 'Course', 'First call', 'Calls', 'Last call', 'Status', 'How they heard of us']]
fmt = {0: lambda p: p, 1: lambda p: f'+91{p}', 2: lambda p: f'{p[:5]}-{p[5:]}', 3: lambda p: f'0{p}', 4: lambda p: f'{p[:3]} {p[3:6]} {p[6:]}', 5: lambda p: f'91{p}'}
T = [m for m in FAM if m['touched']]
TWO = rnd.sample([m for m in T if m['st'] in ('No Answer', 'Interested') and m not in FALSE and m['n'] > 1 and m['lc'] > m['fc']], 58)  # called by two people: the later call counts
by = defaultdict(list)
for m in T:
    by[m['who']].append((m['lc'], m, m['word'], m['fc'], m['n']))
for m in TWO:
    o = rnd.choice([c for c in C6 if c != m['who']])
    by[o].append((m['fc'], m, rnd.choice(['no ans', 'NA', 'ringing']), m['fc'], 1))
for k, c in enumerate(C6):
    r = [['#Mobile', 'Name', 'Course', 'First call', 'Calls', 'Last call', 'Status', 'How they heard of us']]
    for lc, m, w, fc, n in sorted(by[c], key=lambda x: (x[0], x[1]['id'])):
        v = [fmt[k](m['ph']), f'{m["first"]} {m["last"]}', m['course'], f'{fc:%d-%m-%Y}', n, f'{lc:%d-%m-%Y}', w, {'Walk-in': 'walk in', 'Friend': 'friend'}.get(m['src'], '')]
        r.append(v)
        flat.append([c] + v)
    sheets[c.split()[0]] = r
sheets['Words'] = [['#What they write', 'What it means', 'Reason']] + [[w, s, y] for w, (s, y) in WORDS.items()]
sheet(os.path.join(OUT, 'Counsellor sheets.xlsx'), sheets)
write_csv(os.path.join(OUT, 'imp-47-counsellor-sheets.csv'), plain(flat))
write_csv(os.path.join(OUT, 'imp-47-words.csv'), plain(sheets['Words']))
REG = sorted([m for m in FAM if m['st'] == 'Joined'], key=lambda m: ({'July 2026': 0, 'October 2026': 1, 'January 2027': 2}[m['batch']], m['id']))
fr = [['Receipt', 'Batch', 'Student', "Parent's mobile", 'Course', 'Fee']] + [[f'R{2601 + i}', m['batch'], f'{m["first"]} {m["last"]}', f'{m["ph"][:5]} {m["ph"][5:]}', m['course'], FEE[m['course']]] for i, m in enumerate(REG)]
write_csv(os.path.join(OUT, 'imp-47-fee-register.csv'), plain(fr))

# ================================================================ the numbers
X['rows'] = {s: len(r) for s, r in ROWS.items()}
X['rows_all'] = sum(X['rows'].values())
X['sheet_rows'] = len(flat) - 1
X['families'] = len(FAM)
seen = [m for m in FAM if m['rows']]
X['portal_fam'] = len(seen)
X['again'] = X['rows_all'] - len(seen)  # rows that brought nobody new
X['again_money'] = sum(PRICE[s] for m in seen for s, *_ in sorted(m['rows'], key=lambda r: r[1])[1:])
X['same_portal'] = sum(sum(1 for r in sorted(m['rows'], key=lambda r: r[1])[1:] if r[0] in [q[0] for q in sorted(m['rows'], key=lambda r: r[1])[:sorted(m['rows'], key=lambda r: r[1]).index(r)]] and r[2] == m['first']) for m in seen)
X['sib'] = sum(bool(m['sib']) and len(m['rows']) > 1 for m in FAM)
for m in FAM:  # who brought them first
    m['source'] = sorted(m['rows'], key=lambda r: r[1])[0][0] if m['rows'] else m['src']
X['status'] = Counter(m['st'] for m in FAM)
X['new_src'] = Counter(m['source'] for m in FAM if m['st'] == 'New')
X['never'] = X['status']['New']
X['never_money'] = sum(PRICE[m['source']] for m in FAM if m['st'] == 'New')
X['paid'] = {s: n * PRICE[s] for s, n in X['rows'].items()}
X['paid_all'] = sum(X['paid'].values())
X['by_src'] = Counter(m['source'] for m in FAM)
X['join_src'] = Counter(m['source'] for m in FAM if m['st'] == 'Joined')
X['cost'] = {s: round(X['paid'][s] / X['join_src'][s]) for s in PRICE}
X['batch'] = Counter(m['batch'] for m in REG)
X['reg'], X['reg_missed'], X['false'] = len(REG), sum('old' in m for m in REG), len(FALSE)
c_ = [m for m in FAM if m['called'] and m['src'] in PRICE]
good = lambda M: sum(m['st'] in ('Joined', 'Visited') for m in M)
X['fast'] = [(k, len(q), good(q), round(100 * good(q) / len(q), 1)) for k, q in (('0-1', [m for m in c_ if m['delay'] <= 1]), ('2-3', [m for m in c_ if 2 <= m['delay'] <= 3]), ('4+', [m for m in c_ if m['delay'] >= 4]))]
X['minor'] = sum(m['age'] < 18 for m in FAM if m['source'] in ('Vidyapanthika', 'Social Ads') and m['st'] not in ('Not Interested', 'Wrong Number', 'Do Not Call', 'Joined'))
VIS = [m for m in FAM if m['st'] == 'Visited']
X['visited'], X['visited_fee'] = len(VIS), sum(FEE[m['course']] for m in VIS)
X['vis_course'] = Counter(m['course'] for m in VIS)
OPENST = ('New', 'No Answer', 'Interested', 'Visited')
X['open'] = sum(m['st'] in OPENST for m in FAM)

# who gets the never called: in turn, inside each source, oldest first
NEW = sorted([m for m in FAM if m['st'] == 'New'], key=lambda m: (list(PRICE).index(m['source']), m['t']))
for i, m in enumerate(NEW):
    m['who'] = C6[i % 6]
X['owner'] = Counter(m['who'] for m in FAM if m['st'] in OPENST)
X['owner_new'] = Counter(m['who'] for m in NEW)

# the portal that sold the same person twice
X['twice'] = Counter()
for m in FAM:
    r = sorted(m['rows'], key=lambda r: r[1])
    for i, q in enumerate(r):
        if any(q[0] == o[0] and q[2] == o[2] for o in r[:i]):
            X['twice'][q[0]] += 1
X['twice_sp'] = X['twice']['Vidyapanthika'] * PRICE['Vidyapanthika']

# ---------------------------------------------------------------- week 1: Friday's file from Vidyapanthika, 62 rows
rw = random.Random(474747)
known = [('Do Not Call', 2), ('Joined', 1), ('Not Interested', 3), ('Interested', 2), ('No Answer', 2), ('New', 2)]
KN = [m for st, n in known for m in rw.sample([m for m in FAM if m['st'] == st and m['rows'] and not m['sib'] and m not in FALSE], n)]
FR = []
for i in range(48):
    f, l = rw.choice(F), rw.choice(L)
    while True:
        p = '5' + ''.join(str(rw.randrange(10)) for _ in range(9))
        if p not in used:
            used.add(p)
            break
    FR.append((p, f, l, rw.choices(list(FEE), [38, 26, 22, 14])[0], rw.choice(AREA), rw.randrange(16, 27)))
line = [(p, f, l, c, a, g) for p, f, l, c, a, g in FR] + [(m['ph'], m['first'], m['last'], m['course'], m['area'], m['age']) for m in KN]
rw.shuffle(line)
dbl = [(p, f, l, c, a, g) for p, f, l, c, a, g in rw.sample(FR, 2)]
line += dbl
day4 = [['Lead ID', 'Received', 'Student', 'Mobile', 'Email', 'Course', 'City', 'Age']]
t = datetime(2026, 12, 3, 10, 4)
for i, (p, f, l, c, a, g) in enumerate(line):
    t += timedelta(minutes=rw.randrange(3, 38), seconds=rw.randrange(60))
    day4.append([f'SP{71401 + i}', f'{t:%Y-%m-%dT%H:%M:%S}', f'{f} {l}', f'+91 {p[:5]} {p[5:]}', f'{f}.{l}@mail.example'.lower(), SP[c], a, g])
write_csv(os.path.join(OUT, 'imp-47-week1-vidyapanthika-4dec.csv'), plain(day4))
X['fri_rows'], X['fri_new'], X['fri_known'], X['fri_dbl'] = len(day4) - 1, len(FR), len(KN), len(dbl)
X['kn'] = [(m['st'], m['first'] + ' ' + m['last'], m['ph']) for m in KN]

# ---------------------------------------------------------------- open leads and open deals by person, before and after Mounika
LEADS = [m for m in FAM if m['st'] in ('New', 'No Answer', 'Interested')]
X['leads_open'] = len(LEADS)
X['lead_by'] = Counter(m['who'] for m in LEADS)
X['deal_by'] = Counter(m['who'] for m in VIS)
X['team'] = {k: sum(X['lead_by'][c] for c in v) for k, v in LEAD_.items()}
X['mou'] = X['lead_by']['Mounika Gaddam']
X['fri_each'] = X['fri_new'] // 6
hers = X['mou'] + X['fri_each']
X['hers'] = hers
X['after'] = {c: (X['lead_by'][c] + X['fri_each'] + hers // 5, X['lead_by'][c] + X['fri_each'] + -(-hers // 5)) for c in C6 if c != 'Mounika Gaddam'}
X['leads_after'] = X['leads_open'] + X['fri_new']
X['crm_all'] = X['families'] + X['fri_new']
X['closed'] = X['families'] - X['open']
X['seats'] = 120 - X['batch']['January 2027']
X['late_rate'] = X['fast'][2][3]
X['could'] = round(X['never'] * X['late_rate'] / 100)
sib = [m for m in FAM if m['sib'] and len(m['rows']) > 1 and m['st'] == 'No Answer']
X['desk'] = [(m['first'], m['sib'], m['last'], m['ph'], m['who'], m['course']) for m in sib[:2]]
false = sorted(FALSE, key=lambda m: m['who'])
X['false_who'] = Counter(m['who'] for m in FALSE)

if __name__ == '__main__':
    for k, v in X.items():
        print(k, dict(v) if isinstance(v, Counter) else v)
    n = inr
    F_ = dict(rows=n(X['rows_all']), all_rows=n(X['rows_all'] + X['sheet_rows']), fam=f'**{n(X["families"])}**', portal=f'**{n(X["portal_fam"])}**', again=n(X['again']), again_money=n(X['again_money']), twice=f'(Vidyapanthika {X["twice"]["Vidyapanthika"]}, Jivikamela {X["twice"]["Jivikamela"]}, Social Ads {X["twice"]["Social Ads"]})', twice_all=f'-{sum(X["twice"].values())}', other=f'-{X["again"] - sum(X["twice"].values()) - X["sib"]}', sib=f'-{X["sib"]}', claim=n(X['twice_sp']),
              touched=f'{n(X["sheet_rows"])} rows, {n(sum(m["touched"] for m in FAM))} families', two=f'{len(TWO)} stand in two sheets', walk=f'Walk-ins {X["by_src"]["Walk-in"]} and friends {X["by_src"]["Friend"]}', new=f'| {n(X["never"])} | Open |', noans=f'| {X["status"]["No Answer"]} | Ongoing |', inter=f'| {X["status"]["Interested"]} | Ongoing |', visited=f'| {X["visited"]} | Ongoing, become deals |', joined=f'| {X["status"]["Joined"]} | Won |', notint=f'| {X["status"]["Not Interested"]} | Lost (No Interest', wrong=f'| {X["status"]["Wrong Number"]} | Lost |', dnc=f'| {X["status"]["Do Not Call"]} | Lost |',
              missed=f'**{X["reg_missed"]} students stand in no sheet as joined**', false=f'**{X["false"]} "joined" have no receipt.**', minor=f'{X["minor"]} open leads are younger than 18', open_=f'Open: {n(X["open"])} families. Closed: {X["closed"]}', leads=f'**{n(X["leads_open"])}**', fee=n(X['visited_fee']), paid_all=n(X['paid_all']), never_money=f'**{n(X["never_money"])}**', team=f'the {n(X["team"]["Farheen Sultana"])} of her team',
              hers=f'She had {X["hers"]} ({X["mou"]} and Friday\'s {X["fri_each"]})', crm_all=f'{n(X["crm_all"])} leads', after=n(X['leads_after']), fri=f'{X["fri_rows"]} rows. {X["fri_new"]} are new families, {X["fri_known"]} are known, {X["fri_dbl"]} stand in the file twice', seats=f'He needs {X["seats"]} students', could=f'about {X["could"]} visits', sp_each=f'Vidyapanthika leads: {X["new_src"]["Vidyapanthika"]}, that is {X["new_src"]["Vidyapanthika"] // 6} for each of the six',
              fast=f'{X["fast"][0][2]} of {X["fast"][0][1]} ({X["fast"][0][3]}%)', mid=f'{X["fast"][1][2]} of {X["fast"][1][1]} ({X["fast"][1][3]}%)', slow=f'{X["fast"][2][2]} of {X["fast"][2][1]} ({X["fast"][2][3]}%)', recent=f'the {sum(m["st"] == "New" and m["t"].date() >= date(2026, 11, 15) for m in FAM)} from the last two weeks')
    for s_ in PRICE:
        F_[f'src_{s_}'] = f'| {s_} | {n(X["by_src"][s_])} | {X["new_src"][s_]} | {X["join_src"][s_]} | {n(X["paid"][s_])} | {n(X["cost"][s_])} |'
    for a_, s_ in (('Friends', 'Friend'), ('Walk-ins', 'Walk-in')):
        F_[f'src_{s_}'] = f'| {a_} | {X["by_src"][s_]} | 0 | {X["join_src"][s_]} | 0 | 0 |'
    for c, lab in zip(C6, ('Lavanya', 'Ravi Teja', 'Mounika', 'Sai Kiran', 'John Prakash', 'Divya')):
        F_[f'own_{lab}'] = f'| {lab} | {X["lead_by"][c]} | {X["deal_by"][c]} |'
        if c in X['after']:
            F_[f'after_{lab}'] = f'{lab} {X["after"][c][0]} or {X["after"][c][1]}'
    for r_, v_ in Counter(m['why'] for m in FAM if m['st'] == 'Not Interested').items():
        F_[f'why_{r_}'] = f'{r_} {v_}'
    check_notes(('imp-47-kalpavidya-coach-notes.md', F_), ('imp-47-kalpavidya-client-pack.md', dict(sp=n(X['rows']['Vidyapanthika']), cm=n(X['rows']['Jivikamela']), ad=n(X['rows']['Social Ads']), sh=n(X['sheet_rows']), reg=X['reg'], all=n(X['rows_all']))))
