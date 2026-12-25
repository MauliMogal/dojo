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


WEST = False  # True: 1,234,567 instead of 12,34,567


def western():
    global WEST
    WEST = True


def inr(x):
    """1234567.5 -> 12,34,567.50 and 1234567 -> 12,34,567 (Indian commas)."""
    x = D(x)
    neg, x = x < 0, abs(x)
    whole, frac = divmod(money(x), 1)
    s = str(int(whole))
    if WEST:
        s = f'{int(whole):,}'
    elif len(s) > 3:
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


# ------------------------------------------------------------------ a trading company's books
class Books:
    """Ledger plus FIFO stock, posted the way ERPNext does with perpetual inventory.

    gst: item -> GST %, or a function of (item, rate) when the GST depends on the price. Items not in `stock_items` are services (no stock, no cost).
    Lines are (item, qty, rate) or (item, qty, rate, warehouse).
    """

    def __init__(self, gst, stock_items=None, warehouse='Stores', income='Sales', expense=None):
        self.L, self.S = Ledger(), Stock()
        self.gst, self.wh, self.income = gst, warehouse, income
        self.stock_items = set(gst if stock_items is None else stock_items)
        self.expense = expense or {}  # service item -> expense account when bought

    def opening_stock(self, d, name, lines, against='Temporary Opening'):
        v = sum(self.S.add(l[0], l[3] if len(l) > 3 else self.wh, l[1], l[2]) for l in lines)
        self.L.post(d, name, [('Stock In Hand', v), (against, -v)])
        return v

    def _totals(self, lines, inter):
        net, by = D(0), {}
        for l in lines:
            a = D(l[1]) * D(l[2])
            r = self.gst(l[0], D(l[2])) if callable(self.gst) else self.gst[l[0]]
            net += a
            by[r] = by.get(r, D(0)) + a
        tax = {}
        for r, a in by.items():
            for k, v in gst_split(a, r, inter).items():
                tax[k] = tax.get(k, D(0)) + v
        return net, {k: v for k, v in tax.items() if v}

    def _whole(self, name, total):
        assert total == int(total), f'{name}: total {total} is not whole rupees'

    def buy(self, d, name, supplier, lines, inter=False, ret=False, credit=True):
        sign = -1 if ret else 1
        net, tax = self._totals(lines, inter)
        if not credit:
            net, tax = net, {}
        total = net + sum(tax.values())
        self._whole(name, total)
        post = [('Creditors', -sign * total, supplier)] + [(f'Input Tax {k}', sign * v) for k, v in tax.items()]
        for l in lines:
            item, q, r, wh = l[0], l[1], l[2], l[3] if len(l) > 3 else self.wh
            a = D(q) * D(r)
            if item in self.stock_items:
                if ret:
                    assert self.S.issue(item, wh, q) == a, f'{name}: return at another rate'
                else:
                    self.S.add(item, wh, q, r)
                post.append(('Stock In Hand', sign * a))
            else:
                post.append((self.expense[item], sign * a))
        self.L.post(d, name, post)
        return {'net': net, **tax, 'gst': sum(tax.values()), 'total': total}

    def sell(self, d, name, customer, lines, inter=False, ret=False, cost_rate=None):
        """ret=True needs cost_rate: item -> value per unit when it comes back into stock."""
        sign = -1 if ret else 1
        net, tax = self._totals(lines, inter)
        total = net + sum(tax.values())
        self._whole(name, total)
        cost = D(0)
        for l in lines:
            item, q, wh = l[0], l[1], l[3] if len(l) > 3 else self.wh
            if item in self.stock_items:
                cost += self.S.add(item, wh, q, cost_rate[item]) if ret else self.S.issue(item, wh, q)
        self.L.post(d, name, [('Debtors', sign * total, customer), (self.income, -sign * net)]
                    + [(f'Output Tax {k}', -sign * v) for k, v in tax.items()]
                    + [('Cost of Goods Sold', sign * cost), ('Stock In Hand', -sign * cost)])
        return {'net': net, **tax, 'gst': sum(tax.values()), 'total': total, 'cost': cost}

    def receive(self, d, customer, amount, account):
        self.L.post(d, f'Receipt {customer}', [(account, amount), ('Debtors', -D(amount), customer)])

    def pay(self, d, supplier, amount, account):
        self.L.post(d, f'Payment {supplier}', [('Creditors', amount, supplier), (account, -D(amount))])

    def journal(self, d, name, lines):
        self.L.post(d, name, lines)

    def adjust(self, d, item, qty, wh=None, against='Stock Adjustment'):
        """Stock Reconciliation: qty is the change (minus for missing)."""
        assert qty < 0, 'only shortages here'
        v = self.S.issue(item, wh or self.wh, -qty)
        self.L.post(d, 'Stock Reconciliation', [(against, v), ('Stock In Hand', -v)])
        return v

    def snap(self, asof):
        """Trial balance and the usual answers, as on a date. Call it right after the last posting of that day."""
        tb = self.L.tb(asof)
        assert tb.get('Stock In Hand', D(0)) == self.S.value(), 'stock ledger and books differ'
        return {'tb': tb, 'total': self.L.tb_total(asof), 'ar': self.L.party('Debtors', asof), 'ap': self.L.party('Creditors', asof),
                'debtors': tb.get('Debtors', D(0)), 'creditors': -tb.get('Creditors', D(0)), 'stock': self.S.value()}

