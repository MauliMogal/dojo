// ---------- the course: clients, belts, kata, randori ----------
const AREAS=[['Discovery',15],['Requirements and scoping',15],['Configuration',25],['Data and reconciliation',20],['Communication and curveballs',15],['Documentation and handover',10]];
// the randori kinds and the habit that train each scoring area
const TRAIN=['a Discovery randori','a Scope creep randori','five quick looks, and the stations of your weakest track','a Messy data randori, and a second look at how you reconcile','an Angry owner randori','writing the handover note before the client asks'];
let CR=null,K=blankCourse();
function blankCourse(){return{v:1,rev:0,at:'',current:'IMP-01',hours:[],cases:{},belts:{},kata:[],randori:[]}}
const CC=id=>CR&&CR.cases.find(c=>c.id==id);
const kc=id=>K.cases[id]||{};
const kcw=id=>K.cases[id]||(K.cases[id]={status:'active',started:today(),ms:{},checks:{},inbox:[]});
const caseScore=id=>{const s=kc(id).score;return s&&typeof s.total=='number'?s.total:null};
const hrs=a=>Math.round(a.reduce((s,x)=>s+(+x.h||0),0)*10)/10;
const isGrading=c=>c.type=='Grading';
const clientName=c=>isGrading(c)?c.belt+' Belt grading':c.name;
// done, active, paused, new, lock (a grading that is not open yet)
function cstat(c){const r=kc(c.id);
  if(isGrading(c)){const x=beltInfo(c.belt);return x.earned?'done':x.open?'new':'lock'}
  if(caseScore(c.id)!=null||r.status=='done')return'done';
  return r.status=='active'?'active':r.status=='paused'?'paused':'new'}
const CS={done:['Done','green'],active:['In progress','blue'],paused:['Paused','amber'],new:['Not started','off'],lock:['Locked','off']};
const statHtml=c=>{const s=cstat(c);const [t,k]=s=='new'&&isGrading(c)?beltInfo(c.belt).rec.grading=='failed'?['Not passed yet','amber']:['Open','blue']:CS[s];return `<span class="stat ${k}">${t}</span>`};
const msDone=c=>Object.keys(kc(c.id).ms||{}).filter(m=>(c.ms||[]).some(x=>x.id==m)).length;
const nextMs=c=>(c.ms||[]).find(m=>!(kc(c.id).ms||{})[m.id]);
const openMail=id=>(kc(id).inbox||[]).filter(x=>!x.done).length;
function beltInfo(id){const i=CR.belts.findIndex(b=>b.id==id);const all=CR.cases.filter(c=>c.belt==id);const core=all.filter(c=>c.type=='Core'),st=all.filter(c=>c.type=='Stretch'),g=all.find(isGrading);
  const sc=core.map(c=>caseScore(c.id)).filter(x=>x!=null);
  // a stretch client with a better score takes the place of the weakest core score, one for one
  const low=[...sc].sort((a,b)=>a-b),ext=st.filter(c=>!(kc(c.id).score||{}).critical).map(c=>caseScore(c.id)).filter(x=>x!=null).sort((a,b)=>b-a),cnt=low.map((x,i)=>Math.max(x,ext[i]??0));
  const avg=cnt.length?Math.round(cnt.reduce((a,b)=>a+b,0)/cnt.length):null,swap=cnt.filter((x,i)=>x>low[i]).length;
  const crit=core.filter(c=>(kc(c.id).score||{}).critical).map(c=>c.id);const earned=(K.belts[id]||{}).grading=='passed';
  const open=!earned&&sc.length==core.length&&avg>=75&&!crit.length&&(i==0||(K.belts[CR.belts[i-1].id]||{}).grading=='passed');
  return{i,b:CR.belts[i],p:plan().phases[i],all,core,st,g,done:sc.length,avg,swap,crit,earned,open,stDone:st.filter(c=>cstat(c)=='done').length,rec:K.belts[id]||{}}}
// the belt being worked on: the first one not earned yet
const beltNow=()=>beltInfo((CR.belts.find(b=>(K.belts[b.id]||{}).grading!='passed')||CR.belts[CR.belts.length-1]).id);
const beltHeld=()=>[...CR.belts].reverse().find(b=>(K.belts[b.id]||{}).grading=='passed')||null;
// A grading that was not passed gets a second try: another client of the belt that you have not seen, alone. The plan names it.
function tryTwo(x){if(x.rec.grading!='failed')return null;const set=CC(x.rec.again);if(set&&cstat(set)!='done')return set;
  return[...(x.b.again||[]).map(CC),...x.st].find(c=>c&&cstat(c)=='new')||null}
