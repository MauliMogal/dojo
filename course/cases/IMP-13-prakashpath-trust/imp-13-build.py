"""Build the client files and the expected numbers for IMP-13 Prakashpath Education Trust.

An NGO: donors, receipts, one cost centre per project, and foreign money that must never mix.
All people, trusts, PANs and figures are fictional practice data.
Run: python3 imp-13-build.py            (writes files/ and prints the expected numbers)
"""
import os
import random
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'scripts'))
from caselib import *  # noqa: E402,F403

OUT = outdir()
X = {}
MH = 'Maharashtra'
NS, SV, SC, OFF = 'Night School', 'Science Van', 'Scholarships', 'Office'
HDFC, FC, CASH = 'HDFC Savings', 'SBI FCRA Account', 'Cash'
AASH, NORTH = 'Aashlesha Foundation', 'Northfield Learning Fund'
don = lambda n, acct: item(n, None, 0, 'Nos', False, income=acct, kw={'is_non_gst': 1})
GEN, SCH, GR, KIND = 'Donation General', 'Donation Scholarships', 'Project Grant', 'Donation in Kind'
I = {GEN: don(GEN, 'Donations: General'), SCH: don(SCH, 'Donations: Scholarships'), GR: don(GR, 'Project Grants'), KIND: don(KIND, 'Donations in Kind')}
D1, D2, D3, D4, D5 = 'Meenal Dandekar', 'Farhad Contractor', 'Suhasini Rao', 'Imran Kazi', 'Pratibha Jog'
P = {AASH: party('C', MH, 'Mumbai', '400013', group='Institution'), NORTH: party('C', 'Other Countries', 'Leeds', 'LS1 4DY', group='Institution', cat='Overseas', country='United Kingdom')}
P.update({n: party('C', MH, 'Pune', '4110%02d' % (4 + i), group='Individual', typ='Individual') for i, n in enumerate((D1, D2, D3, D4, D5))})
ACC = {HDFC: ('Bank Accounts', 'Bank'), FC: ('Bank Accounts', 'Bank'), 'Fixed Deposit: Corpus': ('Investments', ''), 'Vehicle: Science Van': ('Fixed Assets', ''), 'Computers': ('Fixed Assets', ''),
       'Corpus Fund': ('Equity', 'Equity'), 'General Fund': ('Equity', 'Equity'), 'Advance: Faisal Inamdar': ('Loans and Advances (Assets)', ''),
       'Donations: General': ('Direct Income', ''), 'Donations: Scholarships': ('Direct Income', ''), 'Project Grants': ('Direct Income', ''), 'Donations in Kind': ('Direct Income', ''),
       'Teachers and Staff': ('Indirect Expenses', ''), 'Teaching Material': ('Indirect Expenses', ''), 'Fuel and Travel': ('Indirect Expenses', ''), 'Scholarships Paid': ('Indirect Expenses', ''), 'Rent and Electricity': ('Indirect Expenses', ''), 'Audit and Office': ('Indirect Expenses', '')}
F = Firm('Prakashpath Education Trust', 'PET', MH, 'Pune', '411030', '118 Sadashiv Peth', I, P, ACC)
CUT = day('Mon 30 Nov 2026')
cc = lambda c: {'cc': c}

# ---------------------------------------------------------------- income and spending, April to November, by project
IN = {(NS, 'Project Grants'): 1200000, (SV, 'Project Grants'): 1850000, (SC, 'Donations: Scholarships'): 436500, (OFF, 'Donations: General'): 612000}
EX = {(NS, 'Teachers and Staff'): 744000, (NS, 'Teaching Material'): 96500, (NS, 'Rent and Electricity'): 168000, (NS, 'Fuel and Travel'): 21400,
      (SV, 'Teachers and Staff'): 512000, (SV, 'Teaching Material'): 187300, (SV, 'Fuel and Travel'): 236800,
      (SC, 'Scholarships Paid'): 378000, (SC, 'Audit and Office'): 6200, (OFF, 'Teachers and Staff'): 248000, (OFF, 'Rent and Electricity'): 72000, (OFF, 'Audit and Office'): 58600}
