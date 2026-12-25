"""Build the client files and the expected numbers for IMP-45 Shvasadhara Medical Systems.

Support contracts for hospitals: which promise belongs to whom, and what November says about it. Helpdesk beside a running ERPNext.
All people, companies and figures are fictional. Mobile numbers start with 5.
Run: python3 imp-45-build.py   (writes files/ and prints the expected numbers)
"""
import os
import random
import sys
from collections import Counter
from datetime import datetime, time, timedelta

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'scripts'))
from caselib import *  # noqa: E402,F403

OUT = outdir()
rnd = random.Random(4545)
X = {}
DAY = date(2026, 12, 5)  # Saturday, the day of the switch
TEAM = {'Malarvizhi Subbaiah': 'Agent Manager', 'Karthikeyan Palani': 'Agent', 'Joseph Arulraj': 'Agent', 'Nandhini Velan': 'Agent', 'Senthil Murugan': 'Agent', 'Revathi Anand': 'Agent'}

# ---------------------------------------------------------------- 38 hospitals, 14 dealers
W = 'Amudhavalli Bharathiyam Chittirai Devamalar Elankodi Gnanavel Ilavenil Jeevamalar Kavinmozhi Manimekhala Nilavarasi Oviyaselvi Poonguzhal Selvamani Tamilarasi Vaigaimalar Yazhini Arivukodi Kuzhalvai Thenmozhiyal'.split()
CITY = [('Chennai', 'Tamil Nadu', '600032', 14), ('Vellore', 'Tamil Nadu', '632004', 4), ('Salem', 'Tamil Nadu', '636007', 4), ('Madurai', 'Tamil Nadu', '625020', 4), ('Coimbatore', 'Tamil Nadu', '641018', 5), ('Puducherry', 'Puducherry', '605001', 3), ('Nellore', 'Andhra Pradesh', '524001', 2), ('Tirupati', 'Andhra Pradesh', '517501', 2)]
KIND = ['Hospital', 'Medical Centre', 'Nursing Home', "Children's Hospital"]
seen, H = set(), []
cities = [c for c in CITY for _ in range(c[3])]
rnd.shuffle(cities)
for c in cities:
    while True:
        n = f'{rnd.choice(W)} {rnd.choices(KIND, [5, 3, 3, 1])[0]}'
        if n not in seen:
            seen.add(n)
            break
    H.append(dict(name=n, city=c[0], state=c[1], pin=c[2], mail=n.lower().replace(' ', '').replace("'", '') + '.example'))
assert len(H) == 38
DEAL = [f'{w} {k}' for w, k in zip(rnd.sample(W, 14), ['Surgicals', 'Meditech Traders'] * 7)]
kinds = ['Gold'] * 9 + ['Silver'] * 12 + ['Basic'] * 10 + ['expired'] * 3 + ['promised'] * 2 + ['never'] * 2
rnd.shuffle(kinds)
for h, k in zip(H, kinds):
    h['k'] = k
    h['con'] = k if k in ('Gold', 'Silver', 'Basic') else ''
X['con'] = Counter(h['con'] or 'none' for h in H)

# ---------------------------------------------------------------- machines: 173 serial numbers
MODEL = {'VENT-V7': ('Ventilator V7', 'V7'), 'ANAE-A3': ('Anaesthesia workstation A3', 'A3'), 'MON-M12': ('Patient monitor M12', 'M12'), 'PUMP-P2': ('Syringe pump P2', 'P2'), 'DEFI-D1': ('Defibrillator D1', 'D1')}
size = {'Gold': 7, 'Silver': 4, 'Basic': 3}
M = []
for h in H:
    for _ in range(size.get(h['k'], 2) + rnd.randrange(0, 2)):
        it = rnd.choices(list(MODEL), [4, 2, 5, 4, 1])[0]
        M.append(dict(h=h, item=it, sn=f'{MODEL[it][1]}-{rnd.randrange(19, 27)}-{len(M) + 101:04d}'))
X['mach'] = len(M)
of = lambda h: [m for m in M if m['h'] is h]

# ---------------------------------------------------------------- contracts: 46 lines
CON = []


def con(h, typ, a, b, rem=''):
    CON.append(dict(h=h, typ=typ, a=a, b=b, rem=rem))


yr = lambda a: date(a.year + 1, a.month, a.day) - timedelta(days=1)
for h in H:
    if h['con']:
        a = date(2026, rnd.randrange(1, 11), 1)
        h['from'] = a
        con(h, h['con'], a, yr(a))