# ------------------------------------------------------------------ a whole client story, document by document
STATES = {'Jammu and Kashmir': '01', 'Himachal Pradesh': '02', 'Punjab': '03', 'Chandigarh': '04', 'Uttarakhand': '05', 'Haryana': '06', 'Delhi': '07', 'Rajasthan': '08',
          'Uttar Pradesh': '09', 'Bihar': '10', 'Assam': '18', 'West Bengal': '19', 'Jharkhand': '20', 'Odisha': '21', 'Chhattisgarh': '22', 'Madhya Pradesh': '23', 'Gujarat': '24',
          'Dadra and Nagar Haveli and Daman and Diu': '26', 'Maharashtra': '27', 'Karnataka': '29', 'Goa': '30', 'Kerala': '32', 'Tamil Nadu': '33', 'Puducherry': '34', 'Telangana': '36', 'Andhra Pradesh': '37'}


def item(name, hsn=None, gst=18, uom='Nos', stock=True, price=None, **kw):
    """One item. gst: a rate, or a function of the price per unit. kw: group, expense, income, uoms, batch, dims."""
    return dict(name=name, hsn=hsn, gst=gst, uom=uom, stock=stock, price=price, **kw)


def party(kind, state, city, pin, pan=None, **kw):
    """kind 'C' customer or 'S' supplier. cat='Overseas' has no GST. A supplier without PAN is unregistered: no tax on the bill."""
    return dict(kind=kind, state=state, city=city, pin=pin, gstin=gstin(STATES[state], pan) if pan else None, pan=pan, **kw)


