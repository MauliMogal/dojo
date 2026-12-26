"""A stand-in for Claude: a small web server, a save store you can break on purpose, and a coach with ready answers.

Every test drives the real page in a real browser. Nothing here talks to Claude or to the live app.
"""
import json,copy,os,time,threading,http.server,functools,pathlib
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path(__file__).resolve().parent.parent
SRC=str(ROOT/'app'); PORT=int(os.environ.get('DOJO_PORT','8123')) # another port lets two tests run side by side
class Store:
    def __init__(s,docs=None): s.d=copy.deepcopy(docs or {}); s.v={k:1 for k in s.d}; s.log=[]; s.fail=set(); s.refuse=set(); s.delay=0
    def call(s,op,path,data=None):
        if 'all' in s.fail or op in s.fail: return {'err':'unavailable'}
        if s.delay: time.sleep(s.delay)
        if op=='get': return {'ok':1,'exists':path in s.d,'data':copy.deepcopy(s.d.get(path)),'v':s.v.get(path,0)}
        if op=='set':
            if path in s.refuse: return {'err':'unavailable'}
            if len(json.dumps(data,ensure_ascii=False).encode())>256*1024: return {'err':'invalid_argument'}
            s.d[path]=copy.deepcopy(data); s.v[path]=s.v.get(path,0)+1; s.log.append((path,data.get('rev'))); return {'ok':1}
        if op=='delete': s.d.pop(path,None); s.v[path]=s.v.get(path,0)+1; return {'ok':1}
        if op=='list': return {'ok':1,'docs':[[k,copy.deepcopy(v)] for k,v in s.d.items() if k.startswith(path+'/') and k.count('/')==path.count('/')+1]}
MOCK=r"""
(()=>{const opt=__OPT__;
document.addEventListener('click',e=>{const l=e.target.closest&&e.target.closest('a[target]');if(l){e.preventDefault();window.__opened=l.href}},true); // links to other sites stay here, and are noted
const snap=(id,r,cache)=>({id,exists:!!r.exists,data:()=>r.exists?Object.freeze(r.data):undefined,metadata:{fromCache:!!cache,hasPendingWrites:false}});
const E=c=>Object.assign(new Error(c),{code:c});
const call=async(o,p,d)=>{const r=await window.__srv(o,p,d===undefined?null:d);if(r.err)throw E(r.err);return r};
const doc=p=>{if(p.split('/').length%2)throw new TypeError('odd '+p);return{id:p.split('/').pop(),path:p,get:async()=>snap(p.split('/').pop(),await call('get',p)),set:async d=>{await call('set',p,JSON.parse(JSON.stringify(d)))},delete:()=>call('delete',p),
 onSnapshot(n,e){let last=null,on=true;const tick=async()=>{if(!on)return;try{const r=await call('get',p);const k=JSON.stringify([r.exists,r.v]);if(k!==last){last=k;n(snap(p.split('/').pop(),r))}}catch(x){}setTimeout(tick,120)};tick();return()=>{on=false}}}};
const coll=p=>({get:async()=>{const r=await call('list',p);return{docs:r.docs.map(([k,v])=>snap(k.split('/').pop(),{exists:true,data:v})),metadata:{fromCache:false}}},onSnapshot(n,e){let last=null;const t=async()=>{try{const r=await call('list',p);const k=JSON.stringify(r.docs);if(k!==last){last=k;n({docs:r.docs.map(([k,v])=>snap(k.split('/').pop(),{exists:true,data:v})),metadata:{fromCache:false}})}}catch(x){}setTimeout(t,150)};t();return()=>{}}});
const db={doc,collection:coll};
window.__said=[];window.__replies=opt.replies||[];
const sample=async(msgs,o)=>{window.__said.push(msgs);window.__opts=o;if(window.__sampleErr){const c=window.__sampleErr;throw Object.assign(E(c),window.__why?{reason:window.__why}:{})}const t=window.__replies.length?window.__replies.shift():'Good. **Next**: what is a `Customer`?\n[[options Master|Transaction]]';for(let i=1;i<=3;i++){await new Promise((r,no)=>{setTimeout(r,window.__slow||15);if(o.signal)o.signal.addEventListener('abort',()=>no(E('cancelled')),{once:true})});if(!window.__mute&&o.onText)o.onText({text:t.slice(0,Math.ceil(t.length*i/3))})}return{text:t,truncated:!!window.__cut}};
sample.limits=async()=>({maxPromptBytes:262144,images:{maxCount:opt.pics||5,maxInputBytes:2e7,mediaTypes:['image/png','image/jpeg']},modelTiers:['default','complex','quick','inherit']});
const assets={upload:async b=>({id:'blob1'}),delete:async()=>{}};
let dcb={};const dict={onPartial:f=>dcb.p=f,onFinal:f=>dcb.f=f,onState:f=>dcb.s=f,start:async()=>{dcb.s({state:'starting'});dcb.s({state:'listening'});dcb.f({text:'hello from the mic'})},stop:async()=>{dcb.s({state:'idle',reason:'stopped'})}};
const desktop={app:{dock:{setIcon:async()=>{}}},install:{state:async()=>'available',request:async()=>{window.__inst=1}}};
const user={isOwner:async()=>!opt.guest,canEdit:async()=>!opt.guest,can:async()=>!opt.viewer,id:async()=>opt.guest||'owner1',me:async()=>({id:opt.guest||'owner1',name:''}),profiles:async ids=>Object.fromEntries(ids.map(i=>[i,{id:i,name:(opt.names||{})[i]||''}]))};
let hs=null;
window.claude={hot:opt.hot?{snapshot:f=>{hs=f;window.__snap=()=>JSON.stringify(f())},ready:f=>f(JSON.parse(sessionStorage.getItem('__hot')||'{}'))}:undefined,use:async n=>({user:opt.nouser?null:user,db:opt.nodb?null:db,sample:opt.nosample?null:sample,assets,dictation:opt.nodict?null:dict,desktop})[n]??null};
})();
"""
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
def serve(port=None):
    port=port or PORT
    h=http.server.ThreadingHTTPServer(('127.0.0.1',port),functools.partial(H,directory=SRC)); threading.Thread(target=h.serve_forever,daemon=True).start(); return h
