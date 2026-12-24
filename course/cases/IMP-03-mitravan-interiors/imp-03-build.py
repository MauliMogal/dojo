"""Build the client files and the expected numbers for IMP-03 Mitravan Interiors (Frappe CRM only).

All people, companies and figures are fictional practice data.
Mobile numbers start with 5. No real Indian mobile number does.
The lead export copies the usual look of a Meta (Instagram and Facebook) lead file. The exact columns are a guess.
Run: python3 imp-03-build.py            (writes files/ and prints the expected numbers)
"""
import os
import random
import sys
from collections import Counter
from datetime import datetime, timedelta

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'scripts'))
from caselib import *  # noqa: E402,F403
import openpyxl  # noqa: E402
from openpyxl.styles import Font, PatternFill  # noqa: E402

OUT = outdir()
rnd = random.Random(303)
LAKH = 100000
X = {}

# ---------------------------------------------------------------- 1. the real people behind the export
LOW, MID, BIG = 'Below 10 lakh', '10 to 25 lakh', '25 lakh and above'
RAW_BUDGET = {LOW: ['below_10_lakh'], MID: ['10_-_25_lakh', '10-25 lakhs'], BIG: ['25_lakh_and_above', '25 lakh +']}
P = [  # name, area, home, budget, platform
    ('Aaliya Merchant', 'Powai', '2 BHK', MID, 'ig'), ('Nikhil Raut', 'Borivali', '1 BHK', LOW, 'ig'),
    ('Shreya Pillai', 'Mulund', '2 BHK', MID, 'ig'), ('Farida Kagalwala', 'Byculla', '3 BHK', BIG, 'fb'),
    ('Omkar Jadhav', 'Thane', '2 BHK', LOW, 'ig'), ('Rohit Bhandari', 'Goregaon', '3 BHK', MID, 'ig'),
    ('Sneha Bhandari', 'Goregaon', '3 BHK', MID, 'fb'), ('Kunal Chheda', 'Ghatkopar', '3 BHK', BIG, 'ig'),
    ('Mitali Barua', 'Andheri', '1 BHK', LOW, 'ig'), ('Jerry Fernandes', 'Malad', '2 BHK', MID, 'fb'),
    ('Ayesha Tamboli', 'Kurla', '1 BHK', LOW, 'ig'), ('Pranav Oak', 'Vile Parle', '2 BHK', MID, 'ig'),
    ('Rutuja Mhatre', 'Navi Mumbai', '2 BHK', MID, 'ig'), ('Harsh Vora', 'Kandivali', '4 BHK', BIG, 'ig'),
    ('Leena Dsouza', 'Bandra', '2 BHK', BIG, 'ig'), ('Imtiaz Shaikh', 'Mira Road', '1 BHK', LOW, 'fb'),
    ('Tejas Gawde', 'Dombivli', '1 BHK', LOW, 'ig'), ('Anjali Kulkarni', 'Dadar', '2 BHK', MID, 'ig'),
    ('Siddharth Rao', 'Powai', '3 BHK', BIG, 'ig'), ('Pooja Thakkar', 'Mulund', '2 BHK', MID, 'fb'),
    ('Vivek Menon', 'Chembur', '3 BHK', MID, 'ig'), ('Zainab Lokhandwala', 'Andheri', '3 BHK', BIG, 'ig'),
    ('Sagar Bhoir', 'Kalyan', '2 BHK', LOW, 'fb'), ('Ira Sengupta', 'Worli', '3 BHK', BIG, 'ig'),
    ('Mahesh Shinde', 'Thane', '2 BHK', LOW, 'ig'), ('Nandini Hegde', 'Matunga', '2 BHK', MID, 'ig'),
    ('Danish Quadri', 'Jogeshwari', '1 BHK', LOW, 'ig'), ('Komal Ahuja', 'Khar', '3 BHK', BIG, 'fb'),
    ('Abhijit Desai', 'Vashi', '2 BHK', MID, 'ig'), ('Riddhi Sanghvi', 'Kandivali', '2 BHK', MID, 'ig'),
    ('Gaurav Tiwari', 'Andheri', '1 BHK', LOW, 'ig'), ('Meenal Karandikar', 'Thane', '3 BHK', MID, 'fb'),
    ('Suhail Ansari', 'Bhiwandi', '2 BHK', LOW, 'ig'), ('Trisha Bose', 'Goregaon', '2 BHK', MID, 'ig'),
    ('Yash Gokhale', 'Vile Parle', '1 BHK', LOW, 'ig'), ('Deepa Krishnan', 'Chembur', '2 BHK', MID, 'ig'),
    ('Parth Soni', 'Borivali', '3 BHK', BIG, 'fb'), ('Snehal Patankar', 'Panvel', '2 BHK', LOW, 'ig'),
    ('Rehan Mistry', 'Santacruz', '2 BHK', MID, 'ig'), ('Vaishnavi Naik', 'Airoli', '1 BHK', LOW, 'fb'),
]
UNIQUE = len(P)
phones = {}
for n, *_ in P:
    while True:
        ph = '5' + ''.join(str(rnd.randrange(10)) for _ in range(9))
        if ph not in phones.values():
            phones[n] = ph
            break
