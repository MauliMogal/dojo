// ---------- the site. This page only reads: every call is a GET, with the login of the person in front of the screen ----------
const enc=encodeURIComponent,num=(n,d=2)=>(+n||0).toLocaleString(X.cur=='INR'?'en-IN':'en-US',{maximumFractionDigits:d}),near=(a,b,t=1)=>Math.abs((+a||0)-(+b||0))<=t;
async function GET(u){const r=await fetch(u,{headers:{Accept:'application/json'},credentials:'same-origin',cache:'no-store'});if(!r.ok)throw Object.assign(new Error('HTTP '+r.status),{status:r.status});return r.json()}
let api={
  user:async()=>(await GET('/api/method/frappe.auth.get_logged_user')).message,
  list:async(dt,fields,filters=[],o={})=>(await GET('/api/resource/'+enc(dt)+'?'+new URLSearchParams({fields:JSON.stringify(fields),filters:JSON.stringify(filters),order_by:o.order||'creation asc',limit_page_length:o.n||200}))).data||[],
  doc:async(dt,name)=>(await GET('/api/resource/'+enc(dt)+'/'+enc(name))).data,
  line:async ctx=>(await GET('/api/method/erpnext.stock.get_item_details.get_item_details?ctx='+enc(JSON.stringify(ctx)))).message, // what the form asks when an item is picked: price, tax, warehouse
};
const soft=(p,d)=>p.catch(()=>d);
const cookie=k=>{const m=document.cookie.match('(?:^|; )'+k+'=([^;]*)');return m?decodeURIComponent(m[1]):''};
const money=n=>{try{return new Intl.NumberFormat(X.cur=='INR'?'en-IN':'en-US',{style:'currency',currency:X.cur||'INR',currencyDisplay:'narrowSymbol'}).format(+n||0)}catch(e){return num(n)}};

// X holds what the week uses: the site's own items, customers, suppliers and places
let X={cur:'INR'};
const STATES={'01':'Jammu and Kashmir','02':'Himachal Pradesh','03':'Punjab','04':'Chandigarh','05':'Uttarakhand','06':'Haryana','07':'Delhi','08':'Rajasthan','09':'Uttar Pradesh','10':'Bihar','11':'Sikkim','12':'Arunachal Pradesh','13':'Nagaland','14':'Manipur','15':'Mizoram','16':'Tripura','17':'Meghalaya','18':'Assam','19':'West Bengal','20':'Jharkhand','21':'Odisha','22':'Chhattisgarh','23':'Madhya Pradesh','24':'Gujarat','26':'Dadra and Nagar Haveli and Daman and Diu','27':'Maharashtra','29':'Karnataka','30':'Goa','31':'Lakshadweep','32':'Kerala','33':'Tamil Nadu','34':'Puducherry','35':'Andaman and Nicobar Islands','36':'Telangana','37':'Andhra Pradesh','38':'Ladakh'};
const NEW=['Navrang Stores','Anmol Traders','Shubham Enterprises','Kiran General Stores'];