def page(b,store,errs,w=1280,h=860,scheme='light',ls=None,ctx=None,date=None,**opt):
    c=ctx or b.new_context(viewport={'width':w,'height':h},color_scheme=scheme,has_touch=w<500)
    c.grant_permissions(['clipboard-read','clipboard-write'],origin=f'http://127.0.0.1:{PORT}')
    p=c.new_page(); p.set_default_timeout(4000)
    p.on('pageerror',lambda e:errs.append('PAGEERR '+str(e)[:300])); p.on('console',lambda m:errs.append('CONSOLE '+m.text[:200]) if m.type=='error' and 'fonts.g' not in m.text and 'ERR_' not in m.text else None)
    p.expose_function('__srv',lambda op,path,data:store.call(op,path,data))
    p.route('**/fonts.*/**',lambda r:r.abort()); p.route('**/_blob/**',lambda r:r.fulfill(status=200,content_type='image/svg+xml',body='<svg xmlns="http://www.w3.org/2000/svg" width="9" height="9"/>'))
    if date: p.clock.set_fixed_time(date) if False else p.add_init_script("(()=>{const D=Date,o=new D('%s').getTime()-D.now();window.Date=class extends D{constructor(...a){a.length?super(...a):super(D.now()+o)}static now(){return D.now()+o}}})()"%date)
    if ls: p.add_init_script('if(!localStorage.getItem("__seed")){localStorage.setItem("__seed","1");'+''.join(f'localStorage.setItem({json.dumps(k)},{json.dumps(v if isinstance(v,str) else json.dumps(v))});' for k,v in ls.items())+'}')
    p.add_init_script(MOCK.replace('__OPT__',json.dumps(opt)))
    p.goto(f'http://127.0.0.1:{PORT}/index.html'); p.wait_for_timeout(opt.get('wait',700)); return p
