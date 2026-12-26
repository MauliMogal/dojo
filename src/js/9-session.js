// ---------- the session with Sensei ----------
const KEYS=()=>matchMedia('(hover:hover)').matches;
function sessId(){return Date.now().toString(36)+Math.random().toString(36).slice(2,6)}
function openSession(mode,id){closeDlg();closePal();if(mode=='case')return openRoom(id);
  const same=Object.values(LIVE).filter(r=>r.mode==mode&&(['lesson','ticket','boss','kata','randori'].includes(mode)?r.id==id:true)).sort((a,b)=>b.updated-a.updated)[0];
  if(same){resumeSession(same.sid);return}
  if(mode=='shift'||mode=='exam'){const n=mode=='exam'?SHIFTN[Math.min(S.game,4)]:id;const ids=[];for(let i=0;i<n;i++){const c=drawCase(null,ids);if(!c)break;ids.push(c.id)}SES={mode,ids,msgs:[]}}
  else SES={mode,id,msgs:[]};
  SES.sid=sessId();SES.started=Date.now();showSession();
  ask(MODES[mode].go,{hiddenUser:true})}
function resumeSession(sid){const r=LIVE[sid];if(!r)return;if(r.mode=='case')return openRoom(r.id);
  if(RUN[sid])SES=RUN[sid];
  else{SES={sid:r.sid,mode:r.mode,id:r.id,ids:r.ids,started:r.started,msgs:copy(r.msgs||[])};
    if(['lesson','boss'].includes(SES.mode)&&!BY[SES.id]||SES.mode=='ticket'&&!BYC[SES.id]||!MODES[SES.mode]){SES=null;endLive(sid);toast('That topic is no longer in the Library, so the session is closed.');if(location.hash=='#session')location.replace('#'+lastPage);return}
    cutOff(SES)}
  showSession()}
function showSession(){ATT=[];FORM=null;$('#toasts').innerHTML='';store.set('dojo-open',SES.sid);const m=sessMeta(),o=MODES[SES.mode],c=m.k,g=c&&isGrading(c),solo=g||c&&isTry(c),hint=c?!solo&&['White','Yellow','Green'].includes(c.belt):o.hint;
  $('#sess').className='sess'+(c?' room':'');$('#sess').setAttribute('aria-label',c?clientName(c):'Session with Sensei');
  $('#sess').innerHTML=`<header class="stop"><button class="btn ghost icon" data-do="leave" aria-label="Back to the Dojo">${icon('arrow-left')}</button><div class="st"><h1>${esc(m.title)}</h1><p class="s mut" id="stTag">${esc(m.tag)}</p></div>${o.time||g?'<span class="s mut tn" id="clock" role="timer" aria-label="Time in this session"></span>':''}${c?`<a class="btn hm" id="siteB" target="_blank" rel="noopener" hidden>${icon('external-link')}Open site</a><button class="btn" data-do="info" aria-expanded="false" id="infoB">Client</button>`:`<button class="btn ghost icon" data-do="info" aria-label="About this session" aria-expanded="false" id="infoB">${icon('info')}</button><button class="btn" data-do="wrap" id="wrapB">Wrap up</button>`}</header>
  <div class="sbody"><div class="chat"><div class="feed" id="feed" tabindex="-1"></div>
    <div class="comp">
      <div class="ed" id="ed"><textarea id="inp" rows="1" placeholder="${c?'Write to the client or to Sensei':'Write your answer'}" aria-label="${c?'Your message':'Your answer'}"></textarea><ul class="atts" id="atts" hidden></ul><p class="s mut mnote" id="micNote" role="status" hidden></p>
        <div class="tools"><button class="btn ghost icon sm" data-do="shot" aria-label="Attach screenshots or files" data-tip="Attach screenshots, Excel or CSV files">${icon('paperclip')}</button><button class="btn ghost icon sm" data-do="mic" id="mic" aria-label="Voice typing" data-tip="Voice typing">${icon('mic')}</button>
          <span class="helps">${c?`${hint?'<button class="btn ghost sm" data-do="hint">Hint</button>':''}<button class="btn ghost sm" data-do="stepdone">Done</button>${solo?'':'<button class="btn ghost sm" data-do="check">Check my site</button>'}`:`${hint?`<button class="btn ghost sm" data-do="hint">Hint</button>`:''}${o.out?`<button class="btn ghost sm" data-do="stepout" data-tip="Ends the role-play. Sensei grades it.">Step out</button>`:'<button class="btn ghost sm" data-do="idk">I don’t know</button>'}${o.check?'<button class="btn ghost sm" data-do="check" data-tip="Send a screenshot of your site. Sensei checks it.">Check my work</button>':''}`}</span>
          <span class="sp"></span><button class="btn solid icon" id="send" data-do="send" aria-label="Send">${icon('arrow-up')}</button></div></div>
      <div id="after" hidden></div></div></div>
    <aside class="sinfo" id="sinfo" aria-label="${c?'The client: steps, pack, messages and notes':'About this session'}"></aside></div>`;
  $('#sess').hidden=false;$('#app').inert=true;document.documentElement.classList.add('insess');
  if(location.hash!='#session'){SCROLL[lastPage]=scrollY;PUSHED=true;location.hash='session'}
  const dr=store.get('dojo-draft');if(dr&&dr.sid==SES.sid&&dr.t)setDraft(dr.t);
  paint();paintSess(true);if(KEYS())$('#inp').focus();tick()}
