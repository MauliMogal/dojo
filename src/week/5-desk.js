// ---------- ERPNext beside the messages: the same site in a frame, so the page can open a form and see what is on it ----------
const slug=dt=>dt.toLowerCase().replace(/ /g,'-');
const desk={el:null,
  win(){try{const f=desk.el&&desk.el.contentWindow;return f&&f.frappe&&f.frappe.boot?f:null}catch(e){return null}},
  boot(){const f=desk.win();return f?f.frappe.boot:null},
  async wait(ms=15000){const t=Date.now();while(!desk.boot()&&Date.now()-t<ms)await new Promise(r=>setTimeout(r,250));return desk.boot()},
  route(){const f=desk.win();try{return f&&f.frappe.get_route()||[]}catch(e){return[]}},
  form(dt){const f=desk.win(),r=desk.route();return f&&f.cur_frm&&f.cur_frm.doctype==dt&&r[0]=='Form'&&r[1]==dt?f.cur_frm:null},
  quick(){const f=desk.win(),d=f&&f.cur_dialog;return!!(d&&d.display&&d.fields_dict&&d.fields_dict.customer_name)},
  open(o){const f=desk.win();
    if(f)try{if(o.report)f.frappe.set_route('query-report',o.report);else if(o.name)f.frappe.set_route('Form',o.dt,o.name);else f.frappe.new_doc(o.dt);return}catch(e){}
    window.open(o.report?'/desk/query-report/'+enc(o.report):'/desk/'+slug(o.dt)+'/'+(o.name?enc(o.name):'new'),'erpnext')},
  // a blue frame around the next field. It changes how the form looks, never what is in it
  mark(st){const f=desk.win();if(!f)return;const doc=f.document;let el=null;
    try{if(st&&st.f){const q=desk.quick()&&f.cur_dialog.fields_dict[st.f],c=q||f.cur_frm&&f.cur_frm.fields_dict[st.f];el=c&&c.$wrapper&&c.$wrapper[0]}
      else if(st&&st.sel){const vis=e=>e.getClientRects().length>0,t=e=>e.textContent.trim(),yes=[...doc.querySelectorAll('[role=dialog] button, .modal.show button')].filter(vis).find(b=>/^(yes|confirm)$/i.test(t(b))),btn=[...doc.querySelectorAll('.page-head button, .page-actions button')].filter(vis);
        el=yes||(st.sel=='save'?btn.find(b=>b.classList.contains('primary-action')):btn.find(b=>new RegExp('^'+st.sel,'i').test(t(b))))}}catch(e){}
    if(!doc.getElementById('fw-style')){const s=doc.createElement('style');s.id='fw-style';s.textContent='.fw-next{outline:2px solid #0289f7!important;outline-offset:4px;border-radius:8px;transition:outline-color .2s}';doc.head.append(s)}
    if(desk.on===el)return;if(desk.on)desk.on.classList.remove('fw-next');desk.on=el&&el.getClientRects().length?el:null;
    if(desk.on){desk.on.classList.add('fw-next');const r=desk.on.getBoundingClientRect(),h=f.innerHeight;if(r.top<60||r.top>h-120)desk.on.scrollIntoView({block:'center',behavior:'smooth'})}},
  // the message box that is open now
  says(){const f=desk.win();if(!f)return'';try{return[...f.document.querySelectorAll('.modal.show .msgprint, [role=dialog] .msgprint')].filter(e=>e.getClientRects().length).map(e=>e.innerText.trim()).filter(Boolean)[0]||''}catch(e){return''}},
  // look again right after ERPNext has saved something
  listen(fn){const f=desk.win();if(!f||f.__fw)return;f.__fw=true;try{f.$(f.document).on('ajaxComplete',(e,x,o)=>{if(/savedocs|cancel|save|submit|insert/.test(String((o||{}).url||'')+String((o||{}).data||'').slice(0,300)))setTimeout(fn,350)})}catch(e){}}};