class Firm:
    """A client's books, posted the way ERPNext does: perpetual inventory, FIFO per warehouse (or per batch), GST by place, rounding to the rupee.

    Every document is also kept in `ops`, so that a test site can enter the same story and compare.
    A line is (item, qty, rate) or (item, qty, rate, {'wh', 'batch', 'cc', 'project', 'acct'}).
    """

    def __init__(self, name, abbr, state, city, pin, address, items, parties, accounts=None, pan=None, wh='Stores', whs=(), income='Sales', tax=None, rounding=True):
        self.name, self.abbr, self.state, self.city, self.pin, self.address = name, abbr, state, city, pin, address
        self.gstin = gstin(STATES[state], pan) if pan else None
        self.items, self.parties, self.accounts = items, parties, accounts or {}
        self.wh, self.whs, self.income, self.tax, self.rounding = wh, list(whs), income, tax, rounding
        self.L, self.q, self.ops, self.doc, self.dims, self.stock_day = Ledger(), defaultdict(list), [], {}, [], None

    # -------- helpers
    def _op(self, op, **kw):
        self.ops.append(dict(op=op, **kw))

    def _post(self, d, name, lines):
        """lines: (account, amount, party or None, dims or None)"""
        self.L.post(d, name, [l[:3] for l in lines])
        self.dims += [(d, name, l[0], money(l[1]), l[3]) for l in lines if len(l) > 3 and l[3]]

    def inter(self, p):
        return self.parties[p]['state'] != self.state

    def _tax(self, p, lines, buying, tax=True):
        by, net = {}, D(0)
        for l in lines:
            a, g = money(D(l[1]) * D(l[2])), self.items[l[0]]['gst']
            r = g(D(l[2])) if callable(g) else g
            net += a
            by[r] = by.get(r, D(0)) + a
        q = self.parties[p]
        if self.tax:
            return net, self.tax(by, q, buying)
        if not tax or not self.gstin or q.get('cat') in ('Overseas', 'SEZ') or (buying and not q['gstin']):
            return net, {}
        out = {}
        for r, a in by.items():
            for k, v in gst_split(a, r or 0, self.inter(p)).items():
                k = ('Input Tax ' if buying else 'Output Tax ') + k
                out[k] = out.get(k, D(0)) + v
        return net, {k: v for k, v in out.items() if v}

    def _round(self, name, total):
        if getattr(self, 'cents', False):  # currencies that are not rounded to the whole unit
            return total, D(0)
        whole = total.quantize(Decimal(1), rounding=ROUND_HALF_EVEN)
        assert abs(total - whole) != D('0.5'), f'{name}: ends on 50 paise, change the numbers'
        assert self.rounding or whole == total, f'{name}: {total} is not whole'
        return whole, whole - total

    def _add(self, it, wh, qty, rate, batch=None):
        self.q[it, wh, batch].append([D(qty), D(rate)])
        return D(qty) * D(rate)

    def _take(self, it, wh, qty, batch=None, rate=None):
        q, need, v = self.q[it, wh, batch], D(qty), D(0)
        assert sum(l[0] for l in q) >= need, f'not enough {it} {batch or ""} in {wh}: {sum(l[0] for l in q)} of {need}'
        if rate is not None:  # a return to the supplier leaves at its own rate
            for l in [l for l in q if l[1] == D(rate)]:
                t = min(need, l[0])
                l[0] -= t
                need -= t
                v += t * l[1]
            assert not need, f'{it}: not enough left at {rate}'
        out = []
        while need:
            while not q[0][0]:
                q.pop(0)
            t = min(need, q[0][0])
            q[0][0] -= t
            need -= t
            v += t * q[0][1]
            out.append((t, q[0][1]))
        self.q[it, wh, batch] = [l for l in q if l[0]]
        self.last = out
        return v

    @staticmethod
    def _o(l):
        return l[3] if len(l) > 3 else {}

    @staticmethod
    def _dim(o):
        return {k: o[k] for k in ('cc', 'project') if k in o} or None

    # -------- opening
    def open_bills(self, kind, rows):
        """kind 'C' or 'S'. rows: (date, bill number, party, amount[, credit days])"""
        for r in rows:
            sign = 1 if kind == 'C' else -1
            self._post(r[0], f'Opening {r[1]}', [('Debtors' if kind == 'C' else 'Creditors', sign * D(r[3]), r[2]), ('Temporary Opening', -sign * D(r[3]))])
            self.doc[r[1]] = dict(party=r[2], total=D(r[3]))
        self._op('open_bills', kind=kind, rows=rows)

    def open_stock(self, d, lines):
        """lines: (item, qty, rate[, {'wh', 'batch'}])"""
        v = sum(self._add(l[0], self._o(l).get('wh', self.wh), l[1], l[2], self._o(l).get('batch')) for l in lines)
        self._post(d, 'Opening stock', [('Stock In Hand', v), ('Temporary Opening', -v)])
        self._op('open_stock', d=d, lines=lines)
        return money(v)

    def open_rest(self, d, lines, plug=None):
        """The opening journal. `plug` is the account that takes the difference. Returns its amount (credit is minus)."""
        left = self.L.balance('Temporary Opening', d)
        lines = [tuple(l) for l in lines]
        rest = sum(money(l[1]) for l in lines)
        if plug:
            v = left - rest
            lines.append((plug, v))
        else:
            v = None
        self._post(d, 'Opening journal', lines + [('Temporary Opening', -sum(money(l[1]) for l in lines))])
        self._op('open_rest', d=d, lines=lines + [('Temporary Opening', -sum(money(l[1]) for l in lines))])
        assert not self.L.balance('Temporary Opening', d), self.L.balance('Temporary Opening', d)
        return v

    # -------- buying and selling
    def sell(self, d, name, cust, lines, ret=None, stock=True, tax=True, incl=False, pay=None, **kw):
        """ret: name of the bill that comes back. incl: prices have the GST inside. pay: account, when paid on the spot (POS)."""
        sign, orig = (-1, self.doc[ret]) if ret else (1, None)
        given = lines
        if incl:
            lines = [(l[0], l[1], money(D(l[1]) * D(l[2]) * 100 / (100 + self._gst(l))) / D(l[1]), *l[3:]) for l in lines]
        net, taxes = self._tax(cust, lines, False, tax)
        total, rnd = self._round(name, net + sum(taxes.values()))
        post, cost, avg = [('Debtors', sign * total, cust)], D(0), {}
        for l in lines:
            o, it = self._o(l), self.items[l[0]]
            post.append((o.get('acct') or it.get('income') or self.income, -sign * money(D(l[1]) * D(l[2])), None, self._dim(o)))
            if it['stock'] and stock:
                wh = o.get('wh', self.wh)
                if ret:
                    c = D(l[1]) * orig['avg'][l[0], o.get('batch')]
                    self._add(l[0], wh, l[1], orig['avg'][l[0], o.get('batch')], o.get('batch'))
                else:
                    c = self._take(l[0], wh, l[1], o.get('batch'))
                    avg[l[0], o.get('batch')] = c / D(l[1])
                cost += c
                post += [('Cost of Goods Sold', sign * money(c), None, self._dim(o)), ('Stock In Hand', -sign * money(c))]
        post += [(k, -sign * v) for k, v in taxes.items()] + ([('Round Off', -sign * rnd)] if rnd else [])
        self._post(d, name, post)
        self.doc[name] = dict(party=cust, net=net, tax=taxes, gst=sum(taxes.values()), total=total, cost=money(cost), avg=avg, date=d, round=rnd)
        self._op('sell', d=d, name=name, party=cust, lines=given, ret=ret, stock=stock, tax=tax, incl=incl, pay=pay, total=total, kw=kw)
        if pay:
            split = pay if isinstance(pay, list) else [(pay, total)]  # one account, or [(account, amount)]
            assert sum(D(x[1]) for x in split) == total, (name, total, split)
            self._post(d, name + ' paid', [(a, sign * D(v)) for a, v in split] + [('Debtors', -sign * total, cust)])
        return self.doc[name]

    def _gst(self, l):
        g = self.items[l[0]]['gst']
        return D(g(D(l[2])) if callable(g) else g)

    def buy(self, d, name, supp, lines, ret=None, tds=None, tax=True, stock=True, **kw):
        """tds: (account, amount) kept back from the supplier. name is the supplier's bill number."""
        sign, orig = (-1, self.doc[ret]) if ret else (1, None)
        inel = {}  # items whose GST can't be claimed: the tax becomes part of the cost
        for i, l in enumerate(lines):
            if self.items[l[0]].get('inel') and tax and self.gstin and self.parties[supp]['gstin']:
                inel[i] = sum(self._tax(supp, [l], True)[1].values())
        net, taxes = self._tax(supp, [l for i, l in enumerate(lines) if i not in inel], True, tax)
        net += sum(money(D(lines[i][1]) * D(lines[i][2])) for i in inel)
        total, rnd = self._round(name, net + sum(taxes.values()) + sum(inel.values()))
        t = D(tds[1]) if tds else D(0)
        post = [('Creditors', -sign * (total - t), supp)] + ([(tds[0], -sign * t)] if tds else [])
        for i, l in enumerate(lines):
            o, it, a = self._o(l), self.items[l[0]], money(D(l[1]) * D(l[2])) + inel.get(i, 0)
            if it['stock'] and stock:
                wh = o.get('wh', self.wh)
                if ret:
                    assert money(self._take(l[0], wh, l[1], o.get('batch'), a / D(l[1]) if i in inel else l[2])) == a
                else:
                    self._add(l[0], wh, l[1], a / D(l[1]) if i in inel else l[2], o.get('batch'))
                post.append(('Stock In Hand', sign * a))
            else:
                post.append((o.get('acct') or it['expense'], sign * a, None, self._dim(o)))
        post += [(k, sign * v) for k, v in taxes.items()] + ([('Round Off', sign * rnd)] if rnd else [])
        self._post(d, name, post)
        self.doc[name] = dict(party=supp, net=net, tax=taxes, gst=sum(taxes.values()), inel=sum(inel.values()), total=total, pay=total - t, tds=t, date=d, round=rnd)
        self._op('buy', d=d, name=name, party=supp, lines=lines, ret=ret, tds=tds, tax=tax, stock=stock, total=total, kw=kw)
        return self.doc[name]

    # -------- money
    def receive(self, d, cust, amount, account, refs=None, ded=()):
        """refs: [(bill, amount)]. ded: [(account, amount[, {'cc', 'project'}])] that the customer kept back."""
        full = D(amount) + sum(D(x[1]) for x in ded)
        self._post(d, f'Receipt {cust}', [(account, amount)] + [(x[0], x[1], None, x[2]) if len(x) > 2 else (x[0], x[1]) for x in ded] + [('Debtors', -full, cust)])
        self._op('receive', d=d, party=cust, amount=D(amount), account=account, refs=refs, ded=ded)

    def pay(self, d, supp, amount, account, refs=None):
        self._post(d, f'Payment {supp}', [('Creditors', amount, supp), (account, -D(amount))])
        self._op('pay', d=d, party=supp, amount=D(amount), account=account, refs=refs)

    def journal(self, d, name, lines, **kw):
        """lines: (account, amount[, party[, {'cc', 'project'}]])"""
        self._post(d, name, lines)
        self._op('journal', d=d, name=name, lines=lines, kw=kw)

    # -------- stock
    def move(self, d, lines, src, dst):
        """lines: (item, qty[, batch])"""
        for l in lines:
            b = l[2] if len(l) > 2 else None
            v = self._take(l[0], src, l[1], b)
            self.q[l[0], dst, b].append([D(l[1]), v / D(l[1])])  # arrives as one lot at the average cost, like on the site
        self._op('move', d=d, lines=lines, src=src, dst=dst)

    def issue(self, d, lines, account, wh=None, name='Material Issue', dim=None):
        """Goods used up or lost. lines: (item, qty[, batch])"""
        v = D(0)
        for l in lines:
            v += self._take(l[0], wh or self.wh, l[1], l[2] if len(l) > 2 else None)
        self._post(d, name, [(account, money(v), None, dim), ('Stock In Hand', -money(v))])
        self._op('issue', d=d, lines=lines, account=account, wh=wh or self.wh, dim=dim)
        return money(v)

    def found(self, d, it, qty, rate, account='Stock Adjustment', wh=None, batch=None):
        """More on the shelf than in the books."""
        v = self._add(it, wh or self.wh, qty, rate, batch)
        self._post(d, 'Stock found', [('Stock In Hand', v), (account, -v)])
        self._op('found', d=d, item=it, qty=qty, rate=rate, account=account, wh=wh or self.wh, batch=batch)
        return money(v)

    def make(self, d, name, fg, qty, rm, wh=None, src=None, extra=(), scrap=(), batch=None):
        """One production entry. rm: (item, qty[, batch]). extra: (account, amount) added to the cost. scrap: (item, qty, rate[, wh])."""
        wh, src = wh or self.wh, src or self.wh
        c = sum((self._take(r[0], src, r[1], r[2] if len(r) > 2 else None) for r in rm), D(0))
        x = sum((D(e[1]) for e in extra), D(0))
        s = sum((self._add(r[0], r[3] if len(r) > 3 else wh, r[1], r[2]) for r in scrap), D(0))
        v = c + x - s
        self._add(fg, wh, qty, v / D(qty), batch)
        if x:
            self._post(d, name, [('Stock In Hand', x)] + [(e[0], -D(e[1])) for e in extra])
        self._op('make', d=d, name=name, fg=fg, qty=qty, rm=rm, wh=wh, src=src, extra=extra, scrap=scrap, batch=batch)
        return dict(cost=money(v), rate=v / D(qty), rm=money(c), extra=x, scrap=money(s))

    def custom(self, kind, d, lines=(), **kw):
        """Anything else: the ledger lines here, the way to enter it in the site test."""
        if lines:
            self._post(d, kind, lines)
        self._op('custom', kind=kind, d=d, lines=lines, kw=kw)

    # -------- answers
    def qty(self, it, wh=None, batch=None):
        return sum((l[0] for (i, w, b), q in self.q.items() if i == it and wh in (None, w) and batch in (None, b) for l in q), D(0))

    def value(self, wh=None, it=None):
        return money(sum((l[0] * l[1] for (i, w, b), q in self.q.items() if wh in (None, w) and it in (None, i) for l in q), D(0)))

    def by(self, dim, start, end, accounts=None):
        """Profit and loss lines by cost centre or project: {value: {account: amount}} (income is minus)."""
        out = defaultdict(lambda: defaultdict(Decimal))
        for d, _, a, v, o in self.dims:
            if o.get(dim) and start <= d <= end and (accounts is None or a in accounts):
                out[o[dim]][a] += v
        return {k: dict(v) for k, v in out.items()}

    def _side(self, a, d):
        """Balance by party, over all accounts of that side (Debtors, Debtors USD ...)."""
        t = {}
        for x in [k for k in self.L.tb(d) if k == a or k.startswith(a + ' ')]:
            for p, v in self.L.party(x, d).items():
                t[p] = t.get(p, D(0)) + v
        return {p: v for p, v in t.items() if v}

    def snap(self, d, label):
        tb = self.L.tb(d)
        assert abs(tb.get('Stock In Hand', D(0)) - self.value()) < D('0.06'), (tb.get('Stock In Hand'), self.value())
        s = {'tb': tb, 'total': self.L.tb_total(d), 'ar': self._side('Debtors', d), 'ap': self._side('Creditors', d), 'debtors': sum(self._side('Debtors', d).values(), D(0)),
             'creditors': -sum(self._side('Creditors', d).values(), D(0)), 'stock': tb.get('Stock In Hand', D(0)), 'qty': {k: sum(l[0] for l in q) for k, q in self.q.items() if q}}
        self._op('snap', d=d, label=label, snap=s)
        return s


