"""Build the client files and the expected numbers for IMP-44 Toyavarta Water Systems.

Frappe CRM beside a running ERPNext on one site: items become products, a won deal becomes a customer, a quotation comes out of a deal.
All people, companies and figures are fictional. Mobile numbers start with 5. GST 18% on everything is a practice value.
Run: python3 imp-44-build.py   (writes files/ and prints the expected numbers)
"""
import os
import random
import sys
from collections import Counter
from datetime import timedelta

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'scripts'))
from caselib import *  # noqa: E402,F403

OUT = outdir()
rnd = random.Random(4444)
X = {}
GST = D('0.18')
AREA = {'Central Gujarat': ['Vadodara', 'Anand', 'Nadiad', 'Ahmedabad'], 'South Gujarat': ['Surat', 'Vapi', 'Bharuch', 'Navsari'], 'Saurashtra': ['Rajkot', 'Jamnagar', 'Bhavnagar', 'Morbi'], 'Mumbai': ['Mumbai', 'Thane', 'Vasai']}
OF = {c: a for a, L in AREA.items() for c in L}
PIN = {'Vadodara': '390010', 'Anand': '388001', 'Nadiad': '387001', 'Ahmedabad': '380015', 'Surat': '395002', 'Vapi': '396191', 'Bharuch': '392001', 'Navsari': '396445', 'Rajkot': '360001', 'Jamnagar': '361001', 'Bhavnagar': '364001', 'Morbi': '363641', 'Mumbai': '400059', 'Thane': '400601', 'Vasai': '401201'}
STATE = lambda c: 'Maharashtra' if OF[c] == 'Mumbai' else 'Gujarat'
REP = {'Central Gujarat': ['Krupa Vyas', 'Paresh Gohil'], 'South Gujarat': ['Nirav Desai'], 'Saurashtra': ['Zankhana Raval'], 'Mumbai': ['Imtiaz Shaikh']}

# ---------------------------------------------------------------- 36 items
ITEM = [('RO-250', 'RO plant 250 LPH', 'Machines', 78000), ('RO-500', 'RO plant 500 LPH', 'Machines', 145000), ('RO-1000', 'RO plant 1000 LPH', 'Machines', 245000), ('RO-2000', 'RO plant 2000 LPH', 'Machines', 410000), ('SF-S', 'Softener small', 'Machines', 38000), ('SF-M', 'Softener medium', 'Machines', 62000), ('SF-L', 'Softener large', 'Machines', 118000), ('FL-SAND', 'Sand filter', 'Machines', 34000), ('FL-CARB', 'Carbon filter', 'Machines', 36500), ('UV-40', 'UV unit 40 LPM', 'Machines', 28000),
        ('CS-MEMB', 'Membrane 4040, spare', 'Spares', 16500), ('CS-CART', 'Cartridge 20 inch', 'Spares', 180), ('CS-ANTI', 'Antiscalant 5 kg', 'Spares', 1450), ('CS-SALT', 'Softener salt 25 kg', 'Spares', 420), ('CS-RESIN', 'Resin 25 litre', 'Spares', 4200), ('CS-UVL', 'UV lamp 40 W', 'Spares', 1650), ('CS-PUMP', 'Dosing pump', 'Spares', 6800), ('CS-HOUS', 'Filter housing', 'Spares', 1200), ('SV-INST', 'Installation', 'Services', 12000), ('SV-AMC', 'Yearly care contract', 'Services', 18000),
        ('RM-SKID', 'SS skid frame', 'Raw Material', None), ('RM-PUMP1', 'Pump 1 HP', 'Raw Material', None), ('RM-PUMP2', 'Pump 2 HP', 'Raw Material', None), ('RM-VESS', 'FRP vessel 1054', 'Raw Material', None), ('RM-VESL', 'FRP vessel 1665', 'Raw Material', None), ('RM-MPV', 'Multiport valve', 'Raw Material', None), ('RM-PIPE', 'PVC pipe 1 inch', 'Raw Material', None), ('RM-ELB', 'PVC elbow 1 inch', 'Raw Material', None), ('RM-PANL', 'Control panel', 'Raw Material', None), ('RM-SAND', 'Silica sand 50 kg', 'Raw Material', None), ('RM-CARB', 'Activated carbon 25 kg', 'Raw Material', None), ('RM-ROTA', 'Rotameter', 'Raw Material', None), ('RM-GAUG', 'Pressure gauge', 'Raw Material', None), ('RM-CABL', 'Cable 3 core', 'Raw Material', None), ('RM-BOLT', 'SS bolt set', 'Raw Material', None), ('RM-MHOU', 'Membrane housing', 'Raw Material', None)]
