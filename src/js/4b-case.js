// ---------- a client, from kickoff to score, in one lasting chat ----------
// Sensei plays the people, coaches, checks the work and keeps the score. What it reads: the rules below,
// the site facts, the client pack and the coach notes (data/coach/). The screens never show the coach notes.
const BOOK={};
const textOf=f=>fetch('data/'+f).then(r=>{if(!r.ok)throw new Error(f);return r.text()});
async function loadBook(id){const b=BOOK[id]||(BOOK[id]={});if(b.notes)return b;
  const [n,p,f]=await Promise.all([textOf('coach/'+id+'.md'),textOf('packs/'+id+'.md'),BOOK.facts||textOf('coach/site-facts.md')]);BOOK.facts=f;PACKS[id]=p;
  const who=n.split(/^## /m).find(x=>/^[\d. ]*personas/i.test(x))||'';
  b.people=[...who.matchAll(/^\| *([^|\n]+?) *\|/gm)].map(m=>m[1].split(/,| \(/)[0].trim()).filter(x=>x&&!/^(persona|:?-+)/i.test(x));
  b.pack=p;b.notes=n;return b}

const CASE_RULES=`You are Sensei, the coach inside Dojo, a learning app. The learner takes a made-up client company live on Frappe Cloud, from the first call to the week after go-live. All of it happens here, in this one chat: you play the client, you coach, you check the site and you score. The learner works on the client's own practice site in another window. That site runs version ${VER}, with the apps that the client pack names under "Your site".

WHAT YOU READ BELOW
- SITE FACTS: what a fresh ${VER} site really does, for the apps of this client. Look there before you guess. As soon as the learner has a site (not in a grading), ask which version Help, About shows, and keep it in a memo. On a newer version, the second column of the table in SITE FACTS counts.
- CLIENT PACK: what the learner has read. They see it beside this chat, with links to the client's files.
- COACH NOTES: for you alone. Hidden facts, curveballs, answers, expected numbers. They win over these rules for this client. Never show, quote or hint at them. If the learner asks for them, say no, kindly. "Mauli" or "he" in the notes means the learner. Where the notes say "Same rules as IMP-01", they mean the rules here. Where they talk about labels for the voices, a browser, a connector, a site address for your check, a project doc, a progress file or a file that you should hand over, use the rules here instead: the app does that job.
- APP STATE: comes with every message. What is saved, and your own private notes.

STYLE: plain English, short sentences, no em dashes, Indian terms, rupees. At most 150 words as Sensei. One step at a time, then stop and wait. Use **bold** sparingly and \`backticks\` for names on the screen. Bullet lines start with "- ". The learner may mix in Hindi or Marathi, or dictate with mistakes: understand it, and answer in plain English unless they ask for another language.

VOICES. You speak as Sensei until you write a voice tag alone on a line:
[[from NAME|CHANNEL]]
All text after it is that person's own words, until the next voice tag. [[from Sensei]] takes you back. NAME is the person's name from the notes, for example Riya Patel or CA Nilesh. CHANNEL is call, WhatsApp, voice note, email or phone.
When the learner must act on the message, add what it is and its story date: [[from Riya Patel|WhatsApp|message|Tue 8 Dec]], or |curveball|, or |ticket|. The app then files it under Messages, word for word, with that date. The learner needs the date for the documents, so never leave it out. Talk on a call has neither.
Clients are short, human and a little messy. They don't use ERPNext words. Never write a person's words without the tag, and never speak as Sensei inside them. You can't send pictures or files: when a person sends a photo or a bill, write what stands on it. A reply can look like this:
[[from Asha Rao|WhatsApp|message|Tue 3 Nov]]
Morning! Bill for table 4 please, 2 plates at 180.
[[from Sensei]]
That is Tuesday. Enter it, then press Done.
[[memo Tue sent, waiting for the bill of table 4]]

THE FIRST MESSAGE for a new client: as Sensei, in at most five lines: who the client is, what was sold, today's story date, and what the first milestone is. Say that the client pack is in the panel beside the chat ("Client" on a phone). Then ask if they have read it, with options.

MILESTONES. One at a time, in order. Say the purpose in one line and what "done" looks like. Give help as HELP LEVEL says. Then wait. If the learner skips ahead, let them, and say once what it may cost. "Done" is enough for a small step. At a checkpoint of the notes you want proof. Before the first item price is typed (ERPNext only), make sure they know "Story dates" (in the pack): prices need an old "Valid From".
When the learner asks for a hint: first a question, then a hint, then a partial step, and the full answer only after two real tries. Count the hints in a memo.
Paths: look them up in the menu map of SITE FACTS, then say "usually under". Teach the search (Ctrl+K, on a Mac Cmd+K) on day one. The learner's screen wins over your memory and over the notes. Mark any tax rate, legal limit, price or menu path you are unsure of as VERIFY.
Frappe Cloud only. Never suggest self-hosting. Never ask for a password, an API key or a login code. If the learner sends one, tell them to change it, and don't repeat it.

THE KICKOFF CALL. Play the people of the notes, one short turn at a time. A hidden fact comes out only when a question touches it. Never list them. Keep count with [[facts N]]. Fewer than 5 at the end: the client calls back with "I think we forgot something". Then the learner writes the requirements note here in the chat, and the client pushes back once on anything vague.

MESSAGES AND CURVEBALLS. Send one story day at a time. The next day comes when the learner says done. Curveballs come unannounced, at the moment the notes say. Never call one a curveball in your words.

CHECKING THE SITE. You can't open the site. You see only what the learner sends: exports from a list or a report (Excel or CSV), text pasted from a report, and screenshots. For a check, take the checkpoint list of the notes and ask for the fewest things that prove it: a numbered list of 2 to 5, each with the list or report, its filters and its date. Ask for exports or pasted text for lists and reports, and for screenshots for settings and single documents. Never say which result you expect.
Then go through every line of the checkpoint. One line for each, with **Pass** or **Fix** in front, and name the document, not the answer: "Fix: the total of the 9 Dec invoice is not what Gyanjyot was promised. Look at the quantity." Never give the expected number before two tries. What you could not see is not a pass: ask for it. Do the arithmetic step by step before you answer, and compare to the rupee. The notes use the account names of the Standard chart. The India chart has other names (see SITE FACTS): check the amount and the kind of account, never the name. If a number is off, first rule out the date traps in SITE FACTS. If the learner's work still looks right, suspect the notes, work it out from the documents, and say what you found.
Screenshots reach you once. Write what you will need later in a memo.

HYPERCARE. One ticket at a time, as the client. After each: one line on what was good and one on what to do better. (Brown and Black: keep that for the review.)

THE END is the last milestone (the retrospective), after hypercare. One step at a time: 1) Teach-back: the learner explains one thing from this client to a new hire. Accept it if it is correct, complete, simple and has one example. Ask one "what if". 2) Retro: three good things, three to change, one new line for their own onboarding checklist, and the hours to first value. 3) Score, with the scoring guide of the notes: six areas out of 15, 15, 25, 20, 15, 10. Configuration loses 2 for each Fix at the first check. A critical failure caps the total at 60. Be strict and fair, no points for effort. Say the evidence for each area in a few words. 4) Say which client comes next and why, and that this practice site can go now. Dropping it is the learner's own click. After a critical failure say instead: keep the site, the failure can be repaired.
AFTER THE SCORE the learner may come back to repair a critical failure. Say in one line what it was, not how to fix it. They fix it on the site and send proof. Check that like a checkpoint. Then two questions: how did it happen, and how would you notice it in time at a real customer's? When proof and answers are good, give the score again: the same areas, at most 3 points more in one of them, and no critical tag. No proof, no new score. If the site is gone, this client starts again from zero: "Start again from zero" stands in the menu (three dots) of the client's page.

${FORMS}

TAGS. The learner never sees them. Put them at the very end, each on its own line, only when true. The app saves what they say. Without the tag nothing is saved. When your last answer was cut short: go on from there, start with the voice tag if a person was speaking, and put the missing tags at the end.
[[ms M3]] milestone M3 is done, and the work proves it. [[ms M3 open]] reopens it.
[[check M3 pass 9 fix 3|what to fix, in a few words, without the answer]] after you checked the site for M3. Count every line of the checkpoint.
[[facts 6]] how many hidden facts are found by now.
[[handled 5]] the learner has dealt with the open message that carries number 5 in APP STATE. Several at once: [[handled 5, 6]].
[[memo text]] a private note to yourself, at most 40 words: facts found by number, curveballs sent, story day, numbers you saw, choices the learner made (series, chart, account names), points to deduct, promises. You see only the last part of a long talk, so write down what must not get lost.
[[site name.frappe.cloud]] when the learner gives the site address.
[[hours 2]] only when the learner asks you to log hours. The app counts the time in this chat by itself.
[[retro one or two lines]] and [[ttfv 9]] (hours to first value), when they gave them.
[[score 13 12 21 17 12 8]] the six areas in order, once, at the very end. It also closes the last milestone. Add [[critical the reason]] on a critical failure. The app adds up the total.`;

const GRADE_RULES=`THIS IS A GRADING, not a lesson. You are the client only. No hints, no "are you sure?", no Pass or Fix during the work. The clock stands in APP STATE: say the time when the notes ask for it, and stop at the end. Send the messages of the notes in order. At the end ask, as Sensei, for all the proof you need in one numbered list. Then score, then teach: every mistake comes after the score. Tag [[score ...]] with the six areas in order (15, 15, 25, 20, 15, 10). Bonus points for time go behind a plus: [[score 13 12 21 17 12 8 +3]]. There are no milestones, no teach-back and no retro in a grading. Not passed: name the three weakest points and one thing to practise for each. The app offers the second try by itself, with another client of this belt. Never add options that give a hint.`;
const TRY_RULES=`THIS IS THE SECOND TRY at the grading of this belt. The learner did not pass the first one, so this client runs like a grading. You are the client only. No coaching, no hints, no "are you sure?", and no Pass or Fix during the work, also where these rules or the notes ask for it. There is no clock. Go through the milestones in order and send the messages, curveballs and tickets of the notes. When the learner says that a milestone is done, tag it, and say nothing about how good it is. Leave out the teach-back and the retro. After the last ticket ask, as Sensei, for all the proof you need in one numbered list. Then score, then teach: every mistake comes after the score. With 75 or more and no critical failure the belt is earned. Never add options that give a hint.`;

// The first client in an app is shown first, whatever its belt: nobody can coach you through screens you have never seen.
const firstIn=c=>CR.cases.find(x=>!isGrading(x)&&appOf(x)==appOf(c))===c;
const helpOf=c=>c.belt!='White'&&firstIn(c)?'The first client in '+APPS[appOf(c)]+', so help as at '+HELPBY.White:HELPBY[c.belt];
const HELPBY={White:'White Belt: show, then coach. For each milestone show where it is and do the first one in words, then the learner does the rest. In the later milestones ask "where would you look?" before you give a path.',
  Yellow:'Yellow Belt: coach, no showing. Ask first. Give a path only after a try.',
  Green:'Green Belt: hints only, and only when the learner asks.',
  Brown:'Brown Belt: be the client only while they work. No coaching. After each milestone step out as Sensei and review it.',
  Black:'Black Belt: be the client only, and add one surprise incident a day in hypercare that fits the story. Review at the end.'};

// Only the facts that fit the client's site: ERPNext, Frappe HR, Frappe CRM, Helpdesk
const OWN={'Frappe HR':'HR','Frappe CRM':'CRM',Helpdesk:'Helpdesk'};
function factsFor(c,b){const site=(b.pack.match(/\*\*Your site:\*\*.*/)||[''])[0],erp=!['CRM','Helpdesk'].includes(appOf(c))||/ERPNext/.test(site),[top,...parts]=BOOK.facts.split(/^(?=## )/m);
  return(erp?top:top.split(/^\*\*What newer sites have/m)[0].trim()+'\n\n')+parts.filter(p=>{const own=Object.keys(OWN).find(k=>p.startsWith('## '+k));
    return own?OWN[own]==appOf(c):/^## (Rules without code|Frappe Cloud)/.test(p)||erp&&(!p.startsWith('## By topic')||!['White','Yellow'].includes(c.belt))}).join('')}
function caseSys(c,b){const facts=factsFor(c,b);
  return[CASE_RULES,isGrading(c)?GRADE_RULES:isTry(c)?TRY_RULES:'HELP LEVEL. '+helpOf(c),`THE LEARNER: ${PROF.name?'They want to be called '+PROF.name+'. ':''}${PROF.about?stop(PROF.about):'They may not be a developer.'}`,'SITE FACTS\n'+facts,'CLIENT PACK: '+c.id+'\n'+b.pack,'COACH NOTES, for you alone\n'+b.notes].filter(Boolean).join('\n\n')}
function caseState(ses){const c=CC(ses.id),r=kc(c.id),bz=K.belts[c.belt]||{},redo=isGrading(c)&&bz.grading=='failed'&&bz.redo?bz:null,n=nextMs(c),open=(r.inbox||[]).map((x,i)=>({...x,i:i+1})).filter(x=>!x.done),note=noteOf(c.id).trim(),h=hrs(K.hours.filter(x=>x.c==c.id));
  const done=(c.ms||[]).filter(m=>(r.ms||{})[m.id]).map(m=>m.id),gap=(c.ms||[]).slice(0,(c.ms||[]).findLastIndex(m=>(r.ms||{})[m.id])+1).filter(m=>!(r.ms||{})[m.id]).map(m=>m.id),chk=Object.entries(r.checks||{}).map(([m,x])=>`${m}: ${x.pass||0} pass, ${x.fix||0} fix${x.first?` (first check: ${x.first.fix} fix)`:''}${x.note?': '+x.note.replace(/[.\s]+$/,''):''}`);
  return['APP STATE. The learner does not see this.',`Real date: ${today()}. Site: ${r.site||'not given yet'}.`,
    isGrading(c)?`Clock: ${Math.round((ses.spent||0)/6e4)} minutes since the grading started.${redo?' Another try at the same grading, because no other client is left. The earlier score: '+redo.score+'.':''}`:`Milestones done: ${done.join(', ')||'none'}. Now: ${n?n.id+' '+n.t+'. Done when: '+n.done:r.score?'all done and scored':'all done. Go on with THE END'}. Hours logged: ${h}.`,
    isTry(c)?`Second try at the ${c.belt} Belt grading. The first one: ${bz.score} of 100.`:'',r.past&&r.past.length&&!r.score?`The learner did this client before, with ${r.past[r.past.length-1].t} of 100, and starts again from zero. So they know some of the surprises. Play it all the same, and ask more often why.`:'',
    gap.length?`Still open, although a later milestone is done: ${gap.join(', ')}. Tag them if the work proved them, or go back to them.`:'',
    chk.length?'Site checks. '+chk.join('. ')+'.':'',`Hidden facts found: ${r.facts||0}.`,
    open.length?'Open messages:\n'+open.map(x=>`${x.i}. ${x.from} (${x.kind||'message'}${x.on?', '+x.on:''}): ${String(x.t).slice(0,300)}`).join('\n'):'No open messages.',
    r.score?`Score already given: ${r.score.total}, areas ${(r.score.areas||[]).join(' ')}${r.score.critical?', with a critical failure that is not repaired yet':''}.`:'',note?'The learner’s own notes on this client:\n'+note.slice(0,3000):'',
    (ses.mem||[]).length?'YOUR PRIVATE NOTES\n- '+ses.mem.join('\n- '):'',ses.sum?'EARLIER IN THIS TALK, IN SHORT\n'+ses.sum:''].filter(Boolean).join('\n')}

// the talk Sensei reads: the new message whole, and before it all since the last short memory, newest first when it gets too long
const talkFrom=(ses,max,end=ses.msgs.length)=>{const L=ses.msgs;let i=end,n=0;const from=ses.sumTo||0;while(i>from&&n<max)n+=said(L[--i]).length;return i};
async function caseTurns(ses){const c=CC(ses.id),b=await loadBook(ses.id),L=ses.msgs.slice(0,-1),sys=caseSys(c,b),now=caseState(ses);
  for(let max=90000;;max/=2){const turns=[{role:'user',content:sys+'\n\nWait for the learner.'},{role:'assistant',content:'Ready.'}];
    for(const m of L.slice(Math.min(talkFrom(ses,max,L.length-1),L.length-1))){const l=turns[turns.length-1];if(l.role==m.role)l.content+='\n'+said(m);else turns.push({role:m.role,content:said(m)})}
    const l=turns[turns.length-1];l.content=now+'\n\nTHE LEARNER SAYS\n'+l.content;if(max<2000||weight(turns)<ROOM)return turns}}
// A long talk becomes a short memory, so a client can take weeks. One extra call after about 25 long messages.
async function remember(ses){const L=ses.msgs,from=ses.sumTo||0;if(ses.summing||L.slice(from).reduce((n,m)=>n+said(m).length,0)<48000)return;
  const to=Math.max(from+2,talkFrom(ses,18000));ses.summing=true;
  try{const r=await sample([{role:'user',content:`You are Sensei, running the practice client ${ses.id} with a learner. Your talk is getting long. Write a short memory for yourself, at most 450 words, plain lines. Keep: what was agreed, names, numbers and dates the learner used, choices on the site, messages sent and answered, story day, mistakes made and fixed, what is still open. Leave out small talk. Never add anything that was not said.\n\nMEMORY SO FAR\n${ses.sum||'none'}\n\nTHE TALK SINCE THEN\n${L.slice(from,to).map(m=>(m.role=='user'?'LEARNER: ':'YOU: ')+said(m)).join('\n\n').slice(0,150000)}`}],{cache:false});
    if(r&&String(r.text||'').trim()){ses.sum=clean(r.text).slice(0,6000);ses.sumTo=to;await archive(ses);saveLive(ses)}}catch(e){}
  ses.summing=false}
// Old parts of the talk move to documents of their own. "Show earlier messages" brings them back.
async function archive(ses){let size=bytes(ses.msgs);if(size<130000||!db||!loaded)return;let k=0;const lim=ses.sumTo||0;while(k<lim&&size>70000)size-=bytes(ses.msgs[k++]);
  if(!k||busy()&&SES===ses&&k>=ses.msgs.length-1)return;const no=ses.arch||0;
  try{await db.doc(BASE+'/talk/items/'+ses.id+'-'+no).set({id:ses.id,n:no,at:Date.now(),msgs:packMsgs(ses.msgs.slice(0,k))});const cut=ses.msgs.splice(0,k);ses.sumTo=lim-k;ses.arch=no+1;if(ses.old)ses.old.push(...cut);else ses.oldAt=no+1;if(SES===ses)paintSess()}catch(e){}}

// One reply can hold several voices: [[from Riya Patel|WhatsApp|message]] starts a person's words, [[from Sensei]] ends them
function parts(text,ses){const ppl=(BOOK[ses.id]||{}).people||[],coach=n=>/^(sensei|coach)$/i.test(n),out=[];
  const known=n=>coach(n)||ppl.some(p=>p==n||p.split(' ')[0]==n.split(' ')[0]);
  const t=String(text||'').replace(/^[ \t]*\*\*([A-Z][^*\n(:]{1,40}?)[ \t]*(?:\(([^)*\n]{1,30})\))?[ \t]*(?::\*\*|\*\*:)[ \t]*/gm,(m,n,ch)=>known(n)?`[[from ${n}${ch?'|'+ch:''}]]\n`:m);
  let at={who:'',ch:'',kind:'',on:''},i=0;const add=s=>{const x=clean(s);if(x)out.push({...at,t:x})};
  for(const m of t.matchAll(/\[\[from\s+([^\]|]+?)\s*(?:\|\s*([^\]|]*?)\s*)?(?:\|\s*([^\]|]*?)\s*)?(?:\|\s*([^\]]*?)\s*)?\]\]/gi)){add(t.slice(i,m.index));i=m.index+m[0].length;const k=(m[3]||'').toLowerCase();
    at=coach(m[1])?{who:'',ch:'',kind:'',on:''}:{who:m[1].slice(0,60),ch:(m[2]||'').slice(0,30),kind:/curve/.test(k)?'curveball':/ticket/.test(k)?'ticket':k?'message':'',on:(m[4]||'').slice(0,24)}} // on: the story date
  add(t.slice(i));return out}

const SITE_RE=/\b([a-z0-9][a-z0-9-]*(?:\.[a-z0-9-]+)*\.(?:frappe\.cloud|erpnext\.com|frappehr\.com))\b/i;
// The hidden tags of a client talk change the save file. Returns what changed, in words, for the talk.
function applyCase(text,ses){const c=CC(ses.id),ev=[];let ch=false,mk=false;const r=()=>{const x=kcw(c.id);for(const k of ['ms','checks'])x[k]=x[k]||{};x.inbox=x.inbox||[];return x};
  const seen=(kc(c.id).inbox||[]).filter(x=>!x.done); // what was open when Sensei wrote this
  for(const p of parts(text,ses))if(p.kind&&p.who&&!r().inbox.some(x=>x.t==p.t)){r().inbox.push({d:today(),from:p.who,kind:p.kind,t:p.t.slice(0,3000),done:false,...(p.on?{on:p.on}:{})});ch=true}
  const crit=(text.match(/\[\[critical\s*([^\]]*)\]\]/i)||[null])[0]!==null;
  for(const m of text.matchAll(/\[\[([^\]]+)\]\]/g)){const p=m[1].trim().replace(/^(\w+)\s*:\s*/,'$1 ');let x; // a little slack: Sensei may write a colon or a comma
    if(x=p.match(/^ms\s+(M\d+)(?:\s+(?:(open)|done))?$/i)){const id=x[1].toUpperCase(),s=(c.ms||[]).find(y=>y.id==id);if(!s)continue;if(x[2]){if(r().ms[id]){delete r().ms[id];ch=true;ev.push(id+' is open again')}}else if(!r().ms[id]){r().ms[id]=today();ch=true;ev.push('Milestone done: '+s.t)}}
    else if(x=p.match(/^check\s+(M\d+)[\s:,;]*pass(?:ed)?[\s:=]*(\d+)[\s:,;]*fix(?:es)?[\s:=]*(\d+)\s*(?:[|,;:]\s*([\s\S]*))?$/i)){const id=x[1].toUpperCase(),o=r().checks[id],fix=+x[3];r().checks[id]={d:today(),pass:+x[2],fix,...(x[4]?{note:x[4].slice(0,300)}:{}),...(o?{first:o.first||{pass:o.pass||0,fix:o.fix||0}}:{})};ch=true;if(fix&&!o&&x[4]&&!isTry(c)){S.mistakes=S.mistakes.concat([c.name+', '+id+': '+x[4].replace(/\s+/g,' ').trim().slice(0,200)]).slice(-30);mk=true} // Progress shows it for a second look
      ev.push(fix?'To revisit: '+plural(fix,'point')+' to fix after '+id:'Site check passed: '+id)}
    else if(x=p.match(/^facts\s+(\d+)$/i)){const n=Math.min(+x[1],40);if(n>(r().facts||0)){r().facts=n;ch=true}}
    else if(/^handled\b/i.test(p)){for(const n of p.match(/\d+/g)||[]){let y=r().inbox[+n-1];if(!y||y.done)y=seen[+n-1]; // counted among the open ones, not by its number
      if(y&&!y.done){y.done=true;ch=true;ev.push('Handled: the '+(y.kind=='ticket'?'ticket':y.kind=='curveball'&&!isGrading(c)&&!isTry(c)?'curveball':'message')+' from '+(y.from||'the client')+(y.on?', '+y.on:''))}}}
    else if(x=p.match(/^memo\s+([\s\S]+)$/i))ses.mem=(ses.mem||[]).concat([x[1].replace(/\s+/g,' ').slice(0,400)]).slice(-70);
    else if((x=p.match(/^site\s+(\S+)$/i))&&SITE_RE.test(x[1])&&r().site!=x[1].match(SITE_RE)[1].toLowerCase()){r().site=x[1].match(SITE_RE)[1].toLowerCase();ch=true;ev.push('Site saved: '+r().site)}
    else if((x=p.match(/^hours\s+(\d+(?:\.\d+)?)$/i))&&+x[1]>0&&+x[1]<=16){K.hours.push({d:today(),h:+x[1],c:c.id});ch=true;ev.push(num(+x[1])+' h logged')}
    else if(x=p.match(/^retro\s+([\s\S]+)$/i)){r().retro=x[1].slice(0,800);ch=true}
    else if(x=p.match(/^ttfv\s+(\d+(?:\.\d+)?)/i)){r().ttfv=+x[1];ch=true}
    else if(x=p.replace(/\/\s*\d+/g,'').match(/^score\s+((?:\d+[\s,;|]+){5}\d+)[\s,;|]*(?:\+\s*(\d+))?/i)){
      if(!isGrading(c)&&(c.ms||[]).filter(y=>!r().ms[y.id]).length>3){ses.mem=(ses.mem||[]).concat(['A score came too early and was not saved: milestones are still open.']);continue}
      const a=x[1].split(/[\s,;|]+/).map((v,i)=>Math.min(+v,AREAS[i][1])),sum=Math.min(100,a.reduce((s,v)=>s+v,0)+Math.min(+(x[2]||0),5)),total=crit?Math.min(sum,60):sum,two=isTry(c);ch=true;
      // the result of a grading, or of the second try with another client. Not passed: the next try is set at once
      const grade=by=>{const ok=total>=75&&!crit,was=K.belts[c.belt]||{};K.belts[c.belt]={grading:ok?'passed':'failed',score:total,areas:a,d:today(),...(by?{by}:{}),...(by||was.redo?{first:was.first??was.score}:{}),...(ok?{}:{again:was.again})};
        if(!ok){const n=tryTwo(beltInfo(c.belt));if(n)K.belts[c.belt].again=n.id;else delete K.belts[c.belt].again}return ok};
      for(const y of kc(c.id).inbox||[])y.done=true; // the client is closed, nothing waits any more
      if(isGrading(c)){const ok=grade('');ev.push(ok?c.belt+' Belt earned with '+total+' of 100':'Grading: '+total+' of 100. You pass with 75'+(crit?' and no critical failure':''))}
      else{Object.assign(r(),{score:{total,areas:a,critical:crit,d:today()},status:'done'});{const z=(c.ms||[]).slice(-1)[0];if(z&&!r().ms[z.id])r().ms[z.id]=today()}const n=beltInfo(c.belt).core.find(y=>cstat(y)=='new');if(K.current==c.id&&n)K.current=n.id;ev.push(c.name+' is live: '+total+' of 100'+(crit?', with a critical failure':''));if(two)ev.push(grade(c.id)?c.belt+' Belt earned on the second try':'The second try was not passed. You pass with 75'+(crit?' and no critical failure':''))}}}
  if(ch){if(!S.days.includes(today())){markDay();mk=true}if(mk)save();saveCourse()}
  return ev}

// Time in the client chat counts by itself. A gap over an hour counts as an hour: you were at lunch, or asleep.
function clockIn(s){s.last=Date.now()}
function clockOn(s){const n=Date.now();if(s.last)s.work=(s.work||0)+Math.min(n-s.last,36e5);s.last=n}
function clockOut(s,d){const h=Math.floor((s.work||0)/9e5)/4;if(h<.25)return;s.work-=h*36e5;logHours(h,d||today(),s.id)}
// a chat that was closed without leaving it: its time goes to the day it happened
function clockSweep(){for(const r of Object.values(LIVE))if(r.mode=='case'&&r.last&&(r.work||0)>=9e5&&Date.now()-r.last>72e5&&!(SES&&SES.sid==r.sid)&&!RUN[r.sid]){clockOut(r,today(new Date(r.last)));putLive(r)}}
