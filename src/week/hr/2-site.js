// ---------- Frappe HR: the site's own people, leave types, shifts and salary structures ----------
const KIT={id:'hr',app:'Frappe HR',home:'/desk',saved:['Employee'],speed:'leave',round:true,
  worth:d=>d.doctype=='Salary Slip'?+d.rounded_total||+d.net_pay||0:+d.grand_total||+d.total_claimed_amount||+d.amount||0,
  nameOf:d=>d.doctype=='Employee'&&d.employee_name||d.name,
  uses:()=>[...(X.L?[X.L.e,{name:X.L.t}]:[]),X.e2,X.e3,X.e4,X.e5,X.shift&&{name:X.shift}],
  // one more round comes with other people
  other(){const L=X.L2||X.L,E=[X.e3,X.e4,X.e5,X.e2],n=NEW.findIndex(p=>p[0]==X.new[0]);return{...X,L,e2:E[0],e3:E[1],e4:E[2],e5:E[3],new:NEW[(n+1)%NEW.length],mob:'90000 00022'}}};
// new colleagues for the story. The page takes one whose name is not on the site
const NEW=[['Meera','Kamat','Female','1998-03-12'],['Rohit','Salunke','Male','1996-11-05'],['Zoya','Merchant','Female','1999-07-21']];
const LD='hrms.hr.doctype.leave_application.leave_application.get_leave_details',first=n=>String(n||'').split(' ')[0],bare=n=>String(n||'').replace(/ - [^-]*$/,'');
const isOff=d=>X.hol.size?X.hol.has(d):new Date(d+'T12:00').getDay()==0;
const workdays=(from,n,max=70)=>{const L=[];for(let i=from;i<from+max&&L.length<n;i++){const d=plusDays(i);if(!isOff(d))L.push(d)}return L};
const isAway=(e,a,b=a)=>X.away.some(l=>l.employee==e&&l.from_date<=b&&l.to_date>=a),hasDays=(e,t,a,b=a)=>X.alloc.some(l=>l.employee==e&&l.leave_type==t&&l.from_date<=a&&l.to_date>=b);
const daysLeft=async(e,t,d)=>{const r=await soft(api.ask(LD,{employee:e,date:d}),null),x=r&&r.leave_allocation&&r.leave_allocation[t],used=X.week.filter(l=>l.employee==e&&l.leave_type==t&&l.docstatus==1&&l.status=='Approved').reduce((s,l)=>s+(+l.total_leave_days||0),0);return x?+x.remaining_leaves+used:null};
// somebody with enough leave, and days on which they would work. It asks the site for the balance of a few people at most
async function leaveFor(skip,days,from,types=X.types){let tries=0;for(const a of workdays(from,24)){const b=days==2?plusDays(1,a):a;if(b!=a&&isOff(b))continue;
    for(const e of X.emps)if(!skip.includes(e.id)&&!isAway(e.id,a,b))for(const t of types)if(hasDays(e.id,t,a,b)){if(await daysLeft(e.id,t,a)>=days)return{e,t,a,b};if(++tries>9)return null}}return null}