PRICE = {c: p for c, _, _, p in ITEM if p}
X['items'], X['priced'], X['raw'] = len(ITEM), len(PRICE), sum(g == 'Raw Material' for _, _, g, _ in ITEM)
NAME = {c: n for c, n, _, _ in ITEM}

# ---------------------------------------------------------------- 64 customers in ERPNext
W = 'Ambuvela Jaldharini Trunavat Malhartej Rudravali Saptavela Kanakvira Devarshini Ratnavela Suvarnika Meghatva Vindhyavi Omkarika Tejasmita Charuvati Nilambari Prabhavika Gauritej Harshvela Indravati Kalpavati Lalitva Madhuvrat Nandavela Panchavi Revatika Sharavati Tapovira Urmivela Vasundhi'.split()
KIND = {'Housing Society': ('Co-operative Housing Society Ltd', 'society'), 'Hotel': ('Hotels Pvt Ltd', 'hotel'), 'Hospital': ('Hospital', 'hosp'), 'Factory': ('Industries Pvt Ltd', 'ind')}
F1 = 'Amisha Bhavesh Chintan Dhara Falguni Gaurang Hetal Ishaan Jignesh Komal Lina Mitesh Nilam Pooja Rajal Samir Tejal Urvashi Viral Yamini Akash Binal Chirag Devang Foram Harsh Jalpa Ketan Mayank Neeta'.split()
L1 = 'Amin Bhatt Chauhan Dave Gandhi Joshi Kothari Lad Mistry Nayak Oza Parmar Rana Soni Thakor Vora'.split()
people = set()


def person():
    while True:
        n = f'{rnd.choice(F1)} {rnd.choice(L1)}'
        if n not in people:
            people.add(n)
            return n


mob = lambda: '5' + ''.join(str(rnd.randrange(10)) for _ in range(9))
names, CUST = set(), []


def firm(kind=None, city=None):
    while True:
        k = kind or rnd.choices(list(KIND), [22, 14, 10, 18])[0]
        c = city or rnd.choices(list(OF), [14, 4, 3, 9, 9, 3, 3, 2, 7, 3, 3, 3, 6, 3, 2])[0]
        w = rnd.choice(W)
        n = f'{w} {KIND[k][0]}'
        if n not in names:
            names.add(n)
            return dict(name=n, word=w, kind=k, city=c, area=OF[c], person=person(), mob=mob())


def tax_no(o):
    pan = ''.join(rnd.choice('ABCDEFGHJKLMNPRSTUVWXYZ') for _ in range(3)) + 'C' + o['word'][0] + f'{rnd.randrange(1000, 9999)}' + rnd.choice('ABCDEFGHJKLMNPRSTUVWXYZ')
    return gstin('27' if STATE(o['city']) == 'Maharashtra' else '24', pan)


for k, n in (('Housing Society', 22), ('Hotel', 14), ('Hospital', 10), ('Factory', 18)):
    for _ in range(n):
        o = firm(k)
        o['gstin'] = tax_no(o) if k in ('Hotel', 'Factory') else ''
        CUST.append(o)
X['cust'] = len(CUST)
short = lambda o: {'Housing Society': f"{o['word']} CHS", 'Hotel': f"Hotel {o['word']}", 'Hospital': f"{o['word']} Hosp.", 'Factory': f"{o['word']} Inds"}[o['kind']]  # how people write it