function leaveSession(){const s=SES;if(!s)return;
  if(s.mode=='case'){clockOn(s);s.last=0;SES=null;if(s.msgs.length&&(!s.busy||s.msgs.length>2))saveLive(s,true);else if(!s.busy)delete LIVE[s.sid];if((s.work||0)>=9e5){clockOut(s);if(!s.busy)saveLive(s,true)}}
  else if(!s.done&&s.msgs.some(m=>m.role=='user'&&!m.hidden||m.role=='assistant'&&m.content)){saveLive(s,true);if(answered(s))toast('Saved. Pick it up from Today.')}
  else if(!s.done&&!s.busy)delete LIVE[s.sid];
  for(const a of ATT)if(a.u)URL.revokeObjectURL(a.u);ATT=[];
  if(dict&&micOn)dict.stop().catch(()=>{});SES=null;store.del('dojo-open');$('#sess').hidden=true;$('#sess').innerHTML='';$('#app').inert=false;document.documentElement.classList.remove('insess')}
DO.leave=()=>go(lastPage=='session'?'today':lastPage);
document.addEventListener('keydown',e=>{if(e.key=='Escape'&&SES&&!e.defaultPrevented&&!$('#dlg').open&&!$('#pal').open){if($('#sess').classList.contains('info')){DO.info();return}DO.leave()}});
function tick(){clearInterval(tick.t);if(!$('#clock'))return;const t0=Date.now()-(SES.spent||0);const f=()=>{const e=$('#clock');if(!e||!SES){clearInterval(tick.t);return}SES.spent=Date.now()-t0;const s=Math.floor(SES.spent/1000);e.textContent=pad(Math.floor(s/60))+':'+pad(s%60)};f();tick.t=setInterval(f,1000)}
const setDraft=t=>{const i=$('#inp');if(i){i.value=t;fit(i);sendLook()}};
const sendLook=()=>{const b=$('#send'),i=$('#inp');if(b&&i&&SES)b.classList.toggle('idle',!SES.busy&&!ATT.length&&!i.value.trim())};
const fit=i=>{i.style.height='auto';i.style.height=Math.min(i.scrollHeight,180)+'px'};
DO.info=()=>{const on=$('#sess').classList.toggle('info');$('#infoB').setAttribute('aria-expanded',on)};
DO.wrap=wrapUp;
DO.hint=()=>ask('Give me a hint, the next rung on the ladder.');
DO.idk=()=>ask("I don't know.");
DO.stepout=()=>ask('out');
DO.retry=()=>retry();
DO.opt=d=>{ask(d.v);if(KEYS())$('#inp').focus()};
DO.shot=()=>{$('#file').dataset.auto='';$('#file').click()};
DO.check=()=>{if(SES&&SES.mode=='case'){if(ATT.length){if(!$('#inp').value.trim())setDraft('Check my site.');DO.send()}else ask('Check my site.')}else if(ATT.length)DO.send();else{$('#file').dataset.auto='1';$('#file').click()}};
DO.stepdone=()=>{if(ATT.length||$('#inp').value.trim())DO.send();else ask('Done.')};
DO.noatt=d=>{const [a]=ATT.splice(+d.i,1);if(a&&a.u)URL.revokeObjectURL(a.u);paintSess();$('#inp').focus()};
DO.send=()=>{if(!SES)return;if(SES.busy){if(SES.stop)SES.stop.abort();return}const v=$('#inp').value.trim();if(!v&&!ATT.length){$('#inp').focus();return}const f=ATT;ATT=[];for(const a of f)if(a.u)URL.revokeObjectURL(a.u);setDraft('');store.del('dojo-draft');if(dictReset)dictReset();
  if(SES.mode=='case'){const x=v.match(SITE_RE);if(x&&!kc(SES.id).site){kcw(SES.id).site=x[1].toLowerCase();saveCourse()}} // the site address, said once in the talk, is enough
  ask(v||(f.length>1?'Here are my files.':f[0].b?'Here is my screenshot.':'Here is my file.'),{files:f})};
