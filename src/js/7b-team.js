// ---------- Team: who hangs where ----------
// Each person writes one small card of their own (team/<id>): belt, clients live, current client, days practised. No scores, no notes.
let USER=null,ME='',TEAM={},WHO={},cardT=null,cardLast='';
const teamOn=()=>!!ME;
function myCard(){const b=beltHeld(),c=heroCase(),on=!isGrading(c)&&cstat(c)=='active',m=practiceDays();let d=0;for(let i=0;i<7;i++)if(m.has(addDays(-i)))d++;
  return{belt:b?b.id:'',live:live().length,now:on?{c:c.id,d:msDone(c),n:(c.ms||[]).length}:null,week:d,day:[...m.keys()].filter(x=>x<=today()).sort().pop()||''}}
function sendCard(){if(!db||!loaded||!ME||!CR||BOOT!='ready')return;clearTimeout(cardT);cardT=setTimeout(async()=>{
  try{if(PROF.hide){if(TEAM[ME])await db.doc('team/'+ME).delete();cardLast='';return}
    if(isNew())return;const c=myCard(),k=cj(c);if(k==cardLast)return;cardLast=k;await db.doc('team/'+ME).set({...c,at:new Date().toISOString()})}catch(e){cardLast=''}},1500)}
async function startTeam(){if(!db||!USER)return;try{ME=await USER.id()||''}catch(e){}if(!ME)return;
  try{db.collection('team').onSnapshot(q=>{TEAM={};(q.docs||[]).forEach(d=>{const x=d.data();if(x&&typeof x=='object')TEAM[d.id]=x});paint();namePeople()},()=>{})}catch(e){}
  sendCard();paint()}
async function namePeople(){const ids=Object.keys(TEAM);if(!ids.length||!USER.profiles)return;try{const p=await USER.profiles(ids);let ch=false;for(const id of ids){const n=(p[id]&&p[id].name)||'';if(WHO[id]!==n){WHO[id]=n;ch=true}}if(ch)paint()}catch(e){}}
const whoIs=id=>id==ME?PROF.name||WHO[id]||'You':WHO[id]||'Someone';
function vTeam(){if(!teamOn())return vToday();
  const l=Object.entries(TEAM).map(([id,x])=>({id,n:whoIs(id),belt:CR.belts.some(b=>b.id==x.belt)?x.belt:'',live:+x.live||0,now:x.now&&CC(x.now.c)?x.now:null,week:Math.min(7,+x.week||0),day:/^\d{4}-\d\d-\d\d$/.test(x.day||'')?x.day:''}));
  const rank=x=>CR.belts.findIndex(b=>b.id==x.belt);l.sort((a,b)=>rank(b)-rank(a)||b.live-a.live||a.n.localeCompare(b.n));
  const rows=[...CR.belts].reverse().map(b=>[b.id,b.id+' Belt']).concat([['','No belt yet']]);
  const pl=x=>`<span class="plate ${x.id==ME?'done mine':'done'}" data-k="tp-${esc(x.id)}" data-tip="${esc(x.n)}, ${plural(x.live,'client')} live"><span class="nm">${esc(x.n.split(' ')[0])}</span><span class="pt">${x.live}</span></span>`;
  const share=t=>`<claude-share hidden><button class="btn solid">${t}</button></claude-share>`; // Claude shows it when you may share
  const invite=APPURL?'<button class="btn" data-do="invite">Copy an invite</button>':'';
  return{title:'Team',acts:l.length>1?invite+share('Share Dojo'):'',html:l.length<2?`<div class="hello left"><h2>Practise together</h2>
      <p class="mut">Share Dojo with a colleague and their name plate hangs next to yours. Everyone gets a private save file. You see each other’s belt, current client and clients live, never the scores or the notes.</p>
      <div class="plates row1" aria-hidden="true"><span class="plate done mine"><span class="nm">${esc((PROF.name||'You').split(' ')[0])}</span><span class="pt">${live().length}</span></span>${[1,2,3].map(()=>'<span class="plate new"></span>').join('')}</div>
      <div class="acts">${share('Share Dojo')}<p class="noshare mut">To share it, open Dojo from Artifacts in Claude. The Share button shows up here.</p>${invite}</div><p class="s mut">Give people Contributor access. As a Viewer they can look, but the app can’t save their work.</p></div>`
    :`<p class="lead"><b>${plural(l.length,'person','people')} practise here.</b> A plate moves up when its owner earns the next belt. The number is clients live.</p>
      <div class="wall tw2">${rows.map(([b,t])=>{const m=l.filter(x=>x.belt==b);return `<section class="brow won ${m.length?'':'bare'}" data-k="tr-${b}" style="--belt:${b?`var(--belt-${b.toLowerCase()})`:'var(--surface-gray-4)'}" aria-label="${t}"><div class="bh"><h2>${t}</h2><span class="r s mut">${m.length||''}</span></div><div class="rail2" aria-hidden="true"></div>${m.length?`<div class="hang"><div class="plates">${m.map(pl).join('')}</div></div>`:''}</section>`}).join('')}</div>
      <section style="margin-top:28px"><h2 class="sech">Who is where</h2><div class="rows">${l.map(x=>`<div class="row mrow" data-k="tm-${esc(x.id)}"><span class="av">${esc(x.n[0].toUpperCase())}</span><span class="t"><b>${esc(x.n)}</b><small>${x.id==ME&&x.n!='You'?'You. ':''}${x.now?esc(CC(x.now.c).name)+', '+(+x.now.d||0)+' of '+(+x.now.n||0)+' milestones':'Between clients'}</small></span><span class="s hm">${x.belt?beltMark(x.belt):''}</span><span class="s mut tn">${plural(x.live,'client')} live</span><span class="s mut tn hm" data-tip="Days with practice in the last seven">${x.week} of 7 days</span></div>`).join('')}</div></section>`}}
DO.invite=async()=>{const l=`I practise customer go-lives in Dojo: made-up clients, real ERPNext sites, and a coach that plays the customer. Open this link and type your name. Your plate hangs next to mine.\n${APPURL}`;
  if(await copyText(l))toast('Copied. Share the app with them first, then send this.');else dialog(dlgHead('Copy this invite')+`<div class="db"><textarea class="in" id="invTxt" rows="5" readonly>${esc(l)}</textarea></div>`,'#invTxt')};
