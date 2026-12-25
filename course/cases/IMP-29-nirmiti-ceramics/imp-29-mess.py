"""Make the messy site of IMP-29 on a private test site, save it as a backup and as reports.

Only for the course builder: it needs a test site on the builder's machine. The learner never runs it, he restores the backup on Frappe Cloud.
Nothing here is a real person, company or number. No password works after a restore: the user gets in through the Frappe Cloud dashboard.
"""
import csv, gzip, json, os, subprocess, sys
from datetime import date, timedelta
sys.path.insert(0, os.environ.get('BENCH_TOOLS', '/home/claude/bench'))
from h import *
from mfg import case
HERE = os.path.dirname(os.path.abspath(__file__))
m = case(os.path.join(HERE, 'imp-29-build.py')); F = m['F']; P = m['P']; I = m['I']; B_ = m['BANK']
SITE = 'nirmiti.local'
c = Co(SITE, F.name, F.abbr, F.gstin, F.state, F.city, F.pin, F.address)
frappe.db.set_single_value('Stock Settings', 'allow_negative_stock', 1); frappe.clear_cache()
f = c.a
c.acc(B_, 'Bank Accounts', 'Bank'); c.acc('Kiln and Presses', 'Fixed Assets'); c.acc('Gas Company Deposit', 'Loans and Advances (Assets)'); c.acc('Term Loan', 'Loans (Liabilities)')
c.acc('Gas Bill', 'Loans and Advances (Assets)'); c.acc('Suspense Hemal', 'Current Liabilities'); c.acc('Test 1', 'Indirect Expenses'); c.acc('Sales 2', 'Direct Income')

# ---- custom fields that nobody wrote down
CF = [('Sales Invoice', 'custom_bill_no', 'Paper Bill No', 'Data', 0), ('Sales Invoice', 'custom_truck_no', 'Truck No', 'Data', 0), ('Sales Invoice', 'custom_sqm_total', 'Sqm Total', 'Float', 0), ('Sales Invoice', 'custom_x', 'x', 'Data', 0), ('Sales Invoice', 'custom_test_field', 'Test Field', 'Check', 0), ('Sales Invoice', 'custom_old_ref', 'Old Ref', 'Data', 0),
      ('Item', 'custom_pcs_per_box', 'Pcs per Box', 'Int', 0), ('Item', 'custom_sqm_per_box', 'Sqm per Box', 'Float', 0), ('Item', 'custom_aaa', 'aaa', 'Data', 0), ('Item', 'custom_shade', 'Shade', 'Data', 0), ('Customer', 'custom_area', 'Area', 'Data', 0), ('Customer', 'custom_area_2', 'Area 2', 'Data', 0), ('Payment Entry', 'custom_hemal_remark', 'Remark H', 'Small Text', 0)]
def cf(dt, fn, lb, ft, rq): return frappe.get_doc(dict(doctype='Custom Field', dt=dt, fieldname=fn, label=lb, fieldtype=ft, reqd=rq, insert_after={'Sales Invoice': 'customer', 'Item': 'stock_uom', 'Customer': 'customer_group', 'Payment Entry': 'party'}[dt])).insert()
for x in CF: cf(*x)
frappe.clear_cache()
SQ = {m['IVO']: (4, 1.44), m['SLA']: (4, 1.44), m['WAL']: (6, .81), m['PAR']: (5, .8)}
for k, i in I.items(): c.item(k, uom=i['uom'], hsn=i['hsn'], gst=i['gst'], price=i.get('price'), group='Products', **({'custom_pcs_per_box': SQ[k][0], 'custom_sqm_per_box': SQ[k][1]} if k in SQ else {})) if frappe.db.exists('UOM', i['uom']) else (make('UOM', uom_name=i['uom']), c.item(k, uom=i['uom'], hsn=i['hsn'], gst=i['gst'], price=i.get('price'), group='Products'))
c.item(m['SLA2'], uom='Box', hsn='69072100', gst=18)
for p, q in P.items(): (c.cust if q['kind'] == 'C' else c.supp)(p, q['state'], q['city'], q['pin'], q['gstin'])
q = P[m['PUN']]; c.cust(m['PUN2'], q['state'], q['city'], q['pin'], q['gstin'])

