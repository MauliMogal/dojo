// ---------- the week in Helpdesk: who writes what, what must be there after it, and the steps to get there ----------
const cu=(i,ch)=>({n:X.c[i].name||X.c[i].org,ch:w(ch),k:'c'}),own=(k,ch)=>({n:w(k),ch:w(ch),k:'o'}),TK='HD Ticket',no=t=>'#'+t.name;
const tickSteps=(i,title)=>[{t:w('p_new',{menu:'Tickets'}),open:{path:'/helpdesk/tickets'},btn:'Create$',ok:d=>!!d||desk.has('Subject')},stFld('Subject',w(title),'',{ok:d=>(d?d.subject:desk.val('Subject')||'').length>9}),{t:w('p_said',{label:'Description'}),lab:'Description',ok:d=>!!d||desk.val('Description').length>9},stBtn('Create ticket'),
  {t:w('p_side',{label:'Customer',v:X.c[i].org}),lab:'Customer',ok:d=>!!d&&d.customer==X.c[i].org}];
const newTick=(id,day,i,ch,open,title,more={})=>({id,day,job:'tick',dt:()=>TK,go:()=>({who:ch=='own'?own('owner','chOffice'):cu(i,ch),open:w(open,{name:X.c[i].name||X.c[i].org,org:X.c[i].org}),want:{cust:X.c[i].org,title:w(title)},how:tickSteps(i,title)}),...more});
// a field on the right side of a ticket
const side=(t,label,v,ok)=>[stRec(TK,t.name,no(t)),{t:w('p_side',{label,v}),lab:label,ok}];
const state=(t,to,k='p_status')=>[stRec(TK,t.name,no(t)),{get t(){return w(k,{btn:statusNow(t),item:to})},get btn(){return statusNow(t)},item:to,first:1,ok:d=>d.status==to}];
// the newest version has one box for both, and it remembers what you used last. So look which button is there: Send, or Comment
const mailBox=()=>!!desk.ed()&&!!desk.btn('Send$'),noteBox=()=>!!desk.ed()&&!desk.btn('Send$');
const say=(t,k)=>[stRec(TK,t.name,no(t)),{t:w('h_reply'),btn:'Email$|Send a reply|Reply$',ok:d=>!!d||mailBox()},{t:w(k),ed:1,ok:d=>!!d||!!desk.ed()&&desk.ed().innerText.trim().length>9},stBtn('Send$',null,{t:w('s_press',{v:'Send'})})];
const fresh=x=>x.now&&!past?{gone:'dep'}:x; // nothing to do: it stands like that already
const change=(id,day,job,after,go,more={})=>({id,day,job,on:1,after,what:'change',dt:()=>TK,go,...more});

