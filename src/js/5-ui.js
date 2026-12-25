// ---------- screen: change only what differs, so focus, scroll and typed text stay ----------
function morph(el,html){const t=document.createElement('template');t.innerHTML=html;kids(el,t.content)}
const V0=new WeakMap();
const keyOf=n=>n.nodeType==1?(n.id||n.dataset.k||''):'';
function kids(a,b){
  const keyed=new Map();for(const c of a.children){const k=keyOf(c);if(k)keyed.set(k,c)}
  let cur=a.firstChild;
  for(const n of [...b.childNodes]){const k=keyOf(n);let m=null;
    if(k&&keyed.has(k)&&keyed.get(k).nodeName==n.nodeName)m=keyed.get(k);
    else if(!k&&cur&&cur.nodeType==n.nodeType&&cur.nodeName==n.nodeName&&!keyOf(cur))m=cur;
    if(!m){a.insertBefore(n,cur);continue}
    if(m===cur)cur=cur.nextSibling;else a.insertBefore(m,cur);
    if(m.nodeName.includes('-'))continue; // Claude's own controls look after themselves
    if(m.nodeType!=1){if(m.nodeValue!==n.nodeValue)m.nodeValue=n.nodeValue;continue}
    if(m.nodeName=='DETAILS'&&!n.dataset.g)n.open=m.open; // what you opened stays open
    const field=/^(INPUT|TEXTAREA)$/.test(m.nodeName),was=field?(V0.has(m)?V0.get(m):m.defaultValue):'',typed=field&&m.value;
    for(const x of [...m.attributes])if(!n.hasAttribute(x.name))m.removeAttribute(x.name);
    for(const x of n.attributes)if(m.getAttribute(x.name)!==x.value)m.setAttribute(x.name,x.value);
    if(field){ // a field follows the page only when its saved value changed, never while you type in it
      if(m.type=='checkbox')m.checked=n.checked;
      else{if(m!==document.activeElement&&n.value!==was)m.value=n.value;else if(m.value!==typed)m.value=typed;V0.set(m,n.value)}}
    if(m.nodeName!='TEXTAREA')kids(m,n)}
  while(cur){const x=cur.nextSibling;a.removeChild(cur);cur=x}
}

// ---------- pages and addresses ----------
let R={page:'today',h:'today'},lastPage='today',PUSHED=false;const SCROLL={};
const slug=id=>id.toLowerCase();
const go=h=>{if(location.hash.slice(1)==h){route();return}PUSHED=true;location.hash=h};
function readHash(){let h='';try{h=decodeURIComponent(location.hash.slice(1)).toLowerCase()}catch(e){}
  const c=h.match(/^client-((?:imp|gr)-\w+)(?:-(messages|pack|notes))?$/);if(c&&CC(c[1].toUpperCase()))return{page:'client',id:c[1].toUpperCase(),tab:c[2]||'',h};
  const k=h.match(/^week-([a-z0-9]+)(?:-(site|result))?$/);if(k)return WK[k[1]]?{page:'week',id:k[1],tab:k[2]||'',h}:{page:'week',h:'week'};
  if(h=='session')return{page:'session'};
  return PAGES[h]&&h!='client'?{page:h,h}:{page:'today',h:'today'}}
// between tabs of one client, keep the tabs where they are
const tabsTop=()=>{const t=$('.tabs');return t?t.getBoundingClientRect().top+scrollY-56:0};
function route(first){
  const from=location.hash;const n=readHash();
  if(n.page=='session'){if(!SES){const sid=store.get('dojo-open');if(sid&&LIVE[sid])resumeSession(sid);else{location.replace('#'+lastPage);return}}return}
  if(SES)leaveSession();
  {const f=document.activeElement;if(f&&$('#page').contains(f))f.blur()} // a field you were in saves itself before the page changes
  const moved=n.h!=R.h,same=(n.page=='client'||n.page=='week'&&!!n.id)&&n.id==R.id;if(moved&&!first)SCROLL[lastPage]=scrollY;
  R=n;lastPage=n.h;if(n.page!='belts')FRESH=null;paint();
  {const t=$('.tabs [aria-current]');if(t){const p=t.parentNode;p.scrollLeft=t.offsetLeft+t.offsetWidth-p.offsetLeft-p.clientWidth+8}} // on a phone the open tab may sit past the edge
  if(moved||first){closeMenu();hideTip();window.scrollTo(0,PUSHED||first?same&&!first?Math.min(scrollY,tabsTop()):0:SCROLL[lastPage]||0);if(!first&&!same)$('#main').focus({preventScroll:true})}
  PUSHED=false;seeBelts()}
