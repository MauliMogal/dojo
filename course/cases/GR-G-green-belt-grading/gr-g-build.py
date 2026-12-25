"""Build the client files and the expected numbers for the Green Belt grading: Vidarbhika Nutrition.

A distributor with two GSTINs, batches that end, reverse charge and wrong GSTINs. Everything is fictional practice data.
Run: python3 gr-g-build.py            (writes files/ and prints the expected numbers)
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'scripts'))
from caselib import *  # noqa: E402,F403

OUT = outdir()
X = {}
MH, CG, MP = 'Maharashtra', 'Chhattisgarh', 'Madhya Pradesh'
d_ = lambda t: datetime.strptime(t, '%d %b %Y').date()
AMB, KOR, GOND, MAH, SEO, FIT = 'Ambazarika Medicos', 'Koradika Health Store', 'Gondvanika Pharma', 'Mahanadika Wellness LLP', 'Seonika Chemists', 'Fitness Counter Customers'
NIM, TAD, TRK = 'Nimgirika Nutraceuticals Ltd', 'Tadobika Foods Pvt Ltd', 'Wainganga Roadways'
P = {AMB: party('C', MH, 'Nagpur', '440010', 'AFJPM4417D', group='Dealers'), KOR: party('C', MH, 'Koradi', '441111', 'BKSPR8820L', group='Dealers'), GOND: party('C', CG, 'Raipur', '492001', 'AAWFG3364K', group='Dealers'), MAH: party('C', CG, 'Raipur', '492007', 'ABNFM7751P', group='Dealers'),
     SEO: party('C', MP, 'Seoni', '480661', 'CDLPS2209H', group='Dealers'), FIT: party('C', MH, 'Nagpur', '440001', typ='Individual', group='Counter'), NIM: party('S', MH, 'Pune', '411019', 'AACCN5568J'), TAD: party('S', MP, 'Indore', '452010', 'AADCT9913E'), TRK: party('S', MH, 'Nagpur', '440002')}
PRO, SYR, BAR, CER, SCA = 'Protein Powder Balvarsha 1 kg', 'Multivitamin Syrup Arogyika 200 ml', 'Energy Bar Box of 12', 'Baby Cereal Balgodika 300 g', 'Kitchen Scale Digital'
IT = {PRO: ('21061000', 5, 980, 1240), SYR: ('30045010', 5, 84, 118), BAR: ('21069099', 5, 360, 468), CER: ('19011090', 5, 148, 186), SCA: ('84238190', 18, 410, 540)}
NAG, RAI, BAD = 'Nagpur', 'Raipur', 'Expired'
# batch: item, made, ends, Nagpur, Raipur
BT = {'BV-611': (PRO, '4 Apr 2026', '3 Apr 2028', 96, 0), 'BV-640': (PRO, '1 Sep 2026', '31 Aug 2028', 60, 24), 'AR-2201': (SYR, '10 Dec 2024', '9 Dec 2026', 140, 0), 'AR-2390': (SYR, '2 Aug 2026', '1 Aug 2028', 420, 80), 'EB-77': (BAR, '20 May 2026', '19 Nov 2026', 26, 0), 'EB-91': (BAR, '1 Oct 2026', '31 Mar 2027', 90, 20), 'BG-15': (CER, '12 Jul 2026', '11 Jul 2027', 300, 60)}
I = {k: item(k, v[0], v[1], 'Nos', price=v[3], batch=k != SCA, batches={b: (d_(x[2]), d_(x[1])) for b, x in BT.items() if x[0] == k}) for k, v in IT.items()}
I[SCA].pop('batch')
I['Road Freight'] = item('Road Freight', '996511', 5, 'Nos', False, expense='Freight')
BANK = 'Orangika Bank CA'
ACC = {BANK: ('Bank Accounts', 'Bank'), 'Racks and Computers': ('Fixed Assets', ''), 'Godown Deposits': ('Loans and Advances (Assets)', ''), 'Capital: Ashwini Deotale': ('Equity', 'Equity'), 'Bank Loan': ('Loans (Liabilities)', ''), 'Freight': ('Direct Expenses', ''), 'Salaries': ('Indirect Expenses', ''),
       'Godown Rent': ('Indirect Expenses', ''), 'Office Expenses': ('Indirect Expenses', ''), 'Expired Stock': ('Indirect Expenses', '')}
F = Firm('Vidarbhika Nutrition', 'VNN', MH, 'Nagpur', '440018', '31 Wardhaman Nagar', I, P, ACC, pan='AKQPD6640B', wh=NAG, whs=[RAI, BAD])
G2 = branch(F, CG, 'Raipur', '492001', 'AKQPD6640B', RAI)
CUT = day('Mon 30 Nov 2026')
AR = [(d_('12 Nov 2026'), 'VN/801', AMB, D(74340), 30), (d_('24 Oct 2026'), 'VN/742', KOR, D(38220), 30), (d_('19 Nov 2026'), 'VN/819', GOND, D(56700), 30), (d_('28 Aug 2026'), 'VN/560', MAH, D(91350), 30), (d_('21 Nov 2026'), 'VN/826', SEO, D(29400), 30)]
AP = [(d_('14 Nov 2026'), 'NN/3307', NIM, D(168000), 45), (d_('3 Nov 2026'), 'TF/915', TAD, D(75600), 30)]
F.open_bills('C', AR)
F.open_bills('S', AP)
X['stock'] = F.open_stock(CUT, [(v[0], q, IT[v[0]][2], {'wh': w, 'batch': b}) for b, v in BT.items() for w, q in ((NAG, v[3]), (RAI, v[4])) if q] + [(SCA, 44, 410, {'wh': NAG}), (SCA, 10, 410, {'wh': RAI})])
BS = [(BANK, 263480), ('Cash', 18650), ('Racks and Computers', 184000), ('Godown Deposits', 120000), ('Input Tax CGST', 6420), ('Input Tax SGST', 6420), ('Input Tax IGST', 3150), ('Output Tax CGST', -11840), ('Output Tax SGST', -11840), ('Output Tax IGST', -4960), ('Bank Loan', -300000)]
OPS, PUR, SAL = 412000, 5486000, 6894000
EXP = [('Salaries', 624000), ('Godown Rent', 256000), ('Freight', 118400), ('Office Expenses', 46300)]
X['cogs'] = OPS + PUR - X['stock']
PL = [('Sales', -SAL), ('Cost of Goods Sold', X['cogs'])] + EXP
X['profit'] = -sum(D(v) for _, v in PL)
X['capital'] = -F.open_rest(CUT, BS + [('Debtors', -10000, KOR)] + PL, plug='Capital: Ashwini Deotale')
X['open'] = F.snap(CUT, 'open')

TUE, WED, THU, FRI, SAT = [day(x) for x in ('Tue 1 Dec 2026', 'Wed 2 Dec 2026', 'Thu 3 Dec 2026', 'Fri 4 Dec 2026', 'Sat 5 Dec 2026')]
p = lambda k: IT[k][3]
F.move(TUE, [(BAR, 26, 'EB-77')], NAG, BAD)
X['s1'] = F.sell(TUE, 'S1 Ambazarika', AMB, [(PRO, 80, p(PRO), {'batch': 'BV-611'}), (SYR, 240, p(SYR), {'batch': 'AR-2390'})])
X['trf'] = transfer(F, WED, [(PRO, 30, 980, 'BV-640'), (SYR, 100, 84, 'AR-2390'), (CER, 120, 148, 'BG-15'), (SCA, 12, 410)], receive=THU)
X['fr'] = reverse(F, F.buy, WED, 'WR/118', TRK, [('Road Freight', 1, 8000)])
X['s2'] = from_branch(F, F.sell, THU, 'S2 Mahanadika', MAH, [(PRO, 40, p(PRO), {'wh': RAI, 'batch': 'BV-640'}), (CER, 100, p(CER), {'wh': RAI, 'batch': 'BG-15'})])
I[BAR]['batches']['EB-104'] = (d_('30 May 2027'), d_('1 Dec 2026'))
X['p1'] = F.buy(THU, 'TF/988', TAD, [(BAR, 120, 365, {'batch': 'EB-104'})])
F.receive(FRI, AMB, 74340 - 1475, BANK, [('VN/801', 74340)], ded=[('Office Expenses', 1475)])
X['s3'] = F.sell(FRI, 'S3 Seonika', SEO, [(BAR, 60, p(BAR), {'batch': 'EB-91'}), (SCA, 15, p(SCA))])
F.pay(SAT, NIM, 168000, BANK, [('NN/3307', 168000)])
X['week'] = F.snap(SAT, 'week')
X['r1'] = from_branch(F, F.sell, day('Mon 7 Dec 2026'), 'R1 Mahanadika', MAH, [(CER, 20, p(CER), {'wh': RAI, 'batch': 'BG-15'})], ret='S2 Mahanadika')
F.move(day('Thu 10 Dec 2026'), [(SYR, 140, 'AR-2201')], NAG, BAD)
X['loss'] = F.issue(day('Thu 10 Dec 2026'), [(BAR, 26, 'EB-77')], 'Expired Stock', BAD)
X['end'] = F.snap(day('Thu 10 Dec 2026'), 'end')
X['gst_nag'] = {'CGST': X['s1']['tax']['Output Tax CGST'], 'SGST': X['s1']['tax']['Output Tax SGST'], 'IGST': X['s3']['tax']['Output Tax IGST'] + X['trf'][1]}
X['gst_rai'] = {k: X['s2']['tax'][f'Output Tax {k}'] - X['r1']['tax'][f'Output Tax {k}'] for k in ('CGST', 'SGST')}
X['pay_sunanda'] = (D(18000) * 15 / 30, D(18000) * 60 / 100 * 15 / 30 * 12 / 100)

# ================================================================ client files
G = {k: v['gstin'] for k, v in P.items() if v.get('gstin')}
BADG = {KOR: G[KOR][:9] + G[KOR][10] + G[KOR][9] + G[KOR][11:], GOND: '27' + G[GOND][2:]}
assert BADG[KOR] != G[KOR]
par = [['#Name', 'Type', 'City', 'State', 'Pin', 'GSTIN', 'Pays in']] + [[n, 'Customer', q['city'], q['state'] if n != GOND else MH, q['pin'], BADG.get(n, G.get(n, '')), 30] for n, q in P.items() if q['kind'] == 'C'] + [['AMBAZARIKA MEDICOS (NGP)', 'Customer', 'Nagpur', MH, '440010', G[AMB], 30]]
par += [[n, 'Supplier', q['city'], q['state'], q['pin'], G.get(n, ''), ''] for n, q in P.items() if q['kind'] == 'S']
due = [['#Date', 'Bill', 'Party', 'Amount']] + [[f'{d:%d-%b-%Y}', b, n if b != 'VN/801' else 'AMBAZARIKA MEDICOS (NGP)', a] for d, b, n, a, _ in AR] + [['26-Nov-2026', 'cheque, no bill named', KOR, -10000], ['#', '', 'Receivable', sum(r[3] for r in AR) - 10000], []] + [[f'{d:%d-%b-%Y}', b, n, a] for d, b, n, a, _ in AP] + [['#', '', 'Payable', sum(r[3] for r in AP)]]
stk = [['#Item', 'HSN', 'GST %', 'Batch', 'Made', 'Ends', 'Nagpur', 'Raipur', 'Cost', 'Dealer price']] + [[v[0], IT[v[0]][0], 12 if v[0] == SYR else IT[v[0]][1], b, v[1], v[2], v[3], v[4], IT[v[0]][2], IT[v[0]][3]] for b, v in BT.items()] + [[SCA, IT[SCA][0], 18, '', '', '', 44, 10, 410, 540], ['#Value', '', '', '', '', '', '', '', X['stock'], '']]
tal = [['#Tally trial balance 30 Nov 2026', 'Dr', 'Cr']]
rec, pay = sum(r[3] for r in AR) - 10000, sum(r[3] for r in AP)
T = [(a, D(v)) for a, v in BS + [('Capital: Ashwini Deotale', -X['capital']), ('Sundry Debtors', rec), ('Sundry Creditors', -pay), ('Opening Stock 1 April', OPS), ('Purchases', PUR), ('Sales', -SAL)] + EXP]
assert not sum(v for _, v in T), sum(v for _, v in T)
tal += [[a, v if v > 0 else '', -v if v < 0 else ''] for a, v in T]
X['tally'] = sum(v for _, v in T if v > 0)
tal.append(['#Total', X['tally'], X['tally']])
tabs = {'Parties': par, 'Dues': due, 'Stock': stk, 'Tally': tal}
sheet(os.path.join(OUT, 'Vidarbhika - all data 30 Nov.xlsx'), tabs)
write_csv(os.path.join(OUT, 'gr-g-all-data.csv'), sum(([[f'--- {k} ---']] + plain(v) + [[]] for k, v in tabs.items()), []))
open(os.path.join(OUT, 'Mail from Ashwini.txt'), 'w', encoding='utf-8').write(f"""From: Ashwini Deotale, Vidarbhika Nutrition, Nagpur
Date: Monday 30 November 2026, 8.40 pm
Subject: Our data for tomorrow

