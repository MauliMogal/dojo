"""Build the client file and the expected numbers for GR-W, the White Belt grading: Ambuvahini Water Purifiers.

All companies, people, GSTINs and figures are fictional practice data. Mobile numbers start with 5, so they can't be real.
Run: python3 gr-w-build.py            (writes files/ and prints the expected numbers)
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'scripts'))
from caselib import *  # noqa: E402,F403

OUT = outdir()
X = {}
G = {'ambuvahini': gstin('27', 'BWKPA3370E'), 'nirvaha': gstin('24', 'AAGCN6158T'), 'satpura': gstin('27', 'ACLFS2294R'), 'betwa': gstin('23', 'AAKCB7713N')}
RATE = 18  # one GST rate for everything in this case (practice value)
ITEMS = {  # name: (stock item?, buy, sell before GST)
    'Home RO Purifier 8 L': (True, 6000, 9000), 'Yearly Filter Kit': (True, 800, 1400), 'RO Membrane 80 GPD': (True, 900, 1600),
    'Installation': (False, 0, 500), 'Service Visit': (False, 0, 350),
}
P, K, M, I, V = ITEMS
gross = lambda n: D(n) * (100 + RATE) / 100
L, S, W = Ledger(), Stock(), 'Shop'
OPEN = {'Bank of Maharashtra': 320000, 'Cash': 8000, 'Security Deposit': 60000, 'Service Bike': 45000}
L.post(day('Mon 30 Nov 2026'), 'Opening', [*OPEN.items(), ('Capital: Sanjay Wankhede', -sum(OPEN.values()))])
X['capital'] = D(sum(OPEN.values()))
SUP = 'Nirvaha Filtration Pvt Ltd'
TUE, WED, THU, FRI, SATD = [day(x) for x in ('Tue 1 Dec 2026', 'Wed 2 Dec 2026', 'Thu 3 Dec 2026', 'Fri 4 Dec 2026', 'Sat 5 Dec 2026')]


def buy(d, name, lines, sign=1):
    n = sum(q * ITEMS[i][1] for i, q in lines.items())
    tax = gst_split(n, RATE, True)['IGST']
    for i, q in lines.items():
        S.add(i, W, q, ITEMS[i][1]) if sign > 0 else S.issue(i, W, q)
    L.post(d, name, [('Stock In Hand', sign * n), ('Input Tax IGST', sign * tax), ('Creditors', -sign * (n + tax), SUP)])
    return {'net': D(n), 'igst': tax, 'total': n + tax}


def sell(d, name, cust, lines, inter, sign=1):
    n = sum(q * ITEMS[i][2] for i, q in lines.items())
    cost = sum((S.add(i, W, q, ITEMS[i][1]) if sign < 0 else S.issue(i, W, q)) for i, q in lines.items() if ITEMS[i][0])
    tax = gst_split(n, RATE, inter)
    tot = n + sum(tax.values())
    svc = sum(q * ITEMS[i][2] for i, q in lines.items() if not ITEMS[i][0])
    L.post(d, name, [('Debtors', sign * tot, cust), ('Sales', -sign * (n - svc)), ('Service', -sign * svc)] + [(f'Output Tax {k}', -sign * v) for k, v in tax.items()]
           + [('Cost of Goods Sold', sign * cost), ('Stock In Hand', -sign * cost)])
    return {'net': D(n), **tax, 'total': tot}


def receive(d, cust, amt, acc='Bank of Maharashtra'):
    L.post(d, f'Receipt {cust}', [(acc, amt), ('Debtors', -amt, cust)])


X['bill'] = buy(TUE, 'NF/882', {P: 12, K: 20, M: 6})
X['debit_note'] = buy(WED, 'Return', {P: 1}, -1)
VID, SATP, BET = 'Vidnyan Study Centre', 'Satpura Homestays LLP', 'Betwa Clinics Pvt Ltd'
X['vidnyan'] = sell(WED, 'SI 1', VID, {P: 1, I: 1}, False)
receive(WED, VID, X['vidnyan']['total'])
receive(THU, SATP, 20000)
X['satpura'] = sell(FRI, 'SI 2', SATP, {P: 4, I: 4}, False)
X['betwa'] = sell(FRI, 'SI 3', BET, {P: 2, K: 2}, True)
X['satpura_balance'] = X['satpura']['total'] - 20000
receive(SATD, SATP, X['satpura_balance'])
X['price_text'] = {'purifier with GST': gross(9000), 'installation with GST': gross(500)}


def snap(asof):
    tb = L.tb(asof)
    inc = -(tb.get('Sales', 0) + tb.get('Service', 0))
    assert tb['Stock In Hand'] == S.value()
    return {'tb': tb, 'tb_total': L.tb_total(asof), 'income': inc, 'profit': inc - tb['Cost of Goods Sold'] - tb.get('Utility Expenses', 0), 'ar': L.party('Debtors', asof), 'ap': L.party('Creditors', asof),
            'qty': {i: S.qty(i) for i in (P, K, M)}}


X['week1'] = snap(SATD)
END = day('Wed 9 Dec 2026')
X['credit_note'] = sell(day('Mon 7 Dec 2026'), 'CN', BET, {K: 1}, True, -1)
X['owed_supplier'] = X['bill']['total'] - X['debit_note']['total']
L.post(day('Tue 8 Dec 2026'), 'Electricity', [('Utility Expenses', 2400), ('Bank of Maharashtra', -2400)])
X['end'] = snap(END)
X['gst_output'] = -sum(v for k, v in X['end']['tb'].items() if k.startswith('Output'))
X['gst_input'] = sum(v for k, v in X['end']['tb'].items() if k.startswith('Input'))
X['gstins'] = G

open(os.path.join(OUT, 'Mail from Sanjay.txt'), 'w', encoding='utf-8').write(f"""From: Sanjay Wankhede
To: Frappe onboarding
Sub: details as asked
Date: Thu, 26 Nov 2026, 9:47 pm

