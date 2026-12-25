// ---------- the Desk beside the messages (ERPNext, Frappe HR): the same site in a frame, so the page can open a form and see what is on it ----------
const slug=dt=>dt.toLowerCase().replace(/ /g,'-');
const desk={el:null,
  win(){try{const f=desk.el&&desk.el.contentWindow;return f&&f.frappe&&f.frappe.boot?f:null}catch(e){return null}},
  boot(){const f=desk.win();return f?f.frappe.boot:null},
  async wait(ms=15000){const t=Date.now();while(!desk.boot()&&Date.now()-t<ms)await new Promise(r=>setTimeout(r,250));return desk.boot()},
  route(){const f=desk.win();try{return f&&f.frappe.get_route()||[]}catch(e){return[]}},
  name:()=>desk.route()[2],
  form(dt){const f=desk.win(),r=desk.route();return f&&f.cur_frm&&f.cur_frm.doctype==dt&&r[0]=='Form'&&r[1]==dt?f.cur_frm:null},
  // the small window for a new customer or colleague
  quick(dt){const f=desk.win(),d=f&&f.cur_dialog;return!!(d&&d.display&&d.fields_dict&&d.doc&&(!dt||d.doc.doctype==dt))},
  quickDoc:()=>desk.win().cur_dialog.doc||{},
  open(o){const f=desk.win();
    if(f)try{if(o.report)f.frappe.set_route('query-report',o.report);else if(o.list)f.frappe.set_route('List',o.list);else if(o.name)f.frappe.set_route('Form',o.dt,o.name);else f.frappe.new_doc(o.dt);return}catch(e){}
    window.open(o.report?'/desk/query-report/'+enc(o.report):o.list?'/desk/'+slug(o.list):'/desk/'+slug(o.dt)+'/'+(o.name?enc(o.name):'new'),'site')},
  // a blue frame around the next field, or around the tab that hides it. It changes how the form looks, never what is in it
  mark(st){const f=desk.win();if(!f)return;const doc=f.document;let el=null;
    try{if(st&&st.f){const q=desk.quick()&&f.cur_dialog.fields_dict[st.f],c=q||f.cur_frm&&f.cur_frm.fields_dict[st.f];el=c&&c.$wrapper&&c.$wrapper[0];
        const p=el&&!el.getClientRects().length&&el.closest('.tab-pane');if(p&&p.id)el=doc.querySelector('[aria-controls="'+p.id+'"]')||el}
      else if(st&&st.sel){const vis=e=>e.getClientRects().length>0,t=e=>e.textContent.trim(),yes=[...doc.querySelectorAll('[role=dialog] button, .modal.show button')].filter(vis).find(b=>/^(yes|confirm)$/i.test(t(b))),btn=[...doc.querySelectorAll('.page-head button, .page-actions button')].filter(vis);
        el=yes||(st.sel=='save'?btn.find(b=>b.classList.contains('primary-action')):btn.find(b=>new RegExp('^'+st.sel,'i').test(t(b))))}}catch(e){}
    frameOn(f,el)},
  // the message box that is open now
  says(){const f=desk.win();if(!f)return'';try{return[...f.document.querySelectorAll('.modal.show .msgprint, [role=dialog] .msgprint')].filter(e=>e.getClientRects().length).map(e=>e.innerText.trim()).filter(Boolean)[0]||''}catch(e){return''}},
  // look again right after something was saved
  listen(fn){const f=desk.win();if(!f||f.__fw)return;f.__fw=true;try{f.$(f.document).on('ajaxComplete',(e,x,o)=>{if(/savedocs|cancel|save|submit|insert/.test(String((o||{}).url||'')+String((o||{}).data||'').slice(0,300)))setTimeout(fn,350)})}catch(e){}}};

// steps: t the text, f the field that gets a frame, ok when it is ticked (d is the open form)
const lab=(k,v)=>w(k,v),formOpen=dt=>({t:lab('s_new',{menu:MENU[dt],doc:dt}),open:{dt},ok:(d,o,q)=>!!d||!!q}),stSave=(k='s_saveP')=>({t:lab(k),sel:'save',ok:d=>!d.__islocal&&!d.__unsaved}),stSubmit=()=>({t:lab('s_submit'),sel:'save',ok:d=>d.docstatus==1});
const stEnd=()=>({...stSave(),ok:()=>false}); // the last step when an old document changes: the page itself says when it is right
const stOpen=(dt,name)=>({t:lab('s_open',{name}),open:{dt,name},ok:(d,o)=>o==name||!!d});
function repSteps(v,...more){return[{t:lab('s_rep',{v}),open:{report:v}},...more.map(t=>({t}))]}
