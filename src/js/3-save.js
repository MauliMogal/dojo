// ---------- saving ----------
// A Learn chat and this app write the same two documents, and the store keeps the last writer.
// So every save reads the newest copy first and merges: b = the last shared copy, l = this device, r = the store.
let db=null,loaded=false,BASE='dojo';
const cj=o=>JSON.stringify(o===undefined?null:o,(k,v)=>v&&typeof v=='object'&&!Array.isArray(v)?Object.keys(v).sort().reduce((a,x)=>(a[x]=v[x],a),{}):v);
const eq=(a,b)=>cj(a)===cj(b);
const isO=x=>!!x&&typeof x=='object'&&!Array.isArray(x);
const copy=o=>JSON.parse(JSON.stringify(o));
const UTF=new TextEncoder(),bytes=o=>UTF.encode(typeof o=='string'?o:JSON.stringify(o)).length;
function merge3(b,l,r,key){
  if(eq(l,b)||eq(l,r))return r;if(eq(r,b))return l;
  if(key=='score'&&isO(l)&&isO(r))return(r.d||'')>(l.d||'')?r:l; // one score, never a mix of two
  if(isO(l)&&isO(r)){const B=isO(b)?b:{},o={};
    for(const k of new Set([...Object.keys(r),...Object.keys(l)])){const inB=k in B,inL=k in l,inR=k in r;
      if(inL&&inR)o[k]=merge3(B[k],l[k],r[k],k);
      else if(inR){if(!inB||!eq(r[k],B[k]))o[k]=r[k]}
      else if(!inB||!eq(l[k],B[k]))o[k]=l[k]}
    return o}
  if(Array.isArray(l)&&Array.isArray(r)){const B=Array.isArray(b)?b:[];
    if(key=='areas')return r;
    if(key=='inbox'&&l.length>=B.length&&r.length>=B.length){const o=B.map((x,i)=>merge3(x,l[i],r[i]));const ex=r.slice(B.length);return o.concat(ex,l.slice(B.length).filter(x=>!ex.some(y=>eq(x,y))))}
    const cnt=a=>{const m=new Map();for(const x of a){const c=cj(x);m.set(c,(m.get(c)||0)+1)}return m};
    const cb=cnt(B),cl=cnt(l);const gone=new Map();for(const [c,n] of cb){const d=n-(cl.get(c)||0);if(d>0)gone.set(c,d)}
    const out=r.filter(x=>{const c=cj(x),g=gone.get(c)||0;if(g>0){gone.set(c,g-1);return false}return true});
    const have=cnt(out);const seen=new Map();for(const x of l){const c=cj(x),n=(seen.get(c)||0)+1;seen.set(c,n);if(n>(cb.get(c)||0)&&n>(have.get(c)||0))out.push(x)}
    if(key=='days')out.sort();
    if(key=='hours'||key=='log')out.sort((x,y)=>x.d<y.d?-1:x.d>y.d?1:0);
    if(key=='kata'||key=='randori'){const m=new Map();for(const x of out)m.set(x.d,x);return[...m.values()].sort((x,y)=>x.d<y.d?-1:1)}
    return out}
  if(key=='xp'&&typeof b=='number')return Math.max(0,r+l-b);
  if(key=='xp'||key=='game'||key=='rev'||key=='l')return Math.max(+l||0,+r||0);
  if(key=='status'&&(l=='done'||r=='done'))return'done';
  return l}

