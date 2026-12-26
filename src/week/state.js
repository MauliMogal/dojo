// ---------- where the person is. The site holds the documents, the browser holds the rest ----------
let S=null,D={},C1={},RUN=[],LEFT=[],off=false,looking=false,LOOK=null,past=false; // past: the page is looking for jobs that were done before
const key=()=>'first-week:'+(KIT.id=='erp'?'':KIT.id+':')+(PLAN.start||'open')+':'+(X.co||'')+':'+X.me,mem={};
const store={get(k){try{return JSON.parse(localStorage.getItem(k))}catch(e){return mem[k]||null}},set(k,v){mem[k]=v;try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}};
const keep=()=>store.set(key(),S);
const tz=()=>{const b=desk.boot();return(b&&b.sysdefaults&&b.sysdefaults.time_zone)||Intl.DateTimeFormat().resolvedOptions().timeZone};
const siteTime=d=>{try{return new Date(d).toLocaleString('sv-SE',{timeZone:tz()}).replace('T',' ')}catch(e){return new Date(d).toLocaleString('sv-SE')}};
const blank=()=>({v:1,start:siteTime(PLAN.start||Date.now()-60000),day0:today(),i:-1,round:0,t0:{},t1:{},help:{},hint:{},wrong:{},skip:{},ans:{},doc:{},had:{},view:{},memo:{},stuck:[],says:{},bill:[]});
const needs=t=>(t.after||[]).filter(a=>!(t.may||[]).includes(a)),T=()=>RUN[S.i]||null,
  done=t=>t.uid in S.doc||t.uid in S.skip||t.uid in S.ans,alone=t=>!S.help[t.uid]&&!S.wrong[t.uid]&&!S.hint[t.uid]&&!(t.uid in S.skip);

// which jobs belong in this person's week. A job that changes a document needs the right to write, the others the right to make one
async function plan(){const seen={},can=async t=>{const dt=t.dt(),L=t.on?X.wr:X.can;if(L&&!t.ask)return L.includes(dt);if(!(dt in seen))seen[dt]=await api.list(dt,['name'],[],{n:1}).then(()=>true,e=>e.status!=403);return seen[dt]};
  S.pick=hold(S.pick);RUN=[];LEFT=[];const out=new Set();
  for(const t of WEEK){if(t.when&&!t.when())continue;let why=(PLAN.off||[]).some(o=>o==t.job||o==t.id)?'lo_off':!(await can(t))?'lo_perm':t.off&&t.off()||'';if(!why&&needs(t).some(a=>out.has(a)))why='dep';if(why){out.add(t.id);LEFT.push({job:t.job,id:t.id,why});continue}RUN.push({...t,uid:t.id,round:0})}
  LEFT=LEFT.filter((l,i)=>!RUN.some(t=>t.job==l.job)&&LEFT.findIndex(k=>k.job==l.job)==i&&l.why!='dep');
  if(S.round)addRound()}
// one more round: the jobs that needed help, with the jobs they build on, with other things and people
function addRound(){const ids=new Set();const take=id=>{const t=WEEK.find(x=>x.id==id);if(!t||ids.has(id))return;(t.after||[]).forEach(take);ids.add(id)};(S.again||[]).forEach(take);for(const t of WEEK)if(ids.has(t.id)&&RUN.some(r=>r.id==t.id))RUN.push({...t,uid:t.id+'#1',round:1,day:5})}
const ctx=t=>{const c={};for(const r of RUN)if(r.round<=t.round&&S.doc[r.uid]&&C1[S.doc[r.uid]])c[r.id]=C1[S.doc[r.uid]];return c};
async function build(t){if(t.x)return t.x;const keepX=X;if(t.round)X=KIT.other();
  try{const x=await t.go(ctx(t),S.memo[t.uid]=S.memo[t.uid]||{});if(x.gone){return t.x=x}x.view={who:x.who,open:x.open,close:x.close||'',lines:(x.lines||[]).map(r=>r.item?[num(r.q)+' '+r.uom,r.item.name,x.priced?num(r.rate):'']:r)};return t.x=x}finally{X=keepX}}

