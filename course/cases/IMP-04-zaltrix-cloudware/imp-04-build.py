"""Build the client files and the expected numbers for IMP-04 Zaltrix Cloudware (Helpdesk only).

All companies, people and messages are fictional practice data.
Run: python3 imp-04-build.py            (writes files/ and prints the expected numbers)
"""
import os
import sys
from collections import Counter
from datetime import datetime, timedelta

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'scripts'))
from caselib import *  # noqa: E402,F403

OUT = outdir()
X = {}
T = lambda d, hm: datetime.combine(d, datetime.strptime(hm, '%H:%M').time())
MON, TUE, WED, THU, FRI, SAT = [day(x) for x in ('Mon 23 Nov 2026', 'Tue 24 Nov 2026', 'Wed 25 Nov 2026', 'Thu 26 Nov 2026', 'Fri 27 Nov 2026', 'Sat 28 Nov 2026')]
SUN = day('Sun 29 Nov 2026')

# ---------------------------------------------------------------- the agreed support rules
HOURS = {0: ('10:00', '19:00'), 1: ('10:00', '19:00'), 2: ('10:00', '19:00'), 3: ('10:00', '19:00'), 4: ('10:00', '19:00'), 5: ('10:00', '14:00')}
HOLIDAYS = {TUE}  # Zaltrix was closed on Tue 24 Nov
SLA = {'Urgent': (60, 8 * 60), 'High': (120, 18 * 60), 'Medium': (240, 27 * 60), 'Low': (540, 45 * 60)}      # minutes: first reply, solution
VIP = {'Urgent': (30, 4 * 60), 'High': (60, 9 * 60), 'Medium': (120, 18 * 60), 'Low': (240, 27 * 60)}
VIPS = {'Nizamora Biryani', 'Orchivane Stays', 'Medzeal Labs'}
assert all(VIP[p][0] < SLA[p][0] and VIP[p][1] < SLA[p][1] for p in SLA)


def windows(d):
    if d in HOLIDAYS or d.weekday() not in HOURS:
        return None
    return tuple(T(d, h) for h in HOURS[d.weekday()])


def due(start, minutes):
    """Add working minutes, the way a service level agreement does."""
    d, left, cur = start.date(), timedelta(minutes=minutes), start
    while True:
        w = windows(d)
        if w:
            cur = max(cur, w[0])
            if cur < w[1]:
                if left <= w[1] - cur:
                    return cur + left
                left -= w[1] - cur
        d += timedelta(days=1)
        cur = T(d, '00:00')


