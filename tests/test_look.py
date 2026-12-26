"""Layout and accessibility: no sideways scroll at eight widths, readable in light and dark, big enough to tap, axe-core.
Run: python3 tests/test_look.py. For the axe part: npm i axe-core, then AXE=node_modules/axe-core/axe.min.js"""
import os; from harness import *
AXE=next((p for p in (os.environ.get('AXE'),'node_modules/axe-core/axe.min.js','/tmp/axe/node_modules/axe-core/axe.min.js') if p and os.path.exists(p)),None)
PAGES=['today','clients','client-imp-08','client-imp-08-messages','client-imp-08-pack','client-imp-08-notes','client-imp-01','client-gr-y','belts','progress','team','week','week-a1','week-a1-site','week-a1-result','week-a2','week-a3','week-a3-site','week-a3-result','week-a4','week-a4-site','stations','tickets','preferences']
WIDE="""()=>{const W=document.documentElement.clientWidth;const bad=[];if(document.documentElement.scrollWidth>W+1)bad.push('page '+document.documentElement.scrollWidth+'>'+W);
 for(const e of document.querySelectorAll('body *')){if(!e.checkVisibility||!e.checkVisibility()||e.closest('.seg,.tw,.tabs,.helps,[inert]'))continue;const r=e.getBoundingClientRect();if(r.width&&r.right>W+1.5&&!e.closest('.skip,.toasts'))bad.push(e.tagName+'.'+e.className+' '+Math.round(r.right));}
 return bad.slice(0,5)}"""
SMALL="""()=>[...document.querySelectorAll('body *')].filter(e=>e.checkVisibility()&&!e.closest('[inert]')&&[...e.childNodes].some(n=>n.nodeType==3&&n.nodeValue.trim())&&parseFloat(getComputedStyle(e).fontSize)<11).map(e=>e.className||e.tagName).slice(0,5)"""
# links in text, plates, ticks and switches are left out: ticks have a 40 px area around them, a switch and a tick box sit in their label
TAP="""()=>[...document.querySelectorAll('button,a,input,select,summary,textarea')].filter(e=>e.checkVisibility()&&!e.closest('[inert]')&&!e.matches('.link,.crumbs a,.plate,h2 a,.skip,.ms .tick,.switch,.ck input')).map(e=>[e,e.getBoundingClientRect()]).filter(([e,r])=>r.width&&(r.height<24||r.width<24)).map(([e,r])=>(e.className||e.tagName)+' '+Math.round(r.width)+'x'+Math.round(r.height)).filter((x,i,a)=>a.indexOf(x)==i).slice(0,6)"""
def axe(p,name):
    if not AXE: return
    r=p.evaluate("async()=>{const r=await axe.run(document,{runOnly:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa','best-practice'],rules:{region:{enabled:false}}});return r.violations.map(v=>v.id+' ('+v.impact+'): '+v.nodes.slice(0,2).map(n=>n.target.join(' ')+' '+(n.any[0]?n.any[0].message.slice(0,110):'')).join(' | '))}")
    ck('axe '+name,not r,r)
