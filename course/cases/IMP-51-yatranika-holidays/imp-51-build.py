"""Build the client files and the expected numbers for IMP-51 Yatranika Holidays.

A travel desk that never closes moves from another helpdesk. What comes along, what stays, and who has the ticket at 14:05.
All people, companies and figures are fictional. Mobile numbers start with 5.
Run: python3 imp-51-build.py   (writes files/ and prints the expected numbers)
"""
import os
import random
import statistics
import sys
from collections import Counter
from datetime import datetime, time, timedelta

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'scripts'))
from caselib import *  # noqa: E402,F403

OUT = outdir()
rnd = random.Random(5151)
X = {}
EXP, CUT = datetime(2026, 12, 10, 18, 0), datetime(2026, 12, 15, 5, 0)
CARE, SEVA = 'care@yatranika.example', 'seva@tirthavali.example'
# ---------------------------------------------------------------- the desk: 14 names, 6 logins
TEAM = [('Omprakash Saini', 'Lead, 9 to 18', 'Desk 1'), ('Meena Kumawat', 'Early', 'Desk 2'), ('Rakesh Gurjar', 'Early', 'Desk 2'), ('Sunita Prajapat', 'Early', 'Desk 3'), ('Dinesh Khatik', 'Early', 'Desk 3'), ('Anju Rebari', 'Early', 'Desk 3'), ('Bhavana Soni', 'Late', 'Desk 4'), ('Hitesh Dadhich', 'Late', 'Desk 4'), ('Kiran Bairwa', 'Late', 'Desk 4'), ('Mahendra Jangid', 'Late', 'Desk 5'), ('Pooja Swami', 'Late', 'Desk 5'), ('Vikram Meghwal', 'Late', 'Desk 5'), ('Lokesh Bishnoi', 'Night', 'Desk 6'), ('Ramavtar Mali', 'Night', 'Desk 6')]
X['team'], X['logins'] = len(TEAM), len({t[2] for t in TEAM})
shift = lambda h: 'Early' if 6 <= h < 14 else 'Late' if 14 <= h < 22 else 'Night'
# ---------------------------------------------------------------- tours and bookings
TOURS = [('Y', 'Kashmir', 7), ('Y', 'Kerala', 8), ('Y', 'Himachal', 6), ('Y', 'Andaman', 6), ('Y', 'Rajasthan', 5), ('Y', 'Goa', 4), ('T', 'Kashi and Ayodhya', 6), ('T', 'Rameswaram', 9), ('T', 'Dwarka and Somnath', 7), ('T', 'Puri', 8)]
F = 'Suman Gopal Kailash Radha Mohan Sharda Ganesh Lata Prem Usha Naresh Kamla Vimal Asha Jagdish Pushpa Ashok Manju Suresh Geeta Bharat Santosh Hemant Rekha Girish Nirmala Tarun Seema Yogesh Kusum Deepak Bina Harish Leela Anil Maya'.split()
L = 'Vyas Joshi Sharma Purohit Kothari Bhandari Mathur Tak Bohra Ojha Dave Solanki Pareek Khandelwal Agarwal Maheshwari Lodha Surana Chopra Gehlot Panwar Rathi Mundhra Toshniwal'.split()
PEOPLE, used = [], set()


def person():
    while True:
        n = f'{rnd.choice(F)} {rnd.choice(L)}'
        p = '5' + ''.join(str(rnd.randrange(10)) for _ in range(9))
        k = sum(x['name'] == n for x in PEOPLE)
        m = n.lower().replace(' ', '.') + (str(k + 1) if k else '') + '@mail.example'
        if m not in used:
            used.add(m)
            PEOPLE.append(dict(name=n, mail=m, mob=p))
            return PEOPLE[-1]


BOOK, no = [], {'Y': 1000, 'T': 200}
d0 = date(2026, 4, 4)
while d0 <= date(2027, 3, 27):
    for br, t, days in TOURS:
        if rnd.random() < .8:
            dep = d0 + timedelta(days=rnd.choice([0, 0, 1, 5]))
            for _ in range(rnd.randrange(8, 19) if dep < date(2027, 1, 10) else rnd.randrange(1, 8)):
                no[br] += 1
                again = PEOPLE and rnd.random() < .08
                p = rnd.choice(PEOPLE) if again else person()
                BOOK.append(dict(id=f"{'YH' if br == 'Y' else 'TV'}-{no[br]}", br=br, tour=t, dep=dep, ret=dep + timedelta(days=days - 1), n=rnd.choice([1, 2, 2, 2, 3, 4, 4, 5]), p=p))
    d0 += timedelta(days=7)
