// ---------- Frappe CRM or Helpdesk beside the messages: the same site in a frame. There is no form to ask, so the page looks at the screen ----------
const vis=e=>e.getClientRects().length>0&&(!e.checkVisibility||e.checkVisibility({visibilityProperty:true,checkVisibilityCSS:true,opacityProperty:true,checkOpacity:true})),textOf=e=>(e.getAttribute('aria-label')||e.innerText||e.title||'').replace(/\s+/g,' ').trim().replace(/^[A-Z] (?=[A-Z])/,'').replace(/ \((Ctrl|Cmd|⌘)[^)]*\)$/i,''); // without the letter of a round picture and the keys for it
const desk={el:null,
  win(){try{const f=desk.el&&desk.el.contentWindow;return f&&f.site_name&&f.document.body?f:null}catch(e){return null}},
  boot(){const f=desk.win();return f?{sysdefaults:{...(f.sysdefaults||{}),time_zone:(f.timezone||{}).system,date_format:f.date_format||(f.sysdefaults||{}).date_format}}:null},
  async wait(ms=15000){const t=Date.now();while(!desk.boot()&&Date.now()-t<ms)await new Promise(r=>setTimeout(r,250));return desk.boot()},
  // the record that is open: /crm/leads/CRM-LEAD-2026-00004 has the name CRM-LEAD-2026-00004
  path(){const f=desk.win();return f?f.location.pathname.split('/').filter(Boolean).slice(1).map(decodeURIComponent):[]},
  name(){const p=desk.path();return p.length>1&&!p.some(x=>x=='view'||x=='new')?p[p.length-1]:''},
  form:()=>null,quick:()=>false,
  open(o){const f=desk.win(),u=o.path||KIT.path(o.dt,o.name);if(f)f.location.assign(u);else window.open(u,'site')},
  // the open window if there is one, else the page. A calendar or a list that hangs on a field is no window
  top(){const d=desk.win().document;return[...d.querySelectorAll('[role=dialog]')].filter(e=>vis(e)&&!e.closest('[data-reka-popper-content-wrapper],[data-radix-popper-content-wrapper]')).pop()||d.body},
  // the field that belongs to a label
  box(label){const want=label.toLowerCase(),T=desk.top(),L=[...T.querySelectorAll('label,span,div,p')].filter(e=>e.textContent.length<want.length+20&&e.textContent.replace(/\s*[*:].*$/,'').trim().toLowerCase()==want&&vis(e)&&!e.closest('button,a,[role=option],[role=menuitem],[role=tab]')).pop();
    for(let e=L,i=0;e&&i<6&&e!=T;i++,e=e.parentElement){const c=[...e.querySelectorAll('input,textarea,button,[contenteditable=true]')].filter(vis);if(c.length)return c.find(x=>x.isContentEditable)||c[0]}
    return[...T.querySelectorAll('input,textarea')].find(e=>vis(e)&&(e.placeholder||'').toLowerCase()==want)||null},
  // what stands in a field of the open window (or of a page for something new), if there is one with this field, and how much is written in a text box
  dlg:()=>desk.top()!=desk.win().document.body||desk.path().includes('new'),
  ed(){try{return[...desk.win().document.querySelectorAll('[contenteditable=true]')].filter(vis).sort((a,b)=>b.innerText.trim().length-a.innerText.trim().length)[0]||null}catch(e){return null}},
  val(label){try{const c=desk.dlg()&&desk.box(label);return c?String(c.value||c.innerText||'').replace(/\s+/g,' ').trim():''}catch(e){return''}},
  has(label){try{return desk.dlg()&&!!desk.box(label)}catch(e){return false}},
  // the button, or the line in an open menu, that has this text. The whole text goes before a part of it. Newer versions show some buttons as an icon with a name
  btn(t,first){for(const one of t.split('|')){const b=desk.btn1(one,first);if(b)return b}return null},
  btn1(t,first){const x=t.replace(/[.*+?^()|[\]\\/]/g,'\\$&'),d=desk.win().document,find=L=>{const V=L.filter(vis),M=V.filter(b=>new RegExp('^'+x+'$','i').test(textOf(b))),N=M.length?M:V.filter(b=>new RegExp('^'+x+'($|[ (.…])','i').test(textOf(b)));return first?N[0]:N[N.length-1]};
    return find([...d.querySelectorAll('[role=menu],[role=listbox]')].filter(vis).flatMap(m=>[...m.querySelectorAll('[role=menuitem],[role=option],button')]))||find([...desk.top().querySelectorAll('button,[role=button],[role=tab],a')])||null},
  // a blue frame around the next field or button. It changes how the screen looks, never what is in it
  mark(st){const f=desk.win();if(!f)return;let el=null;try{if(st&&st.item)el=desk.menu()&&desk.btn(st.item);if(st&&!el&&st.tab&&!desk.dlg())el=[...f.document.querySelectorAll('[role=tab]')].find(t=>vis(t)&&textOf(t)==st.tab&&t.getAttribute('aria-selected')!='true');if(st&&!el&&st.row)el=[...desk.top().querySelectorAll('*')].find(e=>!e.children.length&&vis(e)&&e.textContent.trim()==st.row);if(st&&!el&&st.ed)el=desk.ed();if(st&&!el&&st.lab)el=desk.box(st.lab);if(st&&!el&&st.btn)el=desk.btn(st.btn,st.first)}catch(e){}frameOn(f,el)},
  menu(){return[...desk.win().document.querySelectorAll('[role=menu],[role=listbox]')].some(vis)},
  // the short message that slides in, or the red line in a window
  says(){const f=desk.win();if(!f)return'';try{return[...f.document.querySelectorAll('[role=alert],[role=status],[data-sonner-toast],[data-slot=toast]')].filter(vis).map(e=>e.innerText.trim()).filter(Boolean)[0]||''}catch(e){return''}},
  // look again right after something was saved
  listen(fn){const f=desk.win();if(!f||f.__fw)return;f.__fw=true;const o=f.fetch;f.fetch=function(u,x){const p=o.apply(this,arguments);if(x&&/^(post|put)$/i.test(x.method||''))p.then(()=>setTimeout(fn,350),()=>{});return p}}};

// the status of a record as it is now, for the step that changes it
const statusNow=r=>((D[r.doctype]||new Map()).get(r.name)||r).status;
// steps: t the text, lab the field, btn or item the button that gets a frame (first: the first of two with this name), tab the tab it is on, row the line in a list, ed the text box, ok when it is ticked (d is the record as it is saved, o the name of the open one)
const stGo=(k,v,path,ok)=>({t:w(k,v),open:{path},ok:ok||((d,o)=>!!d||desk.path().join('/')==path.split('/').slice(2).join('/'))});
const stRec=(dt,name,shown)=>({t:w('s_open',{name:shown||name}),open:{dt,name},ok:(d,o)=>o==name});
const stFld=(label,v,key,more={})=>({t:w('s_acct',{label,v}),lab:label,ok:d=>d?key?same(d[key],v):true:same(desk.val(label),v),...more});
const stBtn=(v,ok,more={})=>({t:w('s_press',{v}),btn:v,ok:ok||(d=>!!d),...more});
const stMenu=(btn,item,ok,k='s_menu')=>({t:w(k,{btn,item}),btn,item,ok:ok||(d=>!!d)});
