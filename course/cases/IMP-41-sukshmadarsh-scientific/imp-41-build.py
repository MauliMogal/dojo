"""Build the client files and the expected numbers for IMP-41 Sukshmadarsh Scientific.

A move from another cloud CRM to Frappe CRM: organizations, contacts, deals of a whole year, leads, notes. All people, companies and figures are fictional.
Mobile numbers start with 5. The export copies the usual look of such tools. The exact columns are a guess.
Run: python3 imp-41-build.py   (writes files/ and prints the expected numbers)
"""
import os
import random
import sys
from collections import Counter, defaultdict
from datetime import timedelta

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'scripts'))
from caselib import *  # noqa: E402,F403

OUT = outdir()
rnd = random.Random(4141)
X = {}
TODAY = date(2026, 11, 30)  # the day of the export
RATE = 88  # rupees for a dollar, story rate

# ---------------------------------------------------------------- people in sales
TEAM = {'Vinay Gambhir': 'Sales Manager', 'Harleen Sodhi': 'Sales Manager', 'Rakesh Dhiman': 'Sales User', 'Sunita Malhotra': 'Sales User', 'Tarun Bisht': 'Sales User', 'Nafisa Qureshi': 'Sales User', 'Gurpreet Lamba': 'Sales User'}
GONE = 'Deepak Walia'  # left on 31 August
SEG = {'Education': 'Rakesh Dhiman', 'Pharmaceuticals': 'Sunita Malhotra', 'Healthcare': 'Tarun Bisht', 'Retail & Wholesale': 'Nafisa Qureshi'}
OLD_IND = {'Education': ['Education', 'College', 'EDUCATION'], 'Pharmaceuticals': ['Pharma', 'Pharmaceutical', 'Pharma / Biotech'], 'Healthcare': ['Hospital', 'Hospital/Clinic', 'Healthcare'], 'Retail & Wholesale': ['Dealer', 'Reseller', 'Dealer/Distributor']}

# ---------------------------------------------------------------- 112 organizations
CITY = [('Ambala', 'Haryana'), ('Karnal', 'Haryana'), ('Hisar', 'Haryana'), ('Ludhiana', 'Punjab'), ('Patiala', 'Punjab'), ('Baddi', 'Himachal Pradesh'), ('Dehradun', 'Uttarakhand'), ('Meerut', 'Uttar Pradesh'), ('Lucknow', 'Uttar Pradesh'), ('Jaipur', 'Rajasthan'), ('Delhi', 'Delhi'), ('Indore', 'Madhya Pradesh'), ('Guwahati', 'Assam'), ('Ranchi', 'Jharkhand')]
A = 'Aravindam Bodhini Chaitraval Dhruvika Ekatra Falguna Gyanlok Haritima Indravat Jyotsana Kaumudi Lokayan Manasvi Navodhya Omkriti Pragyan Ritambhara Saraswant Tejomay Udbhava Vagdevi Yashasvi Zenobi Akshaypatra Bhaskaran Chandrika'.split()
KIND = {'Education': ['College of Science', 'Degree College', 'Institute of Technology', 'Senior Secondary School'], 'Pharmaceuticals': ['Pharma Labs', 'Biotech', 'Formulations', 'Lifesciences'], 'Healthcare': ['Hospital', 'Diagnostics', 'Pathology Lab', 'Medical Centre'], 'Retail & Wholesale': ['Scientific Stores', 'Lab Traders', 'Instruments Agency']}
O, names = [], set()
for ind, n in (('Education', 43), ('Pharmaceuticals', 29), ('Healthcare', 25), ('Retail & Wholesale', 14)):
    while sum(o['ind'] == ind for o in O) < n:
        c, s = rnd.choice(CITY)
        nm = f'{rnd.choice(A)} {rnd.choice(KIND[ind])}'
        if nm not in names:
            names.add(nm)
            O.append(dict(name=nm, ind=ind, city=c, state=s, owner=SEG[ind], web=nm.lower().replace(' ', '') + '.example'))
O.append(dict(name='Himshikhar Lab Supplies', ind='Retail & Wholesale', city='Nairobi', state='Kenya', owner='Nafisa Qureshi', web='himshikhar.example'))
EXPORT = O[-1]
assert len(O) == 112
for i, o in enumerate(O):
    o['id'] = f'ACC{10001 + i}'
    if o is not EXPORT and o['ind'] in ('Education', 'Healthcare') and rnd.random() < .3:
        o['old_owner'] = GONE
