// ---------- pages: each returns { title, acts, html }, and a page inside a page { back, here } ----------
const PAGES={today:vToday,clients:vClients,client:vClient,belts:vBelts,progress:vProgress,team:vTeam,stations:vStations,tickets:vTickets,preferences:vPrefs};
const GH='https://github.com/MauliMogal/dojo';
const cHref=c=>'#client-'+slug(c.id);

const learnUrl=()=>/^https:\/\//.test(PROF.learn||'')?PROF.learn:'';
// Where the black button goes: your Learn project, or a new chat with the line already in the box
const chatUrl=l=>learnUrl()||'https://claude.ai/new?q='+encodeURIComponent([l,'',PROF.name&&'My name: '+PROF.name,APPURL&&'My Dojo app: '+APPURL,BASE!='dojo'&&'My save path: '+BASE,'Course repo: '+GH].filter(x=>x||x==='').join('\n'));
const checkLine=(c,m)=>'Check my site'+((kc(c.id).checks||{})[m]?' again':'')+': '+c.id+' '+c.name+', '+m+'.';
const lineBtn=(c,t,cls='solid',m='')=>`<a class="btn ${cls}" href="${esc(chatUrl(m?checkLine(c,m):chatLine(c)))}" target="_blank" rel="noopener" data-do="line" data-id="${esc(c.id)}" ${m?`data-m="${m}"`:''} ${lineUsed()>2?`data-tip="${esc(lineTip(m?checkLine(c,m):chatLine(c)))}"`:''}>${t}</a>`;
const senseiBtn=(c,cls='')=>lineBtn(c,isGrading(c)?'Start the grading':cstat(c)=='new'?'Start with Sensei':'Continue with Sensei','solid '+cls);
// the sentence under the button teaches it. After three times it moves into the button's tip.
const lineUsed=()=>(PROF.su||{}).line||0;
const lineTip=l=>learnUrl()?`Copies “${l}” and opens your Learn project.`:`Opens a new chat with “${l}” in it.`;
const said=l=>'“'+esc(l).replace(/(IMP|GR)-\w+/,'<span class="nb">$&</span>')+'”';
const senseiHint=c=>lineUsed()>2?'':`<p class="s mut hint">${learnUrl()?`Copies ${said(chatLine(c))} and opens your Learn project. Paste it in a new chat.`:`Opens a new Claude chat with ${said(chatLine(c))} Press Enter there. <button class="link" data-do="setup">Set up a Learn project</button> and Sensei remembers each client between chats.`}</p>`;
DO.line=async d=>{const c=CC(d.id),l=d.m?checkLine(c,d.m):chatLine(c);
  const ok=await copyText(l);
  if(!isGrading(c)&&cstat(c)!='done'){const r=K.cases[c.id];if(!r||r.status!='active'||K.current!=c.id){kcw(c.id).status='active';K.current=c.id;saveCourse()}}
  leaveFor(c.id);if(lineUsed()<3){PROF.su={...(PROF.su||{}),line:lineUsed()+1};saveProfile()}
  if(!learnUrl())toast('A new chat opens. The line is copied too.');
  else if(ok)toast('Copied. Paste it in your Learn project.');
  else dialog(dlgHead('Copy this line')+`<div class="db"><p class="mut">Your browser did not let the app copy it. Copy it by hand, then paste it in a new chat in your Learn project.</p><input class="in" id="lineTxt" readonly value="${esc(l)}" aria-label="The line for Sensei"></div>`,'#lineTxt')};

// The black button also starts a quiet clock. Back on Today, one tap logs the time.
const hoursFor=id=>hrs(K.hours.filter(x=>x.c==id));
function leaveFor(id){const o=store.get('dojo-out');if(o&&o.id==id&&Date.now()-o.at<18e6)return;store.set('dojo-out',{id,at:Date.now(),h:hoursFor(id)})}
function away(){const o=store.get('dojo-out');if(!o||!CC(o.id))return null;const min=(Date.now()-o.at)/6e4;
  if(min>840||hoursFor(o.id)>o.h){store.del('dojo-out');return null} // too long ago, or already logged (in the chat, or by hand)
  return min<15?null:{c:CC(o.id),min,h:min>300?0:Math.max(1,Math.round(min/15))/4}}
const span=m=>{const h=Math.floor(m/60),r=Math.round(m%60);return (h?h+' h ':'')+(r||!h?r+' min':'')};
function awayRow(){const a=away();if(!a)return'';
  return `<div class="mail away" data-k="away">${icon('clock')}<span class="t wrap">You left for ${esc(isGrading(a.c)?'the '+clientName(a.c):a.c.name.split(' ')[0])} ${span(a.min).trim()} ago.</span>${a.h?`<button class="btn sm" data-do="back" data-id="${esc(a.c.id)}" data-h="${a.h}">Log ${a.h} h</button>`:`<button class="btn sm" data-do="hourform" data-id="${esc(a.c.id)}">Log hours</button>`}<button class="btn sm ghost icon" data-do="noback" aria-label="Don’t log this time" data-tip="Don’t log this time">${icon('x')}</button></div>`}
DO.back=d=>{store.del('dojo-out');logHours(+d.h,today(),d.id)};
DO.noback=()=>{const o=store.get('dojo-out');store.del('dojo-out');paint();toast('Not logged.','Undo',()=>{store.set('dojo-out',o);paint()})};