email = lambda n: n.lower().replace(' ', '.') + '@example.com'
HEAD = ['id', 'created_time', 'ad_name', 'campaign_name', 'form_name', 'is_organic', 'platform', 'home_type', 'what_is_your_budget?',
        'when_do_you_want_to_start?', 'full_name', 'phone_number', 'email', 'area']
start = datetime(2026, 11, 2, 9, 12)
START = ['immediately', 'within_1_month', '1-3_months', 'just_exploring']


def row(i, n, area, home, bud, plat, when, ph=None, em=None, name=None):
    return [f'l:{1180000000000 + i * 7919}', when.strftime('%Y-%m-%dT%H:%M:%S+05:30'), rnd.choice(['Before-After Reel', 'Kitchen Carousel', 'Free 3D View']),
            'Festive Homes Nov 2026', 'Get a free site visit', 'false', plat, home, rnd.choice(RAW_BUDGET[bud]), rnd.choice(START),
            name or n, ph or 'p:+91' + phones[n], em or email(n), area]


rows, when = [], start
for i, (n, area, home, bud, plat) in enumerate(P):
    when += timedelta(hours=rnd.randrange(9, 21), minutes=rnd.randrange(60))
    rows.append(row(i, n, area, home, bud, plat, when))
assert when.date() < date(2026, 11, 30), when
by = {n: (n, a, h, b, p) for n, a, h, b, p in P}
# planted: the same person filled the form twice (same phone, name or email typed differently)
DUPES = [('Shreya Pillai', 'shreya p', None), ('Harsh Vora', 'HARSH VORA', None), ('Ira Sengupta', 'Ira Sengupta', 'ira.sengupta@exmaple.com'),
         ('Gaurav Tiwari', 'Gaurav T \U0001F3E0', None)]
extra = []
for k, (n, shown, em) in enumerate(DUPES):
    extra.append(row(100 + k, *by[n], start + timedelta(days=9 + 4 * k, hours=11), name=shown, em=em,
                     ph=['p:+91' + phones[n], phones[n], 'p:0' + phones[n], 'p:+91 ' + phones[n][:5] + ' ' + phones[n][5:]][k]))
TESTS = [[f'l:{1180000999999}', '2026-11-02T09:05:11+05:30', 'Free 3D View', 'Festive Homes Nov 2026', 'Get a free site visit', 'false', 'ig',
          '<test lead: dummy data for home_type>', '<test lead: dummy data for budget>', '<test lead: dummy data>', '<test lead: dummy data for full_name>',
          'p:<test lead: dummy data for phone_number>', 'test@meta.com', '<test lead: dummy data for area>']]
JUNK = [row(200, 'Nikhil Raut', 'Dubai', '1 BHK', LOW, 'fb', start + timedelta(days=15), ph='p:+910000000000', em='asdf@asdf', name='asdf')]
allrows = sorted(rows + extra + TESTS + JUNK, key=lambda r: r[1])
write_csv(os.path.join(OUT, 'Mitravan leads - Meta export Nov 2026.csv'), [HEAD] + allrows)
X['export_rows'] = len(allrows)
X['export_test'], X['export_junk'], X['export_duplicates'] = len(TESTS), len(JUNK), len(DUPES)
X['leads_unique'] = UNIQUE
assert X['export_rows'] - 1 - 1 - len(DUPES) == UNIQUE
X['leads_by_source'] = Counter({'Instagram': 0})
X['leads_by_source'].update({'ig': 'Instagram', 'fb': 'Facebook'}[p[4]] for p in P)
X['leads_by_budget'] = Counter(p[3] for p in P)