DUP = rnd.sample([o for o in O if o is not EXPORT], 9)
swapw = {'College of Science': 'Science College', 'Degree College': 'Degree Coll.', 'Institute of Technology': 'Inst. of Technology', 'Senior Secondary School': 'Sr. Sec. School', 'Pharma Labs': 'Pharma Laboratories Pvt Ltd', 'Biotech': 'Biotech Pvt. Ltd.', 'Formulations': 'Formulation', 'Lifesciences': 'Life Sciences', 'Hospital': 'Hosp.', 'Diagnostics': 'Diagnostic Centre', 'Pathology Lab': 'Path Lab', 'Medical Centre': 'Medical Center', 'Scientific Stores': 'Scientific Store', 'Lab Traders': 'Lab Trader', 'Instruments Agency': 'Instrument Agency'}
for o in DUP:
    o['alias'] = next(o['name'].replace(a, b) for a, b in swapw.items() if o['name'].endswith(a))
X['orgs'], X['acc_rows'] = len(O), len(O) + len(DUP) + 5

# ---------------------------------------------------------------- contacts
F1 = 'Anita Bharti Deepa Geeta Isha Jaspreet Kamini Lata Meenu Neha Pinky Rashmi Seema Tanvi Urmila Veena Amit Balwant Chetan Dinesh Gagan Hemant Inderjit Jatin Kulwinder Lokesh Mukesh Naveen Parminder Rajat Sandeep Tejinder Umesh Vikas Yogesh'.split()
L1 = 'Aggarwal Bansal Chopra Dutta Gera Handa Jindal Kapoor Lal Mittal Nagpal Oberoi Pahwa Rana Sethi Taneja Uppal Vohra Wadhwa'.split()
C, cn = [], set()
for o in O:
    for _ in range(rnd.choice([1, 1, 1, 2, 2])):
        while True:
            n = f'{rnd.choice(F1)} {rnd.choice(L1)}'
            if n not in cn:
                cn.add(n)
                break
        C.append(dict(name=n, org=o, mob='5' + ''.join(str(rnd.randrange(10)) for _ in range(9)), title=rnd.choice(['Purchase', 'Principal', 'Head of Lab', 'Proprietor', 'Store In-charge'])))
        C[-1]['mail'] = n.lower().replace(' ', '.') + '@' + o['web']
by_org = defaultdict(list)
for c in C:
    by_org[c['org']['name']].append(c)
X['contacts'] = len(C)

# ---------------------------------------------------------------- deals: 198 lines
PROD = {'Trinocular microscope': 86000, 'Student microscope': 7400, 'Cooling centrifuge': 312000, 'Hot air oven': 38500, 'UV spectrophotometer': 268000, 'Autoclave 100 litre': 124000, 'Laminar air flow': 146000, 'Muffle furnace': 92000, 'BOD incubator': 78000, 'pH meter': 9800, 'Digital balance': 24500, 'Water bath': 13600}
STAGE = {'Enquiry': 10, 'Demo done': 30, 'Quotation': 50, 'Order promised': 80}
OLD = {'Enquiry': ['Qualification', 'Needs Analysis'], 'Demo done': ['Value Proposition', 'Id. Decision Makers'], 'Quotation': ['Proposal/Price Quote', 'Perception Analysis'], 'Order promised': ['Negotiation/Review']}
SRC = {'Exhibition': ['Trade Show', 'Expo'], 'Reference': ['Referral', 'Customer Referral', 'Employee Referral'], 'Website': ['Website', 'Web Download'], 'Cold Calling': ['Cold Call'], 'Existing Customer': ['Existing Customer', 'Repeat'], 'Government Portal': ['Tender', 'Govt portal']}
LOST = {'Pricing': ['Price', 'Too expensive'], 'Competition': ['Lost to competition', 'Competitor'], 'Budget Constraints': ['No budget', 'Budget'], 'Unresponsive Prospect': ['No response', 'Not reachable']}
D_ = []


def deal(kind, created, close, stage=None, org=None, **kw):
    o = org or rnd.choice(O[:-1])
    p = rnd.choice(list(PROD))
    q = rnd.choice([1, 1, 2, 3]) if PROD[p] > 50000 else rnd.choice([4, 6, 10, 12, 20])
    amt = PROD[p] * q
    amt = amt - amt * rnd.choice([0, 0, 5, 8, 10]) // 100
    d = dict(id=f'DL{50001 + len(D_)}', kind=kind, org=o, con=rnd.choice(by_org[o['name']]), prod=p, qty=q, amt=D(amt), created=created, close=close, stage=stage, src=rnd.choice(list(SRC)), owner=o.get('old_owner') or o['owner'], **kw)
    D_.append(d)
    return d


