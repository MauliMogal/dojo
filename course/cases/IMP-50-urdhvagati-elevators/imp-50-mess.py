"""Make the messy CRM of IMP-50 on a private test site, save it as a backup and as reports.

Only for the course builder: it needs a test site on the builder's machine. The learner never runs it, he restores the backup on Frappe Cloud.
Nothing here is a real person, company or number. No password works after a restore: the user gets in through the Frappe Cloud dashboard.
"""
import gzip, json, os, subprocess, sys
from datetime import date, datetime, timedelta
sys.path.insert(0, os.environ.get('BENCH_TOOLS', '/home/claude/b60/t'))
from h import *
HERE = os.path.dirname(os.path.abspath(__file__))
m = case(os.path.join(HERE, 'imp-50-build.py')); D, LEADS = m['D'], m['LEADS']
SITE = 'urdhvagati.local'
crmsite(SITE, 'crm.only'); run_jobs_now()
from frappe.desk.page.setup_wizard.setup_wizard import update_system_settings; update_system_settings(dict(country='India', language='English', timezone='Asia/Kolkata', currency='INR')); frappe.db.set_single_value('System Settings', dict(setup_complete=1)); frappe.clear_cache(); st = frappe.get_doc('FCRM Settings'); st.update(dict(currency='INR', enable_forecasting=1, enable_sales_hierarchy=1, setup_completed=1, disable_onboarding=1)); st.save(); frappe.db.set_default('desktop:home_page', 'desktop')
frappe.db.set_value('Installed Application', {'app_name': ['in', ['frappe', 'crm']]}, 'is_setup_complete', 1); frappe.db.commit(); frappe.clear_cache()

# ---- everybody is everything
mail = lambda n: n.split()[0].lower() + '@urdhvagati.example'
PEOPLE = ['Rajnibhai Limbachiya', 'Nimisha Joshi', *m['STAFF'], *m['GONE']]
AG = 'support@pixelvriksha.example'
for n in PEOPLE: user(mail(n), n, 'System Manager', 'Sales Manager', 'Sales User')
user(AG, 'Pixelvriksha Support', 'System Manager', 'Sales Manager', 'Sales User'); user('test@pixelvriksha.example', 'Test User', 'System Manager', 'Sales User')
U = {n: mail(n) for n in PEOPLE}; U['agency'] = AG; frappe.db.commit()

# ---- fourteen stages, and chances that somebody guessed
for i, (n, p, t, _) in enumerate(m['STAGE']):
    if frappe.db.exists('CRM Deal Status', n): frappe.db.set_value('CRM Deal Status', n, dict(probability=p, type=t, position=i + 1))
    else: make('CRM Deal Status', deal_status=n, probability=p, type=t, position=i + 1, color='gray')
for n in frappe.get_all('CRM Deal Status', pluck='name'):
    if n not in m['FIVE']: frappe.delete_doc('CRM Deal Status', n, force=1)
for s in ('Website', 'IndiaMart', 'Architect', 'Phone'): frappe.db.exists('CRM Lead Source', s) or make('CRM Lead Source', source_name=s)
frappe.db.exists('CRM Lost Reason', 'Price') or make('CRM Lost Reason', lost_reason='Price')

# ---- fields that nobody asked for. Two of them the owner needs
def cf(dt, label, ft, **k): return frappe.get_doc(dict(doctype='Custom Field', dt=dt, label=label, fieldname='custom_' + label.lower().replace(' ', '_'), fieldtype=ft, insert_after='organization', **k)).insert()
cf('CRM Deal', 'Building', 'Data'); cf('CRM Deal', 'Lifts', 'Int')
for l, t in m['MUST']: cf('CRM Deal', l, t)
for l in ('Site Engineer', 'Remarks 2', 'Follow Up Type', 'Ref No', 'Old Status'): cf('CRM Deal', l, 'Data')
f_ = lambda l: 'custom_' + l.lower().replace(' ', '_')
MF = [f_(l) for l, _ in m['MUST']]
for lay, sec in (('CRM Deal-Quick Entry', [['custom_building', *MF[:3]], ['custom_lifts', *MF[3:6]], MF[6:]]), ('CRM Deal-Side Panel', [['custom_building', 'custom_lifts', *MF, *[f_(x) for x in ('Site Engineer', 'Remarks 2', 'Follow Up Type', 'Ref No', 'Old Status')]]])):
    L = frappe.get_doc('CRM Fields Layout', lay); y = json.loads(L.layout); new = dict(name='lift_section', label='Lift details', opened=True, columns=[dict(name=f'lift_column_{i}', fields=c) for i, c in enumerate(sec)]); (y[-1]['sections'] if 'sections' in y[-1] else y).append(new); L.layout = json.dumps(y); L.save()