# ---------------------------------------------------------------- 2. Farhan's sheet
SITE, DESIGN, QUOTE, NEG, WON, LOST = 'Site Visit', 'Design Proposal', 'Quotation', 'Negotiation', 'Won', 'Lost'
PROB = {SITE: 20, DESIGN: 40, QUOTE: 60, NEG: 80}
DEALS = {  # clean answer: name -> [value in lakh, stage, source]
    'Mehernaz Irani': [32, QUOTE, 'Reference'], 'Suresh Nambiar': [18.5, NEG, 'Reference'], 'Dr. Anand Phadke': [9.5, SITE, 'Website'],
    'Lobo family': [41, NEG, 'Reference'], 'Zoya Contractor': [22, SITE, 'Instagram'], 'Vikram Sethi': [27, LOST, 'Website'],
    'Rukmini Iyer': [14, QUOTE, 'Reference'], 'Hiten Gala': [35, WON, 'Reference'], 'Aaliya Merchant': [16, SITE, 'Instagram'],
    'Kapadia Associates': [58, DESIGN, 'Reference'], 'Prajakta Sawant': [11, QUOTE, 'Website'], "Joseph D'Mello": [7.5, SITE, 'Reference'],
}
SHEET = [  # as typed: Client, Area, Job, Value, Stage, Last spoke, Next step
    ('Mehernaz Irani', 'Dadar Parsi Colony', '3 BHK', '32 L', 'Quote sent', '24 Nov', 'Follow up on quote'),
    ('Suresh & Kavita Nambiar', 'Chembur', '2 BHK', 1850000, 'Haggling', '27 Nov', 'Wants 5% off'),
    ('Dr. Anand Phadke', 'Vile Parle', 'Clinic', '9.5 lakh', 'Site done', '21 Nov', 'Send mood board'),
    ('Lobo family', 'Bandra', '3 BHK sea view', '41 L', 'Almost!!', '28 Nov', 'Token promised'),
    ('Zoya Contractor', 'Andheri W', '3 BHK', '22 lakh', 'HOT', '26 Nov', ''),
    ('Vikram Sethi (cafe)', 'Lower Parel', 'Cafe', '27,00,000', 'Ghosted', '9 Oct', 'call again??'),
    ('Rukmini Iyer', 'Matunga', '2 BHK', '14 L', 'Quote sent', '20 Nov', ''),
    ('Hiten Gala', 'Ghatkopar', '4 BHK', '35 L', 'Token', '28 Nov', 'Start work 15 Dec'),
    ('Aaliya M', 'Powai', '2 BHK', '16 L', 'Site done', '25 Nov', 'came from insta'),
    ('Kapadia Associates', 'BKC', 'Office 2,200 sq ft', '58 L', 'Warm', '23 Nov', 'Concept meeting done'),
    ('Prajakta Sawant', 'Thane', '2 BHK', '11 lakh', 'Quote sent', '19 Nov', ''),
    ('S. Nambiar', 'Chembur', '2 BHK', '18.5 L', 'Quote sent', '12 Nov', ''),
    ("Joseph D'Mello", 'Mahim', '1 BHK', '7.5L', 'Site done', '27 Nov', 'wife to decide'),
]
SHEET_LAKH = [32, 18.5, 9.5, 41, 22, 27, 14, 35, 16, 58, 11, 18.5, 7.5]
X['sheet_total_client'] = D(sum(SHEET_LAKH) * LAKH)
wb = openpyxl.Workbook()
ws = wb.active
ws.title = 'Running'
sheet_rows = [["FARHAN'S RUNNING CLIENTS - Nov 2026"], [], ['Client', 'Area', 'Job', 'Value', 'Stage', 'Last spoke', 'Next']] + [list(r) for r in SHEET] \
    + [[], ['TOTAL PIPELINE', '', '', f'Rs {sum(SHEET_LAKH) / 100:.2f} Cr']]
for r in sheet_rows:
    ws.append(r if r else [None])
ws['A1'].font = Font(bold=True, size=13)
for c in ws[3]:
    c.font = Font(bold=True)
    c.fill = PatternFill('solid', fgColor='E2EFDA')
autosize(ws, 3)
wb.save(os.path.join(OUT, 'Running clients - Farhan.xlsx'))
write_csv(os.path.join(OUT, 'imp-03-running-clients.csv'), sheet_rows)


def deals_by_stage(d):
    out = {}
    for v, s, _ in d.values():
        n, t = out.get(s, (0, 0))
        out[s] = (n + 1, t + D(v) * LAKH)
    return out


def snap(leads, deals):
    st = deals_by_stage(deals)
    op = {s: st[s] for s in PROB if s in st}
    return {'leads_total': len(leads), 'leads_by_status': Counter(leads.values()), 'deals_total': len(deals), 'deals_by_stage': st,
            'open_deals': sum(n for n, _ in op.values()), 'open_pipeline': sum(t for _, t in op.values()),
            'weighted': sum(t * PROB[s] / 100 for s, (_, t) in op.items())}


leads = {n: 'New' for n, *_ in P}
leads['Aaliya Merchant'] = 'Converted'  # her deal comes from her lead
X['golive'] = snap(leads, DEALS)
g = X['golive']
X['reconcile'] = {'duplicate Nambiar': D(18.5) * LAKH, 'lost Sethi': D(27) * LAKH, 'won Gala': D(35) * LAKH}
assert X['sheet_total_client'] - sum(X['reconcile'].values()) == g['open_pipeline']
owner = {n: ('Farhan' if b == BIG else 'Tanvi') for n, _, _, b, _ in P}
X['leads_by_owner'] = Counter(owner.values())

