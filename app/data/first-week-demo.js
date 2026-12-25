// ---------- a pretend site, to try First week without ERPNext. Dojo adds this only for "Try it": a customer's page never has it ----------
const DEMO=(()=>{const SVC=PLAN.kind=='service',co=SVC?'Kumudini Home Care':'Kumudini Home Store',ab=' - KHS',t0='2026-01-01 09:00:00',W1='Main Store'+ab,W2='Shop'+ab,base={owner:'demo',creation:t0,modified:t0,docstatus:0};
  const I=SVC?[['Home Visit',640,0,0,'',18],['Extra Hour',325,0,0,'',18],['Yearly Check',1800,0,0,'',18],['Deep Cleaning',2400,0,0,'',18]]
    :[['Steel Pot 5 L',640,430,12,'Box',12],['Lunch Box 3 Tier',325,215,24,'Carton',12],['Water Bottle 1 L',180,115,48,'',18],['Gas Lighter',95,58,0,'',18],['Bamboo Tray',260,170,0,'',5]];
  const TB={Company:[{...base,name:co,abbr:'KHS',default_currency:'INR',country:'India',gstin:'27AAAAA0000A1Z5'}],
    Item:I.map(i=>({...base,name:i[0],item_name:i[0],stock_uom:'Nos',is_sales_item:1,is_stock_item:SVC?0:1,has_batch_no:0,has_serial_no:0,uoms:i[3]?[{uom:'Nos',conversion_factor:1},{uom:i[4]||'Box',conversion_factor:i[3]}]:[]})),
    Customer:[['Hotel Suryatej','27BBBBB0000B1Z5'],['Madhurika Stores','27CCCCC0000C1Z5'],['Walk-in Customer',''],['Nilambari Traders','24DDDDD0000D1Z5']].map(([n,g])=>({...base,name:n,customer_name:n,gstin:g,customer_type:n[0]=='W'?'Individual':'Company'})),
    Supplier:[['Lohagad Utensils','27EEEEE0000E1Z5']].map(([n,g])=>({...base,name:n,supplier_name:n,gstin:g})),
    Warehouse:[[W1,'Main Store'],[W2,'Shop']].map(([n,w])=>({...base,name:n,warehouse_name:w,company:co,warehouse_type:''})),
    Account:[['Cash','Cash','Asset'],['Bank of Maharashtra','Bank','Asset'],['Electricity','','Expense'],['Debtors','Receivable','Asset']].map(([n,t,r])=>({...base,name:n+ab,account_name:n,account_type:t,root_type:r,company:co})),
    Bin:(SVC?[]:I).map((i,k)=>({...base,name:'b'+k,item_code:i[0],warehouse:W1,actual_qty:[36,60,96,150,40][k]})),User:[{...base,name:'asha@example.com',full_name:'Asha'}],
    'Sales Invoice':[['OLD-41','Madhurika Stores',18600],['OLD-44','Hotel Suryatej',9200]].map(([n,c,a])=>({...base,name:n,customer:c,outstanding_amount:a,base_grand_total:a,docstatus:1,is_opening:'Yes',company:co,posting_date:'2026-01-01',items:[]}))};
  const list=dt=>TB[dt]=TB[dt]||[],fit=(r,[f,o,v])=>{const x=r[f];return o=='='?x==v||(v===0&&x==null):o=='!='?x!=v:o=='>'?x>v:o=='>='?x>=v:o=='<='?x<=v:o=='in'?v.includes(x):true};
  const it=n=>I.find(i=>i[0]==n),rate=(n,u,side)=>{const i=it(n),p=side?i[2]:i[1];return u=='Nos'?p:Math.round(p*i[3]*.95)};
  Object.assign(api,{user:async()=>'asha@example.com',list:async(dt,f,w=[],o={})=>list(dt).filter(r=>w.every(x=>fit(r,x))).slice(0,o.n||200).map(r=>({...r})),doc:async(dt,n)=>JSON.parse(JSON.stringify(list(dt).find(r=>r.name==n))),
    line:async c=>{const i=it(c.item_code),cf=c.uom=='Nos'?1:i[3];return{price_list_rate:rate(c.item_code,c.uom,c.doctype=='Purchase Invoice'),conversion_factor:cf,warehouse:W1,item_tax_rate:JSON.stringify({['Output Tax CGST'+ab]:i[5]/2,['Output Tax SGST'+ab]:i[5]/2,['Output Tax IGST'+ab]:i[5]})}}});
  desk.boot=()=>({sysdefaults:{company:co,currency:'INR',time_zone:Intl.DateTimeFormat().resolvedOptions().timeZone,date_format:'dd-mm-yyyy'}});
  const N={},PRE={'Sales Invoice':'SINV-26-','Purchase Invoice':'PINV-26-','Payment Entry':'PAY-26-',Quotation:'QTN-26-','Sales Order':'SO-26-','Purchase Order':'PO-26-','Stock Entry':'STE-26-','Stock Reconciliation':'COUNT-26-','Journal Entry':'JV-26-','Purchase Receipt':'PREC-26-','Delivery Note':'DN-26-'};
  const move=(i,wh,q)=>{const b=list('Bin').find(b=>b.item_code==i&&b.warehouse==wh);b?b.actual_qty+=q:list('Bin').push({...base,name:'b'+list('Bin').length,item_code:i,warehouse:wh,actual_qty:q})};
  // the paper a careful person would make for this message, or one with a mistake in it. It starts as a draft
  const find=n=>['Sales Invoice','Purchase Invoice'].flatMap(list).find(r=>r.name==n),kill=n=>{const o=find(n);if(o){o.docstatus=2;o.modified+='x'}};
  function paper(t,bad,name){const x=t.x.want,dt=t.dt(),now=siteTime(Date.now()),d={...base,doctype:dt,owner:'asha@example.com',creation:now,modified:now+Math.random(),company:co,posting_date:today()};
    d.name=name||(x.old?x.old+'-1':(PRE[dt]||'')+String(N[dt]=(N[dt]||0)+1).padStart(5,'0'));
    if(x.rows){const s=x.ret?-1:1,p=x.party,buy=/Purchase/.test(dt);d.items=x.rows.map((r,k)=>{const q=(r.q+(bad&&!k?1:0))*s,v=r.rate??rate(r.item.id,r.uom,buy);return{item_code:r.item.id,item_name:r.item.name,qty:q,uom:r.uom,conversion_factor:r.cf,stock_qty:q*r.cf,rate:v,amount:v*q,net_amount:v*q,warehouse:W1,sales_order:x.order,against_sales_order:x.order,purchase_order:x.order,delivery_note:x.order,purchase_receipt:x.order}});
      const net=d.items.reduce((a,i)=>a+i.amount,0),tax=d.items.reduce((a,i)=>a+i.amount*it(i.item_code)[5]/100,0),far=p.st&&p.st!='27',all=Math.round(net+tax);
      d.taxes=(far?['igst']:['cgst','sgst']).map(g=>({gst_tax_type:g,tax_amount:tax/(far?1:2)}));
      Object.assign(d,{total_taxes_and_charges:tax,grand_total:net+tax,rounded_total:all,base_grand_total:net+tax,base_rounded_total:all,base_net_total:net,outstanding_amount:all,update_stock:x.moves?1:0,is_return:x.ret?1:0,return_against:x.ret||'',bill_no:x.no||'',delivery_date:plusDays(3),schedule_date:plusDays(3)},buy?{supplier:p.id,supplier_name:p.name}:dt=='Quotation'?{party_name:p.id,customer_name:p.name}:{customer:p.id,customer_name:p.name});
      if(x.old){kill(x.old);d.amended_from=x.old}}
    else if(x.way){const a=x.amt-(bad?100:0);Object.assign(d,{payment_type:x.way,party_type:x.way=='Pay'?'Supplier':'Customer',party:x.party.id,party_name:x.party.name,paid_amount:a,paid_to:x.way=='Pay'?'Creditors'+ab:x.cash?'Cash'+ab:BANK,paid_from:x.way=='Pay'?BANK:'Debtors'+ab,mode_of_payment:x.cash?'Cash':'',reference_no:x.cash?'':(t.x.open.match(/(?:UPI|NEFT|TRF)\d+/)||['-'])[0],reference_date:today(),references:[{reference_name:x.bill,allocated_amount:a}],unallocated_amount:0})}
    else if(x.move){const r=x.move;Object.assign(d,{purpose:'Material Transfer',items:[{item_code:r.item.id,qty:r.q,uom:r.uom,conversion_factor:r.cf,transfer_qty:r.q*r.cf,s_warehouse:bad?x.to:x.from,t_warehouse:bad?x.from:x.to}]})}
    else if(x.count)Object.assign(d,{purpose:'Stock Reconciliation',items:[{item_code:x.count.id,warehouse:x.wh,qty:x.qty-(bad?5:0),current_qty:x.qty+1}]});
    else if(x.exp)Object.assign(d,{total_debit:x.exp,accounts:[{account:(bad?'Debtors':'Electricity')+ab,debit:x.exp},{account:BANK,credit:x.exp}]});
    else Object.assign(d,{name:bad?'Navrang':x.name,customer_name:bad?'Navrang':x.name,customer_type:'Company',mobile_no:X.new.mobile});
    return d}
  // what a submitted paper changes: the stock, and what is still open on a bill
  function book(x,d){const dt=d.doctype;if(x.rows&&(d.update_stock||/Note|Receipt/.test(dt)))d.items.forEach(i=>move(i.item_code,W1,(/Purchase/.test(dt)?1:-1)*i.stock_qty));
    if(x.way){const b=find(x.bill);if(b)b.outstanding_amount=0}if(x.move){const q=x.move.q*x.move.cf;move(x.move.item.id,x.from,-q);move(x.move.item.id,x.to,q)}if(x.count)move(x.count.id,x.wh,-1)}

  // ---- the pretend form on the right. P is what it shows: d the paper, n how many fields are filled, st new, draft or done; or r, a report ----
  let P=null,busy=false;const BANK='Bank of Maharashtra'+ab,BUY=dt=>/Purchase/.test(dt);
  const table=(head,rows,foot='')=>`<div class="pt"><table><thead><tr>${head.map((h,i)=>`<th class="${h[1]||''}">${h[0]}</th>`).join('')}</tr></thead><tbody>${rows.map(r=>`<tr>${r.map((c,i)=>`<td class="${head[i][1]||''}">${esc(c)}</td>`).join('')}</tr>`).join('')}</tbody>${foot}</table></div>`;
  // the fields of a paper, with the names ERPNext gives them: [key, label, value] and the rows of its table
  function parts(d){const dt=d.doctype,f=[],n=v=>v==null||v===''?'':num(v);let head=[],rows=[],k='items';
    if(dt=='Payment Entry'){const pay=d.payment_type=='Pay';f.push(['payment_type','Payment Type',d.payment_type],['party','Party',d.party_name],d.mode_of_payment?['mode_of_payment','Mode of Payment',d.mode_of_payment]:[pay?'paid_from':'paid_to',pay?'Account Paid From':'Account Paid To',pay?d.paid_from:d.paid_to],['paid_amount','Paid Amount',d.paid_amount!=null?money(d.paid_amount):'']);if(d.reference_no)f.push(['reference_no','Cheque/Reference No',d.reference_no]);k='references';head=[['Name'],['Allocated','r']];rows=(d.references||[]).map(r=>[r.reference_name,n(r.allocated_amount)])}
    else if(dt=='Stock Entry'){f.push(['stock_entry_type','Stock Entry Type',d.purpose]);head=[['Source Warehouse'],['Target Warehouse'],['Item Code'],['Qty','r']];rows=(d.items||[]).map(i=>[i.s_warehouse,i.t_warehouse,i.item_code,n(i.qty)])}
    else if(dt=='Stock Reconciliation'){f.push(['purpose','Purpose',d.purpose]);head=[['Item Code'],['Warehouse'],['Quantity','r'],['Current Qty','r']];rows=(d.items||[]).map(i=>[i.item_code,i.warehouse,n(i.qty),n(i.current_qty)])}
    else if(dt=='Journal Entry'){f.push(['voucher_type','Entry Type','Journal Entry']);k='accounts';head=[['Account'],['Debit','r'],['Credit','r']];rows=(d.accounts||[]).map(a=>[a.account,n(a.debit),n(a.credit)])}
    else if(dt=='Customer')f.push(['customer_name','Customer Name',d.customer_name],['customer_type','Customer Type',d.customer_type],['mobile_number','Mobile Number',d.mobile_no]);
    else{f.push([BUY(dt)?'supplier':dt=='Quotation'?'party_name':'customer',BUY(dt)?'Supplier':'Customer',d.supplier_name||d.customer_name]);
      if(dt=='Purchase Invoice')f.push(['bill_no','Supplier Invoice No',d.bill_no]);if(dt=='Sales Order')f.push(['delivery_date','Delivery Date',d.delivery_date&&dmy(d.delivery_date)]);if(dt=='Purchase Order')f.push(['schedule_date','Required By',d.schedule_date&&dmy(d.schedule_date)]);
      if(d.is_return)f.push(['is_return','Is Return (Credit Note)',true],['return_against','Return Against',d.return_against]);if(/Invoice/.test(dt)&&(d.update_stock||!d.items))f.push(['update_stock','Update Stock',!!d.update_stock]);
      head=[['Item'],['Quantity','r'],['UOM'],['Rate','r'],['Amount','r']];rows=(d.items||[]).map(i=>[i.item_name,n(i.qty),i.uom,n(i.rate),n(i.amount)])}
    return{f,head,rows,k}}
  const size=d=>{const p=parts(d);return p.f.length+p.rows.length};
  // the form as far as it is filled: "Show me how" ticks its steps from this
  function live(){if(!P||!P.d)return null;const p=parts(P.d),d={...P.d,docstatus:P.st=='done'&&!SAVED.has(P.d.doctype)?1:0,__islocal:P.st=='new'?1:0};p.f.slice(P.n).forEach(x=>{d[x[0]]=null;if(x[0]=='stock_entry_type')d.purpose=null});if(d[p.k])d[p.k]=d[p.k].slice(0,Math.max(0,P.n-p.f.length));return d}
  const REP={'Sales Register':()=>{const L=list('Sales Invoice').filter(r=>r.docstatus==1&&r.is_opening!='Yes'),c=k=>L.reduce((a,r)=>a+r[k],0);return[[['Voucher'],['Customer'],['Net Total','r'],['Grand Total','r']],L.map(r=>[r.name,r.customer_name,num(r.base_net_total),num(r.base_grand_total)]),['Total','',num(c('base_net_total')),num(c('base_grand_total'))]]},
    'Stock Balance':()=>[[['Item'],['Warehouse'],['Balance Qty','r']],list('Bin').filter(b=>b.actual_qty).map(b=>[b.item_code,b.warehouse,num(b.actual_qty)]).sort((a,b)=>a[0]<b[0]?-1:1)],
    'Accounts Receivable Summary':()=>{const m={};list('Sales Invoice').filter(r=>r.docstatus==1&&r.outstanding_amount).forEach(r=>m[r.customer]=(m[r.customer]||0)+r.outstanding_amount);return[[['Customer'],['Outstanding Amount','r']],Object.entries(m).map(([c,a])=>[c,num(a)])]}};
  const report=v=>{const[h,r,t]=REP[v]();return table(h,r,t?`<tfoot><tr>${t.map((c,i)=>`<td class="${h[i][1]||''}">${esc(c)}</td>`).join('')}</tr></tfoot>`:'')};
  Object.assign(desk,{win:()=>null,mark(){},route:()=>P&&P.d&&P.st!='new'?['Form',P.d.doctype,P.d.name]:[],form:dt=>P&&P.d&&P.d.doctype==dt&&T()&&!done(T())&&(P.st!='done'||P.t==T().uid)?{doc:live()}:null,
    open(o){if(busy)return;P=o.report?{r:o.report}:o.name?{d:[...list(o.dt)].find(r=>r.name==o.name)||{doctype:o.dt},n:99,st:'done'}:{d:{doctype:o.dt},n:0,st:'new'};paint()}});
  const slow=()=>wide()&&!ui.quick&&!matchMedia('(prefers-reduced-motion:reduce)').matches,wait=ms=>new Promise(r=>setTimeout(r,slow()?ms:20));
  async function act(t,bad){if(busy||!t||!t.x||done(t))return;if(t.ask)return desk.open(t.x.how[0].open);busy=true;const dt=t.dt(),L=list(dt),was=LOOK&&LOOK.doc&&LOOK.state!='right'?LOOK.doc.name:'',d=paper(t,bad,was),all=size(d);
    P={d,n:was?all:0,st:'new',t:t.uid};paint();while(P.n<all){await wait(260);P.n++;paint()}await wait(300);
    if(was)L.splice(0,L.length,...L.filter(r=>r.name!=was));L.push(d);P.st='draft';
    if(!bad&&!SAVED.has(dt)){await tick();await wait(900);d.docstatus=1;d.modified+='s';book(t.x.want,d)}
    if(!bad||SAVED.has(dt))P.st='done';busy=false;await tick();paint()}

  const CSS=`.pn{height:100%;display:grid;grid-template-rows:auto minmax(0,1fr);gap:16px;padding:16px;background:var(--surface-gray-1)}
.ps{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:10px 24px}.ps b{font-weight:600}.ps p{max-width:52ch;font-size:14px;line-height:20px;color:var(--ink-gray-7)}
.pe{display:grid;grid-template-columns:190px minmax(0,1fr);border-radius:12px;overflow:hidden;background:var(--surface-base);box-shadow:var(--shadow-sm)}
.pm{padding:14px 8px;border-right:1px solid var(--outline-gray-1);background:var(--surface-gray-1);font-size:13px;color:var(--ink-gray-7)}.pm b{display:block;padding:0 10px 10px;font-size:14px;font-weight:600;color:var(--ink-gray-9)}.pm span{display:block;padding:5px 10px;border-radius:7px}.pm .on{background:var(--surface-raised);color:var(--ink-gray-9);box-shadow:var(--shadow-sm)}
.pd{overflow:auto}.pd header{display:flex;align-items:center;gap:10px;height:48px;padding:0 20px;border-bottom:1px solid var(--outline-gray-1)}.pd header b{font-size:15px;font-weight:600}
.pc{height:20px;padding:0 8px;border-radius:99px;font-size:12px;line-height:20px;font-weight:500;background:var(--amber-bg);color:var(--amber-ink)}.pc.draft{background:var(--red-bg);color:var(--red-ink)}.pc.done{background:var(--blue-bg);color:var(--blue-ink)}
.pf{display:grid;grid-template-columns:1fr 1fr;gap:14px 20px;padding:18px 20px}.pf div{min-width:0}.pf label,.pf small{display:block;margin-bottom:4px;font-size:13px;color:var(--ink-gray-6)}.pf p{min-height:30px;padding:4px 10px;border-radius:8px;background:var(--surface-gray-2);font-size:14px;line-height:22px;font-weight:500;overflow-wrap:anywhere}
.pf .tk{display:flex;align-items:center;gap:8px;font-size:14px}.pf .tk i{display:grid;place-items:center;width:16px;height:16px;border-radius:4px;box-shadow:inset 0 0 0 1px var(--outline-gray-4)}.pf .tk .y{background:var(--surface-gray-10);color:var(--ink-base);box-shadow:none}.pf .tk .ic{width:12px;height:12px;stroke-width:3}
.pw{margin:0 20px 20px}.pt{border:1px solid var(--outline-gray-2);border-radius:10px;overflow:auto}.pt table{width:100%;border-collapse:collapse;font-size:13px}.pt th,.pt td{padding:8px 10px;text-align:left;font-weight:420;border-bottom:1px solid var(--outline-gray-1)}.pt th{background:var(--surface-gray-2);color:var(--ink-gray-6)}.pt tbody tr:last-child td{border-bottom:0}.pt td:first-child{font-weight:500}.pt .r{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}.pt tfoot td{border:0;border-top:1px solid var(--outline-gray-2);font-weight:600}.pt .em td{color:var(--ink-gray-5);font-weight:420}
.px{display:grid;grid-template-columns:auto auto;justify-content:end;gap:4px 24px;margin:0 20px 20px;font-size:14px}.px dt{color:var(--ink-gray-6)}.px dd{margin:0;text-align:right;font-variant-numeric:tabular-nums}.px .g{font-weight:600;color:var(--ink-gray-9)}
.fr{outline:2px solid #0289f7;outline-offset:4px;border-radius:8px}.p0{padding:28px 20px;color:var(--ink-gray-6);font-size:14px;max-width:52ch}
@media (max-width:1180px){.pe{grid-template-columns:minmax(0,1fr)}.pm{display:none}}`;
  const SHOWN={Accounts:['Sales Invoice','Purchase Invoice','Payment Entry','Journal Entry','Accounts Receivable Summary','Sales Register'],Selling:['Customer','Quotation','Sales Order'],Buying:['Supplier','Purchase Order','Purchase Receipt'],Stock:['Item','Stock Entry','Stock Reconciliation','Delivery Note','Stock Balance']};
  function formHtml(t){if(P&&P.r)return `<header><b>${P.r}</b></header><div class="pw" style="margin-top:16px">${report(P.r)}</div>`;
    const d=P&&P.d;if(!d)return `<header><b>Home</b></header><p class="p0">${S&&S.i>=0?'The champion reads the message, then opens the right form here.':'Press the button on the left. Then messages come in, one by one.'}</p>`;
    const p=parts(d),z=ui.guide&&t&&!done(t)?stepsNow(t):null,on=z&&z.H[z.at]?z.H[z.at].f:'',far=P.n>=size(d),rows=p.rows.slice(0,Math.max(0,P.n-p.f.length));
    return `<header><b>${P.st=='new'?'New '+esc(d.doctype):esc(d.name)}</b><span class="pc ${P.st}">${P.st=='new'?'Not Saved':P.st=='draft'?'Draft':d.docstatus==2?'Cancelled':SAVED.has(d.doctype)?'Enabled':'Submitted'}</span></header>
      <div class="pf">${p.f.map(([k,l,v],i)=>{const y=i<P.n,c=k==on?'fr':'';return typeof v=='boolean'?`<div class="${c}"><small>&nbsp;</small><p class="tk" style="background:none;padding:0"><i class="${y&&v?'y':''}">${y&&v?icon('check'):''}</i>${l}</p></div>`:`<div class="${c}"><small>${l}</small><p>${y&&v?esc(v):''}</p></div>`}).join('')}</div>
      ${p.head.length?`<div class="pw ${p.k==on?'fr':''}">${rows.length?table(p.head,rows):table(p.head,[p.head.map((h,i)=>i?'':'No rows')]).replace('<tbody><tr>','<tbody><tr class="em">')}</div>`:''}
      ${far&&d.taxes?`<dl class="px"><dt>Total</dt><dd>${esc(money(d.base_net_total))}</dd>${d.taxes.map(x=>`<dt>${x.gst_tax_type.toUpperCase()}</dt><dd>${esc(money(x.tax_amount))}</dd>`).join('')}<dt class="g">Grand Total</dt><dd class="g">${esc(money(d.rounded_total))}</dd></dl>`:''}`}
  const can=t=>t&&t.x&&!done(t)&&S.pause==null&&!busy,bad=()=>!!(LOOK&&LOOK.miss&&LOOK.miss.length);
  const buttons=(t,c)=>btn('demoOk',t&&t.ask?'Open the report':bad()?'Correct it':'Do it right','solid',c?'':'disabled')+btn('demoBad','Make a mistake','outline',c&&!t.ask&&!bad()?'':'disabled');
  return{act,mini:t=>t.ask&&t.x?`<style>${CSS}.pt{max-height:220px}</style>${report(t.x.how[0].open.report)}`:`<div class="row">${buttons(t,can(t))}</div>`,
    pane(){const t=S&&T(),c=can(t),now=P&&(P.r||P.d&&P.d.doctype)||'Sales Invoice',m=Object.keys(SHOWN).find(k=>SHOWN[k].includes(now))||'Accounts';
      return `<style>${CSS}</style><div class="pn"><div class="ps"><div><b>You play the champion</b><p>On a practice site, ERPNext is open here and the champion does the work. In this try-out you only say what the champion does.</p></div><div class="row">${buttons(t,c)}</div></div>
        <div class="pe"><div class="pm" aria-hidden="true"><b>${m}</b>${SHOWN[m].map(x=>`<span class="${P&&x==now?'on':''}">${x}</span>`).join('')}</div><div class="pd">${formHtml(t)}</div></div></div>`}}})();
store.get=()=>null;store.set=()=>{};
DO.demoOk=()=>DEMO.act(T());DO.demoBad=()=>DEMO.act(T(),true);
