// ---------- first run, setup, help ----------
let BOOT='wait',LOCAL=false,INST='';
const isNew=()=>!PROF.name&&!PROF.skip&&!Object.keys(K.cases).length&&!K.hours.length&&!Object.keys(S.nodes).length&&!Object.keys(LIVE).length;
function vWelcome(){const c=CR.cases[0];
  return{title:'Welcome',html:`<div class="hello">
    <h2>Learn to take a customer live, by doing it.</h2>
    <p class="mut">The Dojo gives you ${clients().length} made-up client companies. You set up each one on a fresh Frappe Cloud site, from the first call to the week after go-live. Sensei plays the client, checks your site and scores your work.</p>
    <div class="plates row1" aria-hidden="true">${CR.cases.slice(0,6).map(x=>`<span class="plate done"><span class="nm">${esc(x.name.split(' ')[0])}</span></span>`).join('')}</div>
    <form id="helloF" class="fld"><label for="hName">What should Sensei call you?</label><div class="join"><input class="in" id="hName" maxlength="40" autocomplete="given-name" placeholder="Your first name" required><button class="btn solid" type="submit">Begin</button></div></form>
    <p class="s mut">Your first client is ${esc(c.name)}, a ${esc(c.about)}. Plan about ${c.hours} hours. <button class="link" data-do="help">How the Dojo works</button></p>
    ${BASE!='dojo'&&!LOCAL?`<p class="s mut">Your work is private. Colleagues here see only your name, your belt, your current client and how many are live. You can turn that off in Settings.</p>`:''}</div>`}}
document.addEventListener('submit',e=>{if(e.target.id!='helloF')return;e.preventDefault();const v=$('#hName').value.trim();if(!v)return;PROF.name=v.slice(0,40);PROF.skip=true;if(BASE!='dojo')PROF.plan={from:today(),to:addDays(97)};saveProfile();DO.setup()});
const steps=()=>[['Your name',!!PROF.name],['The Dojo skill in Claude',!!(PROF.su||{}).skill],['Your Learn project',!!PROF.learn],['Your first client',Object.keys(K.cases).length>0]];
const setupDone=()=>steps().slice(0,3).filter(x=>x[1]).length;
const setupLeft=()=>ready&&BOOT=='ready'&&!LOCAL&&!isNew()&&!(PROF.su||{}).hide&&setupDone()<3;
const setupCard=()=>setupLeft()?`<div class="gs"><b>Set up your Dojo</b><small class="mut">${setupDone()} of 3 steps done</small><div class="acts"><button class="btn sm" data-do="setup">Continue</button><button class="btn sm ghost" data-do="nosetup">Hide</button></div></div>`:'';
DO.nosetup=()=>{PROF.su={...(PROF.su||{}),hide:true};saveProfile();toast('Hidden. You find it in the menu under your name.','Undo',()=>{PROF.su={...PROF.su,hide:false};saveProfile()})};
DO.setup=()=>{const st=steps(),li=(i,body)=>`<li class="${st[i][1]?'ok':''}"><span class="tick ${st[i][1]?'on':''}">${icon('check')}</span><div><h3>${st[i][0]}</h3>${body}</div></li>`;
  dialog(dlgHead('Set up your Dojo')+`<div class="db"><p class="mut">Ten minutes, once. After that you only press the black button on Today.</p><ol class="setup">
    ${li(0,PROF.name?`<p class="mut">Sensei calls you ${esc(PROF.name)}.</p>`:'<p class="mut">Add it in Settings.</p>')}
    ${li(1,`<p class="mut">The skill teaches Claude to be Sensei. Download it, then add it in Claude under Settings, Skills.</p><div class="acts"><a class="btn sm" href="${GH}/raw/main/dist/dojo.skill" target="_blank" rel="noopener">${icon('download')}Download the skill</a><button class="btn sm ghost" data-do="skillok">${st[1][1]?'Not yet':'I added it'}</button></div>`)}
    ${li(2,`<p class="mut">Make a project in Claude and call it Learn. Paste these instructions into it. Then paste the project’s address here.</p><div class="acts"><button class="btn sm" data-do="copyprompt">${icon('copy')}Copy the instructions</button></div><div class="fld" style="margin-top:8px"><label class="vh" for="suLearn">Project link</label><input class="in" id="suLearn" type="url" data-on="prof" data-key="learn" value="${esc(PROF.learn||'')}" placeholder="https://claude.ai/project/…" autocomplete="off"></div>`)}
    ${li(3,`<p class="mut">${esc(CR.cases[0].name)}, ${esc(CR.cases[0].about)}. Open the client, read the pack, then press Start with Sensei.</p>`)}</ol></div>
    <div class="df"><button class="btn solid" data-do="setupgo">${st.every(x=>x[1])?'Done':'Open my first client'}</button></div>`)};