addEventListener('hashchange',()=>route());

const NAV=[['today','Today','house'],['clients','Clients','building-2'],['belts','Belts','belt'],['progress','Progress','chart-no-axes-column'],['team','Team','users'],'Library',['stations','Stations','map-pinned'],['tickets','Tickets','inbox'],'At work',['week','First week','hand-helping']];
const navAt=()=>R.page=='client'?'clients':R.page;
function paintNav(){
  const cnt={};
  if(ready&&BOOT=='ready'){if(CR)cnt.clients=live().length+'/'+clients().length;const P=levelProgress();cnt.stations=P.met+'/'+P.total;const n=CASES.filter(ticketDue).length;cnt.tickets=n?n+' due':'';const m=Object.keys(TEAM).length;cnt.team=m>1?m:''}
  const link=([p,t,i])=>`<a class="navi" href="#${p}" ${navAt()==p?'aria-current="page"':''}>${icon(i)}${t}<span class="n">${cnt[p]||''}</span></a>`;
  morph($('#side'),`<button class="brand" data-do="appmenu" aria-haspopup="menu">${LOGO}<span><b>Dojo</b><small>${esc(PROF.name||'Your practice')}</small></span>${icon('chevron-down')}</button>
    <button class="navi" data-do="search">${icon('search')}Search<kbd>${MAC?'⌘':'Ctrl '}K</kbd></button>
    ${NAV.filter(x=>x[0]!='team'||teamOn()).map(x=>Array.isArray(x)?link(x):`<div class="lab">${x}</div>`).join('')}
    <div class="foot"><button class="navi" data-do="help">${icon('circle-help')}How it works</button><a class="navi" href="#preferences" ${R.page=='preferences'?'aria-current="page"':''}>${icon('settings-2')}Settings</a><div class="sync ${SYNC.ok?'ok':''}" id="sync">${esc(SYNC.t)}</div></div>`);
  const lib=['stations','tickets'].includes(R.page);
  morph($('#mnav'),[['today','Today','house'],['clients','Clients','building-2'],['belts','Belts','belt'],['stations','Library','book-open'],['progress','Progress','chart-no-axes-column']].map(([p,t,i])=>`<a href="#${p}" ${p=='stations'?lib?'aria-current="page"':'':navAt()==p?'aria-current="page"':''}>${icon(i)}${t}</a>`).join(''))}
function paintSync(){const e=$('#sync');if(e){e.textContent=SYNC.t;e.classList.toggle('ok',SYNC.ok)}const m=$('#mSync');if(m){m.hidden=SYNC.ok;m.title=SYNC.t;m.setAttribute('aria-label','Save state: '+SYNC.t)}}
const MAC=/Mac|iPhone|iPad/.test(navigator.platform||'');
const LOGO='<svg class="mark" viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="8" fill="#f1eee6"/><rect x=".5" y=".5" width="31" height="31" rx="7.500" fill="none" stroke="#00000014"/><path d="M11.200 8.600C10.900 13 10.700 18.300 10.700 23.300M11 8.800c5.900-.9 11.200 2.300 11.200 7.200 0 5-5.200 7.800-11.700 7.200" fill="none" stroke="#2b2a28" stroke-width="2.100" stroke-linecap="round"/></svg>';