async function readSite(){
  const me=await api.user();if(!me||me=='Guest')throw Object.assign(new Error('guest'),{guest:true});
  const boot=desk.boot(),def=(boot&&boot.sysdefaults)||{};
  X={me,name:PLAN.name||cookie('full_name')||me.split('@')[0],cur:def.currency||'INR',can:boot&&boot.user?boot.user.can_create:null};
  const before=PLAN.start?[['creation','<=',PLAN.start]]:[],lt=async(dt,f,flt)=>{let r=await soft(api.list(dt,f,[...flt,...before]),null);if(r&&!r.length&&before.length)r=await soft(api.list(dt,f,flt),null);return r};
  X.sell=def.selling_price_list||'Standard Selling';X.buy=def.buying_price_list||'Standard Buying';
  const IF=['name','item_name','stock_uom','is_stock_item','has_batch_no','has_serial_no','creation'],IW=[['disabled','=',0],['has_variants','=',0],['is_sales_item','=',1],['is_fixed_asset','=',0],['name','!=','Opening Invoice Item']],PW=[['disabled','=',0],['is_frozen','=',0]];
  const [co,first,cust,supp,wh,acc,bin,price]=await Promise.all([api.list('Company',['name','abbr','default_currency','country','gstin']).catch(()=>api.list('Company',['name','abbr','default_currency','country'])),
    lt('Item',IF,IW),
    lt('Customer',['name','customer_name','customer_type','gstin','is_internal_customer'],PW).then(r=>r||lt('Customer',['name','customer_name','customer_type'],PW)),
    lt('Supplier',['name','supplier_name','gstin'],PW).then(r=>r||lt('Supplier',['name','supplier_name'],PW)),
    soft(api.list('Warehouse',['name','warehouse_name','warehouse_type','company'],[['is_group','=',0],['disabled','=',0]]),[]),
    soft(api.list('Account',['name','account_name','account_type','root_type','company'],[['is_group','=',0],['disabled','=',0]],{n:900}),[]),
    soft(api.list('Bin',['item_code','warehouse','actual_qty'],[['actual_qty','>',0]],{n:900}),[]),soft(api.list('Item Price',['item_code'],[['price_list','=',X.sell],['price_list_rate','>',0]],{n:400}),[])]);
  // a site can have thousands of items: start with those that have a price and stock. Not every login may read the price list, so stock alone counts too
  const has=new Set(bin.map(b=>b.item_code)),pr=[...new Set(price.map(p=>p.item_code))],best=(pr.length?[...pr.filter(n=>has.has(n)),...pr.filter(n=>!has.has(n))]:[...has]).slice(0,48),more=best.length&&(first||[]).length>=200?await lt('Item',IF,[...IW,['name','in',best]])||[]:[],
    rank=i=>{const k=best.indexOf(i.name);return k<0?99:k},items=[...more,...(first||[]).filter(i=>!more.some(m=>m.name==i.name))].sort((a,b)=>rank(a)-rank(b));
  const c=co.find(x=>x.name==def.company)||co[0];if(!c)throw new Error('no company');
  Object.assign(X,{co:c.name,abbr:c.abbr,cur:c.default_currency||X.cur,india:c.country=='India',gstin:c.gstin||'',date:(boot&&boot.sysdefaults&&boot.sysdefaults.date_format)||'dd-mm-yyyy'});
  // accounts and places
  const A=acc.filter(a=>a.company==c.name);X.root=Object.fromEntries(A.map(a=>[a.name,a.root_type]));X.cash=A.filter(a=>a.account_type=='Cash');X.bank=A.filter(a=>a.account_type=='Bank');
  X.exp=A.find(a=>a.root_type=='Expense'&&/electric|power/i.test(a.account_name))||A.find(a=>a.root_type=='Expense'&&/utilit/i.test(a.account_name))||A.find(a=>a.root_type=='Expense'&&/office|admin|misc/i.test(a.account_name));
  const W=wh.filter(x=>x.company==c.name&&!/transit|progress|finished|reject|scrap|expiry/i.test(x.name)&&!/transit/i.test(x.warehouse_type||''));
  X.bin=bin;
  const count=x=>bin.filter(b=>b.warehouse==x.name).length;W.sort((a,b)=>count(b)-count(a)||/shop|counter/i.test(a.name)-/shop|counter/i.test(b.name));
  // parties
  const home=X.gstin.slice(0,2),CF=['name','customer_name','customer_type','gstin','is_internal_customer'];let all=cust||[];
  if(all.length>=200){const q=(n,...f)=>soft(api.list('Customer',home?CF:CF.filter(x=>x!='gstin'),[...PW,...f],{n}),[]),m=(await Promise.all([...(home?[q(4,['gstin','like',home+'%']),q(4,['gstin','is','set'],['gstin','not like',home+'%'])]:[]),...['walk%','cash%','counter%'].map(t=>q(2,['customer_name','like',t]))])).flat();all=[...m,...all].filter((p,i,L)=>L.findIndex(z=>z.name==p.name)==i)} // many customers: look for one with a GST number, one in another state and the walk-in one
  const party=(p,n)=>({id:p.name,name:p[n]||p.name,gstin:p.gstin||'',st:(p.gstin||'').slice(0,2),one:p.customer_type=='Individual'}),C=all.filter(p=>!p.is_internal_customer).map(p=>party(p,'customer_name')),cashy=p=>/walk.?in|cash|counter|retail/i.test(p.name);
  X.cust=C;X.supps=(supp||[]).map(p=>party(p,'supplier_name'));
  const near_=p=>!home||!p.st||p.st==home,reg=C.filter(p=>!cashy(p)&&near_(p));
  X.cz=C.find(cashy)||reg.find(p=>p.one)||null;X.cx=reg.find(p=>p.gstin&&p!=X.cz)||reg.find(p=>p!=X.cz)||C.find(p=>p!=X.cz)||null;X.cz=X.cz||reg.find(p=>p!=X.cx)||C.find(p=>p!=X.cx)||X.cx;
  X.cy=X.india&&home?C.find(p=>p.st&&p.st!=home):null;if(X.cy)X.cy.state=STATES[X.cy.st]||'another state';
  X.s1=X.supps.find(p=>near_(p)&&p.gstin)||X.supps[0]||null;
  X.new={name:NEW.find(n=>!C.some(p=>p.name.toLowerCase()==n.toLowerCase()))||NEW[0],mobile:'90000 00001'};X.new.id=X.new.name;
  // items: goods with a price first, one of them with a bigger pack if there is one
  const plain=items.filter(i=>!i.has_serial_no&&!i.has_batch_no),pool=plain.length>1?plain:items,goods=pool.filter(i=>i.is_stock_item);X.goods=PLAN.kind!='service'&&goods.length>1;
  const svc=pool.filter(i=>!i.is_stock_item);let ready=[]; // a service business gets its services. Goods come in only when there are fewer than two
  for(const L of X.goods?[goods]:[svc,svc.concat(goods)]){ready=[];const c=L.slice(0,48);for(let k=0;k<c.length&&ready.length<(k<12?8:3);k+=6)(await Promise.all(c.slice(k,k+6).map(i=>soft(item(i),null)))).forEach(i=>{if(i&&i.price)ready.push(i)});if(ready.length>1)break}
  const pack=ready.find(i=>i.pack)||ready[0],rest=ready.filter(i=>i!=pack);X.items=ready;X.A=pack;X.B=rest[0]||pack;X.C=rest[1]||X.B;
  // the place the goods really come from: where the form looks first, or where they are
  X.w1=W.find(x=>x.name==(X.A||{}).wh&&(count(x)||!bin.length))||W[0]||null;X.w2=W.find(x=>x!=X.w1)||null;X.whs=W;X.formWh=(X.A||{}).wh||'';
  X.need=[...(ready.length<2?['fewItems']:[]),...(C.length<2?['fewCust']:[])];return X}