// the person's own documents of this week. Some apps give all that is needed in the list, others need the document itself
const hold1=(dt,r)=>{r.doctype=r.doctype||dt;(D[dt]=D[dt]||new Map()).set(r.name,r);C1[r.name]=r;return r},FIELDS=KIT.fields||{};
async function pull(dts){for(const dt of new Set(dts)){if(dt=='Bin')continue;const M=D[dt]=D[dt]||new Map(),F=FIELDS[dt],mine=[['owner','=',X.me],['creation','>=',S.start],...((KIT.only||{})[dt]||[])],L=await api.list(dt,F?['name','owner','creation','modified',...F]:['name','modified','docstatus'],mine),names=new Set(L.map(r=>r.name));
    for(const [n,r] of [...M])if(!names.has(n)&&!r.seen)M.delete(n);
    if(F){L.forEach(r=>hold1(dt,r));continue}
    const need=L.filter(r=>{const c=M.get(r.name);return!c||c.modified!=r.modified||c.docstatus!=r.docstatus});
    for(let k=0;k<need.length;k+=6)(await Promise.all(need.slice(k,k+6).map(r=>api.doc(dt,r.name)))).forEach(d=>hold1(dt,d))}}
// one document that a message is about, also when somebody else made it
async function see(dt,n){let r=null;const F=FIELDS[dt];if(F)r=(await api.list(dt,['name','owner','creation','modified',...F],[['name','=',n]]))[0]||null;else try{r=await api.doc(dt,n)}catch(e){if(e.status!=403&&e.status!=404)throw e}
  if(r){r.seen=1;hold1(dt,r)}else if(D[dt])D[dt].delete(n);return r}
const typesOf=t=>[...(t.ask||t.on?[]:[t.dt(),...(t.alt?[t.alt]:[])]),...(t.also?t.also():[])],fetchFor=async t=>{await pull(typesOf(t));const x=t.x&&t.x.want;if(x&&x.on)await see(t.dt(),x.on)};
const SAVED=new Set(KIT.saved||[]),isSaved=dt=>KIT.spa||SAVED.has(dt); // no submit
const signOf=(d,x)=>JSON.stringify((x.look||[]).map(k=>d&&d[k]||'')),nameOf=d=>KIT.nameOf&&KIT.nameOf(d)||d.name;
// what stands on the site for this message: nothing yet, a draft, something wrong, or the right thing
function look(t,x,replay){const x_=x.want,dt=t.dt(),e=KIT.early&&KIT.early(t,x_);if(e)return e;
  if(x_.on){const d=(D[dt]||new Map()).get(x_.on);if(!d)return x_.lost&&(S.memo[t.uid]||{}).sign?{state:'right',doc:{name:x_.on,creation:S.start},miss:[]}:{state:'wait'};const miss=judge(d,x_);if(!miss.length)return{state:'right',doc:d,miss};
    const oops=!replay&&t.oops&&t.oops(x_,newOnes(t));if(oops)return{state:'wrong',...oops};
    return{state:!replay&&(S.memo[t.uid]||{}).sign!=signOf(d,x_)?'wrong':'wait',doc:d,miss}}
  const used=new Set(Object.entries(S.doc).filter(([u])=>u!=t.uid).map(e=>e[1])),had=new Set(S.had[t.uid]||[]);
  let L=[dt,...(t.alt?[t.alt]:[])].flatMap(k=>[...(D[k]||new Map()).values()]).filter(d=>!used.has(d.name)&&!had.has(d.name)&&d.name!=x_.old&&(replay||d.docstatus!=2));
  if(replay){for(const d of L.sort((a,b)=>a.creation<b.creation?-1:1))if((d.docstatus>0||isSaved(dt)||x_.draft)&&d.creation>=replay&&!judge(d,x_).length)return{state:'right',doc:d,miss:[]};return{state:'wait'}}
  if(!L.length){const oops=t.oops&&t.oops(x_,newOnes(t));return oops?{state:'wrong',...oops}:{state:'wait'}}
  L=L.map(d=>[like(d,x_),d]).sort((a,b)=>b[0]-a[0]||(a[1].creation<b[1].creation?1:-1));const d=L[0][1],miss=judge(d,x_);
  if(d.docstatus==0&&!isSaved(dt)&&!x_.draft)return{state:'draft',doc:d,miss};return{state:!miss.length?'right':miss.half?'half':'wrong',doc:d,miss}} // half: right so far, the next step is missing