def nums(prefix, snap, skip=()):
    """Every number of a snapshot, for check_notes."""
    n = {f'{prefix} total': snap['total']}
    n.update({f'{prefix} {a}': abs(v) for a, v in snap['tb'].items() if a not in skip})
    n.update({f'{prefix} party {a}': abs(v) for a, v in {**snap['ar'], **snap['ap']}.items()})
    return n


def sheet(path, tabs):
    """An Excel file from {tab name: rows}. A row that starts with '#' is bold (the '#' is dropped)."""
    import openpyxl
    from openpyxl.styles import Font
    wb = openpyxl.Workbook()
    wb.remove(wb.active)
    for name, rows in tabs.items():
        ws = wb.create_sheet(name)
        for i, r in enumerate(rows, 1):
            bold = bool(r) and isinstance(r[0], str) and r[0].startswith('#')
            for j, v in enumerate(r, 1):
                if j == 1 and bold:
                    v = v[1:]
                v = (int(v) if v == int(v) else float(v)) if isinstance(v, Decimal) else v
                c = ws.cell(i, j, v)
                if bold:
                    c.font = Font(bold=True)
        autosize(ws, 1)
    wb.save(path)


def plain(rows):
    """The same rows for a text copy: no '#', numbers without trailing zeros."""
    f = lambda v, j: v[1:] if j == 0 and isinstance(v, str) and v.startswith('#') else (int(v) if isinstance(v, Decimal) and v == int(v) else v)
    return [[f(v, j) for j, v in enumerate(r)] for r in rows]

