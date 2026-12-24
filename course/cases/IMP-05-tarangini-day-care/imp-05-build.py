"""Build the client files and the expected numbers for IMP-05 Tarangini Day Care (Frappe HR basics).

All people, companies and figures are fictional practice data. Mobile numbers start with 5, so they can't be real.
Run: python3 imp-05-build.py            (writes files/ and prints the expected numbers)
"""
import os
import random
import sys
from collections import Counter
from datetime import date, timedelta

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'scripts'))
from caselib import *  # noqa: E402,F403
import openpyxl  # noqa: E402
from openpyxl.styles import Alignment, Font, PatternFill  # noqa: E402

OUT = outdir()
rnd = random.Random(505)
X = {}

# ---------------------------------------------------------------- pay rules (practice values, VERIFY)
SPLIT = {'Basic': 60, 'House Rent Allowance': 25, 'Other Allowance': 15}  # percent of monthly gross
PF_RATE, PF_CEILING_OLD, PF_CEILING = D('0.12'), 15000, 25000           # new ceiling from 17 Sep 2026
PT_ABOVE, PT = 12000, 200


def whole(x):
    x = D(x)
    assert abs(x % 1 - D('0.5')) > D('0.001'), f'{x} is a half rupee: rounding would be unclear'
    return x.quantize(D(1), rounding=ROUND_HALF_EVEN)


def slip(gross, days=30, total=30, ceiling=PF_CEILING, advance=0):
    """Same order as Frappe HR: each earning is cut to payment days and rounded, then PF and PT use the cut amounts."""
    e = {k: whole(D(gross) * p / 100 * D(days) / total) for k, p in SPLIT.items()}
    g = sum(e.values())
    pf = whole(min(e['Basic'], D(ceiling)) * PF_RATE)
    pt = D(PT if g > PT_ABOVE else 0)
    return {**e, 'gross': g, 'pf': pf, 'pt': pt, 'advance': D(advance), 'net': g - pf - pt - advance}


# ---------------------------------------------------------------- staff: name, gender, centre, job, monthly gross, joined, born, CL left, SL left
SAT, BOP, MAN = 'Satellite', 'Bopal', 'Maninagar'
S = [
    ('Hetal Parmar', 'F', SAT, 'Centre Head', 45000, '2019-06-10', '1981-03-14', 7, 5), ('Parul Solanki', 'F', BOP, 'Centre Head', 32000, '2021-04-05', '1985-11-02', 6, 6),
    ('Nisha Raval', 'F', MAN, 'Centre Head', 30000, '2022-06-13', '1988-07-21', 8, 4), ('Darshan Makwana', 'M', SAT, 'Admin Manager', 28000, '2020-01-06', '1986-01-30', 5, 6),
    ('Sejal Amin', 'F', SAT, 'Senior Teacher', 26000, '2019-07-01', '1987-09-09', 4, 5), ('Rina Christian', 'F', BOP, 'Teacher', 22000, '2021-06-14', '1990-12-25', 6, 3),
    ('Foram Joshi', 'F', SAT, 'Teacher', 22000, '2022-06-13', '1994-04-18', 3, 6), ('Shabnam Mansuri', 'F', MAN, 'Teacher', 21000, '2022-07-04', '1992-08-08', 7, 6),
    ('Bhavika Nayak', 'F', MAN, 'Teacher', 20000, '2023-06-12', '1996-02-11', 5, 2), ('Urvashi Gohil', 'F', BOP, 'Teacher', 20000, '2023-06-12', '1995-05-27', 6, 6),
    ('Kinjal Thakor', 'F', SAT, 'Teacher', 20000, '2023-11-06', '1997-10-03', 1, 4), ('Mansi Bhavsar', 'F', BOP, 'Teacher', 19000, '2024-06-10', '1998-06-16', 8, 6),
    ('Rekha Chauhan', 'F', MAN, 'Teacher', 19000, '2024-06-10', '1993-01-19', 4, 5), ('Zeel Gajjar', 'F', SAT, 'Teacher', 18000, '2025-06-09', '2000-03-29', 7, 6),
    ('Hina Shaikh', 'F', BOP, 'Teacher', 18000, '2025-06-09', '1999-12-12', 7, 5), ('Jignesh Dave', 'M', BOP, 'Van Driver', 15000, '2022-02-07', '1983-05-05', 5, 6),
    ('Mukesh Bhatt', 'M', SAT, 'Van Driver', 15000, '2020-08-03', '1979-09-23', 2, 6), ('Champaben Patel', 'F', SAT, 'Cook', 14000, '2019-06-10', '1975-04-01', 6, 5),
    ('Leelaben Desai', 'F', MAN, 'Cook', 14000, '2022-06-13', '1978-10-10', 7, 6), ('Kokila Shah', 'F', BOP, 'Caregiver', 13500, '2021-04-05', '1984-02-17', 3, 3),
    ('Sunita Trivedi', 'F', SAT, 'Caregiver', 13500, '2021-09-06', '1989-06-06', 6, 6), ('Manisha Barot', 'F', SAT, 'Caregiver', 13000, '2022-06-13', '1991-11-15', 0, 4),
    ('Jashoda Pandya', 'F', MAN, 'Caregiver', 13000, '2022-06-13', '1990-01-08', 7, 6), ('Pinky Soni', 'F', BOP, 'Caregiver', 12500, '2023-06-12', '1996-08-31', 5, 5),
    ('Asha Mehta', 'F', MAN, 'Caregiver', 12500, '2023-12-04', '1995-03-03', 6, 6), ('Geeta Panchal', 'F', SAT, 'Caregiver', 12000, '2024-06-10', '1992-07-07', 4, 6),
    ('Rupal Zala', 'F', BOP, 'Caregiver', 12000, '2024-07-01', '1998-09-19', 7, 6), ('Savita Vyas', 'F', MAN, 'Caregiver', 11500, '2025-06-09', '1997-12-01', 7, 6),
    ('Ramesh Mistry', 'M', SAT, 'Helper', 10500, '2023-01-02', '1980-02-02', 6, 6), ('Dahiben Rana', 'F', MAN, 'Helper', 10000, '2024-01-08', '1977-06-20', 7, 5),
]
assert len(S) == 30 and len({s[0] for s in S}) == 30
by = {s[0]: s for s in S}
GROSS = {s[0]: s[4] for s in S}
X['headcount'] = len(S)
X['by_centre'] = Counter(s[2] for s in S)
X['monthly_gross'] = D(sum(GROSS.values()))
X['cl_total'], X['sl_total'] = sum(s[7] for s in S), sum(s[8] for s in S)