rday = lambda a, b: a + timedelta(days=rnd.randrange((b - a).days + 1))
won_n = {1: 5, 2: 7, 3: 14, 4: 4, 5: 6, 6: 5, 7: 9, 8: 8, 9: 8, 10: 9, 11: 9}
for mth, n in won_n.items():
    for _ in range(n):
        c = rday(date(2026, mth, 1), date(2026, mth, 28))
        deal('won', c - timedelta(days=rnd.randrange(12, 95)), c)
for _ in range(43):
    c = rday(date(2026, 1, 5), date(2026, 11, 25))
    deal('lost', c - timedelta(days=rnd.randrange(10, 120)), c, why=rnd.choice(list(LOST)))
for st, n in (('Enquiry', 14), ('Demo done', 13), ('Quotation', 16), ('Order promised', 8)):
    for _ in range(n):
        cr = rday(date(2026, 8, 20), date(2026, 11, 27))
        deal('open', cr, rday(date(2026, 12, 5), date(2027, 3, 25)), st)
usd = deal('open', date(2026, 10, 12), date(2027, 1, 29), 'Quotation', org=EXPORT)
usd.update(prod='Cooling centrifuge', qty=10, amt=D(36400) * RATE, usd=D(36400), src='Website')
for _ in range(13):  # nobody touched them since spring
    cr = rday(date(2025, 9, 1), date(2026, 3, 20))
    deal('zombie', cr, cr + timedelta(days=60), rnd.choice(['Enquiry', 'Quotation', 'Demo done']))
for _ in range(2):  # the order is here, nobody said so
    cr = rday(date(2026, 9, 1), date(2026, 10, 10))
    deal('really won', cr, date(2026, 11, 26), 'Order promised')
opens = [d for d in D_ if d['kind'] == 'open' and d is not usd]
for d in rnd.sample([d for d in opens if d['org'].get('alias')] + opens[:9], 4) if sum(1 for d in opens if d['org'].get('alias')) >= 1 else opens[:4]:
    D_.append({**d, 'id': f'DL{50001 + len(D_)}', 'kind': 'twice', 'twin': d, 'created': d['created'] + timedelta(days=2)})
assert len(D_) == 198 - 0, len(D_)
late = [d for d in opens if d['stage'] in ('Quotation', 'Order promised')][3:21:2][:9]
for d in late:  # the date in the old tool is over, the owner says the new one
    d['said'] = d['close']
    d['close'] = rday(date(2026, 9, 15), date(2026, 11, 20))
K = lambda *k: [d for d in D_ if d['kind'] in k]
shown = lambda d: d['usd'] if 'usd' in d else d['amt']
X['open_lines'], X['open_old'] = len(K('open', 'zombie', 'really won', 'twice')), sum(shown(d) for d in K('open', 'zombie', 'really won', 'twice'))
X['steps'] = [('The wall in the old tool', X['open_lines'], X['open_old']), ('Four deals that are there twice', -4, -sum(shown(d) for d in K('twice'))), ('Thirteen that nobody touched since spring', -13, -sum(shown(d) for d in K('zombie'))), ('Two that are won', -2, -sum(shown(d) for d in K('really won'))), ('One in dollars, shown as rupees', 0, usd['amt'] - usd['usd'])]
OPEN = K('open')
X['open_n'], X['open_sum'] = len(OPEN), sum(d['amt'] for d in OPEN)
assert X['open_sum'] == sum(s[2] for s in X['steps']) and X['open_n'] == sum(s[1] for s in X['steps'])
X['stage'] = {s: (sum(d['stage'] == s for d in OPEN), sum(d['amt'] for d in OPEN if d['stage'] == s)) for s in STAGE}
X['weighted'] = sum(d['amt'] * STAGE[d['stage']] / 100 for d in OPEN)
WON = K('won', 'really won')
X['won_n'], X['won_sum'], X['won_old_n'], X['won_old_sum'] = len(WON), sum(d['amt'] for d in WON), len(K('won')), sum(d['amt'] for d in K('won'))
X['won_month'] = {m_: (sum(d['close'].month == m_ for d in WON), sum(d['amt'] for d in WON if d['close'].month == m_)) for m_ in range(1, 12)}
LOSTD = K('lost', 'zombie')
for d in K('zombie'):
    d['why'] = 'Unresponsive Prospect'
