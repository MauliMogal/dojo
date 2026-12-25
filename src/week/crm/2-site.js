// ---------- Frappe CRM: the site's own statuses, reasons, colleagues and old customers. The people who call are made up ----------
const KIT={id:'crm',app:'Frappe CRM',home:'/crm',spa:true,speed:'lead',round:true,
  worth:d=>d.doctype=='CRM Deal'?+d.expected_deal_value||+d.deal_value||0:0,
  nameOf:d=>d.doctype=='CRM Lead'?d.lead_name||d.name:d.doctype=='CRM Deal'?d.organization||d.name:d.title||d.name,
  uses:()=>[X.who,X.old&&{name:X.old.org},{name:X.stage},{name:X.won},{name:X.lost}],
  path:(dt,n)=>dt=='CRM Lead'?'/crm/leads'+(n?'/'+enc(n):''):dt=='CRM Deal'?'/crm/deals'+(n?'/'+enc(n):''):dt=='CRM Task'?'/crm/tasks':'/crm/notes',
  // what the page reads of each record, in one request
  fields:{'CRM Lead':['first_name','last_name','lead_name','organization','mobile_no','phone','email','status','lead_owner','_assign','converted','lost_reason'],'CRM Deal':['organization','lead','status','deal_value','expected_deal_value','expected_closure_date','lost_reason','deal_owner','_assign','closed_date'],'CRM Task':['title','status','due_date','assigned_to','reference_doctype','reference_docname'],'FCRM Note':['title','content','reference_doctype','reference_docname']},
  // leads that still come in from outside, and a phone that still rings
  async safety(may){if(!may('System Manager'))return[];const P=[],L=await soft(api.list('Lead Sync Source',['name'],[['enabled','=',1]]),[]);if(L.length)P.push(w('safe_sync',{list:L.slice(0,3).map(l=>l.name).join(', ')}));for(const d of ['CRM Twilio Settings','CRM Exotel Settings']){const s=await soft(api.doc(d,d),null);if(s&&+s.enabled)P.push(w('safe_phone',{list:d}))}return P},
  // one more round comes with other people
  other(){const i=(X.set+1)%PEOPLE.length;return{...X,set:i,P:PEOPLE[i]}}};
// people for the story: [first name, last name, organization, number, second number, email]
const PEOPLE=[[['Vikram','Salvi','Navrang Stores','90000 00011','','vikram@navrang.example'],['Anita','Rao','Anmol Traders','90000 00012','90000 00021','anita@anmol.example'],['Shubham','Deore','','90000 00013','','']],
  [['Farida','Contractor','Kiran General Stores','90000 00014','','farida@kiran.example'],['Joseph','Dsouza','Blue Anchor Bakery','90000 00015','90000 00025','joseph@blueanchor.example'],['Leena','Kulkarni','','90000 00016','','']],
  [['Harish','Nair','Lotus Hardware','90000 00017','','harish@lotus.example'],['Zubin','Irani','Marigold Textiles','90000 00018','90000 00028','zubin@marigold.example'],['Pooja','Sawant','','90000 00019','','']]];
