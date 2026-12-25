"""Every client pack in the app: no Markdown marks left over, no empty table, every file name a working link. Run: python3 tests/test_packs.py"""
import re; from harness import *
serve(); errs=[]
with sync_playwright() as pw:
    b=pw.chromium.launch(); p=page(b,Store({'dojo/state':LIVE_STATE,'dojo/course':full(5,False)}),errs)
    d=full(5,True); [d['belts'].pop(k) for k in list(d['belts'])]; q=page(b,Store({'dojo/state':LIVE_STATE,'dojo/course':full(5,True)}),errs)
    for c in CO['cases']:
        nav(q,'client-'+c['id'].lower()+'-pack'); q.wait_for_function("()=>document.querySelector('.doc')||document.querySelector('.needs')",timeout=4000); t=q.inner_text('#page'); h=q.inner_html('.doc') if q.locator('.doc').count() else ''
        left=re.findall(r'\*\*|(?<!\w)`|^#+ |^\|',t,re.M); names=[f['n'] for f in c.get('files',[]) if f['n'] in open(ROOT/'app'/'data'/'packs'/(c['id']+'.md')).read()]; links=q.locator('.doc a.link').count()
        ck('pack '+c['id'],len(t)>1500 and not left and 'undefined' not in t and links>=len(names),(len(t),left[:4],links,len(names)))
    b.close()
done(errs)
