"""Build the client files and the expected numbers for IMP-20 Vayuveg Transport Co.

Trip sheets, eight trucks as assets, driver advances, diesel on credit, hired trucks, freight under reverse charge.
All companies, people, trucks and figures are fictional practice data.
Run: python3 imp-20-build.py            (writes files/ and prints the expected numbers)
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'scripts'))
from caselib import *  # noqa: E402,F403

OUT = outdir()
X = {}
GJ, MH, DL, KA = 'Gujarat', 'Maharashtra', 'Delhi', 'Karnataka'
TAP, SAC, RIN, KAM, OLD = 'Tapimatika Textiles Pvt Ltd', 'Sachinika Yarns LLP', 'Ringrodika Fabrics', 'Kamrejika Chemicals Ltd', 'Bhestanika Packers'
WAL = 'Return load, cash party'
PUMP, DEAL, FIN = 'Palsanika Fuel Station', 'Hajirawala Motors Pvt Ltd', 'Vahanika Finance'
O1, O2 = 'Jignesh Trucks, owner', 'Balwant Carriers, owner'
DR = ['Harish Rabari', 'Mansukh Vasava', 'Rafiq Shaikh', 'Dinesh Yadav', 'Bharat Gamit', 'Suresh Pal']
HAR, MAN, RAF, DIN, BHA, SUR = DR
P = {TAP: party('C', GJ, 'Surat', '395002', 'AAGCT4417B', group='Contract'), SAC: party('C', GJ, 'Surat', '394230', 'ABKFS7702D', group='Contract'), RIN: party('C', MH, 'Bhiwandi', '421302', 'AHYPR5518L', group='Contract'), KAM: party('C', GJ, 'Kamrej', '394185', 'AAECK3390M', group='Contract'), OLD: party('C', GJ, 'Surat', '395023', 'ACCFB2206H', group='Contract'),
     WAL: party('C', KA, 'Bengaluru', '560022', typ='Individual', group='Cash'), PUMP: party('S', GJ, 'Palsana', '394315', 'AAWFP6614R'), DEAL: party('S', GJ, 'Surat', '394270', 'AABCH9051K'), O1: party('S', GJ, 'Navsari', '396445'), O2: party('S', GJ, 'Bharuch', '392001'), **{d: dict(kind='E', state=GJ) for d in DR}}
I = {'Freight': item('Freight', '996511', 5, 'Nos', False, income='Freight Income'), 'Freight, unregistered party': item('Freight, unregistered party', '996511', 0, 'Nos', False, income='Freight Income', kw={'is_nil_exempt': 1}), 'Diesel': item('Diesel', '27101930', 0, 'Litre', False, expense='Diesel', kw={'is_non_gst': 1}),
     'Truck Hire': item('Truck Hire', '996511', 0, 'Nos', False, expense='Truck Hire Charges', kw={'is_nil_exempt': 1})}
BANK, FAST = 'Udhnika Bank CC', 'FASTag Wallet'
ADV = 'Driver Advances'
ACC = {BANK: ('Bank Accounts', 'Bank'), FAST: ('Bank Accounts', 'Bank'), 'Trucks': ('Fixed Assets', 'Fixed Asset'), 'Trucks Depreciation': ('Fixed Assets', 'Accumulated Depreciation'), ADV: ('Loans and Advances (Assets)', 'Receivable'), 'TDS Receivable': ('Loans and Advances (Assets)', ''), 'Truck Loans': ('Loans (Liabilities)', ''),
       'Capital: Ghanshyam Desai': ('Equity', 'Equity'), 'Freight Income': ('Direct Income', ''), 'Diesel': ('Direct Expenses', ''), 'Toll': ('Direct Expenses', ''), 'Driver Allowance': ('Direct Expenses', ''), 'Loading and Unloading': ('Direct Expenses', ''), 'Truck Repairs': ('Direct Expenses', ''),
       'Truck Hire Charges': ('Direct Expenses', ''), 'Truck Insurance and Permits': ('Direct Expenses', ''), 'Salaries': ('Indirect Expenses', ''), 'Office Rent': ('Indirect Expenses', ''), 'Loan Interest': ('Indirect Expenses', ''), 'Truck Depreciation': ('Indirect Expenses', 'Depreciation')}
F = Firm('Vayuveg Transport Co', 'VTC', GJ, 'Surat', '395010', '7 Transport Nagar, Puna Kumbharia Road', I, P, ACC, pan='AAKFV6630H', income='Freight Income')
CUT = day('Mon 30 Nov 2026')
# truck: (plate, bought, cost, monthly depreciation, months done by 30 Nov 2026)
TK = {f'Vayu {i + 1}': v for i, v in enumerate([('GJ05ZQ1101', '10 Jun 2022', 2400000, 25000, 53), ('GJ05ZQ1102', '10 Jun 2022', 2400000, 25000, 53), ('GJ05ZQ1144', '5 Apr 2023', 2544000, 26500, 43), ('GJ05ZQ1178', '5 Apr 2023', 2544000, 26500, 43), ('GJ05ZQ1203', '12 Jan 2024', 2736000, 28500, 34), ('GJ05ZQ1204', '12 Jan 2024', 2736000, 28500, 34), ('GJ05ZQ1290', '3 Mar 2025', 2880000, 30000, 20), ('GJ05ZQ1066', '8 Feb 2018', 1920000, 20000, 96)])}
HIRE = 'Hired Trucks'
X['cost'], X['dep'] = D(sum(v[2] for v in TK.values())), D(sum(v[3] * v[4] for v in TK.values()))
X['dep_month'] = D(sum(v[3] for v in TK.values() if v[4] < 96))
d_ = lambda t: datetime.strptime(t, '%d %b %Y').date()
AR = [(d_('6 Nov 2026'), 'VTC/611', TAP, D(148000), 15), (d_('21 Nov 2026'), 'VTC/634', TAP, D(96500), 15), (d_('14 Nov 2026'), 'VTC/622', SAC, D(84200), 30), (d_('18 Nov 2026'), 'VTC/629', KAM, D(212000), 30), (d_('24 Nov 2026'), 'VTC/640', RIN, D(66000), 15), (d_('19 Mar 2026'), 'VTC/118/25', OLD, D(47500), 15)]
AP = [(d_('30 Nov 2026'), 'PFS/Nov-2', PUMP, D(186300), 7), (d_('25 Nov 2026'), 'Hire 636', O1, D(24000), 15)]
F.open_bills('C', AR)
F.open_bills('S', AP)
DA = {MAN: D(3200), DIN: D(-850)}  # one owes, one gets
BS = [(BANK, -642300), ('Cash', 68450), (FAST, 18740), ('Trucks', X['cost']), ('Trucks Depreciation', -X['dep']), ('TDS Receivable', 41860), ('Truck Loans', -6480000)]
PL = [('Freight Income', -18642000), ('Diesel', 7284000), ('Toll', 1396000), ('Driver Allowance', 1128000), ('Loading and Unloading', 214000), ('Truck Repairs', 896000), ('Truck Hire Charges', 3412000), ('Truck Insurance and Permits', 548000), ('Salaries', 1216000), ('Office Rent', 176000), ('Loan Interest', 432000), ('Truck Depreciation', X['dep_month'] * 8)]
X['profit'] = -sum(D(v) for _, v in PL)
X['capital'] = -F.open_rest(CUT, BS + [(ADV, v, k) for k, v in DA.items()] + PL, plug='Capital: Ghanshyam Desai')
X['open'] = F.snap(CUT, 'open')

TUE, WED, THU, FRI, SAT = [day(x) for x in ('Tue 1 Dec 2026', 'Wed 2 Dec 2026', 'Thu 3 Dec 2026', 'Fri 4 Dec 2026', 'Sat 5 Dec 2026')]
# LR: (truck, driver, start, back and settled, customer, from-to, weight t, freight, advance, allowance, loading, repair, diesel litres, toll)
TR = {
    'LR 7201': ('Vayu 1', HAR, TUE, WED, TAP, 'Surat - Bhiwandi', 9, 24000, 5000, 900, 1200, 0, 118, 1460), 'LR 7202': ('Vayu 3', MAN, TUE, FRI, KAM, 'Surat - Delhi', 16, 86000, 15000, 3200, 1800, 2400, 402, 6850), 'LR 7203': ('Vayu 5', RAF, TUE, THU, SAC, 'Surat - Pune', 12, 38000, 6000, 1400, 1500, 0, 176, 2240),
    'LR 7205': ('Vayu 2', DIN, WED, THU, RIN, 'Surat - Bhiwandi', 9, 24000, 4000, 900, 1200, 650, 121, 1460), 'LR 7206': ('Vayu 6', BHA, WED, SAT, TAP, 'Surat - Bengaluru', 15, 98000, 18000, 3600, 1500, 0, 468, 5920), 'LR 7208': ('Vayu 1', HAR, THU, FRI, KAM, 'Surat - Ahmedabad', 14, 21000, 4000, 700, 1400, 0, 104, 980),
    'LR 7209': ('Vayu 7', SUR, THU, SAT, SAC, 'Surat - Pune', 12, 38000, 6000, 1400, 1500, 0, 171, 2240),
}
HT = {'LR 7204': (O1, TUE, FRI, KAM, 'Surat - Bengaluru', 18, 112000, 101000, 70000), 'LR 7207': (O2, WED, FRI, RIN, 'Surat - Nagpur', 16, 64000, 57500, 40000)}
RET = ('Vayu 6', SAT, 31000)  # a load back from Bengaluru, paid to the driver in cash


def bill(d, lr, cust, amt, truck):
    """Freight for a registered customer: he pays the GST himself. The site shows it and takes it away again in one entry."""
    r = F.sell(d, lr, cust, [('Freight', 1, amt, {'cc': truck})], tax=False, rcm=1)
    t = gst_split(D(amt), 5, F.inter(cust))
    F._post(d, lr, [x for k, v in t.items() for x in ((f'Output Tax {k}', -v), (f'Output Tax {k} RCM', v))])
    return r


X['trip'], DIES, TOLL = {}, [], []
for d in (TUE, WED, THU, FRI, SAT):
    for lr, t in TR.items():
        if t[2] == d:
            F.journal(d, f'Advance {lr}', [(ADV, t[8], t[1]), ('Cash', -t[8])])
    for lr, h in HT.items():
        if h[1] == d:
            F.journal(d, f'Advance {lr}', [('Creditors', h[8], h[0]), (BANK, -h[8])])
    if d == TUE:
        F.journal(d, 'Cash from bank', [('Cash', 60000), (BANK, -60000)])
        F.journal(d, 'FASTag', [(FAST, 40000), (BANK, -40000)])
    for lr, t in TR.items():
        if t[3] == d:
            spent = t[9] + t[10] + t[11]
            F.journal(d, f'Settle {lr}', [('Driver Allowance', t[9], None, {'cc': t[0]}), ('Loading and Unloading', t[10], None, {'cc': t[0]})] + ([('Truck Repairs', t[11], None, {'cc': t[0]})] if t[11] else []) + [(ADV, -spent, t[1])])
            X['trip'][lr] = (t[8], spent, t[8] - spent)
            if lr != 'LR 7202':  # Mansukh keeps the rest for his next trip
                F.journal(d, f'Cash back {lr}', [('Cash', t[8] - spent), (ADV, -(t[8] - spent), t[1])])
            bill(d, lr, t[4], t[7], t[0])
    for lr, h in HT.items():
        if h[2] == d:
            F.buy(d, f'Hire {lr}', h[0], [('Truck Hire', 1, h[7], {'cc': HIRE})])
            bill(d, lr, h[3], h[6], HIRE)
    if d == WED:
        F.receive(d, TAP, D(148000) * 98 / 100, BANK, [('VTC/611', 148000)], ded=[('TDS Receivable', D(148000) * 2 / 100)])
    if d == THU:
        F.receive(d, KAM, 212000, BANK, [('VTC/629', 212000)])
        F.pay(d, PUMP, 186300, BANK, [('PFS/Nov-2', 186300)])
F.sell(SAT, 'Return load', WAL, [('Freight, unregistered party', 1, RET[2], {'cc': RET[0]})], pay='Cash')
dies = defaultdict(int)
toll = defaultdict(int)
for t in TR.values():
    dies[t[0]] += t[12]
    toll[t[0]] += t[13]
X['diesel'], X['toll'] = sum(dies.values()), D(sum(toll.values()))
F.buy(SAT, 'PFS/Dec-1', PUMP, [('Diesel', q, 90, {'cc': k}) for k, q in dies.items()])
F.journal(SAT, 'Toll of the week', [('Toll', v, None, {'cc': k}) for k, v in toll.items()] + [(FAST, -X['toll'])])
F.journal(SAT, 'Loan instalment', [('Truck Loans', 182400), ('Loan Interest', 43200), (BANK, -225600)])
X['week'] = F.snap(SAT, 'week')
pl = F.by('cc', TUE, SAT)
X['truck'] = {k: (-pl[k].get('Freight Income', D(0)), sum(v for a, v in pl[k].items() if a != 'Freight Income')) for k in sorted(pl)}
X['drivers'] = F.L.party(ADV, SAT)

# ---------------------------------------------------------------- hypercare
NEW = D(3000000)
F.custom('new truck', day('Tue 8 Dec 2026'), [('Trucks', NEW * 118 / 100), ('Creditors', -NEW * 118 / 100, DEAL)])
F.journal(day('Tue 8 Dec 2026'), 'Loan pays the dealer', [('Creditors', 2800000, DEAL), ('Truck Loans', -2800000)])
F.pay(day('Tue 8 Dec 2026'), DEAL, NEW * 118 / 100 - 2800000, BANK)
F.journal(day('Wed 9 Dec 2026'), 'Fine and gear', [('Truck Repairs', 3850, None, {'cc': 'Vayu 8'}), ('Cash', -3850)])
F.pay(day('Thu 10 Dec 2026'), O1, 24000, BANK, [('Hire 636', 24000)])
X['end'] = F.snap(day('Fri 11 Dec 2026'), 'end')
X['drivers_end'] = F.L.party(ADV, day('Fri 11 Dec 2026'))

# ================================================================ client files
pl8 = {k: v[0] for k, v in TK.items()}
wr = lambda k, i: [pl8[k], k, pl8[k][-4:], pl8[k][:4] + ' ' + pl8[k][4:6] + ' ' + pl8[k][6:]][i % 4]
ts = [['#Trip sheets, 1 to 5 December 2026 (Prakash)'], [], ['#LR No', 'Truck', 'Driver / owner', 'Out', 'Back', 'Party', 'Route', 'Weight', 'Freight', 'Advance', 'Allowance', 'Loading', 'Repair', 'Diesel litres', 'Toll (tag)', 'Cash back', 'Remark']]
allr = sorted([(lr, 0) for lr in TR] + [(lr, 1) for lr in HT])
for i, (lr, h) in enumerate(allr):
    if h:
        o, a, b, c, r, w, f, hi, adv = HT[lr]
        ts.append([lr, 'market', o, f'{a:%d-%m-%y}', f'{b:%d-%m-%y}', c, r, f'{w} T', f, adv, '', '', '', '', '', '', f'hire {hi}'])
    else:
        t = TR[lr]
        ts.append([lr, wr(t[0], i), t[1].split()[0] if i % 2 else t[1], f'{t[2]:%d-%m-%y}', f'{t[3]:%d-%m-%y}', t[4], t[5], f'{t[6]} T' if i % 3 else t[6] * 1000, t[7], t[8], t[9], t[10], t[11] or '', t[12], t[13], '' if lr == 'LR 7202' else X['trip'][lr][2], 'keeps rest for next trip' if lr == 'LR 7202' else ''])
ts.insert(8, ['LR 7203', 'Vayu 5', 'Rafiq', '01-12-26', '03-12-26', SAC, 'Surat - Pune', '12 T', 38000, 6000, 1400, 1500, '', '', '', 3100, 'copy for office'])
ts.append(['-', 'Vayu 6', 'Bharat', '04-12-26', '05-12-26', 'cash party, Peenya', 'Bengaluru - Surat', '10 T', RET[2], '', '', '', '', 'in 7206', 'in 7206', RET[2], 'return load, cash given to office'])
tk = [['#Trucks'], [], ['#Truck', 'Plate', 'Bought', 'Cost', 'Depreciation a month (96 months)', 'Months done till 30 Nov 2026', 'Insurance till']]
INS = ['31-Mar-2027', '31-Mar-2027', '4-Apr-2027', '4-Apr-2027', '11-Jan-2027', '11-Jan-2027', '2-Mar-2027', '14-Dec-2026']
tk += [[k, *v, INS[i]] for i, (k, v) in enumerate(TK.items())]
bal = [['#Balances on 30 Nov 2026 (accountant)'], [], ['#Account', 'Amount', 'Side']] + [[a, abs(D(v)), 'Dr' if v > 0 else 'Cr'] for a, v in BS + [('Capital: Ghanshyam Desai', -X['capital'])] + PL]
bal += [[f'Party owes: {n} {b} of {d:%d %b %Y}', a, 'Dr'] for d, b, n, a, _ in AR] + [[f'We owe: {n} {b}', a, 'Cr'] for _, b, n, a, _ in AP] + [[f'Driver {k}', abs(v), 'Dr' if v > 0 else 'Cr'] for k, v in DA.items()]
sheet(os.path.join(OUT, 'Trip sheets 1 to 5 Dec.xlsx'), {'Trips': ts})
sheet(os.path.join(OUT, 'Trucks and balances.xlsx'), {'Trucks': tk, 'Balances': bal, 'Parties': party_sheet(P)})
for nm_, r in (('trip-sheets', ts), ('trucks', tk), ('balances', bal), ('parties', party_sheet(P))):
    write_csv(os.path.join(OUT, f'imp-20-{nm_}.csv'), plain(r))

if __name__ == '__main__':
    print({k: str(v) if isinstance(v, Decimal) else v for k, v in X.items() if k not in ('open', 'week', 'end')})
    n = {k: X[k] for k in ('cost', 'dep', 'dep_month', 'profit', 'capital', 'toll')}
    n.update({f'truck {k} {i}': v[i] for k, v in X['truck'].items() for i in (0, 1)})
    for s in ('open', 'week', 'end'):
        n.update(nums(s, X[s]))
    check_notes(('imp-20-vayuveg-coach-notes.md', n), ('imp-20-vayuveg-client-pack.md', {}))