# ---------------------------------------------------------------- October: the register as paid, and the trial payroll
old = {n: slip(g, 31, 31, PF_CEILING_OLD) for n, g in GROSS.items()}
new = {n: slip(g, 31, 31) for n, g in GROSS.items()}
paid = {n: dict(v) for n, v in old.items()}
paid['Geeta Panchal']['pt'] = D(PT)                      # planted: professional tax taken from someone at exactly 12,000
paid['Geeta Panchal']['net'] -= PT
paid['Foram Joshi']['net'] = paid['Foram Joshi']['net'] + 90  # planted: two digits swapped in the net column
t = lambda d, k: sum(v[k] for v in d.values())
for k in ('gross', 'pf', 'pt', 'net'):
    X[f'oct_register_{k}'], X[f'oct_trial_{k}'] = t(paid, k), t(new, k)
X['oct_pf_diff_people'] = {n: [old[n]['pf'], new[n]['pf'], new[n]['pf'] - old[n]['pf']] for n in GROSS if new[n]['pf'] != old[n]['pf']}
X['oct_pf_diff'] = sum(v[2] for v in X['oct_pf_diff_people'].values())
X['foram_net'] = [new['Foram Joshi']['net'], paid['Foram Joshi']['net']]
X['oct_net_diff'] = X['oct_register_net'] - X['oct_trial_net']
assert X['oct_net_diff'] == X['oct_pf_diff'] - PT + 90

# ---------------------------------------------------------------- calendars
CLOSED = {day('Fri 2 Oct 2026'), day('Tue 20 Oct 2026'), day('Mon 9 Nov 2026'), day('Tue 10 Nov 2026'), day('Wed 11 Nov 2026')}
OFF = {SAT: 6, MAN: 6, BOP: 2}  # weekly off: Sunday, Bopal has Wednesday


def leave_days(centre, a, b):
    n = 0
    while a <= b:
        n += a not in CLOSED and a.weekday() != OFF[centre]
        a += timedelta(days=1)
    return n