gold = [h for h in H if h['con'] == 'Gold']
UPG = rnd.sample(gold, 4)
for h in UPG:  # a better contract in the middle of the old one: both are valid on paper
    c = next(c for c in CON if c['h'] is h)
    c['a'], c['b'], c['rem'] = date(2026, 10, 1), date(2027, 9, 30), 'upgrade'
    con(h, 'Silver', date(2026, 4, 1), date(2027, 3, 31))
for h in rnd.sample([h for h in H if h['con'] and h not in UPG], 6):  # last year's paper is still in the list
    c = next(c for c in CON if c['h'] is h)
    con(h, rnd.choice(['Silver', 'Basic']), date(c['a'].year - 1, c['a'].month, 1), c['a'] - timedelta(days=1))
for h in H:
    if h['k'] == 'expired':
        a = date(2025, rnd.randrange(7, 12), 1)
        con(h, rnd.choice(['Silver', 'Basic']), a, yr(a))
    if h['k'] == 'promised':
        a = date(2025, rnd.randrange(9, 12), 1)
        con(h, 'Gold' if len(CON) % 2 else 'Silver', a, yr(a), 'will renew, told on phone')
assert len(CON) == 46, len(CON)
rnd.shuffle(CON)
X['con_rows'] = len(CON)
for h in H:  # the rule: valid today, and the latest start counts
    v = [c for c in CON if c['h'] is h and c['a'] <= DAY <= c['b']]
    assert (max(v, key=lambda c: c['a'])['typ'] if v else '') == h['con'], h
X['two_valid'] = sum(len([c for c in CON if c['h'] is h and c['a'] <= DAY <= c['b']]) > 1 for h in H)

# ---------------------------------------------------------------- people: 96 lines, 91 persons
F = 'Anbu Bhuvana Chandran Deepika Eswari Ganesan Hemalatha Ilango Jayanthi Kannan Latha Mohan Nirmala Prabhu Ranjani Saravanan Thilaga Usha Vasuki Yuvaraj Aravind Geetha Kumaran Meena Philomina'.split()
L = 'Annamalai Balan Chelladurai Dharman Elumalai Govindan Iyyappan Kandasamy Loganathan Marimuthu Natarajan Perumal Raghavan Sundaram Thangavel Venkatesan'.split()
used, P = set(), []


def person(h, role, boss=False):
    while True:
        n = f'{rnd.choice(F)} {rnd.choice(L)}'
        if n not in used:
            used.add(n)
            break
    P.append(dict(h=h, name=n, role=role, boss=boss, mail=n.lower().replace(' ', '.') + '@' + h['mail'], mob='5' + ''.join(str(rnd.randrange(10)) for _ in range(9))))


for i, h in enumerate(H):
    if i < 22:
        person(h, 'Biomedical head', True)
    person(h, rnd.choice(['Nurse in charge, ICU', 'OT in charge']))
while len(P) < 91:
    person(rnd.choice([h for h in H if h['con']]), rnd.choice(['Nurse in charge, ICU', 'Technician', 'Purchase']))
X['people'], X['boss'] = len(P), sum(p['boss'] for p in P)
ph_ = lambda h: [p for p in P if p['h'] is h]

# ---------------------------------------------------------------- the promise
IST = lambda d, t: datetime.combine(d, t)
PLAN = {'Gold': dict(days=range(7), a=time(0, 0), b=None, first=30, fix=6 * 60), 'Silver': dict(days=range(6), a=time(8, 0), b=time(20, 0), first=120, fix=12 * 60), 'Basic': dict(days=range(6), a=time(9, 0), b=time(18, 0), first=240, fix=27 * 60), '': dict(days=range(5), a=time(9, 0), b=time(18, 0), first=540, fix=None)}
HOL = {date(2026, 11, 9): 'Deepavali, closed', date(2026, 12, 25): 'Christmas', date(2027, 1, 1): 'New Year', date(2027, 1, 14): 'Pongal', date(2027, 1, 15): 'Thiruvalluvar Day', date(2027, 1, 26): 'Republic Day'}