# ---- opening of 30 September, half done
D0 = date(2026, 9, 30)
c.open_inv('Sales', [(p, n, D0, D0 + timedelta(30), a) for n, p, a in m['M_OPEN_AR']]); c.open_inv('Purchase', [(p, n, D0, D0 + timedelta(30), a) for n, p, a in m['M_OPEN_AP']])
c.open_stock(D0, m['M_STOCK'])
c.je(D0, [(B_, -1420000), ('Kiln and Presses', 14850000), ('Gas Company Deposit', 640000), ('Term Loan', -6350000), ('Temporary Opening', -7720000)], opening=True)

# ---- two months of work by the office
def gstx(s, on):
    if not on: s.set('taxes', []); s.taxes_and_charges = None
trucks = iter(['GJ36 T 1180', 'GJ36 T 2204', '', 'GJ36 T 1180', 'MH12 K 9071', '', 'GJ36 T 2204']); N = {}
for t, n, p, it, qty, rate, on in m['M_BILLS']:
    d = m['d_'](t)
    s = frappe.get_doc(dict(doctype='Sales Invoice', company=c.n, customer=p, posting_date=d, posting_time='11:00:00', set_posting_time=1, update_stock=1, custom_bill_no=n, custom_truck_no=next(trucks), custom_sqm_total=qty * SQ[it][1], items=[dict(item_code=it, qty=qty, rate=rate, price_list_rate=rate, warehouse=f('Stores'))]))
    gst(s); gstx(s, on); s.insert(); s.submit(); N[n] = s.name
for t, n, p, it, qty, rate in m['M_BUYS']: c.pi(m['d_'](t), p, n, [(it, qty, rate)])
c.pe(date(2026, 10, 20), m['AGA'], 412000, B_)                                          # money without a bill
c.pe(date(2026, 11, 18), m['PUN'], 129210, B_, [('Sales Invoice', N['NC/236'], 129210)])
c.je(date(2026, 11, 2), [('Suspense Hemal', 188000), (B_, -188000)])                    # paid to the clay supplier, party forgotten
for t, a in m['GAS']: c.je(m['d_'](t), [('Gas Bill', a), (B_, -a)])                     # a cost that sits among the assets

# ---- people, a script, a hidden mail, a print, a test company
roles = [r for r in ('System Manager', 'Accounts Manager', 'Stock Manager', 'Sales Manager', 'Purchase Manager', 'Item Manager')]
for e, n in (('bharat@nirmiti.example', 'Bharat Detroja'), ('komal@nirmiti.example', 'Komal Vaghela'), ('jignesh@nirmiti.example', 'Jignesh Bhalodia'), ('paras@nirmiti.example', 'Paras Accountant'), ('store@nirmiti.example', 'Store'), ('hemal@freelance.example', 'Hemal'), ('test1@freelance.example', 'Test One')):
    make('User', email=e, first_name=n, send_welcome_email=0, roles=[dict(role=r) for r in roles])
