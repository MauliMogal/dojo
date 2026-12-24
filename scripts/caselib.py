"""Shared helpers for the Dojo case build scripts.

Every case has its own `<id>-build.py`. It makes the client's files and computes
every expected number. This file holds the parts they share:
GSTINs with real check digits, weekday checks, a double-entry ledger that posts
the way ERPNext does, FIFO stock, Indian number format, and file helpers.
All data made with it is fictional practice data.
"""
import csv
import json
import os
import re
import sys
from collections import defaultdict
from datetime import date, datetime
from decimal import ROUND_HALF_EVEN, Decimal

CH = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'
D = lambda x: Decimal(str(x))


# ------------------------------------------------------------------ GSTIN
def gst_check(first14):
    total = 0
    for i, c in enumerate(first14):
        p = CH.index(c) * (1 if i % 2 == 0 else 2)
        total += p // 36 + p % 36
    return CH[(36 - total % 36) % 36]


def gstin(state, pan, entity='1'):
    assert re.fullmatch(r'[A-Z]{5}\d{4}[A-Z]', pan), pan
    s = f'{state}{pan}{entity}Z'
    return s + gst_check(s)


def valid_gstin(g):
    return len(g) == 15 and all(c in CH for c in g) and gst_check(g[:14]) == g[14]


def swap(g, i):
    """Swap two neighbours, the way a person mistypes. The check digit then fails."""
    out = g[:i] + g[i + 1] + g[i] + g[i + 2:]
    assert out != g and not valid_gstin(out)
    return out


# ------------------------------------------------------------------ dates
def day(text):
    """day('Mon 23 Nov 2026') -> date. Fails if the weekday is wrong or the date is not in the past."""
    d = datetime.strptime(text, '%a %d %b %Y').date()
    assert d.strftime('%a') == text[:3], f'{text}: that day is a {d:%a}'
    assert d < date(2026, 12, 25), f'{text}: story dates must be in the past'
    return d


# ------------------------------------------------------------------ numbers
def money(x):
    return D(x).quantize(Decimal('0.01'), rounding=ROUND_HALF_EVEN)


def inr(x):
    """1234567.5 -> 12,34,567.50 and 1234567 -> 12,34,567 (Indian commas)."""
    x = D(x)
    neg, x = x < 0, abs(x)
    whole, frac = divmod(money(x), 1)
    s = str(int(whole))
    if len(s) > 3:
        head, tail = s[:-3], s[-3:]
        parts = []
        while head:
            parts.insert(0, head[-2:])
            head = head[:-2]
        s = ','.join(parts) + ',' + tail
    if frac:
        s += f'.{int(frac * 100):02d}'
    return ('-' if neg else '') + s


def gst_split(net, rate, inter):
    """Tax on one net amount. In-state gives CGST and SGST, out-of-state gives IGST."""
    if inter:
        return {'IGST': money(D(net) * D(rate) / 100)}
    half = money(D(net) * D(rate) / 200)
    return {'CGST': half, 'SGST': half}


# ------------------------------------------------------------------ ledger
class Ledger:
    """Double entry. Debit is plus, credit is minus. Every posting must balance."""

    def __init__(self):
        self.rows = []  # (date, voucher, account, party, amount)

    def post(self, d, voucher, lines):
        total = sum(money(l[1]) for l in lines)
        assert total == 0, f'{voucher} does not balance: {total}'
        for l in lines:
            acct, amt = l[0], money(l[1])
            party = l[2] if len(l) > 2 else None
            if amt:
                self.rows.append((d, voucher, acct, party, amt))

    def tb(self, asof):
        t = defaultdict(Decimal)
        for d, _, a, _, amt in self.rows:
            if d <= asof:
                t[a] += amt
        assert sum(t.values()) == 0
        return {a: v for a, v in t.items() if v}

    def tb_total(self, asof):
        return sum(v for v in self.tb(asof).values() if v > 0)

    def balance(self, account, asof):
        return self.tb(asof).get(account, Decimal(0))

    def party(self, account, asof):
        t = defaultdict(Decimal)
        for d, _, a, p, amt in self.rows:
            if a == account and d <= asof:
                t[p] += amt
        return {p: v for p, v in t.items() if v}

    def move(self, account, start, end):
        return sum((amt for d, _, a, _, amt in self.rows if a == account and start <= d <= end), Decimal(0))


# ------------------------------------------------------------------ stock, FIFO per warehouse
class Stock:
    def __init__(self):
        self.q = defaultdict(list)  # (item, warehouse) -> [[qty, rate], ...]

    def add(self, item, wh, qty, rate):
        self.q[item, wh].append([D(qty), D(rate)])
        return D(qty) * D(rate)

    def take(self, item, wh, qty):
        """Remove qty, oldest first. Returns [(qty, rate), ...]. Fails on negative stock."""
        need, out, q = D(qty), [], self.q[item, wh]
        assert sum(l[0] for l in q) >= need, f'not enough {item} in {wh}'
        while need:
            t = min(need, q[0][0])
            out.append((t, q[0][1]))
            q[0][0] -= t
            need -= t
            if not q[0][0]:
                q.pop(0)
        return out

    def issue(self, item, wh, qty):
        return sum(a * b for a, b in self.take(item, wh, qty))

    def move(self, item, src, dst, qty):
        for a, b in self.take(item, src, qty):
            self.q[item, dst].append([a, b])

    def qty(self, item, wh=None):
        return sum(l[0] for (i, w), q in self.q.items() if i == item and wh in (None, w) for l in q)

    def value(self, wh=None):
        return sum(l[0] * l[1] for (i, w), q in self.q.items() if wh in (None, w) for l in q)


# ------------------------------------------------------------------ files
def outdir():
    """files/ next to the build script, or the folder given on the command line."""
    here = os.path.dirname(os.path.abspath(sys.argv[0]))
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, 'files')
    os.makedirs(out, exist_ok=True)
    return out


def write_csv(path, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        csv.writer(f).writerows(rows)


def autosize(ws, start=1, cap=46):
    from openpyxl.utils import get_column_letter
    for i, col in enumerate(ws.iter_cols(min_row=start), 1):
        w = max((len(str(c.value)) for c in col if c.value is not None), default=0)
        ws.column_dimensions[get_column_letter(i)].width = min(max(9, w + 2), cap)


def show(expected):
    print(json.dumps(expected, indent=1, default=lambda o: inr(o) if isinstance(o, Decimal) else str(o)))


def check_notes(*pairs):
    """check_notes((path, [numbers])): every expected number must appear in the notes, Indian commas."""
    here = os.path.dirname(os.path.abspath(sys.argv[0]))
    missing = []
    for name, numbers in pairs:
        p = os.path.join(here, name)
        if not os.path.exists(p):
            print(f'(no {name} yet)')
            continue
        text = open(p, encoding='utf-8').read()
        assert '\u2014' not in text, f'{name} has an em dash'
        for label, n in numbers.items():
            s = n if isinstance(n, str) else inr(n)
            if not re.search(r'(?<![\d,.])' + re.escape(s) + r'(?![\d]|,\d|\.\d)', text):
                missing.append(f'{name}: {label} = {s}')
    if missing:
        print('MISSING FROM NOTES:\n ' + '\n '.join(missing))
        sys.exit(1)
    print('notes match the computed numbers')