# ------------------------------------------------------------------ files
def md_tb(tb, order=None):
    """A trial balance as markdown rows: | Account | Dr | Cr |."""
    keys = order or sorted(tb, key=lambda a: (tb[a] < 0, -abs(tb[a])))
    rows = [f"| {a} | {inr(tb[a]) if tb[a] > 0 else ''} | {inr(-tb[a]) if tb[a] < 0 else ''} |" for a in keys]
    return '\n'.join(['| Account | Dr | Cr |', '|---|---|---|'] + rows)


def md_party(d):
    """Party balances in one line, largest first."""
    return '; '.join(f'{p} {inr(abs(v))}' for p, v in sorted(d.items(), key=lambda x: -abs(x[1])))


def outdir():
    """files/ next to the build script, or the folder given on the command line."""
    here = os.path.dirname(os.path.abspath(sys.argv[0]))
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, 'files')
    os.makedirs(out, exist_ok=True)
    return out


def _steady_save():
    """Excel files with fixed times inside, so a rebuild with the same content gives the same file."""
    import io
    import zipfile
    from openpyxl.workbook.workbook import Workbook
    plain = Workbook.save

    def save(self, filename):
        buf = io.BytesIO()
        plain(self, buf)
        with zipfile.ZipFile(buf) as old, zipfile.ZipFile(filename, 'w', zipfile.ZIP_DEFLATED) as new:
            for i in old.infolist():
                data = old.read(i.filename)
                if i.filename == 'docProps/core.xml':
                    data = re.sub(rb'\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ', b'2026-12-25T00:00:00Z', data)
                new.writestr(zipfile.ZipInfo(i.filename, (2026, 12, 25, 0, 0, 0)), data, zipfile.ZIP_DEFLATED)
    Workbook.save = save