// what could still go out from this copy: real e-invoices, emails, webhooks. A login sees only what its roles allow
async function safety(){const b=desk.boot(),R=b&&b.user&&b.user.roles,may=(...L)=>!R||L.some(r=>R.includes(r)),boss=may('System Manager'),get=(ok,f)=>ok?soft(f(),null):null,P=[];
  const [g,mail,hook]=await Promise.all([get(X.india&&may('System Manager','Accounts Manager','Accounts User'),()=>api.doc('GST Settings','GST Settings')),get(boss,()=>api.list('Email Account',['name'],[['enable_outgoing','=',1]])),get(boss,()=>api.list('Webhook',['name'],[['enabled','=',1]]))]);
  if(g&&+g.enable_api&&!+g.sandbox_mode&&(+g.enable_e_invoice||+g.enable_e_waybill))P.push(w('safe_gst'));
  if(mail&&mail.length)P.push(w('safe_mail',{list:mail.slice(0,4).map(m=>m.name).join(', ')}));if(hook&&hook.length)P.push(w('safe_hook',{n:hook.length}));
  return{boss:!!hook,points:P}}
// the picks stay the same for the whole week, also when stock moves or new items come
function hold(p){const now={A:X.A.id,B:X.B.id,C:X.C.id,cx:X.cx.id,cz:X.cz.id,cy:X.cy?X.cy.id:'',s1:X.s1?X.s1.id:'',w1:X.w1?X.w1.name:'',w2:X.w2?X.w2.name:'',nw:X.new.name};if(!p)return now;
  for(const k of ['A','B','C'])X[k]=X.items.find(i=>i.id==p[k])||X[k];for(const k of ['cx','cz','cy'])X[k]=X.cust.find(c=>c.id==p[k])||X[k];X.s1=X.supps.find(s=>s.id==p.s1)||X.s1;for(const k of ['w1','w2'])X[k]=X.whs.find(z=>z.name==p[k])||X[k];X.new={...X.new,name:p.nw,id:p.nw};if(X.cy)X.cy.state=STATES[X.cy.st]||'another state';return p}