# ---------------------------------------------------------------- the quotation log: 41 lines
rday = lambda a, b: a + timedelta(days=rnd.randrange((b - a).days + 1))
MACH = [c for c, _, g, _ in ITEM if g == 'Machines']
Q = []
qn = 101


def quote(o, kind='live', stage=None, day=None, **k):
    global qn
    c, q, z = rnd.choice(MACH), rnd.choice([1, 1, 1, 2, 2, 3]), rnd.choice([0, 0, 3, 5])
    net = D(PRICE[c]) * q * (100 - z) / 100 + PRICE['SV-INST']
    r = dict(no=qn, rev=0, o=o, item=c, qty=q, disc=z, net=net, kind=kind, stage=stage, day=day or rday(date(2026, 10, 5), date(2026, 11, 28)), rep=rnd.choice(REP[o['area']]) if o['area'] != 'Central Gujarat' else ('Krupa Vyas', 'Paresh Gohil')[qn % 2], close=rday(date(2026, 12, 14), date(2027, 2, 26)), **k)
    qn += 1
    Q.append(r)
    return r


old = rnd.sample(CUST, 11)
new = []
while len(new) < 18:
    o = firm()
    if o['kind'] in ('Hotel', 'Factory'):
        o['gstin'] = tax_no(o)
    new.append(o)
live = [(o, True) for o in old] + [(o, False) for o in new]
rnd.shuffle(live)
for i, (o, is_old) in enumerate(live):
    quote(o, stage='Final talk' if i % 5 in (1, 3) else 'Quotation sent', old=is_old)
LIVE = list(Q)
for r in rnd.sample(LIVE, 7):  # an earlier version of the same quotation still stands in the log
    n = 2 if r is LIVE[4] else 1
    r['rev'] = n
    for v in range(n):
        Q.append({**r, 'rev': v, 'kind': 'older', 'net': r['net'] + D(rnd.choice([4000, 7000, 11000])) * (n - v), 'day': r['day'] - timedelta(days=9 * (n - v))})
while sum(r['kind'] == 'older' for r in Q) < 9:
    r = next(x for x in LIVE if x['rev'] == 0 and not x.get('stop'))
    r['rev'] = 1
    Q.append({**r, 'rev': 0, 'kind': 'older', 'net': r['net'] + 6000, 'day': r['day'] - timedelta(days=8)})
DONE = [quote(o, 'order', 'Won', date(2026, 11, d), old=True) for o, d in zip(rnd.sample([c for c in CUST if c not in old], 3), (6, 13, 20))]
assert len(Q) == 41, len(Q)
for r in Q:  # Mehul reads the log aloud at the kickoff on 26 November, so nothing in it is younger than the 25th
    if r['day'] > date(2026, 11, 25):
        r['day'] = date(2026, 11, 25) - timedelta(days=r['day'].day - 25)
said = lambda r: r['net'] * (1 + GST) if r['rep'] == 'Paresh Gohil' else r['net']  # he writes the price with tax
X['log_n'], X['log_sum'] = len(Q), sum(said(r) for r in Q)
S = lambda k: [r for r in Q if r['kind'] == k]
par = [r for r in LIVE if r['rep'] == 'Paresh Gohil']
X['steps'] = [('The log as it stands', len(Q), X['log_sum']), ('Older versions of the same quotation', -len(S('older')), -sum(said(r) for r in S('older'))), ('Orders that are in ERPNext already', -3, -sum(said(r) for r in DONE)), (f'Tax inside the prices of Paresh, {len(par)} quotations', 0, -sum(said(r) - r['net'] for r in par))]
X['live_n'], X['live_sum'] = len(LIVE), sum(r['net'] for r in LIVE)
assert X['live_n'] == sum(a[1] for a in X['steps']) == 29 and X['live_sum'] == sum(a[2] for a in X['steps'])
CH_ = {'Enquiry': 10, 'Site survey': 25, 'Quotation sent': 50, 'Final talk': 75}
X['stage'] = {t: (sum(r['stage'] == t for r in LIVE), sum(r['net'] for r in LIVE if r['stage'] == t)) for t in ('Quotation sent', 'Final talk')}
X['weighted'] = sum(r['net'] * CH_[r['stage']] / 100 for r in LIVE)
X['rep'] = {p: (sum(r['rep'] == p for r in LIVE), sum(r['net'] for r in LIVE if r['rep'] == p)) for L in REP.values() for p in L}
X['orgs'] = len(CUST) + len(new)