try:
    _steady_save()
except ImportError:  # no openpyxl: fine for cases without Excel files
    pass


def write_csv(path, rows, eol='\r\n'):
    """Every row gets the same number of cells, as Excel does it. Else GitHub can't show the file as a table."""
    rows = [list(r) for r in rows]
    w = max(map(len, rows))
    with open(path, 'w', newline='', encoding='utf-8') as f:
        csv.writer(f, lineterminator=eol).writerows(r + [''] * (w - len(r)) for r in rows)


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


def branch(F, state, city, pin, pan, wh):
    """A second GSTIN of the same company, in another state, with its own warehouse."""
    F.g2 = dict(state=state, city=city, pin=pin, gstin=gstin(STATES[state], pan), wh=wh)
    F.home = F.state
    F.accounts.setdefault('Unrealized Profit on Transfers', ('Current Liabilities', ''))
    return F.g2['gstin']


def from_branch(F, fn, *a, **k):
    """A bill under the second GSTIN: from_branch(F, F.sell, ...)."""
    F.state = F.g2['state']
    try:
        return fn(*a, site={**k.pop('site', {}), 'gst2': True}, **k)
    finally:
        F.state = F.home


def transfer(F, d, items, src=None, receive=None):
    """Goods to the branch at cost, with IGST. items: (item, qty, rate[, batch]). Two bills to ourselves, no profit."""
    src = src or F.wh
    F.move(d, [(l[0], l[1], *l[3:4]) for l in items], src, F.g2['wh'])
    F.ops.pop()
    tax = D(0)
    by = defaultdict(Decimal)
    for l in items:
        by[F.items[l[0]]['gst']] += money(D(l[1]) * D(l[2]))
    tax = sum(money(v * r / 100) for r, v in by.items())
    F.custom('transfer out', d, [('Output Tax IGST', -tax), ('Unrealized Profit on Transfers', tax)] if tax else [], items=items, src=src)
    F.custom('transfer in', receive or d, [('Input Tax IGST', tax), ('Unrealized Profit on Transfers', -tax)] if tax else [])
    return sum(by.values()), tax


def reverse(F, fn, d, name, who, lines, **k):
    """A bill under reverse charge: reverse(F, F.buy, ...) or reverse(F, F.sell, ...). The total has no GST. The tax goes in and out in the same entry."""
    r = fn(d, name, who, lines, tax=False, rcm=1, **k)
    out = defaultdict(Decimal)
    for l in lines:
        for t, v in gst_split(money(D(l[1]) * D(l[2])), F.items[l[0]]['gst'], F.inter(who)).items():
            out[t] += v
    side, s = ('Input Tax ', 1) if fn == F.buy else ('Output Tax ', -1)
    F._post(d, name, [x for t, v in out.items() for x in ((side + t, s * v), (f'{side}{t} RCM', -s * v))])
    r['rcm'] = sum(out.values())
    return r