Sir namaste,
As told on phone sending you details. Please adjust if some mistake, typing from mobile.

Shop: Ambuvahini Water Purifiers, 14 Wardha Road, Nagpur 440015. My GST {G['ambuvahini']}
We take goods from Nirvaha Filtration Pvt Ltd Ahmedabad ({G['nirvaha']}). 30 days credit.

Price list
- Home RO 8 ltr ... 10,620 all inclusive (buying 6000 + GST)
- filter kit yearly ... 1400 + GST (buying 800)
- RO membrane 80 ... 1600 + GST (buying 900)
- filtr kit ... 1,400
- installation ... Rs 590 all inclusive
- service visit ... 350 + GST

Parties
1. Satpura Homestays LLP, Nagpur, GST {G['satpura']}, some advance, rest after installation
2. Betwa Clinics, Bhopal, GST {G['betwa']}, 15 days
3. Vidnyan Study Centre, near my shop, no GST, pays same day
other people walk in

3 people: me, my wife Shubhangi does billing, technician Pawan goes on bike.
All items 18% GST only (my CA told).
We start from 1 December tuesday. First stock is coming same day.

Regards
Sanjay
55119 80342
""")

if __name__ == '__main__':
    show(X)
    n = {'capital': X['capital'], 'owed': X['owed_supplier'], 'sat bal': X['satpura_balance'], 'out': X['gst_output'], 'in': X['gst_input']}
    for k in ('bill', 'debit_note', 'vidnyan', 'satpura', 'betwa', 'credit_note'):
        n.update({f'{k} net': X[k]['net'], f'{k} total': X[k]['total']})
    for k in ('week1', 'end'):
        n.update({f'{k} tb': X[k]['tb_total'], f'{k} profit': X[k]['profit'], f'{k} income': X[k]['income'], **{f'{k} {a}': abs(v) for a, v in X[k]['tb'].items()}})
    n.update({f'gstin {k}': v for k, v in G.items()})
    check_notes(('gr-w-coach-notes.md', n), ('gr-w-client-pack.md', {}))