// One shared document. path() is its place in the store, key its name in this browser.
function shared(path,key,cur,take){let base=null,first0=null,early=false,run=false,again=false,t=null,isLive=false,uns=null;
  const body=o=>{const c=copy(o);delete c.rev;delete c.at;return c};
  const same=(a,b)=>eq(body(a),body(b));
  const keep=r=>{base=copy(r);store.set(key+'-base',base)};
  // take in a copy from the store. Returns true when this device still has something the store doesn't.
  const pull=r=>{const l=cur();let n;
    const b0=base||(early?first0:null); // early: something was clicked before the store answered
    if(b0)n=merge3(body(b0),body(l),body(r));
    else n=(l.rev||0)>(r.rev||0)?merge3(null,body(l),body(r)):body(r);
    keep(r);const mine=!same(n,r);
    if(!same(n,l)||(l.rev||0)<(r.rev||0))take(Object.assign(n,{rev:Math.max(l.rev||0,r.rev||0)+(mine?1:0),at:mine?new Date().toISOString():r.at}));
    return mine};
  async function write(){
    if(!db||!isLive)return;if(run){again=true;return}run=true;setSync('Saving',true);
    try{do{again=false;
      const s=await db.doc(path()).get();if(s.metadata&&s.metadata.fromCache)throw new Error('offline');
      if(s.exists)pull(copy(s.data()));
      const o=copy(cur());if(s.exists&&same(o,s.data()))continue;
      if(s.exists)o.rev=Math.max(o.rev||0,(s.data().rev||0)+1);
      await db.doc(path()).set(o);keep(o)}while(again);
      saved(key)}
    catch(e){notYet(key);clearTimeout(t);t=setTimeout(write,8000)}
    run=false}
  return{
    push(){if(!db){setSync('Saved in this browser only',false);return}if(!isLive){early=true;setSync('Your change waits until the save file loads',false);return}setSync('Saving',true);clearTimeout(t);t=setTimeout(write,400)},
    now(){clearTimeout(t);return write()},
    get live(){return isLive},
    // first read, then listen. ok() runs once, when the store has really answered.
    start(ok){base=store.get(key+'-base');if(!base)first0=copy(cur());const on=(s,first)=>{const cached=s.metadata&&s.metadata.fromCache;if(s.metadata&&s.metadata.hasPendingWrites)return;
        if(cached){if(!isLive&&s.exists&&(s.data().rev||0)>(cur().rev||0))take(copy(s.data()));return}
        const was=isLive;isLive=true;let mine=false;
        if(s.exists){const r=copy(s.data()),news=!base||!eq(r,base);if(news||!was)mine=pull(r);if(was&&news&&!first&&!mine&&!run)setSync('Updated from another window',true)}
        else mine=(cur().rev||0)>0;
        if(!was)ok(s.exists);if(mine)this.push();else if(!was)saved(key)};
      const p=db.doc(path()).get().then(s=>on(s,true));
      if(!uns)uns=db.doc(path()).onSnapshot(s=>on(s,false),()=>{uns=null;setSync('Connection lost. Reload to go on',false)});
      return p}}}

let SYNC={t:'Loading',ok:false};
function setSync(t,ok){if(SYNC.t==t&&SYNC.ok==!!ok)return;SYNC={t,ok:!!ok};paintSync()}
// Many documents, one light: it says Saved only when none of them waits any more
const WAITS=new Set(),saved=k=>{WAITS.delete(k);if(WAITS.size)notYet();else setSync('Saved',true)};
function notYet(k){if(k)WAITS.add(k);setSync(VIEWONLY?'Not saved: you can only view':'Not saved yet. Trying again',false)}

// the Library: stations, tickets, XP
function save(){S.rev=(S.rev||0)+1;S.at=new Date().toISOString();store.set('dojo-state',S);DS.push();paint()}
function adoptCustom(){(S.custom||[]).forEach(n=>{if(!BY[n.id]){NODES.push(n);BY[n.id]=n}})}
function adopt(remote){S=Object.assign(blank(),copy(remote));adoptCustom();store.set('dojo-state',S);paint()}
// the course: clients, belts, hours, kata, randori
// The store takes documents up to 256 KB. Before that, the messages of finished clients get shorter, oldest first: the talk keeps them whole
function slim(k){if(bytes(k)<150000)return;
  const L=Object.values(k.cases).filter(r=>r.score&&(r.inbox||[]).length).sort((a,b)=>(a.score.d||'')<(b.score.d||'')?-1:1);
  for(const max of [160,50])for(const r of L){for(const x of r.inbox)if(String(x.t).length>max+20)x.t=x.t.slice(0,max).trimEnd()+'…';if(bytes(k)<130000)return}
  for(const r of L){if(bytes(k)<220000)return;r.inbox=[]}}
function saveCourse(){slim(K);K.rev=(K.rev||0)+1;K.at=new Date().toISOString();store.set('dojo-course',K);DC.push();sendCard();paint()}
function adoptCourse(r){const old=K;K=Object.assign(blankCourse(),copy(r));slim(K);store.set('dojo-course',K);if(told&&CR)tellNews(old,K);paint();seeBelts()}
const DS=shared(()=>BASE+'/state','dojo-state',()=>S,adopt),DC=shared(()=>BASE+'/course','dojo-course',()=>K,adoptCourse);

