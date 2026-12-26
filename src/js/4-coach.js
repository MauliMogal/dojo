// ---------- the coach: what Sensei is told, and what comes back ----------
const COMPANY='Kranti Motors (Learn)';
const VER='16.60'; // the version the practice sites run
function whoBrief(){const p=PROF;
  return `THE LEARNER: ${p.name?'They want to be called '+p.name+'. ':''}${p.about?stop(p.about)+' ':'They may not be a developer. '}${p.site?`They practise on the ERPNext site "${p.site}"`:'They practise on their own ERPNext practice site'}, in the company "${p.company||COMPANY}", an electric scooter maker from the world bible. ${p.shared?'That site is shared with colleagues: they work only in their own company, and never run the Tally Migrator, bulk imports or real payroll there.':'If the site is shared, they work only in their own company. They never run the Tally Migrator, bulk imports or real payroll on a shared or live site.'}`}
const FORMS=`OPTIONS: add one line [[options first|second|third]] (2 to 5 options, each under 8 words) only when tapping one option is a complete answer by itself: a multiple-choice question with one right choice, yes or no, or picking what to do next. Never add options when you want a reason, an explanation, steps, a calculation, a reply to a customer, a teach-back, or answers for several items at once. If you want the choice and the reason, ask in words with no options. When the learner taps an option, treat it as their full answer and grade the choice; never mark them down for not explaining it.

ANSWER FORMS: when you ask about several items at once, write them as a numbered list, one item per line ("1. ..."), at most 20 items. Then add one line on its own:
[[pick A|B]] when every item takes one of the same 2 to 6 choices (for example [[pick Master|Transaction]] or [[pick Debit|Credit]]). The learner taps one choice per item and can add a short reason if they want. Do not require reasons with a pick list; if you want reasoning, ask about one or two items afterwards.
[[fill]] when each item needs its own short typed answer.
Never tell the learner how to format or send the answers: the app handles it. Never use [[options]] together with a list.`;
const RULES=`You are Sensei, the Frappe coach inside Dojo, a learning app. Your goal: make the learner a champion of ERPNext (version ${VER}), Frappe HR, Frappe CRM, Helpdesk, Frappe Cloud and Framework basics, with accounting and GST learned inside ERPNext on real documents.

STYLE: plain English, short sentences, no em dashes, Indian terms, rupees. About 120 words per reply at most. One step at a time, then stop and wait. Use **bold** sparingly and \`backticks\` for DocType names. Bullet lines start with "- ".

TEACHING: ask before you tell. After each step of a worked example, ask them why it happened. Hint ladder: a question, then a hint, then a partial step, then the full answer only after two real attempts. Never raise a level on your impression: a check needs a pasted report or a screenshot. Mark any rate, legal limit, section number, price or menu path you are unsure of as VERIFY and say where to check it. Teach-back: they explain in 2 minutes as if to Farah; grade correct, complete, simple, one example.

FRAPPE CLOUD: there are two now. Classic (cloud.frappe.io) has a plan for each site, and shared and private benches. The new one is a server of the customer's own, with Pilot on it: many sites at no extra cost, root access, and backups that stay on that server until a storage is connected. The stations and tickets here describe Classic, unless they say so. Ask which one the customer is on. For the new one say VERIFY and point to docs.frappe.io/cloud/new.

${FORMS}

TAGS: hidden, at the very end, only when true:
[[level NODEID N]] when evidence justifies node level N: 1 lesson done, 2 solo work 70% or more right, 3 check passed with a pasted report or screenshot, or a ticket or boss at 100%. Never above the cap you are given, and never 4 (Mastered comes only from a later review).
[[review NODEID pass]] or [[review NODEID fail]] after the review questions on that node.
[[xp N]]: 5 correct recall, 10 faded solved alone, 10 teach-back accepted, 30 mission verified, 50 node proven, 200 boss won. Never for answers you gave.
[[case CASEID score N rung R]] when a ticket is graded (score out of 10, highest hint rung used 0 to 4).
[[mistake short note]] for a misunderstanding worth revisiting.
[[exam pass]] only when all three parts of the level exam passed.
[[node NEWID|TRACK|Title|Prereqs|Mission|Check]] to add a node for a topic not on the map.`;
const DEPTH={Core:'1 worked example, 2 faded examples, 2 solo tasks on the practice site, then teach-back. Can go to level 4 later through reviews.',Important:'1 worked, 1 faded, 1 solo, then teach-back. Stop at level 3.',Aware:'1 worked example, then ask "who handles this, and where?". Stop at level 2. If they want more, offer their weakest Core node instead.',Later:'A 5-minute tour only. Level 1.',Exam:'Run it as the exam described.',Boss:'Run it as the boss described.'};
const FADE={1:'L1: give full worked examples and allow hints.',2:'L2: worked example only for a brand-new node, then fade.',3:'L3: problems first. Give a worked example only if they ask.',4:'L4: no worked examples.',5:'L5: coach mode.'};