// what else was made since this message came, for mistakes like a second ticket instead of a comment
const newOnes=t=>{const had=new Set(S.had[t.uid]||[]),used=new Set(Object.values(S.doc));return(t.also?t.also():[]).flatMap(dt=>[...(D[dt]||new Map()).values()].filter(d=>!had.has(d.name)&&!used.has(d.name)&&!d.seen))};

// after a reload: go on where it stopped. On another computer the browser knows nothing, so the site has to tell.
// There a record may look different by now (the deal is won, the number is new). Such a job counts as done when something that came later is there
async function replay(){const far=!S.begun;let after=S.start,open=[],i=0;past=true;await pull(RUN.flatMap(typesOf));
  const sure=()=>{open.forEach(o=>{if(!(o.t.uid in S.doc))S.ans[o.t.uid]=null});open=[]},take=(t,x,d)=>{S.doc[t.uid]=d.name;C1[d.name]=d;if(KIT.after)KIT.after(t,d);S.view[t.uid]=S.view[t.uid]||x.view};
  for(;i<RUN.length;i++){const t=RUN[i];if(done(t)){if(S.doc[t.uid]&&C1[S.doc[t.uid]]){if(!t.on)after=C1[S.doc[t.uid]].creation}else if(S.doc[t.uid])await soft(see(t.dt(),S.doc[t.uid]),null);open=[];continue}
    if(needs(t).some(a=>!ctx(t)[a])){S.skip[t.uid]='dep';continue}
    if(t.ask){open.push({t});continue}
    const x=await build(t);if(x.gone){S.skip[t.uid]=x.gone;continue}
    if(x.want.on)await soft(see(t.dt(),x.want.on),null);
    const l=look(t,x,after);
    if(l.state=='right'){if(far&&t.on)open.push({t,ok:1});else sure();take(t,x,l.doc);if(!t.on)after=l.doc.creation;continue}
    const d=far&&!t.on&&[...(D[t.dt()]||new Map()).values()].find(d=>d.creation>=after&&!Object.values(S.doc).includes(d.name)&&like(d,x.want)>3);
    if(!d&&!(far&&t.on))break;
    open.push({t});if(d){take(t,x,d);after=d.creation}}
  // nothing came after these: go back to the first one that is not right
  const k=open.findIndex(o=>!o.ok),back=k<0?[]:open.slice(k);back.forEach(o=>{delete S.doc[o.t.uid];delete S.view[o.t.uid]});
  past=false;S.i=back.length?RUN.indexOf(back[0].t):i;if(S.i>0&&!S.begun)S.begun=1;keep()}

async function show(){const t=T();if(!t)return;LOOK=null;const x=await build(t);if(x.gone){S.skip[t.uid]=x.gone;return next()}
  if(!S.view[t.uid]){S.view[t.uid]=x.view;S.t0[t.uid]=Date.now();await soft(fetchFor(t),0);const dts=typesOf(t);S.had[t.uid]=dts.flatMap(dt=>[...(D[dt]||new Map()).values()]).filter(d=>d.docstatus!=2||t.redo).map(d=>d.name).filter(n=>n!=x.want.old);
    if(x.want.on)S.memo[t.uid].sign=signOf((D[t.dt()]||new Map()).get(x.want.on),x.want)}
  keep()}
async function next(){reset();S.i++;while(T()&&(done(T())||needs(T()).some(a=>!ctx(T())[a]))){if(!done(T()))S.skip[T().uid]='dep';S.i++}keep();const t=T(),was=RUN[S.i-1];if(t&&was&&t.day!=was.day&&S.open!=t.day){S.pause=t.day;keep();return paint()}await show();paint();tick()}
function finish(t,d){S.doc[t.uid]=d.name;C1[d.name]=d;S.t1[t.uid]=Date.now();if(KIT.after)KIT.after(t,d);if(t.job==KIT.speed&&S.t0[t.uid])S.bill.push(Math.round((S.t1[t.uid]-S.t0[t.uid])/6000)/10);keep();LOOK=null;desk.mark(null);paint();setTimeout(()=>{next()},ui.quick?0:1300)}

