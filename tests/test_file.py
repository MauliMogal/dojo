"""The one-file version (dist/dojo-app.html), opened straight from disk: no server, no Claude, no network. Run: python3 tests/test_file.py"""
from harness import *
errs=[]
with sync_playwright() as pw:
    b=pw.chromium.launch(); c=b.new_context(viewport={'width':1280,'height':800},offline=True); p=c.new_page(); p.on('pageerror',lambda e:errs.append(str(e)[:200])); p.on('console',lambda m:errs.append(m.text[:200]) if m.type=='error' else None)
    p.goto('file://'+str(ROOT/'dist'/'dojo-app.html')); p.wait_for_timeout(900); ck('opens from disk','What should Sensei call you' in p.inner_text('#page'),p.inner_text('body')[:200])
    ck('its own font',p.evaluate("document.fonts.check('14px Inter')") and p.evaluate("[...document.fonts].some(f=>f.family.includes('Inter')&&f.status=='loaded')"))
    p.fill('#hName','Asha'); p.keyboard.press('Enter'); p.wait_for_timeout(100); p.keyboard.press('Escape')
    for v in ('today','clients','client-imp-01','belts','progress','stations','tickets','preferences'): p.evaluate("v=>{location.hash=v}",v); p.wait_for_timeout(60); ck('page '+v,len(p.inner_text('#page'))>150)
    p.evaluate("location.hash='client-imp-01'"); p.wait_for_timeout(60); tick(p,'IMP-01','M0'); p.reload(); p.wait_for_timeout(700); ck('keeps work in this browser',on(p)==1); b.close()
done(errs)
