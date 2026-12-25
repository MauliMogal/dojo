"""Build the client files and the expected numbers for IMP-50 Urdhvagati Elevators.

A CRM that nobody opens. What is in it, what is true, and why the list was empty all the time.
The messy site itself is made by imp-50-mess.py on a private test site.
All people, companies and figures are fictional. Mobile numbers start with 5.
Run: python3 imp-50-build.py   (writes files/ and prints the expected numbers)
"""
import os
import random
import sys
from collections import Counter
from datetime import datetime, time, timedelta

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'scripts'))
from caselib import *  # noqa: E402,F403

OUT = outdir()
rnd = random.Random(5050)
X = {}
TODAY = date(2026, 11, 30)
STAFF = ['Hardik Solanki', 'Kajal Parmar', 'Viral Chauhan', 'Foram Dave', 'Jayesh Rathwa', 'Tejas Gohel', 'Mansi Kapadia']
GONE = ['Rohan Desai', 'Meera Nair']
# the fourteen stages of the agency: name, chance, kind, which of the later five
STAGE = [('Qualification', 10, 'Open', 'Qualification'), ('Site Visit Planned', 80, 'Ongoing', 'Qualification'), ('Site Visit Done', 30, 'Ongoing', 'Qualification'), ('Drawing Shared', 95, 'Ongoing', 'Quotation'), ('Proposal Shared', 25, 'Ongoing', 'Quotation'), ('Quotation Sent', 25, 'Ongoing', 'Quotation'), ('Revised Quotation', 25, 'Ongoing', 'Quotation'), ('Under Discussion', 50, 'Ongoing', 'Negotiation'), ('Negotiation', 70, 'Ongoing', 'Negotiation'), ('Price Too High?', 5, 'On Hold', 'Negotiation'), ('Final Stage', 90, 'Ongoing', 'Negotiation'), ('Ready to Close', 90, 'Ongoing', 'Negotiation'), ('Won', 100, 'Won', 'Won'), ('Lost', 0, 'Lost', 'Lost')]
FIVE = {k: v for k, _, _, v in STAGE}
CHANCE = {'Qualification': 10, 'Quotation': 30, 'Negotiation': 60}
A_ = 'Aarohanam Akshayam Anantanam Arihantam Bhavyam Chandanam Devalayam Dharoharam Ekatvam Gaganam Hemkunjam Indravanam Kalpavanam Kesarnandam Lalitam Madhuvanam Malharam Manibhadram Nakshatram Navkaram Omkaresham Parijatam Pratishtham Raghukulam Ratnadvipam Riddhisiddham Sahajavanam Samarpanam Sanskrutim Shantivanam Shilpavanam Shreemadam Siddhivanam Sopanam Suvidham Swarnimam Tejomayam Tribhuvanam Udayavanam Vaibhavam Vardhamanam Vasundharam Vishwakarmam Yashodhanam'.split()
B_ = ['Buildcon', 'Developers', 'Infra', 'Realty', 'Housing Society', 'Hospital', 'Hotels', 'Projects']
BL = 'Tower A;Tower B;Block C;Phase 2;Phase 3;Annexe;Main Building;Corporate Park;Row 4;Club House'.split(';')
CT = ['Ahmedabad', 'Gandhinagar', 'Vadodara', 'Surat', 'Rajkot', 'Mehsana', 'Anand']
orgs = []
while len(orgs) < 226:
    o = f'{rnd.choice(A_)} {rnd.choice(B_)}'
    if o not in orgs:
        orgs.append(o)
used = set()


def phone():
    while True:
        p = '5' + ''.join(str(rnd.randrange(10)) for _ in range(9))
        if p not in used:
            used.add(p)
            return p


F = 'Alpesh Bhargav Chirag Darshana Falguni Girish Hetal Ila Janak Ketan Lata Mukesh Nisha Pankaj Rekha Sanjay Trupti Umesh Varsha Yogesh'.split()
L = 'Amin Bhatt Contractor Dholakia Gajjar Jani Kothari Limbani Majmudar Nanavati Oza Panchal Raval Sheth Thakkar Vora'.split()
per = {o: (f'{rnd.choice(F)} {rnd.choice(L)}', phone(), rnd.choice(CT)) for o in orgs}