# ---------------------------------------------------------------- enquiries: 186 lines
SRC = ['Website form', 'Trade portal', 'Phone', 'Exhibition', 'Reference']
WANT = ['RO plant for {n} flats', 'Softener, hard water', 'RO for kitchen, {n} covers', 'Water plant for process, {n} litre per hour', 'Old plant finished, wants new', 'Price of 1000 LPH', 'Carbon filter for smell']
BAD = ['Our plant is leaking since 3 days', 'Nobody came for service', 'Membrane change, when?', 'TDS too high again', 'Pump makes noise', 'AMC visit pending']
OTHER = ['Wants dealership', 'CV for site engineer', 'Sells PVC pipe', 'Wants dealership for Kutch', 'SEO offer']
E = []


def enq(kind, **k):
    c = rnd.choices(list(OF), [14, 4, 3, 9, 9, 3, 3, 2, 7, 3, 3, 3, 6, 3, 2])[0]
    e = dict(kind=kind, day=rday(date(2026, 9, 1), date(2026, 11, 28)), name=person(), mob=mob(), city=c, src=rnd.choices(SRC, [30, 40, 15, 8, 7])[0], want=rnd.choice(WANT).format(n=rnd.choice([40, 60, 80, 120, 200])), called=rnd.random() < .42)
    e.update(k)
    E.append(e)
    return e


for _ in range(128):
    enq('lead')
LEADS = [e for e in E]
for o in rnd.choices(CUST, k=23):
    enq('service', name=o['person'], mob=o['mob'], city=o['city'], want=rnd.choice(BAD), src=rnd.choice(['Website form', 'Phone']), org=o['name'])
for e in rnd.sample(LEADS, 17):  # the same person again, often through the portal
    E.append({**e, 'kind': 'twice', 'day': min(e['day'] + timedelta(days=rnd.randrange(1, 12)), date(2026, 11, 28)), 'src': rnd.choice(['Trade portal', 'Website form']), 'called': False, 'want': rnd.choice(['Price?', e['want'], 'Call me'])})
for _ in range(10):
    enq('other', want=rnd.choice(OTHER))
for r in rnd.sample([r for r in LIVE if not r['old']], 8):  # has a quotation already
    enq('quoted', name=r['o']['person'], mob=r['o']['mob'], city=r['o']['city'], day=r['day'] - timedelta(days=6), called=True)
E.sort(key=lambda e: e['day'])
X['enq'] = len(E)
assert X['enq'] == 186
X['kinds'] = Counter(e['kind'] for e in E)
X['leads'] = len(LEADS)
X['lead_area'] = Counter(OF[e['city']] for e in LEADS)
X['lead_state'] = Counter('Contacted' if e['called'] else 'New' for e in LEADS)
X['lead_src'] = Counter(e['src'] for e in LEADS)