// Paint the page you are on. Safe to call at any time, also from an event that a paint sets off itself.
let painting=false,repaint=false;
function paint(){if(painting){repaint=true;return}painting=true;try{do{repaint=false;paintNow()}while(repaint)}finally{painting=false}}
function paintNow(){
  paintNav();if(!ready)return;
  if(!CR){morph($('#page'),`<div class="empty"><b>The course file did not load.</b>Check your connection, then reload the page.<button class="btn" data-do="reload">Reload</button></div>`);return}
  if(SES){morph($('#page'),'');if(SES.mode=='case'&&!$('#sess').hidden)paintSess();return} // the session covers the page. It comes back when you leave
  const nv=NAV.find(x=>Array.isArray(x)&&x[0]==navAt());
  // a new device waits for the save file: never show an empty wall that isn't yours
  const v=BOOT!='ready'&&R.page!='preferences'?{title:nv?nv[1]:'Dojo',html:BOOT=='slow'?SLOW:SKEL}:(PAGES[R.page]||PAGES.today)(R.id,R.tab);
  // a page inside a page shows its way back here, and carries its own title below
  morph($('#top'),`${v.back?`<a class="btn ghost mtop back" href="#${v.back[0]}">${icon('arrow-left')}${esc(v.back[1])}</a><div class="crumbs inpath"><a href="#${v.back[0]}">${esc(v.back[1])}</a><span aria-hidden="true">/</span><span class="here">${esc(v.here)}</span></div>`:`<div class="crumbs"><h1>${esc(v.title)}</h1>${v.sub?`<span class="s hs">${esc(v.sub)}</span>`:''}</div>`}${v.acts||''}
    <span class="mtop" id="mSync" ${SYNC.ok?'hidden':''} role="img" aria-label="Save state: ${esc(SYNC.t)}" data-tip="${esc(SYNC.t)}">${icon('cloud-off')}</span>${v.back?'':`<button class="btn ghost icon mtop" data-do="search" aria-label="Search">${icon('search')}</button><button class="btn ghost icon mtop" data-do="appmenu" aria-haspopup="menu" aria-label="Menu">${icon('ellipsis')}</button>`}`);
  morph($('#page'),v.html)}
// back in this window: the day, the time away and the due lists may have moved on
document.addEventListener('visibilitychange',()=>{if(document.visibilityState=='visible'&&!SES)paint()});

// ---------- clicks: data-do="name" calls DO.name ----------
const DO={};
document.addEventListener('click',e=>{const b=e.target.closest('[data-do]');if(!b||b.disabled||b.getAttribute('aria-disabled')=='true')return;const f=DO[b.dataset.do];if(!f)return;if(b.tagName!='A')e.preventDefault();f(b.dataset,b,e)});
document.addEventListener('change',e=>{const b=e.target.closest('[data-on]');if(b&&DO[b.dataset.on])DO[b.dataset.on](b.dataset,b,e)});
document.addEventListener('input',e=>{const b=e.target.closest('[data-in]');if(b&&DO[b.dataset.in])DO[b.dataset.in](b.dataset,b,e)});
DO.skip=()=>{$('#main').focus();$('#top').nextElementSibling.scrollIntoView()};
DO.reload=()=>location.reload();
DO.go=d=>{closeDlg();go(d.to)};

// ---------- messages, with an undo ----------
// An open dialog covers the page, so its messages go inside it
function toastBox(){const d=[...document.querySelectorAll('dialog[open]')].pop();if(!d)return $('#toasts');let b=d.querySelector('.toasts');if(!b){b=document.createElement('div');b.className='toasts';b.setAttribute('role','status');d.append(b)}return b}
function toast(text,act,fn,ms){const el=document.createElement('div');el.className='toast';el.innerHTML=`<span>${esc(text)}</span>`;
  if(act){const b=document.createElement('button');b.type='button';b.textContent=act;b.onclick=()=>{el.remove();fn()};el.append(b)}
  const box=toastBox();while(box.children.length>1)box.firstChild.remove();box.append(el);
  let t;const start=()=>{t=setTimeout(()=>el.remove(),ms||(act?7000:3500))};el.onpointerenter=()=>clearTimeout(t);el.onpointerleave=start;start()}

