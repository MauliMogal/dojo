// ---------- helpers ----------
const $=s=>document.querySelector(s);
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
// words for reading: curly quotes in place of typewriter ones
const curl=s=>String(s??'').replace(/(^|[\s(\[])"/g,'$1“').replace(/"/g,'”').replace(/(^|[\s(\[“])'(?=\w)/g,'$1‘').replace(/'/g,'’');
const tx=s=>esc(curl(s));
const pad=n=>String(n).padStart(2,'0');
const today=(d=new Date())=>d.getFullYear()+'-'+pad(d.getMonth()+1)+'-'+pad(d.getDate());
const plusDays=(iso,n)=>{const d=new Date(iso+'T00:00');d.setDate(d.getDate()+n);return today(d)};
const addDays=n=>plusDays(today(),n);
const daysBetween=(a,b)=>Math.round((new Date(b+'T00:00')-new Date(a+'T00:00'))/864e5);
const num=n=>Number(n||0).toLocaleString('en-IN');
const plural=(n,one,many)=>num(n)+' '+(n==1?one:many||one+'s');
const day=(iso,o={day:'numeric',month:'short'})=>new Date(iso+'T00:00').toLocaleDateString('en-GB',o);
const dayLong=iso=>day(iso,{weekday:'long',day:'numeric',month:'long'});
const cap1=s=>s?s[0].toUpperCase()+s.slice(1):'';
const low1=s=>s&&/^(?:[A-Z][a-z]|A )/.test(s)?s[0].toLowerCase()+s.slice(1):s||'';
const stop=s=>s&&!/[.!?]$/.test(s)?s+'.':s||'';
const store={get(k){try{return JSON.parse(localStorage.getItem(LS+k)||'null')}catch(e){return null}},set(k,v){try{localStorage.setItem(LS+k,JSON.stringify(v))}catch(e){}},del(k){try{localStorage.removeItem(LS+k)}catch(e){}}};
let LS=''; // set for guests, so two people on one browser never mix (see 3-save.js)
function ago(ms){const s=Math.max(0,(Date.now()-ms)/1000);if(s<90)return'just now';const m=s/60;if(m<60)return Math.round(m)+' min ago';const h=m/60;if(h<36)return Math.round(h)+' h ago';return Math.round(h/24)+' days ago'}
const icon=(n,c='')=>`<svg class="ic ${c}" viewBox="0 0 24 24" aria-hidden="true">${ICON[n]||''}</svg>`;
const ICON=/*ICONS*/{};

// ---------- the Library: stations, levels, tickets ----------
const ORDER=['ERP','NXT','SB','ACC','STK','MFG','GST','FC','LC','HR','APP','SUP','IMP','CAP','TAL','MIG','AI'];
const CAPS={Core:4,Important:3,Aware:2,Later:1,Exam:4};
const LVL=[null,{n:'Explorer',s:'Touch everything once'},{n:'Operator',s:'Run a month and close it'},{n:'Implementer',s:"Implement it for Farah, Frappe's way"},{n:'Champion',s:'The Tally build, the migration, lead support'},{n:'Mentor',s:'Teach others and build the kit'}];
const RANKS=[[0,'Trainee'],[500,'Fitter'],[1500,'Line Lead'],[3500,'Supervisor'],[6000,'Plant Head']];
const IV=[1,3,7,21,60];
const EXAMCAP={1:['CAP-00'],2:['BOSS-ACC','BOSS-SB','BOSS-STK'],3:['CAP-01','CAP-02','BOSS-IMP'],4:['BOSS-TAL','BOSS-MIG','FINAL-BOSS']};
const SHIFTN={1:5,2:10,3:15,4:20};

let NODES=[],BY={},TRACKN={},CASES=[],BYC={},SHARE={},WB='',LEVTXT='',ready=false;
let S=blank();
function blank(){return{v:2,rev:0,at:'',game:1,nodes:{},xp:0,days:[],mistakes:[],cases:{},log:[],custom:[],tod:null}}
const tname=tr=>(TRACKN[tr]||tr).replace(/\s*\(.*\)$/,'');

function parseMap(t){
  let tr=null;
  for(const line of t.split('\n')){
    const h=line.match(/^## Track ([A-Z]+): (.+)$/);if(h){tr=h[1];TRACKN[tr]=h[2];continue}
    const m=line.match(/^\| (BOSS-[A-Z]+|FINAL BOSS|[A-Z]+-\d+) \| (.*?) \| (.*?) \| (.*?) \| (.*?) \|\s*$/);
    if(m&&tr){const id=m[1]=='FINAL BOSS'?'FINAL-BOSS':m[1];if(BY[id])continue;const n={id,track:tr,title:m[2],pre:m[3],mission:m[4],check:m[5],boss:/BOSS/.test(id)};NODES.push(n);BY[id]=n}
  }
}
function parseCases(t){
  for(const p of t.split(/^### /m).slice(1)){
    const h=p.match(/^(C\d+) · ([A-Z]+-\d+) · Level (\d) · (.+)$/m);if(!h)continue;
    const say=(p.match(/\*\*Customer says:\*\*\s*(.+)/)||[])[1]||'';
    const c={id:h[1],node:h[2],track:h[2].split('-')[0],diff:+h[3],prod:h[4].trim(),say:say.replace(/^"|"$/g,''),text:'### '+p.trim()};
    CASES.push(c);BYC[c.id]=c;
  }
}
// How often each kind of ticket is drawn: the line "FC 35, ACC 20, ..." in weights.md
function parseWeights(t){
  const line=t.split('\n').find(l=>/^FC \d+, /.test(l))||'';SHARE={IMP:2};
  for(const m of line.matchAll(/\b([A-Z]{2,4}) (\d+)/g))SHARE[m[1]]=+m[2];
}
function prereqs(n){
  const t=n.pre||'';if(/^none/i.test(t))return[];const out=new Set();
  for(const a of t.matchAll(/\ball ([A-Z]{2,4})\b/g))NODES.filter(x=>x.track==a[1]&&!x.boss).forEach(x=>out.add(x.id));
  for(const m of t.matchAll(/\b([A-Z]{2,4})-(\d{2})(?:\s+to\s+(?:[A-Z]{2,4}-)?(\d{2}))?/g)){
    if(m[3]){for(let i=+m[2];i<=+m[3];i++)out.add(m[1]+'-'+pad(i))}else out.add(m[1]+'-'+m[2])}
  for(const b of t.matchAll(/\bBOSS-[A-Z]+\b/g))out.add(b[0]);
  return [...out].filter(id=>BY[id]&&id!=n.id);
}
function tier(n){
  const t=n.track,k=parseInt((n.id.split('-')[1]||''),10);
  if(t=='CAP')return'Exam';
  if(['NXT','SB','ACC','FC','SUP','IMP'].includes(t))return'Core';
  if(t=='STK')return[4,5,6].includes(k)?'Important':'Core';
  if(t=='LC')return[2,3,4,8].includes(k)?'Core':'Important';
  if(t=='APP')return k<=2?'Important':'Aware';
  if(t=='TAL')return'Aware';if(t=='AI')return'Later';
  return'Important';
}
const tierOf=n=>n.boss?'Boss':tier(n);
const cap=n=>n.boss?3:CAPS[tier(n)];
const lvl=id=>(S.nodes[id]||{}).l||0;
const LNAME=['Not started','Introduced','Practised','Proven','Mastered'];
const bossName=n=>n.title.replace(/^Boss: /,'');

function targets(L){
  const T={};const set=(ids,v)=>ids.forEach(id=>{if(BY[id])T[id]=Math.max(T[id]||0,v)});
  const r=(tr,a,b)=>{const o=[];for(let i=a;i<=b;i++)o.push(tr+'-'+pad(i));return o};
  const trk=tr=>NODES.filter(n=>n.track==tr&&!n.boss).map(n=>n.id);
  if(L>=1){set(r('ERP',1,6),1);set(r('NXT',1,8),1);set(['NXT-02'],2);set(['SB-01','SB-02','SB-03','SB-06','SB-07'],1);set(['SB-03','SB-07'],2);set([...r('ACC',1,4),'ACC-07'],1);set(['ACC-04'],2);set(['STK-01','STK-04',...r('GST',1,4),'LC-01','LC-02','LC-04','HR-01','HR-05','APP-01','APP-03','SUP-01','SUP-02','IMP-01'],1);set(r('FC',1,4),1);set(['FC-01'],2)}
  if(L>=2){set(trk('NXT'),2);set(trk('SB'),2);set(r('ACC',1,13),2);set(['STK-01','STK-02','STK-03','STK-07','STK-08','STK-09'],2);set(trk('FC'),2);set(trk('SUP'),2);set(['LC-02','LC-03','LC-04','LC-08'],2);set(r('IMP',1,6),2);set(trk('ERP'),2);set(r('GST',1,6),2);set(r('HR',1,7),2);set(['STK-04','STK-05','STK-06','APP-01','APP-02'],2);set([...r('MFG',1,3),'LC-05','LC-06','LC-07','LC-09',...r('ACC',14,18),...r('APP',4,8)],1)}
  if(L>=3){NODES.filter(n=>!n.boss&&!['CAP','TAL','MIG','AI'].includes(n.track)).forEach(n=>{const t=tier(n);if(t=='Core'||t=='Important')set([n.id],3);if(t=='Aware')set([n.id],2)});set(r('TAL',1,3),1)}
  if(L>=4){NODES.filter(n=>!n.boss&&tier(n)=='Core').forEach(n=>set([n.id],4));set(trk('TAL'),2);set(trk('MIG'),3)}
  return T;
}
function levelProgress(){const T=targets(Math.min(S.game,4));const ids=Object.keys(T);const met=ids.filter(id=>lvl(id)>=T[id]).length;return{T,ids,met,total:ids.length}}

// what to study next, and which ticket to draw
function due(){return NODES.filter(n=>{const o=S.nodes[n.id];return o&&o.due&&o.due<=today()})}
function pickNode(){
  const recent=NODES.find(n=>{const o=S.nodes[n.id];return o&&o.fail&&daysBetween(o.fail,today())<=2});
  if(recent)return[recent,'You failed a review on it'];
  const {T}=levelProgress();const open=NODES.filter(n=>T[n.id]&&lvl(n.id)<T[n.id]);
  if(!open.length)return[null,''];
  const rdy=open.filter(n=>prereqs(n).every(p=>BY[p].boss||BY[p].track=='CAP'||lvl(p)>=1));const base=rdy.length?rdy:open;
  const core=base.filter(n=>tier(n)=='Core');const pool=core.length?core:base;
  const minL=Math.min(...pool.map(n=>lvl(n.id)));
  return[pool.filter(n=>lvl(n.id)==minL).sort((a,b)=>ORDER.indexOf(a.track)-ORDER.indexOf(b.track)||NODES.indexOf(a)-NODES.indexOf(b))[0],core.length?'Your weakest core station':'Next on this level'];
}
function weakCore(k){const {T}=levelProgress();return NODES.filter(n=>T[n.id]&&tier(n)=='Core'&&lvl(n.id)<T[n.id]).sort((a,b)=>lvl(a.id)-lvl(b.id)||ORDER.indexOf(a.track)-ORDER.indexOf(b.track)).slice(0,k)}
const unlocked=c=>lvl(c.node)>=1;
const ticketDue=c=>S.cases[c.id]&&S.cases[c.id].due<=today();
function dayRnd(){let h=2166136261;for(const c of today())h=Math.imul(h^c.charCodeAt(0),16777619);return()=>{h=Math.imul(h^(h>>>15),2246822507);h^=h>>>13;return(h>>>0)/4294967296}}
function drawCase(track,exclude=[],rnd=Math.random){
  let pool=CASES.filter(c=>unlocked(c)&&!exclude.includes(c.id)&&(!track||c.track==track));
  if(!pool.length)pool=CASES.filter(c=>c.diff==1&&!exclude.includes(c.id)&&(!track||c.track==track)&&['NXT','FC','SB','ACC'].includes(c.track));
  if(!pool.length)return null;
  const dueC=pool.filter(ticketDue);if(dueC.length)return dueC[0];
  if(!track){const tracks=[...new Set(pool.map(c=>c.track))];const tot=tracks.reduce((s,t)=>s+(SHARE[t]||1),0);let x=rnd()*tot;for(const t of tracks){x-=(SHARE[t]||1);if(x<=0){pool=pool.filter(c=>c.track==t);break}}}
  const fresh=pool.filter(c=>!S.cases[c.id]);
  if(fresh.length)return fresh.sort((a,b)=>a.diff-b.diff)[Math.floor(rnd()*Math.min(3,fresh.length))];
  return pool.sort((a,b)=>S.cases[a.id].s-S.cases[b.id].s)[0];
}
function ticketOfDay(){if(!S.tod||S.tod.date!=today()||!BYC[S.tod.cid]){const c=drawCase(null,[],dayRnd());S.tod=c?{date:today(),cid:c.id}:null}return S.tod?BYC[S.tod.cid]:null}

function rank(){let r=RANKS[0][1];for(const [x,n] of RANKS)if(S.xp>=x)r=n;return r}
function streak(){const set=new Set(S.days);let d=new Date();if(!set.has(today(d)))d.setDate(d.getDate()-1);let n=0;while(set.has(today(d))){n++;d.setDate(d.getDate()-1)}return n}
function markDay(){const t=today();if(!S.days.includes(t))S.days.push(t);S.days=S.days.slice(-120)}