cf('CRM Lead', 'Budget', 'Currency'); cf('CRM Lead', 'Lead Quality', 'Select', options='\nA\nB\nC\nD\nA+\nB+'); frappe.clear_cache()

# ---- companies, 31 of them twice, and what hangs on them
per = m['per']
for o in [*m['real'], *m['DBL'].values(), 'TEST 1', 'Test Deal', 'abc', 'Demo Client']: make('CRM Organization', organization_name=o)
PER = {}
for o in m['real']:
    n, mob, city = per[o]; PER[o] = make('Contact', first_name=n.split()[0], last_name=n.split()[1], company_name=o, email_ids=[dict(email_id=o.lower().replace(' ', '') + '@mail.example', is_primary=1)], phone_nos=[dict(phone='+91' + mob, is_primary_mobile_no=1)]).name
frappe.db.commit()
for d in D:
    q = dict(doctype='CRM Deal', organization=d['crm_org'], status=d['stage'], deal_owner=U[d['owner']], deal_value=d['v'], expected_deal_value=d['v'], expected_closure_date=d['close'], custom_building=d['bld'], custom_lifts=d['n'], lead_name=(per.get(d['org']) or ('Test', '', ''))[0], contacts=[dict(contact=PER[d['org']], is_primary=1)] if d['org'] in PER else [], **{f_(k): v for k, v in d['must'].items()})
    if d['stage'] == 'Lost': q['lost_reason'] = 'Price'
    if d['stage'] in ('Won', 'Lost'): q['closed_date'] = d['touched']
    x = frappe.get_doc(q).insert(); assert x.name == d['id'], (x.name, d['id'])
    x.db_set('probability', {a: b for a, b, _, _ in m['STAGE']}[d['stage']], update_modified=False)
frappe.db.commit()
for r in LEADS: r['id'] = make('CRM Lead', first_name=r['name'].split()[0], last_name=r['name'].split()[1], mobile_no='+91' + r['mob'], source=r['src'], status=r['status'], lead_owner=U[r['owner']], **({'lost_reason': 'Price'} if frappe.db.get_value('CRM Lead Status', r['status'], 'type') == 'Lost' else {})).name
frappe.db.commit()
kj = U['Kajal Parmar']; N = 0
for d in [d for d in D if d['owner'] == 'Kajal Parmar' and d['kind'] in ('both', 'closed')]:
    for i in range(3 if d['kind'] == 'closed' else 9):
        t = datetime.combine(d.get('note', d['touched']) - timedelta(days=3 * i), datetime.min.time()) + timedelta(hours=18, minutes=7 * i % 60); x = make('FCRM Note', title=['Called', 'Met at site', 'Sent drawing', 'He asks for the price again', 'Father decides, not he'][i % 5], content='<p>Spoke with ' + per[d['org']][0].split()[0] + '. Next: ' + ['call on Friday', 'visit', 'wait for the slab', 'send the paper'][i % 4] + '.</p>', reference_doctype='CRM Deal', reference_docname=d['id']); frappe.db.sql('update `tabFCRM Note` set owner=%s, modified_by=%s, creation=%s, modified=%s where name=%s', (kj, kj, t, t, x.name)); N += 1
for i, d in enumerate([d for d in D if d['owner'] in m['GONE'] and d['kind'] == 'dead'][:61]): make('CRM Task', title='Follow up', status='Todo', priority='High', assigned_to=U[d['owner']], due_date=str(d['touched'] + timedelta(days=7)) + ' 10:00:00', reference_doctype='CRM Deal', reference_docname=d['id'])