// A wooden name plate: carved from the bottom up as milestones get done. how: 'big' on a client, 'show' in a dialog, else a link on the wall
function plate(c,how,late=0){const big=how=='big';const s=cstat(c),n=(c.ms||[]).length,d=msDone(c),sc=caseScore(c.id),x=isGrading(c)?beltInfo(c.belt).rec.score:null;
  const foot=sc??(s=='done'?x??'':s=='active'||s=='paused'?d+'/'+n:'');
  const first=isGrading(c)?'Grading':c.name.split(' ')[0],rest=(isGrading(c)?' for the '+c.belt+' Belt':c.name.slice(first.length)+(c.about?', '+c.about:''))+`. ${s=='lock'?'Opens when the core clients are done':s=='done'?(sc??x)!=null?'Scored '+(sc??x):'Done':s=='new'?(isGrading(c)?'Open now':'Not started'):CS[s][0]+', '+d+' of '+n+' milestones'}.`;
  const inner=`<span class="nm">${esc(first)}</span><span class="vh">${esc(rest)}</span>${s=='lock'?icon('lock'):foot!==''?`<span class="pt" aria-hidden="true">${esc(foot)}</span>`:''}`;
  const cls=`plate ${s} ${c.type.toLowerCase()} ${big?'big':how||FRESH&&FRESH.includes(c.id)?'fresh':''}`,st=`--p:${n?Math.round(d/n*100):0}%${late?`;animation-delay:${late}s`:''}`;
  return how?`<span class="${cls}" style="${st}" aria-hidden="true">${inner}</span>`:`<a class="${cls}" style="${st}" href="${cHref(c)}" data-k="pl-${c.id}" data-tip="${esc(first+rest)}">${inner}</a>`}