def due(c, t, mins):
    """The moment when `mins` working minutes are over, after `t`, in the calendar of the contract."""
    p = PLAN[c]
    if c == 'Gold':
        return t + timedelta(minutes=mins)
    left = timedelta(minutes=mins)
    d = t.date()
    while True:
        if d.weekday() in p['days'] and d not in HOL:
            s, e = max(t, IST(d, p['a'])), IST(d, p['b'])
            if e > s:
                if left <= e - s:
                    return s + left
                left -= e - s
        d += timedelta(days=1)


# ---------------------------------------------------------------- the service book: 1 November to 5 December, 239 lines
SAY = {'VENT-V7': ['Alarm: low pressure', 'Does not start', 'Oxygen sensor error', 'Battery finished in 10 minutes'], 'ANAE-A3': ['Leak test fails', 'Vaporiser loose', 'Screen black'], 'MON-M12': ['SpO2 shows nothing', 'Screen flickers', 'Printer jam'], 'PUMP-P2': ['Occlusion alarm all the time', 'Wrong flow', 'Keys stuck'], 'DEFI-D1': ['Self test failed', 'Battery low']}
B = []
wt = {'Gold': 9, 'Silver': 4, 'Basic': 2.4, '': 1.2}
for i in range(239):
    h = rnd.choices(H, [wt[h['con']] for h in H])[0]
    d = date(2026, 11, 1) + timedelta(days=rnd.randrange(0, 35))
    hr = rnd.choices(range(24), [2, 2, 1, 1, 1, 2, 4, 6, 9, 12, 12, 11, 9, 8, 9, 10, 9, 8, 6, 5, 4, 4, 3, 2])[0]
    t = IST(d, time(hr, rnd.randrange(60)))
    if t >= IST(DAY, time(17, 0)):
        t = IST(DAY, time(rnd.randrange(9, 16), rnd.randrange(60)))
    m = rnd.choice(of(h))
    B.append(dict(h=h, t=t, m=m, say=rnd.choice(SAY[m['item']]), who=rnd.choice(ph_(h)), con=h['con'], pat=m['item'] == 'VENT-V7' and rnd.random() < .35))
B.sort(key=lambda r: r['t'])
night = lambda t: t.time() >= time(21, 0) or t.time() < time(7, 0)
for i, r in enumerate(B):
    r['no'] = i + 1
    c = r['con']
    if night(r['t']):  # the phone lies in the office
        d = r['t'].date() + timedelta(days=1) if r['t'].time() >= time(21, 0) else r['t'].date()
        ans = IST(d, time(8, rnd.randrange(5, 55))) if rnd.random() < .8 or c != 'Gold' else r['t'] + timedelta(minutes=rnd.randrange(8, 28))
    else:
        late = rnd.random() < {'Gold': .12, 'Silver': .17, 'Basic': .15, '': .2}[c]
        lim = PLAN[c]['first']
        ans = due(c, r['t'], lim) + timedelta(minutes=rnd.randrange(12, 130)) if late else due(c, r['t'], rnd.randrange(3, max(4, lim - 5)))
    r['ans'] = ans
    r['in'] = ans <= due(c, r['t'], PLAN[c]['first'])
    r['fix'] = ans + timedelta(minutes=rnd.randrange(40, 2600))
    r['eng'] = rnd.choice(['Karthikeyan', 'Joseph', 'Nandhini', 'Senthil'])
    if r['m']['item'] == 'ANAE-A3':  # only he has the maker's paper
        r['eng'] = 'Joseph'
last = [r for r in B if r['t'].date() >= date(2026, 11, 24)]
OPEN = sorted(rnd.sample(last, 27), key=lambda r: r['t'])
for r in B:
    r['open'] = any(r is o for o in OPEN)
    if not r['open'] and r['fix'] > IST(DAY, time(18, 0)):
        r['fix'] = IST(DAY, time(17, rnd.randrange(60)))
    if r['ans'] > IST(DAY, time(18, 0)):
        r['ans'], r['in'] = r['t'] + timedelta(minutes=9), True
