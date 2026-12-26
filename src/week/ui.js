// ---------- the screen ----------
const ICON=/*ICONS*/{};
const icon=(n,c='')=>`<svg class="ic ${c}" viewBox="0 0 24 24" aria-hidden="true">${ICON[n]||''}</svg>`;
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const fmt=s=>esc(s).replace(/`([^`]+)`/g,'<code>$1</code>');
const ui={tab:'talk',guide:false,stuck:false,says:'',val:{},quick:false,bad:'',copied:false,team:null,ask:false};
const host=document.createElement('div');host.id='first-week';host.lang=PLAN.lang||'en';const root=host.attachShadow({mode:'open'});
const $=s=>root.querySelector(s),wide=()=>innerWidth>=1000;
const btn=(d,t,c='',a='')=>`<button type="button" class="btn ${c}" data-do="${d}" ${a}>${t}</button>`;
const initials=n=>{const p=n.replace(/^(the|your|m\/s)\s+/i,'').split(/\s+/);return((p[0]||'?')[0]+((p[1]||'')[0]||'')).toUpperCase()};
const tint=n=>'t'+([...n].reduce((a,c)=>a+c.charCodeAt(0),0)%4);
const dayName=d=>w('day'+d),mins=t=>S.t0[t.uid]&&S.t1[t.uid]?Math.max(1,Math.round((S.t1[t.uid]-S.t0[t.uid])/6e4)):0;
const big=s=>s.charAt(0).toUpperCase()+s.slice(1),noun=dt=>w('n_'+dt.replace(/ /g,''));

function frame(){root.innerHTML=`<style>/*CSS*/</style><div class="fw" id="fw"><section class="side" aria-label="${esc(w('title'))}"><header class="top" id="top"></header><div class="feed" id="feed" tabindex="0" role="region" aria-label="${esc(w('tabTalk'))}"></div><footer class="dock" id="dock"></footer><p class="sr" role="status" aria-live="polite" id="live"></p></section><button type="button" class="tab" data-do="hide" id="tab" hidden></button><div class="desk" id="desk"></div></div>`;
  document.body.append(host);document.documentElement.style.overflow='hidden';document.title=w('title')}
const put=(el,h)=>{if(!el||el.__h===h)return false;const a=root.activeElement,id=a&&el.contains(a)?a.id:'',c=id&&a.selectionStart,dd=!id&&a&&el.contains(a)?a.dataset.do+(a.dataset.v||''):'';el.__h=h;el.innerHTML=h;for(const k in ui.val){const i=el.querySelector('#'+k);if(i)i.value=ui.val[k]}
  if(id&&$('#'+id)){$('#'+id).focus();try{$('#'+id).setSelectionRange(c,c)}catch(e){}}else if(dd){const b=[...el.querySelectorAll('[data-do]')].find(b=>b.dataset.do+(b.dataset.v||'')==dd);if(b)b.focus()}return true};

function topBar(){const has=S&&RUN.length&&S.i>=0,days=has?[...new Set(RUN.map(t=>t.day))]:[],tabs=[['talk','tabTalk'],['jobs','tabJobs'],['team','tabTeam']];
  return `<div class="r1"><h1>${esc(w('title'))}</h1>${has?`<div class="tabs" role="group">${tabs.map(([v,k])=>`<button type="button" data-do="tab" data-v="${v}" aria-pressed="${ui.tab==v}">${esc(w(k))}</button>`).join('')}</div>`:`<span class="badge">${esc(w('practice'))}</span>`}${wide()&&desk.el?btn('hide',icon('panel-left-close'),'ghost icon',`aria-label="${esc(w('hide'))}" title="${esc(w('hide'))}"`):S&&has&&!PLAN.demo?btn('erp',icon('external-link')+esc(w('openErp')),'sm'):''}</div>${has?`<ol class="days">${days.map(d=>{const L=RUN.filter(t=>t.day==d&&!(S.skip[t.uid]=='dep')),n=L.filter(done).length,now=(S.pause??(T()||{}).day)==d;return `<li class="${n==L.length?'full':''} ${now?'now':''}"><span>${esc(w('d'+d))}</span><i style="--n:${L.length?n/L.length:1}"></i><b class="sr">${n} / ${L.length}</b></li>`}).join('')}</ol>`:''}`}

function bubble(v,cur){return `<div class="msg ${cur?'cur':''}"><span class="av ${tint(v.who.n)}" aria-hidden="true">${esc(initials(v.who.n))}</span><div><p class="who"><b>${esc(v.who.n)}</b> <small>${esc(v.who.ch)}</small></p><div class="bub"><p>${esc(v.open)}</p>${v.lines&&v.lines.length?`<table>${v.lines.map(l=>`<tr><td class="q">${esc(l[0])}</td><td>${esc(l[1])}</td>${l[2]?`<td class="r">${esc(l[2])}</td>`:''}</tr>`).join('')}</table>`:''}${v.close?`<p>${esc(v.close)}</p>`:''}</div>`}
function outcome(t){const u=t.uid;if(u in S.skip)return `<p class="res mut">${icon('minus')}<span>${esc(w(S.skip[u]=='dep'?'skipDep':'skipped'))}</span></p>`;
  if(u in S.ans)return S.ans[u]==null?'':`<p class="res ok">${icon('check')}<span><b>${esc(S.ans[u])}</b>. ${esc(w(alone(t)?'rightAlone':'rightHelp'))}</span></p>`;
  const d=C1[S.doc[u]],m=mins(t),sum=d&&KIT.worth?KIT.worth(d):0;return `<p class="res ok">${icon('check')}<span><button type="button" class="lk" data-do="doc" data-v="${esc(u)}">${esc(d?big(nameOf(d)):S.doc[u])}</button>${sum?', '+esc(money(sum)):''}. ${esc(w(alone(t)?'rightAlone':'rightHelp'))}${m&&m<240?` <small>${esc(w('minutes',{n:m}))}</small>`:''}</span></p>`}
function talk(){let h='',day=-1;if(S.i<0)return welcome();
  RUN.slice(0,S.i+1).forEach((t,k)=>{const v=S.view[t.uid],cur=k==S.i&&!done(t);if(k==S.i&&S.pause!=null)return;if(!v&&!(t.uid in S.skip)&&!cur)return;if(!v&&S.skip[t.uid]=='dep')return;
    if(t.day!=day){day=t.day;h+=`<h2>${esc(dayName(day))} <small>${esc(w('day'+day+'t'))}</small></h2>`}
    h+=v?bubble(v,cur)+(done(t)?outcome(t):'')+'</div></div>':cur?`<p class="typing"><i></i><i></i><i></i></p>`:''});
  if(S.pause!=null&&T())h+=dayCard(RUN[S.i-1].day,T().day);else if(!T()&&S.i>=RUN.length)h+=endCard();return h}
function welcome(){const m=RUN.length*5,h=Math.round(m/30)/2,time=m<50?w('mins',{n:Math.ceil(m/10)*10}):h==1?w('hour1'):w('hours',{n:num(h,1)});return `<div class="hello">${[1,2,3].map(n=>`<p>${fmt(w('hello'+n,{name:X.name.split(' ')[0]}))}</p>`).join('')}<p class="mut">${esc(w('hello4',{n:RUN.length,h:time}))}</p>${safeHtml()}</div>`}
function safeHtml(){const s=X.safe;if(!s||!s.boss&&!s.points.length)return'';if(!s.points.length)return `<p class="st ok">${icon('check')}<span>${esc(w('safeOk'))}</span></p>`;
  return `<div class="note amber">${icon('triangle-alert')}<div>${s.boss?`<p><b>${esc(w('safeT'))}</b></p><ul class="miss">${s.points.map(p=>`<li>${fmt(p)}</li>`).join('')}</ul>`:`<p>${esc(w('safeTell',{coach:coach()}))}</p>`}</div></div>`}
function dayCard(d,n){const L=RUN.filter(t=>t.day==d&&S.skip[t.uid]!='dep'),a=L.filter(t=>done(t)&&alone(t)).length;return `<div class="card"><h3>${esc(w('dayDone',{day:dayName(d)}))}</h3><p>${esc(w('dayAlone',{a,n:L.length}))}</p><p class="mut">${esc(w('stop'))}</p></div>`}
function endCard(){const r=result(),B=S.bill,li=l=>`<ul class="jl">${l.map(j=>`<li>${esc(w('j_'+j))}</li>`).join('')}</ul>`;
  return `<div class="card end"><h3>${esc(w('end1'))}</h3>${r.more.length?(r.ready.length?`<p>${esc(w('endReady'))}</p>${li(r.ready).replace('jl','jl ok')}`:'')+`<p>${esc(w(r.ready.length?'endMore':'endNone'))}</p>${li(r.more).replace('jl','jl re')}`:`<p>${esc(w('endAll'))}</p>`}${B.length>1&&B[B.length-1]<B[0]?`<p>${esc(w('faster',{a:num(B[0],1),b:num(B[B.length-1],1)}))}</p>`:''}</div>`}

// the lower part: what I see now, and what you can do
function dockHtml(){const t=T();
  if(S.i<0)return `<div class="row">${btn('begin',esc(w('start',{day:dayName(RUN[0].day)})),'solid lg wide')}</div>`;
  if(S.pause!=null&&t)return `<div class="row">${btn('go',esc(w('begin',{day:dayName(t.day)})),'solid lg wide')}</div>`;
  if(!t){const r=result(),wa=(PLAN.coach||{}).wa;return `<div class="row">${r.more.length&&!S.round?btn('again',icon('repeat')+esc(w('endAgain')),'solid'):''}${wa?btn('send',esc(w('sendRes',{coach:coach()})),r.more.length&&!S.round?'':'solid'):''}${btn('copy',icon('copy')+esc(ui.copied?w('copied'):w('copyRes')),wa||r.more.length&&!S.round?'':'solid')}</div>${ui.raw?`<label class="fl" for="raw">${esc(w('copyFail'))}</label><textarea id="raw" rows="5" readonly>${esc(resultText())}</textarea>`:''}`}
  if(done(t)||!t.x&&!S.view[t.uid])return '';
  if(ui.stuck){const wa=(PLAN.coach||{}).wa;return `<label class="fl" for="stk">${esc(w('stuck1'))}</label><p class="mut s">${esc(w('stuck2'))}</p><textarea id="stk" rows="3" maxlength="400"></textarea><div class="row">${wa?btn('stuckwa',esc(w('stuckSend',{coach:coach()})),'solid'):btn('stuckkeep',esc(w('stuckKeep')),'solid')}${btn('skip',esc(w('stuckSkip')))}${btn('unstuck',esc(w('cancel')),'ghost')}</div>`}
  let h='';
  if(ui.says)h+=`<div class="note amber">${icon('triangle-alert')}<div><p class="mut s">${esc(w('siteSays'))}</p><p>${fmt(ui.says)}</p></div></div>`;
  if(t.ask){const x=t.x||{};h+=t.ask=='pick'?`<p class="fl">${esc(w('choose'))}</p><div class="opts">${((x.want||{}).opts||[]).map(o=>btn('pick',esc(((x.want||{}).label||{})[o]||o),'outline',`data-v="${esc(o)}"`)).join('')}</div>`:`<form class="ansf" data-form="ans"><label class="sr" for="ans">${esc(w('answer'))}</label><input id="ans" inputmode="decimal" autocomplete="off" placeholder="${esc(w('answer'))}">${btn('ans',esc(w('check')),'solid')}</form>`;if(ui.bad)h+=`<p class="st re">${icon('circle-help')}<span>${esc(ui.bad)}</span></p>`}
  else{const l=LOOK&&LOOK.state!='wait'?LOOK:null,n=noun(t.what||t.dt()),pts=()=>`<ul class="miss">${l.miss.map(m=>`<li>${fmt(m)}</li>`).join('')}</ul>`;
    if(off)h+=`<p class="st re">${icon('cloud-off')}<span>${esc(w('loadFail'))}</span></p>`;
    else if(!l)h+=`<p class="st"><i class="pulse"></i><span>${esc(w('waiting',{doc:n}))}</span></p>`;
    else if(l.state=='draft'&&!l.miss.length)h+=`<p class="st ok"><i class="pulse"></i><span>${fmt(w('draftOk',{doc:n}))}</span></p>`;
    else if(l.state=='draft')h+=`<div class="st re">${icon('eye')}<div><p>${fmt(w('draftBad',{doc:n}))}</p>${pts()}</div></div>`;
    else if(l.state=='half')h+=`<div class="st re">${icon('eye')}<div><p>${fmt(w('half',{name:nameOf(l.doc)}))}</p>${pts()}</div></div>`;
    else if(l.state=='wrong')h+=`<div class="st re">${icon('circle-help')}<div><p>${fmt(w('wrong',{name:nameOf(l.doc)}))}</p>${pts()}${l.quiet?'':`<p class="mut">${fmt(w(isSaved(t.dt())||(t.x&&t.x.want||{}).draft?t.mend||'mendNew':Object.keys(S.wrong).length>1?'mend2':'mend'))}</p>`}</div></div>`}
  if(ui.guide)h+=guideHtml(t);
  if(PLAN.demo&&!wide())h+=DEMO.mini(t);
  return h+`<div class="row">${btn('guide',esc(w(ui.guide?'howHide':'how')),ui.guide?'':'outline')}${btn('stuck',esc(w('stuck')),'ghost')}</div>`}
function stepsNow(t){const H=(t.x&&t.x.how)||[],dt=t.dt(),f=t.ask?null:desk.form(dt),on=t.x&&t.x.want&&t.x.want.on,live=f?f.doc:LOOK&&!LOOK.quiet&&LOOK.doc||on&&(D[dt]||new Map()).get(on)||null,o=desk.name(),q=!t.ask&&desk.quick(dt);let d=null;const ok=H.map(s=>{try{d=q?desk.quickDoc():live;return!!(s.ok&&s.ok(d,o,q))}catch(e){return false}});
  H.forEach((s,i)=>{if(s.open&&ok.slice(i+1).some(Boolean))ok[i]=true});return{H,ok,at:ok.findIndex(x=>!x)}}
function guideHtml(t){const{H,ok,at}=stepsNow(t),live=(!!desk.win()||!!PLAN.demo&&wide())&&!t.ask;return `<ol class="steps">${H.map((s,i)=>`<li class="${ok[i]?'ok':''} ${live&&i==at?'now':''}">${ok[i]?icon('check'):`<i>${i+1}</i>`}<span>${fmt(s.t)}${s.open&&!ok[i]?` <button type="button" class="lk" data-do="open" data-v="${i}">${esc(w('openIt'))}</button>`:''}</span></li>`).join('')}</ol>${live&&H[at]&&(H[at].f||H[at].sel||H[at].lab||H[at].btn||H[at].row||H[at].ed)?`<p class="mut s">${esc(w('stepsHelp'))}</p>`:''}`}

function jobsHtml(){const r=result(),st=j=>{const l=r.last[j],b=r.by[j];return l=='alone'?['ok','check',w('jobAlone')]:l=='help'?['re','repeat',w('jobHelp')]:l=='skip'?['mut','minus',w('jobSkip')]:['','circle',w('jobTodo')]};
  return `${X.safe&&X.safe.boss?safeHtml():''}<ul class="jobs">${r.jobs.map(j=>{const[c,i,x]=st(j);return `<li class="${c}">${icon(i)}<span>${esc(w('j_'+j))}</span><small>${esc(x)}</small></li>`}).join('')}</ul>${LEFT.length?`<h2>${esc(w('leftOut'))}</h2>${[...new Set(LEFT.map(l=>l.why))].map(y=>`<p class="s lo"><b>${esc(w(y))}</b> ${esc(LEFT.filter(l=>l.why==y).map(l=>w('j_'+l.job)).join(', '))}.</p>`).join('')}`:''}
  <h2>${esc(w('uses'))}</h2><p class="mut">${esc(w('usesT'))}</p><ul class="uses">${KIT.uses().filter(Boolean).map(x=>x.name).filter((n,i,a)=>a.indexOf(n)==i).map(n=>`<li>${esc(n)}</li>`).join('')}</ul>
  ${ui.ask?`<p>${esc(w('restartQ'))}</p><div class="row">${btn('restart',esc(w('restartY')),'solid')}${btn('norestart',esc(w('cancel')),'ghost')}</div>`:`<div class="row">${btn('copy',icon('copy')+esc(ui.copied?w('copied'):w('copyRes')))}${btn('askrestart',esc(w('restart')),'ghost')}</div>`}`}
function teamHtml(){const L=ui.team;if(!L)return `<p class="typing"><i></i><i></i><i></i></p>`;return `<h2>${esc(w('teamT'))}</h2>${L.length?`<ul class="jobs">${L.map(p=>`<li><span class="av ${tint(p.n)}" aria-hidden="true">${esc(initials(p.n))}</span><span>${esc(p.n)}<small class="bl">${esc(p.t)}</small></span></li>`).join('')}</ul>`:''}${L.length<2?`<p class="mut">${esc(w('teamNone'))}</p>`:''}`}
// who made what since the week began: counts only, from the lists this person may read
async function team(){const m={};for(const dt of new Set(RUN.filter(t=>!t.ask).map(t=>t.dt()))){const L=await soft(api.list(dt,['owner'],[['creation','>=',S.start],['docstatus','!=',2]],{n:500}),[]);L.forEach(r=>{const p=m[r.owner]=m[r.owner]||{};p[dt]=(p[dt]||0)+1})}
  const U=await soft(api.list('User',['name','full_name'],[['name','in',Object.keys(m).concat('-')]]),[]);ui.team=Object.entries(m).map(([u,c])=>({n:(U.find(x=>x.name==u)||{}).full_name||u.split('@')[0],t:Object.entries(c).map(([dt,n])=>`${noun(dt)}: ${n}`).join(', '),k:Object.values(c).reduce((a,b)=>a+b,0)})).sort((a,b)=>b.k-a.k);paint()}

let lastLive='';
function paint(){if(!S)return;put($('#top'),topBar());const f=$('#feed'),low=f.scrollHeight-f.scrollTop-f.clientHeight<140,ch=put(f,ui.tab=='talk'?talk():ui.tab=='jobs'?jobsHtml():teamHtml());
  let dk=false;$('#dock').hidden=ui.tab!='talk';if(ui.tab=='talk')dk=put($('#dock'),dockHtml());else $('#dock').__h=null;$('#dock').classList.toggle('empty',!$('#dock').innerHTML);
  if((ch||dk)&&ui.tab=='talk'&&(low||ui.jump)){f.scrollTop=f.scrollHeight;ui.jump=false}
  const say=ui.tab=='talk'&&($('#dock .st')||{}).textContent||'';if(say!=lastLive){lastLive=say;$('#live').textContent=say}
  if(PLAN.demo)put($('#desk'),wide()?DEMO.pane():'');
  const t=T();desk.mark(ui.guide&&t&&!done(t)&&ui.tab=='talk'&&!ui.stuck?(z=>z.H[z.at])(stepsNow(t)):null)}

const DO={
  tab:v=>{ui.tab=v;ui.jump=v=='talk';ui.ask=false;if(v=='team'){ui.team=null;team()}paint();if(v!='talk')$('#feed').scrollTop=0},
  hide:()=>{const c=$('#fw').classList.toggle('shut');$('#tab').hidden=!c;put($('#tab'),icon('message-circle')+`<span>${esc(w('tabTalk'))}</span>`);$('#tab').setAttribute('aria-label',w('show'));if(c)$('#tab').focus()},
  erp:()=>window.open(KIT.home,'site'),
  begin:async()=>{S.i=-1;S.open=RUN[0].day;S.begun=Date.now();ui.jump=true;await next()},
  go:async()=>{S.open=S.pause;delete S.pause;ui.jump=true;keep();paint();await show();paint();tick()},
  guide:()=>{ui.guide=!ui.guide;if(ui.guide){S.help[T().uid]=1;keep()}paint()},
  open:v=>{const s=T().x.how[+v];desk.open(s.open)},doc:u=>{const t=RUN.find(x=>x.uid==u);desk.open({dt:(C1[S.doc[u]]||{}).doctype||t.dt(),name:S.doc[u]})},
  stuck:()=>{ui.stuck=true;paint();$('#stk')&&$('#stk').focus()},unstuck:()=>{ui.stuck=false;paint()},
  stuckkeep:()=>{note();ui.stuck=false;paint()},stuckwa:()=>{const x=note();ui.stuck=false;window.open('https://wa.me/'+String(PLAN.coach.wa).replace(/\D/g,'')+'?text='+enc(w('shareWa',{job:w('j_'+T().job),text:x})),'_blank','noopener');paint()},
  skip:()=>{const t=T();note();S.skip[t.uid]='own';ui.stuck=false;reset();keep();next()},
  ans:()=>answer($('#ans').value),pick:v=>answer(v),
  again:async()=>{const r=result();S.again=[...new Set(RUN.filter(t=>r.more.includes(t.job)&&!alone(t)&&S.skip[t.uid]!='dep').map(t=>t.id))];S.round=1;RUN=RUN.filter(t=>!t.round);addRound();S.i=RUN.findIndex(t=>t.round);S.open=5;ui.jump=true;keep();paint();await show();paint();tick()},
  copy:()=>copyText(resultText()),send:()=>window.open('https://wa.me/'+String(PLAN.coach.wa).replace(/\D/g,'')+'?text='+enc(resultText()),'_blank','noopener'),
  askrestart:()=>{ui.ask=true;paint();$('#feed').scrollTop=1e6},norestart:()=>{ui.ask=false;paint()},
  // a new round reads the site again: the days, prices and stock of the last round have changed it
  restart:async()=>{S=blank();S.start=siteTime(Date.now()-5000);keep();D={};C1={};ui.ask=false;ui.tab='talk';put($('#feed'),`<p class="typing"><i></i><i></i><i></i></p>`);await soft(readSite(),null);reset();await plan();keep();paint()},
  retry:()=>location.reload(),login:()=>location.href='/login?redirect-to='+enc(location.pathname),
};
const reset=()=>{ui.guide=false;ui.stuck=false;ui.says='';ui.bad='';ui.val={};ui.jump=true;LOOK=null;ui.copied=false};
function note(){const x=($('#stk')||{}).value||'';if(x.trim())S.stuck.push({job:T().job,t:x.trim().slice(0,400)});S.help[T().uid]=1;delete ui.val.stk;keep();return x.trim()}
async function answer(v){const t=T(),x=t.x.want;if(t.ask=='pick'){if(![].concat(x.pick).includes(v)){ui.bad=w('notYet');S.wrong[t.uid]=1;keep();return paint()}S.ans[t.uid]=(x.label||{})[v]||v}
  else{const n=parseFloat(String(v).replace(/[^\d.\-]/g,''));if(!isFinite(n))return;let L=[];try{L=await sums(x.sum,x)}catch(e){off=true;return paint()}if(!L.some(z=>near(z,n,Math.max(1,Math.abs(z)*.0005))&&(z>1||n==z))){ui.bad=w('notYet');S.wrong[t.uid]=1;keep();return paint()}S.ans[t.uid]=num(n)}
  S.t1[t.uid]=Date.now();reset();keep();paint();setTimeout(next,ui.quick?0:900)}
async function copyText(t){let ok=false;try{await navigator.clipboard.writeText(t);ok=true}catch(e){}if(!ok){ui.raw=true;paint();const a=$('#raw');if(a){a.focus();a.select();try{ok=document.execCommand('copy')}catch(e){}}}if(ok){ui.copied=true;paint();setTimeout(()=>{ui.copied=false;paint()},2500)}}

root.addEventListener('click',e=>{const b=e.target.closest('[data-do]');if(!b)return;const f=DO[b.dataset.do];if(f)f(b.dataset.v)});
root.addEventListener('submit',e=>{e.preventDefault();if(e.target.dataset.form=='ans')DO.ans()});
root.addEventListener('input',e=>{if(e.target.id)ui.val[e.target.id]=e.target.value});
root.addEventListener('keydown',e=>{if(e.key=='Enter'&&e.target.id=='ans'){e.preventDefault();DO.ans()}if(e.key=='Escape'&&ui.stuck)DO.unstuck()});

// a full-screen word when the week can't begin
function block(h,p,b=''){root.querySelector('#top').innerHTML=`<div class="r1"><h1>${esc(w('title'))}</h1></div>`;put($('#feed'),`<div class="hello"><h3>${esc(h)}</h3>${p}</div>`);$('#dock').__h=null;put($('#dock'),b?`<div class="row">${b}</div>`:'');$('#dock').classList.toggle('empty',!b)}

async function boot(){frame();put($('#feed'),`<p class="typing"><i></i><i></i><i></i></p>`);let me='';
  try{me=await api.user()}catch(e){if(e.status!=403&&e.status!=401)return block(w('loadFail'),'',btn('retry',esc(w('again')),'solid'))}
  if(!me||me=='Guest')return block(w('login1'),`<p>${esc(w('login2'))}</p>`,btn('login',esc(w('loginBtn')),'solid lg wide'));
  if(cookie('system_user')=='no')return block(w('login1'),`<p>${esc(w('notStaff',{coach:coach()}))}</p>`);
  if(wide()&&!PLAN.demo){$('#desk').innerHTML=`<iframe src="${KIT.home}" title="${KIT.app}"></iframe>`;desk.el=$('#desk iframe');await desk.wait()}
  if(!PLAN.demo&&!desk.boot())desk.el=null;$('#fw').classList.toggle('solo',!desk.el&&!PLAN.demo);
  try{await readSite()}catch(e){return e.guest?block(w('login1'),`<p>${esc(w('login2'))}</p>`,btn('login',esc(w('loginBtn')),'solid lg wide')):block(w(e.status==403?'login1':'loadFail'),e.status==403?`<p>${esc(w('notStaff',{coach:coach()}))}</p>`:'',btn('retry',esc(w('again')),'solid'))}
  if(X.need.length)return block(w('few1'),`<p>${esc(w('few2'))}</p><ul class="jl">${X.need.map(k=>`<li>${esc(w(k))}</li>`).join('')}</ul>`,btn('retry',esc(w('fewAgain')),'solid'));
  X.safe=PLAN.demo?null:await soft(safety(),null);S=store.get(key())||blank();
  try{await plan();const n=S.begun;if(n)await pull(RUN.flatMap(typesOf));await replay();if(!S.begun)S.i=-1;else if(S.pause==null)await show()}catch(e){return block(w('loadFail'),'',btn('retry',esc(w('again')),'solid'))}
  ui.jump=true;paint();tick();
  setInterval(()=>{if(!document.hidden)tick()},4000);setInterval(()=>{if(desk.el){desk.listen(tick);hear();const f=desk.win();if(f)host.style.colorScheme=f.document.documentElement.getAttribute('data-theme')=='dark'?'dark':'light'}if(ui.guide&&S&&T()&&!ui.stuck)paint()},700);
  document.addEventListener('visibilitychange',()=>{if(!document.hidden)tick()});addEventListener('focus',()=>tick());addEventListener('resize',()=>paint())}