X['in'] = {c: D(sum(v for (k, _), v in IN.items() if k == c)) for c in (NS, SV, SC, OFF)}
X['ex'] = {c: D(sum(v for (k, _), v in EX.items() if k == c)) for c in (NS, SV, SC, OFF)}
X['left'] = {c: X['in'][c] - X['ex'][c] for c in X['in']}
X['in_all'], X['ex_all'], X['surplus'] = sum(X['in'].values()), sum(X['ex'].values()), sum(X['left'].values())
# foreign money: 18,50,000 came to the FCRA account in May. Two things went wrong since then:
FC_WRONG_OUT = 45000  # office rent paid from the FCRA account by mistake in September
FC_WRONG_IN = 25000  # Mr Kazi's daughter sent money from Canada into HDFC in October
X['fc_should'] = X['left'][SV]
X['fc_bank'] = X['fc_should'] - FC_WRONG_OUT
VAN, COMP, FD, CORPUS = 1140000, 186000, 1500000, 1500000  # the van was bought last year
CASH0, ADV = 14300, 18000
GENFUND = 1610000  # general fund on 1 April
X['hdfc'] = CORPUS + GENFUND + X['surplus'] - VAN - COMP - FD - CASH0 - ADV - X['fc_bank']
BS = [(HDFC, X['hdfc']), (FC, X['fc_bank']), (CASH, CASH0), ('Fixed Deposit: Corpus', FD), ('Vehicle: Science Van', VAN), ('Computers', COMP), ('Advance: Faisal Inamdar', ADV), ('Corpus Fund', -CORPUS), ('General Fund', -GENFUND)]
F.open_rest(CUT, BS + [(a, -v, None, cc(c)) for (c, a), v in IN.items()] + [(a, v, None, cc(c)) for (c, a), v in EX.items()])
X['open'] = F.snap(CUT, 'open')

# ---------------------------------------------------------------- the first week
TUE, WED, THU, FRI, SAT = [day(x) for x in ('Tue 1 Dec 2026', 'Wed 2 Dec 2026', 'Thu 3 Dec 2026', 'Fri 4 Dec 2026', 'Sat 5 Dec 2026')]
gift = lambda d, no, who, what, amt, proj, acct: F.sell(d, no, who, [(what, 1, amt, cc(proj))], pay=acct)
gift(TUE, 'R1', D1, SCH, 21000, SC, HDFC)
gift(TUE, 'R2', D2, GEN, 5000, OFF, CASH)
F.journal(TUE, 'FCRA repair', [(FC, FC_WRONG_OUT), (HDFC, -FC_WRONG_OUT)])
gift(WED, 'R3', AASH, GR, 400000, NS, HDFC)
F.journal(WED, 'Rent December', [('Rent and Electricity', 21000, None, cc(NS)), ('Rent and Electricity', 9000, None, cc(OFF)), (HDFC, -30000)])
gift(THU, 'R4', D3, GEN, 100000, OFF, HDFC)
F.sell(FRI, 'R5', D4, [(KIND, 10, 12000, cc(NS))])
F.journal(FRI, 'R5 laptops', [('Computers', 120000), ('Debtors', -120000, D4)])
F.journal(FRI, 'Faisal settles', [('Fuel and Travel', 11200, None, cc(SV)), ('Teaching Material', 4300, None, cc(SV)), (CASH, 2500), ('Advance: Faisal Inamdar', -18000)])
F.journal(SAT, 'Van fuel owed', [(HDFC, 15500), (FC, -15500)])
F.journal(SAT, 'Scholarships December', [('Scholarships Paid', 54000, None, cc(SC)), (HDFC, -54000)])
X['week'] = F.snap(SAT, 'week')
X['week_gifts'] = 21000 + 5000 + 400000 + 100000