// Sensei changed something in a chat: say what, once. Not on the first load, when everything is new.
let told=false;
function tellNews(a,b){
  for(const [id,r] of Object.entries(b.cases)){const o=a.cases[id]||{},c=CC(id);if(!c)continue;const see=['See it',()=>go('client-'+id.toLowerCase())],read=['Read it',()=>go('client-'+id.toLowerCase()+'-messages')];
    if(r.score&&!o.score){toast(clientName(c)+' is live. '+r.score.total+' out of 100.',...see);return}
    const n=(r.inbox||[]).length-(o.inbox||[]).length;if(n>0&&(r.inbox||[]).length){const m=r.inbox[r.inbox.length-1];if(!m.done){toast((m.from||'Your client')+' sent you a message.',...read);return}}
    const m=Object.keys(r.ms||{}).find(x=>!(o.ms||{})[x]);if(m){const ms=(c.ms||[]).find(x=>x.id==m);if(ms){toast('Milestone done: '+ms.t+'.',...see);return}}}
}

// ---------- open sessions: saved while you talk, so you can stop at any time ----------
let LIVE={},liveT={},liveUnsub=null;
const keepLive=()=>store.set('dojo-live',LIVE);
// Texts of files stay with the last three messages that had one, until the client is scored. Pictures are never saved, only their names.
function packMsgs(L,keep=3){return L.slice().reverse().map(m=>{const fs=(m.files||[]).length?m.files:null,k=fs&&fs.some(f=>f.t)&&keep-->0;
  return{role:m.role,content:String(m.content||'').slice(0,12000),hidden:!!m.hidden,err:!!m.err,...(m.cut?{cut:true}:{}),...(m.img?{img:true}:{}),...(m.at?{at:m.at}:{}),...(m.ev&&m.ev.length?{ev:m.ev}:{}),...(fs?{files:fs.map(f=>f.i?{n:f.n,i:1}:k&&f.t?{n:f.n,t:f.t.slice(0,20000)}:{n:f.n})}:{})}}).reverse()}
// what a client's chat carries beside the messages: Sensei's notes, its short memory, the clock, the number of archived parts
const KEEP=['mem','sum','sumTo','arch','work','last','spent'];
function packLive(s){const m=sessMeta(s),cs=s.mode=='case',x={};for(const k of KEEP)if(cs&&s[k]!=null)x[k]=s[k];return{sid:s.sid,mode:s.mode,id:s.id||null,ids:s.ids||null,started:s.started||Date.now(),updated:Date.now(),title:m.title,tag:String(m.tag||''),...x,msgs:packMsgs(cs?s.msgs:s.msgs.slice(-150),cs&&(kc(s.id).score||0).critical===false?0:3)}}
function fitLive(rec){while(rec.msgs.length>6&&bytes(rec)>190000){const n=Math.ceil(rec.msgs.length/8);rec.msgs.splice(0,n);if(rec.sumTo)rec.sumTo=Math.max(0,rec.sumTo-n)}return rec}
const putLive=r=>{LIVE[r.sid]=r;keepLive();if(db&&loaded)db.doc(BASE+'/live/items/'+r.sid).set(copy(r)).catch(()=>{})};
function saveLive(s,now){if(!s||s.done||!s.sid)return;
  const rec=fitLive(packLive(s));LIVE[s.sid]=rec;keepLive();if(!SES)paint();
  if(!db||!loaded)return;clearTimeout(liveT[s.sid]);
  const put=async()=>{const at=db.doc(BASE+'/live/items/'+s.sid);
    try{if(s.fresh){const g=await at.get(),r=g.exists&&g.data();if(r&&r.started!=s.started&&(r.msgs||[]).length){s.msgs=copy(r.msgs).concat(s.msgs);for(const k of KEEP)if(r[k]!=null&&s[k]==null)s[k]=copy(r[k]);LIVE[s.sid]=fitLive(packLive(s));keepLive();if(SES===s)paintSess()}s.fresh=false} // a talk from another device that had not loaded yet: keep both
      const o=LIVE[s.sid];if(o)await at.set(o);if(WAITS.has(s.sid))saved(s.sid)}
    catch(e){notYet(s.sid);clearTimeout(liveT[s.sid]);if(!VIEWONLY)liveT[s.sid]=setTimeout(put,8000)}};
  if(now)put();else liveT[s.sid]=setTimeout(put,800)}