const isTry=c=>{if(isGrading(c))return false;const r=K.belts[c.belt]||{};return r.grading=='failed'&&r.again==c.id&&cstat(c)!='done'};
// all core clients are scored, but the average is too low for the grading
const lowAvg=x=>!x.earned&&x.done==x.core.length&&!x.crit.length&&x.avg<75;
const weakest=x=>[...x.core].filter(c=>caseScore(c.id)!=null).sort((a,b)=>caseScore(a.id)-caseScore(b.id))[0];
// hours of a belt: its own clients, plus hours without a client inside its dates
function beltHours(x){const ids=new Set(x.all.map(c=>c.id));return hrs(K.hours.filter(h=>h.c?ids.has(h.c):h.d>=x.p.from&&h.d<=x.p.to))}
const live=()=>CR.cases.filter(c=>!isGrading(c)&&cstat(c)=='done');
const clients=()=>CR.cases.filter(c=>!isGrading(c));
// what Today should show: the current client, or the best next one when it is finished
function heroCase(){const cur=CC(K.current);if(cur&&cstat(cur)!='done'&&!(isGrading(cur)&&(cstat(cur)=='lock'||tryTwo(beltInfo(cur.belt)))))return cur;
  const act=clients().find(c=>cstat(c)=='active');if(act)return act;
  const b=beltNow();if(b.open&&b.g)return tryTwo(b)||b.g;
  const by=[...b.core.filter(c=>cstat(c)=='new'||cstat(c)=='paused')];if(by.length)return by[0];
  const redo=b.core.find(c=>(kc(c.id).score||{}).critical);if(redo)return redo;
  return b.st.find(c=>cstat(c)=='new')||(lowAvg(b)?weakest(b):null)||clients().find(c=>cstat(c)=='new')||cur||CR.cases[0]}
// average share of the marks in each scoring area, over all scored clients
function areaMarks(){const sc=CR.cases.map(c=>kc(c.id).score).filter(s=>s&&(s.areas||[]).length==6);
  return{n:sc.length,rows:AREAS.map(([a,m],i)=>({i,a,m,v:sc.length?Math.round(sc.reduce((t,s)=>t+(+s.areas[i]||0),0)/sc.length/m*100):0}))}}
// The calendar. The course has its own dates. With a start and an end in Settings, the belts share those days by their hours.
// Days that are different: a wedding, a trip, a free week. Settings keeps them as {from,to,h}: h hours on each of these days.
const oddDays=()=>(PROF.days||[]).filter(x=>x&&x.from<=x.to&&x.h>=0);
let planKey='-',planVal=null;
function plan(){const p=PROF.plan,own=p&&p.from<p.to?p.from+p.to:'',odd=oddDays(),k=own+(odd.length?JSON.stringify(odd):'');if(k===planKey)return planVal;planKey=k;
  if(odd.length){const [w,...rest]=CR.phases; // the belts share the hours you really have. White keeps its first weekend
    return planVal=own?{start:p.from,end:p.to,own:true,phases:shareDays(p.from,p.to,CR.phases)}:{start:CR.start,end:CR.end,own:false,phases:[w,...shareDays(rest[0].from,CR.end,rest)]}}
  if(!own)return planVal={start:CR.start,end:CR.end,phases:CR.phases,own:false};
  const n=daysBetween(p.from,p.to)+1,tot=CR.phases.reduce((s,x)=>s+x.hours,0);let h=0;
  return planVal={start:p.from,end:p.to,own:true,phases:CR.phases.map(x=>{const a=Math.round(h/tot*n);h+=x.hours;const b=Math.max(a,Math.round(h/tot*n)-1);return{...x,from:plusDays(p.from,a),to:plusDays(p.from,b)}})}}
function shareDays(from,to,L){const D=[];for(let d=from;d<=to;d=plusDays(d,1))D.push(d);const w=weigh(D),W=D.reduce((a,d)=>a+w(d),0),H=L.reduce((a,x)=>a+x.hours,0);let i=0,s=0,h=0;
  return L.map((x,k)=>{const a=i;h+=x.hours;while(i<D.length&&(i==a||k==L.length-1||s+w(D[i])/2<h/H*W)){s+=w(D[i]);i++}
    let e=D[Math.max(a,Math.min(i,D.length)-1)]||to;const dow=new Date(e+'T00:00').getDay(),sun=plusDays(e,dow<4?-dow:7-dow); // best on a Sunday: that is grading day
    if(k<L.length-1&&dow&&sun>D[a]&&daysBetween(sun,to)>=(L.length-1-k)*7){const j=D.indexOf(sun)+1;while(i<j)s+=w(D[i++]);while(i>j)s-=w(D[--i]);e=sun}
    return{...x,from:D[Math.min(a,D.length-1)],to:e}})}