def start_wo(F, d, name, fg, qty, rm, src, wip='Work In Progress'):
    """Material goes to the shop floor for a work order. rm: (item, qty[, batch])."""
    F.move(d, rm, src, wip)
    F.ops.pop()
    F.custom('start wo', d, name=name, fg=fg, qty=qty, rm=rm, src=src, wip=wip)


def finish_wo(F, d, name, fg, qty, rm, extra=(), scrap=(), wip='Work In Progress', wh='Finished Goods', loss=0, batch=None, scrapwh='Scrap Yard'):
    """Finished pieces come back. rm: what was really used. scrap: (item, qty, rate). loss: pieces that did not pass."""
    r = F.make(d, name, fg, qty, rm, wh=wh, src=wip, extra=extra, scrap=[(*s, scrapwh) for s in scrap], batch=batch)
    F.ops.pop()
    F.custom('finish wo', d, name=name, fg=fg, qty=qty, rm=rm, extra=extra, scrap=scrap, wip=wip, wh=wh, loss=loss, batch=batch, scrapwh=scrapwh, rate=r['rate'])
    return r


def bom_rm(F, fg, n):
    """Material for n pieces, by the BOM."""
    b = F.boms[fg]
    return [(i, D(q) * D(n) / D(b['qty'])) for i, q in b['rm']]


def jw_send(F, d, name, supp, service, rate, fgs, src, at, due=None):
    """Job work: material for `fgs` [(item, pieces)] goes to the job worker, by the BOM."""
    need = defaultdict(Decimal)
    for fg, n in fgs:
        for i, q in bom_rm(F, fg, n):
            need[i] += q
    rm = list(need.items())
    F.move(d, rm, src, at)
    F.ops.pop()
    F.custom('jw send', d, name=name, supp=supp, service=service, rate=rate, fgs=fgs, rm=rm, src=src, at=at, due=due or d)
    return rm


def jw_receive(F, d, name, lines, rate, acct, at, wh='Finished Goods', rej='Rejected', scrapwh='Scrap Yard'):
    """Pieces come back. lines: (item, good, rejected). Material by the BOM for all that came back. The rejected ones are worth nothing, the good ones carry the cost.
    On 16.60 the site takes the charge of the good pieces from the job work account, and the charge of the rejected ones from Cost of Goods Sold. From 16.61 on, all of it comes from the job work account."""
    out = {}
    for fg, good, bad in lines:
        sc = [(i, D(q) * D(good) / D(F.boms[fg]['qty']), r, scrapwh) for i, q, r in F.boms[fg].get('scrap', ())]  # the site counts scrap for good pieces only
        out[fg] = F.make(d, name, fg, good, bom_rm(F, fg, good + bad), wh=wh, src=at, extra=[(acct, D(good) * D(rate))] + ([('Cost of Goods Sold', D(bad) * D(rate))] if bad else []), scrap=sc)
        F.ops.pop()
        if bad:
            F._add(fg, rej, bad, 0)
    F.custom('jw receive', d, name=name, back=lines, rate=rate, acct=acct, at=at, wh=wh, rej=rej, scrapwh=scrapwh, rates={k: v['rate'] for k, v in out.items()})
    return out


# ------------------------------------------------------------------ foreign currency
# A party with cur='USD' has its own account ("Debtors USD"), so the site keeps dollars and rupees side by side.
FXG = 'Exchange Gain/Loss'


def fx_acct(F, who):
    q = F.parties[who]
    return ('Debtors ' if q['kind'] == 'C' else 'Creditors ') + q['cur']


def fx_open(F, kind, rows):
    """rows: (date, bill, party, amount in the foreign currency, rate[, credit days])"""
    s = 1 if kind == 'C' else -1
    for r in rows:
        v = money(D(r[3]) * D(r[4]))
        F._post(r[0], f'Opening {r[1]}', [(fx_acct(F, r[2]), s * v, r[2]), ('Temporary Opening', -s * v)])
        F.doc[r[1]] = dict(party=r[2], fc=D(r[3]), rate=D(r[4]), left=D(r[3]), total=v)
    F._op('custom', kind='fx open', d=rows[0][0], lines=(), kw=dict(side=kind, rows=rows))