# ---------------------------------------------------------------- November
JOIN = ('Krupa Vaidya', 'F', MAN, 'Teacher', 20000, '2026-11-16', '2001-07-14', 0, 0)
assert day('Mon 16 Nov 2026') == date.fromisoformat(JOIN[5])
LAST = day('Fri 20 Nov 2026')  # Jignesh Dave's last day
LEAVES = [  # name, type, from, to, half day
    ('Foram Joshi', 'Casual Leave', day('Fri 6 Nov 2026'), day('Thu 12 Nov 2026'), 0),
    ('Rina Christian', 'Casual Leave', day('Sat 7 Nov 2026'), day('Thu 12 Nov 2026'), 0),
    ('Bhavika Nayak', 'Sick Leave', day('Mon 16 Nov 2026'), day('Tue 17 Nov 2026'), 0),
    ('Kinjal Thakor', 'Casual Leave', day('Wed 18 Nov 2026'), day('Wed 18 Nov 2026'), 0),
    ('Kinjal Thakor', 'Leave Without Pay', day('Thu 19 Nov 2026'), day('Fri 20 Nov 2026'), 0),
    ('Manisha Barot', 'Leave Without Pay', day('Tue 24 Nov 2026'), day('Tue 24 Nov 2026'), 0),
    ('Mukesh Bhatt', 'Casual Leave', day('Wed 25 Nov 2026'), day('Wed 25 Nov 2026'), 1),
    ('Sunita Trivedi', 'Sick Leave', day('Fri 27 Nov 2026'), day('Sat 28 Nov 2026'), 0),
]
bal = {s[0]: {'Casual Leave': D(s[7]), 'Sick Leave': D(s[8])} for s in S}
lwp, X['leave_days'] = Counter(), []
for n, ty, a, b, half in LEAVES:
    d_ = D('0.5') if half else D(leave_days(by[n][2], a, b))
    X['leave_days'].append([n, by[n][2], ty, f'{a:%a %d %b} to {b:%a %d %b}', str(d_)])
    if ty == 'Leave Without Pay':
        lwp[n] += d_
    else:
        bal[n][ty] -= d_
        assert bal[n][ty] >= 0, n
X['balances_after'] = {n: {k: str(v) for k, v in bal[n].items()} for n in dict.fromkeys(l[0] for l in LEAVES)}
X['cl_left_30_nov'], X['sl_left_30_nov'] = str(sum(b['Casual Leave'] for b in bal.values())), str(sum(b['Sick Leave'] for b in bal.values()))
gone = bal['Jignesh Dave']
X['cl_left_active'], X['sl_left_active'] = str(D(X['cl_left_30_nov']) - gone['Casual Leave']), str(D(X['sl_left_30_nov']) - gone['Sick Leave'])
ADV, REC = 5000, 2500
nov, days_ = {}, {}
for n, g in {**GROSS, JOIN[0]: JOIN[4]}.items():
    dd = 30 - lwp.get(n, 0)
    if n == JOIN[0]:
        dd = 15
    if n == 'Jignesh Dave':
        dd = LAST.day
    days_[n] = dd
    nov[n] = slip(g, dd, 30, advance=REC if n == 'Kokila Shah' else 0)
X['nov_slips'] = len(nov)
for k in ('Basic', 'House Rent Allowance', 'Other Allowance', 'gross', 'pf', 'pt', 'advance', 'net'):
    X[f'nov_{k}'] = t(nov, k)
X['nov_not_full'] = {n: [str(days_[n]), GROSS.get(n, JOIN[4]), nov[n]['Basic'], nov[n]['House Rent Allowance'], nov[n]['Other Allowance'], nov[n]['gross'], nov[n]['pf'], nov[n]['pt'], nov[n]['net']]
                     for n in nov if days_[n] != 30 or n == 'Kokila Shah'}
X['nov_pf_both_sides'] = X['nov_pf'] * 2
assert X['nov_gross'] - X['nov_pf'] - X['nov_pt'] - X['nov_advance'] == X['nov_net']
trap = D(PT) * 28 / 30
X['pt_trap_kinjal'] = money(trap)
X['kinjal_normal_net'] = new['Kinjal Thakor']['net']
X['kinjal_short'] = X['kinjal_normal_net'] - nov['Kinjal Thakor']['net']
X['people_up_to_21000'] = sum(1 for g in GROSS.values() if g <= 21000)

# ---------------------------------------------------------------- file 1: staff register (messy)
wb = openpyxl.Workbook()
ws = wb.active
ws.title = 'Staff'
head = ['No', 'Name', 'M/F', 'Centre', 'Post', 'Salary', 'Joining', 'Birth date', 'Mobile', 'Email', 'Aadhaar', 'CL left (31 Oct)', 'SL left (31 Oct)', 'Remark']
rows = [['TARANGINI DAY CARE - STAFF REGISTER'], [], head]
NO_EMAIL = {s[0] for s in S if s[3] in ('Van Driver', 'Cook', 'Helper')} | {'Kokila Shah', 'Geeta Panchal', 'Jashoda Pandya', 'Savita Vyas', 'Rupal Zala'}
assert len(NO_EMAIL) == 11
MISSING_DOB = ('Asha Mehta', 'Ramesh Mistry')
CENTRE_TYPED = {SAT: ['Satellite', 'SATELLITE', 'Setelite'], BOP: ['Bopal', 'South Bopal', 'bopal'], MAN: ['Maninagar', 'Mani nagar', 'Maninagar']}
order = sorted(S, key=lambda s: (s[5], s[0]))
for i, (n, g, c, job, sal, doj, dob, cl, sl) in enumerate(order, 1):
    d1, d2 = date.fromisoformat(doj), date.fromisoformat(dob)
    joined = d1 if i % 3 else d1.strftime('%d/%m/%Y')
    born = None if n in MISSING_DOB else (d2 if i % 4 else d2.strftime('%d.%m.%y'))
    pay_ = {0: f'{sal:,}', 1: sal, 2: f'Rs {inr(sal)}/-'}[i % 3]
    rows.append([i, n, g, CENTRE_TYPED[c][i % 3], job, pay_, joined, born, '5' + ''.join(str(rnd.randrange(10)) for _ in range(9)), '' if n in NO_EMAIL else n.lower().replace(' ', '.') + '@mail.example', f'XXXX XXXX {rnd.randrange(1000, 9999)}', cl, sl, ''])