DO.setupgo=()=>{closeDlg();go(steps().every(x=>x[1])?'today':'client-'+slug(heroCase().id))};
DO.skillok=()=>{PROF.su={...(PROF.su||{}),skill:!(PROF.su||{}).skill};saveProfile();DO.setup()};
DO.copyprompt=async()=>{const t=PROMPT();try{await navigator.clipboard.writeText(t);toast('Copied. Paste it in your project’s instructions.')}catch(e){dialog(dlgHead('Project instructions')+`<div class="db"><p class="mut">Copy this into your project’s instructions.</p><textarea class="in" id="prTxt" rows="14" readonly>${esc(t)}</textarea></div>`,'#prTxt')}};
DO.help=()=>dialog(dlgHead('How it works')+`<div class="db" tabindex="0"><p>You learn by taking made-up clients live, each on its own Frappe Cloud site. The client’s story, the site checks and the score come from Sensei, in your Learn project in Claude. This app shows what to do next and keeps the record.</p>
  <dl class="gloss">${[['Client','A made-up company with a real mess: old files, odd requests, a deadline. Core clients count for the belt. Stretch clients are extra.'],['Milestone','A step of the go-live, with a clear “done when”. After some of them Sensei checks your site, read only.'],['Belt','White, Yellow, Green, Brown, Black. You earn one when every core client is scored, the average is 75 or more, and you pass the grading.'],['Grading','One unseen client, alone, with no hints.'],['Kata','Ten minutes a day. Quick questions, or one support ticket.'],['Randori','Fifteen minutes a day. A client talks, you answer, with nothing prepared.'],['Station','One topic in the Library, such as price lists. It has levels: introduced, practised, proven, mastered.'],['Ticket','A question a customer asks support. You find the cause and write the reply.']].map(([a,b])=>`<div><dt>${a}</dt><dd class="mut">${b}</dd></div>`).join('')}</dl></div>
  <div class="df"><button class="btn l" data-do="setup">Set up my project</button><button class="btn solid" data-do="close">Got it</button></div>`);
DO.appmenu=(d,b)=>openMenu(b,[{icon:'settings-2',t:'Settings',href:'#preferences'},...(teamOn()?[{icon:'users',t:'Team',href:'#team'}]:[]),{icon:'list-checks',t:'Set up my project',do:DO.setup},{icon:'circle-help',t:'How it works',do:DO.help},{icon:'sparkles',t:'Ask Sensei anything',do:DO.free},'-',{icon:'copy',t:'Copy a backup',do:DO.backup}]);
DO.install=()=>{if(DESK&&DESK.install)DESK.install[INST=='installed'?'open':'request']().catch(()=>{})};