const digits=s=>String(s||'').replace(/\D/g,'').slice(-10),full=p=>p[0]+' '+p[1],inList=(j,u)=>{try{return JSON.parse(j||'[]').includes(u)}catch(e){return false}};
const LAYOUT='crm.fcrm.doctype.crm_fields_layout.crm_fields_layout.';
async function readSite(){
  await readMe();const all=(dt,f,flt=[],n=200)=>soft(api.list(dt,f,flt,{n}),[]),names=r=>new Set((JSON.stringify(r||'').match(/"fieldname":\s?"(\w+)"/g)||[]).map(s=>s.split('"')[3]));
  const [ds,ls,why,set,us,side,data,must_,orgs]=await Promise.all([api.list('CRM Deal Status',['name','type','position']),all('CRM Lead Status',['name','type']),all('CRM Lost Reason',['name']),soft(api.doc('FCRM Settings','FCRM Settings'),{}),soft(api.ask('crm.api.session.get_users',{}),[]),soft(api.ask(LAYOUT+'get_sidepanel_sections',{doctype:'CRM Deal'}),null),soft(api.ask(LAYOUT+'get_fields_layout',{doctype:'CRM Deal',type:'Data Fields'}),null),soft(api.ask(LAYOUT+'get_fields_layout',{doctype:'CRM Deal',type:'Required Fields'}),null),older('CRM Organization',['name'],[])]);
  const D=ds.sort((a,b)=>a.position-b.position),of=(...t)=>D.filter(s=>t.includes(s.type)),shown=new Set([...names(side),...names(data),...names(must_)]);
  X.cur=set.currency||X.cur;X.open=of('Open','Ongoing').map(s=>s.name);X.kind=Object.fromEntries([...ls,...D].map(s=>[s.name,s.type]));X.kindD=Object.fromEntries(D.map(s=>[s.name,s.type]));
  X.stage=(of('Ongoing').find(s=>/propos|quot|offer/i.test(s.name))||of('Ongoing')[1]||of('Ongoing')[0]||of('Open')[1]||{}).name||'';X.won=(of('Won')[0]||{}).name||'';X.lost=(of('Lost')[0]||{}).name||'';
  X.closed=(ls.find(s=>s.type=='Lost'&&/unqual|not/i.test(s.name))||ls.find(s=>s.type=='Lost')||{}).name||'';X.price=(why.find(r=>/pric/i.test(r.name))||why.find(r=>/budget|cost/i.test(r.name))||{}).name||'';X.why=why.map(r=>r.name);
  // the amount has a field only when forecasting is on, or when somebody has put it on the screen
  X.must=names(must_).has('expected_deal_value');X.amt=shown.has('expected_deal_value')?'expected_deal_value':shown.has('deal_value')?'deal_value':'';
  // a colleague who also works in the CRM
  const L=(Array.isArray(us)&&Array.isArray(us[0])?(us[1]&&us[1].length>1?us[1]:us[0]):[]).filter(u=>u&&u.name!=X.me&&u.name!='Administrator'&&+u.enabled!=0&&(u.roles||[]).some(r=>/^Sales/.test(r))),U=L.length?L:(await all('User',['name','full_name'],[['enabled','=',1]],50)).filter(u=>!['Administrator','Guest',X.me].includes(u.name));
  const pick=L.find(u=>(u.roles||[]).includes('Sales User')&&!(u.roles||[]).includes('System Manager'))||L[0]||(L.length?null:U[0]);X.who=pick?{id:pick.name,name:pick.full_name||pick.name}:null;X.roles=(((Array.isArray(us)&&us[0]||[]).find(u=>u.name==X.me)||{}).roles)||null;X.names=Object.fromEntries([...(Array.isArray(us)&&us[0]||[]),...U].map(u=>[u.name,u.full_name||u.name]));
  // an old customer, if possible with a person
  const con=orgs&&orgs.length?await all('Contact',['name','full_name','first_name','last_name','company_name'],[['company_name','in',orgs.slice(0,60).map(o=>o.name)]],60):[],c=con.find(c=>c.company_name),o=c?c.company_name:orgs&&orgs[0]?orgs[0].name:'';X.old=o?{org:o,name:c?c.full_name||[c.first_name,c.last_name].filter(Boolean).join(' '):o}:null;
  const taken=new Set((orgs||[]).map(o=>o.name.toLowerCase()));X.set=Math.max(0,PEOPLE.findIndex(P=>!P.some(p=>p[2]&&taken.has(p[2].toLowerCase()))));X.P=PEOPLE[X.set];
  X.need=[...(X.won&&X.lost?[]:['fewWon']),...(X.open.length>1?[]:['fewOpen'])];return X}
// the picks stay the same for the whole week
function hold(p){const now={set:X.set,who:X.who?[X.who.id,X.who.name]:null,old:X.old?[X.old.org,X.old.name]:null};if(!p)return now;X.set=p.set;X.P=PEOPLE[p.set]||PEOPLE[0];if(p.who)X.who={id:p.who[0],name:p.who[1]};if(p.old)X.old={org:p.old[0],name:p.old[1]};return p}
