"""First week: settings, the page to paste, Claude's part, the result, and a whole week in the try-out. Run: python3 tests/test_week.py"""
import re,base64
from harness import *
serve(); errs=[]
def code(jobs,**k): return 'First week on ERPNext: Riya\n20 of 23 jobs done.\n\nFW1:'+base64.b64encode(json.dumps({'v':1,'kit':'erp','jobs':jobs,'bill':k.get('bill',[]),'says':k.get('says',{}),'stuck':k.get('stuck',[]),'left':k.get('left',[]),'day':'2027-01-06'}).encode()).decode()
def weeks(st): return [v for k,v in st.d.items() if k.startswith('dojo/weeks/items/')]
def clip(p): return p.evaluate('navigator.clipboard.readText()')
def plan(t): return json.loads(re.search(r'/\*PLAN\*/(.*?)/\*END\*/',t,re.S).group(1))
def toast(p): p.wait_for_selector('#toasts :text-matches("\\\\S")'); return p.inner_text('#toasts')
def quiet(p): p.wait_for_function("()=>!document.querySelector('.wform [data-do=wkai][disabled]')")
W=json.load(open(ROOT/'app/data/first-week.json'))['words']; holes=lambda t: sorted(re.findall(r'\{\w+\}',t))

with sync_playwright() as pw:
    b=pw.chromium.launch(); st=mid(); p=page(b,st,errs,date='2027-01-06T09:30:00')
    # ---- a customer and the settings
    nav(p,'week'); ck('the page explains itself',p.is_visible('.winto') and p.is_visible('[data-do=wktry]') and p.evaluate("(async()=>{const i=document.querySelector('.winto img');await i.decode();return i.naturalWidth})()")>1000)
    do(p,'wknew'); p.wait_for_timeout(150); ck('a new customer opens, the name first',p.evaluate("document.activeElement.id")=='wName')
    p.keyboard.type('Tile trader, <b>Rajkot</b>'); p.keyboard.press('Tab'); p.wait_for_timeout(900); r=weeks(st)
    ck('it is saved, as one small document',len(r)==1 and r[0]['name']=='Tile trader, <b>Rajkot</b>' and p.inner_text('h1.wh')=='Tile trader, <b>Rajkot</b>',r); wid=r[0]['id']
    do(p,'wkset',f='out',v='note'); do(p,'wkset',f='in',v='receipt'); p.uncheck('[data-f=order]'); p.wait_for_timeout(80); ck('a bill for an order needs the order',p.is_disabled('[data-f=deliver]') and not p.is_checked('[data-f=deliver]'))
    p.fill('#wWa','91 90000 00000'); p.keyboard.press('Tab'); ck('billing and payments always stay',p.is_disabled('[data-f=sell]') and p.is_checked('[data-f=cash]'))
    p.click('.wwords summary'); p.wait_for_timeout(100); ck('only messages of their week',p.locator('#w-buyr_close').count()==1 and p.locator('#w-buy_close').count()==0 and p.locator('#w-order_open').count()==0 and p.locator('#w-rbill_open').count()==1)
    p.fill('#w-sell_open','Bhaiya, please send:'); p.keyboard.press('Tab'); p.fill('#w-cash_open','Here is my money.'); p.keyboard.press('Tab'); ck('a message must keep its places','{amt}' in toast(p) and '{amt}' in p.input_value('#w-cash_open'),p.inner_text('#toasts')); p.wait_for_timeout(900)
    r=weeks(st)[0]; ck('the settings are saved',(r['out'],r['in'],r['off'],r['wa'],r['words'])==('note','receipt',['order'],'91 90000 00000',{'sell_open':'Bhaiya, please send:'}),r)
    # ---- the page to paste
    nav(p,f'week-{wid}-site'); ck('six steps',p.locator('.wsteps>li').count()==6); do(p,'wkcopy'); ck('it says so','is copied' in toast(p)); t=clip(p); P=plan(t)
    ck('the page holds the settings',(P['id'],P['goodsOut'],P['goodsIn'],P['coach'],P['words'].get('sell_open'))==(wid,'note','receipt',{'name':'Mauli','wa':'91 90000 00000'},'Bhaiya, please send:') and {'order','deliver','delivern','dbill'}<=set(P['off']),P)
    ck('no name of the customer in the page','Rajkot' not in t); ck('ERPNext can save it: no two curly brackets in a row','{{' not in t and '{%' not in t and '{#' not in t); ck('it can only read',not re.search(r"method:|POST|PUT|DELETE|XMLHttpRequest|frappe\.call|\.save\(|\.submit\(|\.insert\(",t)); ck('it calls no other site',{u.split('/')[2] for u in re.findall(r'https?://[^\s\'"`),]+',t)}=={'github.com','wa.me'},re.findall(r'https?://[^\s\'"`)]+',t))
    p.fill('#wSite','https://practice-copy.frappe.cloud/desk?x=1'); p.keyboard.press('Tab'); p.wait_for_timeout(120); L=[a.get_attribute('href') for a in p.locator('.wsteps a.btn').all()]; ck('the address is cleaned and used',L==['https://practice-copy.frappe.cloud/desk/web-page/new?route=first-week&content_type=HTML&published=1&full_width=1','https://practice-copy.frappe.cloud/desk/web-page/first-week','https://practice-copy.frappe.cloud/first-week'],L)
    p.wait_for_timeout(900); ck('the address is never saved','practice-copy' not in json.dumps(st.d)); do(p,'wkinvite'); ck('the invitation has the link','https://practice-copy.frappe.cloud/first-week' in clip(p) and 'Mauli' in clip(p))
    nav(p,'week'); ck('the list says where it stands','On its way' in p.inner_text('.wrows'))
    # ---- a second device, a reload
    q=page(b,st,errs,390,844,date='2027-01-06T10:30:00'); nav(q,'week-'+wid); q.wait_for_timeout(300); ck('another device has it',q.input_value('#wWa')=='91 90000 00000'); q.fill('#wCoach','Mauli M'); q.keyboard.press('Tab'); q.wait_for_timeout(1300); nav(p,'week-'+wid); p.wait_for_timeout(200); ck('and the change comes back',p.input_value('#wCoach')=='Mauli M',p.input_value('#wCoach')); q.close()
    st.fail={'all'}; do(p,'wkset',f='out',v='bill'); p.wait_for_timeout(1000); ck('without a connection it says so','Not saved' in sync(p),sync(p)); st.fail=set(); p.wait_for_timeout(8600); ck('and saves later',weeks(st)[0]['out']=='bill' and 'Saved' in sync(p),sync(p))
    # ---- Claude reads the kickoff notes
    do(p,'wkai'); ck('it asks for notes first','kickoff' in toast(p)); p.fill('#wNotes','They repair ACs in offices. Four technicians. Bills go out after the work. No stock.'); p.keyboard.press('Tab')
    ans={'name':'Other name','kind':'service','out':'note','in':'bill','off':['igst','sell','nonsense'],'words':{'sell_open':'Good morning \u2014 please send a technician for:','cash_open':'Here is the money.','bank_open':'Paid bill {bill} by UPI: {amt}. Reference {ref}.','quote_open':'x'*400,'made_up':'no','owner':'The boss {{x}}','deliver_open':'The work at {cust} is done. Please bill it.'},'why':'No stock \u2014 so no stock jobs. Ask who takes payments.'}
    p.evaluate("r=>{window.__replies=[r]}",'Here you go:\n```json\n'+json.dumps(ans)+'\n```'); do(p,'wkai'); quiet(p); p.wait_for_timeout(900); r=weeks(st)[0]
    ck('Claude sets it up',(r['kind'],r['off'],r['name'])==('service',['igst'],'Tile trader, <b>Rajkot</b>') and r['why']=='No stock, so no stock jobs. Ask who takes payments.',r); ck('only sound messages are taken',r['words']=={'sell_open':'Good morning, please send a technician for:','bank_open':'Paid bill {bill} by UPI: {amt}. Reference {ref}.','deliver_open':'The work at {cust} is done. Please bill it.'},r['words'])
    s=p.evaluate("window.__said.slice(-1)[0][0].content"); ck('it gets the notes and the rules','They repair ACs' in s and 'Never copy names' in s and 'sell_open: ' in s and len(s)<9000,len(s)); p.locator('#toasts button',has_text='See them').last.click(); p.wait_for_timeout(100); ck('and shows them',p.is_visible('#w-sell_open')); ck('stock jobs are gone',p.locator('[data-f=move]').count()==0 and p.locator('[data-f=ret]').count()==0 and p.locator('[data-f=quote]').count()==1)
    p.evaluate("window.__replies=['Sorry, I can not.']"); do(p,'wkai'); quiet(p); ck('a bad answer changes nothing','did not work' in toast(p) and weeks(st)[0]['kind']=='service'); p.evaluate("window.__sampleErr='denied'"); do(p,'wkai'); quiet(p); p.wait_for_timeout(100); ck('a refusal is explained',len(p.inner_text('#toasts'))>10,p.inner_text('#toasts')); p.evaluate("window.__sampleErr=''")
    do(p,'wkplain'); p.wait_for_timeout(100); ck('the standard messages for services',p.input_value('#w-sell_open')==W['sell_open_s'] and p.input_value('#w-quote_open')==W['quote_open'],p.input_value('#w-sell_open')); p.locator('#toasts button').first.click(); p.wait_for_timeout(100); ck('undo brings them back','technician' in p.input_value('#w-sell_open'))
    # ---- another language
    p.evaluate("""()=>{window.claude.use=(u=>async n=>n!='sample'?u(n):async m=>{window.__said.push(m);const c=m[0].content,o=JSON.parse(c.slice(c.lastIndexOf('\\n{')+1));return{text:JSON.stringify(Object.fromEntries(Object.entries(o).map(([k,v])=>[k,'hi '+v])))}})(window.claude.use)}""")
    p.reload(); p.wait_for_timeout(800); p.add_script_tag(content="0"); nav(p,'week-'+wid); p.wait_for_timeout(200)
    p.evaluate("""()=>{window.__tr=1}"""); p.evaluate("window.__replies=[]")
    keys=[k for k in W if not (k.endswith('_s') and k[:-2] in ['sell_open','deliver_open']) and not (k+'_s' in W and k not in ['sell_open','deliver_open'])]
    src={**W,**weeks(st)[0]['words']}; parts=[keys[i:i+48] for i in range(0,len(keys),48)]
    p.evaluate("r=>{window.__replies=r}",[json.dumps({k:'\u0939 '+src[k] for k in x},ensure_ascii=False) for x in parts]); n0=p.evaluate('window.__said.length'); p.select_option('#wLang','Hindi'); p.wait_for_function("()=>document.querySelector('.wlang .stat')",timeout=9000); p.wait_for_timeout(900); r=weeks(st)[0]
    ck('every text is translated, in parts',p.evaluate('window.__said.length')-n0==len(parts) and r['tr']['lang']=='Hindi' and len(r['tr']['words'])==len(keys),(len(r['tr']['words']),len(keys),p.evaluate('window.__said.length')-n0)); nav(p,f'week-{wid}-site'); do(p,'wkcopy'); p.wait_for_timeout(200); P=plan(clip(p)); ck('the page speaks Hindi',P['lang']=='hi' and P['words']['sell_open'].startswith('\u0939 Good morning, please send a technician') and P['words']['order_open_s'].startswith('\u0939') and all(holes(P['words'][k])==holes(src[k]) for k in keys))
    nav(p,'week-'+wid); p.select_option('#wLang','English'); p.wait_for_timeout(100); ck('and English again','technician' in p.evaluate("document.querySelector('#w-sell_open').value") and not p.evaluate("document.querySelector('#w-sell_open').value").startswith('\u0939')); do(p,'wkset',f='kind',v='goods')
    # ---- the result
    p.click('.tabs a:last-child'); p.wait_for_timeout(100); p.fill('#wRes','Hello, all done!'); do(p,'wkres'); ck('a text without a result','no result' in toast(p))
    A={'sell':[4,1,0,0,'alone'],'fix':[0,1,0,0,'help'],'move':[0,0,1,0,'skip'],'exp':[0,0,0,1,''],'<b>x</b>':[9,9,9,9,'alone']}; p.fill('#wRes',code(A,says={'stock':3,'hsn':1,'evil':9},stuck=[['fix','Where is <b>Cancel</b>?'],['zz','x']],left=[['count','lo_perm']],bill=[6.2,2.1])); do(p,'wkres'); p.wait_for_timeout(100)
    ck('one of four alone',txt(p,'.wbig')=='1 of 4 jobs alone' and p.inner_text('.tabs small')=='1/4',txt(p,'.wbig')); a=p.inner_text('.wadv'); ck('advice from it','Correct the stock. Look at the roles' in a and '3 times' in a and 'HSN' in a and 'One more round' in a,a); ck('questions as they were typed','Where is <b>Cancel</b>?' in p.inner_text('.wstuck') and p.locator('.wstuck b').count()==0)
    p.fill('#wRes','\n'.join(re.sub(r'(.{60})',r'\1\n',code({'fix':[1,0,0,0,'alone'],'move':[1,0,0,0,'alone'],'exp':[1,0,0,0,'alone'],'sell':[1,0,0,0,'alone']})).split('\n'))); do(p,'wkres'); p.wait_for_timeout(100); ck('a second person can close the gaps, also with broken lines',txt(p,'.wbig')=='4 of 4 jobs alone',txt(p,'.wbig')); p.locator('.wwho').first.fill('Billing'); p.keyboard.press('Tab')
    do(p,'wkdel',i=1); p.wait_for_timeout(100); ck('a result can go',txt(p,'.wbig')=='1 of 4 jobs alone'); p.locator('#toasts button').first.click(); p.wait_for_timeout(900); ck('and come back',txt(p,'.wbig')=='4 of 4 jobs alone'); r=weeks(st)[0]; ck('no name of a person is kept','Riya' not in json.dumps(r) and [x['who'] for x in r['res']]==['Billing',''],r['res'])
    p.evaluate("window.__replies=['Show **Amend** first.']"); do(p,'wksensei'); p.wait_for_function("()=>/Show Amend first/.test((document.querySelector('#feed')||{}).innerText||'')"); m=p.evaluate("(()=>{const m=window.__said.slice(-1)[0];return m[m.length-1].content})()"); ck('Sensei plans the call','30-minute call' in m and 'Correct a wrong bill' in m and 'Show Amend first' in txt(p,'#feed'),(m[-100:],p.inner_text('#feed')[-300:])); s=p.evaluate("window.__said.slice(-1)[0][0].content"); ck('it knows that this is real work','MODE: real work, not a lesson' in s and 'Last call: Tile trader' in p.inner_text('.stop h1')); p.wait_for_timeout(700); n0=p.evaluate('window.__said.length'); do(p,'leave'); p.wait_for_timeout(200); nav(p,f'week-{wid}-result'); do(p,'wksensei'); p.wait_for_timeout(300); ck('the same result opens the same talk',p.evaluate('window.__said.length')==n0 and 'Show Amend first' in txt(p,'#feed')); do(p,'leave'); p.wait_for_timeout(200)
    nav(p,'week'); p.wait_for_timeout(200); ck('what to learn from all of them','Where champions need help' in p.inner_text('.wlearn')); do(p,'wkshare'); t=clip(p); ck('a text for the team, without names','2 people practised' in t and 'Correct a wrong bill: 1 of 2' in t and 'Rajkot' not in t,t)
    do(p,'wkmenu'); p.locator('#menu button',has_text='Remove').click(); p.wait_for_timeout(100); ck('removed',p.locator('.wrows').count()==0); p.locator('#toasts button').first.click(); p.wait_for_timeout(100); ck('undone',p.locator('.wrows li').count()==1)
    # ---- search, the menu, a plain file
    do(p,'search') if p.locator('[data-do=search]').count() else p.keyboard.press('Control+k'); p.wait_for_timeout(100); p.keyboard.type('first week'); p.wait_for_timeout(200); ck('search finds it','First week' in p.inner_text('#palR')); p.keyboard.press('Escape')
    p.close()

    # ---- a whole week in the try-out, first of a shop, then of a service business
    def play(p,jobs,mistakes):
        f=p.frames[-1]; f.wait_for_selector('[data-do=begin]'); f.locator('[data-do=begin]').click(); n=bad=0; R=[]
        for _ in range(400):
            if f.locator('.card.end').count(): break
            if f.locator('[data-do=go]').count(): f.locator('[data-do=go]').click(); p.wait_for_timeout(60); continue
            if not f.locator('.msg.cur').count(): p.wait_for_timeout(60); continue
            m=' '.join(f.locator('.msg.cur').last.inner_text().split()); done0=f.locator('.res').count()
            if f.locator('#ans').count() or f.locator('[data-do=pick]').count():
                f.locator('[data-do=demoOk]').click(); f.wait_for_selector('.pt tbody tr')
                if f.locator('#ans').count():
                    tot=f.locator('.pt tfoot td').last; v=tot.inner_text() if tot.count() else str(sum(float(x.split('\t')[-1].replace(',','')) for x in f.locator('.pt tbody tr').all_inner_texts() if x.split('\t')[0] in m)); f.locator('#ans').fill('1'); f.locator('[data-do=ans]').click(); f.wait_for_selector('.dock .st.re'); f.locator('#ans').fill(v); f.locator('[data-do=ans]').click()
                else: f.locator('[data-do=pick]',has_text=max((float(x.split('\t')[-1].replace(',','')),x.split('\t')[0]) for x in f.locator('.pt tbody tr').all_inner_texts())[1]).click()
            else:
                f.wait_for_selector('[data-do=demoOk]:enabled')
                if n%3==0: f.locator('[data-do=guide]').click(); f.locator('[data-do=demoBad]').click(); f.wait_for_selector('.miss li',timeout=6000); bad+=1; f.wait_for_selector('[data-do=demoOk]:enabled')
                f.locator('[data-do=demoOk]').click()
            f.wait_for_function('n=>document.querySelector("#first-week").shadowRoot.querySelectorAll(".res").length>n',arg=done0,timeout=8000); n+=1; R.append(m); f.wait_for_function('([m,n])=>{const r=document.querySelector("#first-week").shadowRoot,c=[...r.querySelectorAll(".msg.cur")].pop();return r.querySelector(".card.end,[data-do=go]")||c&&c.innerText.split(/\\s+/).join(" ").trim()!=m}',arg=[m,n],timeout=8000)
        ck(f'{jobs} jobs to the end',n==jobs and f.locator('.card.end').count()==1,(n,R[-1:])); ck('every mistake was seen',bad==mistakes,bad); f.locator('[data-do=copy]').click(); p.wait_for_timeout(150); t=clip(p); c=json.loads(base64.b64decode(t.split('FW1:')[1])); return R,c,t
    c=b.new_context(viewport={'width':1280,'height':800},reduced_motion='reduce'); st=fresh(); p=page(b,st,errs,ctx=c); nav(p,'week'); do(p,'wktry'); p.wait_for_timeout(500); ck('the app behind it rests',p.evaluate("document.querySelector('#app').inert")); R1,c1,t1=play(p,23,7); ck('the result counts the mistakes',c1['alone']==c1['n']-7-3 and c1['done']==c1['n'] and len(c1['jobs'])>14,c1)
    ck('no names in the code','Suryatej' not in base64.b64decode(t1.split('FW1:')[1]).decode()); do(p,'wkclose'); ck('closed',p.locator('#wtry').count()==0 and not p.evaluate("document.querySelector('#app').inert")); ck('nothing was saved',not weeks(st))
    do(p,'wknew'); p.wait_for_timeout(100); do(p,'wkset',f='kind',v='service'); do(p,'wktry'); p.wait_for_timeout(500); R2,c2,_=play(p,15,4); s=' '.join(R2); ck('a service business has no goods','tempo' not in s and 'Steel' not in s and 'The work for' in s and not {'buy','move','ret'}&set(c2['jobs']),s); do(p,'wkclose'); p.wait_for_timeout(100)
    p.click('.tabs a:last-child'); p.fill('#wRes',t1); do(p,'wkres'); p.wait_for_timeout(100); ck('Dojo reads what the page writes',p.locator('.wbig').count()==1 and txt(p,'.wbig').startswith(str(sum(1 for v in c1['jobs'].values() if v[4]=='alone'))+' of '),txt(p,'.wbig')); p.close()
    # ---- a guest, and Dojo without Claude
    st=mid(); p=page(b,st,errs,guest='g1'); nav(p,'week'); do(p,'wknew'); p.wait_for_timeout(900); ck('a teammate has their own list',[k for k in st.d if '/weeks/' in k and k.startswith('data/users/g1/')] and not weeks(st),[k for k in st.d if 'weeks' in k]); st.fail={'set'}; p.close(); p=page(b,st,errs,guest='g1',viewer=True); nav(p,'week'); do(p,'wknew'); p.wait_for_timeout(900); ck('who can only look is told so','you can only view' in sync(p),sync(p)); st.fail=set(); p.close()
    p=page(b,fresh(),errs,nosample=True); nav(p,'week'); do(p,'wknew'); p.fill('#wNotes','They sell tiles in Rajkot, wholesale and retail.'); p.keyboard.press('Tab'); do(p,'wkai'); ck('without Claude it says so','needs Claude' in toast(p)); b.close()
done(errs)
