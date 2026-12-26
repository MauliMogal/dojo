// ---------- the client room: the talk on the left, the client's steps, pack, messages and notes beside it ----------
let RT='steps'; // the open tab of the side panel
const caseSid=id=>'c-'+id;
function openRoom(id,say){const c=CC(id);if(!c)return;closeDlg();closePal();if(cstat(c)=='lock'){go('client-'+slug(id));return}
  const sid=caseSid(id);
  if(SES&&SES.sid==sid){if(say&&!SES.busy)ask(say);return}
  if(!isGrading(c)&&cstat(c)!='done'){const r=K.cases[id];if(!r||r.status!='active'||K.current!=id){kcw(id).status='active';K.current=id;saveCourse()}}
  {const x=beltInfo(c.belt);if(x.rec.grading=='failed'&&tryTwo(x)===c&&x.rec.again!=id){K.belts[c.belt].again=id;saveCourse()}} // from now on this client is the second try
  if(RUN[sid])SES=RUN[sid];
  else if(LIVE[sid]){const r=LIVE[sid];SES={sid,mode:'case',id,started:r.started,msgs:copy(r.msgs||[])};for(const k of KEEP)if(r[k]!=null)SES[k]=copy(r[k]);cutOff(SES)}
  else SES={sid,mode:'case',id,msgs:[],started:Date.now(),fresh:true};
  RT=SES.msgs.length?'steps':'pack';enterRoom();
  const begun=Object.keys(kc(id).ms||{}).length>0;
  if(say&&!SES.busy)ask(say);
  else if(!SES.msgs.length)ask(isGrading(c)?'I am ready. Start the grading.':begun?'We go on with '+id+' in this chat. Tell me in three lines where we are, then the next step.':'Start '+id+'.',{hiddenUser:true})}
// a reply that was cut off when the window closed can be asked again
function cutOff(s){const l=s.msgs[s.msgs.length-1];if(l&&l.role=='assistant'&&!l.content){l.content='This reply was cut off. Your answer is still here.';l.err=true}}
function enterRoom(){const s=SES,l=s.msgs[s.msgs.length-1];s.away=!!(l&&l.at&&Date.now()-l.at>216e5);clockIn(s);showSession();
  loadBook(s.id).then(()=>{if(SES===s)paintSess()}).catch(()=>{})}
DO.room=d=>openRoom(d.id,d.m?'Check my site for '+d.m+'.':d.fix?'I want to repair the critical failure. What do I have to show you?':'');
DO.rt=d=>{RT=d.v;paintInfo();$('#sinfo').scrollTop=0};
DO.older=async()=>{const s=SES;if(!s)return;const n=(s.oldAt??s.arch??0)-1;if(n<0)return;
  try{const r=await db.doc(BASE+'/talk/items/'+s.id+'-'+n).get(),f=$('#feed'),was=f.scrollHeight-f.scrollTop;if(r.exists)s.old=(r.data().msgs||[]).map(copy).concat(s.old||[]);s.oldAt=n;if(SES===s){paintSess();f.scrollTop=f.scrollHeight-was}}
  catch(e){toast('The earlier messages did not load. Try again.')}};

function roomPanel(c){const r=kc(c.id),s=cstat(c),g=isGrading(c),mail=openMail(c.id);const T=[...(g?[]:[['steps','Steps']]),['pack','Pack'],['mail','Messages',mail],['notes','Notes']];if(!T.some(x=>x[0]==RT))RT=T[0][0];
  const body=RT=='pack'?`${(c.files||[]).length?`<h2 class="sech">Files from the client</h2>${filesHtml(c)}`:''}${PACKS[c.id]&&PACKS[c.id].length>3?`<article class="doc small">${packHtml(PACKS[c.id],c)}</article>`:PACKS[c.id]=='!'?`<p class="mut">The client pack did not load. <button class="link" data-do="repack" data-id="${c.id}">Try again</button></p>`:SKEL}`
    :RT=='mail'?((r.inbox||[]).length?cMail(c,r):'<p class="mut">Nothing yet. When the client writes to you, the message stays here until it is handled.</p>')
    :RT=='notes'?`${noteBox(c)}<div class="acts"><button class="btn sm" data-do="baskets" data-c="${c.id}">Add the three baskets</button><button class="btn sm" data-do="notesend" data-c="${c.id}">Send to Sensei</button></div>`
    :`${cSteps(c,r,s)}${siteBox(c,r,s)}<p class="s mut">The time you spend here goes to your hours when you leave.</p>`;
  if(RT=='pack'&&!PACKS[c.id])loadPack(c.id);
  return `<div class="rtabs" role="group" aria-label="About this client">${T.map(([v,t,n])=>`<button type="button" data-do="rt" data-v="${v}" aria-pressed="${RT==v}">${t}${n?`<span class="badge amber">${n}</span>`:''}</button>`).join('')}<button class="btn ghost icon sm rx" data-do="info" aria-label="Close">${icon('x')}</button></div><div class="rbody" data-k="rb-${RT}">${body}</div>`}