async function readSite(){
  const def=await readMe(),EF=['name','employee_name','first_name','department','user_id','company','cell_number','relieving_date','date_of_joining','modified','modified_by'],all=(dt,f,flt=[],n=200)=>soft(api.list(dt,f,flt,{n}),[]);
  const [co,emps,types,shifts,claims,comps,pay,alloc,away,hla]=await Promise.all([api.list('Company',['name','abbr','default_currency','country']),older('Employee',EF,[['status','=','Active']]),all('Leave Type',['name','is_lwp','is_compensatory','is_optional_leave','is_earned_leave']),all('Shift Type',['name'],[],30),all('Expense Claim Type',['name'],[],40),all('Salary Component',['name'],[['type','=','Earning'],['disabled','=',0]],80),
    all('Salary Structure Assignment',['employee','from_date'],[['docstatus','=',1]],900),all('Leave Allocation',['employee','leave_type','from_date','to_date'],[['docstatus','=',1],['to_date','>=',today()]],900),all('Leave Application',['employee','from_date','to_date','leave_type','status','docstatus','total_leave_days','owner','creation'],[['docstatus','<',2],['to_date','>=',plusDays(-10)]],500),all('Holiday List Assignment',['holiday_list','assigned_to'],[['docstatus','=',1],['applicable_for','=','Company']],20)]);
  const E=emps||[],size=x=>E.filter(e=>e.company==x.name).length,c=(size(co.find(x=>x.name==def.company)||{})>2&&co.find(x=>x.name==def.company))||co.slice().sort((a,b)=>size(b)-size(a))[0];if(!c)throw new Error('no company');
  const C=await soft(api.doc('Company',c.name),{});
  Object.assign(X,{co:c.name,abbr:c.abbr,cur:c.default_currency||X.cur,india:c.country=='India',alloc,hol:new Set(),types:[]});
  // on another computer: the same people again, although this week has changed their days
  X.away=away.filter(l=>!ofWeek(l));X.week=away.filter(ofWeek);
  // holidays of the company, so that nobody asks for leave on a Sunday
  const HL=[...new Set([C.default_holiday_list,...hla.filter(h=>h.assigned_to==c.name).map(h=>h.holiday_list)].filter(Boolean))].slice(0,3);
  for(const h of await Promise.all(HL.map(n=>soft(api.doc('Holiday List',n),{}))))(h.holidays||[]).forEach(d=>X.hol.add(d.holiday_date));
  // people: first those with leave days and a salary. Not the person who plays, and nobody who leaves
  const paid=new Set(pay.filter(p=>p.from_date<=plusDays(31)).map(p=>p.employee)),given=new Set(alloc.map(a=>a.employee)),rank=e=>(given.has(e.name)?0:2)+(paid.has(e.name)?0:1);
  X.emps=E.filter(e=>e.company==c.name&&e.user_id!=X.me&&(!e.relieving_date||e.modified_by==X.me&&e.modified>=began())&&e.date_of_joining<=today()).sort((a,b)=>rank(a)-rank(b)).slice(0,60).map(e=>({id:e.name,name:e.employee_name,dept:e.department||'',mob:e.cell_number||'',doj:e.date_of_joining,paid:paid.has(e.name)}));
  const ok=types.filter(t=>!t.is_lwp&&!t.is_compensatory&&!t.is_optional_leave),many=t=>alloc.filter(a=>a.leave_type==t.name).length;X.types=ok.sort((a,b)=>many(b)-many(a)).map(t=>t.name);
  X.give=(ok.find(t=>!t.is_earned_leave&&many(t))||ok.find(t=>!t.is_earned_leave)||{}).name||'';
  X.L=await leaveFor([],2,7)||await leaveFor([],2,2);X.L2=X.L&&await leaveFor([X.L.e.id],2,7);
  const rest=X.emps.filter(e=>!X.L||e!=X.L.e),at=i=>rest.length?rest[i%rest.length]:X.emps[0];X.e2=at(0);X.e3=at(1);X.e4=[at(2),at(3),at(0)].find(e=>e&&e.paid)||at(2);X.e5=at(4)==X.e2?at(3):at(4);
  X.shifts=shifts.map(s=>s.name);X.shift=X.shifts.length>1?X.shifts[X.shifts.length-1]:'';X.comps=comps.map(p=>p.name);
  // kinds of expenses that have an account in this company
  const usual=n=>/travel|taxi/i.test(n)?2:/food|meal/i.test(n)?1:0,kinds=[...claims].sort((a,b)=>usual(b.name)-usual(a.name)).slice(0,6),docs=await Promise.all(kinds.map(k=>soft(api.doc('Expense Claim Type',k.name),{})));
  X.kinds=docs.filter(d=>(d.accounts||[]).some(a=>a.company==c.name&&a.default_account)).map(d=>d.name).slice(0,2);X.payable=C.default_expense_claim_payable_account||'';
  X.new=NEW.find(p=>!E.some(e=>same(e.employee_name,p[0]+p[1])))||NEW[0];X.mob='90000 00021';
  X.need=X.emps.length<3?['fewEmp']:[];return X}
// the picks stay the same for the whole week
function hold(p){const id=e=>e?e.id:'',now={L:X.L?[X.L.e.id,X.L.t,X.L.a,X.L.b]:null,L2:X.L2?[X.L2.e.id,X.L2.t,X.L2.a,X.L2.b]:null,e2:id(X.e2),e3:id(X.e3),e4:id(X.e4),e5:id(X.e5),nw:X.new[0],sh:X.shift};if(!p)return now;const E=i=>X.emps.find(e=>e.id==i);
  for(const k of ['L','L2'])X[k]=p[k]&&E(p[k][0])?{e:E(p[k][0]),t:p[k][1],a:p[k][2],b:p[k][3]}:X[k];for(const k of ['e2','e3','e4','e5'])X[k]=E(p[k])||X[k];X.new=NEW.find(n=>n[0]==p.nw)||X.new;if(X.shifts.includes(p.sh))X.shift=p.sh;return p}