# ---------------------------------------------------------------- hypercare
gift(day('Mon 7 Dec 2026'), 'R6', D5, SCH, 11000, SC, HDFC)
F.journal(day('Tue 8 Dec 2026'), 'R6 wrong person', [('Donations: Scholarships', 11000, None, cc(SC)), ('Donations: Scholarships', -11000, None, cc(SC))])
F.journal(day('Thu 10 Dec 2026'), 'Salaries November', [('Teachers and Staff', 93000, None, cc(NS)), ('Teachers and Staff', 31000, None, cc(OFF)), (HDFC, -124000)])
F.journal(day('Thu 10 Dec 2026'), 'Salaries van', [('Teachers and Staff', 64000, None, cc(SV)), (FC, -64000)])
END = day('Fri 11 Dec 2026')
X['end'] = F.snap(END, 'end')


def proj(asof):
    """What each project got, spent and has left since 1 April."""
    r = {}
    for c, a in F.by('cc', date(2026, 4, 1), asof).items():
        i, e = -sum(v for v in a.values() if v < 0), sum(v for v in a.values() if v > 0)
        r[c] = (i, e, i - e)
    return r


X['p_week'], X['p_end'] = proj(SAT), proj(END)
X['ns_uc'] = X['p_end'][NS]
X['uc_got'] = D(1600000)
X['uc_spent'] = X['ns_uc'][1]
X['uc_left'] = X['uc_got'] - X['uc_spent']
X['fc_end'] = X['end']['tb'][FC]
assert X['fc_end'] == X['p_end'][SV][2]
assert X['week']['tb'][FC] == X['p_week'][SV][2]

# ================================================================ the donor sheet: individuals, April to November
random.seed(13)
FIRST = 'Anagha Bharat Chitra Devdatta Esha Firoz Gauri Hemant Ila Jayant Kavita Laxman Mrunal Nitin Omkar Pallavi Rekha Sameer Tara Uday Varsha Yusuf'.split()
LAST = 'Apte Bhide Chavan Dhole Engineer Gadre Hukeri Inamke Joglekar Karve Lonkar Mirza Nene Oke Paranjape Ranade Shete Tilekar Unde Velankar Wagle Zende'.split()
L3 = 'ABCDEFGHJKLMNPQRSTUVWXYZ'
pan = lambda last: ''.join(random.choice(L3) for _ in range(3)) + 'P' + last[0] + f'{random.randint(1000, 9999)}' + random.choice(L3)
donors, n = [], 0
for i, l in enumerate(LAST):
    donors.append((f'{FIRST[i]} {l}', pan(l)))
rows = []
pick = [5000, 11000, 2100, 21000, 10000, 5100, 25000, 15000, 7500, 51000]
tot = {SC: 0, OFF: 0}
for i in range(44):
    who, p = donors[(i * 7) % 22]
    c = SC if i % 5 in (1, 3) else OFF
    a = pick[(i * 3) % 10]
    m = 4 + i * 8 // 44
    rows.append([date(2026, m, 1 + (i * 11) % 27), who, p, a, c, 'Bank' if i % 4 else 'UPI'])
rows.sort(key=lambda r: r[0])
for c in (SC, OFF):
    s = sum(r[3] for r in rows if r[4] == c)
    tot[c] = {SC: 436500, OFF: 612000}[c] - s