// the plate, when the client is live or the belt is earned: the end of the road, seen once in the talk
function liveCard(c){const r=kc(c.id),g=isGrading(c),x=beltInfo(c.belt),two=!g&&x.rec.by==c.id;if(g?!x.rec.grading||x.rec.redo||x.rec.by:!r.score)return'';
  const n=heroCase(),t=g?x.rec.score:r.score.total,ok=g||two?x.earned:!r.score.critical,crit=!g&&r.score.critical&&!two;
  return `<div class="livec" data-k="live">${plate(c,'show')}<div><h2>${g||two?ok?esc(c.belt)+' Belt earned':'Not passed yet':ok?esc(c.name)+' is live':'Live, with a critical failure'}</h2><p class="mut tn">${esc(t)} of 100${ok?two?', on the second try.':'':g||two?'. You pass with 75 or more.':'. Repair it, and the score counts without the cap.'}</p><div class="acts">${crit?`<button class="btn sm solid" data-do="room" data-id="${esc(c.id)}" data-fix="1">Repair it now</button>`:''}<button class="btn sm" data-do="go" data-to="belts">See the wall</button>${n.id!=c.id?`<button class="btn sm" data-do="go" data-to="client-${slug(n.id)}">${tryTwo(beltInfo(n.belt))===n?'Second try':'Next'}: ${esc(clientName(n))}</button>`:''}</div></div></div>`}
DO.notesend=d=>{const t=noteOf(d.c).trim();if(!t){toast('Write something first.');const j=$('.jot');if(j)j.focus();return}openRoom(d.c,'My notes on '+clientName(CC(d.c))+':\n\n'+t.slice(0,8000))};
// a fresh talk for this client: the old one moves away, everything you reached stays
DO.newtalk=d=>dialog(dlgHead('Start a new chat with this client?')+`<div class="db"><p>Your milestones, checks, messages, notes and hours stay. Sensei keeps its own notes too. Only the talk starts fresh.</p></div><div class="df"><button class="btn" data-do="close">Keep this chat</button><button class="btn solid" data-do="newtalkyes" data-id="${esc(d.id)}">Start a new chat</button></div>`,'.df [data-do=close]');
DO.newtalkyes=d=>{closeDlg();const r=LIVE[caseSid(d.id)];if(!r)return;const old=copy(r);r.msgs=[];r.sumTo=0;r.updated=Date.now();if(!r.mem&&!r.sum)endLive(r.sid);else{r.msgs=[{role:'user',content:'We start a fresh chat for this client. Go on from what is saved. Tell me in three lines where we are, then the next step.',hidden:true,at:Date.now()},{role:'assistant',content:'A fresh chat. Press Try again and I tell you where we are.',err:true}];putLive(r);paint()}
  toast('The chat is empty again.','Undo',()=>{putLive(Object.assign(old,{updated:Date.now()}));paint()})};

