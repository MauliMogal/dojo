// ---------- Belts: the wall ----------
// a plate that is new since your last visit swings into place, once
let FRESH=null;
function freshPlates(){if(FRESH)return;const done=CR.cases.filter(c=>cstat(c)=='done').map(c=>c.id),old=store.get('dojo-hung');FRESH=Array.isArray(old)?done.filter(x=>!old.includes(x)):[];store.set('dojo-hung',done)}
function vBelts(){if(BOOT=='ready')freshPlates();const nb=beltNow(),held=beltHeld(),n=live().length;
  const row=b=>{const x=beltInfo(b.id),cur=b.id==nb.b.id&&!x.earned;
    return `<section class="brow ${cur?'cur':''} ${x.earned?'won':''}" data-k="b-${b.id}" aria-label="${esc(b.id)} Belt" style="--belt:var(--belt-${b.id.toLowerCase()});--belt0:var(--belt-${b.id.toLowerCase()})">
      <div class="bh"><h2>${esc(b.id)} Belt</h2><span class="mut">${esc(b.title)}</span><span class="r s mut">${x.earned?`<span class="stat green">Earned${x.rec.score!=null?' with '+esc(x.rec.score):''}</span>`:day(x.p.from)+' to '+day(x.p.to)}</span></div>
      <div class="rail2" aria-hidden="true"></div>
      <div class="hang"><div class="plates${x.all.length>12?' many':''}">${x.all.map(c=>plate(c)).join('')}</div>${cur?`<div class="todo"><h3>${x.open&&x.rec.grading!='failed'?'The grading is open':'To earn it'}</h3>${needs(x)}${x.open?senseiBtn(tryTwo(x)||x.g):''}</div>`:''}</div></section>`};
  return{title:'Belts',sub:held?'You hold the '+held.id+' Belt':'',html:`<p class="lead">${n?`<b>${plural(n,'client')} live.</b> `:''}Every client you take live hangs here, under the belt it counts for. ${n?plural(clients().length-n,'place')+' left.':'The wall has '+clients().length+' places. Fill the first one.'}</p>
    <div class="wall">${CR.belts.map(row).join('')}</div>
    <p class="s mut foot">Tall plates are core clients: all of them count for the belt. Short plates are stretch clients: extra practice, and a better score there takes the place of your weakest core score. The last plate is the grading, one unseen client on your own.</p>`}}

// The one big moment. Shown once on this device, also when it happened in a chat while the app was closed.
function seeBelts(){if(!CR||BOOT!='ready'||SES||$('#dlg').open||$('#pal').open)return;
  const got=CR.belts.filter(b=>(K.belts[b.id]||{}).grading=='passed').map(b=>b.id),old=store.get('dojo-belts');if(eq(got,old))return;
  store.set('dojo-belts',got);const n=Array.isArray(old)?got.filter(x=>!old.includes(x)):[];if(n.length)beltDay(n[n.length-1])}
const beltWord=x=>plural(x.core.length+x.stDone,'practice client')+' live on Frappe Cloud'+(x.avg!=null?', average score '+x.avg+' of 100':'');
function beltDay(id){const x=beltInfo(id),nx=CR.belts[x.i+1];
  dialog(dlgHead('You earned the '+id+' Belt')+`<div class="db bday"><div class="mini-wall" style="--belt:var(--belt-${id.toLowerCase()})" aria-hidden="true"><div class="rail2"></div><div class="plates">${x.all.filter(c=>cstat(c)=='done').map((c,i)=>plate(c,'show',.25+i*.12)).join('')}</div></div>
    <p>${plural(x.core.length+x.stDone,'client')} live${x.avg!=null?', '+x.avg+' on average':''}${x.rec.score!=null?', and '+esc(x.rec.score)+(x.rec.by?' on the second try':' in the grading'):''}. ${nx?`Next is the ${nx.id} Belt: ${esc(nx.title)}.`:'That was the last belt. You can take a customer live on your own.'}</p></div>
    <div class="df"><button class="btn" data-do="tell" data-id="${id}">Copy a line to share</button><button class="btn solid" data-do="go" data-to="belts">See the wall</button></div>`)}
DO.tell=async d=>{const l='I earned the '+d.id+' Belt in Dojo: '+beltWord(beltInfo(d.id))+'.';if(await copyText(l))toast('Copied. Paste it where your team talks.');else dialog(dlgHead('Copy this line')+`<div class="db"><input class="in" id="tellTxt" readonly value="${esc(l)}" aria-label="The line to share"></div>`,'#tellTxt')};