X['bookings'] = len(BOOK)
LIVE = [b for b in BOOK if b['ret'] >= CUT.date()]
X['still'], X['still_mails'] = len(LIVE), len({b['p']['mail'] for b in LIVE})
X['road_now'] = sum(b['dep'] <= CUT.date() <= b['ret'] for b in BOOK)
X['road_people'] = sum(b['n'] for b in BOOK if b['dep'] <= CUT.date() <= b['ret'])
two = Counter(b['p']['mail'] for b in LIVE)
X['two'] = sum(v > 1 for v in two.values())

# ---------------------------------------------------------------- 5,000 tickets of the old desk
WORDS = {'Before': [('Seat', 'Two seats together, please'), ('Food', 'We eat no onion and no garlic'), ('Room', 'My father needs a room on the ground floor'), ('Pick up', 'Where does the bus start, and when?'), ('Papers', 'Which papers do we need for the flight?'), ('Payment', 'I have paid the second part, please confirm'), ('Date change', 'Can we go one week later?')],
         'Road': [('Bus late', 'The bus is not here'), ('Hotel room', 'The room has no hot water'), ('Lost bag', 'One bag did not come'), ('Not well', 'My mother has fever, where is a doctor?'), ('Left behind', 'The group has gone without us'), ('Flight', 'Our flight is cancelled, what now?')],
         'After': [('Refund', 'When do I get my money back?'), ('Complaint', 'The hotel was not what you promised'), ('Bill', 'I need a bill with GST'), ('Lost thing', 'I forgot my shawl in the bus'), ('Thanks', 'It was a lovely trip')]}
T = []
for b in BOOK:
    for ph, k in (('Before', rnd.choices([0, 1, 2, 3], [30, 38, 22, 10])[0]), ('Road', rnd.choices([0, 1, 2], [62, 30, 8])[0]), ('After', rnd.choices([0, 1], [66, 34])[0])):
        for _ in range(k):
            d = b['dep'] - timedelta(days=int(1 + 58 * rnd.random() ** 1.7)) if ph == 'Before' else b['dep'] + timedelta(days=rnd.randrange((b['ret'] - b['dep']).days + 1)) if ph == 'Road' else b['ret'] + timedelta(days=int(1 + 38 * rnd.random() ** 1.5))
            h = rnd.choices(range(24), [2, 1, 1, 1, 2, 5, 9, 9, 7, 5, 4, 4, 4, 4, 4, 4, 5, 6, 7, 8, 9, 9, 7, 5] if ph == 'Road' else [1, 0, 0, 0, 0, 0, 1, 2, 4, 7, 9, 9, 7, 6, 6, 6, 7, 7, 7, 7, 6, 4, 3, 2])[0]
            c = datetime.combine(d, time(h, rnd.randrange(60)))
            if c >= CUT or c < datetime(2026, 4, 1):
                continue
            w = rnd.choice(WORDS[ph])
            T.append(dict(b=b, p=b['p'], br=b['br'], ph=ph, c=c, what=w[0], text=w[1], src=rnd.choices(['Email', 'Phone', 'Portal'], [58, 34, 8] if b['br'] == 'Y' else [30, 68, 2])[0], kind='real'))
T.sort(key=lambda t: t['c'])
for t in T:  # the first answer: slow, slower at night, and the same for a refund and for a mother with fever
    m = rnd.lognormvariate(0, .75) * (5.6 if shift(t['c'].hour) == 'Night' else 2.7)
    t['fr'] = t['c'] + timedelta(minutes=int(m * 60) + 4)
    t['done'] = t['fr'] + timedelta(hours=rnd.lognormvariate(0, 1.1) * (9 if t['ph'] == 'Road' else 30 if t['ph'] == 'Before' else 150))
    if t['what'] == 'Refund':
        t['done'] = t['fr'] + timedelta(days=rnd.uniform(5, 16))
    elif t['what'] == 'Thanks':
        t['done'] = t['fr'] + timedelta(minutes=5)
    elif rnd.random() < .13 and t['ph'] != 'Road':  # waits for a hotel or an airline
        t['done'] += timedelta(days=rnd.uniform(3, 13))