frappe.get_doc(dict(doctype='Client Script', dt='Sales Invoice', view='Form', enabled=1, name='SI Script', script="""frappe.ui.form.on('Sales Invoice Item', {
    rate(frm, cdt, cdn) {
        const r = locals[cdt][cdn];
        const x = Math.floor(r.rate / 10) * 10;
        if (r.rate !== x) frappe.model.set_value(cdt, cdn, 'rate', x);
    }
});""")).insert()
make('Notification', name='Bill Copy', subject='Bill {{ doc.name }}', document_type='Sales Invoice', event='Submit', channel='Email', enabled=1, message='{{ doc.customer }}: {{ doc.grand_total }}', recipients=[dict(receiver_by_document_field='', cc='', bcc='', condition='', receiver_by_role='')][:0] + [dict(cc='hemal.private@mailbox.example')])
make('Print Format', name='NC Bill', doc_type='Sales Invoice', standard='No', custom_format=1, print_format_type='Jinja', html="<h2>Nirmiti Ceramics</h2><p>Bill {{ doc.custom_bill_no }} &nbsp; Truck {{ doc.custom_truck_no }}</p><p>{{ doc.customer }}</p><table>{% for r in doc.items %}<tr><td>{{ r.item_name }}</td><td>{{ r.qty }} boxes</td><td>{{ r.rate }}</td></tr>{% endfor %}</table><p>{{ doc.custom_sqm_total }} sqm</p><h3>{{ doc.grand_total }}</h3>")
frappe.make_property_setter(dict(doctype='Sales Invoice', doctype_or_field='DocType', property='default_print_format', value='NC Bill'))
frappe.make_property_setter(dict(doctype='Sales Invoice', fieldname='due_date', property='hidden', value='1', property_type='Check'))
make('Company', company_name='Nirmiti Test', abbr='NT', default_currency='INR', country='India')
cf('Sales Invoice', 'custom_truck_no_2', 'Truck No 2', 'Data', 1)                       # since last week nobody can save a bill
frappe.db.commit(); frappe.clear_cache()
frappe.db.set_value('Sales Invoice', N['NC/258'], 'custom_truck_no_2', 'x', update_modified=False)
def stamp(dt, name, who, when): frappe.db.sql(f'update `tab{dt}` set owner=%s, modified_by=%s, creation=%s, modified=%s where name=%s', (who, who, when, when, name))
HE, KO = 'hemal@freelance.example', 'komal@nirmiti.example'
for a in frappe.get_all('Custom Field', filters={'fieldname': ['like', 'custom_%'], 'dt': ['in', ['Sales Invoice', 'Item', 'Customer', 'Payment Entry']], 'module': ['is', 'not set']}, fields=['name', 'fieldname']): stamp('Custom Field', a.name, HE, '2026-11-19 23:41:00' if a.fieldname == 'custom_truck_no_2' else '2026-10-01 18:20:00')
stamp('Client Script', 'SI Script', HE, '2026-11-19 23:52:00'); stamp('Notification', 'Bill Copy', HE, '2026-10-06 21:15:00'); stamp('Print Format', 'NC Bill', HE, '2026-10-02 17:05:00'); stamp('Company', 'Nirmiti Test', HE, '2026-10-01 19:44:00')
for dt in ('Sales Invoice', 'Purchase Invoice', 'Payment Entry', 'Journal Entry'):
    for a in frappe.get_all(dt, fields=['name', 'posting_date']): stamp(dt, a.name, HE if str(a.posting_date) == '2026-09-30' else KO, ('2026-10-03 22:10:00' if str(a.posting_date) == '2026-09-30' else f'{a.posting_date} 17:30:00'))
for u, t in (('bharat@nirmiti.example', '2026-10-05 20:14:00'), (KO, '2026-11-30 18:02:00'), ('jignesh@nirmiti.example', '2026-10-21 09:30:00'), ('store@nirmiti.example', '2026-11-12 08:55:00'), (HE, '2026-11-19 23:38:00'), ('test1@freelance.example', '2026-10-14 01:12:00')): frappe.db.set_value('User', u, 'last_login', t, update_modified=False)
frappe.db.commit(); frappe.clear_cache(); print([str(x)[:120] for x in msgs()][-3:])
s = frappe.get_doc(dict(doctype='Sales Invoice', company=c.n, customer=m['AGA'], posting_date=date(2026, 11, 30), set_posting_time=1, items=[dict(item_code=m['IVO'], qty=1, rate=340)]))
gst(s); ok, e = tryit('a new bill', lambda: s.insert())
frappe.db.rollback()