// Copy at once, inside the click: a link that opens at the same moment must not get in the way
async function copyText(t){const a=document.createElement('textarea'),back=document.activeElement;a.value=t;a.readOnly=true;a.style.cssText='position:fixed;top:0;left:0;opacity:0';($('#dlg').open?$('#dlg'):document.body).append(a);a.select();
  let ok=false;try{ok=document.execCommand('copy')}catch(e){}a.remove();if(back&&back.focus)back.focus({preventScroll:true});
  if(!ok)try{await navigator.clipboard.writeText(t);ok=true}catch(e){}return ok}

// ---------- dialogs and menus ----------
let dlgBack=null;
function dialog(html,focus){const d=$('#dlg');closeMenu();if(!d.open)dlgBack=document.activeElement;d.innerHTML=html;if(!d.open)d.showModal();d.scrollTop=0;const f=d.querySelector(focus||'.df .btn.solid:not(:disabled)');if(f){f.focus({preventScroll:true});if(f.select)f.select()}} // without a wish, the main button waits for Enter
function closeDlg(){const d=$('#dlg');if(d.open)d.close()}
$('#dlg').addEventListener('close',()=>{const b=dlgBack;dlgBack=null;if(b&&b.isConnected)b.focus({preventScroll:true})});
for(const d of [$('#dlg'),$('#pal')])d.addEventListener('pointerdown',e=>{if(e.target==d)d.addEventListener('pointerup',u=>{if(u.target==d)d.close()},{once:true})});
DO.close=closeDlg;
const dlgHead=(t,small='')=>`<div class="dh"><h2 id="dlgH">${small?`<small>${esc(small)}</small>`:''}${esc(t)}</h2><button class="btn ghost icon" data-do="close" aria-label="Close">${icon('x')}</button></div>`;
let menuBtn=null,menuY=0;
function openMenu(btn,items){if(menuBtn==btn){closeMenu();return}closeMenu();menuBtn=btn;menuY=scrollY;btn.setAttribute('aria-expanded','true');
  const m=document.createElement('div');m.className='menu';m.id='menu';m.setAttribute('role','menu');
  m.innerHTML=items.map(x=>x=='-'?'<hr>':x.label?`<p>${esc(x.label)}</p>`:x.href?`<a role="menuitem" href="${esc(x.href)}" ${/^#/.test(x.href)?'':'target="_blank" rel="noopener"'}>${x.icon?icon(x.icon):''}${esc(x.t)}</a>`:`<button role="menuitem" type="button">${x.icon?icon(x.icon):''}${esc(x.t)}</button>`).join('');
  document.body.append(m);const real=items.filter(x=>x!='-'&&!x.label);[...m.querySelectorAll('[role=menuitem]')].forEach((el,i)=>el.addEventListener('click',()=>{const b=menuBtn;closeMenu();if(real[i].do){if(b&&b.isConnected)b.focus({preventScroll:true});real[i].do()}}));
  const r=btn.getBoundingClientRect(),w=m.offsetWidth,h=m.offsetHeight;m.style.left=Math.max(8,Math.min(r.left+(r.left>innerWidth/2?r.width-w:0),innerWidth-w-8))+'px';m.style.top=(r.bottom+4+h>innerHeight-8?Math.max(8,r.top-4-h):r.bottom+4)+'px';
  m.querySelector('[role=menuitem]').focus()}
function closeMenu(){const m=$('#menu');if(m)m.remove();if(menuBtn){menuBtn.removeAttribute('aria-expanded');menuBtn=null}}
document.addEventListener('pointerdown',e=>{if(menuBtn&&!e.target.closest('#menu')&&!menuBtn.contains(e.target))closeMenu()});
document.addEventListener('keydown',e=>{const m=$('#menu');if(!m)return;const l=[...m.querySelectorAll('[role=menuitem]')],i=l.indexOf(document.activeElement);
  if(e.key=='Escape'){const b=menuBtn;closeMenu();if(b)b.focus();e.preventDefault();e.stopPropagation()}
  else if(e.key=='ArrowDown'||e.key=='ArrowUp'){l[(i+(e.key=='ArrowDown'?1:-1)+l.length)%l.length].focus();e.preventDefault()}
  else if(e.key=='Tab')closeMenu()},true);