def fx_bill(F, d, name, who, lines, rate, adv=(), ret=None, site=None):
    """A bill in the party's currency, no tax. lines: (item, qty, price in that currency[, {'wh', 'batch', 'acct'}]). adv: [(receipt name, amount)] used up by this bill."""
    rate, sell, acc = D(rate), F.parties[who]['kind'] == 'C', fx_acct(F, who)
    sg = (1 if sell else -1) * (-1 if ret else 1)
    fc = sum(money(D(l[1]) * D(l[2])) for l in lines)
    base, post, cost, avg = money(fc * rate), [], D(0), {}
    for l in lines:
        o, it, v = F._o(l), F.items[l[0]], money(money(D(l[1]) * D(l[2])) * rate)
        wh, b = o.get('wh', F.wh), o.get('batch')
        if sell:
            post.append((o.get('acct') or it.get('income') or F.income, -sg * v, None, F._dim(o)))
            if it['stock']:
                if ret:
                    c = D(l[1]) * F.doc[ret]['avg'][l[0], b]
                    F._add(l[0], wh, l[1], F.doc[ret]['avg'][l[0], b], b)
                else:
                    c = F._take(l[0], wh, l[1], b)
                    avg[l[0], b] = c / D(l[1])
                cost += c
                post += [('Cost of Goods Sold', sg * money(c), None, F._dim(o)), ('Stock In Hand', -sg * money(c))]
        elif it['stock']:
            assert not ret
            F._add(l[0], wh, l[1], v / D(l[1]), b)
            post.append(('Stock In Hand', v))
        else:
            post.append((o.get('acct') or it['expense'], -sg * v, None, F._dim(o)))
    diff = base - sum(money(money(D(l[1]) * D(l[2])) * rate) for l in lines)
    assert not diff, f'{name}: {diff} rounding between lines and total, change the numbers'
    F._post(d, name, [(acc, sg * base, who)] + post)
    used, gain = D(0), D(0)
    for rn, a in adv:
        x = F.doc[rn]
        x['left'] -= D(a)
        assert x['left'] >= 0
        used += D(a)
        gain += money(D(a) * x['rate']) - money(D(a) * rate)  # paid at another rate than billed
    if gain:
        gain = gain if sell else -gain
        F._post(d, name + ' rate difference', [(acc, gain, who), (FXG, -gain)])
    if ret:
        F.doc[ret]['left'] -= fc
    F.doc[name] = dict(party=who, fc=fc, rate=rate, left=fc - used if not ret else D(0), total=base, cost=money(cost), avg=avg, date=d, gain=gain)
    F._op('custom', kind='fx bill', d=d, lines=(), kw=dict(name=name, party=who, lines=lines, rate=rate, adv=adv, ret=ret, total=base, site=site or {}))
    return F.doc[name]


def fx_pay(F, d, name, who, refs, rate, account, charges=()):
    """Money in (customer) or out (supplier). refs: [(bill, amount in the foreign currency)] or one amount (an advance). charges: [(account, amount)] in the firm's money, kept by the bank."""
    rate, sell, acc = D(rate), F.parties[who]['kind'] == 'C', fx_acct(F, who)
    ad = not isinstance(refs, list)
    fc = D(refs) if ad else sum(D(a) for _, a in refs)
    base, ch, sg = money(fc * rate), sum((D(c[1]) for c in charges), D(0)), 1 if sell else -1
    old = base if ad else sum(money(D(a) * F.doc[b]['rate']) for b, a in refs)
    gain = (base - old) * sg
    F._post(d, name, [(account, base - ch if sell else -base - ch), (acc, -sg * old, who)] + [(c[0], D(c[1])) for c in charges] + ([(FXG, -gain)] if gain else []))
    if ad:
        F.doc[name] = dict(party=who, fc=fc, rate=rate, left=fc, total=base)
    else:
        for b, a in refs:
            F.doc[b]['left'] -= D(a)
            assert F.doc[b]['left'] >= 0, b
    F._op('custom', kind='fx pay', d=d, lines=(), kw=dict(name=name, party=who, refs=refs, rate=rate, account=account, charges=charges, fc=fc, base=base, ch=ch))
    return dict(fc=fc, base=base, bank=base - ch if sell else base + ch, gain=gain)


def landed(F, d, bill, lines, charges, wh=None):
    """Freight, duty and clearing go into the cost of goods, shared by value. lines: those of the bill (item, qty, value in the firm's money[, batch]). charges: [(account, amount)]."""
    wh, x, tot = wh or F.wh, sum(D(c[1]) for c in charges), sum(D(l[2]) for l in lines)
    out, left = {}, x
    for i, l in enumerate(lines):
        s = left if i == len(lines) - 1 else money(x * D(l[2]) / tot)
        left -= s
        lot = F.q[l[0], wh, l[3] if len(l) > 3 else None][-1]
        assert lot[0] == D(l[1]), 'the lot must be untouched'
        lot[1] += s / D(l[1])
        out[l[0]] = lot[1]
    F._post(d, 'Landed cost ' + bill, [('Stock In Hand', x)] + [(a, -D(v)) for a, v in charges])
    F._op('custom', kind='landed', d=d, lines=(), kw=dict(bill=bill, charges=charges))
    return out


def party_sheet(P, title='Parties', skip=()):
    """Names, places and GSTINs, as a client would send them."""
    rows = [[f'#{title}'], [], ['#Name', 'Type', 'City', 'State', 'PIN', 'GSTIN']]
    for n, q in P.items():
        if q['kind'] in 'CS' and n not in skip:
            rows.append([n, 'Customer' if q['kind'] == 'C' else 'Supplier', q['city'], q['state'], q['pin'], q.get('gstin') or 'none'])
    return rows