# ---- what the site says, for the notes and for the learner's files
TB = tb(c.n, date(2026, 11, 30)); ar = party(c.n, date(2026, 11, 30)); ap = party(c.n, date(2026, 11, 30), 'Supplier')
st = frappe.db.sql("select item_code, actual_qty, valuation_rate, stock_value from tabBin where warehouse=%s order by item_code", f('Stores'))
json.dump(dict(tb={k: str(v) for k, v in TB.items()}, total=str(total(TB)), ar={k: str(v) for k, v in ar.items()}, ap={k: str(v) for k, v in ap.items()}, stock=[[a, b, r, v] for a, b, r, v in st]), open(os.path.join(HERE, 'imp-29-mess-numbers.json'), 'w'), indent=1)
R = {'Trial Balance': [['#Trial balance from the site, 30 November 2026'], [], ['#Account', 'Debit', 'Credit']] + [[k, float(v) if v > 0 else '', float(-v) if v < 0 else ''] for k, v in sorted(TB.items())],
     'Stock': [['#Item', 'Quantity', 'Value of one', 'Value']] + [[a, b, round(r, 2), round(v, 2)] for a, b, r, v in st],
     'Bills': [['#Name on the site', 'Paper bill', 'Date', 'Customer', 'Net', 'GST', 'Total', 'Open']] + [[a.name, a.custom_bill_no or '', str(a.posting_date), a.customer, a.net_total, a.total_taxes_and_charges, a.rounded_total or a.grand_total, a.outstanding_amount] for a in frappe.get_all('Sales Invoice', filters={'docstatus': 1}, fields=['name', 'custom_bill_no', 'posting_date', 'customer', 'net_total', 'total_taxes_and_charges', 'rounded_total', 'grand_total', 'outstanding_amount'], order_by='posting_date, name')],
     'Payments and journals': [['#Name', 'Date', 'Type', 'Party or account', 'Amount', 'Not matched']] + [[a.name, str(a.posting_date), a.payment_type, a.party, a.paid_amount, a.unallocated_amount] for a in frappe.get_all('Payment Entry', filters={'docstatus': 1}, fields=['*'], order_by='posting_date')] + [[a.name, str(a.posting_date), a.voucher_type, ' / '.join(x.account for x in frappe.get_doc('Journal Entry', a.name).accounts), a.total_debit, ''] for a in frappe.get_all('Journal Entry', filters={'docstatus': 1, 'company': c.n}, fields=['*'], order_by='posting_date')],
     'Custom fields': [['#Form', 'Field', 'Label', 'Type', 'Must fill', 'Made by', 'Made on']] + [[a.dt, a.fieldname, a.label, a.fieldtype, 'yes' if a.reqd else '', a.owner, str(a.creation)[:16]] for a in frappe.get_all('Custom Field', filters={'fieldname': ['like', 'custom_%'], 'dt': ['in', ['Sales Invoice', 'Item', 'Customer', 'Payment Entry']], 'module': ['is', 'not set']}, fields=['*'], order_by='dt, creation')],
     'Scripts and more': [['#What', 'Name', 'Works on', 'On', 'Text', 'Made by', 'Made on']] + [['Client Script', a.name, a.dt, a.enabled, a.script, a.owner, str(a.creation)[:16]] for a in frappe.get_all('Client Script', fields=['*'])] + [['Notification', a.name, a.document_type, a.enabled, 'mail to ' + (frappe.get_doc('Notification', a.name).recipients[0].cc or ''), a.owner, str(a.creation)[:16]] for a in frappe.get_all('Notification', filters={'is_standard': 0}, fields=['*'])] + [['Print Format', 'NC Bill', 'Sales Invoice', 1, frappe.db.get_value('Print Format', 'NC Bill', 'html')], ['Stock Settings', 'Allow Negative Stock', '', 1, ''], ['Company', 'Nirmiti Test', '', '', 'a second company, empty'], ['Customize Form', 'Due Date is hidden', 'Sales Invoice', '', '', HE, '2026-10-01 18:40']],
     'Users': [['#User', 'Name', 'On', 'System Manager', 'Last login']] + [[a.name, a.full_name, a.enabled, 'yes' if 'System Manager' in frappe.get_roles(a.name) else '', str(a.last_login or 'never')] for a in frappe.get_all('User', filters={'name': ['not in', ['Guest', 'Administrator']]}, fields=['*'], order_by='creation')]}
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'scripts')); import caselib
caselib.sheet(os.path.join(HERE, 'files', 'Reports from the messy site.xlsx'), R)
with open(os.path.join(HERE, 'files', 'imp-29-reports-from-the-messy-site.csv'), 'w', newline='', encoding='utf-8') as h:
    w = csv.writer(h, lineterminator='\n')
    for k, v in R.items(): w.writerow([f'--- {k} ---']); [w.writerow([str(x).lstrip('#') if i == 0 else x for i, x in enumerate(r)]) for r in v]; w.writerow([])
for t in ('Error Log', 'Activity Log', 'Version', 'Access Log', 'Route History', 'Scheduled Job Log', 'Email Queue', 'Comment', 'View Log'):
    if frappe.db.table_exists(t): frappe.db.sql(f'delete from `tab{t}`')
frappe.db.sql("delete from `__Auth`"); frappe.db.sql("delete from tabSessions"); frappe.db.commit()
db = json.load(open(f'{B}/sites/{SITE}/site_config.json'))['db_name']
out = subprocess.run(f'mariadb-dump -uroot -proot --single-transaction --quick --skip-comments {db}', shell=True, check=True, capture_output=True).stdout
with gzip.GzipFile(os.path.join(HERE, 'files', 'nirmiti-messy-database.sql.gz'), 'wb', mtime=0) as g: g.write(out)
print('backup', len(out) // 1024, 'KB', os.path.getsize(os.path.join(HERE, 'files', 'nirmiti-messy-database.sql.gz')) // 1024, 'KB zipped'); print(total(TB), {k: str(v) for k, v in TB.items()}); print(ar, ap)
for a in st: print(a)