const endDay=()=>day(plan().end,{day:'numeric',month:'long'});
// A date for every core client and grading: the hours of a belt spread over its days. A weekend day counts for 7 hours, a weekday for 2.
// A grading is on the last Sunday of its belt. scripts/build.py does the same sum for PLAN.md.
const PACE=[7,2,2,2,2,2,7],paceOf=d=>{const x=oddDays().find(x=>d>=x.from&&d<=x.to);return x?+x.h:PACE[new Date(d+'T00:00').getDay()]};
const weigh=D=>D.some(paceOf)?paceOf:()=>1; // no time at all in these days: share them evenly
let whenKey='',whenVal={};
function beltDays(p){const s=plusDays(p.to,-new Date(p.to+'T00:00').getDay()),end=s>=p.from?s:p.to,D=[];for(let d=p.from;d<=end;d=plusDays(d,1))D.push(d);return D}
function whenOf(id){const P=plan(),k=P.start+P.end+JSON.stringify(oddDays());if(k!=whenKey){whenKey=k;whenVal={};
  for(const p of P.phases){const D=beltDays(p),w=weigh(D),W=D.reduce((a,d)=>a+w(d),0),L=CR.cases.filter(c=>c.belt==p.belt&&c.type!='Stretch').sort((x,y)=>isGrading(x)-isGrading(y)),H=L.reduce((a,c)=>a+c.hours,0);let c=0;
    for(const x of L){c+=x.hours;let s=0;whenVal[x.id]=D.find(d=>(s+=w(d))/W*H>=c-.01)||D[D.length-1]}}}
  return whenVal[id]||''}
// the plan's hours up to and including a day
const planHours=t=>plan().phases.reduce((h,p)=>{const D=beltDays(p),w=weigh(D),W=D.reduce((a,d)=>a+w(d),0);return h+p.hours*D.filter(d=>d<=t).reduce((a,d)=>a+w(d),0)/W},0);
// how many days from today until d have time for the course
const freeDays=t=>{let n=0;for(let d=today();d<=t;d=plusDays(d,1))if(paceOf(d))n++;return n};
const whenSay=c=>{const w=whenOf(c.id);if(!w)return'';const n=daysBetween(today(),w);return n<0?`It was planned for ${day(w)}.`:n?`Planned until ${n==1?'tomorrow':day(w)}.`:'Planned for today.'};
// one kata and one randori a day, the same all day
const dayNo=()=>Math.max(0,daysBetween(CR.start,today()));
function kataToday(){const n=dayNo();const hc=CR.hypercare.filter(h=>cstat(CC(h.case))=='done');const k=n%3;
  if(k==1){const c=ticketOfDay();if(c)return{id:'T:'+c.id,t:'One support ticket',s:'“'+c.say+'”'}}
  if(k==2&&hc.length){const did=new Set(K.kata.filter(x=>x.d!=today()).map(x=>x.id)),left=hc.filter(h=>!did.has('H:'+h.id)),h=(l=>l[Math.floor(n/3)*7%l.length])(left.length?left:hc);return{id:'H:'+h.id,t:'A ticket from '+CC(h.case).name,s:h.who+' is back with a question.'}}
  const f=(n*5)%CR.quick.length;return{id:'Q:'+f,t:'Five quick looks',s:'A client says one line. You say where you look first.'}}
function randoriToday(){const kinds=[...new Set(CR.randori.map(r=>r.kind))];const kind=kinds[(dayNo()*5)%kinds.length];const i=CR.belts.findIndex(b=>!beltInfo(b.id).earned);const max=[1,1,2,3,3][i]||3; // all belts earned: the hard ones
  const did=new Set(K.randori.filter(r=>r.d!=today()).map(r=>r.id));const t=K.randori.find(r=>r.d==today());if(t){const c=CR.randori.find(r=>r.id==t.id);if(c)return c}
  const pool=CR.randori.filter(r=>r.kind==kind&&r.lv<=max&&(!r.after||cstat(CC(r.after))=='done'));return pool.find(r=>!did.has(r.id))||pool[dayNo()%pool.length]||CR.randori[0]}
const doneToday=l=>(K[l]||[]).find(x=>x.d==today());
// days with any practice: Library days, kata, randori, hours, milestones
function practiceDays(){const m=new Map();const add=(d,k,v)=>{if(!d)return;const o=m.get(d)||{h:0,k:0,r:0,x:0};o[k]+=v;m.set(d,o)};
  S.days.forEach(d=>add(d,'x',1));K.hours.forEach(x=>add(x.d,'h',+x.h||0));K.kata.forEach(x=>add(x.d,'k',1));K.randori.forEach(x=>add(x.d,'r',1));
  Object.values(K.cases).forEach(c=>Object.values(c.ms||{}).forEach(d=>add(d,'x',1)));return m}
function dayStreak(){const m=practiceDays();let d=today();if(!m.has(d))d=plusDays(d,-1);let n=0;while(m.has(d)){n++;d=plusDays(d,-1)}return n}