def val(n):
    return n * rnd.randrange(95, 240) * 10000


used_b = set()


def bld(o):
    while True:
        b = rnd.choice(BL)
        if (o, b) not in used_b:
            used_b.add((o, b))
            return b


D = []


def deal(kind, owner, made, touched, stage, **k):
    o = k.pop('org', None) or rnd.choice(orgs)
    n = rnd.choices([1, 2, 3, 4, 6, 8], [22, 34, 18, 14, 8, 4])[0]
    D.append(dict(kind=kind, org=o, bld=bld(o), n=n, v=val(n), owner=owner, made=made, touched=touched, stage=stage, **k))
    return D[-1]


dd = lambda a, b: a + timedelta(days=rnd.randrange((b - a).days + 1))
live_stage = ['Qualification', 'Site Visit Planned', 'Site Visit Done', 'Drawing Shared', 'Proposal Shared', 'Quotation Sent', 'Revised Quotation', 'Under Discussion', 'Negotiation', 'Price Too High?', 'Final Stage', 'Ready to Close']
s0 = date(2025, 10, 6)
# 44 live deals that stand in the CRM and in the Monday sheet. Nobody but Kajal has moved them since summer
for i in range(44):
    ow = STAFF[i % 7]
    m = dd(date(2026, 3, 1), date(2026, 7, 31)) if ow != 'Kajal Parmar' else dd(date(2026, 6, 1), date(2026, 11, 10))
    deal('both', ow if rnd.random() < .8 or ow == 'Kajal Parmar' else 'Rohan Desai', m, m + timedelta(days=rnd.randrange(0, 20)) if ow != 'Kajal Parmar' else dd(date(2026, 11, 16), date(2026, 11, 29)), rnd.choice(live_stage[:8]), who=ow)
for d in D:  # since 12 November nobody can save a deal. Kajal goes on writing notes
    if d['owner'] == 'Kajal Parmar':
        d['note'], d['touched'] = d['touched'], max(d['made'], d['touched'] - timedelta(days=17))
        assert d['touched'] <= date(2026, 11, 12)
# 3 live deals that only the CRM knows: Rohan's, forgotten on the day he left
for v, ow in ((8, 'Hardik Solanki'), (6, 'Foram Dave'), (4, 'Tejas Gohel')):
    x = deal('crm', 'Rohan Desai', dd(date(2026, 6, 10), date(2026, 7, 20)), dd(date(2026, 7, 25), date(2026, 8, 12)), 'Negotiation', who=ow)
    x['n'], x['v'] = v, v * rnd.randrange(105, 150) * 10000
for i in range(108):  # dead, but open in the CRM
    m = dd(s0, date(2026, 6, 30))
    deal('dead', rnd.choice(STAFF[:1] + STAFF[2:] + GONE * 2), m, m + timedelta(days=rnd.randrange(0, 40)), rnd.choice(live_stage))
for i in range(16):  # won and built, still open in the CRM
    m = dd(s0, date(2026, 5, 30))
    deal('won', rnd.choice(STAFF[:1] + STAFF[2:] + GONE), m, m + timedelta(days=rnd.randrange(5, 60)), rnd.choice(['Final Stage', 'Ready to Close', 'Negotiation']))
for i, o in enumerate(['TEST 1', 'Test Deal', 'abc', 'Demo Client']):
    D.append(dict(kind='test', org=o, bld='', n=1, v=99999999, owner='Rohan Desai' if i % 2 else 'agency', made=date(2025, 10, 3 + i), touched=date(2025, 10, 3 + i), stage='Ready to Close', who=''))
for i in range(137):  # closed properly, until June
    m = dd(s0, date(2026, 4, 30))
    w = rnd.random() < .3
    deal('closed', rnd.choice(STAFF + GONE), m, m + timedelta(days=rnd.randrange(20, 60)), 'Won' if w else 'Lost')
