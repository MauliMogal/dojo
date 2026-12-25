// ---------- the try-out: a pretend site, so that anybody can see First week without one. Dojo adds this only for "Try it": a customer's page never has it ----------
// DK, from the app's own demo.js, holds the made-up company: its lists, how a careful person fills in a paper, and what a paper changes
const DEMO=(()=>{const TB=DK.lists,list=dt=>TB[dt]=TB[dt]||[],fit=(r,[f,o,v])=>{const x=r[f];return o=='='?x==v||(v===0&&x==null):o=='!='?x!=v:o=='>'?x>v:o=='>='?x>=v:o=='<='?x<=v:o=='in'?v.includes(x):o=='not in'?!v.includes(x):true},copy=x=>JSON.parse(JSON.stringify(x));
  Object.assign(api,{user:async()=>DK.me,list:async(dt,f,w=[],o={})=>{const L=list(dt).filter(r=>w.every(x=>fit(r,x)));return(/desc/.test(o.order||'')?L.slice().reverse():L).slice(0,o.n||200).map(r=>({...r}))},doc:async(dt,n)=>{const r=list(dt).find(r=>r.name==n);if(!r)throw Object.assign(new Error('404'),{status:404});return copy(r)},ask:async()=>null,...DK.api});
  desk.boot=()=>({sysdefaults:{currency:'INR',time_zone:Intl.DateTimeFormat().resolvedOptions().timeZone,date_format:'dd-mm-yyyy',...DK.sys}});

  // P is what the pretend app shows: d the paper, n how many fields are filled, st new, draft or done; or r, a report
  let P=null,busy=false;const count={};
  const table=(head,rows,foot='')=>`<div class="pt"><table><thead><tr>${head.map(h=>`<th class="${h[1]||''}">${h[0]}</th>`).join('')}</tr></thead><tbody>${rows.map(r=>`<tr>${r.map((c,i)=>`<td class="${head[i][1]||''}">${esc(c)}</td>`).join('')}</tr>`).join('')}</tbody>${foot}</table></div>`;
  const report=v=>{const[h,r,t]=DK.reports[v]();return table(h,r,t?`<tfoot><tr>${t.map((c,i)=>`<td class="${h[i][1]||''}">${esc(c)}</td>`).join('')}</tr></tfoot>`:'')};
  // a paper as [key, label, value] and the rows of its table. A change to an old paper fills in only what is new
  const parts=d=>({head:[],rows:[],k:'items',...DK.parts(d)}),fresh=(p,old)=>old?p.f.filter(([k])=>String(p.d[k]??'')!=String(old[k]??'')):p.f;
  const steps=(d,old)=>{const p=parts(d);p.d=d;if(!old)p.f=p.f.filter(f=>!f[3]);return{p,F:fresh(p,old),R:old?0:p.rows.length}},size=(d,old)=>{const s=steps(d,old);return s.F.length+s.R};
  // the paper as far as it is filled: "Show me how" ticks its steps from this
  function live(){if(!P||!P.d)return null;const{p,F}=steps(P.d,P.old),d={...P.d,docstatus:P.st=='done'&&!isSaved(P.d.doctype)?1:P.d.docstatus||0,__islocal:P.st=='new'?1:0,__unsaved:P.st=='edit'?1:0};
    F.slice(P.n).forEach(([k])=>{d[k]=P.old?P.old[k]:null;(DK.twin||{})[k]&&(d[DK.twin[k]]=d[k])});if(!P.old&&d[p.k])d[p.k]=d[p.k].slice(0,Math.max(0,P.n-p.f.length));return d}
  // in Frappe CRM and Helpdesk: is a window open, and which record is on the screen
  const winOn=()=>!!(KIT.spa&&P&&P.d&&P.st=='new'&&DK.window(P.d)),back=()=>!P||!P.d?null:!KIT.spa||P.old?P.d:DK.under(P.d,list,winOn());
  Object.assign(desk,{win:()=>null,mark(){},listen(){},says:()=>'',quick:()=>false,btn:t=>winOn()&&(t!='Send$'||DK.send(P.d)=='Send')||null,ed:()=>winOn()?{innerText:P.n>=size(P.d)?String(P.d.content||P.d.description||''):''}:null,has:l=>!!(P&&P.d&&(winOn()||P.old)&&parts(P.d).f.some(x=>x[1]==l)),val:l=>{if(KIT.spa&&!winOn()&&!(P&&P.old))return'';const d=live(),p=d&&parts(d).f.find(x=>x[1]==l);return p&&p[2]!=null?String(p[2]):''},
    path:()=>{const b=back();return(P&&P.home||b&&KIT.path(b.doctype,b.name)||'').split('/').filter(Boolean).slice(1)},
    name:()=>{const b=back();return b&&(P.st!='new'||winOn())?b.name:''},form:dt=>P&&P.d&&P.d.doctype==dt&&T()&&!done(T())&&(P.st!='done'||P.t==T().uid)&&!KIT.spa?{doc:live()}:null,
    open(o){if(busy)return;P=o.report?{r:o.report}:o.list?{r:o.list}:o.path?{home:o.path}:o.name?{d:list(o.dt).find(r=>r.name==o.name)||{doctype:o.dt,name:o.name},n:99,st:'done'}:{d:{doctype:o.dt},n:0,st:'new'};paint()}});
  const slow=()=>wide()&&!ui.quick&&!matchMedia('(prefers-reduced-motion:reduce)').matches,wait=ms=>new Promise(r=>setTimeout(r,slow()?ms:20));
  // the person does the job, well or with one mistake
  async function act(t,bad){if(busy||!t||!t.x||done(t))return;if(t.ask)return desk.open(t.x.how[0].open);busy=true;const other=bad&&DK.wrong&&DK.wrong(t)||{},dt=other.dt||t.dt(),L=list(dt),x=t.x.want,on=other.dt?'':x.on,seen=LOOK&&LOOK.doc&&LOOK.state!='right'?LOOK.doc.name:'',was=on||(other.dt?'':!KIT.spa||L.some(r=>r.name==seen)?seen:''),base=L.find(r=>r.name==was),old=on||KIT.spa&&base?copy(base||{}):null,now=siteTime(Date.now()),
      d=old?{...old,...DK.paper(t,bad,{list,now,name:was}),...other.d,modified:now+Math.random()}:{owner:DK.me,creation:now,modified:now+Math.random(),docstatus:0,doctype:dt,...DK.paper(t,bad,{list,now,name:was}),...other.d};
    if(!d.name){const n=count[dt]=(count[dt]||0)+1;d.name=DK.number&&DK.number(dt,n)||(DK.prefix[dt]||'')+String(n).padStart(5,'0')}d.doctype=dt;
    const all=size(d,old);P={d,old,n:was&&!old?all:0,st:old?'edit':'new',t:t.uid};paint();while(P.n<all){await wait(260);P.n++;paint()}await wait(300);
    if(was)L.splice(0,L.length,...L.filter(r=>r.name!=was));L.push(d);P.st='draft';const keepIt=isSaved(dt)||x.draft;
    if(!bad&&!keepIt){await tick();await wait(900);d.docstatus=1;d.modified+='s'}
    if(!bad&&DK.book)DK.book(t,x,d,list);
    if(!bad||keepIt)P.st='done';P.old=null;busy=false;await tick();paint()}

  const CSS=`.pn{height:100%;display:grid;grid-template-rows:auto minmax(0,1fr);gap:16px;padding:16px;background:var(--surface-gray-1)}
.ps{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:10px 24px}.ps b{font-weight:600}.ps p{max-width:52ch;font-size:14px;line-height:20px;color:var(--ink-gray-7)}
.pe{position:relative;display:grid;grid-template-columns:190px minmax(0,1fr);border-radius:12px;overflow:hidden;background:var(--surface-base);box-shadow:var(--shadow-sm)}
.pm{padding:14px 8px;border-right:1px solid var(--outline-gray-1);background:var(--surface-gray-1);font-size:13px;color:var(--ink-gray-7)}.pm b{display:block;padding:0 10px 10px;font-size:14px;font-weight:600;color:var(--ink-gray-9)}.pm span{display:block;padding:5px 10px;border-radius:7px}.pm .on{background:var(--surface-raised);color:var(--ink-gray-9);box-shadow:var(--shadow-sm)}
.pd{overflow:auto}.pd header{display:flex;align-items:center;gap:10px;height:48px;padding:0 20px;border-bottom:1px solid var(--outline-gray-1)}.pd header b{font-size:15px;font-weight:600}
.pc{height:20px;padding:0 8px;border-radius:99px;font-size:12px;line-height:20px;font-weight:500;white-space:nowrap;background:var(--amber-bg);color:var(--amber-ink)}.pc.draft{background:var(--red-bg);color:var(--red-ink)}.pc.done{background:var(--blue-bg);color:var(--blue-ink)}
.pf{display:grid;grid-template-columns:1fr 1fr;gap:14px 20px;padding:18px 20px}.pf div{min-width:0}.pf label,.pf small{display:block;margin-bottom:4px;font-size:13px;color:var(--ink-gray-6)}.pf p{min-height:30px;padding:4px 10px;border-radius:8px;background:var(--surface-gray-2);font-size:14px;line-height:22px;font-weight:500;overflow-wrap:anywhere}
.pf .tk{display:flex;align-items:center;gap:8px;font-size:14px}.pf .tk i{display:grid;place-items:center;width:16px;height:16px;border-radius:4px;box-shadow:inset 0 0 0 1px var(--outline-gray-4)}.pf .tk .y{background:var(--surface-gray-10);color:var(--ink-base);box-shadow:none}.pf .tk .ic{width:12px;height:12px;stroke-width:3}
.pw{margin:0 20px 20px}.pt{border:1px solid var(--outline-gray-2);border-radius:10px;overflow:auto}.pt table{width:100%;border-collapse:collapse;font-size:13px}.pt th,.pt td{padding:8px 10px;text-align:left;font-weight:420;border-bottom:1px solid var(--outline-gray-1)}.pt th{background:var(--surface-gray-2);color:var(--ink-gray-6)}.pt tbody tr:last-child td{border-bottom:0}.pt td:first-child{font-weight:500}.pt .r{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}.pt tfoot td{border:0;border-top:1px solid var(--outline-gray-2);font-weight:600}.pt .em td{color:var(--ink-gray-5);font-weight:420}
.px{display:grid;grid-template-columns:auto auto;justify-content:end;gap:4px 24px;margin:0 20px 20px;font-size:14px}.px dt{color:var(--ink-gray-6)}.px dd{margin:0;text-align:right;font-variant-numeric:tabular-nums}.px .g{font-weight:600;color:var(--ink-gray-9)}
.fr{outline:2px solid #0289f7;outline-offset:4px;border-radius:8px}.p0{padding:28px 20px;color:var(--ink-gray-6);font-size:14px;max-width:52ch}
.ap{display:grid;grid-template-columns:minmax(0,1fr) 270px;height:calc(100% - 48px)}.ap>div{padding:16px 20px;overflow:auto}.ap .rt{border-left:1px solid var(--outline-gray-1)}.ft{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}.pd header .sp{flex:1}.pd header .mu{color:var(--ink-gray-6)}
.ev{display:grid;gap:12px;font-size:14px}.ev li{padding:9px 12px;border:1px solid var(--outline-gray-1);border-radius:10px;overflow-wrap:anywhere}.ev small{display:block;color:var(--ink-gray-6);font-size:12px}.ev .in{background:var(--amber-bg);border-color:transparent}.ev .lg{border:0;padding:0 12px;color:var(--ink-gray-6)}
.fl2{display:grid;grid-template-columns:96px minmax(0,1fr);gap:4px 10px;font-size:13px;line-height:20px}.fl2 dt{color:var(--ink-gray-6);padding:3px 0}.fl2 dd{margin:0;padding:3px 6px;border-radius:6px;overflow-wrap:anywhere;font-weight:500}.fl2 .no{color:var(--ink-gray-5);font-weight:420}
.pb{display:inline-flex;align-items:center;height:28px;padding:0 10px;border-radius:8px;background:var(--surface-gray-2);font-size:13px;font-weight:500;white-space:nowrap}.pb.k{background:var(--surface-gray-10);color:var(--ink-base)}
.dg{position:absolute;inset:0;display:grid;place-items:center;padding:20px;background:rgb(0 0 0/.18)}.dg>div{width:min(100%,460px);max-height:100%;overflow:auto;border-radius:14px;background:var(--surface-raised);box-shadow:var(--shadow-md)}.dg h4{margin:0;padding:16px 20px 0;font-size:16px;font-weight:600}.dg .row{justify-content:flex-end;padding:0 20px 18px}
@media (max-width:1180px){.pe{grid-template-columns:minmax(0,1fr)}.pm{display:none}.ap{grid-template-columns:minmax(0,1fr) 230px}}`;
  const field=([k,l,v],y,on)=>{const c=k==on||l==on?'fr':'';return typeof v=='boolean'?`<div class="${c}"><small>&nbsp;</small><p class="tk" style="background:none;padding:0"><i class="${y&&v?'y':''}">${y&&v?icon('check'):''}</i>${l}</p></div>`:`<div class="${c}"><small>${l}</small><p>${y&&v!=null?esc(v):''}</p></div>`};
  const idle=()=>S&&S.i>=0?'The champion reads the message, then does the work here.':'Press the button on the left. Then messages come in, one by one.';
  const next1=t=>{const z=ui.guide&&t&&!done(t)&&!t.ask?stepsNow(t):null;return z&&z.H[z.at]||null};
  // the Desk: a form with fields and a table
  function deskHtml(t){if(P&&P.r)return `<header><b>${P.r}</b></header><div class="pw" style="margin-top:16px">${report(P.r)}</div>`;
    const d=P&&P.d;if(!d)return `<header><b>Home</b></header><p class="p0">${idle()}</p>`;
    const{p,F}=steps(d,P.old),st=next1(t),on=st?st.f:'',far=P.n>=size(d,P.old),rows=P.old?p.rows:p.rows.slice(0,Math.max(0,P.n-p.f.length)),val=x=>{const i=F.findIndex(f=>f[0]==x[0]);return P.old?i<0||i<P.n?x:[x[0],x[1],parts(P.old).f.find(f=>f[0]==x[0])?.[2]]:x};
    return `<header><b>${P.st=='new'?'New '+esc(d.doctype):esc(DK.title&&DK.title(d)||d.name)}</b><span class="pc ${P.st=='edit'?'new':P.st}">${P.st=='new'||P.st=='edit'?'Not Saved':P.st=='draft'?'Draft':d.docstatus==2?'Cancelled':isSaved(d.doctype)?DK.saved&&DK.saved(d)||'Enabled':'Submitted'}</span></header>
      <div class="pf">${p.f.map((x,i)=>field(val(x),P.old||i<P.n,on)).join('')}</div>
      ${p.head.length?`<div class="pw ${p.k==on?'fr':''}">${rows.length?table(p.head,rows):table(p.head,[p.head.map((h,i)=>i?'':'No rows')]).replace('<tbody><tr>','<tbody><tr class="em">')}</div>`:''}
      ${far&&DK.sums?DK.sums(d):''}`}
  // Frappe CRM and Helpdesk: a list, a record with its story on the left and its fields on the right, a window on top for something new
  function appHtml(t){if(P&&P.r)return `<header><b>${P.r}</b></header><div class="pw" style="margin-top:16px">${report(P.r)}</div>`;
    const d=P&&P.d,st=next1(t),hit=x=>st&&x&&[st.btn,st.lab,st.item].some(b=>b&&b.replace(/\$$/,'')==x)?'fr':'',win=winOn()?d:null,page=back();let h='';
    if(page){const shown=P.old?{...P.old}:page;if(P.old)steps(d,P.old).F.slice(0,P.n).forEach(([k])=>shown[k]=d[k]);const g=DK.record(shown,list);
      h=`<header><span class="mu">${esc(g.list)} /</span><b>${esc(g.title)}</b><span class="sp"></span>${g.buttons.filter(b=>b[0]).map(b=>`<span class="pb ${b[1]||''} ${hit(b[0])}">${esc(b[0])}</span>`).join('')}</header><div class="ap"><div><ul class="ev">${g.story.map(e=>`<li class="${e.k||''}">${e.who?`<small>${esc(e.who)}</small>`:''}${esc(e.t)}</li>`).join('')}</ul>${g.foot?`<p class="ft">${g.foot.map(b=>`<span class="pb ${hit(b)}">${esc(b)}</span>`).join('')}</p>`:''}</div><div class="rt"><dl class="fl2">${g.f.map(([k,l,v])=>`<dt>${esc(l)}</dt><dd class="${v?'':'no'} ${hit(l)}">${esc(v||'…')}</dd>`).join('')}</dl></div></div>`}
    else{const n=DK.home(P&&P.home||P&&P.d&&KIT.path(P.d.doctype)||DK.start,list);h=`<header><b>${esc(n.title)}</b><span class="sp"></span><span class="pb k ${hit('Create')}">Create</span></header>${n.rows.length?`<div class="pw" style="margin-top:16px">${table(n.head,n.rows)}</div>`:''}<p class="p0">${idle()}</p>`}
    if(win){const p=steps(win).p,go=DK.send(win);h+=`<div class="dg"><div><h4>${esc(DK.window(win))}</h4><div class="pf">${p.f.map((x,i)=>field(x,i<P.n,st?st.lab||st.f:'')).join('')}</div><div class="row"><span class="pb k ${P.n>=p.f.length?hit(go):''}">${esc(go)}</span></div></div></div>`}
    return h}
  const can=t=>t&&t.x&&!done(t)&&S.pause==null&&!busy,bad=()=>!!(LOOK&&LOOK.miss&&LOOK.miss.length&&LOOK.state!='right'&&LOOK.state!='wait');
  const buttons=(t,c)=>btn('demoOk',t&&t.ask?t.x&&t.x.how[0].open.report?'Open the report':'Open the list':bad()?'Correct it':'Do it right','solid',c?'':'disabled')+btn('demoBad','Make a mistake','outline',c&&!t.ask&&!bad()&&!(DK.easy||[]).includes(t.job)?'':'disabled');
  return{act,mini:t=>t.ask&&t.x?`<style>${CSS}.pt{max-height:220px}</style>${(o=>{if(!o.path)return report(o.report||o.list);const n=DK.home(o.path,list);return table(n.head,n.rows)})(t.x.how[0].open)}`:`<div class="row">${buttons(t,can(t))}</div>`,
    pane(){const t=S&&T(),c=can(t),now=P&&(P.r||P.d&&P.d.doctype)||DK.first,at=KIT.spa?DK.where(P,back()):now,M=DK.menu,m=Object.keys(M).find(k=>M[k].includes(at))||Object.keys(M)[0];
      return `<style>${CSS}</style><div class="pn"><div class="ps"><div><b>You play the champion</b><p>On a practice site, ${KIT.app} is open here and the champion does the work. In this try-out you only say what the champion does.</p></div><div class="row">${buttons(t,c)}</div></div>
        <div class="pe"><div class="pm" aria-hidden="true"><b>${m}</b>${M[m].map(x=>`<span class="${P&&x==at?'on':''}">${x}</span>`).join('')}</div><div class="pd">${KIT.spa?appHtml(t):deskHtml(t)}</div></div></div>`}}})();
store.get=()=>null;store.set=()=>{};
DO.demoOk=()=>DEMO.act(T());DO.demoBad=()=>DEMO.act(T(),true);