function endLive(sid){clearTimeout(liveT[sid]);if(WAITS.has(sid))saved(sid);const rec=LIVE[sid];delete LIVE[sid];keepLive();paint();if(db&&loaded)db.doc(BASE+'/live/items/'+sid).delete().catch(()=>{});return rec}
const answered=r=>(r.msgs||[]).some(m=>m.role=='user'&&!m.hidden);
// the same client open on two screens: the talk that moved on last shows on both
function adoptTalk(r){const s=SES,l=LIVE[r.sid];if(r.mode!='case'||s.busy||!l||(r.updated||0)<=(l.updated||0))return;LIVE[r.sid]=r;keepLive();s.msgs=copy(r.msgs||[]);for(const k of KEEP)if(r[k]!=null&&k!='last')s[k]=copy(r[k]);paintSess()}
function mergeLive(docs,full){let ch=false;const seen=new Set();
  for(const r of docs){if(!r||!r.sid)continue;seen.add(r.sid);if(SES&&SES.sid==r.sid){adoptTalk(r);continue}const l=LIVE[r.sid];if(!l||(r.updated||0)>(l.updated||0)){LIVE[r.sid]=r;ch=true}}
  if(full)for(const sid of Object.keys(LIVE))if(!seen.has(sid)&&!(SES&&SES.sid==sid)&&LIVE[sid].synced){delete LIVE[sid];ch=true}
  for(const sid of seen)if(LIVE[sid])LIVE[sid].synced=true;
  if(ch){keepLive();paint()}}
async function loadLive(){if(!db)return;const at=BASE+'/live/items';
  try{const qs=await db.collection(at).get();const docs=(qs.docs||[]).map(d=>d.data());const fromCache=qs.metadata&&qs.metadata.fromCache;
    const remote=new Set(docs.map(r=>r&&r.sid));
    mergeLive(docs,!fromCache);
    if(!fromCache)for(const r of Object.values(LIVE))if(!remote.has(r.sid)&&!r.synced){db.doc(at+'/'+r.sid).set(r).then(()=>{if(LIVE[r.sid])LIVE[r.sid].synced=true;keepLive()}).catch(()=>{})}
    for(const r of Object.values(LIVE))if(r.mode!='case'&&!answered(r)&&!(SES&&SES.sid==r.sid)&&Date.now()-(r.updated||0)>1728e5)endLive(r.sid); // opened, never answered, two days old
    clockSweep();
    if(!liveUnsub)liveUnsub=db.collection(at).onSnapshot(q=>{mergeLive((q.docs||[]).map(d=>d.data()),!(q.metadata&&q.metadata.fromCache))},()=>{});
  }catch(e){}}

// ---------- your notes on a client ----------
// One small document each, next to the save file and not in it: Sensei writes that file back whole after every step.
let NOTES={},noteT={};
const noteOf=id=>(NOTES[id]||{}).t||'';
function setNote(id,t){NOTES[id]={t:String(t).slice(0,20000),at:Date.now()};store.set('dojo-notes',NOTES);if(db&&loaded)setSync('Saving',true);clearTimeout(noteT[id]);noteT[id]=setTimeout(()=>pushNote(id),700)}
async function pushNote(id){delete noteT[id];if(!db||!loaded)return;const n=NOTES[id];
  try{await db.doc(BASE+'/notes/items/'+id).set(copy(n));saved('note-'+id)}catch(e){notYet('note-'+id);if(!noteT[id])noteT[id]=setTimeout(()=>pushNote(id),8000)}}
function takeNotes(q){let ch=false;for(const d of q.docs||[]){const r=d.data(),l=NOTES[d.id];if(!r||typeof r.t!='string'||noteT[d.id])continue;if(!l||(r.at||0)>(l.at||0)){NOTES[d.id]={t:r.t,at:r.at||0};ch=true}}if(ch){store.set('dojo-notes',NOTES);paint()}}
async function loadNotes(){if(!db)return;const at=BASE+'/notes/items';
  try{const q=await db.collection(at).get();takeNotes(q);if(!(q.metadata&&q.metadata.fromCache)){const far=new Map((q.docs||[]).map(d=>[d.id,(d.data()||{}).at||0]));for(const [id,n] of Object.entries(NOTES))if((n.at||0)>(far.get(id)??-1)&&(n.t||far.has(id)))pushNote(id)}
    db.collection(at).onSnapshot(takeNotes,()=>{})}catch(e){}}

// ---------- you: name, photo, your Learn project, your practice site ----------
let PROF={name:'',photo:null};
function saveProfile(){store.set('dojo-profile',PROF);if(db&&loaded)db.doc(BASE+'/profile').set(copy(PROF)).catch(()=>VIEWONLY||toast('Your settings are not saved yet. Try again in a minute.'));sendCard();paint()}
async function loadProfile(){try{const p=await db.doc(BASE+'/profile').get();if(p.exists){PROF=Object.assign({name:'',photo:null},p.data());store.set('dojo-profile',PROF);paint()}}catch(e){}}