// look at the site: every few seconds, and right after a save
let again=false;
async function tick(){const t=S&&T();if(!t||t.ask||S.pause!=null||!t.x||done(t))return;if(looking){again=true;return}looking=true;
  try{await fetchFor(t);off=false;const l=look(t,t.x);LOOK=l;if(l.state=='wrong'&&!S.wrong[t.uid]){S.wrong[t.uid]=1;keep()}if(l.state=='draft'&&l.miss.length&&!S.hint[t.uid]){S.hint[t.uid]=1;keep()}if(l.state=='right'&&!done(t))finish(t,l.doc)}catch(e){off=true}
  looking=false;paint();if(again){again=false;tick()}}
// what the app says in a message box, in plain words
let said='';
function hear(){const t=S&&T(),m=desk.says();if(m==said)return;said=m;if(!m){ui.says='';return paint()}
  const s=SAYS.find(x=>x[0].test(m));if(!s){ui.says='';return}if(s[1]!='fine'){S.says[s[1]]=(S.says[s[1]]||0)+1;keep()}
  ui.says=KIT.hear&&t&&t.x&&t.x.want&&KIT.hear(s[1],t.x.want)||w('e_'+s[1],{coach:coach()});paint()}
const coach=()=>(PLAN.coach&&PLAN.coach.name)||'your Frappe contact';

// the result, in words for a person and in a code for Dojo. The code holds no names of people, customers or items
function result(){const R=RUN.filter(t=>done(t)),by={};for(const t of RUN){const b=by[t.job]=by[t.job]||{n:0,alone:0,help:0,skip:0,todo:0};b.n++;if(!done(t))b.todo++;else if(t.uid in S.skip){if(S.skip[t.uid]!='dep')b.skip++;else b.n--}else if(alone(t))b.alone++;else b.help++}
  const last={};R.forEach(t=>{if(!(t.uid in S.skip))last[t.job]=alone(t)?'alone':'help';else if(S.skip[t.uid]!='dep'&&!last[t.job])last[t.job]='skip'});
  const jobs=Object.keys(by).filter(j=>by[j].n>0),ready=jobs.filter(j=>last[j]=='alone'),more=jobs.filter(j=>last[j]&&last[j]!='alone');
  return{by,last,jobs,ready,more,done:R.filter(t=>S.skip[t.uid]!='dep').length,n:RUN.filter(t=>S.skip[t.uid]!='dep').length,alone:R.filter(t=>alone(t)).length,help:R.filter(t=>!alone(t)&&!(t.uid in S.skip)).length,skip:R.filter(t=>t.uid in S.skip&&S.skip[t.uid]!='dep').length}}
function resultText(){const r=result(),nm=l=>l.map(j=>w('j_'+j)).join(', '),B=S.bill,L=[w('resHead',{name:X.name}),w('resLine',r)],h=r.more.filter(j=>r.last[j]=='help'),k=r.more.filter(j=>r.last[j]=='skip');
  if(h.length)L.push(w('resHelp',{list:nm(h)}));if(k.length)L.push(w('resSkip',{list:nm(k)}));if(B.length>1)L.push(w('resBill',{a:num(B[0],1),b:num(B[B.length-1],1)}));if(S.stuck.length)L.push(w('resStuck',{list:S.stuck.map(x=>w('j_'+x.job)+': '+x.t).join('; ')}));
  const code={v:1,kit:KIT.id,room:PLAN.id||'',jobs:Object.fromEntries(r.jobs.map(j=>[j,[r.by[j].alone,r.by[j].help,r.by[j].skip,r.by[j].todo,r.last[j]||'']])),bill:B.slice(0,12),says:S.says,stuck:S.stuck.map(x=>[x.job,x.t.slice(0,300)]),left:LEFT.map(l=>[l.job,l.why]),done:r.done,n:r.n,alone:r.alone,day:today()};
  return L.join('\n')+'\n\nFW1:'+btoa(unescape(encodeURIComponent(JSON.stringify(code))))}