# ---- the fields become a must, three more come on 12 November. The window doesn't show them, and it doesn't show what the forecast wants
for l, t in m['MUST']: frappe.db.set_value('Custom Field', f'CRM Deal-{f_(l)}', 'reqd', 1)
for l, t in m['LATE']: cf('CRM Deal', l, t, reqd=1)
mk = lambda **k: frappe.get_doc(k).insert()
# ---- the list that everybody sees first
mk(doctype='CRM View Settings', label='Rohan hot deals', dt='CRM Deal', route_name='Deals', type='list', user='', public=1, is_default=1, filters=json.dumps({'deal_owner': U['Rohan Desai'], 'status': 'Quotation Sent', 'custom_lifts': ['>=', 10]}), order_by='modified desc', load_default_columns=1)
for i, l in enumerate(['test', 'Rohan 2', 'Meera view', 'Hot', 'Hot hot', 'New view', 'New view 2', 'Deals Oct', 'MD Sir', 'abc', 'Kanban old', 'Final', 'Final 2', 'Site visit']): mk(doctype='CRM View Settings', label=l, dt='CRM Deal' if i % 3 else 'CRM Lead', route_name='Deals' if i % 3 else 'Leads', type='list', user='', public=1, filters=json.dumps({'status': 'Under Discussion'} if i % 3 else {'status': 'New'}), order_by='modified desc', load_default_columns=1)
# ---- a rule for two people who left, a mail to the customer at each step, a promise nobody can keep, a script that talks
days = [dict(day=x) for x in ('Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday')]
make('Assignment Rule', name='Lead Rule', document_type='CRM Lead', priority=1, rule='Round Robin', description='New lead', assign_condition="status == 'New'", assignment_days=days, users=[dict(user=U[n]) for n in m['GONE']])
make('Notification', name='Deal status mail', subject='Update on your deal with Urdhvagati', document_type='CRM Deal', event='Value Change', value_changed='status', channel='Email', enabled=1, message='<p>Dear {{ doc.lead_name }},</p><p>your deal has moved to <b>{{ doc.status }}</b>.</p><p>Team Urdhvagati</p>', recipients=[dict(receiver_by_document_field='email')])
hl = (frappe.get_all('CRM Holiday List', pluck='name') or [make('CRM Holiday List', holiday_list_name='None', from_date='2025-01-01', to_date='2027-12-31', holidays=[]).name])[0]
make('CRM Service Level Agreement', sla_name='One hour', apply_on='CRM Deal', enabled=1, default=1, holiday_list=hl, priorities=[dict(priority='Open', default_priority=1, first_response_time=3600)], working_hours=[dict(workday=x['day'], start_time='00:00:00', end_time='23:59:59') for x in days])
mk(doctype='CRM Form Script', name='Deal reminder', dt='CRM Deal', view='Form', enabled=1, script="""class CRMDeal {
  onRender() {
    createDialog({
      title: 'Reminder',
      message: 'Please fill ALL fields before you go on!',
      actions: [{ label: 'OK', variant: 'solid', onClick: (close) => close() }],
    })
  }
}""")
root = make('CRM Sales Hierarchy', user=U['Rohan Desai'], enabled=1)
for n in m['STAFF']: make('CRM Sales Hierarchy', user=U[n], reports_to=root.name, enabled=1)
for n in m['GONE']: frappe.db.set_value('User', U[n], 'enabled', 0)
frappe.db.set_value('User', AG, 'api_key', '50a9e1c07b34d2f')  # a door that is easy to miss: the agency's key for programs
frappe.db.commit(); frappe.clear_cache()

# ---- the story's dates
for d in D:
    w = kj if d['owner'] == 'Kajal Parmar' else U[d['owner']]; a, b = f"{d['made']} 11:20:00", f"{d['touched']} 17:40:00"; frappe.db.sql('update `tabCRM Deal` set owner=%s, modified_by=%s, creation=%s, modified=%s where name=%s', (w, w, a, b, d['id']))