// ---------- files: screenshots go to Sensei as pictures, exports as text ----------
const CUT=40000;
const cutText=t=>t.length>CUT?t.slice(0,CUT)+'\n(cut here: the file is longer)':t;
async function takeFiles(list){for(const f of [...list].slice(0,10)){if(!SES)return;const n=f.name||'Screenshot';
  try{if(/^image\//.test(f.type)){if(ATT.filter(a=>a.b).length>=4){toast('Four screenshots at a time. Send these first.');break}ATT.push({n,b:f,u:URL.createObjectURL(f)})}
    else if(/\.xlsx$/i.test(n))ATT.push({n,t:cutText(await sheetText(await f.arrayBuffer()))});
    else if(/\.(csv|tsv|txt|md|json|log)$/i.test(n)||/^text\/(plain|csv)/.test(f.type))ATT.push({n,t:cutText(await f.text())});
    else toast(n+': send a screenshot, or an Excel, CSV or text file.')}
  catch(e){toast(n+' could not be read. Save it as CSV, or send a screenshot.')}}
  if(SES){paintSess();if(KEYS())$('#inp').focus()}}
{const s=$('#sess');let deep=0;const has=e=>[...(e.dataTransfer||{}).types||[]].includes('Files');
  s.addEventListener('dragenter',e=>{if(has(e)){deep++;s.classList.add('drop')}});s.addEventListener('dragleave',e=>{if(has(e)&&--deep<1){deep=0;s.classList.remove('drop')}});
  s.addEventListener('dragover',e=>{if(has(e))e.preventDefault()});s.addEventListener('drop',e=>{if(!has(e))return;e.preventDefault();deep=0;s.classList.remove('drop');takeFiles(e.dataTransfer.files)})}

// An Excel file is a zip of XML files. This reads the cells of every sheet, dates included, as rows with tabs.
async function unzip(buf){const v=new DataView(buf),u=new Uint8Array(buf),td=new TextDecoder(),F={};let e=buf.byteLength-22;while(e>=0&&v.getUint32(e,true)!=0x06054b50)e--;if(e<0)throw new Error('not a zip');
  for(let n=v.getUint16(e+10,true),o=v.getUint32(e+16,true);n--;){const nl=v.getUint16(o+28,true),lo=v.getUint32(o+42,true),at=lo+30+v.getUint16(lo+26,true)+v.getUint16(lo+28,true);F[td.decode(u.subarray(o+46,o+46+nl))]={m:v.getUint16(o+10,true),d:u.slice(at,at+v.getUint32(o+20,true))};o+=46+nl+v.getUint16(o+30,true)+v.getUint16(o+32,true)}
  return async n=>{const f=F[n];if(!f)return null;const t=f.m?await new Response(new Blob([f.d]).stream().pipeThrough(new DecompressionStream('deflate-raw'))).text():td.decode(f.d);return new DOMParser().parseFromString(t,'application/xml')}}
async function sheetText(buf){const get=await unzip(buf),all=(d,t)=>d?[...d.getElementsByTagNameNS('*',t)]:[],wb=await get('xl/workbook.xml'),rel=await get('xl/_rels/workbook.xml.rels'),st=await get('xl/styles.xml');if(!wb)throw new Error('no workbook');
  const strs=all(await get('xl/sharedStrings.xml'),'si').map(x=>all(x,'t').map(t=>t.textContent).join(''));
  const own=new Map(all(st,'numFmt').map(x=>[+x.getAttribute('numFmtId'),x.getAttribute('formatCode')||''])),xfs=all(all(st,'cellXfs')[0],'xf').map(x=>+x.getAttribute('numFmtId')||0),kind=i=>{const f=xfs[i]||0,c=(own.get(f)||'').replace(/"[^"]*"|\[(?![hms]+\])[^\]]*\]/gi,'');return f>=18&&f<=21||f>=45&&f<=47||/[hs]/i.test(c)&&!/[yd]/i.test(c)?'time':f>=14&&f<=22||/[ymd]/i.test(c)?'date':''},
    hms=v=>{const s=Math.round(v*86400);return[s/3600,s/60%60,s%60].map(x=>pad(Math.floor(x))).join(':')};
  const col=r=>[...(r||'').replace(/\d+/g,'')].reduce((n,c)=>n*26+c.charCodeAt(0)-64,0)-1,out=[];
  for(const s of all(wb,'sheet').slice(0,6)){const id=[...s.attributes].find(a=>a.localName=='id'&&a.name!='sheetId'),t=(all(rel,'Relationship').find(x=>id&&x.getAttribute('Id')==id.value)||{getAttribute:()=>''}).getAttribute('Target')||'';
    const d=await get(t[0]=='/'?t.slice(1):'xl/'+t);if(!d)continue;const rows=[];
    for(const r of all(d,'row').slice(0,1500)){const c=[];for(const x of all(r,'c')){const k=x.getAttribute('t'),v=(all(x,'v')[0]||{}).textContent;let y=k=='s'?strs[+v]||'':k=='inlineStr'?all(x,'t').map(q=>q.textContent).join(''):v??'';
        const f=v&&!k?kind(+x.getAttribute('s')):'';if(f=='time')y=hms(+v);else if(f)y=new Date(Math.round((+v-25569)*864e5)).toISOString().replace('T',' ').replace(/ 00:00:00.*|\.\d+Z$/,'');const i=col(x.getAttribute('r'));c[i<0?c.length:i]=String(y).replace(/[\t\n]+/g,' ')}
      const line=Array.from(c,q=>q??'').join('\t').trimEnd();if(line)rows.push(line)}
    out.push((all(wb,'sheet').length>1?'Sheet '+s.getAttribute('name')+'\n':'')+rows.join('\n'))}
  return out.join('\n\n')}
