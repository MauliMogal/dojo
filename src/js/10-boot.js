// ---------- start ----------
let DESK=null;
const raw={get(k){try{return localStorage.getItem(k)}catch(e){return null}},set(k,v){try{v==null?localStorage.removeItem(k):localStorage.setItem(k,v)}catch(e){}}};
// The app's owner saves under dojo/, where the owner's Learn chats write too. Anyone else gets a private place of their own.
function setWho(id){BASE=id?'data/users/'+id:'dojo';LS=id?'u.'+id.slice(-12)+'.':''}
async function whoAmI(){let u=null;try{u=await claude.use('user')}catch(e){}
  if(!u)return true;USER=u;
  try{if(await u.isOwner()){raw.set('dojo-who',null);setWho('');return true}const id=await u.id();if(!id)return false;raw.set('dojo-who',id);setWho(id);if(u.can&&await u.can('data.write')===false)VIEWONLY=true;return true}catch(e){return!raw.get('dojo-who')}}
function loadLocal(){
  S=blank();K=blankCourse();LIVE={};NOTES={};WK={};PROF={name:'',photo:null};
  const old=k=>LS?null:store.get(k);
  const s=store.get('dojo-state')||old('naval-state');if(s&&s.nodes)S=Object.assign(blank(),s);adoptCustom();
  const k=store.get('dojo-course');if(k&&k.cases)K=Object.assign(blankCourse(),k);
  LIVE=store.get('dojo-live')||old('naval-live')||{};{const n=store.get('dojo-notes');if(isO(n))for(const [id,x] of Object.entries(n))if(x&&typeof x.t=='string')NOTES[id]=x}{const n=store.get('dojo-weeks');if(isO(n))for(const [id,x] of Object.entries(n))if(isO(x)&&x.id==id)WK[id]=x}PROF=Object.assign(PROF,store.get('dojo-profile')||old('naval-profile')||{});
  if(!isNew())BOOT='ready'}
// One-time copy from the save file of the app's first version. The old documents stay as a backup.
async function moveOld(){try{const old=await db.doc('dojo/state').get();
  if(!old.exists&&!(old.metadata&&old.metadata.fromCache)){const o=await db.doc('naval/state').get();
    if(o.exists&&!(o.metadata&&o.metadata.fromCache)){await db.doc('dojo/state').set(copy(o.data()));const op=await db.doc('naval/profile').get();if(op.exists){const np=await db.doc('dojo/profile').get();if(!np.exists)await db.doc('dojo/profile').set(copy(op.data()))}}}}catch(e){}}

async function start(d){d=d||{};
  const get=f=>fetch('data/'+f).then(r=>{if(!r.ok)throw new Error(f);return f.endsWith('.json')?r.json():r.text()});
  try{const [m,c,w,l,g,cr]=await Promise.all([get('skill-map.md'),get('case-bank.md'),get('world-bible.md'),get('levels.md'),get('weights.md'),get('course.json')]);parseMap(m);parseCases(c);WB=w;LEVTXT=l;parseWeights(g);CR=cr}catch(e){CR=null}
  get('app.json').then(a=>{APPURL=/^https:/.test(a.url||'')?a.url:''}).catch(()=>{});
  setWho(raw.get('dojo-who')||'');loadLocal();
  if(d.f)Object.assign(F,d.f);if(d.draft)store.set('dojo-draft',d.draft);
  ready=true;if(!CR){paint();return}
  route(true);if(d.form&&SES&&String(d.form.key).startsWith(SES.sid)){FORM=d.form;paintSess(true)}else if(d.y)window.scrollTo(0,d.y);
  const was=BASE,known=await whoAmI();if(BASE!=was){loadLocal();paint()}
  db=known?await claude.use('db').catch(()=>null):null;
  if(!db){LOCAL=true;BOOT='ready';setSync('Saved in this browser only',false);paint()}
  else{
    const late=t=>{if(loaded)return;if(BOOT!='ready')BOOT=isNew()?'slow':'ready';setSync(t,false);paint()};
    const tm=setTimeout(()=>late('Still loading your save file. Changes wait here'),10000);
    if(BASE=='dojo')await moveOld();
    let n=0;const one=()=>{if(++n==2){BOOT='ready';paint();startTeam();seeBelts()}};
    DS.start(()=>{clearTimeout(tm);loaded=true;loadLive();loadNotes();loadWeeks();loadProfile().then(one,one)}).catch(()=>late("Can't reach your save file yet"));
    DC.start(()=>{told=true;one()}).catch(()=>late("Can't reach your save file yet"))}
  claude.use('assets').then(a=>{assets=a}).catch(()=>{});
  claude.use('dictation').then(x=>{if(x)startMic(x)}).catch(()=>{});
  try{DESK=await claude.use('desktop');if(DESK){setDock(DESK);const st=await(DESK.install&&DESK.install.state());if(st=='available'||st=='installed'&&DESK.install.open){INST=st;paint()}}}catch(e){}
}
// the icon in the dock, when Dojo is installed as an app
async function setDock(desk){if(!(desk.app&&desk.app.dock))return;
  const im=await new Promise(ok=>{const i=new Image();i.onload=()=>ok(i);i.onerror=()=>ok(null);i.src='dojo.jpg'});if(!im)return;
  try{const cv=document.createElement('canvas');cv.width=cv.height=256;const g=cv.getContext('2d'),m=18,r=50,w=256-2*m;const box=(a,b)=>{g.beginPath();if(g.roundRect)g.roundRect(m+a,m+a,w-2*a,w-2*a,b);else g.rect(m+a,m+a,w-2*a,w-2*a)};
    g.save();box(0,r);g.clip();g.drawImage(im,m,m,w,w);g.restore();g.lineWidth=2;g.strokeStyle='rgba(0,0,0,.18)';box(1,r);g.stroke();
    let u=cv.toDataURL('image/png');if(u.length>330000){const c2=document.createElement('canvas');c2.width=c2.height=160;c2.getContext('2d').drawImage(cv,0,0,160,160);u=c2.toDataURL('image/png')}
    await desk.app.dock.setIcon(u)}catch(e){}}

addEventListener('claude:export',e=>{if($('#caseList'))e.detail.setRows('#caseList',CASES.map(c=>({Ticket:c.id,Station:c.node,Level:c.diff,Customer:c.say,Score:S.cases[c.id]?S.cases[c.id].s:''})))});
{const hot=window.claude&&claude.hot;
  if(hot&&hot.snapshot)hot.snapshot(()=>({f:F,form:FORM,y:scrollY,draft:SES&&$('#inp')?{sid:SES.sid,t:$('#inp').value}:null}));
  if(hot&&hot.ready)hot.ready(start);else start((hot&&hot.data)||{})}
