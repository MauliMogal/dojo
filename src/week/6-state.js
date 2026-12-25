// ---------- where the person is. ERPNext holds the documents, the browser holds the rest ----------
let S=null,D={},C1={},RUN=[],LEFT=[],off=false,looking=false,LOOK=null;
const key=()=>'first-week:'+(PLAN.start||'open')+':'+X.co+':'+X.me,mem={};
const store={get(k){try{return JSON.parse(localStorage.getItem(k))}catch(e){return mem[k]||null}},set(k,v){mem[k]=v;try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}};
const keep=()=>store.set(key(),S);
const tz=()=>{const b=desk.boot();return(b&&b.sysdefaults&&b.sysdefaults.time_zone)||Intl.DateTimeFormat().resolvedOptions().timeZone};
const siteTime=d=>{try{return new Date(d).toLocaleString('sv-SE',{timeZone:tz()}).replace('T',' ')}catch(e){return new Date(d).toLocaleString('sv-SE')}};
const blank=()=>({v:1,start:siteTime(PLAN.start||Date.now()-60000),day0:today(),i:-1,round:0,t0:{},t1:{},help:{},hint:{},wrong:{},skip:{},ans:{},doc:{},had:{},view:{},memo:{},stuck:[],says:{},bill:[]});
const needs=t=>(t.after||[]).filter(a=>a!='cust1'),T=()=>RUN[S.i]||null, // without a new customer, an old one sends the order
  done=t=>t.uid in S.doc||t.uid in S.skip||t.uid in S.ans,alone=t=>!S.help[t.uid]&&!S.wrong[t.uid]&&!S.hint[t.uid]&&!(t.uid in S.skip);

// which jobs belong in this person's week
async function plan(){const seen={},can=async t=>{const dt=t.dt();if(X.can&&!t.ask)return X.can.includes(dt);if(!(dt in seen))seen[dt]=await api.list(dt,['name'],[],{n:1}).then(()=>true,e=>e.status!=403);return seen[dt]};
  S.pick=hold(S.pick);RUN=[];LEFT=[];const out=new Set();
  for(const t of WEEK){if(t.when&&!t.when())continue;let why=(PLAN.off||[]).some(o=>o==t.job||o==t.id)?'lo_off':!(await can(t))?'lo_perm':t.off&&t.off()||'';if(!why&&needs(t).some(a=>out.has(a)))why='dep';if(why){out.add(t.id);LEFT.push({job:t.job,id:t.id,why});continue}RUN.push({...t,uid:t.id,round:0})}
  LEFT=LEFT.filter((l,i)=>!RUN.some(t=>t.job==l.job)&&LEFT.findIndex(k=>k.job==l.job)==i&&l.why!='dep');
  if(S.round)addRound()}
// one more round: the jobs that needed help, with the jobs they build on, with other goods
function addRound(){const ids=new Set();const take=id=>{const t=WEEK.find(x=>x.id==id);if(!t||ids.has(id))return;(t.after||[]).forEach(take);ids.add(id)};(S.again||[]).forEach(take);for(const t of WEEK)if(ids.has(t.id)&&RUN.some(r=>r.id==t.id))RUN.push({...t,uid:t.id+'#1',round:1,day:5})}
const ctx=t=>{const c={};for(const r of RUN)if(r.round<=t.round&&S.doc[r.uid]&&C1[S.doc[r.uid]])c[r.id]=C1[S.doc[r.uid]];return c};
async function build(t){if(t.x)return t.x;const keepX=X;if(t.round){const o=X.items.filter(i=>i!=X.A),A=o.find(i=>i.pack)||o[0]||X.A,B=o.find(i=>i!=A)||X.B,cx=X.cust.find(p=>p!=X.cx&&p!=X.cz&&(!X.cy||p!=X.cy)&&(!p.st||!X.gstin||p.st==X.gstin.slice(0,2)));X={...X,A,B,C:X.A,cx:cx||X.cx,new:{...X.new,name:NEW[1]==X.new.name?NEW[2]:NEW[1],mobile:'90000 00002'}};X.new.id=X.new.name}
  try{const x=await t.go(ctx(t),S.memo[t.uid]=S.memo[t.uid]||{});if(x.gone){return t.x=x}x.view={who:x.who,open:x.open,close:x.close||'',lines:(x.lines||[]).map(r=>[num(r.q)+' '+r.uom,r.item.name,x.priced?num(r.rate):''])};return t.x=x}finally{X=keepX}}

