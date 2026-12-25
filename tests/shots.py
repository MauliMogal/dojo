"""Pictures of every page, to look at after a change. Usage: python3 tests/shots.py [folder] [desk|phone|dark|new ...]"""
import sys; from harness import *
out=pathlib.Path(sys.argv[1] if len(sys.argv)>1 else '/tmp/shots'); out.mkdir(parents=True,exist_ok=True); want=sys.argv[2:] or ['desk','phone','dark','new']
PAGES=['today','clients','client-imp-08','belts','progress','stations','tickets','preferences']
def tall(p,w,h,f,cap=2600):
    H=p.evaluate("document.documentElement.scrollHeight"); p.set_viewport_size({'width':w,'height':min(max(h,H),cap)}); p.wait_for_timeout(120); p.screenshot(path=str(f)); p.set_viewport_size({'width':w,'height':h})
if __name__=='__main__':
    serve(); errs=[]
    with sync_playwright() as pw:
        b=pw.chromium.launch()
        for tag,w,h,s,st in (('desk',1280,800,'light',mid),('phone',390,844,'light',mid),('dark',1280,800,'dark',mid),('new',1280,800,'light',fresh)):
            if tag not in want: continue
            p=page(b,st(),errs,w,h,s,date='2027-01-06T09:30:00' if st is mid else None)
            for v in PAGES: nav(p,v); p.wait_for_timeout(120); tall(p,w,h,out/f'{tag}_{v}.png')
            p.context.close()
        b.close()
    print('errors:',errs[:5] or 'none')