assert len(D) == 312
OPEN = [d for d in D if d['kind'] in ('both', 'crm', 'dead', 'won', 'test')]
X['deals'], X['open'], X['open_v'] = len(D), len(OPEN), sum(d['v'] for d in OPEN)
X['test_v'] = sum(d['v'] for d in OPEN if d['kind'] == 'test')
X['kinds'] = Counter(d['kind'] for d in D)
X['past'] = 0
for d in D:  # the closing date was a must, so everybody typed the end of some month
    e = d['made'] + timedelta(days=rnd.randrange(30, 120))
    d['close'] = date(e.year, e.month, 28)
    if d in OPEN and d['close'] < TODAY:
        X['past'] += 1
X['forecast'] = sum(d['v'] * dict((a, b) for a, b, _, _ in STAGE)[d['stage']] // 100 for d in OPEN)

open(os.path.join(OUT, 'Mail from Rajnibhai.txt'), 'w', encoding='utf-8').write("""From: Rajnibhai Limbachiya, Urdhvagati Elevators
Date: Friday 27 November 2026, 21:40
Subject: CRM

Sir,

we have your CRM since October last year. An agency made it for us.
My people say it is not good. Nobody opens it.
In the first week it showed 40 crore of open business. We are 40 people. I closed it.
Every Monday we sit together with our Excel, like before.

The plan ends on 31 December. I will not pay again for this.
If you want to say something, come on Monday, 30 November, 11:00. After our meeting.

Rajnibhai
Sent from my phone
""")

# ---------------------------------------------------------------- the Monday sheet of Nimisha: 58 lines
sheet_ = []
for d in [d for d in D if d['kind'] == 'both']:
    d['now'] = rnd.choices(['Qualification', 'Quotation', 'Negotiation'], [20, 45, 35])[0]
    d['v_now'] = d['v'] if rnd.random() < .6 else int(d['v'] * rnd.choice([.9, .92, .95, 1.05]) // 10000 * 10000)
    if d['who'] == 'Kajal Parmar':  # the only one who works in it
        d['now'], d['v_now'] = FIVE[d['stage']], d['v']
    sheet_.append(d)
only = []
for i in range(11):  # new since summer, never typed into the CRM
    o = rnd.choice(orgs)
    n = rnd.choice([1, 2, 2, 3, 4])
    v = val(n)
    x = dict(kind='excel', org=o, bld=bld(o), n=n, v=v, v_now=v, who=rnd.choice(STAFF[:1] + STAFF[2:]), now=rnd.choice(['Qualification', 'Quotation', 'Quotation', 'Negotiation']))
    only.append(x)
gone_ = []
for i, why in enumerate(['gone to another brand, Oct', 'line 12 again', 'project stopped']):
    if i == 1:
        x = dict(sheet_[11], dead=why)
    else:
        o = rnd.choice(orgs)
        n = rnd.choice([2, 3])
        v = val(n)
        x = dict(kind='sheet_dead', org=o, bld=bld(o), n=n, v=v, v_now=v, who=rnd.choice(STAFF), now='Quotation', dead=why)
    gone_.append(x)
CRMO = [d for d in D if d['kind'] == 'crm']
for d in CRMO:
    d['now'], d['v_now'] = 'Negotiation', d['v']
LIVE = sheet_ + only + CRMO
X['live'], X['live_v'] = len(LIVE), sum(d['v_now'] for d in LIVE)
X['live_stage'] = Counter(d['now'] for d in LIVE)
X['live_who'] = Counter(d['who'] for d in LIVE)
X['weighted'] = sum(d['v_now'] * CHANCE[d['now']] // 100 for d in LIVE)
X['crm_only_v'] = sum(d['v_now'] for d in CRMO)
X['crm_only'] = [(d['org'], d['bld'], d['n'], d['v'], d['who'], str(d['made'])) for d in CRMO]
MS = sheet_[:20] + [gone_[0]] + sheet_[20:36] + only[:6] + [gone_[1]] + sheet_[36:] + only[6:] + [gone_[2]]
X['sheet'], X['sheet_v'] = len(MS), sum(d['v_now'] for d in MS)
say = {'Qualification': ['visit', 'site visit next week', 'first talk'], 'Quotation': ['quote given', 'qtn', 'revised qtn'], 'Negotiation': ['nego', 'final talk', 'price']}
short = lambda o, i: o if i % 3 else o.replace('Developers', 'Dev.').replace('Housing Society', 'HSG SOC').replace('Buildcon', 'Bldcon').upper()
rows = [['#Monday sheet, Nimisha, 30 November 2026'], [], ['#No', 'Party', 'Site', 'Lifts', 'Amount', 'Who', 'Status', 'Remark']]
for i, d in enumerate(MS):
    rows.append([i + 1, short(d['org'], i), d['bld'], d['n'], d['v_now'], d['who'].split()[0], rnd.choice(say[d['now']]), d.get('dead', '')])
rows.append(['', 'Total', '', sum(d['n'] for d in MS), X['sheet_v'], '', '', ''])
sheet(os.path.join(OUT, 'Monday sheet.xlsx'), {'30 November': rows})
write_csv(os.path.join(OUT, 'imp-50-monday-sheet.csv'), plain(rows[2:]))

# ---------------------------------------------------------------- 31 companies stand twice in the CRM
tw = lambda o, i: [o.upper() + ' LTD', f'{o} Pvt Ltd', f'{o}, Gujarat', f'M/s {o}'][i % 4]
real = sorted({d['org'] for d in D if d['kind'] != 'test'} | set(orgs[:150]))
DBL = {o: tw(o, i) for i, o in enumerate(rnd.sample([o for o in real], 31))}
X['orgs_real'], X['orgs_crm'] = len(real), len(real) + len(DBL) + 4
for i, d in enumerate(D):  # some deals hang on the double
    d['crm_org'] = DBL[d['org']] if d['org'] in DBL and rnd.random() < .5 else d['org']

# ---------------------------------------------------------------- leads: 640, and a rule that gives them to people who left
LEADS = []
for i in range(640):
    m = datetime.combine(dd(date(2025, 10, 10), date(2026, 11, 29)), time(rnd.randrange(9, 20), rnd.randrange(60)))
    LEADS.append(dict(name=f'{rnd.choice(F)} {rnd.choice(L)}', mob=phone(), city=rnd.choice(CT), src=rnd.choices(['Website', 'IndiaMart', 'Architect', 'Phone'], [40, 30, 12, 18])[0], t=m))
LEADS.sort(key=lambda r: r['t'])
RULE = date(2026, 8, 14)  # since the day Rohan left
for i, r in enumerate(LEADS):
    late = r['t'].date() >= RULE
    r['owner'] = GONE[i % 2] if late else rnd.choice(STAFF + GONE)
    r['status'] = 'New' if late else rnd.choices(['Contacted', 'Nurture', 'Unqualified', 'Junk', 'New'], [30, 25, 25, 12, 8])[0]
ORPH = [r for r in LEADS if r['t'].date() >= RULE]
X['leads'], X['orph'] = len(LEADS), len(ORPH)
X['orph_new'] = sum(r['t'].date() >= date(2026, 11, 1) for r in ORPH)
X['orph_src'] = Counter(r['src'] for r in ORPH)
X['orph_who'] = Counter(r['owner'] for r in ORPH)

# ---------------------------------------------------------------- what the seven said about the open deals (Thu 3 December)
D.sort(key=lambda d: (d['made'], d['org']))
for i, d in enumerate(D):
    d['id'] = f'CRM-DEAL-2026-{i + 1:05d}'
rq = random.Random(505050)
DK = rq.sample([d for d in D if d['kind'] == 'dead' and d['owner'] in GONE], 9)
ANS = [['Deal on the site', 'Company', 'Building', 'Lifts', 'Amount', 'Owner on the site', 'Asked', 'Answer']]
for d in OPEN:
    if d['kind'] == 'both':
        d['asked'], d['ans'] = d['who'], rq.choice(['alive', 'yes, alive', 'alive, see Monday sheet'])
    elif d['kind'] == 'crm' or d in DK:
        d['asked'], d['ans'] = d.get('who') or rq.choice(STAFF), rq.choice(["don't know, was Rohan's" if d['owner'] == 'Rohan Desai' else "don't know, was Meera's", 'no idea'])
    elif d['kind'] == 'dead':
        d['asked'], d['ans'] = d['owner'] if d['owner'] in STAFF else rq.choice(STAFF), rq.choice(['lost, price', 'lost, other brand', 'project stopped', 'no answer since months', 'lost'])
    elif d['kind'] == 'won':
        d['asked'], d['ans'] = d['owner'] if d['owner'] in STAFF else rq.choice(STAFF), rq.choice(['built, running', 'done, paid', 'order, installed'])
    else:
        d['asked'], d['ans'] = 'Nimisha Joshi', 'what is this?'
for d in sorted(OPEN, key=lambda d: d['id']):
    ANS.append([d['id'], d['crm_org'], d['bld'], d['n'], d['v'], d['owner'] if d['owner'] != 'agency' else 'Agency', d['asked'], d['ans']])
write_csv(os.path.join(OUT, 'imp-50-answers-from-the-team.csv'), plain(ANS))
kind = lambda a: 'alive' if 'alive' in a else 'dont know' if a.startswith(("don't", 'no idea')) else 'test' if a.startswith('what') else 'won' if a.startswith(('built', 'done', 'order')) else 'lost'
X['answers'] = Counter(kind(d['ans']) for d in OPEN)
X['dk_v'] = sum(d['v'] for d in OPEN if kind(d['ans']) == 'dont know')
X['touched60'] = Counter(d['owner'] for d in OPEN if d['touched'] >= date(2026, 10, 1))
X['kajal'] = (sum(d['kind'] == 'both' and d['who'] == 'Kajal Parmar' for d in D), sum(d['v_now'] for d in LIVE if d['who'] == 'Kajal Parmar'))
X['dbl'] = len(DBL)
X['dbl_open'] = sum(d['crm_org'] in DBL.values() for d in LIVE if d['kind'] != 'excel')
X['same_amount'] = sum(d['v'] == d['v_now'] for d in sheet_)
# the must fields of the agency, and what people typed
MUST = [('Shaft Width', 'Int'), ('Shaft Depth', 'Int'), ('Overhead Height', 'Int'), ('Competitor', 'Data'), ('Architect', 'Data'), ('GST Number', 'Data'), ('Budget Approved By', 'Data'), ('Decision Date', 'Date')]
LATE = [('Pit Depth', 'Int'), ('Competitor Price', 'Currency'), ('Consultant', 'Data')]  # added on 12 November, and not in the window
junk = {'Int': [0, 0, 1, 1111], 'Data': ['.', 'NA', '-', 'x'], 'Date': [None], 'Currency': [0, 1]}
good = {'Int': [1650, 1800, 1950, 2100], 'Data': ['told by phone'], 'Date': [None], 'Currency': [1000000]}
X['junk'] = Counter()
for d in D:
    d['must'] = {}
    for f_, t_ in MUST:
        bad = rq.random() < (.35 if d['owner'] == 'Kajal Parmar' else .83)
        d['must'][f_] = str(d['close']) if t_ == 'Date' else rq.choice(junk[t_] if bad else good[t_])
        if bad and t_ != 'Date':
            X['junk'][f_] += 1
X['junk_pct'] = {k: round(100 * v / len(D)) for k, v in X['junk'].items()}

# ---------------------------------------------------------------- the twelve that nobody knew: calls of Fri 4 December
X['twelve'] = [(d['id'], d['org'], d['bld'], d['v'], d['owner'], d['kind'] == 'crm') for d in sorted(OPEN, key=lambda d: d['id']) if kind(d['ans']) == 'dont know']
X['dbl_with_deals'] = len({d['crm_org'] for d in D} & set(DBL.values()))
X['by_month_leads'] = Counter(str(r['t'])[:7] for r in ORPH)
X['built'] = (len([d for d in OPEN if d['kind'] == 'won']), sum(d['v'] for d in OPEN if d['kind'] == 'won'))

# ---------------------------------------------------------------- Monday 7 December: what the seven say in the room, one sentence for each deal
rm = random.Random(710)
MONTH = [date(2026, 12, 31), date(2027, 1, 31), date(2027, 2, 28), date(2027, 3, 31), date(2027, 4, 30), date(2027, 5, 31), date(2027, 6, 30)]
WHEN = {'Negotiation': [35, 45, 20, 0, 0, 0, 0], 'Quotation': [0, 20, 40, 40, 0, 0, 0], 'Qualification': [0, 0, 0, 30, 40, 20, 10]}
ROOM = []
for d in sorted(LIVE, key=lambda d: (STAFF.index(d['who']), d['org'], d['bld'])):
    ROOM.append(dict(org=d['org'], bld=d['bld'], n=d['n'], who=d['who'], st=d['now'], v=d['v_now'], when=rm.choices(MONTH, WHEN[d['now']])[0], say='', only_crm=d['kind'] == 'crm'))
pick = lambda who, st, i=0: [r for r in ROOM if r['who'] == who and r['st'] == st and not r['only_crm']][i]
gg, ya, na = [next(r for r in ROOM if r['only_crm'] and r['who'].startswith(w)) for w in ('Hardik', 'Foram', 'Tejas')]
gg.update(st='Lost', say='I was there on Saturday. Signed with another brand on 20 November. They waited for our call since August')
ya.update(v=ya['v'] - 300000, when=MONTH[1], say='alive! They want the new price. 3 lakh less, then they sign')
na.update(when=MONTH[0], say='alive. I am there on Thursday')
w_ = pick('Viral Chauhan', 'Negotiation')
w_.update(st='Won', say='signed on Saturday')
l_ = pick('Mansi Kapadia', 'Quotation')
l_.update(st='Lost', say='lost, price')
for who, a_, b_ in (('Foram Dave', 'Quotation', 'Negotiation'), ('Tejas Gohel', 'Quotation', 'Negotiation'), ('Jayesh Rathwa', 'Quotation', 'Negotiation'), ('Hardik Solanki', 'Qualification', 'Quotation'), ('Viral Chauhan', 'Qualification', 'Quotation')):
    r = [r for r in ROOM if r['who'] == who and r['st'] == a_ and not r['only_crm'] and not r['say']]
    if r:
        r[0].update(st=b_, when=rm.choices(MONTH, WHEN[b_])[0], say='is now in ' + b_)
fresh = [o for o in orgs if o not in real]
NEW7 = [dict(org=fresh[0], bld='Tower A', n=2, who='Kajal Parmar', st='Quotation', v=3100000, when=MONTH[2], say='new, since 17 November. The CRM did not take it', only_crm=False), dict(org=fresh[1], bld='Main Building', n=3, who='Jayesh Rathwa', st='Qualification', v=4650000, when=MONTH[4], say='new, since Friday', only_crm=False)]
AFTER = [r for r in ROOM if r['st'] not in ('Won', 'Lost')] + NEW7
X['m7'] = dict(open=len(AFTER), value=sum(r['v'] for r in AFTER), lifts=sum(r['n'] for r in AFTER), stages=dict(Counter(r['st'] for r in AFTER)), who=dict(Counter(r['who'] for r in AFTER)))
X['m7_news'] = [(r['who'], r['org'], r['bld'], r['n'], r['v'], r['st'], r['say']) for r in ROOM + NEW7 if r['say']]
LM = {}
for r in AFTER:
    e = LM.setdefault(str(r['when'])[:7], [0, 0, 0])
    e[0] += r['n']
    e[1] += r['n'] * (r['st'] == 'Negotiation')
    e[2] += 1
X['lifts_by_month'] = dict(sorted(LM.items()))
write_csv(os.path.join(OUT, 'imp-50-monday-7-december.csv'), plain([['#Who', 'Company', 'Building', 'Lifts', 'Amount', 'Stage', 'Decision until', 'What they say']] + [[r['who'], r['org'], r['bld'], r['n'], r['v'], r['st'], r['when'] if r['st'] not in ('Won', 'Lost') else '', r['say']] for r in sorted(ROOM + NEW7, key=lambda r: STAFF.index(r['who']))]))
# Monday 14 December: the hospital signs
A14 = [r for r in AFTER if r is not na]
X['m14'] = dict(open=len(A14), value=sum(r['v'] for r in A14), lifts=sum(r['n'] for r in A14))
X['jayesh'] = [(r['org'], r['bld'], r['n'], r['v'], r['st']) for r in A14 if r['who'] == 'Jayesh Rathwa']
X['jayesh_v'] = sum(r['v'] for r in A14 if r['who'] == 'Jayesh Rathwa')
L14 = {}
for r in A14:
    e = L14.setdefault(str(r['when'])[:7], [0, 0])
    e[0] += r['n']
    e[1] += r['n'] * (r['st'] == 'Negotiation')
X['lifts_14'] = dict(sorted(L14.items()))
X['dead_v'] = sum(d['v'] for d in OPEN if d['kind'] == 'dead')
X['live_old_v'] = sum(d['v'] for d in OPEN if d['kind'] in ('both', 'crm'))
X['only_v'] = sum(d['v_now'] for d in only)
X['gone_v'] = [(d['org'], d['v_now'], d['dead']) for d in gone_]
X['nov_src'] = Counter(r['src'] for r in ORPH if r['t'].date() >= date(2026, 11, 1))
X['older_src'] = Counter(r['src'] for r in ORPH if r['t'].date() < date(2026, 11, 1))
X['no_new'] = sum(r['v'] for r in NEW7)
assert X['open_v'] == X['test_v'] + X['built'][1] + X['dead_v'] + X['live_old_v'] and X['live_v'] == X['sheet_v'] - sum(v for _, v, _ in X['gone_v']) + X['crm_only_v']

if __name__ == '__main__':
    for k, v in X.items():
        print(k, dict(v) if isinstance(v, Counter) else v)
    m7, m14 = X['m7'], X['m14']
    N = {'open': X['open'], 'open value': X['open_v'], 'tests': X['test_v'], 'built': X['built'][1], 'dead': X['dead_v'], 'both, old amounts': X['live_old_v'] - X['crm_only_v'], 'only crm': X['crm_only_v'], 'only sheet': X['only_v'], 'sheet': X['sheet_v'], 'true': X['live_v'], 'forecast true': X['weighted'], 'forecast crm': X['forecast'], 'twelve': X['dk_v'], 'kajal': X['kajal'][1], 'leads': X['leads'], 'after 14 August': X['orph'], 'november': X['orph_new'], 'website': X['orph_src']['Website'], 'indiamart': X['orph_src']['IndiaMart'], 'phone': X['orph_src']['Phone'], 'architect': X['orph_src']['Architect'], 'of the two': sum(r['owner'] in GONE for r in LEADS), 'companies': X['orgs_crm'], 'real': X['orgs_real'], 'after 7 dec': m7['value'], 'lifts 7': m7['lifts'], 'new ones': X['no_new'], 'without them': m7['value'] - X['no_new'], 'after 14 dec': m14['value'], 'lifts 14': m14['lifts'], 'jayesh': X['jayesh_v'], 'order': X['lifts_by_month']['2026-12'][1] + X['lifts_by_month']['2027-01'][1], 'older leads': X['orph'] - X['orph_new'], 'past': X['past']}
    N.update({f'{k} {c[0]}': c[3] for k in ('crm_only',) for c in X[k]})
    N.update({f'stage {k}': f'{k} {v}' for k, v in X['live_stage'].items()})
    N.update({f'who {k}': f"{k.split()[0]} {v}" for k, v in [*X['live_who'].items(), *m7['who'].items()]})
    N.update({f'stage after {k}': f'{k} {v}' for k, v in m7['stages'].items()})
    N.update({f'lifts {k}': f'| {a} | {n} |' for k, (a, n, _) in X['lifts_by_month'].items()})
    N.update({f'news {o}': v for _, o, _, _, v, st, say in X['m7_news'] if not say.startswith('is now')})
    check_notes(('imp-50-urdhvagati-coach-notes.md', N), ('imp-50-urdhvagati-client-pack.md', {'sheet lines': X['sheet']}))