// the person's own documents of this week
async function pull(dts){for(const dt of new Set(dts)){if(dt=='Bin')continue;const M=D[dt]=D[dt]||new Map(),L=await api.list(dt,['name','modified','docstatus'],[['owner','=',X.me],['creation','>=',S.start]]),names=new Set(L.map(r=>r.name));
    for(const n of [...M.keys()])if(!names.has(n))M.delete(n);
    const need=L.filter(r=>{const c=M.get(r.name);return!c||c.modified!=r.modified||c.docstatus!=r.docstatus});
    for(let k=0;k<need.length;k+=6)(await Promise.all(need.slice(k,k+6).map(r=>api.doc(dt,r.name)))).forEach(d=>{d.doctype=d.doctype||dt;M.set(d.name,d);C1[d.name]=d})}}
const typesOf=t=>t.ask?[]:[t.dt(),...(t.job=='cash'?['Sales Invoice']:[])];
const SAVED=new Set(['Customer']); // no submit
function look(t,x,replay){const x_=x.want,used=new Set(Object.entries(S.doc).filter(([u])=>u!=t.uid).map(e=>e[1])),had=new Set(S.had[t.uid]||[]),dt=t.dt();
  if(t.job=='cash'){const b=C1[x_.bill];if(b&&b.is_pos&&near(b.outstanding_amount,0))return{state:'right',doc:b,miss:[]}}
  let L=[...(D[dt]||new Map()).values()].filter(d=>!used.has(d.name)&&!had.has(d.name)&&d.name!=x_.old&&(replay||d.docstatus!=2));
  if(replay){for(const d of L.sort((a,b)=>a.creation<b.creation?-1:1))if((d.docstatus>0||SAVED.has(dt))&&d.creation>=replay&&!judge(d,x_).length)return{state:'right',doc:d,miss:[]};return{state:'wait'}}
  if(!L.length)return{state:'wait'};L=L.map(d=>[like(d,x_),d]).sort((a,b)=>b[0]-a[0]||(a[1].creation<b[1].creation?1:-1));const d=L[0][1],miss=judge(d,x_);
  if(d.docstatus==0&&!SAVED.has(dt))return{state:'draft',doc:d,miss};return{state:miss.length?'wrong':'right',doc:d,miss}}

// after a reload, or on another computer: find the jobs that are done already
async function replay(){let after=S.start,maybe=[];await pull(RUN.flatMap(typesOf));let i=0;
  for(;i<RUN.length;i++){const t=RUN[i];if(done(t)){if(S.doc[t.uid]&&C1[S.doc[t.uid]])after=C1[S.doc[t.uid]].creation;else if(S.doc[t.uid]&&!C1[S.doc[t.uid]]){const d=await soft(api.doc(t.dt(),S.doc[t.uid]),null);if(d){d.doctype=t.dt();C1[d.name]=d}}maybe=[];continue}
    if(needs(t).some(a=>!ctx(t)[a])){S.skip[t.uid]='dep';continue}
    if(t.ask){maybe.push(t);continue}
    const x=await build(t);if(x.gone){S.skip[t.uid]=x.gone;continue}
    const l=look(t,x,after);if(l.state!='right')break;maybe.forEach(m=>S.ans[m.uid]=null);maybe=[];S.doc[t.uid]=l.doc.name;S.view[t.uid]=S.view[t.uid]||x.view;after=l.doc.creation}
  S.i=maybe.length?RUN.indexOf(maybe[0]):i;if(S.i>0&&!S.begun)S.begun=1;keep()}

async function show(){const t=T();if(!t)return;LOOK=null;const x=await build(t);if(x.gone){S.skip[t.uid]=x.gone;return next()}
  if(!S.view[t.uid]){S.view[t.uid]=x.view;S.t0[t.uid]=Date.now();if(!t.ask){await soft(pull(typesOf(t)),0);S.had[t.uid]=[...(D[t.dt()]||new Map()).values()].filter(d=>d.docstatus!=2||t.job=='fix').map(d=>d.name).filter(n=>n!=x.want.old)}}
  keep()}
async function next(){reset();S.i++;while(T()&&(done(T())||needs(T()).some(a=>!ctx(T())[a]))){if(!done(T()))S.skip[T().uid]='dep';S.i++}keep();const t=T(),was=RUN[S.i-1];if(t&&was&&t.day!=was.day&&S.open!=t.day){S.pause=t.day;keep();return paint()}await show();paint();tick()}
function finish(t,d){S.doc[t.uid]=d.name;C1[d.name]=d;S.t1[t.uid]=Date.now();if(t.job=='sell'&&S.t0[t.uid])S.bill.push(Math.round((S.t1[t.uid]-S.t0[t.uid])/6000)/10);keep();LOOK=null;desk.mark(null);paint();setTimeout(()=>{next()},ui.quick?0:1300)}