const WEEK=[
  newTick('tick1',0,0,'chPhone','tick_open','tick_title'),
  change('prio1',0,'prio',['tick1'],c=>fresh({now:c.tick1.priority==X.urgent.name,who:cu(0,'chWa'),open:w('prio_open'),want:{on:c.tick1.name,look:['priority'],prio:X.urgent.name},how:side(c.tick1,'Priority',X.urgent.name,d=>d.priority==X.urgent.name)}),{off:()=>X.urgent?'':'lo_off'}),
  change('take1',0,'take',['tick1'],c=>fresh({now:inList(c.tick1._assign,X.me),who:own('owner','chOffice'),open:w('take_open',{org:X.c[0].org}),want:{on:c.tick1.name,look:['_assign'],take:1},how:side(c.tick1,'Assignee',X.names[X.me]||X.name,d=>inList(d._assign,X.me))})),
  {id:'reply1',day:0,job:'reply',after:['tick1'],dt:()=>'Communication',also:()=>['Comment'],off:()=>X.skip||X.mail?'':'lo_mail',oops:(x,L)=>{const d=L.find(d=>d.comment_type&&d.reference_name==x.ref);return d&&{doc:d,miss:[w('x_in')],quiet:1}},go:c=>({who:cu(0,'chMail'),open:w('reply_open'),want:{ref:c.tick1.name,shown:no(c.tick1)},how:say(c.tick1,'h_write')})},
  {id:'hask1',day:0,job:'hask',ask:'num',dt:()=>TK,go:()=>({who:own('owner','chPhone'),open:w('hask1_open'),want:{sum:'open'},how:[{t:w('s_open',{name:'`Tickets`'}),open:{path:'/helpdesk/tickets'}},{t:w('p_count',{v:w('h_state',{v:'`Equals`, `Open`'})})}]})},

  newTick('tick2',1,1,'chMail','tick2_open','tick2_title'),
  change('type1',1,'type',['tick2'],c=>fresh({now:c.tick2.ticket_type==X.type.name,who:own('owner','chOffice'),open:w('type_open',{org:X.c[1].org,type:X.type.name}),want:{on:c.tick2.name,look:['ticket_type'],type:X.type.name},how:side(c.tick2,'Ticket Type',X.type.name,d=>d.ticket_type==X.type.name)}),{off:()=>X.type?'':'lo_type'}),
  {id:'inner1',day:1,job:'inner',after:['tick1'],dt:()=>'Comment',also:()=>['Communication'],oops:(x,L)=>{const d=L.find(d=>d.sent_or_received&&d.reference_name==x.ref);return d&&{doc:d,miss:[w('x_out')],quiet:1}},go:c=>({who:own('owner','chPhone'),open:w('inner_open',{org:X.c[0].org}),want:{ref:c.tick1.name,shown:no(c.tick1)},
    how:[stRec(TK,c.tick1.name,no(c.tick1)),{t:w('h_comment'),btn:'Comment$|Send a reply',ok:d=>!!d||noteBox()},{t:w('h_inner'),ed:1,ok:d=>!!d||!!desk.ed()&&desk.ed().innerText.trim().length>9},stBtn('Comment$',null,{t:w('s_press',{v:'Comment'})})]})},
  change('team1',1,'team',['tick2'],c=>fresh({now:c.tick2.agent_group==X.team.name,who:own('owner','chWa'),open:w('team_open',{org:X.c[1].org,team:X.team.name}),want:{on:c.tick2.name,look:['agent_group'],team:X.team.name,lost:1},how:side(c.tick2,'Team',X.team.name,d=>d.agent_group==X.team.name)}),{off:()=>X.team?'':'lo_team'}),

  newTick('tick3',2,0,'own','tick3_open','tick3_title'),
  change('merge1',2,'merge',['tick1','tick3'],c=>({who:own('owner','chOffice'),open:w('merge_open',{org:X.c[0].org}),want:{on:c.tick3.name,into:c.tick1.name,look:['is_merged']},how:[stRec(TK,c.tick3.name,no(c.tick3)),stMenu('More actions','Merge Ticket',()=>desk.has('Select Ticket')||!!desk.btn('Select Ticket'),'h_more'),{t:w('h_pick',{v:no(c.tick1)}),btn:'Select Ticket',ok:d=>+d.is_merged}]}),{also:()=>[TK]}),
  change('wait1',2,'wait',['tick1'],c=>fresh({now:X.cat[c.tick1.status]=='Paused',who:cu(0,'chPhone'),open:w('wait_open'),want:{on:c.tick1.name,look:['status'],state:'Paused',best:X.wait.name},how:state(c.tick1,X.wait.name,'h_wait')}),{off:()=>X.wait?'':'lo_off'}),

  change('solve1',3,'solve',['tick1'],c=>fresh({now:X.cat[c.tick1.status]=='Resolved',who:cu(0,'chWa'),open:w('solve_open'),want:{on:c.tick1.name,look:['status'],state:'Resolved',best:X.solved.name},how:state(c.tick1,X.solved.name)}),{off:()=>X.solved?'':'lo_off'}),
  change('again1',3,'again',['tick1','solve1'],c=>fresh({now:X.cat[c.tick1.status]!='Resolved',who:cu(0,'chPhone'),open:w('again_open'),want:{on:c.tick1.name,look:['status'],state:'Open',best:X.open[0]},how:state(c.tick1,X.open[0])}),{may:['solve1'],also:()=>[TK],oops:(x,L)=>{const d=L.find(d=>d.doctype==TK&&d.name!=x.on);return d&&{doc:d,miss:[w('x_again',{want:'#'+x.on})],quiet:1}}}),
  {id:'art1',day:3,job:'article',dt:()=>'HD Article',go:()=>({who:own('owner','chOffice'),open:w('art_open'),want:{art:1},how:[{t:w('h_kb'),open:{path:'/helpdesk/kb'},btn:'Create$',item:'Article',ok:d=>!!d||desk.path()[0]=='articles'},stFld('Title',w('art_title'),'',{ok:d=>(d?d.title:desk.val('Title')).length>7}),{t:w('h_text'),ed:1,ok:d=>!!d||!!desk.ed()&&desk.ed().innerText.trim().length>14},stBtn('Create$',null,{t:w('s_press',{v:'Create'})}),stBtn('Publish',d=>!!d&&d.status=='Published',{t:w('h_publish')})]})},
  {id:'reply2',day:3,job:'reply',after:['tick1'],dt:()=>'Communication',also:()=>['Comment'],off:()=>X.skip||X.mail?'':'lo_mail',oops:(x,L)=>{const d=L.find(d=>d.comment_type&&d.reference_name==x.ref);return d&&{doc:d,miss:[w('x_in')],quiet:1}},go:c=>({who:cu(0,'chMail'),open:w('reply2_open'),want:{ref:c.tick1.name,shown:no(c.tick1)},how:say(c.tick1,'reply2_help')})},

  {id:'hask2',day:4,job:'hask',ask:'num',dt:()=>TK,go:()=>({who:own('owner','chPhone'),open:w('hask2_open'),want:{sum:'today'},how:[{t:w('s_open',{name:'`Tickets`'}),open:{path:'/helpdesk/tickets'}},{t:w('p_count',{v:w('p_today')})}]})},
  {id:'hask3',day:4,job:'hask',ask:'pick',dt:()=>TK,go:async()=>{const N={};(await openTicks()).forEach(t=>{if(t.customer)N[t.customer]=(N[t.customer]||0)+1});const L=Object.keys(N).sort((a,b)=>N[b]-N[a]);if(L.length<2||N[L[0]]==N[L[1]])return{gone:'dep'};
    return{who:own('owner','chPhone'),open:w('hask3_open'),want:{pick:[L[0]],opts:L.slice(0,4).sort()},how:[{t:w('s_open',{name:'`Tickets`'}),open:{path:'/helpdesk/tickets'}},{t:w('h_group')}]}}},
];
const openTicks=()=>api.list(TK,['name','customer','status_category'],[['status_category','=','Open']],{n:5000});
// the right answers to a number question. A login counts what it may see
async function sums(k){if(k=='open')return[(await openTicks()).length];const L=await api.list(TK,['name','is_merged'],[['creation','>=',siteTime(Date.now()).slice(0,10)+' 00:00:00']],{n:5000});return[L.length,L.filter(t=>!+t.is_merged).length]}