def state(t, now):
    """How the ticket stands in the old desk at this moment."""
    if t['done'] <= now:
        return 'Closed'
    if t['fr'] > now:
        return 'Open'
    r = random.Random(f"{t['id']}{t['c']}").random()
    return 'Open' if r < .4 else 'Pending' if r < .72 else 'Waiting on Third Party'


# noise in the list of open tickets: spam, the same thing twice, and things that are over
SP = ['Automatic reply: Your booking', 'Grow your travel business 10x', 'Invoice 88213 attached', 'Out of office', 'You have won', 'Newsletter: hotel tech today']
for i in range(43):
    c = EXP - timedelta(hours=rnd.randrange(5, 900)) if i < 37 else EXP + timedelta(hours=rnd.randrange(3, 100))
    s = rnd.choice(SP)
    T.append(dict(b=None, p=dict(name=s.split(':')[0], mail=f"{'noreply' if 'reply' in s or 'office' in s else 'news'}{i}@{rnd.choice(['promo', 'post', 'sales'])}.example", mob=''), br='Y' if i % 3 else 'T', ph='', c=c, what=s, text=s, src='Email', kind='spam', fr=datetime(2027, 1, 1), done=datetime(2027, 1, 1)))
base = [t for t in T if t['kind'] == 'real']
op = [t for t in base if t['c'] < EXP and t['done'] > CUT + timedelta(hours=1) and t['c'] > EXP - timedelta(days=16) and t['src'] == 'Email']
for i, t in enumerate(rnd.sample(op, 14) + rnd.sample([t for t in base if EXP + timedelta(hours=1) < t['c'] < CUT - timedelta(hours=5) and t['done'] > CUT + timedelta(hours=1) and t['src'] == 'Email'], 3)):
    c = t['c'] + timedelta(hours=rnd.uniform(1, 30))
    c = min(c, (EXP if i < 14 else CUT) - timedelta(minutes=rnd.randrange(20, 200)))
    T.append(dict(b=t['b'], p=t['p'], br=t['br'], ph=t['ph'], c=c, what=t['what'], text='He called: ' + t['text'].lower(), src='Phone', kind='double', of=t, fr=datetime(2027, 1, 1), done=datetime(2027, 1, 1)))
over = [t for t in base if t['b']['ret'] < date(2026, 11, 8) and t['ph'] != 'Before' and t['done'] < datetime(2026, 11, 12) and t['c'] > datetime(2026, 8, 1)]
for i, t in enumerate(rnd.sample(over, 17)):  # answered, never closed, nobody has written for a month
    t['kind'], t['over'] = 'over', 'silent'
thx = [t for t in base if t['kind'] == 'real' and t['done'] < EXP and t['c'] > datetime(2026, 11, 1)]
for i, t in enumerate(rnd.sample(thx, 24)):
    t['kind'], t['over'] = 'over', 'thanks'
for t in rnd.sample([t for t in base if t['kind'] == 'real' and EXP < t['done'] < CUT], 4):
    t['kind'], t['over'] = 'over15', 'thanks'
T.sort(key=lambda t: t['c'])
for i, t in enumerate(T):
    t['id'] = 14001 + i
T10 = [t for t in T if t['c'] < EXP]


def at(t, now):
    if t['kind'] in ('spam', 'double'):
        return 'Open'
    if t['kind'] == 'over' or t['kind'] == 'over15' and t['done'] <= now:
        return 'Pending'
    return state(t, now)