// ---------- Today ----------
function vToday(){
  if(isNew())return vWelcome();
  const c=heroCase(),s=cstat(c),n=nextMs(c),ms=c.ms||[],r=kc(c.id),b=beltNow(),mail=(r.inbox||[]).filter(x=>!x.done),last=mail[mail.length-1];
  const ka=kataToday(),ra=randoriToday(),kd=doneToday('kata'),rd=doneToday('randori'),d=due(),[nn,why]=pickNode(),tk=ticketOfDay();
  const next=isGrading(c)?['One unseen client, alone',`No hints. Plan about ${plural(c.hours,'hour')}. You pass with 75 or more.`]:s=='done'?['Do it once more','This client had a critical failure. The belt needs a clean score.']:s=='new'?['Read the client pack, then start the kickoff call',`About ${plural(c.hours,'hour')} in all. You learn ${low1(c.teaches)}.`]:n?[n.t,'Done when: '+low1(stop(n.done))]:['Retrospective and score','Every milestone is done. Ask Sensei to score the client.'];
  const left=daysBetween(today(),b.p.to),bh=beltHours(b),todo=Math.max(0,b.p.hours-bh),pace=left>1&&todo>0&&todo/(left+1)<=8?Math.round(todo/(left+1)*10)/10:0,end=daysBetween(today(),plan().end);
  const fix=Object.entries(r.checks||{}).filter(x=>x[1].fix).map(([m,x])=>({m,...x})).sort((x,y)=>(x.d||'')<(y.d||'')?1:-1)[0];
  const ses=Object.values(LIVE).filter(answered).sort((x,y)=>y.updated-x.updated);
  const prac=(id,on,t,sub,meta,act)=>`<li class="row prac" data-k="pr-${id}"><span class="tick ${on?'on':''}">${icon('check')}</span><span class="t"><b>${tx(t)}</b><small>${tx(sub)}</small></span><span class="s mut tn hm">${esc(meta)}</span>${act}</li>`;
  return{title:'Today',sub:dayLong(today()),acts:`<button class="btn" data-do="hours" aria-haspopup="menu">Log hours</button>`,html:`
  ${LOCAL?`<p class="note" style="margin-bottom:16px">${icon('info')}<span>This copy of Dojo keeps your progress in this browser only, and Sensei can’t answer here. Open Dojo in Claude to practise.</span></p>`:''}${VIEWONLY?`<p class="note amber" style="margin-bottom:16px">${icon('info')}<span>You can look around, but the app can’t save your work yet. Ask the person who shared it for Contributor access, then reload.</span></p>`:''}
  ${setupLeft()?`<p class="note hd2" style="margin-bottom:16px"><span style="flex:1"><b>Finish setting up.</b> ${setupDone()} of 3 steps done.</span><button class="btn sm" data-do="setup">Continue</button></p>`:''}
  <div class="two"><div class="stack">
    <section class="now" aria-labelledby="nowH">${plate(c,'big')}
      <div class="nowb"><p class="mut">${esc(c.belt)} Belt${isGrading(c)?'':c.type=='Stretch'?', stretch client':', core client'}</p>
        <h2 id="nowH"><a href="${cHref(c)}">${esc(clientName(c))}</a></h2>${isGrading(c)?'':`<p class="mut">${esc(c.about)}</p>`}
        ${ms.length&&s!='new'?`<div class="mbits"><span class="bits" aria-hidden="true">${ms.map(m=>`<i class="${(r.ms||{})[m.id]?'on':''}"></i>`).join('')}</span><span class="s mut tn">${msDone(c)} of ${ms.length} milestones</span></div>`:''}
        <div class="nx"><h3>${s=='active'||s=='paused'?'<span class="mut">Next:</span> ':''}${tx(next[0])}</h3><p class="mut">${tx(next[1])}</p></div>
        ${fix?`<a class="mail" href="${cHref(c)}"><span class="av amber">${icon('triangle-alert')}</span><span class="t"><b>${esc(fix.fix)} to fix after ${esc(fix.m)}.</b> ${tx(fix.note||'')}</span></a>`:''}
        ${last?`<a class="mail" href="${cHref(c)}-messages"><span class="av">${esc((last.from||'C')[0])}</span><span class="t"><b>${esc(last.from||'Your client')}</b> ${tx(last.t)}</span>${mail.length>1?`<span class="badge amber">${mail.length} open</span>`:''}</a>`:''}
        <div class="acts">${senseiBtn(c,'lg')}${s=='new'?`<a class="btn lg" href="${cHref(c)}-pack">Read the client pack</a>`:`<a class="btn lg" href="${cHref(c)}">Open client</a>`}</div>${senseiHint(c)}</div></section>
    ${awayRow()}
    ${ses.length?`<section><h2 class="sech">Pick up where you stopped</h2><ul class="rows">${ses.map(x=>{const a=(x.msgs||[]).filter(m=>!m.hidden&&m.role=='user').length;return `<li class="row ses" data-k="ls-${esc(x.sid)}"><span class="t"><b>${esc(x.title||'Session')}</b><small>${plural(a,'answer')}, ${esc(ago(x.updated||Date.now()))}</small></span><button class="btn ghost sm" data-do="endlive" data-id="${esc(x.sid)}">End</button><button class="btn sm" data-do="resume" data-id="${esc(x.sid)}">Resume</button></li>`}).join('')}</ul></section>`:''}
    <section><h2 class="sech">Today’s practice</h2><ul class="rows">
      ${prac('kata',kd,'Kata: '+low1(ka.t),ka.s,kd?kd.s+' of 10':'10 min',`<button class="btn sm" data-do="kata" data-id="${esc(ka.id)}">${kd?'Again':'Start'}</button>`)}
      ${prac('randori',rd,'Randori: '+low1(ra.kind),ra.who,rd?rd.s+' of 10':'15 min',`<button class="btn sm" data-do="randori" data-id="${esc(ra.id)}">${rd?'Again':'Start'}</button>`)}
      ${d.length?prac('rev',false,plural(d.length,'review')+' due',d.slice(0,3).map(x=>x.title).join(', ')+(d.length>3?' and '+(d.length-3)+' more':''),Math.min(d.length,6)*2+' min',`<button class="btn sm" data-do="review">Start</button>`):''}</ul></section>
  </div>
  <aside class="rail" aria-label="Your belt and the Library">
    <section><a class="rbelt" href="#belts">${beltMark(b.b.id,36)}<span><b>${esc(b.b.id)} Belt</b><small>${esc(b.b.title)}</small></span></a>
      <dl class="nums"><div><dt>Core clients live</dt><dd>${b.done} of ${b.core.length}</dd></div><div><dt>Hours in this belt</dt><dd>${bh} of ${b.p.hours}</dd></div><div><dt>${left>=0?'Planned until':'Was planned until'}</dt><dd>${day(b.p.to)}</dd></div><div><dt>Until ${endDay()}</dt><dd>${end>0?plural(end,'day'):end?'It has passed':'Today'}</dd></div></dl>
      ${pace?`<p class="s mut">${left?plural(left+1,'day')+' left. ':''}About ${pace} h a day gets you there.</p>`:''}</section>
    <section><h2 class="sech">Library</h2><p class="s mut" style="margin-bottom:8px">Short lessons and tickets, for a gap you feel in your client work.</p>
      ${nn?`<button class="lib" data-do="node" data-id="${esc(nn.id)}"><small>${esc(why)}</small><b>${esc(nn.title)}</b></button>`:`<a class="lib" href="#stations"><small>Every station is on target</small><b>Take the L${Math.min(S.game,4)} exam</b></a>`}
      ${tk?`<button class="lib" data-do="ticket" data-id="${esc(tk.id)}"><small>Today’s ticket</small><b>“${tx(tk.say)}”</b></button>`:''}
      <button class="lib" data-do="free"><small>Ask Sensei</small><b>Learn any ERPNext or Frappe topic</b></button></section>
  </aside></div>`}}
const SKEL='<div class="two" aria-hidden="true"><div class="stack"><span class="sk" style="width:28%"></span><span class="sk" style="width:62%;height:26px;margin-top:-20px"></span><span class="sk" style="width:80%;height:120px"></span><span class="sk" style="width:46%"></span></div></div><p class="vh" role="status">Loading your progress</p>';
const SLOW='<div class="empty"><b>Your save file takes long to answer.</b>Nothing is lost, and the app keeps trying. You can also go on now: what you do is added to your save file later.<div class="acts" style="margin-top:8px"><button class="btn" data-do="reload">Reload</button><button class="btn ghost" data-do="goon">Go on now</button></div></div>';
DO.goon=()=>{BOOT='ready';paint()};
DO.kata=d=>openSession('kata',d.id);
DO.randori=d=>openSession('randori',d.id);
DO.review=()=>openSession('review');
DO.free=()=>openSession('free');
DO.resume=d=>resumeSession(d.id);
DO.endlive=d=>{const rec=endLive(d.id);if(rec)toast('Session ended. What you earned is saved.','Undo',()=>{LIVE[rec.sid]=rec;keepLive();paint();if(db&&loaded)db.doc(BASE+'/live/items/'+rec.sid).set(copy(rec)).catch(()=>{})})};