const wn=x=>x?(x.warehouse_name||x.name):'';

// price, tax and pack of one item, as the form would fill them in
const LINE=new Map(),mayMake=(...L)=>X.can?L.find(d=>X.can.includes(d)):L[0]; // the first paper of the list that this login can make
async function ask(i,uom,side='sell',p){const k=[i.id,uom,side].join('|');if(!LINE.has(k))LINE.set(k,api.line({item_code:i.id,uom,qty:1,company:X.co,currency:X.cur,conversion_rate:1,plc_conversion_rate:1,price_list_currency:X.cur,transaction_date:today(),update_stock:1,...(side=='sell'?{doctype:mayMake('Sales Invoice','Quotation','Sales Order','Delivery Note'),customer:(p||X.cx||{}).id,price_list:X.sell,selling_price_list:X.sell}:{doctype:mayMake('Purchase Invoice','Purchase Order','Purchase Receipt'),supplier:(p||X.s1||{}).id,price_list:X.buy,buying_price_list:X.buy})}).catch(e=>{LINE.delete(k);throw e}));return LINE.get(k)}
const rateOf=l=>{const r=+l.rate||(+l.price_list_rate||0)*(1-(+l.discount_percentage||0)/100);return Math.round(r*100)/100};
const taxOf=l=>{let t={};try{t=JSON.parse(l.item_tax_rate||'{}')}catch(e){}const g=n=>Object.entries(t).filter(([k])=>new RegExp(n,'i').test(k)&&!/rcm|reverse/i.test(k)).map(x=>+x[1])[0];return g('igst')??(g('cgst')!=null?g('cgst')*2:null)};
async function item(i){const it={id:i.name,name:i.item_name||i.name,uom:i.stock_uom,stock:!!i.is_stock_item,batch:!!i.has_batch_no};
  if(!mayMake('Sales Invoice','Quotation','Sales Order','Delivery Note')){it.price=1;it.tax=null;it.wh='';return it} // this login never sells, so no price is needed
  const l=await ask(it,it.uom);it.price=rateOf(l);it.tax=taxOf(l);it.wh=l.warehouse||'';
  if(it.price){const d=await soft(api.doc('Item',it.id),{}),u=(d.uoms||[]).filter(u=>u.uom!=it.uom&&u.conversion_factor>1&&u.conversion_factor<500).sort((a,b)=>/box|carton|case|pack|bag|dozen/i.test(b.uom)-/box|carton|case|pack|bag|dozen/i.test(a.uom)||a.conversion_factor-b.conversion_factor)[0];
    if(u){const p=await soft(ask(it,u.uom),null);it.pack={uom:u.uom,cf:u.conversion_factor,price:p?rateOf(p):0}}}
  return it}
async function buyRate(i){const l=await soft(ask(i,i.uom,'buy'),{});return rateOf(l)||+l.last_purchase_rate||nice(i.price*.7)}
const nice=n=>n>=1000?Math.round(n/50)*50:n>=100?Math.round(n/5)*5:Math.max(1,Math.round(n));
const onHand=(id,wh)=>X.bin.filter(b=>b.item_code==id&&(!wh||b.warehouse==wh)).reduce((s,b)=>s+b.actual_qty,0);
const today=(d=new Date())=>d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');
const dmy=s=>{const [y,m,d]=String(s).slice(0,10).split('-');return X.date=='mm-dd-yyyy'?`${m}-${d}-${y}`:X.date=='yyyy-mm-dd'?`${y}-${m}-${d}`:`${d}-${m}-${y}`};
const plusDays=n=>{const d=new Date();d.setDate(d.getDate()+n);return today(d)};