subj = lambda t: t['what'] if t['kind'] == 'spam' else f"{t['what']}, booking {t['b']['id']}" if t['src'] != 'Phone' else f"Call: {t['what']} {t['b']['id']}"
login = lambda t: rnd2.choice({'Early': ['Desk 2', 'Desk 3'], 'Late': ['Desk 4', 'Desk 5'], 'Night': ['Desk 6']}[shift(t['fr'].hour)])
rnd2 = random.Random(515)
rows = [['#Ticket ID', 'Subject', 'Status', 'Priority', 'Source', 'Agent', 'Product', 'Created', 'First response', 'Resolved', 'Requester', 'Email', 'Phone', 'Booking']]
f_ = lambda x: x.strftime('%Y-%m-%d %H:%M')
for t in T10:
    s = at(t, EXP)
    t['s10'] = s
    rows.append([t['id'], subj(t), s, 'Medium', t['src'], login(t) if t['fr'] <= EXP else '', 'Yatranika' if t['br'] == 'Y' else 'Tirthavali', f_(t['c']), f_(t['fr']) if t['fr'] <= EXP else '', f_(t['done']) if s == 'Closed' else '', t['p']['name'], t['p']['mail'], t['p']['mob'], t['b']['id'] if t['b'] and (t['src'] != 'Email' or t['id'] % 5) else ''])
write_csv(os.path.join(OUT, 'imp-51-old-desk-all-10-december.csv'), plain(rows))
X['all'] = len(T10)
U10 = [t for t in T10 if t['s10'] != 'Closed']
X['unfinished_10'] = len(U10)
X['u10_kind'] = Counter({'real': 'real', 'over15': 'real'}.get(t['kind'], t['kind']) for t in U10)

# ---------------------------------------------------------------- what the old desk really does
road = [t for t in T10 if t['ph'] == 'Road' and t['kind'] in ('real', 'over', 'over15') and t['fr'] <= EXP]
mins = lambda t: (t['fr'] - t['c']).total_seconds() / 60
hm = lambda m: f'{int(m // 60)} h {int(m % 60):02d}'
X['road_all'] = sum(t['ph'] == 'Road' and t['kind'] in ('real', 'over', 'over15') for t in T10)
X['road'], X['road_med'], X['road_30'] = len(road), hm(statistics.median(map(mins, road))), sum(mins(t) <= 30 for t in road)
rest = [t for t in T10 if t['ph'] in ('Before', 'After') and t['kind'] in ('real', 'over', 'over15') and t['fr'] <= EXP]
X['rest_med'] = hm(statistics.median(map(mins, rest)))
X['road_shift'] = {s: (sum(shift(t['c'].hour) == s for t in road), hm(statistics.median([mins(t) for t in road if shift(t['c'].hour) == s]))) for s in ('Early', 'Late', 'Night')}
rf = [t for t in T10 if t['what'] == 'Refund' and t['done'] <= EXP and t['kind'] == 'real']
X['refunds'], X['refund_days'] = len(rf), round(statistics.median([(t['done'] - t['c']).total_seconds() / 86400 for t in rf]), 1)
X['by_phase'] = Counter(t['ph'] for t in T10 if t['kind'] in ('real', 'over', 'over15'))
X['brand'] = Counter('Yatranika' if t['br'] == 'Y' else 'Tirthavali' for t in T10)
X['phone'] = {b: round(100 * sum(t['src'] == 'Phone' and t['br'] == b for t in T10) / sum(t['br'] == b for t in T10)) for b in 'YT'}

# ---------------------------------------------------------------- what comes along
FIN = [t for t in T10 if t['s10'] == 'Closed' and t['b'] and t['b']['ret'] >= CUT.date()]
X['fin'] = len(FIN)
X['stay'] = X['all'] - X['fin'] - X['unfinished_10']
ANS = {'Before': 'We have noted it and ask our partner', 'Road': 'We are calling the tour manager', 'After': 'We have asked accounts'}


def talk(t, now):
    """The messages of a ticket until now: when, from whom, text."""
    who = t['p']
    M = [(t['c'], 'customer', who['name'], t['text'])]
    if t['kind'] in ('spam', 'double'):
        return M
    if t['fr'] <= now:
        M.append((t['fr'], 'agent', login3(t), ANS[t['ph']]))
        r = random.Random(t['id'])
        c = t['fr'] + timedelta(hours=r.uniform(1, 20))
        if at(t, now) == 'Pending' and t['kind'] == 'real':
            c = t['fr'] + timedelta(minutes=30)
            if c < now and r.random() < .5:
                M += [(c, 'customer', who['name'], 'Any news?'), (min(c + timedelta(hours=1), now - timedelta(minutes=5)), 'agent', login3(t), 'Please send us the booking number and a photo of the paper')]
            else:
                M[-1] = (t['fr'], 'agent', login3(t), 'Please send us the booking number and a photo of the paper')
        elif c < now and r.random() < .55 and t['kind'] == 'real':
            M.append((c, 'customer', who['name'], 'Any news?'))
        if t.get('over') == 'thanks':
            M.append((min(t['done'], now - timedelta(minutes=30)), 'customer', who['name'], r.choice(['Thank you, all good now', 'Done, thanks a lot', 'Got it, thank you'])))
        if t.get('over') == 'silent':
            M.append((t['done'], 'agent', login3(t), 'This is done from our side. Do you need anything else?'))
    return M