// ---------- hours ----------
function logHours(h,d,c){const e={d,h,...(c?{c}:{})};K.hours.push(e);saveCourse();toast(num(h)+' h logged'+(c?' for '+clientName(CC(c)):'')+'.','Undo',()=>{const i=K.hours.findIndex(x=>eq(x,e));if(i>=0){K.hours.splice(i,1);saveCourse()}})}
// one tap for a normal session, a form for the rest
DO.hours=(d,b)=>{const c=d.id||heroCase().id;openMenu(b,[{label:clientName(CC(c))},...[[.5,'30 minutes'],[1,'1 hour'],[2,'2 hours'],[3,'3 hours']].map(([h,l])=>({t:l,do:()=>logHours(h,today(),c)})),'-',{t:'Another amount or day',do:()=>DO.hourform({id:c})}])};
DO.hourform=d=>{const c=d.id||heroCase().id,last=K.hours.slice(-5).reverse();
  dialog(dlgHead('Log hours')+`<form class="db" id="hF"><div class="g2"><div class="fld"><label for="hH">Hours</label><input class="in" id="hH" type="number" inputmode="decimal" min="0.25" max="16" step="0.25" value="1" required></div><div class="fld"><label for="hD">Day</label><input class="in" id="hD" type="date" value="${today()}" max="${today()}" required></div></div>
    <div class="fld"><label for="hC">For</label><select class="in" id="hC"><option value="">Kata, randori and the Library</option>${CR.cases.map(x=>`<option value="${x.id}" ${x.id==c?'selected':''}>${esc(x.id)} ${esc(clientName(x))}</option>`).join('')}</select></div>
    ${last.length?`<div><h3>Last entries</h3><ul class="mini">${last.map(x=>`<li><span>${day(x.d)}</span><span class="mut">${x.c&&CC(x.c)?esc(clientName(CC(x.c))):'Practice'}</span><span class="tn">${num(x.h)} h</span></li>`).join('')}</ul></div>`:''}
    <div class="acts end"><button class="btn solid" type="submit">Log hours</button></div></form>`,'#hH');
  $('#hF').onsubmit=e=>{e.preventDefault();const h=Math.round((+$('#hH').value||0)*100)/100;if(h<=0||h>16){$('#hH').setCustomValidity('Enter between 0.25 and 16 hours.');$('#hH').reportValidity();$('#hH').oninput=()=>$('#hH').setCustomValidity('');return}closeDlg();store.del('dojo-out');logHours(h,$('#hD').value||today(),$('#hC').value)}};

// ---------- Clients ----------
const F={clients:'all',cq:'',stations:'level',sq:'',tickets:'',tq:'',track:''};const OPEN={};
document.addEventListener('click',e=>{const s=e.target.closest('summary'),d=s&&s.parentNode;if(d&&d.dataset.g)OPEN[d.dataset.g]=!d.open}); // only what you open or close yourself
DO.find=(d,el)=>{F[{cFind:'cq',sFind:'sq',tFind:'tq'}[el.id]]=el.value;paint()};
DO.fc=d=>{F.clients=d.v;F.cq='';paint()};
function vClients(){
  const q=F.cq.trim(),f=q?'all':F.clients,is={all:()=>true,open:c=>['active','paused'].includes(cstat(c)),todo:c=>['new','lock'].includes(cstat(c)),done:c=>cstat(c)=='done'};
  const nowB=beltNow().b.id;const cnt=k=>CR.cases.filter(is[k]).length;let shown=0;
  const groups=CR.belts.map(b=>{const x=beltInfo(b.id);const l=x.all.filter(c=>is[f](c)&&(!q||words(q,c.id,clientName(c),c.about,c.teaches,c.data,c.type)));if(!l.length)return'';shown+=l.length;
    const open=q||f!='all'?true:'c-'+b.id in OPEN?OPEN['c-'+b.id]:b.id==nowB||x.all.some(is.open);
    return `<details class="group" data-g="c-${b.id}" data-k="c-${b.id}" ${open?'open':''}><summary>${icon('chevron-right','chev')}${beltMark(b.id)}<b>${esc(b.id)} Belt</b><span class="mut tt hm">${esc(b.title)}</span><span class="r"><span class="hm">${day(x.p.from)} to ${day(x.p.to)}</span><span class="tn">${x.earned?'Earned':x.done+' of '+x.core.length+' core'}</span></span></summary>
      <div class="rows">${l.map(c=>`<a class="row crow" href="${cHref(c)}" data-k="cr-${c.id}"><span class="id">${esc(c.id)}</span><span class="t"><b>${esc(clientName(c))}${c.about?`<span class="mut">, ${esc(c.about)}</span>`:''}</b><small>${tx(c.teaches)}</small></span><span class="s mut hm">${c.type=='Core'?'Core':c.type}</span><span class="s mut tn hm">${c.hours} h</span>${cstat(c)=='new'&&!isGrading(c)?'<span></span>':statHtml(c)}<span class="tn sc">${caseScore(c.id)??(isGrading(c)?x.rec.score??'':is.open(c)?`<span class="mut">${msDone(c)}/${(c.ms||[]).length}</span>`:'')}</span></a>`).join('')}</div></details>`}).join('');
  return{title:'Clients',sub:live().length+' of '+clients().length+' live',html:`<div class="bartool">${find('cFind',F.cq,'Search clients')}${seg('fc',[['all','All'],['open','In progress',cnt('open')],['todo','To do',cnt('todo')],['done','Done',cnt('done')]],f,'Show clients')}</div>
    ${groups||`<div class="empty"><b>${q?'No client matches “'+esc(q)+'”.':f=='open'?'No client is in progress.':'No client here yet.'}</b>${q?'Try a city, a trade or a topic, such as “payroll”.':f=='open'?'Start one from Today.':'Finish your first client and it shows here.'}</div>`}
    ${shown&&!q&&f=='all'?'<p class="s mut foot">Core clients count for the belt. Stretch clients are extra practice. Skip them first when time is short, and never skip the grading.</p>':''}`}}