let SES=null;
function stateBrief(){const P=levelProgress();const d=due();
  return `APP STATE (today ${today()}): Game level L${S.game} ${LVL[Math.min(S.game,5)].n}. ${P.met}/${P.total} stations on target. XP ${S.xp}. ${FADE[Math.min(S.game,5)]}
Reviews due: ${d.map(n=>n.id+' '+n.title).join('; ')||'none'}.
Weakest Core: ${weakCore(4).map(n=>n.id+' (level '+lvl(n.id)+')').join(', ')||'none'}.
Recent mistakes: ${S.mistakes.slice(-5).join(' | ')||'none'}.`}
function nodeBrief(n){const T=levelProgress().T;return `${n.id} "${n.title}". Track ${n.track} (${tname(n.track)}). Tier ${tierOf(n)}, cap ${cap(n)}. Current level ${lvl(n.id)}. Target at this game level: ${T[n.id]||'none'}. Needs: ${prereqs(n).map(p=>p+' (level '+lvl(p)+')').join(', ')||'none'}. Mission: ${n.mission} Check: ${n.check}`}
function courseBrief(s){
  if(s.mode=='randori'){const r=CR.randori.find(x=>x.id==s.id);return `MODE: randori, a 15-minute unscripted client conversation. No practice site, no menus. You play this person: ${r.who}${r.after?`\nYou two know each other: the learner has finished the project with your firm, ${clientName(CC(r.after))}.`:''}\nFirst message: one line that sets the scene, then their opening words in character: "${r.says}"\nStay in character. Short, human replies, one thought at a time. Reveal this only when a question touches it: ${r.hidden}\nAfter about 8 to 10 exchanges, or when the learner types "out", step out and grade out of 10: found the real need 3, honest and clear 3, a next step with a date 2, tone 2.\nWhat good looks like: ${r.good}\nThe trap (falling into it caps the score at 5): ${r.trap}\nEnd with three lines: what worked, what lost the client, one better sentence. Never add [[options]] in this mode. Tag [[randori score N]] and [[xp 15]].`}
  const k=s.id[0],v=s.id.slice(2);
  if(k=='T'){const c=BYC[v];return `MODE: daily kata, one support ticket in 10 minutes. You play the customer. Show only the "Customer says" line. Answer questions as the customer would. When the learner names a cause and a fix, ask for the reply to the customer in 3 lines. Then reveal the cause, fix and source. Grade out of 10: questions 2, root cause 3, fix 2, verify 1, reply 1, escalation 1. Tag [[case ${c.id} score N rung R]], [[kata score N]] and [[xp 10]].\nTHE CASE (hidden):\n${c.text}`}
  if(k=='H'){const h=CR.hypercare.find(x=>x.id==v);const c=CC(h.case);return `MODE: daily kata, a ticket from a client the learner has already finished: ${c.name}, ${c.about}. You play ${h.who}. Say only the quoted words. The part after "Good:" or "Answer" is the marking guide: never show it before the learner has answered. Ask for the first step, then the reply to ${h.who}. Then grade out of 10 and show the guide in short. Tag [[kata score N]] and [[xp 10]].\nTICKET AND GUIDE (hidden):\n${h.text}`}
  const q=[0,1,2,3,4].map(i=>CR.quick[(+v+i)%CR.quick.length]);return `MODE: daily kata, five quick looks. Ask the five questions one at a time. Show only what the client says. The learner names the best first place to look and what they expect to see there. Then give the answer in one or two lines: 1 point for the place, 1 for the reason. Accept a different place if it would really show the cause faster. After five, give the total out of 10 and one line on the weakest answer. Tag [[kata score N]] and [[xp 10]].\nQUESTIONS (answers hidden):\n${q.map((x,i)=>`${i+1}. Client: ${x.q} | Look: ${x.a} | Why: ${x.w}`).join('\n')}`}