rnd3 = random.Random(51)
login3 = lambda t: rnd3.choice({'Early': ['Desk 2', 'Desk 3'], 'Late': ['Desk 4', 'Desk 5'], 'Night': ['Desk 6']}[shift(t['fr'].hour)])


def export(now, name):
    U = [t for t in T if t['c'] < now and at(t, now) != 'Closed']
    a = [['#Ticket ID', 'Subject', 'Status', 'Source', 'Product', 'Created', 'Requester', 'Email', 'Phone', 'Booking']]
    m = [['#Ticket ID', 'Written on', 'From', 'Name', 'Text']]
    for t in U:
        a.append([t['id'], subj(t), at(t, now), t['src'], 'Yatranika' if t['br'] == 'Y' else 'Tirthavali', f_(t['c']), t['p']['name'], t['p']['mail'], t['p']['mob'], t['b']['id'] if t['b'] else ''])
        for w, fr, n, x in talk(t, now):
            m.append([t['id'], f_(w), fr, n, x])
    write_csv(os.path.join(OUT, f'imp-51-unfinished-{name}.csv'), plain(a))
    write_csv(os.path.join(OUT, f'imp-51-messages-{name}.csv'), plain(m))
    return U, len(m) - 1


U10b, X['msgs_10'] = export(EXP, '10-december')
assert len(U10b) == X['unfinished_10']
U15, X['msgs_15'] = export(CUT, '15-december')
X['unfinished_15'] = len(U15)
kind15 = lambda t: 'over' if t['kind'] in ('over', 'over15') and at(t, CUT) == 'Pending' and t.get('over') else t['kind']
X['u15_kind'] = Counter(kind15(t) for t in U15)
MOVE = [t for t in U15 if kind15(t) == 'real']
X['move'] = len(MOVE)
X['move_status'] = Counter(at(t, CUT) for t in MOVE)
X['move_brand'] = Counter('Yatranika' if t['br'] == 'Y' else 'Tirthavali' for t in MOVE)
X['move_phase'] = Counter('On the road' if t['b']['dep'] <= CUT.date() <= t['b']['ret'] else 'Before' if t['b']['dep'] > CUT.date() else 'After' for t in MOVE)
X['move_road_open'] = sum(at(t, CUT) == 'Open' and t['b']['dep'] <= CUT.date() <= t['b']['ret'] for t in MOVE)
X['move_msgs'] = sum(len(talk(t, CUT)) for t in MOVE)
X['new_since'] = sum(t['c'] >= EXP for t in MOVE)
X['gone_since'] = sum({'over15': 'real'}.get(t['kind'], t['kind']) == 'real' for t in U10) - sum(t['c'] < EXP for t in MOVE)

mails_ = {b['p']['mail'] for b in LIVE}
X['move_strangers'] = len({t['p']['mail'] for t in MOVE} - mails_)
trip = {b['p']['mail']: b for b in sorted(LIVE, key=lambda b: b['dep'], reverse=True)}  # the next trip of each person
X['road_by_person'] = sum(t['p']['mail'] in trip and trip[t['p']['mail']]['dep'] <= CUT.date() <= trip[t['p']['mail']]['ret'] for t in MOVE)
X['other_trip'] = [(t['id'], subj(t), t['p']['name'], t['b']['id'], trip[t['p']['mail']]['id']) for t in MOVE if t['p']['mail'] in trip and trip[t['p']['mail']]['dep'] <= CUT.date() <= trip[t['p']['mail']]['ret'] and not t['b']['dep'] <= CUT.date() <= t['b']['ret']]
X['by_mail'] = sum(t['s10'] == 'Closed' and t['p']['mail'] in mails_ for t in T10)
X['by_column'] = sum(t['s10'] == 'Closed' and bool(t['b']) and t['b']['ret'] >= CUT.date() and (t['src'] != 'Email' or t['id'] % 5 > 0) for t in T10)
X['refund_open'] = sum(t['what'] == 'Refund' for t in MOVE)
X['road_list'] = [(t['id'], subj(t), t['b']['tour'], at(t, CUT)) for t in MOVE if t['b']['dep'] <= CUT.date() <= t['b']['ret'] and at(t, CUT) == 'Open']