// ---------- one client ----------
const PACKS={};
function loadPack(id){if(PACKS[id])return;PACKS[id]='...';fetch('data/packs/'+id+'.md').then(r=>{if(!r.ok)throw new Error(id);return r.text()}).then(x=>{PACKS[id]=x;paint()}).catch(()=>{PACKS[id]='!';paint()})}
DO.repack=d=>{delete PACKS[d.id];paint()};
DO.sect=d=>{const h=$('#'+d.to);if(h)h.scrollIntoView({behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth',block:'start'})};
const fileUrl=y=>/\.(xlsx|xls|docx|pdf|zip|xml|gz)$/i.test(y.n)?y.u.replace('/blob/','/raw/'):y.u; // Excel and zip files download, text files open
function vClient(id,tab){const c=CC(id);if(!c)return vClients();
  const r=kc(c.id),s=cstat(c),ms=c.ms||[],sc=r.score||null,x=isGrading(c)?beltInfo(c.belt):null,mail=openMail(c.id),h=hrs(K.hours.filter(y=>y.c==c.id));
  const back=['clients','Clients'],title=clientName(c),base='client-'+slug(c.id);
  const line=s=='lock'?'':`<p class="sline">${statHtml(c)}${K.current==c.id&&s=='active'?'<span class="s mut">Your client on Today</span>':''}${r.score&&r.score.critical?'<span class="badge red">Critical failure</span>':''}</p>`;
  const head=(sub,rest)=>`<section class="now chead">${plate(c,'big')}<div class="nowb"><p class="mut">${esc(c.belt)} Belt${isGrading(c)?'':c.type=='Stretch'?', stretch client':', core client'}</p><h1>${esc(title)}</h1>${line}<p class="mut">${sub}</p>${rest}</div></section>`;
  if(s=='lock')return{title,back,here:c.id,html:`<div class="two"><div class="stack">${head(`One unseen client, alone, in about ${plural(c.hours,'hour')}. The client stays a surprise until then.`,'')}
    <section><h2 class="sech">What opens it</h2>${needs(x)}</section></div></div>`};
  const tabs=[['',isGrading(c)?'Result':'Milestones',ms.length?msDone(c)+' of '+ms.length:''],...(isGrading(c)?[]:[['messages','Messages',mail||'']]),['pack','Client pack',''],['notes','Notes','']];
  const menu=`<button class="btn ghost icon" data-do="cmenu" data-id="${c.id}" aria-haspopup="menu" aria-label="More for this client">${icon('ellipsis')}</button>`;
  const body=tab=='pack'?cPack(c):tab=='notes'?cNotes(c):tab=='messages'&&!isGrading(c)?cMail(c,r):isGrading(c)?`<p class="${x.rec.grading?'':'mut'}">${x.rec.grading?(x.earned?'Passed':'Not passed yet')+(x.rec.score!=null?' with '+esc(x.rec.score)+' of 100':'')+(x.rec.d?' on '+day(x.rec.d):'')+'.':'Read the client pack first. Sensei scores the grading at the end. You pass with 75 or more.'}</p>`:cSteps(c,r,s);
  const heads=tab=='pack'&&PACKS[c.id]?[...PACKS[c.id].matchAll(/^## (.+)$/gm)].map(m=>m[1]):[];
  return{title,back,here:c.id,acts:menu,html:`<div class="two"><div class="stack">
    ${head(isGrading(c)?'One unseen client, alone. No hints.':(c.about?esc(c.about)+'. ':'')+'You learn '+tx(low1(c.teaches))+'.',
      s!='done'?`<div class="acts">${senseiBtn(c,'lg')}</div>${senseiHint(c)}`:'')}
    <section><nav class="tabs" aria-label="${esc(title)}">${tabs.map(([t,l,n])=>`<a href="#${base}${t?'-'+t:''}" ${(tab||'')==t?'aria-current="page"':''}>${l}${n!==''?`<span class="${t=='messages'?'badge amber':'s mut tn hm'}">${n}</span>`:''}</a>`).join('')}</nav>${body}</section>
  </div>
  <aside class="rail ${tab=='pack'?'stick':''}" aria-label="About this client">
    ${tab=='pack'?`<section class="wide"><h2 class="sech">Your notes</h2>${noteBox(c)}</section>`:''}
    ${heads.length?`<section class="wide toc"><h2 class="sech">In this pack</h2><ul>${heads.map((t,i)=>`<li><button data-do="sect" data-to="ps${i}" ${i==SECT?'aria-current="true"':''}>${tx(t)}</button></li>`).join('')}</ul></section>`:''}
    ${sc&&tab!='pack'?`<section><h2 class="sech">Score</h2><p class="big">${esc(sc.total)}<span class="mut"> of 100</span></p>${(sc.areas||[]).length==6?`<ul class="areas">${AREAS.map(([a,m],i)=>`<li><span>${a}</span><span class="mut tn">${esc(sc.areas[i])} of ${m}</span><span class="bar"><i style="width:${Math.min(100,sc.areas[i]/m*100)}%"></i></span></li>`).join('')}</ul>`:''}${r.retro?`<p class="s" style="white-space:pre-wrap">${tx(r.retro)}</p>`:''}${r.ttfv?`<p class="s mut">First value after ${esc(r.ttfv)} hours.</p>`:''}</section>`:''}
    ${(c.files||[]).length?`<section><h2 class="sech">Files from the client</h2><ul class="files">${c.files.map(y=>`<li><a href="${esc(fileUrl(y))}" target="_blank" rel="noopener" data-tip="${fileUrl(y)==y.u?'Open on GitHub':'Download'}">${icon(/\.(xlsx?|csv)$/i.test(y.n)?'file-spreadsheet':/^mail/i.test(y.n)?'mail':/\.(png|jpe?g)$/i.test(y.n)?'image':'file-text')}<span>${esc(y.n)}</span></a></li>`).join('')}</ul>${c.zip?`<a class="btn wide" href="${esc(c.zip)}" target="_blank" rel="noopener">${icon('download')}Download all ${c.files.length} files</a>`:''}</section>`:''}
    ${tab=='pack'?'':`<section><h2 class="sech">Details</h2><dl class="nums"><div><dt>Belt</dt><dd>${esc(c.belt)}</dd></div><div><dt>Type</dt><dd>${esc(c.type)}</dd></div><div><dt>Planned</dt><dd>${c.hours} h</dd></div><div><dt>Logged</dt><dd>${h} h</dd></div>${r.started?`<div><dt>Started</dt><dd>${day(r.started)}</dd></div>`:''}${r.facts?`<div><dt>Facts found</dt><dd>${esc(r.facts)}</dd></div>`:''}</dl>
      <button class="btn sm" data-do="hours" data-id="${c.id}" aria-haspopup="menu">Log hours</button></section>
    ${!isGrading(c)&&!(c.checks||[]).length?'':`<section><h2 class="sech">Practice site</h2><div class="fld"><label class="vh" for="site-${c.id}">Practice site address</label><input class="in" id="site-${c.id}" data-on="site" data-c="${c.id}" type="text" inputmode="url" autocapitalize="off" autocomplete="off" spellcheck="false" placeholder="yoursite.frappe.cloud" value="${esc(r.site||'')}"><small>One fresh site for each client. Never write a password here.</small></div>${r.site?`<a class="btn sm" href="https://${esc(r.site)}" target="_blank" rel="noopener">${icon('external-link')}Open site</a>`:s!='done'?`<a class="btn sm" href="https://frappecloud.com" target="_blank" rel="noopener">${icon('external-link')}Create one on Frappe Cloud</a>`:''}</section>`}`}
  </aside></div>`}}
// Notes: beside the client pack on a wide screen, on their own tab everywhere
const noteBox=c=>`<textarea class="in jot" id="jot-${c.id}" data-in="jot" data-c="${c.id}" aria-label="Your notes on ${esc(clientName(c))}" placeholder="What will you ask on the first call? Which numbers don’t you trust?">${esc(noteOf(c.id))}</textarea>`;
const cNotes=c=>`<div class="jots">${noteBox(c)}<div class="acts"><button class="btn sm" data-do="baskets" data-c="${c.id}">Add the three baskets</button><button class="btn sm" data-do="jotcopy" data-c="${c.id}">Copy for Sensei</button><span class="s mut">Colleagues never see your notes.</span></div></div>`;
DO.jot=(d,el)=>setNote(d.c,el.value);
const BASKETS='As is\n- \n\nMinor tweak\n- \n\nNeeds code, goes to a partner\n- ';
DO.baskets=d=>{const el=$('.jot'),was=el.value.trimEnd(),at=was?was.length+2:0;el.value=(was?was+'\n\n':'')+BASKETS;setNote(d.c,el.value);el.focus();el.setSelectionRange(at+8,at+8)};
DO.jotcopy=async d=>{const c=CC(d.c),t=noteOf(c.id).trim();if(!t){toast('Write something first.');$('.jot').focus();return}toast(await copyText('My notes on '+c.id+' '+clientName(c)+':\n\n'+t)?'Copied. Paste it in your chat with Sensei.':'Your browser did not let the app copy it. Select the text and copy it by hand.')};
function cSteps(c,r,s){const n=nextMs(c),chk=m=>(r.checks||{})[m]||!(c.checks||[]).includes(m)?'':(r.ms||{})[m]?s=='done'?'':lineBtn(c,'Check my site','sm',m):`<span class="s mut chk" data-tip="Sensei checks your site after this milestone, read only.">${icon('eye')}Site check</span>`;
  return `${s=='new'?'<p class="s mut" style="margin-bottom:16px">Sensei ticks a milestone when your work proves it. You can tick one yourself too.</p>':''}<ol class="ms">${(c.ms||[]).map(m=>{const d=(r.ms||{})[m.id],now=n&&n.id==m.id&&s!='new',y=(r.checks||{})[m.id];
    return `<li class="${d?'on':now?'now':''}" data-k="ms-${m.id}"><button class="tick ${d?'on':now?'now':''}" role="checkbox" aria-checked="${!!d}" aria-label="${esc(m.id+' '+m.t)}" data-do="ms" data-c="${c.id}" data-id="${m.id}">${icon('check')}</button><div class="t"><b><span class="mut tn">${m.id}</span> ${esc(m.t)}</b><p class="s mut">${d?'Done '+day(d):(now?'Next. Done when: ':'')+tx(now?low1(m.done):m.done)}</p>${y?y.fix?`<p class="s fix"><b>${esc(y.fix)} to fix.</b> ${tx(y.note||'')}</p>`:`<p class="s pass">${icon('check')}${y.pass?plural(+y.pass,'site check passes','site checks pass'):'The site check passes'}${y.note?'. '+tx(y.note):''}</p>`:''}${y&&y.fix&&s!='done'?lineBtn(c,'Check again','sm',m.id):''}</div>${chk(m.id)}</li>`}).join('')}</ol>`}
function cMail(c,r){const inb=r.inbox||[];
  return inb.length?`<ul class="inbox">${inb.map((y,i)=>[y,i]).sort(([a,i],[b,j])=>!!a.done-!!b.done||(b.d||'').localeCompare(a.d||'')||j-i).map(([y,i])=>`<li class="${y.done?'done':''}" data-k="in-${i}"><span class="av">${esc((y.from||'C')[0])}</span><div><p class="h"><b>${esc(y.from||'Client')}</b>${y.kind=='curveball'?'<span class="badge red">Curveball</span>':y.kind=='ticket'?'<span class="badge blue">Ticket</span>':''}<span class="s mut">${y.d?day(y.d):''}</span></p><p>${tx(y.t)}</p></div><button class="btn sm ${y.done?'ghost':''}" data-do="inb" data-c="${c.id}" data-i="${i}">${y.done?'Reopen':'Mark handled'}</button></li>`).join('')}</ul>`
    :`<div class="empty"><b>No messages yet.</b>When the story moves in your chat, the client’s messages, surprises and tickets land here.</div>`}
function cPack(c){const t=PACKS[c.id];if(!t){loadPack(c.id);return SKEL}if(t=='...')return SKEL;
  if(t=='!')return `<div class="empty"><b>The client pack did not load.</b><div class="acts"><button class="btn" data-do="repack" data-id="${c.id}">Try again</button><a class="btn ghost" href="${esc(c.pack)}" target="_blank" rel="noopener">Read it on GitHub</a></div></div>`;
  const first=cstat(c)=='new'||!isGrading(c)&&cstat(c)!='done'&&!(kc(c.id).ms||{}).M0;
  return `<article class="doc">${packHtml(t,c)}${first?`<div class="next"><p><b>That is all the client sent you.</b> ${isGrading(c)?'Keep an eye on the time. Sensei gives no hints.':'Write down what you want to ask. Then start the kickoff call.'}</p><div class="acts"><a class="btn" href="${cHref(c)}-notes">Write notes</a>${senseiBtn(c)}</div></div>`:''}<p class="s mut"><a class="link" href="${esc(c.pack)}" target="_blank" rel="noopener">See this pack on GitHub</a></p></article>`}
// The client pack is Markdown with headings, lists two deep, tables, bold and code. File names become links.
function packHtml(t,c){const files=new Map((c.files||[]).map(f=>[f.n,f])),il=s=>tx(s).replace(/\*\*([^*]+)\*\*/g,'<b>$1</b>').replace(/`([^`]+)`/g,(m,x)=>{const f=files.get(x.replace(/’/g,"'"));return f?`<a class="link" href="${esc(fileUrl(f))}" target="_blank" rel="noopener">${x}</a>`:'<code>'+x+'</code>'});
  const L=t.split('\n');let o='',i=0,h=0;
  while(i<L.length){const l=L[i];
    if(/^# /.test(l)){i++;continue}
    if(/^## /.test(l)){o+=`<h2 id="ps${h++}">${il(l.slice(3))}</h2>`;i++;continue}
    if(/^### /.test(l)){o+='<h3>'+il(l.slice(4))+'</h3>';i++;continue}
    if(/^\|/.test(l)){const r=[];while(i<L.length&&/^\|/.test(L[i]))r.push(L[i++].trim().replace(/^\||\|$/g,'').split('|').map(x=>x.trim()));const b=/^:?-+/.test((r[1]||[])[0]||'')?r.slice(2):r;o+=`<div class="tw"><table class="stackt"><thead><tr>${r[0].map(x=>'<th>'+il(x)+'</th>').join('')}</tr></thead><tbody>${b.map(x=>'<tr>'+x.map((y,k)=>`<td data-l="${tx(r[0][k]||'')}">${il(y)}</td>`).join('')+'</tr>').join('')}</tbody></table></div>`;continue}
    if(/^(- |\d+\. )/.test(l)){const ol=/^\d/.test(l);o+=ol?`<ol start="${l.match(/^\d+/)[0]}">`:'<ul>';while(i<L.length&&(ol?/^(\d+\. |\s+[-\d])/:/^(- |\s+[-\d])/).test(L[i])){let x=il(L[i++].replace(/^(- |\d+\. )/,''));const sub=[];while(i<L.length&&/^\s+(- |\d+\. )/.test(L[i]))sub.push('<li>'+il(L[i++].replace(/^\s+(- |\d+\. )/,''))+'</li>');o+='<li>'+x+(sub.length?'<ul>'+sub.join('')+'</ul>':'')+'</li>'}o+=ol?'</ol>':'</ul>';continue}
    if(l.trim()){const p=[];while(i<L.length&&L[i].trim()&&!/^(#|\||- |\d+\. )/.test(L[i]))p.push(il(L[i++]));if(h)o+='<p>'+p.join('<br>')+'</p>';else if(!/coach-notes/.test(p[0]))o+='<p class="intro">'+p.join('<br>')+'</p>';continue}
    i++}
  return o}
DO.ms=d=>{const r=kcw(d.c),was=(r.ms||{})[d.id],c=CC(d.c),m=c.ms.find(x=>x.id==d.id);r.ms=r.ms||{};const put=v=>{const q=kcw(d.c);q.ms=q.ms||{};if(v)q.ms[d.id]=v;else delete q.ms[d.id]};put(was?null:today());if(r.status!='done')r.status='active';markDay();saveCourse();save();
  toast(was?m.id+' is open again.':m.id+' done: '+low1(m.t)+'.','Undo',()=>{put(was||null);saveCourse()})};
DO.inb=d=>{const flip=()=>{const x=(kcw(d.c).inbox||[])[+d.i];if(x){x.done=!x.done;saveCourse()}return x};const x=flip();if(x)toast(x.done?'Handled.':'Open again.','Undo',flip)};
DO.site=(d,el)=>{const v=el.value.trim().replace(/^https?:\/\//,'').replace(/[\/?#].*$/,'').slice(0,120);el.value=v;if((kc(d.c).site||'')==v)return;if(v&&!/^[a-z0-9.-]+(:\d+)?$/i.test(v)){toast('That does not look like a site address. Write it like yoursite.frappe.cloud.');return}kcw(d.c).site=v;saveCourse();toast(v?'Site saved.':'Site removed.')};
DO.cmenu=(d,b)=>{const c=CC(d.id),s=cstat(c),r=kc(c.id),m=[];
  if(!isGrading(c)&&s!='done'){if(K.current!=c.id||s!='active')m.push({icon:'flag',t:s=='paused'?'Pick it up again':'Make it my client on Today',do(){const p=K.current,q=copy(K.cases[c.id]||null);kcw(c.id).status='active';K.current=c.id;saveCourse();toast(c.name+' is on Today now.','Undo',()=>{K.current=p;if(q)K.cases[c.id]=q;else delete K.cases[c.id];saveCourse()})}});
    if(s=='active')m.push({icon:'pause',t:'Pause this client',do(){kcw(c.id).status='paused';saveCourse();toast('Paused. Your milestones stay.','Undo',()=>{kcw(c.id).status='active';saveCourse()})}})}
  m.push({icon:'clock',t:'Log hours',do(){DO.hourform({id:c.id})}});if(s!='done')m.push({icon:'copy',t:'Copy the line for Sensei',do(){DO.line({id:c.id})}});if(c.pack)m.push({icon:'book-open',t:'Read the client pack',href:'#client-'+slug(c.id)+'-pack'});openMenu(b,m)};

// what a belt still needs, as a checklist
function needs(x){const it=(ok,t)=>`<li class="${ok?'ok':''}"><span class="tick ${ok?'on':''}">${icon('check')}</span>${t}</li>`,prev=x.i>0&&!beltInfo(CR.belts[x.i-1].id).earned?CR.belts[x.i-1].id:null;
  return `<ul class="needs">${prev?it(false,'Earn the '+prev+' Belt first'):''}${it(x.done==x.core.length,x.done+' of '+x.core.length+' core clients scored')}${it(x.avg!=null&&x.avg>=75,x.avg==null?'An average of 75 or more':'Average '+x.avg+(x.avg>=75?'':', needs 75'))}${x.crit.length?it(false,'Critical failure in '+x.crit.map(id=>esc(CC(id).name)).join(', ')+': do it again'):it(x.done==x.core.length,'No critical failure')}${it(x.earned,x.earned?'Grading passed'+(x.rec.score!=null?' with '+esc(x.rec.score):''):x.rec.grading=='failed'?'Pass the grading, on the next try':'Pass the grading')}</ul>`}