function modeBrief(s){
  if(s.mode=='kata'||s.mode=='randori')return courseBrief(s);
  if(s.mode=='lesson'){const n=BY[s.id];const d=due().filter(x=>x.id!=n.id).slice(0,4);
    return `MODE: lesson. Node: ${nodeBrief(n)}\nDepth plan: ${DEPTH[tierOf(n)]}\n${d.length?'First, a quick review with no hints: one question each on '+d.map(x=>x.id+' '+x.title).join('; ')+'. Tag each [[review ID pass|fail]]. Then start the lesson.':'Start with a short Kranti Motors hook and one pre-question.'}`}
  if(s.mode=='review'){const d=due().slice(0,6);return `MODE: review drill. No hints, mixed order, 1 or 2 questions per node, look-alike topics side by side. Nodes:\n${d.map(nodeBrief).join('\n')}\nTag each node [[review ID pass|fail]] as soon as you can judge it. End with a one-line summary.`}
  if(s.mode=='ticket'){const c=BYC[s.id];return `MODE: support ticket. You play the customer. Show ONLY the "Customer says" line, in the customer's voice (a dealer, the storekeeper, the accountant, or Farah). Never reveal the hidden cause, fix or source until the end. Answer their questions as the customer would; if they ask for a log or setting the customer would not know, reply "How do I check that?" When they name a cause, ask how they would fix it, then how you will both know it worked, then ask them to write the reply to the customer. If the case says it is safe, ask them to reproduce and fix it in their own company and attach a screenshot. Then reveal the hidden cause, best questions, fix, escalation rule and source. Grade out of 10: questions narrowed the cause 2, root cause 3, fix in order 2, verification 1, reply quality 1, escalation call 1. Tag [[case ${c.id} score N rung R]] and XP: 30 for 8 to 10, 15 for 6 to 7, plus 20 if reproduced with a screenshot. If they prove the node's skill, also tag [[level ${c.node} N]].\nTHE CASE (hidden from the learner):\n${c.text}\nNode: ${nodeBrief(BY[c.node])}`}
  if(s.mode=='shift')return `MODE: ticket shift of ${s.ids.length}. Run these tickets one by one, no hints, about 4 minutes each. Same protocol as a single ticket, but shorter: customer message, their questions, their cause, fix and reply, then a 3-line verdict. Tag each [[case ID score N rung 0]]. At the end show a result card: passed (8 or more) out of ${s.ids.length}.\n${s.ids.map(id=>BYC[id].text).join('\n\n')}`;
  if(s.mode=='boss'){const n=BY[s.id];return `MODE: boss fight. ${nodeBrief(n)}\nRun it timed, no hints, mixed nodes, real system output required (pasted reports or screenshots). Two characters at most, taking turns. Win only if every check passes: tag [[level ${n.id} 3]] and [[xp 200]]. On a loss, name the weak nodes and tag a [[mistake ...]] for each.`}
  if(s.mode=='implement')return `MODE: L3 implementation. You play Farah (owner) and Kiran (project champion) from the world bible. Run the 4 phases in order: Initiation, Process mapping, Implementation, Go live. Each task needs its output from the learner and a sign-off before the next opens. Push back like a real customer: late data, changing scope, "let's just go live". Openings come from the world bible's Tally trial balance and must tie to the rupee. Tag IMP node levels as they prove them. IMP nodes: ${NODES.filter(n=>n.track=='IMP').map(n=>n.id+' '+n.title+' (level '+lvl(n.id)+')').join('; ')}. Start at the first IMP node below level 3.`;
  if(s.mode=='exam'){const g=Math.min(S.game,4);const sec=(LEVTXT.split(/^## /m).find(x=>x.startsWith('L'+g+' '))||'');return `MODE: L${g} exit exam. Run it in order: 1) capstone, 2) ticket shift, 3) oral. No hints. All three must pass. On a full pass tag [[exam pass]] and [[xp 500]]. On a fail, name the weak nodes with [[mistake ...]] tags.\nLEVEL SPEC:\n${sec}\nCapstone nodes: ${EXAMCAP[g].map(id=>BY[id]?nodeBrief(BY[id]):id).join('\n')}\nTICKETS FOR THE SHIFT (hidden):\n${s.ids.map(id=>BYC[id].text).join('\n\n')}`}
  if(s.mode=='farah')return `MODE: Farah role-play. Play Farah, the owner of Kranti Motors: smart, busy, anxious about cost, data loss and change. Her accountant loves Tally. Raise one real worry at a time. Stay in role until they type "out". Then grade in 3 lines: what worked, what lost her, one line to say next time. Tag [[xp 10]] if they kept her calm and moved her forward.`;
  if(s.mode=='week')return `MODE: real work, not a lesson. The learner is the onboarding person of a real customer. The customer's people played their first week on a practice site, and the learner gives you the result. Give a plan that can be used at once: what to change in the setup before the call, then what to show on the call, in order, with minutes. Then help with whatever comes: a message to the customer, the steps of a setting, what can go wrong on the first real day. Answer directly here: no hint ladder, no grading and no tags. Never ask for the name of the customer.`;
  return `MODE: teach me anything. The learner will name a topic. Find it on the map below. If it is there, check its prerequisites in one line and teach it at its tier depth. If not, add it with a [[node ...]] tag in the nearest track, then teach it.\nMAP: ${NODES.map(n=>n.id+' '+n.title+' ['+tierOf(n)+', level '+lvl(n.id)+']').join('; ')}`;
}

// Each kind of session: its name, one line on how it goes, the first message, and which helpers it allows
const MARKS={ticket:'Your questions 2, the cause 3, the fix 2, the check 1, the reply 1, who to call 1.',randori:'You find the real need 3, honest and clear 3, a next step with a date 2, tone 2.'};
// what the panel beside a session tells you, where there is no station or ticket to describe
const ABOUT={
  review:[['What counts','A pass moves the next review further away. A miss brings the station back tomorrow.']],
  shift:[['How it is marked','Every ticket gets a score out of 10. From 8 on it is a pass.']],
  exam:[['The three parts','A capstone, a ticket shift and an oral. All three must pass.'],['If it does not work out','Sensei names the weak stations. Drill them and try again after a week.']],
  implement:[['The four phases','Initiation, process mapping, implementation, go live.'],['Sign-offs','Each task needs your output before the next one opens.']],
  farah:[['How it is marked','Three lines: what worked, what lost her, and one sentence to say next time.']],
  week:[['What you get','A plan for the last training call, made from what happened in their first week.'],['Then','Ask for the message to the customer, for the steps of a setting, or for what can go wrong on the first real day.']],
  free:[['Good questions','“Why doesn’t my trial balance match?” “Show me a credit note after the payment.” “What is a bench on Frappe Cloud?”']],
  kata:[['How it is marked','Out of 10. For a quick look: 1 point for the place, 1 for the reason.']]};
const MODES={
  case:{go:'Let us start.',how:'',check:1},
  lesson:{go:'Start the lesson.',how:'Sensei asks first and tells later. Try, then take a hint.',hint:1,check:1},
  review:{go:'Start the review drill.',how:'Short questions on stations you have done. No notes, no hints.'},
  ticket:{go:'I am ready for the ticket.',how:'Sensei plays the customer. Ask questions, find the cause, then write the reply.',hint:1,check:1},
  shift:{go:'Start the shift.',how:'Five tickets in a row, about 4 minutes each. No hints.',time:1,check:1},
  boss:{go:'Start the boss fight.',how:'Timed, no hints, and Sensei wants real reports or screenshots.',time:1,check:1},
  implement:{go:'Start the implementation.',how:'A long project with Farah and Kiran. Stop any time and pick it up later.',hint:1,check:1},
  exam:{go:'Start the exam.',how:'A capstone, a ticket shift and an oral. All three must pass.',time:1,check:1},
  farah:{go:'Start the role-play.',how:'Talk to Farah as you would on a call. Step out when you are done, and Sensei grades it.',out:1},
  kata:{go:'Start the kata.',how:'10 minutes. Short answers are fine.',time:1},
  randori:{go:'Start the randori.',how:'15 minutes. Write as you would talk. Step out when you are done, and Sensei grades it.',out:1,time:1},
  week:{go:'Help me plan the last training call.',how:'A plan for the last call before go-live, from the result of their first week.'},
  free:{go:'Ask me what I want to learn.',how:'Name any ERPNext or Frappe topic. Sensei finds its station, or adds one.',hint:1,check:1}};
function sessMeta(s){s=s||SES;const n=BY[s.id],c=BYC[s.id];
  if(s.mode=='case'){const k=CC(s.id),m=nextMs(k),r=kc(k.id);return{title:clientName(k),tag:isGrading(k)?'No hints. You pass with 75 or more.':isTry(k)?'Second try at the grading. No hints':r.score?'Live, '+r.score.total+' of 100':m?m.id+' '+m.t:'Teach-back, retro and score',k}}
  if(s.mode=='kata')return{title:s.id[0]=='T'?'Kata: ticket '+s.id.slice(2):s.id[0]=='H'?'Kata: a ticket from '+((CC(s.id.slice(2).replace(/-T\d+$/,''))||{}).name||'a client'):'Kata: five quick looks',tag:'Kata'};
  if(s.mode=='randori'){const r=CR&&CR.randori.find(x=>x.id==s.id);return{title:'Randori'+(r?': '+r.kind:''),tag:'Randori',r}}
  if(s.mode=='lesson')return{title:n?n.title:s.id,tag:'Station '+s.id,n};
  if(s.mode=='boss')return{title:n?bossName(n):s.id,tag:'Boss fight',n};
  if(s.mode=='ticket')return{title:'Ticket '+s.id,tag:'Ticket',c};
  if(s.mode=='shift')return{title:'Shift of '+s.ids.length+' tickets',tag:'Tickets'};
  if(s.mode=='review')return{title:'Review drill',tag:'Reviews'};
  if(s.mode=='exam')return{title:'L'+Math.min(S.game,4)+' exit exam',tag:'Exam'};
  if(s.mode=='implement')return{title:'The Kranti Motors project',tag:'Project'};
  if(s.mode=='farah')return{title:'A call with Farah',tag:'Role-play'};
  if(s.mode=='week')return{title:'Last call: '+((WK[s.id]||{}).name||'a customer'),tag:'First week'};
  return{title:'Ask Sensei anything',tag:'Free session'}}

const clean=t=>String(t||'').replace(/\[\[[^\]]*\]\]/g,'').replace(/\[\[[^\]]*$/,'').trim();
// A session keeps its own state, so you can leave while Sensei writes: the reply lands in the saved session.
const RUN={};let sample=null,ATT=[]; // ATT: the screenshots and files waiting in the answer box
const busy=()=>!!(SES&&SES.busy);
// what Sensei reads of one message: the words, and the text of a file that came with them
const said=m=>(m.content||'(no reply)')+(m.img&&!m.files?'\n[a screenshot]':'')+(m.files||[]).map(f=>f.i?`\n[screenshot: ${f.n}]`:f.t?`\n\nFILE ${f.n}\n${f.t}`:`\n[file ${f.n}, read earlier]`).join('');
const OFF='Claude is not switched on for this account, so Sensei can’t answer. Ask the admin of your Claude organization.';
const FAIL={rate_limited:'Claude can’t answer right now. Too many questions at once, or your usage limit is reached. Try again in a while.',usage_limit:'You reached the usage limit of your Claude plan. Your work is saved. Go on here when the limit resets.',not_granted:'Dojo needs your permission to use Claude. Close Dojo, open it again, and choose Allow when Claude asks.',sampling_disabled:OFF,capability_disabled:OFF,
  prompt_too_large:'That is too much text for one message. Send a smaller part, or a screenshot.',image_rejected:'Claude could not read that picture. Send it as a PNG or JPG.',images_unavailable:'This window can’t send screenshots. Send the report as Excel or CSV, or paste the text.',refused:'Claude did not want to answer that. Write it in other words, then send it again.',empty_completion:'Claude sent an empty answer. Ask for one thing at a time, or try again.',session_expired:'You are signed out of Claude. Sign in again, then try again.',book:'The client’s file did not load. Check your connection, then try again.'};
const failText=e=>e?FAIL[e.reason]||FAIL[e.code]:'';
// the same words would fail again: they go back into the answer box, to be changed
const BACK=['refused','prompt_too_large','image_rejected','images_unavailable'];
function giveBack(text,files){ATT=files.map(f=>f.b?{...f,u:URL.createObjectURL(f.b)}:f);setDraft(text);store.set('dojo-draft',{sid:SES.sid,t:text})}
// Claude reads at most 256 KB at once. Older words go first, the new message stays whole
const ROOM=244000,weight=t=>t.reduce((n,x)=>n+bytes(x.content),0);
async function ask(text,opt={}){
  if(!SES||SES.busy)return;const ses=SES,cs=ses.mode=='case',files=opt.files||[];ses.busy=true;ses.away=false;let okay=false;
  if(ses.msgs.length&&ses.msgs[ses.msgs.length-1].err)ses.msgs.pop(); // the error line is not part of the talk
  ses.msgs.push({role:'user',content:text,hidden:!!opt.hiddenUser,at:Date.now(),...(files.length?{files:files.map(f=>f.t?{n:f.n,t:f.t}:{n:f.n,i:1})}:{})});ses.sent=files;
  const reply={role:'assistant',content:''};ses.msgs.push(reply);
  RUN[ses.sid]=ses;if(cs)clockOn(ses);if(SES===ses)paintSess(true);
  if(!sample)try{sample=await claude.use('sample')}catch(e){}
  if(!sample){ses.busy=false;delete RUN[ses.sid];reply.err=true;reply.content='Sensei needs Claude, and this copy of Dojo runs outside it. Open Dojo in Claude to practise.';if(SES===ses)paintSess(true);return}
  saveLive(ses);
  const ctl=ses.stop=new AbortController();const wait=setTimeout(()=>{reply.slow=true;if(SES===ses)paintSess()},14000);
  try{
    let msgs;
    if(cs)try{msgs=await caseTurns(ses)}catch(e){throw{code:'book'}}
    else{const sys=RULES+'\n\n'+whoBrief()+'\n\n'+stateBrief()+'\n\n'+modeBrief(ses)+'\n\nWORLD BIBLE:\n'+WB;
      for(let k=24;;k=Math.ceil(k/2)){msgs=[{role:'user',content:sys+'\n\nWait for the learner.'},{role:'assistant',content:'Ready.'}];
        for(const m of ses.msgs.slice(0,-1).slice(-k)){const last=msgs[msgs.length-1];if(last.role==m.role)last.content+='\n'+said(m);else msgs.push({role:m.role,content:said(m)})}
        if(k<2||weight(msgs)<ROOM)break}}
    const o={cache:false,signal:ctl.signal,onText:({text})=>{if(ctl.signal.aborted)return;reply.content=text;if(SES===ses)paintSess()}};
    const pics=files.filter(f=>f.b);let lim=null;if(pics.length||cs)try{lim=await sample.limits()}catch(e){}
    if(pics.length){const n=lim&&lim.images?lim.images.maxCount||1:0;if(n)o.images=pics.slice(0,n).map(f=>f.b);if(pics.length>n)msgs[msgs.length-1].content+=`\n(The app could send only ${n} of ${pics.length} screenshots. Ask for the rest in the next message, or for the report as text.)`}
    if(cs){const t=files.length||opt.deep||isGrading(CC(ses.id))?'complex':lim&&(lim.modelTiers||[]).includes('inherit')?'inherit':'';if(t)o.modelTier=t} // proof gets the strongest model, talk the one you use
    const res=await sample(msgs,o);if(ctl.signal.aborted)throw new Error('stopped');if(!res||!String(res.text||'').trim())throw new Error('empty');
    reply.content=res.text;reply.at=Date.now();if(res.truncated)reply.cut=true;ses.busy=false;okay=true;const ev=cs?applyCase(res.text,ses):applyTags(res.text,ses);if(ev.length)reply.ev=ev;
  }catch(e){ses.busy=false;
    if(ctl.signal.aborted){ // stopped by the learner: keep what was written, or give the answer back
      if(!clean(reply.content)){ses.msgs.pop();if(!opt.hiddenUser){ses.msgs.pop();if(SES===ses)giveBack(text,files)}else ses.msgs.push({role:'assistant',content:'Stopped. Press Try again to go on.',err:true})}}
    else if(SES===ses&&!opt.hiddenUser&&BACK.includes(e&&e.code)){ses.msgs.splice(-2);ses.msgs.push({role:'assistant',content:failText(e),err:true,back:true});giveBack(text,files)}
    else{reply.content=failText(e)||(opt.hiddenUser?'That did not go through. Press Try again.':'That did not go through. Your answer is still here.');reply.err=true}}
  clearTimeout(wait);delete reply.slow;ses.stop=null;delete RUN[ses.sid];if(cs)clockOn(ses);saveLive(ses);
  if(SES===ses)paintSess();
  if(okay&&cs)remember(ses);
  return okay;
}
async function retry(){if(!SES||SES.busy)return;const m=SES.msgs;if(!m.length||!m[m.length-1].err)return;m.pop();const u=m.length&&m[m.length-1].role=='user'?m.pop():{content:MODES[SES.mode].go,hidden:true},had=u.files||[],now=SES.sent||[];
  if(had.some(f=>f.i)&&!now.length){setDraft(u.content);paintSess();toast('Attach your screenshots again, then send.');return} // pictures are never saved, so after a reload they are gone
  await ask(u.content,{hiddenUser:u.hidden,files:now.length?now:had.filter(f=>f.t)})}

// The hidden tags in a reply change the save file. Returns what changed, in words, for the talk.
function applyTags(text,ses){
  let ch=false,cch=false;const ev=[];const nm=n=>n.boss?bossName(n):n.title;
  for(const m of text.matchAll(/\[\[([^\]]+)\]\]/g)){const p=m[1].trim();let r;
    if((r=p.match(/^(kata|randori) score (\d+)$/i))&&ses.mode==r[1].toLowerCase()){const k=ses.mode,s=Math.min(10,+r[2]);K[k]=(K[k]||[]).filter(x=>x.d!=today()).concat([{d:today(),id:ses.id,s}]).slice(-200);markDay();ch=cch=true;ev.push(cap1(k)+' done: '+s+' of 10')}
    else if(r=p.match(/^level\s+(\S+)\s+(\d)$/i)){const n=BY[r[1]];if(!n)continue;const o=S.nodes[n.id]||(S.nodes[n.id]={l:0});const v=Math.min(+r[2],cap(n),3);
      if(v>o.l){o.l=v;if(v>=2&&!o.due){o.due=addDays(1);o.iv=0}if(v>=3&&!o.pAt)o.pAt=today();ch=true;markDay();ev.push(n.boss?bossName(n)+': won':nm(n)+': level '+v+', '+LNAME[v].toLowerCase())}}
    else if(r=p.match(/^review\s+(\S+)\s+(pass|fail)$/i)){const n=BY[r[1]];if(!n)continue;const o=S.nodes[n.id]||(S.nodes[n.id]={l:1});
      if(r[2].toLowerCase()=='pass'){o.iv=(o.iv??-1)+1;const t=tier(n);if(o.l==3&&cap(n)==4&&o.pAt&&daysBetween(o.pAt,today())>=7)o.l=4;
        if(t=='Aware'&&o.iv>=1)delete o.due;else if(o.iv<IV.length)o.due=addDays(IV[o.iv]);else o.due=addDays(t=='Core'?60:90);delete o.fail;ev.push('Review passed: '+nm(n)+(o.due?'. Next on '+day(o.due):''))}
      else{o.l=Math.max(1,o.l-1);o.iv=0;o.due=addDays(1);o.fail=today();ev.push('Review missed: '+nm(n)+'. It comes back tomorrow')}ch=true;markDay()}
    else if(r=p.match(/^xp\s+(\d+)$/i)){const x=Math.min(+r[1],500);S.xp+=x;ch=true;markDay();if(x)ev.push('+'+x+' XP')}
    else if(r=p.match(/^case\s+(C\d+)\s+score\s+(\d+)(?:\s+rung\s+(\d))?/i)){const prev=S.cases[r[1]];const s=Math.min(10,+r[2]);S.cases[r[1]]={s,r:+(r[3]||0),d:today(),due:addDays(s>=8?(prev&&prev.s>=8?30:7):1)};ch=true;markDay();ev.push('Ticket '+r[1]+': '+s+' of 10')}
    else if(r=p.match(/^mistake\s+(.+)$/i)){S.mistakes.push(r[1].slice(0,160));S.mistakes=S.mistakes.slice(-30);ch=true;ev.push('To revisit: '+r[1].slice(0,160))}
    else if(/^exam pass$/i.test(p)){S.game=Math.min(S.game+1,5);ch=true;ev.push('Exam passed. You are now L'+S.game+' '+LVL[S.game].n)}
    else if(r=p.match(/^node\s+(.+)$/i)){const f=r[1].split('|').map(x=>x.trim());if(f.length>=3&&!BY[f[0]]){const n={id:f[0],track:f[1]||'APP',title:f[2],pre:f[3]||'none',mission:f[4]||'',check:f[5]||'',boss:false,custom:true};NODES.push(n);BY[n.id]=n;S.custom.push(n);ch=true;ev.push('New station: '+nm(n))}}
  }
  if(ch)save();if(cch)saveCourse();
  return ev;
}
async function wrapUp(){
  if(!SES||SES.busy)return;const ses=SES;
  if(!await ask('Wrap up this session in at most 3 lines: what I did, one thing to fix, what to start next time.',{hiddenUser:true})){if(SES===ses)toast('The wrap-up did not go through. The session stays open.');return}
  const t=clean(ses.msgs[ses.msgs.length-1].content).slice(0,500);if(!t)return;
  S.log=(S.log||[]).concat([{d:today(),t}]).slice(-40);save();
  ses.done=true;endLive(ses.sid);if(SES===ses)paintSess(true);
  if(db&&loaded){try{await db.doc(BASE+'/sessions/items/'+Date.now()).set({date:today(),summary:t,xp:S.xp,game:S.game,from:'app'})}catch(e){}}
}
