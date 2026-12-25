"""Pictures of the states between pages: dialogs, menus, search, a session. Usage: python3 tests/states.py [folder] [phone]"""
import sys; from harness import *
out=pathlib.Path(sys.argv[1] if len(sys.argv)>1 else '/tmp/shots'); out.mkdir(parents=True,exist_ok=True); phone='phone' in sys.argv; dark='dark' in sys.argv
w,h=(390,844) if phone else (1280,800); tag=('p' if phone else 'd')+('k' if dark else '')
def shot(p,n): p.wait_for_timeout(350); p.screenshot(path=str(out/f'st_{tag}_{n}.png'))
if __name__=='__main__':
    serve(); errs=[]
    with sync_playwright() as pw:
        b=pw.chromium.launch(); p=page(b,mid(),errs,w,h,'dark' if dark else 'light',date='2027-01-06T09:30:00')
        do(p,'hours'); shot(p,'hours'); p.keyboard.press('Escape')
        p.evaluate("DOJO=0;document.querySelector('[data-do=\"node\"]').click()"); shot(p,'node'); p.keyboard.press('Escape')
        nav(p,'tickets'); p.locator('[data-do="ticket"]').nth(1).click(); shot(p,'ticket'); p.keyboard.press('Escape')
        nav(p,'today'); p.evaluate("document.querySelector('[data-do=\"help\"]').click()"); shot(p,'help'); p.keyboard.press('Escape')
        p.evaluate("document.querySelector('[data-do=\"appmenu\"]').click()") if not phone else p.locator('.mtop[data-do="appmenu"]').click(); shot(p,'menu')
        p.locator('#menu >> text=Set up my project').click(); shot(p,'setup'); p.keyboard.press('Escape')
        p.keyboard.press('Control+k'); shot(p,'search0'); p.locator('#palQ').fill('tds'); shot(p,'search1'); p.keyboard.press('Escape')
        client(p,'IMP-08'); p.locator('#top [data-do="cmenu"]').click(); shot(p,'cmenu'); p.keyboard.press('Escape')
        p.locator('[data-do="ms"][data-id="M4"]').click(); shot(p,'undo')
        nav(p,'today'); p.evaluate("window.__replies=['Good morning, Mauli. A client calls: **“My stock is wrong.”**\\n\\nWhich report do you open first?\\n[[options Stock Balance|Stock Ledger|Bin]]','Yes. `Stock Balance` shows the total for each item and warehouse. Now sort these into **Master** or **Transaction**:\\n1. Customer\\n2. Sales Invoice\\n3. Item\\n4. Payment Entry\\n[[pick Master|Transaction]]','All four are right. Here is how the two differ:\\n\\n| | Master | Transaction |\\n|---|---|---|\\n| Changes | Rarely | Every day |\\n| Example | Item | Sales Invoice |\\n\\n- A master is a thing.\\n- A transaction is an event.\\n\\nNext time, say **why** the invoice is an event. [[level NXT-08 1]] [[xp 30]] [[mistake Mixed up Stock Ledger and Stock Balance]]','You sorted masters and transactions, and picked the right stock report.\\nFix: say why, not only what.\\nNext time: start with price lists.']")
        do(p,'node'); do(p,'learn'); shot(p,'s1'); do(p,'opt',v='Stock Balance'); shot(p,'s2')
        for i,v in enumerate(['Master','Transaction','Master']): p.locator(f'[data-do="pick"][data-i="{i}"][data-v="{v}"]').click()
        shot(p,'s3'); p.locator('[data-do="pick"][data-i="3"][data-v="Transaction"]').click(); p.locator('#aform [type=submit]').click(); shot(p,'s4')
        if phone: p.locator('#infoB').click(); shot(p,'s5'); p.locator('#infoB').click()
        p.evaluate("window.__slow=900"); p.locator('#inp').fill('An invoice happens on a date. It moves money.'); p.keyboard.press('Enter'); p.wait_for_timeout(200); shot(p,'s6'); p.evaluate("window.__slow=10"); p.wait_for_timeout(2600)
        p.evaluate("window.__replies=['You sorted masters and transactions, and picked the right stock report.\\nFix: say why, not only what.\\nNext time: start with price lists.']"); do(p,'wrap'); p.wait_for_timeout(300); shot(p,'s7')
        b.close()
    print('errors:',errs[:5] or 'none')