$('#file').onchange=async e=>{const l=[...e.target.files];e.target.value='';if(!l.length||!SES)return;const auto=$('#file').dataset.auto;$('#file').dataset.auto='';await takeFiles(l);if(auto&&ATT.length&&SES&&!SES.busy){if(!$('#inp').value)setDraft('Check my work.');DO.send()}};
$('#sess').addEventListener('keydown',e=>{if(e.target.id=='inp'&&e.key=='Enter'&&!e.shiftKey&&!e.isComposing){e.preventDefault();if(!SES.busy)DO.send()}});
$('#sess').addEventListener('input',e=>{if(e.target.id=='inp'){fit(e.target);sendLook();store.set('dojo-draft',{sid:SES.sid,t:e.target.value})}});
$('#sess').addEventListener('paste',e=>{const f=[...(e.clipboardData||{}).files||[]];if(f.length&&SES&&!(e.clipboardData.getData('text/plain')||'').trim()){e.preventDefault();takeFiles(f)}});

// Sensei's text: bold, italic, code, links, lists inside lists, small tables, quotes
const inl=s=>s.split(/(`[^`]+`)/).map((p,i)=>i%2?'<code>'+p.slice(1,-1)+'</code>':p.replace(/\[([^\]]+)\]\((https:\/\/[^\s)]+)\)/g,'<a class="link" href="$2" target="_blank" rel="noopener">$1</a>')
  .replace(/\*\*([^*]+)\*\*/g,'<b>$1</b>').replace(/(^|[\s(;>])([*_])(?![\s*_])((?:(?!\2).)*[^\s*_])\2(?=$|[\s).,:;!?&<])/g,'$1<em>$3</em>')).join('');
function md(t){const L=esc(t).split('\n'),n=L.length;let out='',i=0;
  const item=k=>k<n?L[k].match(/^(\s*)(?:[-*•]|(\d{1,2})[.)])\s+(.*)$/):null,next=k=>{while(k<n&&!L[k].trim())k++;return k};
  const list=()=>{const m=item(i),ind=m[1].length,ol=m[2];let o=ol?`<ol start="${+ol}">`:'<ul>';
    for(;;){const k=next(i),x=item(k);if(!x||x[1].length<ind)break;
      if(x[1].length>ind+1){i=k;o=o.slice(0,-5)+list()+'</li>';continue} // a list inside the last point
      if(!!x[2]!=!!ol)break;
      i=k+1;let y=inl(x[3].replace(/^\[ \] /,'☐ ').replace(/^\[x\] /i,'☑ '));while(i<n&&/^\s{2,}\S/.test(L[i])&&!item(i))y+='<br>'+inl(L[i++].trim());o+='<li>'+y+'</li>'}
    return o+(ol?'</ol>':'</ul>')};
  while(i<n){const l=L[i];
    if(/^\s*```/.test(l)){const c=[];i++;while(i<n&&!/^\s*```/.test(L[i]))c.push(L[i++]);i++;out+='<pre class="tw"><code>'+c.join('\n')+'</code></pre>';continue}
    if(item(i)){out+=list();continue}
    if(/^\s*\|.*\|\s*$/.test(l)){const r=[];while(i<n&&/^\s*\|.*\|\s*$/.test(L[i]))r.push(L[i++].trim().slice(1,-1).split('|').map(x=>x.trim()));const h=r.length>1&&r[1].every(x=>/^:?-+:?$/.test(x));const b=h?r.slice(2):r;out+='<div class="tw"><table>'+(h?'<thead><tr>'+r[0].map(x=>'<th>'+inl(x)+'</th>').join('')+'</tr></thead>':'')+'<tbody>'+b.map(x=>'<tr>'+x.map(y=>`<td${/^[\d,.₹ -]+$/.test(y)?' class="tn"':/^\d+ of \d+$/.test(y)?' class="nw"':''}>`+inl(y)+'</td>').join('')+'</tr>').join('')+'</tbody></table></div>';continue}
    if(/^\s*&gt; ?/.test(l)){const q=[];while(i<n&&/^\s*&gt; ?/.test(L[i]))q.push(inl(L[i++].replace(/^\s*&gt; ?/,'')));out+='<blockquote>'+q.join('<br>')+'</blockquote>';continue}
    if(l.trim()&&!/^\s*([-*_])\1{2,}\s*$/.test(l))out+=/^#{1,6} /.test(l)?'<p><b>'+inl(l.replace(/^#+ /,'').replace(/\*\*/g,''))+'</b></p>':'<p>'+inl(l)+'</p>';i++}
  return out}

// the lines of a site check: a green Pass or an amber Fix in front
const marks=h=>h.replace(/(<(?:p|li|td)>\s*)(?:<b>(Pass|Fix)\s*:?<\/b>\s*:?|(Pass|Fix):)/g,(m,a,x,y)=>`${a}<span class="badge mk ${(x||y)=='Pass'?'green':'amber'}">${x||y}</span>`);
const fileChips=m=>(m.files||[]).length||m.img?`<ul class="fchips">${(m.files||[{n:'Screenshot',i:1}]).map(f=>`<li>${icon(f.i?'image':/\.(xlsx|csv|tsv)$/i.test(f.n)?'file-spreadsheet':'file-text')}<span>${esc(f.n)}</span></li>`).join('')}</ul>`:'';
const evList=x=>x.ev&&x.ev.length?`<ul class="evs">${x.ev.map(e=>/^(To revisit|Review missed|Grading: |The second try was not)|critical failure$|is open again$/.test(e)?`<li class="re">${icon('repeat')}${tx(e.replace(/^To revisit: (?=\d+ points? to fix)/,''))}</li>`:`<li>${icon('check')}${tx(e)}</li>`).join('')}</ul>`:'';
const tail=(x,last)=>(x.cut&&x===last?'<p class="s mut">This answer was cut short.</p>':'')+evList(x);
const tint=(n,ses)=>{const p=(BOOK[ses.id]||{}).people||[],i=p.findIndex(x=>x==n||x.split(' ')[0]==n.split(' ')[0]);return 't'+((i<0?n.length:i)%4)};
const inits=n=>{const w=n.replace(/^(CA|Dr\.?|Col\.?|Mr\.?|Mrs\.?|Ms\.?)\s+/,'').split(' ');return ((w[0]||'?')[0]+((w[1]||'')[0]||'')).toUpperCase()};
// in a role-play the other person speaks, until you step out. Then Sensei grades
function actor(s,x){const n=s.mode=='farah'?'Farah':s.mode=='randori'&&CR?(((CR.randori.find(r=>r.id==s.id)||{}).who||'').match(/^(?:(?:Mrs?|Ms|Dr)\. )?[^,.]+/)||[''])[0]:'';if(!n)return'';
  const end=s.msgs.findIndex((m,k)=>k&&(m.role=='user'?/^\W*(?:step )?out\W*$/i.test(m.content||''):/\[\[(?:randori|xp)\b/i.test(m.content||'')));return end>=0&&s.msgs.indexOf(x)>=end?'':n}
function msgHtml(x,i,last,F0,s){const k='m'+(x.at||0)+'-'+i;
  if(x.role=='user')return `<div class="msg me" data-k="${k}">${meAv()}<div class="mb"><b class="who">You</b><div class="txt">${esc(x.content)}</div>${fileChips(x)}</div></div>`;
  const form=x===last&&F0&&F0.kind!='offer',noList=t=>form?t.split('\n').filter(l=>!/^\s*\d{1,2}[.)]\s+\S/.test(l)).join('\n'):t; // the form shows the list
  const sen=(b,j='')=>`<div class="msg ${x.err?'err':''}" data-k="${k}${j}"><span class="av sen">${LOGO}</span><div class="mb"><b class="who">Sensei</b><div class="txt">${b}</div>`;
  if(x.err)return sen(`<p class="note amber">${icon('triangle-alert')}<span>${esc(clean(x.content))}</span></p>`)+'</div></div>';
  const think=`<p class="think">${x.slow?'Still thinking. A careful check can take a minute':'Thinking'}<i></i><i></i><i></i></p>`;
  if(s.mode!='case'){const t=noList(clean(x.content)),b=t?md(t):think,n=actor(s,x);return(n?`<div class="msg them" data-k="${k}"><span class="av t${n.length%4}" aria-hidden="true">${esc(inits(n))}</span><div class="mb"><b class="who">${esc(n)}</b><div class="txt">${b}</div>`:sen(b))+tail(x,last)+'</div></div>'}
  const P=parts(x.content,s);if(!P.length)return sen(x===last&&s.busy?think:'<p class="mut">Saved.</p>')+tail(x,last)+'</div></div>';
  return P.map((p,j)=>(p.who?`<div class="msg them" data-k="${k}p${j}"><span class="av ${tint(p.who,s)}" aria-hidden="true">${esc(inits(p.who))}</span><div class="mb"><b class="who">${esc(p.who)}${p.ch||p.on?` <small>${esc([p.ch,p.on].filter(Boolean).join(', '))}</small>`:''}</b><div class="txt">${md(p.t)}</div>`:sen(marks(md(noList(p.t))),'p'+j))+(j==P.length-1?tail(x,last):'')+'</div></div>').join('')}
function paintSess(force){if(!SES||$('#sess').hidden)return;const s=SES,f=$('#feed'),near=force||f.scrollHeight-f.scrollTop-f.clientHeight<160,last=s.msgs[s.msgs.length-1],m=MODES[s.mode],c=s.mode=='case'?CC(s.id):null;
  const older=c&&(s.oldAt??s.arch??0)>0;
  let h=c?`${older?`<p class="older"><button class="btn sm" data-do="older">Show earlier messages</button></p>`:''}`:`<p class="how s mut">${esc(m.how)}</p>`;
  const F0=last&&last.role=='assistant'&&last.content&&!last.err&&!s.busy&&!s.done?formSpec(last,s.msgs.length-1):null;
  let dayWas='';const dayLine=x=>{if(!c||!x.at)return'';const d=today(new Date(x.at));if(d==dayWas)return'';dayWas=d;return `<p class="dayl s mut" data-k="d${d}">${d==today()?'Today':day(d,{weekday:'long',day:'numeric',month:'long'})}</p>`};
  (s.old||[]).forEach((x,i)=>{if(!x.hidden)h+=dayLine(x)+msgHtml(x,'o'+i,last,null,s)});
  s.msgs.forEach((x,i)=>{if(!x.hidden)h+=dayLine(x)+msgHtml(x,i,last,F0,s)});
  let o=last&&last.role=='assistant'&&!s.done?(last.content.match(/\[\[options ([^\]]+)\]\]/)||[])[1]:null;
  if(o){const q=clean(last.content).trim().split(/\n\s*\n/).pop();if(/\b(why|explain|reasons?|in your own words|describe|walk me through|teach|write|list|steps|how would you|how do you|what would you|each)\b/i.test(q))o=null}
  if(F0&&F0.kind!='offer')o=null;
  const gap=c&&last&&last.role=='assistant'&&!last.err&&!s.busy&&s.away;
  const os=last&&last.back&&!s.busy?'':last&&last.err&&!s.busy?`<button class="btn solid" data-do="retry">Try again</button>`:[...(last&&last.cut&&!s.busy&&!s.done?['Go on from where you stopped.']:[]),...(gap?['Where were we?']:[]),...(o&&!s.busy?o.split('|').map(x=>x.trim()).filter(Boolean).slice(0,5):[])].map(x=>`<button class="btn outline" data-do="opt" data-v="${esc(x)}">${esc(x)}</button>`).join('');
  morph(f,h+(F0?formHtml(F0):'')+(os?`<div class="opts" id="opts">${os}</div>`:'')+(c&&!s.busy?liveCard(c):'')); // the choices stand right under the question
  const b=$('#send');sendLook();b.innerHTML=icon(s.busy?'square':'arrow-up');b.setAttribute('aria-label',s.busy?'Stop':'Send');b.classList.toggle('stopb',!!s.busy);
  document.querySelectorAll('#sess .helps button,#wrapB').forEach(x=>{x.disabled=!!s.busy});
  if(c){const r=kc(c.id).score,z=beltInfo(c.belt).rec;$('#sess .helps').hidden=isGrading(c)?!!z.grading&&!z.redo:!!r&&!r.critical} // scored: nothing left to hint at or to check
  const n=$('#atts');n.hidden=!ATT.length;morph(n,ATT.map((a,i)=>`<li>${a.u?`<img src="${a.u}" alt="">`:icon(/\.(xlsx|csv|tsv)$/i.test(a.n)?'file-spreadsheet':'file-text')}<span>${esc(a.n)}</span><button class="btn ghost icon sm" data-do="noatt" data-i="${i}" aria-label="Remove ${esc(a.n)}">${icon('x')}</button></li>`).join(''));
  const tg=$('#stTag');if(tg)tg.textContent=sessMeta().tag;
  const sb=$('#siteB');if(sb){const u=kc(s.id).site;sb.hidden=!u;if(u)sb.href='https://'+u}
  $('#ed').hidden=!!s.done;$('#after').hidden=!s.done;{const w=$('#wrapB');if(w)w.hidden=!!s.done||!s.msgs.some(x=>x.role=='user'&&!x.hidden)}
  if(s.done){const ev=s.msgs.flatMap(x=>x.ev||[]);$('#after').innerHTML=`<div class="fin"><div><b>Saved to your notes.</b><p class="s mut">${ev.length?esc(ev.slice(-4).join('. '))+'.':'You find the three lines again under Progress.'}</p></div><button class="btn solid" data-do="leave">Close the session</button></div>`}
  if(near)f.scrollTop=f.scrollHeight;paintInfo()}
function paintInfo(){const m=sessMeta(),n=m.n,c=m.c,r=m.r;let h='';
  if(m.k){morph($('#sinfo'),roomPanel(m.k));return}
  if(n){const T=levelProgress().T;h=`<h2>${esc(n.boss?bossName(n):n.title)}</h2><div class="lvline">${lvBits(n,T)}<span class="s mut">${LNAME[lvl(n.id)]}</span></div><dl class="kv2"><div><dt>Do this</dt><dd>${esc(stop(n.mission))}</dd></div><div><dt>You pass when</dt><dd>${esc(stop(n.check))}</dd></div></dl>`}
  else if(c)h=`<h2>Ticket ${esc(c.id)}</h2><dl class="kv2"><div><dt>Product</dt><dd>${esc(c.prod)}</dd></div><div><dt>Station</dt><dd>${esc(BY[c.node]?BY[c.node].title:c.node)}</dd></div><div><dt>How it is marked</dt><dd>${MARKS.ticket}</dd></div></dl>`;
  else if(r)h=`<h2>${esc(r.kind)}</h2><dl class="kv2"><div><dt>You talk to</dt><dd>${esc(r.who)}</dd></div><div><dt>How it is marked</dt><dd>${MARKS.randori}</dd></div></dl>`;
  else{const ab=SES.mode=='kata'&&SES.id[0]=='T'?[['How it is marked',MARKS.ticket]]:ABOUT[SES.mode]||[];h=`<h2>${esc(m.title)}</h2>${ab.length?`<dl class="kv2">${ab.map(([a,b])=>`<div><dt>${a}</dt><dd>${b}</dd></div>`).join('')}</dl>`:''}`}
  h+=`<h3>Good to know</h3><ul class="plain s"><li>You can leave at any time. The session waits on Today.</li>${MODES[SES.mode].hint?'<li>A hint climbs one step at a time. The full answer comes after two real tries.</li>':''}${MODES[SES.mode].check?'<li>To prove a task, send a screenshot of your site.</li>':''}<li>“Wrap up” ends the session and saves three lines to your notes.</li></ul>`;
  morph($('#sinfo'),h)}

// ---------- answer forms: one tap or one box for each item in a list ----------
let FORM=null;
function listItems(text){const out=[];for(const l of clean(text).split('\n')){const m=l.match(/^\s*(\d{1,2})[.)]\s+(.+?)\s*$/);if(m)out.push({n:m[1],label:m[2].replace(/\*\*/g,'').replace(/`/g,'')})}return out.length>=2?out:[]}
function formSpec(m,i){const cs=SES.mode=='case',items=listItems(cs?parts(m.content,SES).filter(p=>!p.who).map(p=>p.t).join('\n'):m.content);if(!items.length)return null;
  const pk=(m.content.match(/\[\[pick ([^\]]+)\]\]/)||[])[1];const key=SES.sid+':'+i+':'+m.content.length;
  if(FORM&&FORM.key==key)return FORM;
  if(pk){const ch=pk.split('|').map(x=>x.trim()).filter(Boolean).slice(0,6);if(ch.length>=2)return FORM={key,kind:'pick',items,choices:ch,picks:[],notes:[],open:[],miss:[]}}
  if(/\[\[fill\]\]/.test(m.content))return FORM={key,kind:'fill',items,fills:[]};
  return cs?null:{key,kind:'offer',items}}