// ---------- Progress ----------
function vProgress(){const am=areaMarks(),n=live().length,tot=hrs(K.hours),st=dayStreak(),sc=CR.cases.map(c=>caseScore(c.id)).filter(x=>x!=null),avg=sc.length?Math.round(sc.reduce((a,b)=>a+b,0)/sc.length):null;
  const rows=[...am.rows].sort((a,b)=>a.v-b.v),w=rows[0];
  const pr=l=>{const v=(K[l]||[]).slice(-10);return v.length?Math.round(v.reduce((a,x)=>a+x.s,0)/v.length*10)/10:null},ka=pr('kata'),ra=pr('randori');
  return{title:'Progress',acts:practiceDays().size?'<button class="btn" data-do="week">Copy my week</button>':'',html:`<dl class="kpis"><div><dt>Clients live</dt><dd>${n}<small> of ${clients().length}</small></dd></div><div><dt>Average score</dt><dd>${avg??'<small>No score yet</small>'}${avg!=null?'<small> of 100</small>':''}</dd></div><div><dt>Hours</dt><dd>${num(tot)}<small> of ${CR.core_hours}</small></dd></div><div><dt>Days in a row</dt><dd>${st}<small> ${st==1?'day':'days'}</small></dd></div></dl>
  <section><h2 class="sech">Your days until ${endDay()}</h2><p class="mut" style="margin:-4px 0 12px">${planLine(tot)}</p>${calendar()}</section>
  <div class="two even"><section><h2 class="sech">Where you lose marks</h2>${am.n?`<p class="mut" style="margin-bottom:12px">Weakest: <b>${esc(w.a.toLowerCase())}</b>, ${w.v}% of the marks. Train it with ${esc(TRAIN[w.i])}.</p><ul class="areas">${rows.map(x=>`<li><span>${x.a}</span><span class="mut tn">${x.v}%</span><span class="bar"><i style="width:${x.v}%"></i></span></li>`).join('')}</ul><p class="s mut" style="margin-top:12px">From ${plural(am.n,'scored client')}.</p>`:`<p class="mut">Sensei scores every client in six areas, from discovery to handover. After your first score you see here which one costs you the most.</p>`}</section>
  <section><h2 class="sech">Daily practice</h2>${K.kata.length||K.randori.length?`<dl class="nums"><div><dt>Katas done</dt><dd>${K.kata.length}</dd></div>${ka!=null?`<div><dt>Average of the last ${Math.min(10,K.kata.length)}</dt><dd>${ka} of 10</dd></div>`:''}<div><dt>Randoris done</dt><dd>${K.randori.length}</dd></div>${ra!=null?`<div><dt>Average of the last ${Math.min(10,K.randori.length)}</dt><dd>${ra} of 10</dd></div>`:''}</dl>`:`<p class="mut">No kata or randori yet. Both are on Today. Together they take 25 minutes.</p>`}</section></div>
  <div class="two even"><section><h2 class="sech">Mistakes to revisit</h2>${S.mistakes.length?`<ul class="plain">${S.mistakes.slice(-8).reverse().map(m=>`<li>${tx(m)}</li>`).join('')}</ul>`:`<p class="mut">What a site check or a lesson finds lands here, for a second look.</p>`}</section>
  <section><h2 class="sech">Session notes</h2>${(S.log||[]).length?`<ul class="plain">${(S.log||[]).slice(-6).reverse().map(l=>`<li><b>${day(l.d)}</b><div class="mut notes">${md(curl(String(l.t||'').replace(/`/g,'')))}</div></li>`).join('')}</ul>`:`<p class="mut">Press “Wrap up” at the end of a lesson or a ticket. Its three lines land here.</p>`}</section></div>`}}
// The last seven days in a few lines, for a manager or a team chat. Only what happened, nothing invented.
function weekText(){const a=addDays(-6),inw=d=>d>=a&&d<=today(),av=l=>Math.round(l.reduce((t,x)=>t+x.s,0)/l.length*10)/10,L=['My week in Dojo, '+day(a)+' to '+day(today())];
  const belts=CR.belts.filter(b=>{const r=K.belts[b.id]||{};return r.grading=='passed'&&inw(r.d||'')}).map(b=>b.id+' Belt'),lv=CR.cases.filter(c=>{const s=kc(c.id).score;return s&&inw(s.d||'')}).map(c=>clientName(c)+' ('+kc(c.id).score.total+' of 100)'),on=clients().filter(c=>cstat(c)=='active').map(c=>c.name+', '+msDone(c)+' of '+(c.ms||[]).length+' milestones');
  const h=hrs(K.hours.filter(x=>inw(x.d))),ka=K.kata.filter(x=>inw(x.d)),ra=K.randori.filter(x=>inw(x.d)),am=areaMarks();
  if(belts.length)L.push('Earned: '+belts.join(', '));if(lv.length)L.push('Live: '+lv.join(', '));if(on.length)L.push('Working on: '+on.join('; '));if(h)L.push('Hours: '+num(h));
  if(ka.length)L.push('Kata: '+ka.length+', average '+av(ka)+' of 10');if(ra.length)L.push('Randori: '+ra.length+', average '+av(ra)+' of 10');
  if(am.n)L.push('Weakest area: '+[...am.rows].sort((x,y)=>x.v-y.v)[0].a.toLowerCase());L.push('In all: '+plural(live().length,'client')+' live of '+clients().length+', '+num(hrs(K.hours))+' hours');return L.join('\n')}
DO.week=async()=>{const t=weekText();if(await copyText(t))toast('Your week is copied.');else dialog(dlgHead('Your week')+`<div class="db"><textarea class="in" id="wkTxt" rows="8" readonly>${esc(t)}</textarea></div>`,'#wkTxt')};
// the plan's hours up to yesterday
// what is left: core clients and gradings that are not done. A client in progress counts with its open milestones
const leftHours=()=>CR.cases.filter(c=>c.type!='Stretch'&&cstat(c)!='done').reduce((h,c)=>h+c.hours*(isGrading(c)||!(c.ms||[]).length?1:1-msDone(c)/c.ms.length),0);
function planLine(tot){const h=Math.round(planHours(plusDays(today(),-1))),left=daysBetween(today(),plan().end),todo=leftHours(),free=freeDays(plan().end),wk=left>6&&todo&&free?Math.round(todo/free*7):0;
  return `${left>0?plural(left,'day')+' to go. ':''}${h?`The plan has about ${num(h)} hours by now. You logged ${num(tot)}.`:'The plan starts now.'}${wk?` What is left takes about ${num(wk)} hours a week.${wk>35?' That is a lot. You can take a later finish in Settings.':''}`:''}`}
// one square a day, a column a week, the belts on top
function calendar(){const P=plan(),A=P.start,Z=P.end;const m=practiceDays(),s=new Date(A+'T00:00'),off=(s.getDay()+6)%7;let d=plusDays(A,-off);const t=today(),cells=[],weeks=[];
  while(d<=Z||weeks.length*7>cells.length){if(cells.length%7==0)weeks.push(d);
    if(d<A||d>Z)cells.push('<i class="no"></i>');
    else{const o=m.get(d),v=o?o.h>=4?4:o.h>=2?3:o.h>=1?2:1:0,parts=o?[o.h?num(Math.round(o.h*100)/100)+' h':'',o.k?'kata':'',o.r?'randori':'',!o.h&&!o.k&&!o.r?'practice':''].filter(Boolean):[];
      cells.push(`<i class="v${v} ${d==t?'t':''} ${d>t?'f':''}" data-tip="${day(d,{weekday:'short',day:'numeric',month:'short'})}${parts.length?': '+parts.join(', '):d<t?': no practice':''}"></i>`)}
    d=plusDays(d,1);if(weeks.length>60)break}
  const nw=weeks.length,col=x=>Math.floor(daysBetween(weeks[0],x)/7);
  const bands=P.phases.map(p=>`<span style="grid-column:${col(p.from)+1}/${col(p.to)+2};--belt:var(--belt-${p.belt.toLowerCase()})" data-tip="${p.belt} Belt, ${day(p.from)} to ${day(p.to)}"></span>`);
  const mon=x=>day(x,{month:'short'}),months=weeks.map((w,i)=>{const e=plusDays(w,6);if(!i)return `<small class="hm" style="grid-column:1">${mon(A)}</small>`;const first=e.slice(0,8)+'01';return e.slice(0,7)!=plusDays(w,-1).slice(0,7)&&first<=Z?`<small style="grid-column:${i+1}">${mon(e)}</small>`:''}).join('');
  const done=[...m.keys()].filter(x=>x>=A&&x<=Z).length;
  return `<div class="cal" style="--w:${nw}" role="img" aria-label="${plural(done,'day')} with practice since ${day(A)}"><div class="months">${months}</div><div class="bands">${P.phases.map((p,i)=>`<div class="band">${bands[i]}</div>`).join('')}</div><div class="wd" aria-hidden="true">${['Mon','','Wed','','Fri','','Sun'].map(x=>`<span>${x}</span>`).join('')}</div><div class="cells">${cells.join('')}</div></div>
  <p class="s mut key"><span>${plural(done,'day')} with practice so far</span><span class="ramp" aria-hidden="true">Less <i class="v1"></i><i class="v2"></i><i class="v3"></i><i class="v4"></i> More hours</span></p>`}

// ---------- Stations ----------
function vStations(){const P=levelProgress(),T=P.T,g=Math.min(S.game,5),e=Math.min(S.game,4),q=F.sq.trim(),f=q?'all':F.stations,all=P.met==P.total&&P.total>0;
  const has={level:n=>T[n.id]||(n.boss&&EXAMCAP[e].includes(n.id)),all:()=>true,due:n=>{const o=S.nodes[n.id];return o&&o.due&&o.due<=today()},boss:n=>n.boss};
  const next=pickNode()[0];let shown=0;
  const groups=ORDER.filter(tr=>TRACKN[tr]).map(tr=>{const l=NODES.filter(n=>n.track==tr&&has[f](n)&&(!q||words(q,n.id,n.title,n.mission,tname(tr),tierOf(n))));if(!l.length)return'';shown+=l.length;
    const tg=l.filter(n=>T[n.id]),met=tg.filter(n=>lvl(n.id)>=T[n.id]).length,open=q||f=='due'||f=='boss'?true:'s-'+tr in OPEN?OPEN['s-'+tr]:!!(next&&next.track==tr);
    return `<details class="group" data-g="s-${tr}" data-k="s-${tr}" ${open?'open':''}><summary>${icon('chevron-right','chev')}<b class="tt">${esc(tname(tr))}</b><span class="mut hm">${tr}</span><span class="r tn">${tg.length?(met==tg.length?`<span class="stat green">All ${tg.length} on target</span>`:met+' of '+tg.length+' on target'):l.length}</span></summary>
      <div class="rows">${l.map(n=>`<button class="row srow" data-do="node" data-id="${esc(n.id)}" data-k="n-${esc(n.id)}"><span class="id">${esc(n.id)}</span><span class="t"><b>${esc(n.boss?'Boss fight: '+bossName(n):n.title)}</b><small>${tx(n.mission)}</small></span><span class="s mut hm">${has.due(n)?'<span class="stat amber">Review due</span>':n===next?'<span class="stat blue">Next</span>':lvl(n.id)?LNAME[lvl(n.id)]:''}</span>${lvBits(n,T)}</button>`).join('')}</div></details>`}).join('');
  const dn=due().length;
  return{title:'Stations',acts:dn?`<button class="btn" data-do="review">Do ${plural(dn,'review')}</button>`:'',html:`${libTabs()}
    <section class="level"><div><h2>L${g} ${LVL[g].n}</h2><p class="mut">${LVL[g].s}.${S.game>4?' You passed every exam. Coach a colleague next.':''}</p></div>
      <div class="lvp"><span class="bar"><i style="width:${P.total?P.met/P.total*100:0}%"></i></span><p class="s mut">${S.game>4?'':all?'Every station is on target.':P.met+' of '+P.total+' stations on target. The exam opens when all are.'} ${num(S.xp)} XP, ${rank()}.</p></div>
      ${S.game<=4?`<button class="btn ${all?'solid':''}" data-do="exam" ${all?'':'disabled'}>Take the L${e} exam</button>`:''}</section>
    <div class="bartool">${find('sFind',F.sq,'Search stations')}${seg('fs',[['level','This level'],['all','All',NODES.length],['due','Reviews due',dn],['boss','Boss fights']],f,'Show stations')}</div>
    ${groups||`<div class="empty"><b>${q?'No station matches “'+esc(q)+'”.':f=='due'?'No review is due.':'Nothing here yet.'}</b>${q?'Ask Sensei for it. A new topic gets its own station.':f=='due'?'Reviews start the day after a station reaches level 2.':''}${q?`<button class="btn" data-do="free">Ask Sensei</button>`:''}</div>`}
    <section style="margin-top:28px"><h2 class="sech">Longer practice</h2><ul class="rows">
      <li class="row ses two2"><span class="t"><b>A call with Farah</b><small>The owner of Kranti Motors is nervous about cost and change. Keep her calm and move her forward.</small></span><button class="btn sm" data-do="farah">Start</button></li>
      <li class="row ses two2"><span class="t"><b>The Kranti Motors project</b><small>A whole implementation in four phases, with sign-offs. Best from L3 on.</small></span><button class="btn sm" data-do="implement">Start</button></li>
      <li class="row ses two2"><span class="t"><b>Ask Sensei anything</b><small>Name a topic. Sensei finds its station, or adds one.</small></span><button class="btn sm" data-do="free">Start</button></li></ul></section>`}}
const libTabs=()=>`<div class="seg libtabs" role="group" aria-label="Library">${[['stations','Stations'],['tickets','Tickets']].map(([p,t])=>`<button type="button" data-do="go" data-to="${p}" aria-pressed="${R.page==p}">${t}</button>`).join('')}</div>`;
DO.fs=d=>{F.stations=d.v;F.sq='';paint()};
DO.exam=()=>openSession('exam');
DO.farah=()=>openSession('farah');
DO.implement=()=>openSession('implement');
const TIERS={Core:'Core topic: almost every go-live needs it. Learn it until you can do it alone.',Important:'Important topic: many customers need it. Learn it well enough to do it with your notes open.',Aware:'Good to know: rare in projects. Know what it is, and who to call.',Later:'For later: a five-minute tour is enough.'};
DO.node=d=>{const n=BY[d.id];if(!n)return;closePal();const T=levelProgress().T,pre=prereqs(n),cs=CASES.filter(c=>c.node==n.id),o=S.nodes[n.id]||{},l=lvl(n.id),open=!n.boss||pre.every(p=>lvl(p)>=3);
  dialog(dlgHead(n.boss?bossName(n):n.title,(n.boss?'Boss fight':'Station '+n.id)+' in '+tname(n.track))+`<div class="db"><div class="lvline">${lvBits(n,T)}<span class="s mut">${LNAME[l]}${T[n.id]?l>=T[n.id]?', on target':', target level '+T[n.id]:''}${o.due?(o.due<=today()?', review due':', review on '+day(o.due)):''}</span></div>
    ${TIERS[tierOf(n)]?`<p class="s mut">${TIERS[tierOf(n)]}</p>`:''}
    <dl class="kv2"><div><dt>Do this</dt><dd>${tx(stop(n.mission))}</dd></div><div><dt>You pass when</dt><dd>${tx(stop(n.check))}</dd></div>
    ${pre.length?`<div><dt>${n.boss?'Opens when these are proven':'Helps to know first'}</dt><dd class="chips">${pre.map(p=>`<button class="chipb ${lvl(p)>=(n.boss?3:1)?'ok':''}" data-do="node" data-id="${esc(p)}">${lvl(p)>=(n.boss?3:1)?icon('check'):''}${esc(BY[p].boss?bossName(BY[p]):BY[p].title)}</button>`).join('')}</dd></div>`:''}</dl></div>
    <div class="df">${cs.length?`<button class="btn l" data-do="ticket" data-id="${(cs.find(x=>!S.cases[x.id])||cs[0]).id}">See a ticket on this</button>`:''}<button class="btn solid" data-do="learn" data-id="${esc(n.id)}" ${open?'':'disabled'}>${n.boss?open?'Start the boss fight':'Not open yet':l?'Practise this station':'Start this station'}</button></div>`)};
DO.learn=d=>{const n=BY[d.id];closeDlg();openSession(n.boss?'boss':'lesson',n.id)};

// ---------- Tickets ----------
const HARD={1:'Easy',2:'Medium',3:'Hard'};
function vTickets(){const q=F.tq.trim(),is={open:c=>unlocked(c),due:ticketDue,done:c=>(S.cases[c.id]||{}).s>=8,all:()=>true},cnt=k=>CASES.filter(is[k]).length,f=q?'all':F.tickets||(cnt('open')?'open':'all');
  const tracks=ORDER.filter(t=>CASES.some(c=>c.track==t));const l=CASES.filter(c=>is[f](c)&&(!F.track||c.track==F.track)&&(!q||words(q,c.id,c.say,c.prod,c.node,BY[c.node]?BY[c.node].title:'')));
  const st=c=>{const r=S.cases[c.id];return r?r.due<=today()?`<span class="stat amber">Due, ${r.s} of 10</span>`:`<span class="stat ${r.s>=8?'green':'red'}">${r.s} of 10</span>`:unlocked(c)?'<span></span>':'<span class="stat off">Later</span>'};
  return{title:'Tickets',acts:`<button class="btn hm" data-do="shift">Shift of 5</button><button class="btn solid hm" data-do="tod">Take today’s ticket</button>`,html:`${libTabs()}
    <p class="lead">${CASES.length} questions customers ask support. Sensei plays the customer, you find the cause. A ticket opens once you know its station.</p>
    <div class="hd macts"><button class="btn solid lg" data-do="tod">Take today’s ticket</button><button class="btn lg" data-do="shift">Shift of 5</button></div>
    <div class="bartool">${find('tFind',F.tq,'Search tickets')}${seg('ft',[['open','Open to you',cnt('open')],['due','Due',cnt('due')],['done','Solved',cnt('done')],['all','All',CASES.length]],f,'Show tickets')}<select class="in end" style="width:auto" id="tTrack" data-on="ftrack" aria-label="Topic"><option value="">All topics</option>${tracks.map(t=>`<option value="${t}" ${F.track==t?'selected':''}>${esc(tname(t))}</option>`).join('')}</select></div>
    ${l.length?`<div class="rows" id="caseList">${l.map(c=>`<button class="row trow" data-do="ticket" data-id="${c.id}" data-k="t-${c.id}"><span class="id">${c.id}</span><span class="t"><b>“${tx(c.say)}”</b><small>${esc(BY[c.node]?BY[c.node].title:c.node)}</small></span><span class="s mut hm">${HARD[c.diff]}</span>${st(c)}</button>`).join('')}</div>`:`<div class="empty"><b>${q?'No ticket matches “'+esc(q)+'”.':f=='open'?'No ticket is open to you yet.':f=='due'?'No ticket is due.':'You have not solved one yet.'}</b>${f=='open'&&!q?'Do a station first, then its tickets open. Or take today’s ticket: it is always open.':q?F.track?'Try other words, or choose All topics.':'Try other words.':'A solved ticket comes back after a week, so you keep it.'}</div>`}`}}
DO.ft=d=>{F.tickets=d.v;F.tq='';paint()};
DO.ftrack=(d,el)=>{F.track=el.value;paint()};
DO.shift=()=>openSession('shift',5);
DO.tod=()=>{const c=ticketOfDay();if(c)openSession('ticket',c.id);else toast('No ticket today. Do a station first.')};
DO.ticket=d=>{const c=BYC[d.id];if(!c)return;closePal();const r=S.cases[c.id],n=BY[c.node],tod=ticketOfDay(),ok=unlocked(c)||tod&&tod.id==c.id;
  dialog(dlgHead('“'+curl(c.say)+'”','Ticket '+c.id+', '+c.prod)+`<div class="db"><dl class="kv2">${n?`<div><dt>Station</dt><dd class="chips"><button class="chipb ${unlocked(c)?'ok':''}" data-do="node" data-id="${esc(n.id)}">${unlocked(c)?icon('check'):''}${esc(n.title)}</button></dd></div>`:''}<div><dt>Difficulty</dt><dd>${HARD[c.diff]}</dd></div>${r?`<div><dt>Your last try</dt><dd>${r.s} of 10 on ${day(r.d)}${r.due?'. Comes back on '+day(r.due):''}</dd></div>`:''}<div><dt>How it is marked</dt><dd class="s mut">${MARKS.ticket}</dd></div></dl>
    ${ok?'':`<p class="note">${icon('info')}<span>You have not done its station yet. Do that first, or try it cold.</span></p>`}</div>
    <div class="df">${ok||!n?'':`<button class="btn solid" data-do="learn" data-id="${esc(n.id)}">Start the station</button>`}<button class="btn ${ok?'solid':'l'}" data-do="taketicket" data-id="${c.id}">${ok?r?'Take it again':'Take this ticket':'Try it anyway'}</button></div>`)};
DO.taketicket=d=>{closeDlg();openSession('ticket',d.id)};

// ---------- Settings ----------
let APPURL=''; // the address of this app, for the invite
function vPrefs(){const f=(id,k,lab,ph,hint='',type='text')=>`<div class="fld"><label for="${id}">${lab}</label><input class="in" id="${id}" type="${type}" data-on="prof" data-key="${k}" value="${esc(PROF[k]||'')}" placeholder="${esc(ph)}" autocomplete="off">${hint?`<small>${hint}</small>`:''}</div>`;
  return{title:'Settings',html:`<div class="prefs">
  <section><h2>You</h2><div class="mepic">${meAv('lg')}<div class="acts"><button class="btn" data-do="photo">${PROF.photo?'Change photo':'Add a photo'}</button>${PROF.photo?'<button class="btn ghost" data-do="nophoto">Remove</button>':''}</div></div>
    ${f('pName','name','Your first name','What Sensei calls you')}${f('pAbout','about','About you','I work on onboarding. I am not a developer.','One line. Sensei picks examples and words that fit you.')}</section>
  <section><h2>Your plan</h2><p class="mut">${plan().phases.map(x=>x.belt+' until '+day(x.to)).join(', ')}. Change the dates and the belts share the new days by their hours.</p>
    <div class="g2"><div class="fld"><label for="pFrom">Start</label><input class="in" id="pFrom" type="date" data-on="plan" value="${plan().start}"></div><div class="fld"><label for="pTo">Finish</label><input class="in" id="pTo" type="date" data-on="plan" value="${plan().end}"></div></div>
    ${plan().own?'<div class="acts"><button class="btn ghost" data-do="noplan">Use the course dates</button></div>':''}
    <h3 class="sech" style="margin-top:12px">Days that are different</h3><p class="mut" style="margin-top:-8px">A wedding, a trip, a free week. Say how many hours you have on each of these days, and every date moves along. On all other days the plan counts 2 hours on a weekday and 7 on a weekend day.</p>
    ${oddDays().length?`<ul class="rows">${oddDays().map((x,i)=>`<li class="row two2"><span class="t"><b>${day(x.from)}${x.to>x.from?' to '+day(x.to):''}</b><small>${+x.h?plural(+x.h,'hour')+' a day':'No time for the course'}</small></span><button class="btn ghost icon sm" data-do="dayless" data-i="${i}" aria-label="Remove ${day(x.from)}${x.to>x.from?' to '+day(x.to):''}">${icon('x')}</button></li>`).join('')}</ul>`:''}
    <form id="oddF" class="odd"><div class="fld"><label for="oFrom">From</label><input class="in" id="oFrom" type="date" required></div><div class="fld"><label for="oTo">To</label><input class="in" id="oTo" type="date" required></div><div class="fld"><label for="oH">Hours a day</label><input class="in" id="oH" type="number" min="0" max="12" step="0.5" inputmode="decimal" required></div><button class="btn">Add</button></form></section>
  <section><h2>Library practice site</h2><p class="mut">The ERPNext site for stations and tickets. Client cases get a fresh site each.</p>
    ${f('pSite','site','Site','yoursite.frappe.cloud')}${f('pCo','company','Your company on it',COMPANY)}
    <label class="swl"><input class="switch" type="checkbox" role="switch" id="pShared" data-on="shared" ${PROF.shared?'checked':''}><span>Other people use this site too<small class="mut">Sensei then keeps you inside your own company.</small></span></label></section>
  <section><h2>Saving</h2><p class="mut">${SYNC.ok?'Your progress and your chats are saved in this app, on every device you open it on.':esc(SYNC.t)+'.'}</p><div class="acts"><button class="btn" data-do="backup">Copy a backup</button></div>
    <details class="more"><summary>${icon('chevron-right','chev')}Restore a backup</summary><div class="fld"><label for="impTxt">Paste the whole text. An old progress.md works too. Nothing you have gets lost: levels, scores and hours only add up.</label><textarea class="in" id="impTxt" rows="5"></textarea></div><div class="acts"><button class="btn" data-do="import">Restore</button></div></details></section>
  ${ME?`<section><h2>Team</h2><label class="swl"><input class="switch" type="checkbox" role="switch" id="pHide" data-on="showme" ${PROF.hide?'':'checked'}><span>Show my name plate to people who can open this app<small class="mut">They see your name, belt, current client and clients live. Never your scores, notes or messages.</small></span></label></section>`:''}
  <section id="instBox" ${INST?'':'hidden'}><h2>Install</h2><p class="mut">${INST=='installed'?'Dojo is installed on this computer.':'Keep Dojo in your dock, in its own window.'}</p><div class="acts"><button class="btn" data-do="install">${INST=='installed'?'Open the app':'Install Dojo'}</button></div></section>
  <section><h2>Start over</h2><p class="mut">Clears stations, tickets and XP. Clients, belts and hours stay.</p><div class="acts"><button class="btn red" data-do="wipe">Clear Library progress</button></div></section>
  <p class="s mut">Dojo is open source. <a class="link" href="${GH}" target="_blank" rel="noopener">See the course on GitHub</a></p></div>`}}
DO.prof=(d,el)=>{const v=el.value.trim().slice(0,300),k=d.key;let x=v;if(k=='site')x=v.replace(/^https?:\/\//,'').replace(/[\/?#].*$/,'');if(k=='name')x=v.slice(0,40);el.value=x;if((PROF[k]||'')==x)return;PROF[k]=x;saveProfile();toast('Saved.')};
DO.plan=()=>{const a=$('#pFrom').value,b=$('#pTo').value;if(!a||!b)return;if(daysBetween(a,b)<27){toast('Give yourself at least four weeks.');return}const old=PROF.plan||null;if(a==plan().start&&b==plan().end)return;PROF.plan={from:a,to:b};saveProfile();toast('New dates saved.','Undo',()=>{PROF.plan=old;saveProfile()})};
DO.dayless=d=>{const old=copy(PROF.days||[]),l=oddDays();l.splice(+d.i,1);PROF.days=l;saveProfile();toast('Removed. The dates are back.','Undo',()=>{PROF.days=old;saveProfile()})};
document.addEventListener('submit',e=>{if(e.target.id!='oddF')return;e.preventDefault();const a=$('#oFrom').value,b=$('#oTo').value,h=Math.min(12,Math.max(0,+$('#oH').value||0)),P=plan(),hit=oddDays().find(x=>a<=x.to&&b>=x.from);
  if(!a||!b)return;if(b<a){toast('The last day comes before the first one.');return}if(b<P.start||a>P.end){toast('These days are outside your plan: '+day(P.start)+' to '+day(P.end)+'.');return}
  if(hit){toast('You have '+day(hit.from)+' to '+day(hit.to)+' already. Remove it first.');return}
  const old=copy(PROF.days||[]);PROF.days=[...oddDays(),{from:a,to:b,h}].sort((x,y)=>x.from<y.from?-1:1);saveProfile();const f=$('#oddF');if(f)f.reset();
  toast('Saved. '+plan().phases.filter(x=>x.to>=a).slice(0,2).map(x=>x.belt+' until '+day(x.to)).join(', ')+'.','Undo',()=>{PROF.days=old;saveProfile()})});
DO.noplan=()=>{const old=PROF.plan;PROF.plan=null;saveProfile();toast('Back to the course dates.','Undo',()=>{PROF.plan=old;saveProfile()})};
DO.shared=(d,el)=>{PROF.shared=el.checked;saveProfile();toast('Saved.')};
DO.showme=(d,el)=>{PROF.hide=!el.checked;saveProfile();toast(el.checked?'Your plate is on the wall.':'Your plate is off the wall.')};
DO.backup=async()=>{const t=exportProgress();if(await copyText(t))toast('Backup copied, without the chats. Paste it in a note.');else{dialog(dlgHead('Your backup')+`<div class="db"><p class="mut">Copy this text and keep it in a note.</p><textarea class="in" id="expTxt" rows="12" readonly>${esc(t)}</textarea></div>`,'#expTxt')}};
DO.wipe=()=>!Object.keys(S.nodes).length&&!Object.keys(S.cases).length&&!S.xp?toast('There is nothing to clear yet.'):dialog(dlgHead('Clear Library progress?')+`<div class="db"><p>${plural(Object.keys(S.nodes).length,'station')}, ${plural(Object.keys(S.cases).length,'ticket')} and ${num(S.xp)} XP go back to zero. Your clients, belts and hours stay.</p></div><div class="df"><button class="btn" data-do="close">Keep it</button><button class="btn solid" data-do="wipeyes">Clear it</button></div>`,'.df [data-do=close]');
DO.wipeyes=()=>{closeDlg();const old=copy(S);const r=S.rev;S=blank();S.rev=r;save();toast('Library progress cleared.','Undo',()=>{const rev=S.rev;S=old;S.rev=rev;adoptCustom();save()},12000)};
DO.import=()=>{const el=$('#impTxt'),v=el.value,all=restoreAll(v);if(all){el.value='';toast('Restored: '+plural(live().length,'client')+' live, '+num(hrs(K.hours))+' hours, '+plural(Object.keys(S.nodes).length,'station')+'.');return}
  const n=importProgress(v);if(n){el.value='';save();toast(plural(n,'station')+' restored.')}else toast('Nothing to restore in this text. Paste the whole backup.')};

// ---------- pictures ----------
let assets=null;
const photoSrc=()=>PROF.photo?'/_blob/'+PROF.photo:'';
const meAv=(c='')=>PROF.photo?`<img class="av ${c}" src="${esc(photoSrc())}" alt="">`:`<span class="av ${c}">${esc((PROF.name||'You')[0].toUpperCase())}</span>`;
DO.photo=()=>{if(!assets){toast('Photos work when you open Dojo in Claude, on the web or on your computer.');return}$('#meFile').click()};
DO.nophoto=()=>{const old=PROF.photo;PROF.photo=null;saveProfile();toast('Photo removed.','Undo',()=>{PROF.photo=old;saveProfile()})};
$('#meFile').onchange=async e=>{const f=e.target.files&&e.target.files[0];e.target.value='';if(!f)return;toast('Uploading your photo.');
  try{const url=URL.createObjectURL(f);const im=new Image();await new Promise((ok,no)=>{im.onload=ok;im.onerror=no;im.src=url});
    const s=Math.min(im.naturalWidth,im.naturalHeight),cv=document.createElement('canvas');cv.width=cv.height=192;
    cv.getContext('2d').drawImage(im,(im.naturalWidth-s)/2,(im.naturalHeight-s)/2,s,s,0,0,192,192);URL.revokeObjectURL(url);
    const blob=await new Promise(ok=>cv.toBlob(ok,'image/jpeg',.86));const up=await assets.upload(blob),old=PROF.photo;PROF.photo=up.id;saveProfile();if(old&&old!==up.id)assets.delete(old).catch(()=>{});toast('Photo saved.')}
  catch(err){toast('That photo did not upload. Try a JPG or PNG under 10 MB.')}};