Hello sir,

As promised, everything is in one Excel file: parties, dues, stock and Kuldeep's Tally.

About us. We sell nutrition products to medical shops and health stores. Our main godown is in Nagpur. Since August we have a second one in Raipur, with its own GST number.
- Nagpur: {F.gstin}, 31 Wardhaman Nagar, Nagpur 440018
- Raipur: {G2}, Tatibandh, Raipur 492001
Raipur dealers get their goods from Raipur. All others from Nagpur.

Our sales last year were 7.1 crore. Kuldeep says there is a rule about e-invoices, but he is not sure. Please check what we must do, and set up what can be set up. We have no portal password yet.

Prices in the file are for dealers, without GST.

We start tomorrow morning with ERPNext only. Call me when you want to ask something. I am easy to reach until 10 pm.

Regards,
Ashwini
""")

if __name__ == '__main__':
    print({k: str(v) if isinstance(v, Decimal) else v for k, v in X.items() if k not in ('open', 'week', 'end')})
    n = {k: X[k] for k in ('stock', 'cogs', 'profit', 'capital', 'tally', 'loss')}
    n.update({f'{k} {x}': X[k][x] for k in ('s1', 's2', 's3', 'p1', 'r1') for x in ('net', 'total')})
    n.update({'trf': X['trf'][0], 'trf tax': X['trf'][1], **{f'gn {k}': v for k, v in X['gst_nag'].items()}, **{f'gr {k}': v for k, v in X['gst_rai'].items()}})
    n.update({'g ' + k: G[k] for k in BADG})
    for s in ('open', 'week', 'end'):
        n.update(nums(s, X[s]) if s != 'week' else {'week total': X[s]['total'], **{f'week party {a}': abs(v) for a, v in {**X[s]['ar'], **X[s]['ap']}.items()}})
    check_notes(('gr-g-coach-notes.md', n), ('gr-g-client-pack.md', {}))