function formHtml(F){if(F.kind=='offer')return `<div class="aopen" data-k="form"><button class="btn sm" data-do="aopen">Answer item by item</button></div>`;
  let rows='';F.items.forEach((it,i)=>{
    if(F.kind=='pick')rows+=`<li class="arow ${F.miss[i]?'miss':''}" tabindex="0" data-row="${i}" data-k="a${i}"><span class="lab"><span class="mut tn">${esc(it.n)}</span> ${esc(it.label)}</span><span class="achips">${F.choices.map(c=>`<button type="button" class="chip" aria-pressed="${F.picks[i]==c}" data-do="pick" data-i="${i}" data-v="${esc(c)}">${esc(c)}</button>`).join('')}${F.open[i]?'':`<button type="button" class="btn ghost sm" data-do="anote" data-i="${i}">Add a reason</button>`}</span>${F.open[i]?`<textarea class="in anote" id="an${i}" rows="1" data-in="note" data-i="${i}" placeholder="Reason, if you like" aria-label="Reason for ${esc(it.label)}">${esc(F.notes[i]||'')}</textarea>`:''}</li>`;
    else rows+=`<li class="arow" data-row="${i}" data-k="a${i}"><label class="lab" for="af${i}"><span class="mut tn">${esc(it.n)}</span> ${esc(it.label)}</label><textarea class="in afill" id="af${i}" rows="1" data-in="fillin" data-i="${i}" placeholder="Your answer">${esc(F.fills[i]||'')}</textarea></li>`});
  const n=F.items.filter((_,i)=>F.kind=='pick'?F.picks[i]:(F.fills[i]||'').trim()).length;
  return `<form class="aform" id="aform" data-k="form"><p class="s mut">${F.kind=='pick'?'Tap one for each.'+(KEYS()?` Or press 1 to ${F.choices.length}.`:''):'A few words in each box.'+(KEYS()?' Enter goes to the next one.':'')}</p><ol>${rows}</ol><div class="afoot"><span class="s ${F.warn?'warn':'mut'}" id="acount" role="status">${F.warn||n+' of '+F.items.length+' answered'}</span><button class="btn solid" type="submit">Send answers</button></div></form>`}
