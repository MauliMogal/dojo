// a blue frame around one element in the app beside the messages
function frameOn(f,el){const doc=f.document;
  if(!doc.getElementById('fw-style')){const s=doc.createElement('style');s.id='fw-style';s.textContent='.fw-next{outline:2px solid #0289f7!important;outline-offset:4px;border-radius:8px;transition:outline-color .2s}';doc.head.append(s)}
  if(desk.on===el)return;if(desk.on)desk.on.classList.remove('fw-next');desk.on=el&&el.getClientRects().length?el:null;
  if(desk.on){desk.on.classList.add('fw-next');const r=desk.on.getBoundingClientRect(),h=f.innerHeight;if(r.top<60||r.top>h-120)desk.on.scrollIntoView({block:'center',behavior:'smooth'})}}