# the big export goes out as Excel: a text file of this size shows no table on GitHub
os.remove(os.path.join(OUT, 'imp-51-old-desk-all-10-december.csv'))
sheet(os.path.join(OUT, 'Old desk, all tickets, 10 December.xlsx'), {'Tickets': rows})
sheet(os.path.join(OUT, 'Desk team.xlsx'), {'Team': [['#Name', 'Shift', 'Login in the old desk', 'Email']] + [[n, sh, lg, n.lower().replace(' ', '.') + '@yatranika.example'] for n, sh, lg in TEAM]})
write_csv(os.path.join(OUT, 'imp-51-desk-team.csv'), plain([['#Name', 'Shift', 'Login in the old desk', 'Email']] + [[n, sh, lg, n.lower().replace(' ', '.') + '@yatranika.example'] for n, sh, lg in TEAM]))
write_csv(os.path.join(OUT, 'imp-51-travellers.csv'), plain([['#Booking', 'Brand', 'Tour', 'Departure', 'Return', 'People', 'Name', 'Email', 'Phone']] + [[b['id'], 'Yatranika' if b['br'] == 'Y' else 'Tirthavali', b['tour'], b['dep'], b['ret'], b['n'], b['p']['name'], b['p']['mail'], '+91' + b['p']['mob']] for b in sorted(LIVE, key=lambda b: (b['dep'], b['id']))]))
write_csv(os.path.join(OUT, 'imp-51-all-bookings.csv'), plain([['#Booking', 'Tour', 'Departure', 'Return']] + [[b['id'], b['tour'], b['dep'], b['ret']] for b in BOOK]))
H_ = 'Namaste {{ticket.requester.first_name}},\n\n'
Z_ = '\n\n{{agent.first_name}}\nTicket {{ticket.id}}'
SR = [('Seats noted', 'We have noted your seat wish for booking {{ticket.booking}}. The final plan comes two days before the start.'), ('Jain food', 'We have noted Jain food for booking {{ticket.booking}}. Please tell the tour manager once more on the first day.'), ('Ground floor room', 'We ask the hotel for a room on the ground floor. We write to you when it is confirmed.'), ('Pick up point', 'The bus starts from our office in Jaipur. Please be there 30 minutes before.'), ('Papers for the flight', 'Please carry an Aadhaar card for everybody, also for children.'), ('Second payment received', 'Thank you, your second payment has reached us.'), ('Date change', 'We can move your booking once without a fee if you write 30 days before the start.'),
      ('Cancel free of charge', 'You can cancel free of charge until 7 days before the start.'), ('Hotel partner asked', 'We have asked the hotel. As soon as they answer, we write to you.'), ('Airline asked', 'We have asked the airline. This can take two days.'), ('Tour manager informed', 'We have called your tour manager. He comes to you now.'), ('Doctor', 'Please tell us the hotel and the room. We send a doctor. In an emergency dial 112 first.'), ('Lost bag', 'Please send us the tag number of the bag and a photo.'), ('Refund started', 'Your refund is with our accounts team. It takes up to 14 days.'), ('Refund paid', 'Your refund has left our bank today.'),
      ('GST bill', 'Your bill is attached. Please check the name and the GST number.'), ('Complaint', 'We are sorry. We ask the hotel and the tour manager and call you within two days.'), ('Forgotten thing', 'We ask the driver and the hotel. Please describe the thing and send a photo if you have one.'), ('Happy to hear', 'Thank you! We tell the tour manager.'), ('Office Jodhpur', 'You can also visit our office in Jodhpur, opposite the clock tower.')]