X['lost_n'], X['lost_sum'] = len(LOSTD), sum(d['amt'] for d in LOSTD)
X['deals'] = len(OPEN) + len(WON) + len(LOSTD)
end = lambda d: d.get('said') or d['close']
X['forecast'] = {f'{y}-{m_:02d}': (sum(d['amt'] for d in OPEN if (end(d).year, end(d).month) == (y, m_)), sum(d['amt'] * STAGE[d['stage']] / 100 for d in OPEN if (end(d).year, end(d).month) == (y, m_))) for y, m_ in ((2026, 12), (2027, 1), (2027, 2), (2027, 3))}
X['late_n'] = len(late)
own = lambda d: d['org']['owner'] if d['owner'] == GONE else d['owner']
X['gone_open'] = sum(d['owner'] == GONE for d in OPEN)
X['gone_all'] = sum(d['owner'] == GONE for d in OPEN + WON + LOSTD)
X['by_owner'] = {u: (sum(own(d) == u for d in OPEN), sum(d['amt'] for d in OPEN if own(d) == u)) for u in SEG.values()}

# ---------------------------------------------------------------- leads
LSTAT = {'New': ['Not Contacted'], 'Contacted': ['Contacted', 'Attempted to Contact'], 'Nurture': ['Contact in Future']}
LE = []
for i in range(131):
    while True:
        n = f'{rnd.choice(F1)} {rnd.choice(L1)}'
        if n not in cn:
            cn.add(n)
            break
    ind = rnd.choice(list(SEG))
    LE.append(dict(name=n, org=f'{rnd.choice(A)} {rnd.choice(KIND[ind])}', ind=ind, mob='5' + ''.join(str(rnd.randrange(10)) for _ in range(9)), src=rnd.choice(list(SRC)), st=rnd.choice(['New'] * 5 + ['Contacted'] * 4 + ['Nurture'] * 2), owner=SEG[ind], created=rday(date(2026, 7, 1), date(2026, 11, 28))))
    LE[-1]['mail'] = n.lower().replace(' ', '.') + '@mail.example'
twice = rnd.sample(LE, 5)
known = rnd.sample([c for c in C if c['org'] is not EXPORT], 6)  # already a contact of a customer
X['lead_rows'] = 131 + 5 + 6 + 8  # doubles, contacts, junk
X['leads'] = 131
X['lead_status'] = Counter(l['st'] for l in LE)
X['lead_owner'] = Counter(l['owner'] for l in LE)

# ---------------------------------------------------------------- week 1, 7 to 11 December
pickd = lambda st, u: next(d for d in OPEN if d['stage'] == st and own(d) == u and d is not usd and 'said' not in d)
WIN, LOSE, MOVE = pickd('Order promised', 'Sunita Malhotra'), pickd('Quotation', 'Rakesh Dhiman'), pickd('Enquiry', 'Tarun Bisht')
CONV = next(l for l in LE if l['st'] == 'Contacted' and l['owner'] == 'Rakesh Dhiman')
QUOTE = [('Cooling centrifuge', 1, 5), ('pH meter', 2, 0)]
quote = sum(D(PROD[p]) * q * (100 - z) / 100 for p, q, z in QUOTE)
AFTER = [dict(d) for d in OPEN if d not in (WIN, LOSE)]
for d in AFTER:
    if d['id'] == usd['id']:
        d.update(stage='Order promised', usd=D(33000), amt=D(33000) * RATE)
    if d['id'] == MOVE['id']:
        d.update(stage='Quotation', amt=quote)
