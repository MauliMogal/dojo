"""Random clicks: every control, typing, Back, reload, odd answers from Sensei, another device that writes, a save file that fails now and then.
It looks for crashes, broken words ("undefined", "NaN") and pages that scroll sideways.
Run: python3 tests/test_random.py [seed] [steps for each screen]"""
import sys,random; from harness import *
seed=int(sys.argv[1]) if len(sys.argv)>1 else 1; steps=int(sys.argv[2]) if len(sys.argv)>2 else 100
random.seed(seed); serve(); errs=[]; found=[]
BAD=('undefined','NaN','[object','Invalid Date','null ')
WIDE="()=>{const W=document.documentElement.clientWidth;return document.documentElement.scrollWidth>W+1?document.documentElement.scrollWidth+' > '+W:''}"
# what a person could press now: in the open dialog, else in the session, else on the page
CONTROLS="""()=>{const top=document.querySelector('#wtry')||document.querySelector('#pal[open]')||document.querySelector('#dlg[open]')||(document.querySelector('#sess').hidden?document.body:document.querySelector('#sess'));
 return [...top.querySelectorAll('button,a,input:not([type=file]),select,textarea,summary')].map((e,i)=>{e.dataset.mk=i;return[i,e.tagName,e.dataset.do||e.dataset.on||e.dataset.in||e.getAttribute('href')||e.id||'',e.type||'',e.checkVisibility()&&e.getBoundingClientRect().width>0&&!e.disabled&&!e.readOnly&&!e.closest('[inert]')]}).filter(x=>x[4])}"""
# what Sensei might write, also when it forgets how
REPL=['[[from Riya Patel|WhatsApp|message]]\nGood morning!\n1. One\n2. Two\n\n[[from Sensei]]\nWhat first?\n[[options The quote|The bill]]\n[[ms M0]]','**Riya (call):** Yes?\n[[facts 3]]\n[[memo x]]','**Fix:** a thing\n[[check M3 pass 4 fix 2|look at ]]','| a | b |\n|---|---|\n| 1 | 2 |\n[[check M3: 9, 0]]\n[[handled 1, 2]]','[[from','Sort:\n1. A\n2. B\n[[pick X|Y]]','Name:\n1. A\n2. B\n[[fill]]','[[score 12 12 20 15 12 8]]\n[[retro ok]]\n[[ttfv 9]]','[[ms M1]]','[[from |]] [[from A|B|C|D]] text ]] [[','word '*900,'[[site x.frappe.cloud]] [[hours 2]] done','[[from Bhavesh Patel|voice note|curveball]]\n<b>Put</b> it "in"','{"kind":"service","off":"none","words":{"sell_open":7,"cash_open":"{amt} {bill}"},"why":null}','{"words":[]}','{oops}','[[score 9 9 14 12 8 5]]','[[score 13 13 21 17 12 8]]\n[[critical the books]]','[[score 13 13 21 17 12 8]]']
def step(p,st):
    r=random.random()
    if r>.9: p.evaluate("r=>{window.__replies=[r]}",random.choice(REPL))
    if r<.04: p.go_back(timeout=1500); return 'back'
    if r<.07: p.reload(); p.wait_for_timeout(500); return 'reload'
    if r<.10: p.keyboard.press('Escape'); return 'escape'
    if r<.12: p.keyboard.press('Control+k'); p.keyboard.type(random.choice(['kata','imp-1','gst','log','belt','zz'])); p.keyboard.press('Enter'); return 'search'
    if r<.15 and 'dojo/course' in st.d:
        d=copy.deepcopy(st.d['dojo/course']); c=random.choice(CO['cases'])['id']; d['cases'].setdefault(c,{'status':'active','ms':{},'checks':{},'inbox':[]}).setdefault('inbox',[]).append({'d':'2027-01-06','from':'Riya','kind':'message','t':'Hello "there"','done':False}); d['rev']=d.get('rev',0)+1; st.call('set','dojo/course',d); return 'the chat writes'
    if r<.17: st.fail=set() if st.fail else {'set'}; return 'the save file fails' if st.fail else 'the save file is back'
    els=[x for x in p.evaluate(CONTROLS) if x[2] not in ('shot','check','photo')]
    if not els: return 'nothing to press'
    i,tag,name,typ,_=random.choice(els); e=p.locator(f'[data-mk="{i}"]').first
    if tag=='TEXTAREA' or tag=='INPUT' and typ in ('text','search','url'): e.fill(random.choice(['2','abc','x.frappe.cloud','https://claude.ai/project/a','']),timeout=700); random.random()<.5 and p.keyboard.press('Enter')
    elif typ=='number': e.fill(random.choice(['1','0','20']),timeout=700)
    elif typ=='date': e.fill(random.choice(['2027-01-05','2026-12-25','2027-03-01']),timeout=700)
    elif tag=='SELECT': e.select_option(index=random.randrange(2),timeout=700)
    else: e.click(timeout=700)
    return tag.lower()+' '+name