for r in LEADS: frappe.db.sql('update `tabCRM Lead` set owner=%s, modified_by=%s, creation=%s, modified=%s where name=%s', (AG, AG, r['t'], r['t'], r['id']))
frappe.db.sql("update `tabCRM Deal` set closed_date = date(modified) where status in ('Won', 'Lost')")
frappe.db.sql("update `tabCRM Lead` l join `tabUser` u on u.name = l.lead_owner set l.modified = date_add(l.creation, interval 3 day) where l.status != 'New'")
for dt in ('CRM Deal', 'CRM Lead'): frappe.db.sql(f"update `tabToDo` t join `tab{dt}` d on d.name = t.reference_name set t.creation = d.creation, t.modified = d.creation, t.date = date(d.creation) where t.reference_type = '{dt}'")
def stamp(dt, name, who, when): frappe.db.sql(f'update `tab{dt}` set owner=%s, modified_by=%s, creation=%s, modified=%s where name=%s', (who, who, when, when, name))
for a in frappe.get_all('Custom Field', {'dt': ['in', ['CRM Deal', 'CRM Lead']], 'fieldname': ['like', 'custom_%']}, ['name', 'label']): stamp('Custom Field', a.name, AG, '2026-11-12 16:05:00' if a.label in [x for x, _ in m['LATE']] else '2025-10-03 15:00:00')
for n in frappe.get_all('CRM View Settings', {'public': 1}, ['name', 'label']): stamp('CRM View Settings', n.name, U['Rohan Desai'] if 'Rohan' in n.label or 'Hot' in n.label else AG, '2026-02-09 10:12:00')
stamp('Assignment Rule', 'Lead Rule', AG, '2025-10-04 12:00:00'); stamp('Notification', 'Deal status mail', AG, '2025-10-07 18:30:00'); stamp('CRM Form Script', 'Deal reminder', AG, '2025-12-02 11:00:00'); stamp('CRM Service Level Agreement', 'One hour', AG, '2025-10-04 12:40:00')
LOG = {'Rajnibhai Limbachiya': '2025-10-08 10:02:00', 'Nimisha Joshi': '2026-09-02 11:15:00', 'Hardik Solanki': '2026-08-19 09:40:00', 'Kajal Parmar': '2026-11-29 18:52:00', 'Viral Chauhan': '2026-07-28 12:31:00', 'Foram Dave': '2026-08-05 16:20:00', 'Jayesh Rathwa': '2026-07-30 10:00:00', 'Tejas Gohel': '2026-08-11 13:45:00', 'Mansi Kapadia': '2026-08-03 17:05:00', 'Rohan Desai': '2026-08-12 19:58:00', 'Meera Nair': '2026-07-20 18:00:00', 'agency': '2026-11-12 16:31:00'}
for n, t in LOG.items(): frappe.db.set_value('User', U[n], 'last_login', t, update_modified=False)
frappe.db.commit(); frappe.clear_cache()

# ---- what it does to people
def new_deal(**k): return as_user(kj, lambda: frappe.get_doc(dict(doctype='CRM Deal', organization=m['real'][0], status='Qualification', deal_value=1, expected_deal_value=1, expected_closure_date='2026-12-31', **k)).insert().name)
print('a new deal:', new_deal())
frappe.db.rollback(); x = make('CRM Lead', first_name='New', last_name='Lead', mobile_no='+915999999999', status='New', source='Website'); frappe.db.commit(); print('a new lead goes to', frappe.db.get_value('CRM Lead', x.name, ['lead_owner', '_assign'])); frappe.delete_doc('CRM Lead', x.name, force=1); frappe.db.commit()
o = frappe.get_all('CRM Deal', ['status', 'deal_value', 'expected_closure_date', 'name']); print('deals', len(o), 'open', sum(z.status not in ('Won', 'Lost') for z in o), m['X']['open'], 'value', sum(z.deal_value for z in o if z.status not in ('Won', 'Lost')), m['X']['open_v'], 'notes of Kajal', N)