AFTER.append(dict(id='new', stage='Enquiry', amt=D(2 * PROD['Trinocular microscope']), org=dict(owner='Rakesh Dhiman'), owner='Rakesh Dhiman', close=date(2027, 1, 15), created=date(2026, 12, 7)))
X['w_n'], X['w_sum'] = len(AFTER), sum(d['amt'] for d in AFTER)
X['w_weighted'] = sum(d['amt'] * STAGE[d['stage']] / 100 for d in AFTER)
X['w_stage'] = {t: (sum(d['stage'] == t for d in AFTER), sum(d['amt'] for d in AFTER if d['stage'] == t)) for t in STAGE}
X['w_dec'] = sum(d['amt'] * STAGE[d['stage']] / 100 for d in AFTER if end(d).year == 2026)
old_chance = {usd['id']: STAGE['Quotation'], MOVE['id']: STAGE['Enquiry']}  # the site keeps the chance when the stage moves
X['w_lazy'] = sum(d['amt'] * old_chance.get(d['id'], STAGE[d['stage']]) / 100 for d in AFTER)
X['w_won_n'], X['w_won_sum'], X['w_lost_n'], X['w_lost_sum'] = X['won_n'] + 1, X['won_sum'] + WIN['amt'], X['lost_n'] + 1, X['lost_sum'] + LOSE['amt']
X['w_owner'] = {u: (sum(own(d) == u for d in AFTER), sum(d['amt'] for d in AFTER if own(d) == u)) for u in SEG.values()}
X['old_price'], X['old_offer'] = 8 * 1900 * 12, 8 * 1900 * 12 * 6 // 10
X['days'] = round(sum((d['close'] - d['created']).days for d in WON) / len(WON))  # from the first enquiry to the order
X['blue'] = {m_: sum(d['amt'] for d in WON + LOSTD if (d['close'].year, d['close'].month) == (2026, m_)) for m_ in range(1, 12)}  # the forecast line of CRM 16.1: won and lost
MON = [d for d in OPEN if d['stage'] in ('Quotation', 'Order promised')]
X['mon_n'], X['mon_sum'] = len(MON), sum(d['amt'] for d in MON)

# ================================================================ client files
us = lambda d: d.strftime('%m/%d/%Y')
ph = lambda p, i: [f'+91-{p}', p, f'0{p}', f'+91 {p[:5]} {p[5:]}'][i % 4]
acc = [['Account ID', 'Account Name', 'Phone', 'Website', 'Industry', 'Billing City', 'Billing State', 'Account Owner', 'Created Time']]
for i, o in enumerate(O):
    acc.append([o['id'], o['name'], ph('5' + ''.join(str(rnd.randrange(10)) for _ in range(9)), i), o['web'], OLD_IND[o['ind']][i % 3], o['city'], o['state'], o.get('old_owner') or o['owner'], us(rday(date(2023, 2, 1), date(2025, 12, 20)))])
for i, o in enumerate(DUP):
    acc.append([f'ACC{10200 + i}', o['alias'], '', o['web'] if i % 2 else '', OLD_IND[o['ind']][0], o['city'], o['state'], o['owner'], us(rday(date(2026, 1, 5), date(2026, 10, 20)))])
for i, t in enumerate(('Test account', 'abc', 'Sample Company', 'TEST 2', 'Demo Pvt Ltd')):
    acc.append([f'ACC{10220 + i}', t, '', '', '', '', '', 'Harleen Sodhi', us(date(2023, 1, 16 + i))])
con_ = [['Contact ID', 'First Name', 'Last Name', 'Account Name', 'Title', 'Email', 'Mobile', 'Contact Owner']]
for i, c in enumerate(C):
    a, b = c['name'].split()
    o = c['org']
    con_.append([f'CON{20001 + i}', a, b, o['alias'] if o.get('alias') and i % 2 else o['name'], c['title'], c['mail'], ph(c['mob'], i), o.get('old_owner') or o['owner']])
cdup = rnd.sample(C, 7)
for i, c in enumerate(cdup):
    a, b = c['name'].split()
    con_.append([f'CON{20300 + i}', a.upper() if i % 2 else a, b, c['org']['name'], '', c['mail'], ph(c['mob'], i + 1), c['org']['owner']])