// ---------- backup and restore ----------
// The backup is a page you can read, with one line at the end that the app can read.
const SAVELINE='DOJO-SAVE ';
function restoreAll(txt){const i=txt.lastIndexOf(SAVELINE);if(i<0)return false;let d;try{d=JSON.parse(txt.slice(i+SAVELINE.length).split('\n')[0])}catch(e){return false}
  if(!isO(d)||!isO(d.state)||!isO(d.course))return false;
  const bare=o=>{const c=copy(o);delete c.rev;delete c.at;return c},add=(mine,theirs,full)=>Object.assign(full,merge3(null,bare(mine),Object.assign(bare(full),bare(theirs))));
  const s=add(S,d.state,blank()),k=add(K,d.course,blankCourse());if(!isO(s.nodes)||!isO(k.cases))return false;
  s.rev=S.rev;k.rev=K.rev;if(!Object.keys(K.cases).length&&d.course.current)k.current=d.course.current;S=s;K=k;adoptCustom();
  if(isO(d.notes))for(const [id,n] of Object.entries(d.notes)){const t=n&&typeof n.t=='string'?n.t.trim():'',l=noteOf(id).trim();if(t&&CC(id)&&!l.includes(t))setNote(id,t.includes(l)?t:l+'\n\n'+t)}
  if(isO(d.weeks))for(const [id,x] of Object.entries(d.weeks))if(isO(x)&&x.id==id&&/^[a-z0-9]+$/.test(id)&&(!WK[id]||(x.at||0)>(WK[id].at||0)))putWeek(copy(x),true);
  if(isO(d.profile))for(const [x,v] of Object.entries(d.profile))if(x!='photo'&&!PROF[x])PROF[x]=v;
  saveProfile();save();saveCourse();return true}
function importProgress(txt){let n=0;
  for(const m of txt.matchAll(/^\s*([A-Z]{2,4}-\d{2})\s*:\s*(\d)/gm)){const id=m[1];if(!BY[id])continue;const o=S.nodes[id]||(S.nodes[id]={l:0});const cl=Math.min(+m[2],cap(BY[id]));if(cl>o.l){o.l=cl;if(cl>=2&&!o.due){o.due=addDays(1);o.iv=0}if(cl>=3&&!o.pAt)o.pAt=today()}n++}
  const xp=txt.match(/XP:\s*([\d,]+)/);if(xp){const v=+xp[1].replace(/,/g,'');if(v>S.xp)S.xp=v}
  const gl=txt.match(/Game level:\s*L(\d)/i);if(gl&&+gl[1]>S.game)S.game=+gl[1];
  for(const m of txt.matchAll(/\b(C\d{2,3})\b[^\n]*?\b(\d{1,2})\s*\/\s*10/g)){if(BYC[m[1]]&&!S.cases[m[1]]){const s=+m[2];S.cases[m[1]]={s,r:0,d:today(),due:addDays(s>=8?7:1)}}}
  return n}
function exportProgress(){const L=['# PROGRESS (copy of the Dojo app save file)','Updated: '+today(),'Game level: L'+S.game+' '+LVL[Math.min(S.game,5)].n,'Rank: '+rank()+' | XP: '+S.xp+' | Streak: '+streak()+' days'];
  if(CR){L.push('','## Clients (current: '+K.current+', hours logged: '+hrs(K.hours)+')');for(const [k,v] of Object.entries(K.cases))L.push(k+': '+(v.status||'')+(v.score?', score '+v.score.total:'')+', milestones '+Object.keys(v.ms||{}).join(' '));for(const [k,v] of Object.entries(K.belts))L.push(k+' Belt: '+(v.grading||'')+(v.score!=null?' '+v.score:''))}
  L.push('','## Node levels (0 Unseen, 1 Introduced, 2 Practiced, 3 Proven, 4 Mastered)');
  for(const n of NODES){const o=S.nodes[n.id];L.push(n.id+': '+(o?o.l:0)+(o&&o.due?' | next review '+o.due:''))}
  L.push('','## Cases');for(const [k,v] of Object.entries(S.cases))L.push(k+': '+v.s+'/10, rung '+v.r+', '+v.d+', next '+v.due);
  L.push('','## Mistakes to revisit',...S.mistakes.map(m=>'- '+m),'','## Session log',...(S.log||[]).map(l=>'- '+l.d+': '+l.t));
  const nt=Object.entries(NOTES).filter(x=>x[1].t.trim());if(nt.length){L.push('','## Notes on clients');nt.forEach(([k,n])=>L.push('','### '+k,n.t.trim()))}
  L.push('','The next line is for the app. Keep it whole.',SAVELINE+JSON.stringify({state:S,course:K,notes:NOTES,weeks:WK,profile:{...PROF,photo:null}}));return L.join('\n')}