serve(); errs=[]
with sync_playwright() as pw:
    b=pw.chromium.launch(); src=open(AXE).read() if AXE else ''
    def opened(p):
        yield 'hours menu',lambda:do(p,'hours')
        yield 'hours',lambda:hform(p)
        yield 'station',lambda:p.evaluate("document.querySelector('[data-do=node]').click()")
        yield 'help',lambda:p.evaluate("document.querySelector('[data-do=help]').click()")
        yield 'search',lambda:p.keyboard.press('Control+k')
    names={'owner1':'Mauli Mogal','u2':'Asha Kulkarni','u3':'Ritvik Rao'}
    LONGNAME='Tile and sanitaryware trader with two godowns, Rajkot west'
    RES=lambda who,**j:{'who':who,'at':1,'c':{'jobs':{k:[1,0,0,0,v] for k,v in j.items()},'bill':[6.2,2.1],'says':{'stock':4,'hsn':1},'stuck':[['ret','Where do I type that one tile was broken on the way and the customer wants the money back?']],'left':[['count','lo_perm']],'day':'2027-01-05'}}
    def store():
        s=mid(); s.d.update({'dojo/weeks/items/a1':{'id':'a1','made':2,'at':5,'name':LONGNAME,'kind':'goods','out':'note','in':'receipt','off':['igst'],'lang':'English','words':{'sell_open':'Bhaiya, please send this today:'},'notes':'Two godowns.','why':'No customers in other states, so no IGST job. Ask who books the goods at the second godown.','copied':1799100000000,'res':[RES('Billing',sell='alone',cash='alone',igst='help',quote='alone',ret='skip'),RES('',buy='alone',move='help',count='',sell='help')]},'dojo/weeks/items/a3':{'id':'a3','made':3,'at':5,'kit':'crm','name':'Water purifiers for shops and offices, Nashik','off':['cnote'],'lang':'English','words':{},'res':[{'who':'Sales','at':1,'c':{'kit':'crm','jobs':{'lead':[3,0,0,0,'alone'],'lost':[0,1,0,0,'help'],'conv':[0,0,1,0,'skip']},'bill':[4,2],'says':{'forecast':3},'stuck':[],'left':[['amt','lo_amt'],['give','lo_who']],'day':'2027-01-05'}}]},'dojo/weeks/items/a4':{'id':'a4','made':4,'at':5,'kit':'hd','name':'Lift repair, Thane','off':[],'lang':'Marathi','words':{},'res':[]},'dojo/weeks/items/a2':{'id':'a2','made':1,'at':5,'name':'','kind':'service','off':[],'lang':'Hindi','words':{},'res':[]}}); s.d.update({'team/u2':{'belt':'White','live':7,'now':{'c':'IMP-09','d':6,'n':10},'week':6,'day':'2027-01-05'},'team/u3':{'belt':'','live':2,'now':None,'week':0,'day':''}}); return s
    for w,h,s in ((320,640,'light'),(360,740,'dark'),(390,844,'light'),(600,900,'light'),(720,900,'light'),(860,900,'dark'),(1024,768,'light'),(1280,800,'light'),(1280,800,'dark'),(1680,1000,'light')):
        p=page(b,store(),errs,w,h,s,date='2027-01-06T09:30:00',names=names,wait=2300)
        if src: p.evaluate(src)
        for v in PAGES:
            nav(p,v); p.wait_for_timeout(250 if 'pack' in v else 0); r=p.evaluate(WIDE); ck(f'{w} {s} {v}: fits',not r,r)
            t=p.evaluate(SMALL); ck(f'{w} {s} {v}: text size',not t,t) if t else None
            if w<500: t=p.evaluate(TAP); ck(f'{w} {v}: tap size',not t,t)
            if w in (390,1280): axe(p,f'{w} {s} {v}')
        INSIDE="()=>{const R=document.querySelector('#first-week').shadowRoot,W=innerWidth;return [...R.querySelectorAll('*')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&e.checkVisibility()&&!e.closest('.pt,svg')&&(r.right>W+1.5||parseFloat(getComputedStyle(e).fontSize)<11&&e.textContent.trim())}).map(e=>e.className+' '+Math.round(e.getBoundingClientRect().right)).slice(0,5)}"
        # the try-out of First week: all four apps on a phone and on a laptop, one of them on the other sizes
        KITS=['ERPNext','Frappe HR','Frappe CRM','Helpdesk']; turn=globals().get('turn',-1)+1; globals()['turn']=turn
        for app in KITS if w in (390,1280) else [KITS[turn%4]]:
            nav(p,'week'); do(p,'wktrymenu'); p.wait_for_timeout(80); p.locator('[role=menuitem]',has_text=app).click(); p.wait_for_timeout(500); f=p.frames[-1]; f.locator('[data-do=begin]').click(); f.wait_for_selector('.msg.cur'); f.locator('[data-do=guide]').click(); f.locator('[data-do=demoBad]').first.click(); f.wait_for_selector('.miss li',timeout=9000)
            r=f.evaluate(INSIDE); ck(f'{w} {s} try-out {app}: fits',not r,r)
            for tab in ('jobs','team','talk'): f.locator(f'[data-do=tab][data-v={tab}]').click(); p.wait_for_timeout(80); r=f.evaluate(INSIDE); ck(f'{w} {s} try-out {app}, {tab}: fits',not r,r)
            if src and w in (390,1280): f.evaluate(src); axe(f,f'{w} {s} try-out {app}'); axe(p,f'{w} {s} the bar above it')
            do(p,'wkclose')
        nav(p,'today')
        for n,f in opened(p):
            f(); p.wait_for_timeout(260); r=p.evaluate(WIDE); ck(f'{w} {s} dialog {n}: fits',not r,r)
            if w in (390,1280): axe(p,f'{w} {s} dialog {n}')
            p.keyboard.press('Escape'); p.wait_for_timeout(60)
        p.evaluate("window.__replies=['Sort these.\\n1. Customer master with a long name\\n2. Sales Invoice\\n3. Item\\n\\n| Account | Debit | Credit |\\n|---|---|---|\\n| Temporary Opening | 1,20,000 | 0 |\\n[[pick Master|Transaction|Neither of the two]]']"); do(p,'randori'); p.wait_for_function("()=>document.querySelector('#send').getAttribute('aria-label')=='Send'"); p.wait_for_timeout(150); r=p.evaluate(WIDE); ck(f'{w} {s} session: fits',not r,r)
        if w<500: t=p.evaluate(TAP); ck(f'{w} session: tap size',not t,t)
        if w in (390,1280): axe(p,f'{w} {s} session')
        # the client room, with voices, a table, files, choices, and each part of its panel
        do(p,'leave'); p.wait_for_timeout(120); p.evaluate("window.__replies=['[[from Vasudha Rathi|WhatsApp|message]]\\nThe bride wants the maroon jacket in M. The sheet said 2.\\n1. One is with the tailor\\n2. One I can not find\\n\\n[[from CA Dinesh Khandal|email]]\\nPlease confirm the rate.\\n\\n[[from Sensei]]\\nTwo things at once.\\n\\n| Jacket | Sheet | Shelf |\\n|---|---|---|\\n| Maroon, size M, with mirror work | 2 | 0 |\\n\\nWhat first?\\n[[options Count the shelf again|Answer the bride today|Ask Payal]]\\n[[ms M4]]']"); do(p,'room'); p.wait_for_function("()=>document.querySelector('#send').getAttribute('aria-label')=='Send'"); p.set_input_files('#file',[{'name':'a very long name of a stock balance export from the site 2027-01-06.csv','mimeType':'text/csv','buffer':b'a,b'}]); p.wait_for_timeout(200)
        r=p.evaluate(WIDE); ck(f'{w} {s} room: fits',not r,r); t=p.evaluate(SMALL); ck(f'{w} {s} room: text size',not t,t) if t else None
        if w<500: t=p.evaluate(TAP); ck(f'{w} room: tap size',not t,t)
        if w in (390,1280): axe(p,f'{w} {s} room')
        if w<=1000: do(p,'info'); p.wait_for_timeout(80)
        for tab in ('pack','mail','notes','steps'):
            do(p,'rt',v=tab); p.wait_for_timeout(250 if tab=='pack' else 60); r=p.evaluate(WIDE); ck(f'{w} {s} room, {tab}: fits',not r,r)
            if w<500: t=p.evaluate(TAP); ck(f'{w} room, {tab}: tap size',not t,t)
            if w in (390,1280): axe(p,f'{w} {s} room, {tab}')
        p.context.close()
    # the longest names, a full team, the belt day, the first page: at a phone and a laptop
    LONG='Venkatanarasimharajuvaripeta Subramaniam'
    for w,h,s in ((320,640,'light'),(390,844,'dark'),(1280,800,'light')):
        st=mid(); st.d['dojo/profile']['name']=LONG; nm={'owner1':LONG}
        for i in range(24): nm[f'p{i}']=['Asha Kulkarni','Bartholomew-Alexander Featherstonehaugh','Li','Ritvik'][i%4]; st.d[f'team/p{i}']={'belt':['White','White','White','Yellow',''][i%5],'live':i,'now':{'c':'IMP-30','d':3,'n':10} if i%2 else None,'week':i%8,'day':'2027-01-05'}
        p=page(b,st,errs,w,h,s,date='2027-01-06T09:30:00',names=nm,wait=2300)
        if src: p.evaluate(src)
        r=p.evaluate(WIDE); ck(f'{w} long names, Today: fits',not r,r)
        for v in ('team','preferences','belts'):
            nav(p,v); p.wait_for_timeout(150)
            if v=='preferences': p.locator('.more summary').click()
            r=p.evaluate(WIDE); ck(f'{w} long names, {v}: fits',not r,r)
            if w>320: axe(p,f'{w} {s} long names, {v}')
            if v=='team': ck(f'{w} team plates keep their width',p.evaluate("Math.min(...[...document.querySelectorAll('.tw2 .plate')].map(e=>e.offsetWidth))")>=40)
        p.context.close()
        p=page(b,Store({'dojo/state':LIVE_STATE,'dojo/course':full(5),'dojo/profile':{'name':LONG}}),errs,w,h,s,ls={'dojo-belts':['White']},wait=2600); r=p.evaluate(WIDE); ck(f'{w} belt day: fits',not r and p.locator('#dlg').is_visible(),r)
        if src and w>320: p.evaluate(src); axe(p,f'{w} {s} belt day')
        p.context.close()
        p=page(b,Store(),errs,w,h,s,guest='g-long-1234567'); r=p.evaluate(WIDE); ck(f'{w} welcome: fits',not r,r)
        if src and w>320: p.evaluate(src); axe(p,f'{w} {s} welcome')
        p.context.close()
    # keyboard only: from the top of the page into a session and back
    p=page(b,mid(),errs,date='2027-01-06T09:30:00'); p.keyboard.press('Tab'); ck('first Tab: skip link',p.evaluate("document.activeElement.dataset.do")=='skip'); p.keyboard.press('Enter'); ck('skip link jumps to the page',p.evaluate("document.activeElement.id")=='main')
    p.keyboard.press('Tab'); ck('focus is visible',p.evaluate("getComputedStyle(document.activeElement).outlineStyle")!='none')
    do(p,'kata'); p.wait_for_timeout(300); ck('the page behind a session is out of reach',p.evaluate("document.querySelector('#app').inert") and p.evaluate("document.activeElement.id")=='inp')
    b.close()
if not AXE: print('axe-core not found: accessibility rules were not checked')
done(errs)