X['book'], X['open'] = len(B), len(OPEN)
lab = lambda c: c or 'none'
X['calls'] = Counter(lab(r['con']) for r in B)
X['intime'] = Counter(lab(r['con']) for r in B if r['in'])
X['pct'] = {k: round(100 * X['intime'][k] / X['calls'][k]) for k in X['calls']}
G = [r for r in B if r['con'] == 'Gold']
X['g_night'], X['g_night_late'] = sum(night(r['t']) for r in G), sum(night(r['t']) and not r['in'] for r in G)
X['g_day'], X['g_day_late'] = sum(not night(r['t']) for r in G), sum(not night(r['t']) and not r['in'] for r in G)
X['g_late'] = X['g_night_late'] + X['g_day_late']
X['penalty'] = X['g_late'] * 5000
X['open_con'] = Counter(lab(r['con']) for r in OPEN)
X['open_pat'] = sum(r['pat'] for r in OPEN)
X['free'] = sum(r['h']['k'] in ('expired', 'promised', 'never') for r in B)
X['top'] = Counter(r['h']['name'] for r in B).most_common(3)
X['free_money'] = X['free'] * 3500  # a visit without a contract has a price, and nobody wrote a bill
X['night_all'] = sum(night(r['t']) for r in B)
X['g_pct_phone'] = round(100 * (X['calls']['Gold'] - X['g_day_late']) / X['calls']['Gold'])  # if somebody had picked up at night
X['night_money'] = X['g_night_late'] * 5000
X['duty_money'] = 600 * 30
X['open_eng'] = Counter(r['eng'] for r in OPEN)
X['open_item'] = Counter(r['m']['item'] for r in OPEN)
mm = Counter(r['m']['sn'] for r in OPEN)
X['again'] = [(k, n, next(r['h']['name'] for r in OPEN if r['m']['sn'] == k), [r['no'] for r in OPEN if r['m']['sn'] == k]) for k, n in mm.items() if n > 1]
X['mach_top'] = [(k, n, next(m['h']['name'] for m in M if m['sn'] == k)) for k, n in Counter(r['m']['sn'] for r in B).most_common(3)]
X['ends'] = sorted((max(c['b'] for c in CON if c['h'] is h and c['a'] <= DAY <= c['b'] and c['typ'] == h['con']), h['name'], h['con']) for h in H if h['con'])
X['ends'] = [e for e in X['ends'] if e[0] <= date(2027, 1, 31)]

# ---------------------------------------------------------------- week 1: what is repaired, what is new
SOLVED = [r for r in OPEN if r['con'] == 'Gold' or r['pat'] or (r['con'] == 'Silver' and r['t'].date() <= date(2026, 11, 28))]
X['w_solved'] = len(SOLVED)
LEFT = [r for r in OPEN if not any(r is s for s in SOLVED)]
X['w_left'] = [(r['no'], r['con'] or 'none') for r in LEFT]
WK = [('W1', IST(date(2026, 12, 7), time(8, 20)), 'Usha Thangavel', 'V7-26-0150', 'Alarm: low pressure', True), ('W2', IST(date(2026, 12, 7), time(10, 5)), None, None, 'Keys stuck', False), ('W3', IST(date(2026, 12, 8), time(16, 30)), 'Hemalatha Loganathan', 'M12-24-0237', 'Screen flickers', False),
      ('W4', IST(date(2026, 12, 9), time(2, 10)), 'Vasuki Natarajan', 'V7-19-0175', 'Does not start', True), ('W5', IST(date(2026, 12, 9), time(15, 40)), 'Chandran Dharman', 'A3-20-0102', 'Leak test fails', False), ('W6', IST(date(2026, 12, 10), time(18, 30)), 'Eswari Raghavan', 'D1-23-0255', 'Battery low', False)]
WEEK = []
for k, t, who, sn, say, pat in WK:
    if not who:  # a Basic hospital with a pump
        mc_ = next(m for m in M if m['h']['con'] == 'Basic' and m['item'] == 'PUMP-P2' and not any(r['h'] is m['h'] for r in OPEN))
        p_ = next(p for p in ph_(mc_['h']) if not p['boss'])
    else:
        p_, mc_ = next(p for p in P if p['name'] == who), next(m for m in M if m['sn'] == sn)
    assert p_['h'] is mc_['h'], k
    WEEK.append(dict(k=k, t=t, who=p_, m=mc_, say=say, pat=pat, con=p_['h']['con']))
X['week'] = [(w['k'], w['t'], w['con'], due(w['con'], w['t'], PLAN[w['con']]['first']), due(w['con'], w['t'], PLAN[w['con']]['fix']) if PLAN[w['con']]['fix'] else None) for w in WEEK]
X['w_open'] = Counter([c for _, c in X['w_left']] + ['none'])  # W3 waits for a yes to the price
X['w_n'] = sum(X['w_open'].values())
X['w_all'] = len(OPEN) + len(WEEK)