# ---------------------------------------------------------------- 3. week 1, Mon 7 to Sat 12 Dec 2026
MON, TUE, WED, THU, FRI, SAT = [day(x) for x in ('Mon 7 Dec 2026', 'Tue 8 Dec 2026', 'Wed 9 Dec 2026', 'Thu 10 Dec 2026', 'Fri 11 Dec 2026', 'Sat 12 Dec 2026')]
leads['Gool Daruwala'], owner['Gool Daruwala'] = 'New', 'Farhan'                       # Mon: phone referral, 45 lakh
for n in ('Nikhil Raut', 'Mitali Barua'):
    leads[n] = 'Contacted'                                                              # Mon: no answer, message left
leads['Tejas Gawde'] = 'Junk'                                                         # Mon: wants a job
for n, v in (('Pranav Oak', 14), ('Yash Gokhale', 9), ('Vivek Menon', 21)):              # Mon: site visits fixed
    leads[n] = 'Converted'
    DEALS[n] = [v, SITE, 'Instagram']
DEALS['Lobo family'][1] = WON                                                           # Tue
DEALS['Dr. Anand Phadke'][1] = DESIGN                                                   # Tue
leads['Rohit Bhandari'] = 'Converted'                                                   # Wed: one home, two forms
DEALS['Rohit Bhandari'] = [24, SITE, 'Instagram']
leads['Sneha Bhandari'] = 'Unqualified'                                                 # Wed: second form of the same home
leads['Feroz Batliwala'], owner['Feroz Batliwala'] = 'New', 'Ishita'                     # Thu: big lead while Farhan is away
DEALS['Rukmini Iyer'][1] = LOST                                                         # Fri: lost on price
DEALS['Prajakta Sawant'][:2] = [10, NEG]                                                # Fri: value changed
X['week1'] = snap(leads, DEALS)
X['won_this_week'] = D(41) * LAKH
X['lost_this_week'] = D(14) * LAKH
X['untouched'] = sum(1 for s in leads.values() if s == 'New')
X['farhan_new'] = sum(1 for n, s in leads.items() if s == 'New' and owner[n] == 'Farhan')

# ---------------------------------------------------------------- 4. hypercare: exhibition list
EXH_NEW = ['Chitra Vaidya', 'Neville Bharucha', 'Asmita Lad', 'Rajan Kotian', 'Tahir Merchant', 'Ujwala Pednekar', 'Dhruv Ruparel', 'Swara Joshi', 'Percy Wadia']
for n in EXH_NEW:
    phones[n] = '5' + ''.join(str(rnd.randrange(10)) for _ in range(9))
EXH = [[n, phones[n], a, 'Home Expo, 12-13 Dec'] for n, a in zip(EXH_NEW, ['Dadar', 'Colaba', 'Bhandup', 'Mulund', 'Mazgaon', 'Prabhadevi', 'Juhu', 'Thane', 'Dadar'])]
EXH.insert(3, ['Trisha B.', '+91-' + phones['Trisha Bose'], 'Goregaon', 'Home Expo, 12-13 Dec'])
EXH.insert(7, ['Mr Komal Ahuja', '0' + phones['Komal Ahuja'], 'Khar', 'Home Expo, 12-13 Dec'])
EXH.append(['chitra vaidya', phones['Chitra Vaidya'][:5] + ' ' + phones['Chitra Vaidya'][5:], 'Dadar W', 'wants modular kitchen'])
X['expo_rows'], X['expo_new'] = len(EXH), len(EXH_NEW)
write_csv(os.path.join(OUT, 'imp-03-expo-leads.csv'), [['Name', 'Phone', 'Area', 'Note']] + EXH)
for n in EXH_NEW:
    leads[n] = 'New'
X['end'] = snap(leads, DEALS)
ig = [n for n, _, _, _, p in P if p == 'ig']
X['instagram_leads'] = len(ig)
X['instagram_converted'] = sum(1 for n in ig if leads[n] == 'Converted')
X['instagram_conversion_pct'] = f"{100 * X['instagram_converted'] / len(ig):.0f}%"

if __name__ == '__main__':
    show(X)
    n = {'rows': str(X['export_rows']), 'unique': str(UNIQUE), 'sheet': X['sheet_total_client'], 'expo': str(X['expo_new']),
         'ig': str(X['instagram_leads']), 'ig%': X['instagram_conversion_pct']}
    for k in ('golive', 'week1', 'end'):
        n.update({f'{k} pipeline': X[k]['open_pipeline'], f'{k} weighted': X[k]['weighted'], f'{k} leads': str(X[k]['leads_total'])})
        n.update({f'{k} {s}': t for s, (_, t) in X[k]['deals_by_stage'].items()})
    check_notes(('imp-03-mitravan-coach-notes.md', n), ('imp-03-mitravan-client-pack.md', {}))
