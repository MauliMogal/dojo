"""When something goes wrong: a grading that is not passed, a critical failure, an average that is too low, a client that starts again.
Run: python3 tests/test_again.py"""
import datetime
from harness import *
serve(); errs=[]
C='dojo/course'; S_='dojo/state'; PROF={'name':'Mauli','photo':None}
page_=lambda p:p.inner_text('#page')
feed=lambda p:p.inner_text('#feed')
def wait(p): p.wait_for_function("()=>!document.querySelector('#feed .think')&&document.querySelector('#send').getAttribute('aria-label')=='Send'")
def say(p,t,*r):
    p.evaluate("r=>{window.__replies=r}",list(r)); p.fill('#inp',t); p.keyboard.press('Enter'); wait(p); p.wait_for_timeout(700)
def rules(p): return p.evaluate("window.__said.slice(-1)[0][0].content")
def last(p): return p.evaluate("(()=>{const m=window.__said.slice(-1)[0];return m[m.length-1].content})()")
def store(d): return Store({S_:LIVE_STATE,C:d,'dojo/profile':PROF})
def scored(d,i,n,crit=False):
    c=next(x for x in CO['cases'] if x['id']==i); d['cases'][i]={'status':'done','started':'2026-12-26','ms':{m['id']:'2026-12-27' for m in c['ms']},'checks':{},'inbox':[],'score':{'total':n,'areas':[12,12,18,14,8,6],'critical':crit,'d':'2026-12-27'}}