rows += [[date(2026, 11, 18), 'Farhad Contractor', 'AFJPC7120K', tot[SC], SC, 'Bank'], [date(2026, 10, 12), 'Imran Kazi (daughter, Toronto)', '', FC_WRONG_IN, OFF, 'Wire, Canada']]
rows += [[date(2026, 8, 14), 'Suhasini Rao', 'BKRPR3381M', tot[OFF] - FC_WRONG_IN - 8000, OFF, 'Bank'], [date(2026, 9, 5), 'Omkar Paranjape', '', 8000, OFF, 'Cash']]
rows.sort(key=lambda r: r[0])
assert all(r[3] > 0 for r in rows), tot
X['sheet_true'] = D(sum(r[3] for r in rows))
assert X['sheet_true'] == 436500 + 612000
X['sheet_rows'], X['donors'] = len(rows), len({r[1].split(' (')[0] for r in rows})
out = [['#Prakashpath Education Trust'], ['Donor register 2026-27, individuals'], [], ['#Rec No', 'Date', 'Name', 'PAN', 'Amount', 'For', 'Mode', 'Remark']]
ali = {SC: ['Scholarships', 'scholarship', 'Shishyavrutti', 'Schol.'], OFF: ['General', 'general', '', 'Trust']}
typed = D(0)
fix = {}
for i, r in enumerate(rows, 1):
    amt, nm, p_, rem = r[3], r[1], r[2], ''
    if i == 9:
        amt = f'{inr(r[3])}/-'
        fix['text'] = r[3]
    if i == 15:
        nm = 'Mr. ' + nm.upper()
    if i == 21:
        nm = nm.split()[0][0] + '. ' + nm.split()[1]
    if i == 27 and p_:
        p_ = p_[:9]
    if r[5] == 'Cash':
        rem = '80G given?'
    out.append([f'P{i:03d}', r[0].strftime('%d/%m/%Y') if i % 6 else r[0].strftime('%d-%b-%y'), nm, p_, amt, ali[r[4]][i % 4], r[5], rem])
    typed += D(amt) if not isinstance(amt, str) else 0
dup = out[4 + 30][:]
dup[7] = 'same as above? entered by Vrunda'
out.insert(4 + 31, dup)
typed += D(dup[4])
X['dup'] = D(dup[4])
X['text_amt'] = D(fix['text'])
X['sheet_typed'] = typed
assert X['sheet_true'] == typed + X['text_amt'] - X['dup']
out += [[], ['#', '', 'TOTAL', '', typed, '', '', 'SUM formula']]
bal = [['#Prakashpath Education Trust'], ['Balances on 30 Nov 2026, from Vrunda\'s cash book'], [], ['#Account', 'Amount', 'Side']] + [[a, abs(D(v)), 'Dr' if v > 0 else 'Cr'] for a, v in BS]
mat = [['#Income and spending, 1 Apr to 30 Nov 2026, by project'], [], ['#Head', NS, SV, SC, OFF, 'Total']]
for a in dict.fromkeys([a for _, a in IN] + [a for _, a in EX]):
    src = IN if (any(k[1] == a for k in IN)) else EX
    v = [src.get((c, a), 0) for c in (NS, SV, SC, OFF)]
    mat.append([a, *[x or '' for x in v], sum(v)])
sheet(os.path.join(OUT, 'Donor register 2026-27.xlsx'), {'Donors': out})
sheet(os.path.join(OUT, 'Balances and projects 30 Nov.xlsx'), {'Balances': bal, 'Projects': mat})
write_csv(os.path.join(OUT, 'imp-13-donor-register.csv'), plain(out))
write_csv(os.path.join(OUT, 'imp-13-balances-and-projects.csv'), plain(bal) + [[]] + plain(mat))

if __name__ == '__main__':
    print({k: str(v) if isinstance(v, Decimal) else v for k, v in X.items() if not isinstance(v, dict)}, X['p_week'], X['p_end'])
    n = {k: X[k] for k in ('in_all', 'ex_all', 'surplus', 'fc_should', 'fc_bank', 'hdfc', 'sheet_true', 'sheet_typed', 'dup', 'text_amt', 'fc_end', 'week_gifts', 'uc_got', 'uc_left')}
    n.update(nums('open', X['open'])), n.update(nums('week', X['week'])), n.update(nums('end', X['end']))
    for s in ('p_week', 'p_end'):
        n.update({f'{s} {c} {i}': abs(v) for c, t in X[s].items() for i, v in enumerate(t)})
    n.update({f'left {c}': v for c, v in X['left'].items()})
    check_notes(('imp-13-prakashpath-coach-notes.md', n), ('imp-13-prakashpath-client-pack.md', {}))