def customers():
    s=mid(); J={'sell':[2,0,0,0,'alone'],'fix':[0,1,0,0,'help'],'move':[0,0,1,0,'skip'],'exp':[0,0,0,1,'']}
    for i,x in {'a1':{'name':'Tile trader, Rajkot','notes':'They sell tiles, wholesale and retail.','res':[{'who':'','at':1,'c':{'jobs':J,'bill':[5,2],'says':{'stock':2},'stuck':[['fix','Where?']],'left':[['count','lo_perm']],'day':'2027-01-05'}}]*2},'a2':{'lang':'Hindi','kind':'service'},'a3':{}}.items(): s.d['dojo/weeks/items/'+i]={'id':i,'made':1,'at':1,**x}
    return s
def wrong(how):
    s=Store({'dojo/state':LIVE_STATE,'dojo/course':full(1,False),'dojo/profile':{'name':'Mauli'}}); d=s.d['dojo/course']
    if how=='grading': d['belts']['White']={'grading':'failed','score':61,'d':'2026-12-27'}
    else: d['cases']['IMP-02']['score'].update(critical=True,total=60); d['cases']['IMP-01']['score']['total']=66
    return s
with sync_playwright() as pw:
    b=pw.chromium.launch()
    RUNS=[('halfway',1280,800,mid),('halfway',390,844,mid),('on day one',1280,800,fresh),('a new person',390,844,Store),('with customers',1280,800,customers),('with customers',390,844,customers),('with every belt',1280,800,lambda:Store({'dojo/state':LIVE_STATE,'dojo/course':full(5),'dojo/profile':{'name':'Mauli'}})),('a grading not passed',1280,800,lambda:wrong('grading')),('a critical failure',390,844,lambda:wrong('failure'))]
    for who,w,h,mk in RUNS:
        st=mk(); p=page(b,st,errs,w,h,date='2027-01-06T09:30:00'); before=len(found)
        for n in range(steps):
            if who=='with customers' and n%12==0 and p.locator('#sess').count(): p.evaluate("h=>{const x=document.querySelector('#wtry [data-do=wkclose]');if(x)x.click();location.hash=h}",random.choice(['week','week-a1','week-a1-site','week-a1-result','week-a2','week-a3'])); p.wait_for_timeout(60)
            if f':{PORT}' not in p.url or not p.locator('#sess').count(): p.goto(f'http://127.0.0.1:{PORT}/index.html'); p.wait_for_timeout(600)
            try: act=step(p,st)
            except Exception as x: act='(could not: '+str(x).split('\n')[0][:80]+')' # the control moved or went away: not a fault of the page
            p.wait_for_timeout(random.choice([5,15,60])); t=p.evaluate("document.body.innerText"); at=p.evaluate('location.hash')
            for x in BAD:
                if x in t: found.append((n,act,at,x,t[max(0,t.index(x)-60):t.index(x)+30].replace('\n',' ')))
            o=p.evaluate(WIDE)
            if o: found.append((n,act,at,'scrolls sideways',o))
            if errs: found.append((n,act,at,'crash',errs[:2])); errs.clear()
        ck(f'{steps} random steps at {w} px, {who}',len(found)==before,found[before:before+3]); p.context.close()
    b.close()
done(errs)