# ---------------------------------------------------------------- week 1, 7 to 11 December
pick = lambda f: next(r for r in LIVE if f(r) and not r.get('used') and not r.update(used=1))
W1 = pick(lambda r: r['rep'] == 'Krupa Vyas' and r['old'])  # known customer
W2 = pick(lambda r: r['rep'] == 'Nirav Desai' and not r['old'] and r['o'].get('gstin'))  # new customer
W3 = pick(lambda r: r['rep'] == 'Imtiaz Shaikh' and not r['old'])  # Mumbai, quotation and order
L4 = pick(lambda r: r['rep'] == 'Zankhana Raval')
Q3 = [('RO-1000', 1, 5), ('SF-M', 1, 5), ('SV-INST', 1, 0)]
q3 = sum(D(PRICE[c]) * q * (100 - z) / 100 for c, q, z in Q3)
C5 = [e for e in LEADS if OF[e['city']] == 'South Gujarat' and e['called']][0], [e for e in LEADS if OF[e['city']] == 'Central Gujarat' and e['called']][0]
V5 = (D(83000), D(157000))  # two leads become deals, stage Site survey
AFTER = [r for r in LIVE if r not in (W1, W2, W3, L4)]
X['q3'], X['q3_tax'], X['q3_all'] = q3, q3 * GST, q3 * (1 + GST)
X['w_n'], X['w_sum'] = len(AFTER) + 2, sum(r['net'] for r in AFTER) + sum(V5)
X['w_weighted'] = sum(r['net'] * CH_[r['stage']] / 100 for r in AFTER) + sum(V5) * CH_['Site survey'] / 100
X['won_sum'] = W1['net'] + W2['net'] + q3
X['w_stage'] = {t: (sum(r['stage'] == t for r in AFTER), sum(r['net'] for r in AFTER if r['stage'] == t)) for t in ('Quotation sent', 'Final talk')}
X['w_stage']['Site survey'] = (2, sum(V5))
UP = {c: PRICE[c] * 104 // 100 for c in PRICE}  # the new list from 10 December
T3 = next(r for r in LIVE if r['o']['name'] == 'Kalpavati Hospital')  # hypercare: won a second time under a short name
FIN = [r for r in AFTER if r is not T3]
X['f_n'], X['f_sum'] = len(FIN) + 2, sum(r['net'] for r in FIN) + sum(V5)
X['f_weighted'] = sum(r['net'] * CH_[r['stage']] / 100 for r in FIN) + sum(V5) * CH_['Site survey'] / 100
X['f_won'] = X['won_sum'] + T3['net']

# ================================================================ client files
ph = lambda p, i: [p, f'+91 {p}', f'0{p}', f'{p[:5]} {p[5:]}'][i % 4]
it = [['Item Code', 'Item Name', 'Item Group', 'Default Unit of Measure', 'HSN', 'Selling price from 1 April, without GST']] + [[c, n, g, 'Nos', '995461' if c == 'SV-INST' else '998719' if c == 'SV-AMC' else '84212190' if g != 'Raw Material' else '84219900', p or ''] for c, n, g, p in ITEM]
cu = [['Customer Name', 'Group', 'Territory', 'GSTIN', 'Address', 'City', 'State', 'Pincode', 'Contact', 'Mobile']] + [[o['name'], o['kind'], o['area'], o['gstin'], f"{rnd.randrange(1, 90)} {rnd.choice(['Ring Road', 'Station Road', 'Canal Road', 'GIDC Road', 'Market Road'])}", o['city'], STATE(o['city']), PIN[o['city']], o['person'], o['mob']] for o in CUST]
sheet(os.path.join(OUT, 'From their ERPNext.xlsx'), {'Items': it, 'Customers': cu})
write_csv(os.path.join(OUT, 'imp-44-items.csv'), plain(it))
write_csv(os.path.join(OUT, 'imp-44-customers.csv'), plain(cu))
lg = [['#Quotation log, sales team, on 25 November 2026'], [], ['#Quote No', 'Date', 'Customer', 'City', 'What', 'Qty', 'Amount', 'Sales', 'Order expected', 'Remarks']]
SAYQ = {'Quotation sent': ['sent on WhatsApp', 'sent, waiting', 'sent, committee will decide', 'mail sent'], 'Final talk': ['last meeting next week', 'wants 2% more off', 'almost done', 'advance promised'], 'Won': ['order done, in ERP', 'SO made by Bhupendrabhai', 'order in ERP']}
for i, r in enumerate(sorted(Q, key=lambda r: (r['day'], r['no']))):
    lg.append([f"TWS/Q/{r['no']}" + (f" R{r['rev']}" if r['rev'] else ''), r['day'], short(r['o']) if r['old'] else r['o']['name'], r['o']['city'], NAME[r['item']] + ' + installation', r['qty'], said(r), r['rep'], r['close'], '' if r['kind'] == 'older' else rnd.choice(SAYQ[r['stage']])])
lg += [[], ['', '', '', '', '', '#TOTAL', X['log_sum']]]
sheet(os.path.join(OUT, 'Quotation log.xlsx'), {'Log': lg})
write_csv(os.path.join(OUT, 'imp-44-quotation-log.csv'), [[(f'{v:%d-%b-%Y}' if isinstance(v, date) else v) for v in r] for r in plain(lg)])
en = [['Date', 'Name', 'Mobile', 'Society or company', 'City', 'Came by', 'What they want', 'Called?']]
for i, e in enumerate(E):
    en.append([f"{e['day']:%d/%m/%Y}", e['name'].upper() if i % 9 == 0 else e['name'], ph(e['mob'], i), e.get('org', '') if i % 2 else '', e['city'] if i % 11 else e['city'].upper(), e['src'], e['want'], 'yes' if e['called'] else ''])
write_csv(os.path.join(OUT, 'imp-44-enquiries.csv'), plain(en))

if __name__ == '__main__':
    for a in X['steps']:
        print('STEP', a[0], a[1], inr(a[2]))
    print('LIVE', X['live_n'], inr(X['live_sum']), 'weighted', inr(X['weighted']), {k: (a, inr(b)) for k, (a, b) in X['stage'].items()}, {k: (a, inr(b)) for k, (a, b) in X['rep'].items()}, 'orgs', X['orgs'])
    print('ENQ', dict(X['kinds']), 'leads', X['leads'], dict(X['lead_area']), dict(X['lead_state']), dict(X['lead_src']))
    for k, r in (('W1', W1), ('W2', W2), ('W3', W3), ('L4', L4)):
        print(k, r['no'], r['o']['name'], '|', short(r['o']), r['o']['city'], r['o'].get('gstin'), NAME[r['item']], r['qty'], inr(r['net']), inr(said(r)), r['stage'], r['rep'])
    print('Q3', inr(q3), inr(X['q3_tax']), inr(X['q3_all']), 'CONV', [(e['name'], e['city'], e['want']) for e in C5], 'WEEK', X['w_n'], inr(X['w_sum']), inr(X['w_weighted']), {k: (a, inr(b)) for k, (a, b) in X['w_stage'].items()}, 'WON', inr(X['won_sum']))
    print('T3', T3['no'], T3['rep'], T3['stage'], inr(T3['net']), inr(said(T3)), 'FINAL', X['f_n'], inr(X['f_sum']), inr(X['f_weighted']), inr(X['f_won']), 'UP', {k: UP[k] for k in ('RO-500', 'RO-1000')})
    print('OLD', [(short(r['o']), r['o']['name'], r['o']['city']) for r in LIVE if r['old']])
    print('REV', [(r['no'], r['rev'], r['o']['name']) for r in LIVE if r['rev']], 'DONE', [(r['no'], r['o']['name'], inr(said(r)), r['rep']) for r in DONE])
    n = {k: X[k] for k in ('items', 'priced', 'raw', 'cust', 'log_n', 'log_sum', 'live_n', 'live_sum', 'weighted', 'orgs', 'enq', 'leads', 'q3', 'q3_tax', 'q3_all', 'w_n', 'w_sum', 'w_weighted', 'won_sum', 'f_n', 'f_sum', 'f_weighted', 'f_won')}
    n.update({f'step {t}': abs(v) for t, _, v in X['steps']})
    n.update({f'{a} {k} {i}': v for a in ('stage', 'rep', 'w_stage') for k, t in X[a].items() for i, v in enumerate(t)})
    n.update({f'{a} {k}': v for a in ('kinds', 'lead_area', 'lead_state') for k, v in X[a].items()})
    check_notes(('imp-44-toyavarta-coach-notes.md', n), ('imp-44-toyavarta-client-pack.md', {}))