// ---------- search: every page, client, station, ticket and action ----------
let palI=0,palL=[];
function openPal(){const d=$('#pal');closeDlg();closeMenu();if(d.open)return;d.innerHTML=`<div class="pq">${icon('search')}<input id="palQ" type="text" placeholder="Search clients, stations, tickets and actions" aria-label="Search" role="combobox" aria-expanded="true" aria-controls="palR" autocomplete="off" spellcheck="false"><button class="btn ghost sm" data-do="palx">Esc</button></div><div class="pr" id="palR" role="listbox" aria-label="Results"></div>`;d.showModal();$('#palQ').focus();palI=0;paintPal()}
function closePal(){const d=$('#pal');if(d.open)d.close()}
DO.search=openPal;DO.palx=closePal;
function palItems(q){const act=[['Continue with '+clientName(heroCase()),'flag',()=>go('client-'+slug(heroCase().id)),'client now'],['Log hours','clock',()=>DO.hours({}),'time'],['Start today’s kata','timer',()=>DO.kata({id:kataToday().id}),'practice drill'],['Start today’s randori','message-circle',()=>DO.randori({id:randoriToday().id}),'practice talk role-play'],['Take today’s ticket','inbox',DO.tod,'support'],['Ask Sensei anything','sparkles',DO.free,'teach learn free'],['How it works','circle-help',DO.help,'help glossary'],['Set up my project','list-checks',DO.setup,'learn skill'],['Settings','settings-2',()=>go('preferences'),'name photo site']];
  const pages=NAV.filter(x=>x&&(x[0]!='team'||teamOn())).map(([p,t,i])=>[t,i,()=>go(p),'page']);
  if(!q)return[['Actions',act.slice(0,6)],['Pages',pages]];
  const m=(l,n)=>l.filter(x=>words(q,x[0],x[3]||'')).slice(0,n);
  const rank=(a,b)=>(b[0].toLowerCase().startsWith(q)-a[0].toLowerCase().startsWith(q));
  return[['Actions',m(act,4)],['Pages',m(pages,3)],['Clients',m(CR.cases.map(c=>[clientName(c),'building-2',()=>go('client-'+slug(c.id)),c.id+' '+c.about+' '+c.teaches+' '+c.type,c.id+(c.about?', '+c.about:'')]),50).sort(rank).slice(0,7)],
    ['Stations',m(NODES.map(n=>[n.boss?'Boss fight: '+bossName(n):n.title,'map-pinned',()=>DO.node({id:n.id}),n.id+' '+n.mission+' '+tname(n.track),n.id]),60).sort(rank).slice(0,7)],
    ['Tickets',m(CASES.map(c=>['“'+c.say+'”','inbox',()=>DO.ticket({id:c.id}),c.id+' '+c.prod,c.id]),6)]].filter(g=>g[1].length)}
function paintPal(){const q=($('#palQ').value||'').trim().toLowerCase(),g=palItems(q);palL=g.flatMap(x=>x[1]);palI=Math.min(palI,Math.max(0,palL.length-1));let i=0;
  $('#palR').innerHTML=g.length?g.map(([h,l])=>`<div role="group" aria-label="${h}"><h3 role="presentation">${h}</h3>${l.map(x=>{const k=i++;return `<button type="button" class="po" role="option" id="po${k}" aria-selected="${k==palI}" data-do="pal" data-i="${k}" tabindex="-1">${icon(x[1])}<span>${tx(x[0])}</span>${x[4]?`<small>${esc(x[4])}</small>`:''}</button>`}).join('')}</div>`).join(''):`<div class="empty"><b>Nothing matches “${esc(q)}”.</b>Try a client, a city, or a topic such as “TDS”.</div>`;
  $('#palQ').setAttribute('aria-activedescendant',palL.length?'po'+palI:'')}
DO.pal=d=>{const x=palL[+d.i];closePal();if(x)x[2]()};
$('#pal').addEventListener('input',()=>{palI=0;paintPal()});
$('#pal').addEventListener('keydown',e=>{if(e.key=='ArrowDown'||e.key=='ArrowUp'){e.preventDefault();palI=(palI+(e.key=='ArrowDown'?1:-1)+palL.length)%Math.max(1,palL.length);paintPal();const o=$('#po'+palI);if(o)o.scrollIntoView({block:'nearest'})}else if(e.key=='Enter'&&e.target.id=='palQ'){e.preventDefault();DO.pal({i:palI})}});
document.addEventListener('keydown',e=>{if((e.metaKey||e.ctrlKey)&&!e.altKey&&!e.shiftKey&&e.key.toLowerCase()=='k'){e.preventDefault();if($('#pal').open)closePal();else if(!SES&&ready)openPal();return}
  if(e.key=='/'&&!SES&&!/^(INPUT|TEXTAREA|SELECT)$/.test((e.target.nodeName))&&!$('#dlg').open&&!$('#pal').open){const f=$('.page .find input');e.preventDefault();if(f)f.focus();else openPal()}});