LIVE_STATE={"at":"2026-12-19T12:58:39.413Z","cases":{},"custom":[],"days":["2026-12-19"],"game":1,"log":[{"d":"2026-12-19","t":"- Done"}],"mistakes":[],"nodes":{"ERP-01":{"due":"2026-12-20","iv":0,"l":3,"pAt":"2026-12-19"}},"rev":5,"tod":{"cid":"C85","date":"2026-12-19"},"v":2,"xp":110}
LIVE_COURSE={"at":"2026-12-24T19:45:00.000Z","belts":{},"cases":{},"current":"IMP-01","hours":[],"kata":[],"randori":[],"rev":1,"v":1}
def fresh(): return Store({'dojo/state':LIVE_STATE,'dojo/course':LIVE_COURSE})
def nav(p,v):
    """Go to a page by its address, as a link does."""
    p.evaluate("v=>{location.hash=v}",v); p.wait_for_timeout(60)
def client(p,i): nav(p,'client-'+i.lower())
def do(p,name,**d):
    """Press the first visible control with this data-do (and data-*)."""
    sel=f'[data-do="{name}"]'+''.join(f'[data-{k}="{v}"]' for k,v in d.items())
    p.locator(sel).locator('visible=true').first.click()
def txt(p,sel): return ' '.join(p.locator(sel).first.inner_text().split())

# ---------- a learner halfway through Yellow Belt, on 6 January ----------
CO=json.load(open(ROOT/'app'/'data'/'course.json'))
def mid():
    d=copy.deepcopy(LIVE_COURSE); d['rev']=50; d['current']='IMP-08'
    for c in CO['cases']:
        if c['belt']=='White' and c['type']!='Grading' or c['id'] in ('IMP-04','IMP-05'): d['cases'][c['id']]={'status':'done','started':'2026-12-26','site':'pramukh.frappe.cloud','ms':{m['id']:'2026-12-27' for m in c['ms']},'checks':{'M3':{'d':'2026-12-27','pass':12,'fix':0},'M5':{'d':'2026-12-27','pass':4,'fix':0}},'inbox':[{'d':'2026-12-26','from':'Riya','kind':'message','t':'Good morning! First day on ERPNext.','done':True}],'score':{'total':82,'areas':[12,12,20,17,13,8],'critical':False,'d':'2026-12-28'},'retro':'Went well: discovery.\nChange: ask for the last bill number first.','ttfv':3}
    d['belts']['White']={'grading':'passed','score':84,'d':'2026-12-30'}
    c8=[c for c in CO['cases'] if c['id']=='IMP-08'][0]
    d['cases']['IMP-07']={'status':'paused','started':'2027-01-02','ms':{'M0':'2027-01-02','M1':'2027-01-02'},'checks':{},'inbox':[]}
    d['cases']['IMP-08']={'status':'active','started':'2027-01-04','site':'tantuvika.frappe.cloud','ms':{'M0':'2027-01-04','M1':'2027-01-04','M2':'2027-01-05','M3':'2027-01-05'},'checks':{'M3':{'d':'2027-01-05','pass':9,'fix':3,'note':'Two colours still spelt twice. One price without Valid From. Jacket size L missing.'}},'inbox':[{'d':'2027-01-05','from':'Vasudha','kind':'message','t':'A bride asked for the maroon jacket in M. The sheet said 2. We looked for an hour. There was none.','done':False},{'d':'2027-01-05','from':'Payal','kind':'curveball','t':'Fair starts Friday! Can I just bill from my phone?','done':False},{'d':'2027-01-04','from':'CA Dinesh','kind':'message','t':'Please confirm the GST rate for each piece above 2,500.','done':True}]}
    d['hours']=[{'d':'2026-12-26','h':4,'c':'IMP-01'},{'d':'2026-12-27','h':8,'c':'IMP-02'},{'d':'2026-12-27','h':7.5,'c':'IMP-03'},{'d':'2026-12-28','h':6,'c':'IMP-04'},{'d':'2026-12-29','h':5,'c':'IMP-05'},{'d':'2027-01-02','h':3,'c':'IMP-07'},{'d':'2027-01-04','h':2,'c':'IMP-08'},{'d':'2027-01-05','h':2.5,'c':'IMP-08'}]
    d['kata']=[{'d':'2027-01-%02d'%i,'id':'Q:0','s':7} for i in range(1,6)]; d['randori']=[{'d':'2027-01-0%d'%i,'id':'R00%d'%i,'s':6} for i in range(1,5)]
    s=copy.deepcopy(LIVE_STATE); s['rev']=60; s['xp']=1240; s['days']=['2026-12-%d'%i for i in range(25,32)]+['2027-01-0%d'%i for i in range(1,6)]
    s['nodes']={**{f'ERP-0{i}':{'l':3 if i<4 else 2,'due':'2027-01-0%d'%(3+i),'iv':1,'pAt':'2026-12-27'} for i in range(1,7)},**{f'NXT-0{i}':{'l':2 if i<5 else 1,'due':'2027-01-06' if i<3 else '2027-01-12','iv':0} for i in range(1,8)},**{f'ACC-0{i}':{'l':2 if i<4 else 1,'due':'2027-01-09','iv':0} for i in range(1,6)},'FC-01':{'l':3,'due':'2027-01-20','iv':2},'SB-01':{'l':1}}
    s['cases']={'C01':{'s':9,'r':1,'d':'2026-12-28','due':'2027-01-04'},'C02':{'s':8,'r':0,'d':'2026-12-29','due':'2027-01-11'},'C04':{'s':5,'r':3,'d':'2027-01-03','due':'2027-01-05'},'C40':{'s':7,'r':2,'d':'2027-01-04','due':'2027-01-20'}}
    s['mistakes']=['Mixed up credit note and payment entry on SB-07','Forgot Valid From on item prices']; s['log']=[{'d':'2027-01-04','t':'Did ACC-04. Fix: Temporary Opening must be zero. Next: ACC-05.'},{'d':'2027-01-05','t':'Ticket C40 at 7 of 10. Next time ask for the site plan first.'}]
    live={'dojo/live/items/a1':{'sid':'a1','mode':'lesson','id':'ACC-05','ids':None,'started':1,'updated':1799128800000,'title':'ACC-05 · Payment vs journal','tag':'Core','msgs':[{'role':'user','content':'Start','hidden':True},{'role':'assistant','content':'Welcome back.'},{'role':'user','content':'ok'}]}}
    return Store({'dojo/state':s,'dojo/course':d,'dojo/profile':{'name':'Mauli','photo':None},**live})