def failed(n=61): d=full(1,False); d['belts']['White']={'grading':'failed','score':n,'areas':[9,9,15,12,9,7],'d':'2026-12-27'}; return d
def one(p): return p.locator('#page .btn.solid >> visible=true').count()+p.locator('#top .btn.solid >> visible=true').count()
def clean(p): t=page_(p); return 'undefined' not in t and 'NaN' not in t and 'null' not in t
YES='Good work.\n[[score 13 12 21 17 12 8]]'; NO='Not yet.\n[[score 10 9 15 12 9 6]]'
with sync_playwright() as pw:
    b=pw.chromium.launch()
    # ---- the plan has a second try for every belt: a stretch client of that belt
    for x in CO['belts']: ck(f"{x['id']}: the plan names a second try",x['again'] and all(any(c['id']==i and c['belt']==x['id'] and c['type']=='Stretch' for c in CO['cases']) for i in x['again']),x)
    # ---- a grading that is not passed, from the talk to the second try
    st=store(full(1,False)); p=page(b,st,errs); do(p,'room'); wait(p); say(p,'Done.',NO); r=st.d[C]['belts']['White']
    ck('not passed: the second try is set at once',r['grading']=='failed' and r['score']==61 and r['again']=='IMP-06',r); t=p.inner_text('.livec'); ck('the room says so and names it','Not passed yet' in t and 'Second try: Kesarvan' in t,t)
    p.locator('.livec .btn',has_text='Second try').click(); p.wait_for_timeout(300); t=page_(p); ck('it leads to the client','your second try' in t and 'Start the second try' in t and p.inner_text('#main h1')=='Kesarvan Cafe and Bakery',t[:200]); ck('one black button there',one(p)==1,one(p))
    nav(p,'today'); t=page_(p); ck('Today offers it','Kesarvan Cafe and Bakery' in t and 'Your second try, alone' in t and '61 of 100' in t and 'your second try' in t and one(p)==1 and clean(p),t[:400])
    nav(p,'belts'); t=page_(p); ck('Belts says where you stand','Not passed yet: 61 of 100. Next try: Kesarvan Cafe and Bakery' in t and 'The grading is open' not in t and 'Start the second try' in t,t[:500])
    nav(p,'clients'); ck('the list too','Not passed yet' in p.locator('a.crow',has_text='White Belt grading').inner_text())
    client(p,'GR-W'); t=page_(p); ck('and the page of the grading','Not passed yet: 61 of 100 on ' in t and 'another client you have not seen: Kesarvan' in t and 'Go to the second try' in t and 'Open the grading' in t and one(p)==1,t[:500])
    do(p,'room'); wait(p); ck('the first grading can still be read','Not yet.' in feed(p) and st.d[C]['belts']['White']['again']=='IMP-06'); say(p,'You missed my proof for the bank.','I looked again. Still not enough.\n[[score 11 9 15 12 9 6]]'); r=st.d[C]['belts']['White']; ck('a corrected score keeps the second try',r['score']==62 and r['again']=='IMP-06' and 'first' not in r,r); say(p,'And the VAT line?','Right, I take it back.\n[[score 10 9 15 12 9 6]]'); do(p,'leave'); p.wait_for_timeout(200)
    nav(p,'today'); p.locator('#page .btn.solid',has_text='Start the second try').click(); wait(p); s=rules(p)
    ck('the room runs like a grading','THIS IS THE SECOND TRY' in s and 'HELP LEVEL. ' not in s and 'THIS IS A GRADING' not in s and p.locator('[data-do=hint]').count()==0 and p.locator('.helps [data-do=check]').count()==0 and 'Second try' in p.inner_text('#stTag'),p.inner_text('#stTag')); ck('Sensei knows the first score','Second try at the White Belt grading. The first one: 61 of 100.' in last(p),last(p)[:300])
    say(p,'Done.','[[ms M0]]\nNoted.'); ck('milestones still count',st.d[C]['cases']['IMP-06']['ms'].get('M0') and st.d[C]['current']=='IMP-06'); do(p,'leave'); p.wait_for_timeout(200); nav(p,'today'); t=page_(p); ck('Today goes on with it','your second try' in t and 'Continue with Sensei' in t and '1 of ' in t,t[:300]); client(p,'IMP-06'); ck('no check buttons on its page',p.locator('#page [data-do=room][data-m]').count()==0 and 'says nothing about your work until the end' in page_(p))
    c=next(x for x in CO['cases'] if x['id']=='IMP-06'); st.d[C]['cases']['IMP-06']['ms']={m['id']:'2026-12-28' for m in c['ms'][:-1]}; p.context.close(); base=copy.deepcopy(st.d)
    p=page(b,st,errs); do(p,'room'); wait(p); say(p,'All done.',YES); r=st.d[C]['belts']['White']; ck('passed: the belt is earned',r=={'grading':'passed','score':83,'areas':[13,12,21,17,12,8],'d':r['d'],'by':'IMP-06','first':61},r); ck('and the client is live',st.d[C]['cases']['IMP-06']['score']['total']==83 and st.d[C]['cases']['IMP-06']['status']=='done'); t=p.inner_text('.livec'); ck('the room says both','White Belt earned' in t and 'on the second try' in t and 'Next: Zaltrix' in t,t); ck('in the talk too','Belt earned on the second try' in feed(p))
    do(p,'leave'); p.wait_for_timeout(700); ck('the big moment comes','You earned the White Belt' in p.inner_text('#dlg') and '83 on the second try' in p.inner_text('#dlg'),p.inner_text('#dlg')[:200]); do(p,'close'); nav(p,'belts'); ck('the wall shows it','Earned with 83' in page_(p)); client(p,'GR-W'); t=page_(p); ck('the page of the grading tells it','Passed with 83 of 100' in t and 'on the second try with Kesarvan' in t,t[:300]); nav(p,'today'); ck('the next belt starts','Zaltrix' in page_(p) and 'second try' not in page_(p)); p.context.close()
    # ---- the second try is not passed either: no other client is left in White, so the grading itself, from zero
    st=Store(base); p=page(b,st,errs); do(p,'room'); wait(p); say(p,'All done.',NO); r=st.d[C]['belts']['White']; ck('not passed again',r['grading']=='failed' and r['by']=='IMP-06' and r['first']==61 and 'again' not in r,r); ck('the room stays honest','Not passed yet' in p.inner_text('.livec') and 'second try was not passed' in feed(p),p.inner_text('.livec')); do(p,'leave'); p.wait_for_timeout(300)
    nav(p,'today'); t=page_(p); ck('Today: the grading once more','White Belt grading' in t and 'Once more, from zero' in t and 'Try the grading again' in t and one(p)==1 and 'client pack' not in t,t[:400]); do(p,'regrade'); p.wait_for_timeout(100); ck('it asks first','clock and the chat start from zero' in p.inner_text('#dlg')); do(p,'fromzeroyes'); wait(p); ck('a fresh grading with a clock',p.is_visible('#clock') and 'THIS IS A GRADING' in rules(p) and 'Another try at the same grading' in last(p) and 'Not yet.' not in feed(p),last(p)[:200])
    p.wait_for_timeout(700); ck('the last score stays until the new one',st.d[C]['belts']['White']['score']==61 and st.d[C]['belts']['White']['redo']); do(p,'leave'); p.wait_for_timeout(200); nav(p,'today'); ck('and can be continued','Continue the grading' in page_(p),page_(p)[:200]); do(p,'room'); wait(p); say(p,'Done.',YES); r=st.d[C]['belts']['White']; ck('passed in the end',r['grading']=='passed' and r['score']==83 and 'by' not in r and 'redo' not in r,r); ck('and the room says so','White Belt earned' in p.inner_text('.livec')); p.context.close()
    # ---- a stretch client that was started for practice is not a second try: the next one of the plan is
    d=full(2,False); d['belts']={'White':{'grading':'passed','score':80,'d':'2026-12-27'},'Yellow':{'grading':'failed','score':70,'d':'2027-01-24'}}; d['cases']['IMP-10']={'status':'paused','started':'2027-01-02','ms':{'M0':'2027-01-02'},'checks':{},'inbox':[]}; st=store(d); p=page(b,st,errs); t=page_(p); ck('a client you know is no second try','Prakashpath' in t and 'Your second try, alone' in t,t[:300]); client(p,'IMP-10'); p.locator('#main [data-do=room]').first.click(); wait(p); ck('and that one still gets help','HELP LEVEL. Yellow Belt' in rules(p) and p.locator('[data-do=hint]').count()==1 and st.d[C]['belts']['Yellow'].get('again') is None); p.context.close()
    # ---- a critical failure is repaired
    d=full(1,False); scored(d,'IMP-02',60,True); st=store(d); p=page(b,st,errs); t=page_(p); ck('Today: repair it','Rasvanti' in t and 'Repair the critical failure' in t and 'Repair it with Sensei' in t and one(p)==1 and clean(p),t[:300]); nav(p,'belts'); t=page_(p); ck('Belts: what is in the way','Critical failure in Rasvanti Kitchenware Traders: repair it' in t and 'The grading is open' not in t,t[:400]); client(p,'IMP-02'); ck('its page has the button','Critical failure' in page_(p) and 'Repair it with Sensei' in page_(p))
    do(p,'room',fix=1); wait(p); ck('the talk starts with it','I want to repair the critical failure' in feed(p) and 'critical failure that is not repaired yet' in last(p),last(p)[:300]); ck('the room offers it too','Repair it now' in p.inner_text('.livec') and 'Live, with a critical failure' in p.inner_text('.livec')); say(p,'Here is the trial balance.','That is right now.\n[[score 12 12 18 15 8 6]]'); r=st.d[C]['cases']['IMP-02']['score']; ck('the cap is gone',r['total']==71 and r['critical'] is False,r); do(p,'leave'); p.wait_for_timeout(200); nav(p,'belts'); ck('and the grading opens','The grading is open' in page_(p) and 'Average 78' in page_(p),page_(p)[:300]); p.context.close()
    # ---- an average that is too low
    d=full(1,False)
    for i,n in (('IMP-01',70),('IMP-02',66),('IMP-03',80)): scored(d,i,n)
    st=store(d); p=page(b,st,errs); t=page_(p); ck('Today: a stretch client helps','Kesarvan' in t and 'Your average is 72, and the grading needs 75' in t and 'takes the place of your weakest one' in t and 'second try' not in t,t[:400]); nav(p,'belts'); ck('Belts explains it','Average 72, needs 75. A better score in a stretch client takes the place of your weakest one' in page_(p),page_(p)[:400]); p.context.close()
    d2=copy.deepcopy(d); scored(d2,'IMP-06',90); p=page(b,store(d2),errs); nav(p,'belts'); t=page_(p); ck('a better stretch score counts','Average 80, with 1 stretch client in place of a weaker score' in t and 'The grading is open' in t,t[:400]); p.context.close()
    d2=copy.deepcopy(d); scored(d2,'IMP-06',90,True); p=page(b,store(d2),errs); nav(p,'belts'); ck('not with a critical failure','Average 72, needs 75' in page_(p)); p.context.close()
    d2=copy.deepcopy(d); scored(d2,'IMP-06',60); d2['hours']=[{'d':'2026-12-27','h':8,'c':'IMP-02'}]; st=store(d2); p=page(b,st,errs); t=page_(p); ck('nothing left: the weakest once more','Rasvanti' in t and 'Do it once more' in t and 'with 66' in t and 'Start it again' in t and one(p)==1,t[:400]); do(p,'fromzero'); p.wait_for_timeout(100); ck('it asks first','again from zero?' in p.inner_text('#dlg') and 'hours and notes stay' in p.inner_text('#dlg')); do(p,'fromzeroyes'); p.wait_for_timeout(700); r=st.d[C]['cases']['IMP-02']; ck('from zero, hours stay','score' not in r and r['ms']=={} and r['past'][0]['t']==66 and st.d[C]['hours'][0]['h']==8 and st.d[C]['current']=='IMP-02',r); t=page_(p); ck('Today starts it','Rasvanti' in t and 'Read the client pack, then start the kickoff call' in t and 'Start with Sensei' in t,t[:300])
    p.locator('.toast button').last.click(); p.wait_for_timeout(700); ck('Undo brings all of it back',st.d[C]['cases']['IMP-02']['score']['total']==66 and len(st.d[C]['cases']['IMP-02']['ms'])>5); do(p,'fromzero'); do(p,'fromzeroyes'); p.wait_for_timeout(300); do(p,'room'); wait(p); ck('Sensei knows it is the second time','did this client before, with 66 of 100' in last(p) and 'HELP LEVEL. White Belt' in rules(p),last(p)[:300]); p.context.close()
    # ---- the menu of a client in progress
    st=store(LIVE_COURSE); p=page(b,st,errs); do(p,'room'); wait(p); say(p,'Hello','Hi.\n[[ms M0]]\n[[memo knows H1]]'); do(p,'leave'); p.wait_for_timeout(300); client(p,'IMP-01'); do(p,'cmenu'); p.locator('#menu button',has_text='Start again from zero').click(); do(p,'fromzeroyes'); p.wait_for_timeout(700); ck('a client in progress starts again','IMP-01' not in st.d[C]['cases'] and 'dojo/live/items/c-IMP-01' not in st.d and 'Not started' in page_(p),st.d[C]['cases']); p.locator('.toast button').last.click(); p.wait_for_timeout(700); ck('with an Undo for the chat too',st.d[C]['cases']['IMP-01']['ms'].get('M0') and st.d['dojo/live/items/c-IMP-01']['mem']==['knows H1']); p.context.close()
    p=page(b,store(LIVE_COURSE),errs); client(p,'IMP-02'); do(p,'cmenu'); ck('nothing to start again: no such line',p.locator('#menu button',has_text='Start again').count()==0); p.context.close()
    # ---- all belts earned
    d=full(5); p=page(b,store(d),errs,ls={'dojo-belts':[x['id'] for x in CO['belts']]}); t=page_(p); ck('all five belts: Today says so','You hold all five belts' in t and 'Passed with 80' in t and 'gets you there' not in t and clean(p),t[:300]); p.context.close()
    # ---- the search offers the same next step as Today
    x=full(1,False); scored(x,'IMP-02',60,True)
    for d,want,then in ((failed(),'Start with Kesarvan Cafe and Bakery','Start IMP-06.'),(x,'Repair Rasvanti Kitchenware Traders','I want to repair the critical failure'),(copy.deepcopy(d2),'Start Rasvanti Kitchenware Traders again','')):
        p=page(b,store(d),errs); p.keyboard.press('Control+k'); p.wait_for_timeout(150); e=p.locator('#pal .po').first; ck('search: '+want,want in e.inner_text(),e.inner_text()); e.click(); p.wait_for_timeout(500)
        if then: wait(p); ck('  and it does that',then in last(p),last(p)[-200:])
        else: ck('  and it asks first','again from zero?' in p.inner_text('#dlg'))
        p.context.close()
    # ---- support tickets for the kata: every one comes once before one comes back
    d=full(1); hc=[h['id'] for h in CO['hypercare'] if h['case'] in d['cases']]; seen=[]
    for n in range(12):
        day=str(datetime.date(2026,12,28)+datetime.timedelta(days=3*n)); q=page(b,store(d),errs,date=day+'T09:00:00',ls={'dojo-belts':['White']}); i=q.locator('[data-do=kata]').first.get_attribute('data-id'); seen.append(i); d['kata'].append({'d':day,'id':i,'s':7}); t=page_(q); ck(f'  {day}: one ticket on the page, not twice',t.count('Today’s ticket')==1,i); q.context.close()
    ck('twelve katas, twelve tickets',len(set(seen))==12 and all(x[:2]=='H:' and x[2:] in hc for x in seen),seen)
    q=page(b,store(full(1)),errs,date='2026-12-30T09:00:00',ls={'dojo-belts':['White']}); i=q.locator('[data-do=kata]').first.get_attribute('data-id'); ck('the ticket of the day stands there once',i[:2]=='T:' and 'Today’s ticket' not in page_(q),i); q.context.close()
    # ---- on a phone and in the dark nothing sticks out
    for d in (failed(),d2):
        for sch in ('light','dark'):
            p=page(b,store(copy.deepcopy(d)),errs,360,740,sch)
            for v in ('today','belts','client-gr-w','client-imp-02','client-imp-06'): nav(p,v); p.wait_for_timeout(60); ck(f'phone {sch} {v} fits',p.evaluate("document.documentElement.scrollWidth<=innerWidth"))
            p.context.close()
    b.close()
done(errs)