# six deadlines to work out by hand
QUIZ = [('A', IST(date(2026, 11, 28), time(23, 40)), 'Gold'), ('B', IST(date(2026, 11, 28), time(19, 15)), 'Silver'), ('C', IST(date(2026, 11, 28), time(17, 20)), 'Basic'), ('D', IST(date(2026, 11, 7), time(16, 30)), 'Basic'), ('E', IST(date(2026, 11, 27), time(16, 0)), ''), ('F', IST(date(2026, 11, 8), time(10, 0)), 'Silver')]
X['quiz'] = [(k, t, c, due(c, t, PLAN[c]['first']), due(c, t, PLAN[c]['fix']) if PLAN[c]['fix'] else None) for k, t, c in QUIZ]

# ================================================================ client files
rows = [['#Service contracts, Gomathi, December 2026'], [], ['#Hospital', 'Town', 'Contract', 'From', 'To', 'Machines', 'Remark']]
sh = lambda n, i: n if i % 4 else n.replace('Hospital', 'Hosp.').replace('Medical Centre', 'Med. Centre').replace('Nursing Home', 'N. Home')
for i, c in enumerate(CON):
    rows.append([sh(c['h']['name'], i), c['h']['city'], c['typ'], c['a'], c['b'], len(of(c['h'])), c['rem']])
terms = [['#What we promise'], [], ['#Contract', 'When', 'First answer', 'Repaired', 'If we are late'], ['Gold', 'Day and night, every day', '30 minutes', '6 hours', 'We pay 5,000 for each late first answer'], ['Silver', 'Monday to Saturday, 8 to 20', '2 hours', '12 working hours', ''], ['Basic', 'Monday to Saturday, 9 to 18', '4 hours', '27 working hours', ''], ['No contract', 'Monday to Friday, 9 to 18', '1 working day (9 hours)', 'no promise, a price first', ''], [], ['Closed (not for Gold): Sundays, 9 November, 25 December, 1, 14, 15 and 26 January']]
sheet(os.path.join(OUT, 'Service contracts.xlsx'), {'Contracts': rows, 'Promises': terms})
write_csv(os.path.join(OUT, 'imp-45-contracts.csv'), [[(f'{v:%d-%b-%Y}' if isinstance(v, date) else v) for v in r] for r in plain(rows)])
write_csv(os.path.join(OUT, 'imp-45-promises.csv'), plain(terms))
cu = [['Customer Name', 'Group', 'City', 'State', 'Pincode']] + [[h['name'], 'Hospital', h['city'], h['state'], h['pin']] for h in H] + [[d, 'Dealer', 'Chennai', 'Tamil Nadu', '600032'] for d in DEAL]
mc = [['Serial No', 'Item Code', 'Item Name', 'Customer']] + [[m['sn'], m['item'], MODEL[m['item']][0], m['h']['name']] for m in M]
sheet(os.path.join(OUT, 'From their ERPNext.xlsx'), {'Customers': cu, 'Machines': mc})
write_csv(os.path.join(OUT, 'imp-45-customers.csv'), plain(cu))
write_csv(os.path.join(OUT, 'imp-45-machines.csv'), plain(mc))
X['cust'] = len(cu) - 1
fm = lambda p, i: [p, f'+91{p}', f'0{p}', f'{p[:5]} {p[5:]}'][i % 4]
pe = [['Hospital', 'Name', 'Job', 'Email', 'Mobile', 'May see all calls of the hospital']] + [[p['h']['name'], p['name'], p['role'], p['mail'], fm(p['mob'], i), 'yes' if p['boss'] else ''] for i, p in enumerate(P)]
for i, p in enumerate(rnd.sample(P, 5)):
    pe.insert(rnd.randrange(3, len(pe)), [p['h']['name'], p['name'].upper() if i % 2 else p['name'], '', p['mail'], fm(p['mob'], i + 1), ''])
X['people_rows'] = len(pe) - 1
write_csv(os.path.join(OUT, 'imp-45-people.csv'), plain(pe))
bk = [['No', 'Date', 'Time', 'Hospital', 'Person', 'Machine', 'Problem', 'First answer', 'Repaired', 'Engineer', 'Remarks']]
for i, r in enumerate(B):
    bk.append([r['no'], f"{r['t']:%d-%m-%Y}", f"{r['t']:%H:%M}", sh(r['h']['name'], i), r['who']['name'], r['m']['sn'], r['say'], f"{r['ans']:%d-%m-%Y %H:%M}", '' if r['open'] else f"{r['fix']:%d-%m-%Y %H:%M}", r['eng'], 'patient on the machine' if r['pat'] else ''])