# ---------- checks ----------
R=[]
def ck(name,ok,seen=''):
    R.append((name,bool(ok)))
    print('ok  ' if ok else 'FAIL',name,'' if ok else '-> '+str(seen)[:400])
def done(errs):
    bad=[n for n,ok in R if not ok]; print('page errors:',sorted(set(errs)) or 'none'); print(len(R)-len(bad),'of',len(R),'checks passed'); print('failed:',bad or 'none')
    raise SystemExit(1 if bad or errs else 0)
def hform(p):
    """Open the form for hours: the button, then its last line."""
    do(p,'hours'); p.locator('#menu button',has_text='Another amount').click(); p.wait_for_timeout(40)
def sync(p): return p.evaluate("document.querySelector('#sync').textContent")
def tick(p,c,m): p.evaluate("([c,m])=>document.querySelector(`[data-do=\"ms\"][data-c=\"${c}\"][data-id=\"${m}\"]`).click()",[c,m])
def on(p): return p.locator('.ms li.on').count()
def full(upto=5,graded=True):
    """Every core client of the first `upto` belts scored 82, with nasty text in the saved data."""
    d=copy.deepcopy(LIVE_COURSE); d['rev']=50
    for b in CO['belts'][:upto]:
        for c in CO['cases']:
            if c['belt']==b['id'] and c['type']=='Core': d['cases'][c['id']]={'status':'done','started':'2026-12-26','ms':{m['id']:'2026-12-27' for m in c['ms']},'checks':{'M3':{'d':'2026-12-27','pass':5,'fix':2,'note':'<b>x</b>'}},'inbox':[{'d':'2026-12-26','from':'<img src=x onerror=alert(1)>','kind':'curveball','t':'<script>1</script>','done':False}],'score':{'total':82,'areas':[12,12,20,17,13,8],'critical':False,'d':'2026-12-28'},'retro':'<i>x</i>'}
        if graded: d['belts'][b['id']]={'grading':'passed','score':80,'d':'2026-12-29'}
    return d