DO.aopen=()=>{const l=SES.msgs[SES.msgs.length-1];FORM=Object.assign(formSpec(l,SES.msgs.length-1),{kind:'fill',fills:[]});paintSess(true);focusRow(0)};
DO.pick=d=>{if(!FORM)return;const i=+d.i;FORM.picks[i]=d.v;FORM.miss[i]=false;FORM.warn='';paintSess();if(!FORM.open[i])focusRow(i+1)};
DO.anote=d=>{if(!FORM)return;FORM.open[+d.i]=true;paintSess();const x=$('#an'+d.i);if(x)x.focus()};
DO.note=(d,el)=>{if(FORM)FORM.notes[+d.i]=el.value;fit(el)};
DO.fillin=(d,el)=>{if(!FORM)return;FORM.fills[+d.i]=el.value;FORM.warn='';fit(el);const n=FORM.items.filter((_,i)=>(FORM.fills[i]||'').trim()).length,c=$('#acount');if(c){c.textContent=n+' of '+FORM.items.length+' answered';c.className='s mut'}};
function focusRow(i){const r=document.querySelector(`.arow[data-row="${i}"]`);if(!r){const s=document.querySelector('#aform [type=submit]');if(s)s.focus();return}(r.querySelector('.afill')||r).focus({preventScroll:true});r.scrollIntoView({block:'nearest',behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'})}
$('#sess').addEventListener('submit',e=>{e.preventDefault();const F=FORM;if(!F||SES.busy)return;
  if(F.kind=='pick'){const miss=F.items.map((_,i)=>i).filter(i=>!F.picks[i]);F.miss=F.items.map((_,i)=>miss.includes(i));if(miss.length){F.warn='Answer every item first. '+miss.length+' left.';paintSess();focusRow(miss[0]);return}}
  else if(!F.items.some((_,i)=>(F.fills[i]||'').trim())){F.warn='Fill at least one box first.';paintSess();focusRow(0);return}
  const sep=l=>/[?.!:]$/.test(l)?' ':': ';
  const lines=F.items.map((it,i)=>F.kind=='pick'?`${it.n}. ${it.label}${sep(it.label)}${F.picks[i]}${(F.notes[i]||'').trim()?' ('+F.notes[i].trim()+')':''}`:`${it.n}. ${it.label}${sep(it.label)}${(F.fills[i]||'').trim()||'(skipped)'}`);
  FORM=null;ask(lines.join('\n'))});
$('#sess').addEventListener('keydown',e=>{const F=FORM,x=e.target;if(!F)return;
  if(x.matches('.afill,.anote')){if(e.key=='Enter'&&!e.shiftKey){e.preventDefault();focusRow(+x.dataset.i+1)}return}
  const r=x.closest('.arow');if(!r||F.kind!='pick')return;const i=+r.dataset.row;
  if(/^[1-9]$/.test(e.key)&&F.choices[+e.key-1]){e.preventDefault();DO.pick({i,v:F.choices[+e.key-1]})}
  else if(e.key=='ArrowDown'){e.preventDefault();focusRow(i+1)}else if(e.key=='ArrowUp'){e.preventDefault();focusRow(Math.max(0,i-1))}});

// ---------- voice typing ----------
let dict=null,micOn=false,dictReset=null,micSay=null;
const MIC={not_granted:'The mic is blocked for Dojo. Open this app’s Permissions menu and allow dictation. On a Mac, also open System Settings, Privacy and Security, Microphone, and turn on Claude.',
  dismissed:'You closed the mic question. Press the mic again and choose Allow.',
  unavailable:'Voice typing is not offered in this window. Open Dojo from Artifacts in the main Claude window. Or use your computer’s own dictation. On a Mac, press the Fn key twice, then speak.',
  nostart:'The mic did not start. If Claude asked to use it, choose Allow and press the mic again. If nothing asked, this window can’t take voice typing: use your computer’s own dictation.',
  rate_limited:'The mic is busy right now. Try again in a few seconds.',upstream_error:'The mic or the speech service failed. Check that your mic works, then try again.',
  time_limit:'Stopped after 60 minutes. Press the mic to go on.',hidden:'Stopped because the window was hidden. Press the mic to go on.'};
const micNote=m=>{const e=$('#micNote');if(e){e.textContent=m||'';e.hidden=!m}};
DO.mic=()=>{if(micSay)micSay();else{micNote(matchMedia('(pointer:coarse)').matches?'Tap the mic key on your keyboard to talk. Your words go into the answer box.':MIC.unavailable);$('#inp').focus()}};
function startMic(d){dict=d;let st='idle',base='',tm=0,wd=0;const inp=()=>$('#inp');
  const join=(a,b)=>a?(/\s$/.test(a)||/^\s/.test(b)?a+b:a+' '+b):b.replace(/^\s+/,'');
  const draw=()=>{micOn=st=='listening';const m=$('#mic');if(!m)return;m.classList.toggle('on',micOn);m.setAttribute('aria-pressed',micOn);m.setAttribute('aria-label',micOn?'Stop voice typing':'Voice typing')};
  dictReset=()=>{base='';micNote('');if(st!='idle')dict.stop().catch(()=>{})};
  dict.onPartial(({text})=>{if(inp())setDraft(text?join(base,text):base)});
  dict.onFinal(({text})=>{base=join(base,text);if(inp())setDraft(base)});
  dict.onState(({state,reason})=>{st=state;draw();clearTimeout(tm);if(state=='listening')clearTimeout(wd);
    if(state=='starting')tm=setTimeout(()=>{if(st=='starting')micNote('Waiting for the mic. Look for a Claude question that asks to use it, and choose Allow.')},5000);
    else if(state=='listening')micNote('Listening. Speak, then press the mic to stop.');
    else if(state=='idle'){if(inp())setDraft(base);micNote(MIC[reason]||'');if(reason=='unavailable')micSay=null}});
  micSay=()=>{if(st!='idle'){clearTimeout(wd);dict.stop().catch(()=>{});return}
    base=inp().value;micNote('Starting the mic');
    dict.start().then(()=>clearTimeout(wd)).catch(e=>{clearTimeout(wd);const c=e&&e.code;if(c=='stopped')return;micNote(MIC[c]||MIC.upstream_error);if(c=='unavailable')micSay=null});
    clearTimeout(wd);wd=setTimeout(()=>{if(st!='listening'){dict.stop().catch(()=>{});st='idle';draw();micNote(MIC.nostart)}},8000)};
  $('#sess').addEventListener('input',e=>{if(e.target.id=='inp'&&st=='idle')base=e.target.value})}
