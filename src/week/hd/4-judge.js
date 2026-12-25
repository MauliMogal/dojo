// ---------- Helpdesk: is it right? Returns the points that are wrong, in plain words. An empty list means right ----------
const must=(m,f,got,want)=>{if(got!=want)m.push(got==null||got===''?w('x_no',{f,want}):w('x_is',{f,want,got}))};
function judge(d,x){const m=[];
  if(x.cust){const s=String(d.subject||'').trim();if(s.length<10||s.split(/\s+/).length<2)m.push(w('x_title',{want:x.title}));must(m,'Customer',d.customer,x.cust)}
  if(x.ref&&d.reference_name!=x.ref)m.push(w('x_into',{got:'#'+d.reference_name,want:'#'+x.ref}));if(x.ref&&plain(d.content).length<10)m.push(w('x_short'));
  if(x.art){if(String(d.title||'').trim().length<8)m.push(w('x_title2',{want:w('art_title')}));if(plain(d.content).length<15)m.push(w('x_short'));if(d.status!='Published')m.push(w('x_draft'))}
  if(x.prio)must(m,'Priority',d.priority,x.prio);if(x.type)must(m,'Ticket Type',d.ticket_type,x.type);if(x.team)must(m,'Team',d.agent_group,x.team);if(x.take&&!inList(d._assign,X.me))m.push(w('x_mine'));
  if(x.state&&(d.status_category||X.cat[d.status])!=x.state)m.push(w('x_state',{want:x.best,got:d.status}));
  if(x.into){if(!+d.is_merged)m.push(w('x_into',{got:w('x_none'),want:'#'+x.into}));else if(d.merged_with!=x.into)m.push(w('x_into',{got:'#'+d.merged_with,want:'#'+x.into}))}
  m.half=m.length==1&&(!!x.cust&&!d.customer||!!x.art&&d.status!='Published');return m} // the site asks for these two only after the first save
// how much a record looks like an answer to this message
const like=(d,x)=>(x.cust&&d.customer==x.cust?2:0)+(x.ref&&d.reference_name==x.ref?4:0)+(x.ref&&/has been merged with/.test(d.content||'')?-8:0)+(x.art&&d.status=='Published'?1:0);
// messages of Helpdesk, in plain words
const SAYS=[[/could not send the reply|unable to send e?-?mail|outgoing email account/i,'mail'],[/not permitted|no permission|insufficient permission/i,'perm',1],[/duplicate|already exists/i,'dup'],[/mandatory|required|can(?:no|')t be empty/i,'empty']];
