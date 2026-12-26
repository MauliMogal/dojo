// ---------- the site. This page only reads: every call is a GET, with the login of the person in front of the screen ----------
const enc=encodeURIComponent,num=(n,d=2)=>(+n||0).toLocaleString(X.cur=='INR'?'en-IN':'en-US',{maximumFractionDigits:d}),near=(a,b,t=1)=>Math.abs((+a||0)-(+b||0))<=t;
async function GET(u){const r=await fetch(u,{headers:{Accept:'application/json'},credentials:'same-origin',cache:'no-store'});if(!r.ok)throw Object.assign(new Error('HTTP '+r.status),{status:r.status});return r.json()}
let api={
  user:async()=>(await GET('/api/method/frappe.auth.get_logged_user')).message,
  list:async(dt,fields,filters=[],o={})=>(await GET('/api/resource/'+enc(dt)+'?'+new URLSearchParams({fields:JSON.stringify(fields),filters:JSON.stringify(filters),order_by:o.order||'creation asc',limit_page_length:o.n||200}))).data||[],
  doc:async(dt,name)=>(await GET('/api/resource/'+enc(dt)+'/'+enc(name))).data,
  ask:async(path,args)=>(await GET('/api/method/'+path+'?'+new URLSearchParams(args))).message, // a question that the site's own forms ask too
};
const soft=(p,d)=>p.catch(()=>d);
const cookie=k=>{const m=document.cookie.match('(?:^|; )'+k+'=([^;]*)');return m?decodeURIComponent(m[1]):''};
const money=n=>{try{return new Intl.NumberFormat(X.cur=='INR'?'en-IN':'en-US',{style:'currency',currency:X.cur||'INR',currencyDisplay:'narrowSymbol',...(KIT.round?{maximumFractionDigits:0}:{})}).format(+n||0)}catch(e){return num(n)}};
const same=(a,b)=>String(a||'').replace(/\W/g,'').toLowerCase()==String(b||'').replace(/\W/g,'').toLowerCase();

// X holds what the week uses: things and people of the site itself. KIT says what is different from app to app
let X={cur:'INR'};
const today=(d=new Date())=>d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');
const dmy=s=>{const [y,m,d]=String(s).slice(0,10).split('-');return X.date=='mm-dd-yyyy'?`${m}-${d}-${y}`:X.date=='yyyy-mm-dd'?`${y}-${m}-${d}`:`${d}-${m}-${y}`};
const plusDays=(n,from)=>{const d=from?new Date(from+'T12:00'):new Date();d.setDate(d.getDate()+n);return today(d)};
const dayText=(s,o)=>new Date(s+'T12:00').toLocaleDateString(PLAN.lang&&PLAN.lang!='en'?PLAN.lang:'en-GB',o||{weekday:'long',day:'numeric',month:'long'}).replace(',','');
// who is there, and a list that keeps to things from before the week when there are enough of them
async function readMe(){const me=await api.user();if(!me||me=='Guest')throw Object.assign(new Error('guest'),{guest:true});
  const boot=desk.boot(),def=(boot&&boot.sysdefaults)||{};X={me,name:PLAN.name||cookie('full_name')||me.split('@')[0],cur:def.currency||'INR',date:def.date_format||'dd-mm-yyyy',can:boot&&boot.user?boot.user.can_create:null,wr:boot&&boot.user?boot.user.can_write:null};return def}
// when this person's week began, and what they made since
const began=()=>(store.get(key())||{}).start||siteTime(PLAN.start||Date.now()),ofWeek=d=>d.owner==X.me&&d.creation>=began();
const before=()=>[['creation','<=',began()]];
const older=async(dt,f,flt)=>{const b=before();let r=await soft(api.list(dt,f,[...flt,...b]),null);if(r&&!r.length&&b.length)r=await soft(api.list(dt,f,flt),null);return r};
// what could still leave this copy, or come in: real e-invoices, emails, webhooks. A login sees only what its roles allow
async function safety(){const b=desk.boot(),R=X.roles||b&&b.user&&b.user.roles,may=(...L)=>!R||L.some(r=>R.includes(r)),boss=may('System Manager'),get=(ok,f)=>ok?soft(f(),null):null,P=[],names=L=>L.slice(0,4).map(m=>m.name).join(', ');
  const [g,out,inn,hook,own]=await Promise.all([get(X.india&&may('System Manager','Accounts Manager','Accounts User'),()=>api.doc('GST Settings','GST Settings')),get(boss,()=>api.list('Email Account',['name'],[['enable_outgoing','=',1]])),get(boss,()=>api.list('Email Account',['name'],[['enable_incoming','=',1]])),get(boss,()=>api.list('Webhook',['name'],[['enabled','=',1]])),KIT.safety?soft(KIT.safety(may),[]):[]]);
  if(g&&+g.enable_api&&!+g.sandbox_mode&&(+g.enable_e_invoice||+g.enable_e_waybill))P.push(w('safe_gst'));
  if(out&&out.length)P.push(w('safe_mail',{list:names(out)}));if(inn&&inn.length)P.push(w('safe_in',{list:names(inn)}));if(hook&&hook.length)P.push(w('safe_hook',{n:hook.length}));
  return{boss:!!hook,points:P.concat(own)}}