X['con_rows'] = len(con_) - 1
dl = [['Deal ID', 'Deal Name', 'Account Name', 'Contact Name', 'Stage', 'Amount', 'Closing Date', 'Created Time', 'Last Activity', 'Deal Owner', 'Lead Source', 'Reason for Loss', 'Product', 'Quantity', 'Description']]
for i, d in enumerate(sorted(D_, key=lambda d: d['created'])):
    o = d['org']
    nm = o['alias'] if o.get('alias') and (d['kind'] == 'twice' or i % 2) else o['name']
    st = 'Closed Won' if d['kind'] == 'won' else rnd.choice(['Closed Lost', 'Closed Lost to Competition' if d['why'] == 'Competition' else 'Closed Lost']) if d['kind'] == 'lost' else rnd.choice(OLD[d['stage']])
    act = d['close'] if d['kind'] in ('won', 'lost') else d['created'] + timedelta(days=9) if d['kind'] == 'zombie' else date(2026, 11, 26) if d['kind'] == 'really won' else rday(max(d['created'], date(2026, 11, 1)), TODAY - timedelta(days=1))
    dl.append([d['id'], f"{d['prod']} x {d['qty']}", nm, d['con']['name'], st, shown(d), us(d['close']), us(d['created']), us(act), d['owner'], rnd.choice(SRC[d['src']]), rnd.choice(LOST[d['why']]) if d['kind'] == 'lost' else '', d['prod'], d['qty'],
               'price in USD, CIF Mombasa' if d is usd else 'PO received 26 Nov, sent to accounts' if d['kind'] == 'really won' else ''])
ld = [['Lead ID', 'First Name', 'Last Name', 'Company', 'Industry', 'Email', 'Mobile', 'Lead Status', 'Lead Source', 'Lead Owner', 'Created Time']]


def lead_line(l, i, **k):
    a, b = l['name'].split()
    return [f'LD{30001 + len(ld)}', a, b, l['org'], OLD_IND[l['ind']][i % 3], k.get('mail', l['mail']), ph(l['mob'], i), rnd.choice(LSTAT[l['st']]), rnd.choice(SRC[l['src']]), k.get('owner', l['owner']), us(l['created'])]


for i, l in enumerate(LE):
    ld.append(lead_line(l, i))
for i, l in enumerate(twice):
    ld.append(lead_line({**l, 'created': l['created'] + timedelta(days=3)}, i + 1, mail='' if i % 2 else l['mail']))
for i, c in enumerate(known):
    ld.append(lead_line(dict(name=c['name'], org=c['org']['name'], ind=c['org']['ind'], mob=c['mob'], mail=c['mail'], src='Exhibition', st='New', owner=c['org']['owner'], created=date(2026, 11, 14)), i))
for i, t in enumerate(('test test', 'asdf qwerty', 'SEO Expert', 'Loan Offer', 'Digital Marketing', 'aaa bbb', 'Website Design', 'Crypto Trade')):
    a, b = t.split()
    ld.append([f'LD{30001 + len(ld)}', a, b, '', '', f'{a.lower()}@spam.example', '', 'Junk Lead' if i % 2 else 'Not Contacted', 'Web Download', 'Harleen Sodhi', us(date(2026, 9, 3 + i))])
assert len(ld) - 1 == X['lead_rows']
SAY = ['Wants a demo at the lab. Ask for three phase power.', 'Asked for a price with installation.', 'Principal signs in January.', 'Committee meets on the 10th.', 'Compares with another make. Ours has two years of warranty.', 'Send the calibration certificate first.', 'Call after 4 pm.', 'Old customer, pays late but pays.']
nt = [['Note ID', 'Parent ID', 'Parent Name', 'Note Content', 'Created By', 'Created Time']]
for i, d in enumerate(OPEN):
    for _ in range(rnd.choice([1, 1, 2])):
        nt.append([f'NT{60001 + len(nt)}', d['id'], d['org']['name'], rnd.choice(SAY), d['owner'], us(rday(d['created'], TODAY))])
X['notes'] = len(nt) - 1
for n_, r in (('accounts', acc), ('contacts', con_), ('deals', dl), ('leads', ld), ('notes', nt)):
    write_csv(os.path.join(OUT, f'imp-41-{n_}.csv'), plain(r))
hs = [['#Closing dates that are over. New dates from the owners (Harleen, 3 December)'], [], ['#Deal ID', 'Account', 'Owner', 'Date in the old tool', 'New date']] + [[d['id'], d['org']['name'], own(d), d['close'], d['said']] for d in late]
hs += [[], ['#Who takes over from Deepak Walia'], ['Colleges and schools', '', 'Rakesh Dhiman'], ['Hospitals and labs', '', 'Tarun Bisht']]
pr = [['#Price list, October 2026, without GST'], [], ['#Code', 'Product', 'Price']] + [[f'SM-{i + 1:02d}', p, v] for i, (p, v) in enumerate(PROD.items())]
sheet(os.path.join(OUT, 'Answers from Harleen.xlsx'), {'Dates and owners': hs, 'Price list': pr})
write_csv(os.path.join(OUT, 'imp-41-dates-and-owners.csv'), [[(f'{v:%d-%b-%Y}' if isinstance(v, date) else v) for v in r] for r in plain(hs)])
write_csv(os.path.join(OUT, 'imp-41-price-list.csv'), plain(pr))

