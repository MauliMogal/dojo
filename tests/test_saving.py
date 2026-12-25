"""Saving: two devices, a chat that writes at the same moment, a store that is down, an old save, a new person.
Run: python3 tests/test_saving.py"""
from harness import *
def bump(st,path,f):
    """What a Learn chat does: read, change, rev + 1, write."""
    d=copy.deepcopy(st.d[path]); f(d); d['rev']+=1; st.call('set',path,d)
C='dojo/course'
serve(); errs=[]
def writes(st): return [x for x in st.log if not x[0].startswith('team/')]
with sync_playwright() as pw:
    b=pw.chromium.launch()
    st=fresh(); a=page(b,st,errs); ck('loads the save',sync(a)=='Saved',sync(a)); ck('no write on load',not writes(st),st.log); ck('no "news" on the first load',a.locator('.toast').count()==0)
    client(a,'IMP-01'); tick(a,'IMP-01','M0'); a.wait_for_timeout(900); ck('milestone saved','M0' in st.d[C]['cases']['IMP-01']['ms']); ck('Library untouched',st.d['dojo/state']['xp']==110 and st.d['dojo/state']['nodes']['ERP-01']['l']==3)
    bump(st,C,lambda d:d['cases']['IMP-01'].setdefault('inbox',[]).append({'d':'2026-12-25','from':'Riya','kind':'message','t':'Hello from the chat','done':False})); nav(a,'client-imp-01-messages'); a.wait_for_timeout(600); ck('a chat message shows in the app','Hello from the chat' in a.inner_text('#page')); ck('and the app says so','Riya sent you a message' in a.inner_text('#toasts'),a.inner_text('#toasts')); client(a,'IMP-01')
    # the same moment: the chat scores while the app ticks
    st.fail={'get','list'}; tick(a,'IMP-01','M1'); d=copy.deepcopy(st.d[C]); d['cases']['IMP-01']['ms']['M2']='2026-12-25'; d['cases']['IMP-01']['facts']=5; d['hours']=[{'d':'2026-12-25','h':2,'c':'IMP-01'}]; d['rev']+=1; st.call('set',C,d); a.wait_for_timeout(700); ck('says when it could not save','Not saved' in sync(a),sync(a)); st.fail=set(); a.wait_for_timeout(9500)
    c=st.d[C]['cases']['IMP-01']; ck('both changes survive',set(c['ms'])=={'M0','M1','M2'} and c['facts']==5 and len(st.d[C]['hours'])==1,c); ck('the app shows both',on(a)==3,on(a))
    # two devices, the second one was asleep
    p2=page(b,st,errs,w=390,h=800); p2.evaluate("()=>{window.__real=window.__srv;window.__srv=async()=>({err:'unavailable'})}")
    tick(a,'IMP-01','M3'); a.wait_for_timeout(900); client(p2,'IMP-01'); tick(p2,'IMP-01','M4'); p2.wait_for_timeout(700); ck('the phone shows it is not saved',p2.is_visible('#mSync'))
    p2.evaluate("()=>{window.__srv=window.__real}"); p2.wait_for_timeout(9000); ck('a late phone overwrites nothing',set(st.d[C]['cases']['IMP-01']['ms'])=={'M0','M1','M2','M3','M4'},st.d[C]['cases']['IMP-01']['ms']); a.wait_for_timeout(400); ck('the laptop sees the phone tick',on(a)==5,on(a)); ck('the phone is calm again',not p2.is_visible('#mSync'))
    tick(a,'IMP-01','M4'); a.wait_for_timeout(1200); ck('an untick really deletes','M4' not in st.d[C]['cases']['IMP-01']['ms']); p2.wait_for_timeout(400); ck('the phone sees the untick',on(p2)==4,on(p2))
    a.locator('.toast button').click(); a.wait_for_timeout(1200); ck('undo brings it back everywhere','M4' in st.d[C]['cases']['IMP-01']['ms'] and on(a)==5)
    # the chat closes a message while the app adds hours
    bump(st,C,lambda d:d['cases']['IMP-01']['inbox'][0].update(done=True)); hform(a); a.fill('#hH','1.5'); a.click('#hF [type=submit]'); a.wait_for_timeout(1200); d=st.d[C]; ck('hours and message both kept',len(d['hours'])==2 and d['cases']['IMP-01']['inbox'][0]['done'],d['hours'])
    # a click before the store has answered
    st=fresh(); st.d[C]['cases']={'IMP-01':{'status':'active','ms':{'M0':'2026-12-25'},'checks':{},'inbox':[]}}; st.d[C]['rev']=9; st.delay=1.2; q=page(b,st,errs,wait=300); client(q,'IMP-02'); tick(q,'IMP-02','M0'); q.wait_for_timeout(5500); st.delay=0; q.wait_for_timeout(2500); d=st.d[C]['cases']; ck('an early click keeps the old progress',d.get('IMP-01',{}).get('ms') and d.get('IMP-02',{}).get('ms'),d)
    # down from the start, then up
    st=fresh(); st.d[C]['rev']=4; st.fail={'all'}; q=page(b,st,errs); client(q,'IMP-01'); tick(q,'IMP-01','M0'); q.wait_for_timeout(300); st.fail=set(); q.wait_for_timeout(2500); ck('recovers by itself','M0' in st.d[C]['cases'].get('IMP-01',{}).get('ms',{}),sync(q)); ck('Library is safe',st.d['dojo/state']['xp']==110)
    # work offline, close, the chat writes, open again on the same device
    st=fresh(); ctx=b.new_context(); q=page(b,st,errs,ctx=ctx); st.fail={'all'}; client(q,'IMP-01'); tick(q,'IMP-01','M0'); q.wait_for_timeout(600); q.close(); st.fail=set(); bump(st,C,lambda d:d['cases'].update({'IMP-02':{'status':'active','ms':{'M0':'2026-12-26'},'checks':{},'inbox':[]}})); q=page(b,st,errs,ctx=ctx); q.wait_for_timeout(1200); d=st.d[C]; ck('an offline tick survives a reopen',d['cases'].get('IMP-01',{}).get('ms'),d); ck('and the chat work too',d['cases'].get('IMP-02',{}).get('ms'),d)
    # a new person
    st=Store(); q=page(b,st,errs); ck('new person: nothing written on load',not st.log,st.log); ck('new person: welcome','What should Sensei call you' in q.inner_text('#page'),q.inner_text('#page')[:200]); client(q,'IMP-01'); tick(q,'IMP-01','M0'); q.wait_for_timeout(900); ck('new person: first save','M0' in st.d.get(C,{}).get('cases',{}).get('IMP-01',{}).get('ms',{}),st.d)
    # the save file of the first version
    st=Store({'naval/state':LIVE_STATE,'naval/profile':{'name':'Mauli','photo':None}}); q=page(b,st,errs,wait=1300); ck('an old save moves once',st.d.get('dojo/state',{}).get('xp')==110 and st.d.get('dojo/profile',{}).get('name')=='Mauli' and 'naval/state' in st.d)
    # XP from both sides
    st=fresh(); q=page(b,st,errs,replies=['Well done.\n[[xp 10]]\n[[level NXT-01 2]]']); st.fail={'get','list'}; q.locator('[data-do=node]').first.click(); do(q,'learn'); q.wait_for_timeout(700); d=copy.deepcopy(st.d['dojo/state']); d['xp']+=30; d['nodes']['ACC-01']={'l':1}; d['rev']+=1; st.call('set','dojo/state',d); st.fail=set(); q.wait_for_timeout(9500); d=st.d['dojo/state']; ck('XP from chat and app add up',d['xp']==150 and 'ACC-01' in d['nodes'] and d['nodes'].get('NXT-01',{}).get('l')==2,(d['xp'],d['nodes']))
    # a backup, restored in an empty copy of the app, then once more, then on top of other work
    st=mid(); st.d['dojo/notes/items/IMP-08']={'t':'Ask Vasudha about sizes','at':5}; q=page(b,st,errs); do(q,'appmenu'); q.locator('#menu button',has_text='Copy a backup').click(); q.wait_for_timeout(150); txt=q.evaluate('navigator.clipboard.readText()'); ck('the backup can be read by a person','Tantuvika' in txt or 'IMP-08' in txt); full_=st
    def restore(p):
        nav(p,'preferences')
        if not p.locator('#impTxt').is_visible(): p.locator('.more summary').click()
        p.fill('#impTxt',txt); do(p,'import'); p.wait_for_timeout(1300)
    st=Store(); q=page(b,st,errs); q.fill('#hName','Mauli'); q.keyboard.press('Enter'); q.wait_for_timeout(100); q.keyboard.press('Escape'); restore(q); A,B=full_.d[C],st.d[C]; strip=lambda d:{k:v for k,v in d.items() if k not in ('rev','at')}
    ck('restored: clients, scores, hours, belts',all(A[k]==B[k] for k in ('cases','belts','kata','randori','current')) and sorted(map(str,A['hours']))==sorted(map(str,B['hours'])),{k:A[k]==B[k] for k in A}); ck('restored: the Library',all(full_.d['dojo/state'][k]==st.d['dojo/state'][k] for k in ('xp','game','nodes','cases','mistakes','log','days')),st.d['dojo/state'].get('xp')); ck('the box stays open after a repaint',q.locator('#impTxt').is_visible()); ck('restored: notes',st.d.get('dojo/notes/items/IMP-08',{}).get('t')=='Ask Vasudha about sizes',st.d.get('dojo/notes/items/IMP-08')); ck('and it says so','6 clients live, 38 hours, 21 stations' in q.inner_text('#toasts') or 'Restored' in q.inner_text('#toasts'),q.inner_text('#toasts'))
    x=copy.deepcopy(st.d); restore(q); ck('twice changes nothing',strip(x[C])==strip(st.d[C]) and strip(x['dojo/state'])==strip(st.d['dojo/state']))
    st=fresh(); st.d['dojo/notes/items/IMP-08']={'t':'My newer note','at':9}; st.d[C]['cases']={'IMP-01':{'status':'done','ms':{'M0':'2027-01-08'},'score':{'total':95,'areas':[15,15,24,19,13,9],'critical':False,'d':'2027-01-08'}},'IMP-15':{'status':'active','ms':{'M0':'2027-01-09'}}}; st.d[C]['hours']=[{'d':'2027-01-09','h':3,'c':'IMP-15'}]; st.d['dojo/state']['xp']=5000; q=page(b,st,errs); restore(q); d=st.d[C]; ck('restoring adds to newer work, and never takes any away',d['cases']['IMP-01']['score']['total']==95 and 'IMP-15' in d['cases'] and d['cases']['IMP-08']['ms'] and len(d['hours'])==9 and st.d['dojo/state']['xp']==5000,(d['cases']['IMP-01']['score'],len(d['hours']))); ck('and joins the notes',st.d['dojo/notes/items/IMP-08']['t']=='My newer note\n\nAsk Vasudha about sizes',st.d['dojo/notes/items/IMP-08']['t'])
    q.fill('#impTxt','DOJO-SAVE {broken'); do(q,'import'); q.wait_for_timeout(200); ck('a cut backup is refused','Nothing to restore' in q.inner_text('#toasts')); q.context.close()
    # notes: the store is down while you write; a second device; closed before it was saved
    st=fresh(); ctx=b.new_context(); q=page(b,st,errs,ctx=ctx); nav(q,'client-imp-01-notes'); st.fail={'set'}; q.fill('.jot','written while offline'); q.wait_for_timeout(1100); ck('a note says when it is not saved','Not saved' in sync(q),sync(q)); st.fail=set(); q.wait_for_timeout(8600); ck('and is saved later',st.d.get('dojo/notes/items/IMP-01',{}).get('t')=='written while offline' and sync(q)=='Saved',sync(q))
    q2=page(b,st,errs); nav(q2,'client-imp-01-notes'); ck('the second device has it',q2.input_value('.jot')=='written while offline'); q2.fill('.jot','changed on the second'); q2.wait_for_timeout(1300); ck('the first device follows',q.input_value('.jot')=='changed on the second' or q.evaluate("document.activeElement.className").find('jot')>=0,q.input_value('.jot')); q2.context.close()
    st.fail={'set'}; q.fill('.jot','typed, then closed'); q.wait_for_timeout(300); q.close(); st.fail=set(); q=page(b,st,errs,ctx=ctx); q.wait_for_timeout(1200); ck('a note typed just before closing survives',st.d['dojo/notes/items/IMP-01']['t']=='typed, then closed',st.d['dojo/notes/items/IMP-01']['t']); q.context.close()
    # broken or stale copies in the browser
    st=fresh(); q=page(b,st,errs,ls={'dojo-state':'{broken','dojo-course':'null','dojo-live':'[]','dojo-profile':'5','dojo-course-base':'xx'}); ck('a broken local copy is ignored',sync(q)=='Saved' and st.d['dojo/state']['xp']==110,sync(q))
    st=fresh(); st.d[C]['cases']={'IMP-03':{'status':'active','ms':{'M0':'2026-12-26'}}}; st.d[C]['rev']=3; q=page(b,st,errs,ls={'dojo-course':{**LIVE_COURSE,'rev':7,'cases':{'IMP-01':{'status':'active','ms':{'M0':'2026-12-25'}}}}}); q.wait_for_timeout(900); ck('two old copies are joined',set(st.d[C]['cases'])=={'IMP-01','IMP-03'},st.d[C]['cases'])
    st=fresh(); q=page(b,st,errs); q2=page(b,st,errs); q.wait_for_timeout(1500); ck('two open apps stay quiet',not writes(st),st.log); client(q,'IMP-01'); tick(q,'IMP-01','M0'); q.wait_for_timeout(2500); ck('one tick, few writes',len(writes(st))<=3,st.log)
    # a guest: own place, the owner's file untouched
    st=fresh(); g='guest-12345678'; q=page(b,st,errs,guest=g); before=copy.deepcopy({k:v for k,v in st.d.items() if k.startswith('dojo/')}); ck('guest sees a welcome, not the owner','What should Sensei call you' in q.inner_text('#page')); q.fill('#hName','Asha'); q.keyboard.press('Enter'); q.wait_for_timeout(200); q.keyboard.press('Escape'); client(q,'IMP-01'); tick(q,'IMP-01','M0'); hform(q); q.click('#hF [type=submit]'); q.wait_for_timeout(1000)
    d=st.d.get(f'data/users/{g}/course',{}); ck('guest work goes to the guest',d.get('cases',{}).get('IMP-01',{}).get('ms') and len(d.get('hours',[]))==1,list(st.d)); ck('the owner file is untouched',{k:v for k,v in st.d.items() if k.startswith('dojo/')}==before); ck('guest gets a plan from today',st.d[f'data/users/{g}/profile']['plan']['from']==q.evaluate("(()=>{const d=new Date();return d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0')})()"),st.d[f'data/users/{g}/profile'])
    # owner and guest on one browser never mix
    ctx=b.new_context(); st=fresh(); q=page(b,st,errs,ctx=ctx); client(q,'IMP-01'); tick(q,'IMP-01','M0'); q.wait_for_timeout(900); q.close(); q=page(b,st,errs,ctx=ctx,guest=g); ck('a guest on the same browser starts clean','What should Sensei call you' in q.inner_text('#page'),q.inner_text('#page')[:150]); ck('and writes nothing',not any(k.startswith('data/') for k in st.d),list(st.d))
    b.close()
done(errs)