def worked(a, b):
    """Working minutes between two moments."""
    d, total = a.date(), timedelta()
    while d <= b.date():
        w = windows(d)
        if w:
            lo, hi = max(a, w[0]), min(b, w[1])
            if hi > lo:
                total += hi - lo
        d += timedelta(days=1)
    return int(total.total_seconds() // 60)


assert due(T(FRI, '18:30'), 120) == T(SAT, '11:30')
assert due(T(SAT, '13:30'), 60) == T(day('Mon 30 Nov 2026'), '10:30')

# ---------------------------------------------------------------- mailbox sample, Mon 23 to Sat 28 Nov
Q, B, I, F, BI = 'Question', 'Bug', 'Incident', 'Feature Request', 'Billing'
SUP, PROD, BILL = 'Support', 'Product', 'Billing'
R = [  # received, company, sender, subject, first line, type, priority, team, topic, first reply
    (T(MON, '09:42'), 'Kavrika Kitchens', 'suma', 'staff cant see next week shift', 'Hi, two waiters cannot see the shift for next week. Phone shows blank.', Q, 'Medium', SUP, 'Shift not visible', T(MON, '12:05')),
    (T(MON, '10:15'), 'Boltara Gyms', 'accounts', 'Invoice for November', 'Please share GST invoice for Nov. Urgent!!!', BI, 'Low', BILL, 'Invoice copy', T(WED, '16:40')),
    (T(MON, '10:50'), 'Dosavita Outlets', 'ops', 'OTP not coming', 'New joinee not getting login code on SMS.', Q, 'High', SUP, 'Login code', T(MON, '11:35')),
    (T(MON, '11:20'), 'Nizamora Biryani', 'hr.head', 'Attendance shows double hours', 'For 6 outlets the night shift is counted twice. Payroll is on Saturday.', B, 'High', PROD, 'Attendance count', T(MON, '17:50')),
    (T(MON, '13:05'), 'Rinsora Laundry', 'owner', 'how to add new outlet', 'We are opening in Kompally. How to add?', Q, 'Low', SUP, 'Add outlet', T(WED, '11:00')),
    (T(MON, '15:30'), 'Sparshika Salons', 'neha', 'Shift swap', 'Can staff swap shift between them or only manager?', Q, 'Medium', SUP, 'Shift swap', T(MON, '18:20')),
    (T(MON, '18:45'), 'Tandoriva Grills', 'manager.sec', 'login code not received', 'code is not coming since evening for 3 people', Q, 'High', SUP, 'Login code', T(WED, '10:25')),
    (T(TUE, '11:10'), 'Orchivane Stays', 'gm.jubilee', 'Night audit report blank', 'The night report is blank for 23 Nov.', B, 'High', PROD, 'Report blank', T(WED, '10:40')),
    (T(TUE, '16:00'), 'Idlivana Foods', 'ravi', 'Add outlet', 'Please add Miyapur outlet for us', Q, 'Low', SUP, 'Add outlet', T(WED, '14:15')),
    (T(WED, '10:05'), 'Medzeal Labs', 'it', 'Everyone logged out', 'All 90 staff logged out since 9:50. Nobody can mark attendance!', I, 'Urgent', PROD, 'Outage', T(WED, '10:20')),
    (T(WED, '10:12'), 'Frostivo Ice Creams', 'plant', 'App not opening', 'app is not opening from morning', I, 'Urgent', PROD, 'Outage', T(WED, '11:50')),
    (T(WED, '12:30'), 'Petalune Clinics', 'admin', 'Next week roster not visible', 'Nurses say blank screen for next week', Q, 'Medium', SUP, 'Shift not visible', T(WED, '15:10')),
    (T(WED, '14:45'), 'Kavrika Kitchens', 'suma', 'leave not reducing', 'I approved leave but balance is same', B, 'Medium', PROD, 'Leave balance', T(THU, '12:30')),
    (T(WED, '17:20'), 'Boltara Gyms', 'trainer.lead', 'swap shifts', 'how do trainers swap shift', Q, 'Medium', SUP, 'Shift swap', T(THU, '10:45')),
    (T(WED, '18:55'), 'Dosavita Outlets', 'ops', 'change address on invoice', 'Our office moved to Kondapur. Change bill address', BI, 'Low', BILL, 'Billing address', T(FRI, '12:00')),
    (T(THU, '10:30'), 'Rinsora Laundry', 'owner', 'code not coming', 'Login code problem again', Q, 'High', SUP, 'Login code', T(THU, '11:15')),
    (T(THU, '11:40'), 'Tandoriva Grills', 'manager.sec', 'Telugu language?', 'Kitchen staff cannot read English. Telugu app please', F, 'Low', PROD, 'Language', T(FRI, '15:30')),
    (T(THU, '13:15'), 'Sparshika Salons', 'neha', 'blank next week', 'Next week shift blank for Madhapur branch', Q, 'Medium', SUP, 'Shift not visible', T(THU, '16:00')),
    (T(THU, '16:50'), 'Nizamora Biryani', 'finance', 'Extra 40 users in invoice', 'We have 410 staff, you billed 450', BI, 'High', BILL, 'Wrong bill', T(FRI, '18:10')),
    (T(FRI, '10:20'), 'Orchivane Stays', 'gm.jubilee', 'export to excel', 'Excel export has no date column', B, 'Medium', PROD, 'Excel export', T(FRI, '13:00')),
    (T(FRI, '12:10'), 'Idlivana Foods', 'ravi', 'otp', 'OTP not coming to new number', Q, 'High', SUP, 'Login code', T(FRI, '12:50')),
    (T(FRI, '15:45'), 'Petalune Clinics', 'admin', 'Invoice copy Oct Nov', 'Need both invoices for audit', BI, 'Low', BILL, 'Invoice copy', T(SAT, '11:30')),
    (T(FRI, '18:30'), 'Medzeal Labs', 'it', 'Can we lock past attendance', 'Supervisors are changing old attendance', Q, 'High', SUP, 'Lock attendance', T(SAT, '12:10')),
    (T(SAT, '10:40'), 'Frostivo Ice Creams', 'plant', 'next week shift', 'cannot see shift', Q, 'Medium', SUP, 'Shift not visible', T(SAT, '12:00')),
    (T(SAT, '13:30'), 'Kavrika Kitchens', 'suma', 'Login code!!', 'No code. Sunday is our busiest day', Q, 'High', SUP, 'Login code', T(day('Mon 30 Nov 2026'), '10:50')),
    (T(SAT, '21:10'), 'Boltara Gyms', 'accounts', 'shift swap approval', 'can swap need approval by manager?', Q, 'Medium', SUP, 'Shift swap', T(day('Mon 30 Nov 2026'), '13:20')),
]
dom = lambda c: c.split()[0].lower() + '.example'
NOISE = [  # received, from, subject, first line, kind
    (T(MON, '10:02'), 'suma@kavrika.example', 'Re: staff cant see next week shift', 'any update?', 'follow up'),
    (T(MON, '16:10'), 'hr.head@nizamora.example', 'Re: Attendance shows double hours', 'Please call me', 'follow up'),
    (T(TUE, '09:05'), 'manager.sec@tandoriva.example', 'Re: login code not received', 'Still not working', 'follow up'),
    (T(WED, '10:31'), 'it@medzeal.example', 'Re: Everyone logged out', 'Back now. What happened?', 'follow up'),
    (T(WED, '16:55'), 'accounts@boltara.example', 'Re: Invoice for November', 'Got it thanks', 'follow up'),
    (T(THU, '17:30'), 'finance@nizamora.example', 'Re: Extra 40 users in invoice', 'PFA staff list', 'follow up'),
    (T(FRI, '19:20'), 'it@medzeal.example', 'Re: Can we lock past attendance', 'Need before month end', 'follow up'),
    (T(MON, '12:06'), 'suma@kavrika.example', 'Automatic reply: staff cant see next week shift', 'I am out of office till 4 pm', 'auto reply'),
    (T(WED, '14:16'), 'ravi@idlivana.example', 'Out of office: Add outlet', 'On leave today', 'auto reply'),
    (T(MON, '10:16'), 'support@zaltrix.example', 'Fwd: Invoice for November', '---- Forwarded message ----', 'forward copy'),
    (T(MON, '10:51'), 'support@zaltrix.example', 'Fwd: OTP not coming', '---- Forwarded message ----', 'forward copy'),
    (T(THU, '10:31'), 'support@zaltrix.example', 'Fwd: code not coming', '---- Forwarded message ----', 'forward copy'),
    (T(FRI, '12:11'), 'support@zaltrix.example', 'Fwd: otp', '---- Forwarded message ----', 'forward copy'),
    (T(FRI, '12:12'), 'support@zaltrix.example', 'Fwd: Fwd: otp', '---- Forwarded message ----', 'forward copy'),
    (T(MON, '08:00'), 'offers@bulkmailer.example', '50% off on office chairs', 'Diwali may be over but offers are not', 'spam'),
    (T(WED, '07:45'), 'seo@rankfast.example', 'Get page 1 on Google', 'Dear sir we checked your website', 'spam'),
    (T(FRI, '08:15'), 'events@saasmeet.example', 'Last 5 passes left', 'Hyderabad SaaS Meet', 'spam'),
    (T(THU, '12:40'), 'raghav@zaltrix.example', 'pls handle Nizamora fast', 'They are our biggest client', 'internal'),
    (T(SAT, '11:05'), 'joel@zaltrix.example', 'I am on leave Monday', 'Arif please cover', 'internal'),
]
rows = [[r[0], f'{r[2]}@{dom(r[1])}', r[3], r[4], r[9]] for r in R] + [[n[0], n[1], n[2], n[3], None] for n in NOISE]
rows.sort(key=lambda r: r[0])
fmt = lambda t: t.strftime('%d-%b-%Y %H:%M') if t else ''
write_csv(os.path.join(OUT, 'Support mailbox 23 to 28 Nov.csv'), [['Received', 'From', 'Subject', 'First line', 'Our first reply']] + [[fmt(r[0]), *r[1:4], fmt(r[4])] for r in rows])

X['emails'] = len(rows)
X['noise'] = Counter(n[4] for n in NOISE)
X['real_tickets'] = len(R)
assert X['emails'] == X['real_tickets'] + len(NOISE)
X['by_type'], X['by_team'], X['by_priority'] = Counter(r[5] for r in R), Counter(r[7] for r in R), Counter(r[6] for r in R)
X['by_topic'] = Counter(r[8] for r in R).most_common()
top = [t for t, n in X['by_topic'] if n >= 3]
X['repeat_topics'] = top
X['repeat_topic_tickets'] = sum(n for t, n in X['by_topic'] if n >= 3)
res = []
for r in R:
    target = (VIP if r[1] in VIPS else SLA)[r[6]][0]
    std = SLA[r[6]][0]
    res.append({'subject': r[3], 'company': r[1], 'priority': r[6], 'worked': worked(r[0], r[9]), 'in_std': r[9] <= due(r[0], std), 'in_vip_rules': r[9] <= due(r[0], target)})
X['first_reply_in_time_standard'] = sum(x['in_std'] for x in res)
X['late_standard'] = [f"{x['company']}: {x['subject']} ({x['priority']}, {x['worked']} working minutes)" for x in res if not x['in_std']]
X['first_reply_in_time_with_vip'] = sum(x['in_vip_rules'] for x in res)
X['late_only_because_vip'] = [f"{x['company']}: {x['subject']}" for x in res if x['in_std'] and not x['in_vip_rules']]
X['pct_standard'] = f"{100 * X['first_reply_in_time_standard'] / len(R):.0f}%"
X['pct_vip'] = f"{100 * X['first_reply_in_time_with_vip'] / len(R):.0f}%"

# ---------------------------------------------------------------- deadline exercise
QUIZ = [('A', T(MON, '18:45'), 'High', 'Tandoriva Grills'), ('B', T(TUE, '11:10'), 'High', 'Orchivane Stays'), ('C', T(FRI, '18:30'), 'High', 'Medzeal Labs'),
        ('D', T(SAT, '13:30'), 'High', 'Kavrika Kitchens'), ('E', T(SAT, '21:10'), 'Medium', 'Boltara Gyms'), ('F', T(WED, '18:55'), 'Low', 'Dosavita Outlets')]
ex = []
for k, t, p, c in QUIZ:
    s = VIP if c in VIPS else SLA
    ex.append([k, c, p, f'{t:%a %d %b %H:%M}', f'{due(t, s[p][0]):%a %d %b %H:%M}', f'{due(t, s[p][1]):%a %d %b %H:%M}'])
X['deadline_exercise'] = ex

# ---------------------------------------------------------------- week 1 on the site, Mon 7 to Fri 11 Dec
for t in ('Mon 7 Dec 2026', 'Tue 8 Dec 2026', 'Wed 9 Dec 2026', 'Thu 10 Dec 2026', 'Fri 11 Dec 2026', 'Mon 14 Dec 2026', 'Tue 15 Dec 2026', 'Wed 16 Dec 2026', 'Thu 17 Dec 2026', 'Fri 18 Dec 2026'):
    day(t)
W = [  # day, company, subject, type, priority, team, status at the end of week 1
    ('Mon', 'Kavrika Kitchens', 'Staff cannot see next week', Q, 'Medium', SUP, 'Resolved'),
    ('Mon', 'Boltara Gyms', 'Old address on our invoice', BI, 'Low', BILL, 'Resolved'),
    ('Mon', 'Orchivane Stays', 'Shift swap deletes the first shift', B, 'High', PROD, 'Open'),
    ('Mon', 'Dosavita Outlets', 'How to add an outlet', Q, 'Low', SUP, 'Resolved'),
    ('Mon', 'Rinsora Laundry', 'Login code not coming', Q, 'High', SUP, 'Resolved'),
    ('Tue', 'Frostivo Ice Creams', 'Wrong week-off for 12 people', Q, 'Medium', SUP, 'Resolved'),
    ('Tue', 'Frostivo Ice Creams', 'Fwd: Wrong week-off for 12 people', Q, 'Medium', SUP, 'Merged'),
    ('Tue', 'Frostivo Ice Creams', 'Fwd: Fwd: Wrong week-off for 12 people', Q, 'Medium', SUP, 'Merged'),
    ('Thu', 'Nizamora Biryani', 'Attendance not saving, all outlets', I, 'Urgent', PROD, 'Resolved'),
    ('Thu', 'Medzeal Labs', 'App shows error', I, 'Urgent', PROD, 'Resolved'),
    ('Thu', 'Idlivana Foods', 'not able to punch in', I, 'Urgent', PROD, 'Resolved'),
    ('Thu', 'Tandoriva Grills', 'App down?', I, 'Urgent', PROD, 'Resolved'),
    ('Thu', 'Sparshika Salons', 'Error 500', I, 'Urgent', PROD, 'Resolved'),
    ('Thu', 'Sparshika Salons', 'error error', I, 'Urgent', PROD, 'Merged'),
    ('Thu', 'Petalune Clinics', 'attendance problem', I, 'Urgent', PROD, 'Resolved'),
    ('Fri', 'Tandoriva Grills', 'Telugu in the app', F, 'Low', PROD, 'Open'),
    ('Fri', 'Kavrika Kitchens', 'Invoice with new GST number', BI, 'Medium', BILL, 'Replied'),
]
X['week1_created'] = len(W)
X['week1_status'] = Counter(w[6] for w in W)
X['week1_real'] = sum(1 for w in W if w[6] != 'Merged')
X['week1_real_by_team'] = Counter(w[5] for w in W if w[6] != 'Merged')
X['week1_real_by_type'] = Counter(w[3] for w in W if w[6] != 'Merged')
X['week1_vip'] = sum(1 for w in W if w[1] in VIPS and w[6] != 'Merged')
write_csv(os.path.join(OUT, 'imp-04-customers.csv'), [['Company', 'Main contact', 'Email', 'Staff on Zaltrix', 'City'], *[
    [c, p, f'{e}@{dom(c)}', n, city] for c, p, e, n, city in [
        ('Nizamora Biryani', 'Shabana Farooqui', 'hr.head', 410, 'Hyderabad'), ('Orchivane Stays', 'Thomas Varghese', 'gm.jubilee', 260, 'Hyderabad'),
        ('Medzeal Labs', 'Anil Reddy', 'it', 90, 'Secunderabad'), ('Kavrika Kitchens', 'Suma Rao', 'suma', 55, 'Hyderabad'), ('Boltara Gyms', 'Kiran Yadav', 'accounts', 48, 'Hyderabad'),
        ('Dosavita Outlets', 'Prasad N', 'ops', 72, 'Vijayawada'), ('Rinsora Laundry', 'Gulab Singh', 'owner', 18, 'Hyderabad'), ('Sparshika Salons', 'Neha Jain', 'neha', 64, 'Hyderabad'),
        ('Tandoriva Grills', 'Faisal Khan', 'manager.sec', 39, 'Warangal'), ('Idlivana Foods', 'Ravi Teja', 'ravi', 27, 'Hyderabad'),
        ('Frostivo Ice Creams', 'Meera Chary', 'plant', 33, 'Medchal'), ('Petalune Clinics', 'Dr. Asha Bhat', 'admin', 44, 'Hyderabad'), ('Kavrika Kitchen', 'Suma', 'suma', '', 'Hyd')]]])
X['customers'] = 12

if __name__ == '__main__':
    show(X)
    n = {k: str(X[k]) for k in ('emails', 'real_tickets', 'first_reply_in_time_standard', 'pct_standard', 'first_reply_in_time_with_vip', 'pct_vip', 'week1_created', 'week1_real', 'repeat_topic_tickets')}
    for e in ex:
        n.update({f'{e[0]} reply': e[4], f'{e[0]} solve': e[5]})
    check_notes(('imp-04-zaltrix-coach-notes.md', n), ('imp-04-zaltrix-client-pack.md', {}))