rows.append([31, 'Kokilaben P. Shah', 'F', 'Bopal', 'Care giver', 13500, date(2021, 4, 5), None, '', '', '', '', '', 'same as Kokila?'])
rows.append([32, 'Varsha Desai', 'F', 'Maninagar', 'Teacher', 18500, date(2023, 6, 12), date(1994, 5, 5), '', '', '', 0, 0, 'LEFT 30 Sep'])
rows += [[], ['', 'Total staff 32', '', '', '', '', '', '', '', '', '', X['cl_total'], X['sl_total']]]
for r in rows:
    ws.append(r if r else [None])
ws.merge_cells('A1:N1')
ws['A1'].font = Font(bold=True, size=14)
ws['A1'].alignment = Alignment(horizontal='center')
for c_ in ws[3]:
    c_.font = Font(bold=True)
    c_.fill = PatternFill('solid', fgColor='FFE699')
for row in ws.iter_rows(min_row=4, min_col=7, max_col=8):
    for c_ in row:
        if isinstance(c_.value, date):
            c_.number_format = 'dd-mmm-yyyy'
autosize(ws, 3, 26)
wb.save(os.path.join(OUT, 'Staff register - Tarangini.xlsx'))
txt = [[(f'{v:%d-%b-%Y}' if isinstance(v, date) else v) for v in r] for r in rows]
write_csv(os.path.join(OUT, 'imp-05-staff-register.csv'), txt)

# ---------------------------------------------------------------- file 2: October salary register as paid
wb = openpyxl.Workbook()
ws = wb.active
ws.title = 'Oct 2026'
rows2 = [['Salary October 2026 (31 days) - PAID 1 Nov'], [], ['Name', 'Gross', 'Basic', 'HRA', 'Other', 'PF', 'PT', 'Net paid']]
for n in GROSS:
    p = paid[n]
    rows2.append([n, *[int(p[k]) for k in ('gross', 'Basic', 'House Rent Allowance', 'Other Allowance', 'pf', 'pt', 'net')]])
rows2 += [['TOTAL', *[int(t(paid, k)) for k in ('gross', 'Basic', 'House Rent Allowance', 'Other Allowance', 'pf', 'pt', 'net')]], [],
          ['PF = 12% of basic, max 1,800. PT = 200 if salary is above 12,000.']]
for r in rows2:
    ws.append(r if r else [None])
for c_ in ws[3]:
    c_.font = Font(bold=True)
for row in ws.iter_rows(min_row=4, min_col=2, max_col=8):
    for c_ in row:
        c_.number_format = '#,##0'
autosize(ws, 3, 24)
wb.save(os.path.join(OUT, 'Salary October 2026 - paid.xlsx'))
write_csv(os.path.join(OUT, 'imp-05-october-salary.csv'), rows2)

if __name__ == '__main__':
    show(X)
    n = {k: X[k] for k in ('monthly_gross', 'oct_register_gross', 'oct_register_pf', 'oct_register_pt', 'oct_register_net', 'oct_trial_pf', 'oct_trial_pt', 'oct_trial_net',
                           'oct_pf_diff', 'oct_net_diff', 'nov_gross', 'nov_Basic', 'nov_House Rent Allowance', 'nov_Other Allowance', 'nov_pf', 'nov_pt', 'nov_net', 'nov_pf_both_sides', 'kinjal_normal_net', 'kinjal_short')}
    n.update({k: str(X[k]) for k in ('cl_total', 'sl_total', 'cl_left_30_nov', 'sl_left_30_nov', 'nov_slips', 'people_up_to_21000', 'cl_left_active', 'sl_left_active')})
    for p, v in X['nov_not_full'].items():
        n.update({f'{p} gross': v[5], f'{p} pf': v[6], f'{p} net': v[8]})
    for p, v in X['oct_pf_diff_people'].items():
        n.update({f'{p} old': v[0], f'{p} new': v[1], f'{p} diff': v[2]})
    check_notes(('imp-05-tarangini-coach-notes.md', n), ('imp-05-tarangini-client-pack.md', {}))