X['replies'] = len(SR)
write_csv(os.path.join(OUT, 'imp-51-saved-replies.csv'), plain([['#Title', 'Text']] + [[a_, H_ + b_ + Z_] for a_, b_ in SR]))

# ---------------------------------------------------------------- Thursday 24 December, fog
rf4 = random.Random(2412)
G = {'Kerala': ('Kerala', date(2026, 12, 24)), 'Himachal': ('Himachal', date(2026, 12, 24)), 'Kashi': ('Kashi and Ayodhya', date(2026, 12, 20))}
SAY = {'Kerala': ['Flight cancelled!!', 'Our flight at 6:10 is cancelled. What now?', 'We stand at the counter in Delhi. Nobody knows anything', 'Is there another flight today?', 'Kochi flight'], 'Himachal': ['Where is the bus', 'We wait in Jaipur since 4 o clock, no bus', 'Bus?', 'It is cold and the bus does not come', 'Is the tour cancelled?'], 'Kashi': ['No boat today?', 'The train back is 6 hours late', 'The guide says the train is late. Do we get a hotel?', 'Train', 'My parents are 76. They can not sit at the station all night']}
FOG, FG = [], {}
fb = lambda k: [b for b in BOOK if b['tour'] == G[k][0] and b['dep'] == G[k][1]]
for k in G:
    n = 0
    for b in fb(k):
        if rf4.random() < .88:
            n += 1
            for j in range(1 + (rf4.random() < .3)):
                x = rf4.choice(SAY[k])
                FOG.append(dict(t=rf4.randrange(0, 140), p=b['p'], sub=x, x=x, b=b, g=k, dbl=j > 0, src='Email' if j == 0 else rf4.choice(['Email', 'Phone']), br=b['br']))
    FG[k] = n
oth = [b for b in BOOK if b['dep'] <= date(2026, 12, 24) <= b['ret'] and b['tour'] not in [v[0] for v in G.values()]]
sos = [(next(b for b in oth if b['tour'] == 'Puri'), 'Question', 'My mother has fallen in the bathroom. She does not answer. Hotel Sagarika, room 12'), (next(b for b in oth if b['tour'] == 'Dwarka and Somnath'), 'Re: Seat', 'My father has pain in the chest and in the left arm. The hotel has no car')]
for b, sb, x in sos:
    FOG.append(dict(t=rf4.randrange(45, 95), p=b['p'], sub=sb, x=x, b=b, g='sos', dbl=False, src='Email', br=b['br']))
for b in rf4.sample([b for b in oth if b not in [z[0] for z in sos]], 6):
    w = rf4.choice(WORDS['Road'][1:3])
    FOG.append(dict(t=rf4.randrange(0, 140), p=b['p'], sub=w[0], x=w[1], b=b, g='road', dbl=False, src='Email', br=b['br']))
for b in rf4.sample([b for b in BOOK if date(2026, 11, 20) < b['ret'] < date(2026, 12, 20)], 5):
    FOG.append(dict(t=rf4.randrange(0, 140), p=b['p'], sub='Refund', x='When do I get my money back?', b=b, g='refund', dbl=False, src='Email', br=b['br']))
FOG.sort(key=lambda r: (r['t'], r['p']['mail']))
fr = [['#Came at', 'Source', 'Address', 'Name', 'Email', 'Subject', 'Text', 'Booking']]
for r in FOG:
    w = datetime(2026, 12, 24, 5, 40) + timedelta(minutes=r['t'])
    fr.append([f_(w), r['src'], '' if r['src'] == 'Phone' else CARE if r['br'] == 'Y' else SEVA, r['p']['name'], r['p']['mail'], r['sub'], r['x'], r['b']['id'] if r['t'] % 3 == 0 else ''])