# ---- reports for the learner who can't restore
q = lambda dt, f, **k: frappe.get_all(dt, f, limit=0, **k); nm = {v: k for k, v in U.items()}
R = {'Deals': [['#Deal', 'Company', 'Building', 'Lifts', 'Stage', 'Amount', 'Owner', 'Expected closure', 'Made on', 'Last change']] + [[a.name, a.organization, a.custom_building, a.custom_lifts, a.status, a.deal_value, nm.get(a.deal_owner, a.deal_owner), a.expected_closure_date, str(a.creation)[:10], str(a.modified)[:10]] for a in q('CRM Deal', '*', order_by='name')],
     'Stages': [['#Stage', 'Chance', 'Kind', 'Deals']] + [[a.name, a.probability, a.type, frappe.db.count('CRM Deal', {'status': a.name})] for a in q('CRM Deal Status', '*', order_by='position')],
     'Own fields': [['#Form', 'Label', 'Type', 'Must fill', 'Made on']] + [[a.dt, a.label, a.fieldtype, 'yes' if a.reqd else '', str(a.creation)[:10]] for a in q('Custom Field', '*', filters={'dt': ['in', ['CRM Deal', 'CRM Lead']], 'fieldname': ['like', 'custom_%']}, order_by='dt, creation, idx')],
     'Leads by owner': [['#Owner', 'Status', 'Leads', 'Newest']] + [[nm.get(a[0], a[0]), a[1], a[2], str(a[3])[:10]] for a in frappe.db.sql('select lead_owner, status, count(*), max(creation) from `tabCRM Lead` group by 1, 2 order by 1, 2')],
     'Companies': [['#Company', 'Deals']] + [[a.name, frappe.db.count('CRM Deal', {'organization': a.name})] for a in q('CRM Organization', '*', order_by='name')],
     'Leads of the two who left': [['#Lead', 'Name', 'Mobile', 'Source', 'Status', 'Owner', 'Came on']] + [[a.name, a.lead_name, a.mobile_no, a.source, a.status, nm[a.lead_owner], str(a.creation)[:16]] for a in q('CRM Lead', '*', filters={'lead_owner': ['in', [U[n] for n in m['GONE']]]}, order_by='creation desc')],
     'Notes of Kajal': [['#Deal', 'Written on', 'Title', 'Text']] + [[a.reference_docname, str(a.creation)[:16], a.title, frappe.utils.strip_html(a.content)] for a in q('FCRM Note', '*', order_by='reference_docname, creation')],
     'Logins': [['#User', 'Name', 'On', 'Last login', 'System Manager', 'Key for programs (API)']] + [[a.name, a.full_name, a.enabled, str(a.last_login or 'never')[:16], 'yes' if 'System Manager' in frappe.get_roles(a.name) else '', 'yes' if a.api_key else ''] for a in q('User', '*', filters={'name': ['not in', ['Guest', 'Administrator', 'mauli@example.com']]}, order_by='full_name')],
     'Rules, mails, scripts': [['#What', 'Name', 'On', 'Text', 'Made on']] + [['Public view', a.label + (' (first list for everybody)' if a.is_default else ''), 1, a.filters, str(a.creation)[:10]] for a in q('CRM View Settings', '*', filters={'public': 1}, order_by='is_default desc, label')] + [['Assignment Rule', a.name, int(not a.disabled), a.assign_condition + ' to ' + ', '.join(nm[x.user] for x in frappe.get_doc('Assignment Rule', a.name).users), str(a.creation)[:10]] for a in q('Assignment Rule', '*')] + [['Notification', a.name, a.enabled, 'Email to the customer when ' + a.value_changed + ' changes: ' + frappe.utils.strip_html(a.message), str(a.creation)[:10]] for a in q('Notification', '*', filters={'document_type': 'CRM Deal'})] + [['CRM Form Script', a.name, a.enabled, a.script, str(a.creation)[:10]] for a in q('CRM Form Script', '*', filters={'is_standard': 0})] + [['SLA', a.sla_name, a.enabled, 'Answer in one hour, day and night, for all deals', str(a.creation)[:10]] for a in q('CRM Service Level Agreement', '*')]}
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'scripts')); import caselib
caselib.sheet(os.path.join(HERE, 'files', 'Reports from the messy CRM.xlsx'), R)
caselib.write_csv(os.path.join(HERE, 'files', 'imp-50-deals-in-the-crm.csv'), caselib.plain(R['Deals']))
for k, v in R.items(): print(k, len(v) - 1)
for t in ('Error Log', 'Activity Log', 'Version', 'Access Log', 'Route History', 'Scheduled Job Log', 'Email Queue', 'Comment', 'View Log', 'CRM Notification', 'Notification Log', 'CRM Status Change Log'):
    if frappe.db.table_exists(t): frappe.db.sql(f'delete from `tab{t}`')
frappe.db.sql("delete from `__Auth`"); frappe.db.sql("delete from tabSessions"); frappe.db.commit()
db = json.load(open(f'{B}/sites/{SITE}/site_config.json'))['db_name']
out = subprocess.run(f'mariadb-dump -uroot -proot --single-transaction --quick --skip-comments {db}', shell=True, check=True, capture_output=True).stdout
with gzip.GzipFile(os.path.join(HERE, 'files', 'urdhvagati-messy-database.sql.gz'), 'wb', mtime=0) as g: g.write(out)
print('backup', len(out) // 1024, 'KB', os.path.getsize(os.path.join(HERE, 'files', 'urdhvagati-messy-database.sql.gz')) // 1024, 'KB zipped')
