"""The pictures in the README, with a made-up learner. Usage: python3 tests/readme_shots.py"""
from harness import *; from PIL import Image
IMG=ROOT/'docs'/'img'; IMG.mkdir(exist_ok=True)
def save(im,name): im.convert('RGB').save(IMG/name.replace('.png','.webp'),quality=88,method=6)
def store():
    s=mid(); s.d['dojo/profile'].update(name='Asha'); s.d.pop('dojo/live/items/a1')
    s.d['dojo/live/items/a1']={'sid':'a1','mode':'lesson','id':'ACC-05','ids':None,'started':1,'updated':1799128800000,'title':'Payment Entry vs Journal Entry','tag':'Station ACC-05','msgs':[{'role':'user','content':'Start','hidden':True},{'role':'assistant','content':'Welcome back.'},{'role':'user','content':'ok'}]}
    for i,(k,v) in enumerate({'IMP-01':91,'IMP-02':78,'IMP-03':84,'IMP-04':88,'IMP-05':76,'IMP-06':82}.items()):
        a=[[14,14,23,18,13,9],[11,12,20,14,13,8],[13,12,21,16,13,9],[13,14,22,17,13,9],[11,11,19,15,12,8],[12,12,21,16,13,8]][i]; s.d['dojo/course']['cases'][k]['score'].update(total=v,areas=a)
    s.d['dojo/course']['cases']['IMP-08']['checks']['M3']={'d':'2027-01-06','pass':12,'fix':0,'first':{'pass':11,'fix':1}}
    at=1799209800000-9e5; say=lambda r,c,**k:{'role':r,'content':c,'at':at,**k}
    s.d['dojo/live/items/c-IMP-08']={'sid':'c-IMP-08','mode':'case','id':'IMP-08','started':1799100000000,'updated':at,'title':'x','tag':'y','msgs':[say('user','Check my site.',files=[{'n':'Item Price.xlsx','t':'x'},{'n':'stock-balance.png','i':1}]),
        say('assistant','I went through all twelve points.\n\n- **Pass:** every kurta has its sizes, each with a barcode.\n- **Pass:** the stock matches the count.\n- **Fix:** one price has no “Valid From”. Sort the list by that column.\n\nFix it, then we print the first label.',ev=['To revisit: 1 point to fix after M3']),
        say('user','Fixed. It was the potli bag.'),
        say('assistant','[[from Vasudha Rathi|WhatsApp|message]]\nGood morning! The label roll came. Can you show me one label on a kurta before the fair? My sister wants to see the price big.\n\n[[from Sensei]]\nThat is your dry run. Print one label, look at it as a customer would, then write her two lines.',ev=['Site check passed: M3'])]}
    s.d.update({'team/u2':{'belt':'Yellow','live':13,'now':{'c':'IMP-16','d':2,'n':10},'week':6,'day':'2027-01-05'},'team/u3':{'belt':'White','live':8,'now':{'c':'IMP-09','d':7,'n':10},'week':5,'day':'2027-01-06'},'team/u4':{'belt':'','live':3,'now':{'c':'IMP-04','d':3,'n':8},'week':4,'day':'2027-01-04'},'team/u5':{'belt':'','live':1,'now':{'c':'IMP-02','d':1,'n':10},'week':2,'day':'2027-01-04'}}); return s
names={'owner1':'Asha','u2':'Ritvik','u3':'Meera','u4':'Farhan','u5':'Ishita'}
serve(); errs=[]
with sync_playwright() as pw:
    b=pw.chromium.launch()
    def ctx(w,h,s='light'): return b.new_context(viewport={'width':w,'height':h},device_scale_factor=2,color_scheme=s,has_touch=w<500)
    def shot(p,h=None):
        if h: p.set_viewport_size({'width':p.viewport_size['width'],'height':h}); p.wait_for_timeout(150)
        p.screenshot(path='/tmp/_s.png'); return Image.open('/tmp/_s.png').copy()
    p=page(b,store(),errs,ctx=ctx(1280,800),date='2027-01-06T09:30:00',names=names,wait=2600)
    save(shot(p),'today.png'); nav(p,'belts'); p.wait_for_timeout(1700); save(shot(p,900),'belts.png'); nav(p,'client-imp-08-pack'); p.wait_for_timeout(300); p.evaluate("window.scrollTo(0,0)"); save(shot(p,800),'client.png'); nav(p,'team'); save(shot(p,900),'team.png')
    nav(p,'today'); p.set_viewport_size({'width':1280,'height':800}); do(p,'room'); p.wait_for_timeout(500); do(p,'rt',v='steps'); p.wait_for_timeout(200); save(shot(p),'room.png'); do(p,'leave'); p.wait_for_timeout(300)
    p.evaluate("window.__replies=['Good morning. Kranti Motors sells one scooter at three prices. Where does each of these belong: in the **Price List** or on the **Invoice**?\\n1. What a dealer pays\\n2. A discount for one late delivery\\n3. The new price from 1 April\\n4. The posting date\\n[[pick Price List|Invoice]]']"); p.locator('.lib[data-do=node]').click(); do(p,'learn'); p.wait_for_timeout(500)
    for i,v in ((0,'Price List'),(1,'Invoice'),(2,'Price List')): p.locator(f'[data-do=pick][data-i="{i}"][data-v="{v}"]').click()
    save(shot(p),'session.png'); p.context.close()
    ims=[]
    for v,s in (('today','light'),('room','light'),('belts','dark'),('progress','dark')):
        p=page(b,store(),errs,ctx=ctx(390,844,s),date='2027-01-06T09:30:00',names=names,wait=2400); do(p,'room') if v=='room' else nav(p,v); p.wait_for_timeout(1700 if v=='belts' else 500); ims.append(shot(p)); p.context.close()
    W=sum(i.width for i in ims)+60*(len(ims)+1); c=Image.new('RGB',(W,ims[0].height+120),(233,233,233)); x=60
    for i in ims: c.paste(i,(x,60)); x+=i.width+60
    save(c.resize((c.width//2+c.width//6,int((ims[0].height+120)*(c.width//2+c.width//6)/c.width)),Image.LANCZOS),'phone.png'); b.close()
print('errors:',errs or 'none'); import os; print({f.name:os.path.getsize(f)//1024 for f in IMG.iterdir()})