write_csv(os.path.join(OUT, 'imp-51-24-december.csv'), plain(fr))
X['fog'], X['fog_groups'] = len(FOG), {k: (len(fb(k)), v, sum(r['g'] == k for r in FOG)) for k, v in FG.items()}
X['fog_dbl'], X['fog_rest'] = sum(r['dbl'] for r in FOG), Counter(r['g'] for r in FOG if r['g'] not in G)
X['fog_sos'] = [(f"{(datetime(2026, 12, 24, 5, 40) + timedelta(minutes=r['t'])):%H:%M}", r['p']['name'], r['sub'], r['b']['tour'], [i for i, z in enumerate(FOG) if z is r][0] + 1) for r in FOG if r['g'] == 'sos']
ex = next(t for t in MOVE if t['br'] == 'T' and t['src'] == 'Email' and t['fr'] <= CUT)
X['example'] = (ex['id'], subj(ex), ex['p']['name'])
open(os.path.join(OUT, 'A mail from the old desk.txt'), 'w', encoding='utf-8').write(f"""This is how the old desk writes to a customer. The customer answers on it, and the subject stays.

From: Tirthavali <{SEVA}>
To: {ex['p']['mail']}
Subject: Re: [#{ex['id']}] {subj(ex)}

Namaste {ex['p']['name'].split()[0]},

{ANS[ex['ph']]}.

Desk 4
Ticket {ex['id']}
""")
if __name__ == '__main__':
    for k, v in X.items():
        print(k, dict(v) if isinstance(v, Counter) else v)
    N = {'all': X['all'], 'yatranika': X['brand']['Yatranika'], 'tirthavali': X['brand']['Tirthavali'], 'road': X['road_all'], 'road median': X['road_med'], 'night': X['road_shift']['Night'][1], 'night tickets': X['road_shift']['Night'][0], 'early': X['road_shift']['Early'][1], 'late': X['road_shift']['Late'][1], 'in 30 minutes': f"**{X['road_30']}** of {X['road']:,}", 'others': X['rest_med'], 'refunds': X['refunds'], 'refund days': f"{X['refund_days']} days", 'phone y': f"{X['phone']['Y']} of 100", 'phone t': f"{X['phone']['T']} of 100", 'open 10': X['unfinished_10'], 'open 15': X['unfinished_15'],
         'living 10': f"{X['u10_kind']['real']} living, {X['u10_kind']['spam']} spam, {X['u10_kind']['double']} twice", 'over 10': f"{X['u10_kind']['over']} over", 'living 15': f"{X['move']} living**, {X['u15_kind']['spam']} spam, {X['u15_kind']['double']} twice, {X['u15_kind']['over']} over", 'since': f"{X['gone_since']} are done and {X['new_since']} are new", 'status': f"Open {X['move_status']['Open']}, Replied {X['move_status']['Pending']}, Waiting for Partner {X['move_status']['Waiting on Third Party']}", 'brands': f"{X['move_brand']['Yatranika']}, {X['move_brand']['Tirthavali']}", 'where': f"{X['move_phase']['On the road']}, {X['move_phase']['Before']}, {X['move_phase']['After']}", 'red': f"**{X['move_road_open']}.", 'messages': X['move_msgs'], 'finished': X['fin'], 'by column': X['by_column'], 'by mail': X['by_mail'], 'stay': X['stay'], 'bookings': X['still'], 'addresses': X['still_mails'], 'strangers': f"{X['move_strangers']} people", 'refund promise': f"Refund {X['refund_open']}", 'road promise': f"On the road {X['road_by_person']}", 'fog': X['fog'], 'fog kerala': f"Kerala {X['fog_groups']['Kerala'][2]}", 'fog himachal': f"Himachal {X['fog_groups']['Himachal'][2]}", 'fog kashi': f"Kashi and Ayodhya {X['fog_groups']['Kashi'][2]}", 'sos 1': f"line {X['fog_sos'][0][4]}, {X['fog_sos'][0][0].lstrip('0')}, {X['fog_sos'][0][1]}", 'sos 2': f"ine {X['fog_sos'][1][4]}, {X['fog_sos'][1][0].lstrip('0')}, {X['fog_sos'][1][1]}", 'twice': f"{X['fog_dbl']} who wrote twice"}
    assert X['fog'] - sum(v[2] for v in X['fog_groups'].values()) == 13 and X['example'][0] == 21249 and X['other_trip'][0][0] == 21309
    check_notes(('imp-51-yatranika-coach-notes.md', N), ('imp-51-yatranika-client-pack.md', {'all': X['all'], 'people on the road': X['road_people'], 'texts': X['replies'], 'team': 'Fourteen'}))