if __name__ == '__main__':
    print('WEEK', X['w_n'], inr(X['w_sum']), inr(X['w_weighted']), {k: (a, inr(b)) for k, (a, b) in X['w_stage'].items()}, 'December', inr(X['w_dec']), 'WIN', WIN['id'], WIN['org']['name'], WIN['prod'], WIN['qty'], inr(WIN['amt']), end(WIN), 'LOSE', LOSE['id'], LOSE['org']['name'], LOSE['prod'], inr(LOSE['amt']), 'MOVE', MOVE['id'], MOVE['org']['name'], inr(MOVE['amt']), '->', inr(quote), 'CONV', CONV['name'], CONV['org'])
    n = {k: X[k] for k in ('orgs', 'acc_rows', 'contacts', 'con_rows', 'open_lines', 'open_old', 'open_n', 'open_sum', 'weighted', 'won_n', 'won_sum', 'won_old_sum', 'lost_n', 'lost_sum', 'deals', 'lead_rows', 'leads', 'notes', 'w_n', 'w_sum', 'w_weighted', 'w_lazy', 'w_won_n', 'w_won_sum', 'w_lost_n', 'w_lost_sum', 'old_price', 'old_offer', 'days', 'mon_n', 'mon_sum')}
    n['blue October'], n['won October'], n['quote'] = X['blue'][10], X['won_month'][10][1], quote
    n.update({f'step {t}': abs(v) for t, _, v in X['steps']})
    n.update({f'{a} {k} {i}': v for a in ('stage', 'w_stage', 'by_owner', 'w_owner', 'won_month') for k, t in X[a].items() for i, v in enumerate(t)})
    n.update({f'forecast {k} {i}': v for k, t in X['forecast'].items() for i, v in enumerate(t)})
    check_notes(('imp-41-sukshmadarsh-coach-notes.md', n), ('imp-41-sukshmadarsh-client-pack.md', {}))
    for k in ('orgs', 'acc_rows', 'contacts', 'con_rows', 'open_lines', 'open_old', 'open_n', 'open_sum', 'weighted', 'won_n', 'won_sum', 'won_old_n', 'won_old_sum', 'lost_n', 'lost_sum', 'deals', 'late_n', 'gone_open', 'gone_all', 'lead_rows', 'leads', 'notes'):
        print(k, inr(X[k]) if isinstance(X[k], Decimal) else X[k])
    print('LAZY', inr(X['w_lazy']), 'WON', X['w_won_n'], inr(X['w_won_sum']), 'LOST', X['w_lost_n'], inr(X['w_lost_sum']), 'DAYS', X['days'], 'BLUE', {k: inr(v) for k, v in X['blue'].items()}, 'MONDAY', X['mon_n'], inr(X['mon_sum']), 'OWNER', {k: (a, inr(b)) for k, (a, b) in X['w_owner'].items()}, 'PRICE', inr(X['old_price']), inr(X['old_offer']))
    print('TWICE LEADS', [l['name'] for l in twice], 'KNOWN', [c['name'] for c in known], 'CON DOUBLE', [c['name'] for c in cdup], 'LATE', [(d['id'], d['org']['name'], str(d['close']), str(d['said'])) for d in late], 'WEB', [(o['name'], bool(i % 2)) for i, o in enumerate(DUP)])
    for s in X['steps']:
        print('STEP', s[0], s[1], inr(s[2]))
    print('STAGE', {k: (a, inr(b)) for k, (a, b) in X['stage'].items()}, 'FORECAST', {k: (inr(a), inr(b)) for k, (a, b) in X['forecast'].items()})
    print('WON', {k: (a, inr(b)) for k, (a, b) in X['won_month'].items()}, 'OWNER', {k: (a, inr(b)) for k, (a, b) in X['by_owner'].items()})
    print('LEADS', dict(X['lead_status']), dict(X['lead_owner']), 'DUP', [(o['name'], o['alias']) for o in DUP], 'TWICE', [(d['id'], d['twin']['id'], d['org']['name']) for d in K('twice')], 'USD', usd['id'], usd['org']['name'], 'RW', [(d['id'], d['org']['name'], inr(d['amt'])) for d in K('really won')])