// ---------- small tips on hover and focus ----------
let tipT=null;
function showTip(el){clearTimeout(tipT);tipT=setTimeout(()=>{if(!el.isConnected)return;hideTip();const t=document.createElement('div');t.className='tip';t.id='tip';t.textContent=el.dataset.tip;document.body.append(t);
  const r=el.getBoundingClientRect(),w=t.offsetWidth,h=t.offsetHeight;t.style.left=Math.max(8,Math.min(r.left+r.width/2-w/2,innerWidth-w-8))+'px';t.style.top=(r.top-h-6<8?r.bottom+6:r.top-h-6)+'px'},el.matches(':focus-visible')?0:250)}
function hideTip(){clearTimeout(tipT);const t=$('#tip');if(t)t.remove()}
document.addEventListener('pointerover',e=>{if(e.pointerType=='touch')return;const el=e.target.closest('[data-tip]');if(el)showTip(el);else hideTip()});
document.addEventListener('focusin',e=>{const el=e.target.closest('[data-tip]');if(el&&el.matches(':focus-visible'))showTip(el);else hideTip()});
addEventListener('scroll',()=>{hideTip();if(Math.abs(scrollY-menuY)>24)closeMenu()},{passive:true});

// the section of the client pack you are reading, marked in its list
let SECT=0;
function markSect(){const b=document.querySelectorAll('.toc button');SECT=0;b.forEach((x,i)=>{const h=$('#'+x.dataset.to);if(h&&h.getBoundingClientRect().top<150)SECT=i});b.forEach((x,i)=>i==SECT?x.setAttribute('aria-current','true'):x.removeAttribute('aria-current'))}
addEventListener('scroll',markSect,{passive:true});

// ---------- small shared pieces ----------
const seg=(name,list,on,label)=>`<div class="seg" role="group" aria-label="${esc(label)}">${list.map(([v,t,n])=>`<button type="button" data-do="${name}" data-v="${v}" aria-pressed="${on==v}">${esc(t)}${n!=null?`<small>${n}</small>`:''}</button>`).join('')}</div>`;
const find=(id,val,ph)=>`<span class="find">${icon('search')}<input class="in" type="search" id="${id}" data-in="find" value="${esc(val)}" placeholder="${esc(ph)}" aria-label="${esc(ph)}" autocomplete="off" spellcheck="false"></span>`;
const lvBits=(n,T)=>{const c=cap(n),l=lvl(n.id),t=T?T[n.id]||0:0;let h='';for(let i=1;i<=c;i++)h+=`<i class="${i<=l?'on':i<=t?'want':''}"></i>`;return `<span class="lv" role="img" aria-label="Level ${l} of ${c}${t?', target '+t:''}" data-tip="${LNAME[l]}. Level ${l} of ${c}${t?', target '+t:''}">${h}</span>`};
const beltMark=(id,w=28)=>`<svg class="belt" width="${w}" height="${w*.58}" viewBox="0 0 48 28" aria-hidden="true"><g style="fill:var(--belt-${id.toLowerCase()});stroke:light-dark(#0000004d,#ffffff59)" stroke-width="1.5" stroke-linejoin="round"><path d="M21 13 14.500 26l5 1.200L25 15zM27 13l6.500 13-5 1.200L23 15z"/><rect x="1" y="5" width="46" height="9" rx="2"/><rect x="19" y="3" width="10" height="13" rx="3"/></g></svg>`;
const words=(q,...f)=>{const t=f.join(' ').toLowerCase();return q.toLowerCase().split(/\s+/).every(w=>t.includes(w))};