// look at the site: every few seconds, and right after a save
let again=false;
async function tick(){const t=S&&T();if(!t||t.ask||S.pause!=null||!t.x||done(t))return;if(looking){again=true;return}looking=true;
  try{await pull(typesOf(t));off=false;const l=look(t,t.x);LOOK=l;if(l.state=='wrong'&&!S.wrong[t.uid]){S.wrong[t.uid]=1;keep()}if(l.state=='draft'&&l.miss.length&&!S.hint[t.uid]){S.hint[t.uid]=1;keep()}if(l.state=='right'&&!done(t))finish(t,l.doc)}catch(e){off=true}
  looking=false;paint();if(again){again=false;tick()}}
// what ERPNext says in a message box, in plain words
let said='';
function hear(){const t=S&&T(),m=desk.says();if(m==said)return;said=m;if(!m){ui.says='';return paint()}
  const s=SAYS.find(x=>x[0].test(m));if(!s){ui.says='';return}if(s[1]!='fine'){S.says[s[1]]=(S.says[s[1]]||0)+1;keep()}
  const r=t&&t.x&&t.x.want&&(t.x.want.rows||[]).find(r=>onHand(r.item.id)>0&&!onHand(r.item.id,r.item.wh)),wh=r&&(X.bin.find(b=>b.item_code==r.item.id)||{}).warehouse;
  ui.says=s[1]=='stock'&&r?w('e_stockIn',{item:r.item.name,wh:String(wh).replace(/ - [^-]*$/,'')}):w('e_'+s[1],{coach:coach()});paint()}
const coach=()=>(PLAN.coach&&PLAN.coach.name)||'your Frappe contact';

// the result, in words for a person and in a code for Dojo. The code holds no names of people, customers or items
function result(){const R=RUN.filter(t=>done(t)),by={};for(const t of RUN){const b=by[t.job]=by[t.job]||{n:0,alone:0,help:0,skip:0,todo:0};b.n++;if(!done(t))b.todo++;else if(t.uid in S.skip){if(S.skip[t.uid]!='dep')b.skip++;else b.n--}else if(alone(t))b.alone++;else b.help++}
  const last={};R.forEach(t=>{if(!(t.uid in S.skip))last[t.job]=alone(t)?'alone':'help';else if(S.skip[t.uid]!='dep'&&!last[t.job])last[t.job]='skip'});
  const jobs=Object.keys(by).filter(j=>by[j].n>0),ready=jobs.filter(j=>last[j]=='alone'),more=jobs.filter(j=>last[j]&&last[j]!='alone');
  return{by,last,jobs,ready,more,done:R.filter(t=>S.skip[t.uid]!='dep').length,n:RUN.filter(t=>S.skip[t.uid]!='dep').length,alone:R.filter(t=>alone(t)).length,help:R.filter(t=>!alone(t)&&!(t.uid in S.skip)).length,skip:R.filter(t=>t.uid in S.skip&&S.skip[t.uid]!='dep').length}}
function resultText(){const r=result(),nm=l=>l.map(j=>w('j_'+j)).join(', '),B=S.bill,L=[w('resHead',{name:X.name}),w('resLine',r)],h=r.more.filter(j=>r.last[j]=='help'),k=r.more.filter(j=>r.last[j]=='skip');
  if(h.length)L.push(w('resHelp',{list:nm(h)}));if(k.length)L.push(w('resSkip',{list:nm(k)}));if(B.length>1)L.push(w('resBill',{a:num(B[0],1),b:num(B[B.length-1],1)}));if(S.stuck.length)L.push(w('resStuck',{list:S.stuck.map(x=>w('j_'+x.job)+': '+x.t).join('; ')}));
  const code={v:1,kit:'erp',room:PLAN.id||'',jobs:Object.fromEntries(r.jobs.map(j=>[j,[r.by[j].alone,r.by[j].help,r.by[j].skip,r.by[j].todo,r.last[j]||'']])),bill:B.slice(0,12),says:S.says,stuck:S.stuck.map(x=>[x.job,x.t.slice(0,300)]),left:LEFT.map(l=>[l.job,l.why]),done:r.done,n:r.n,alone:r.alone,day:today()};
  return L.join('\n')+'\n\nFW1:'+btoa(unescape(encodeURIComponent(JSON.stringify(code))))}
