// ---------- Helpdesk: the site's own customers, colleagues, teams, types and statuses. What the customers say is made up ----------
const KIT={id:'hd',app:'Helpdesk',home:'/helpdesk',spa:true,speed:'tick',round:true,
  nameOf:d=>d.doctype=='HD Ticket'?'#'+d.name+' '+(d.subject||''):d.doctype=='HD Article'?d.title:w('t_'+d.doctype,{n:d.reference_name}),
  uses:()=>[...X.c.map(c=>({name:c.org})),X.team,X.type,X.urgent,X.wait,X.solved],
  path:(dt,n)=>dt=='HD Article'?'/helpdesk/kb'+(n?'/articles/'+enc(n):''):'/helpdesk/tickets'+(n?'/'+enc(n):''),
  // what the page reads of each record, in one request
  fields:{'HD Ticket':['subject','customer','status','status_category','priority','ticket_type','agent_group','_assign','is_merged','merged_with'],Communication:['reference_name','content','sent_or_received'],Comment:['reference_name','content','comment_type'],'HD Article':['title','status','content']},
  only:{Communication:[['reference_doctype','=','HD Ticket'],['sent_or_received','=','Sent']],Comment:[['reference_doctype','=','HD Ticket'],['comment_type','=','Comment']]},
  safety:async may=>may('System Manager')&&!X.skip&&X.mail?[w('safe_reply')]:[],
  // two tickets merged the other way round are fine too: from now on the other one is the case
  early(t,x){if(!x.into)return null;const a=(D['HD Ticket']||new Map()).get(x.into);return a&&+a.is_merged&&a.merged_with==x.on?{state:'right',doc:D['HD Ticket'].get(x.on)||{name:x.on},miss:[],swap:1}:null},
  after(t,d){const x=t.x&&t.x.want;if(x&&x.into){const a=(D['HD Ticket']||new Map()).get(x.into);if(a&&+a.is_merged&&a.merged_with==x.on){const r=RUN.find(r=>S.doc[r.uid]==x.into);if(r){S.doc[r.uid]=x.on}}}},
  // one more round comes with the customers the other way round
  other:()=>({...X,c:X.c.slice().reverse()})};
const plain=h=>String(h||'').replace(/<[^>]*>/g,' ').replace(/&nbsp;/g,' ').replace(/\s+/g,' ').trim(),inList=(j,u)=>{try{return JSON.parse(j||'[]').includes(u)}catch(e){return false}};
async function readSite(){
  await readMe();const all=(dt,f,flt=[],n=200)=>soft(api.list(dt,f,flt,{n}),[]);
  const [st,pr,ty,teams,agents,me,cfg,mail,cust]=await Promise.all([api.list('HD Ticket Status',['name','category','enabled','order']),all('HD Ticket Priority',['name','level']),all('HD Ticket Type',['name','is_system','disabled']),all('HD Team',['name','disabled']),all('HD Agent',['name','agent_name','is_active']),soft(api.ask('helpdesk.api.auth.get_user',{}),{}),soft(api.ask('helpdesk.api.config.get_config',{}),{}),all('Email Account',['name'],[['enable_outgoing','=',1]]),older('HD Customer',['name'],[])]);
  const L=st.filter(s=>+s.enabled!=0).sort((a,b)=>a.order-b.order),of=c=>L.filter(s=>s.category==c),one=s=>s?{name:s.name}:null;
  X.open=of('Open').map(s=>s.name);X.wait=one(of('Paused')[0]);X.solved=one(of('Resolved').find(s=>/solv/i.test(s.name))||of('Resolved')[0]);X.cat=Object.fromEntries(L.map(s=>[s.name,s.category]));
  X.urgent=one(pr.find(p=>p.level=='Urgent')||pr.find(p=>/urgent/i.test(p.name))||pr.find(p=>/high/i.test(p.name)));
  const T=ty.filter(t=>!+t.disabled&&!+t.is_system);X.type=one(T.find(t=>/quest|quer|enquir|request/i.test(t.name))||T[0]);
  const mine=(me&&me.user_teams)||[];const TM=teams.filter(t=>!+t.disabled),not=TM.filter(t=>!mine.includes(t.name));X.team=TM.length>1?one(not.find(t=>/expert|service|product|techn|repair/i.test(t.name))||not[0]||TM[1]):null;
  X.skip=cfg&&+cfg.skip_email_workflow?1:0;X.mail=mail.length;X.roles=me&&me.is_admin?['System Manager']:[];X.agent=agents.some(a=>a.name==X.me&&+a.is_active!=0)||!!(me&&me.is_agent);X.names=Object.fromEntries(agents.map(a=>[a.name,a.agent_name||a.name]));
  // two customers, if possible with a person
  const C=[];for(const c of (cust||[]).slice(0,12)){const d=await soft(api.doc('HD Customer',c.name),null),p=d&&(d.contacts||[]).map(r=>r.contact_name||r.contact).find(Boolean);let n='';if(p){const k=(await all('Contact',['name','full_name','first_name','last_name'],[['name','=',p]],1))[0];n=k?k.full_name||[k.first_name,k.last_name].filter(Boolean).join(' '):p}C.push({org:c.name,name:n});if(C.filter(c=>c.name).length>1)break}
  C.sort((a,b)=>(b.name?1:0)-(a.name?1:0));
  C.forEach((c,i)=>c.name=c.name||['Meera Joshi','Arjun Pillai','Rukmini Das'][i%3]); // a customer without a person gets a made-up one
  X.c=C.slice(0,2);X.need=[...(X.c.length>1?[]:['fewCust']),...(X.agent?[]:['fewAgent'])];return X}
// the picks stay the same for the whole week
function hold(p){const now={c:X.c.map(c=>[c.org,c.name]),team:X.team&&X.team.name,type:X.type&&X.type.name};if(!p)return now;X.c=p.c.map(([org,name])=>({org,name}));if(p.team)X.team={name:p.team};if(p.type)X.type={name:p.type};return p}