write_csv(os.path.join(OUT, 'imp-45-service-book.csv'), plain(bk))

if __name__ == '__main__':
    print({k: v for k, v in X.items() if k not in ('quiz', 'week')})
    print('WEEK', [(w['k'], w['who']['name'], w['who']['role'], w['who']['h']['name'], w['who']['h']['city'], w['m']['sn'], w['who']['mob']) for w in WEEK])
    for q in X['quiz'] + X['week']:
        print('QUIZ', q[0], f'{q[1]:%a %d %b %H:%M}', q[2] or 'none', f'{q[3]:%a %d %b %H:%M}', f'{q[4]:%a %d %b %H:%M}' if q[4] else '-')
    print('UPGRADE', [h['name'] for h in UPG], 'EXPIRED', [(h['name'], h['k'], h['city']) for h in H if h['k'] in ('expired', 'promised', 'never')])
    print('OPEN', [(r['no'], f"{r['t']:%d %b %H:%M}", r['h']['name'], r['con'], r['m']['sn'], r['pat']) for r in OPEN][:30])
    F = {f'{k}_pct': f'{k} | {X["calls"][k] if k != "none" else 10} | {X["intime"][k]} ({X["pct"][k]}%)' for k in ('Gold', 'Silver', 'Basic')}
    F.update({'none_pct': f'None | {X["calls"]["none"]} | {X["intime"]["none"]} ({X["pct"]["none"]}%)', 'penalty': f'**{inr(X["penalty"])}**', 'night_money': inr(X['night_money']), 'duty': inr(X['duty_money']), 'free': inr(X['free_money']), 'phone': f'**{X["g_pct_phone"]}%**', 'g_in': f'{X["calls"]["Gold"] - X["g_day_late"]} of {X["calls"]["Gold"]}', 'day': f'{X["g_day_late"]} of {X["g_day"]} were late',
              'contracts': f'Gold {X["con"]["Gold"]}, Silver {X["con"]["Silver"]}, Basic {X["con"]["Basic"]}. No contract: {X["con"]["none"]}', 'machines': f'{X["mach"]} machines. {X["cust"]} customers', 'people': f'{X["people_rows"]} lines, {X["people"]} persons', 'boss': f'{X["boss"]} may see all calls', 'open': f'Gold {X["open_con"]["Gold"]}, Silver {X["open_con"]["Silver"]}, Basic {X["open_con"]["Basic"]}, none {X["open_con"]["none"]}',
              'eng': f'Joseph {X["open_eng"]["Joseph"]}, Nandhini {X["open_eng"]["Nandhini"]}, Senthil {X["open_eng"]["Senthil"]}, Karthikeyan {X["open_eng"]["Karthikeyan"]}', 'machines_open': f'but {len(OPEN) - sum(n - 1 for _, n, _, _ in X["again"])}.', 'solved': f'**{X["w_solved"]}** of the {X["open"]}', 'week_open': f'**{X["w_n"]}** calls open: Silver {X["w_open"]["Silver"]}, Basic {X["w_open"]["Basic"]}, none {X["w_open"]["none"]}', 'week_all': f'{X["w_all"]} calls on the site'})
    t_ = lambda d: f'{d:%a} {d.day} {d:%b} {d:%H:%M}'
    for k, t, c, a, z in X['quiz']:
        F[f'six_{k}'] = f'| {k} | {t_(t)} | {c or "none"} | {t_(a)} | {t_(z) if z else "no promise"} |'
    for k, n, h, nos in X['again']:
        F[f'again_{k}'] = f'{k} ({h})'
        F[f'nos_{k}'] = ', '.join(map(str, nos))
    for e in X['ends']:
        F[f'ends_{e[1]}'] = f'{e[1]} ({e[2]})'
    for r in OPEN:
        if r['pat']:
            F[f'pat_{r["no"]}'] = f'**{r["no"]}** ({r["h"]["name"]}, {r["con"]})'
    for w in WEEK:
        F[f'who_{w["k"]}'] = w['who']['name']
        F[f'sn_{w["k"]}'] = w['m']['sn']
    check_notes(('imp-45-shvasadhara-coach-notes.md', F), ('imp-45-shvasadhara-client-pack.md', {}))
