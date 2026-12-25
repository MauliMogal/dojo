// ---------- ERPNext: is it right? Each function returns the points that are wrong, in plain words. An empty list means right ----------
const stockQty=i=>i.stock_qty!=null&&i.stock_qty!==''&&+i.stock_qty?+i.stock_qty:(+i.qty||0)*(+i.conversion_factor||1);
const qw=(n,u)=>num(n)+' '+u;
function judgeTrade(d,x){const m=[],s=x.ret?-1:1,got=d.customer||d.supplier||d.party_name||'';
  if(got!=x.party.id)m.push(w('x_party',{got:d.customer_name||d.supplier_name||got||w('x_none'),want:x.party.name}));
  if(x.old){const o=C1[x.old];if(d.amended_from!=x.old&&o&&o.docstatus==1)m.push(w('x_old',{old:x.old}))}
  if(x.ret){if(!d.is_return)return[w('x_ret')];if(d.return_against!=x.ret)m.push(w('x_against',{want:x.ret}))}
  const rows=(d.items||[]).filter(i=>i.item_code);let tax=0,taxed=true;
  for(const r of x.rows){const L=rows.filter(i=>i.item_code==r.item.id),want=qw(r.q,r.uom);if(!L.length){m.push(w('x_item',{item:r.item.name}));continue}
    const have=L.reduce((a,i)=>a+stockQty(i),0)*s,shown=L.map(i=>qw(i.qty*s,i.uom||r.item.uom)).join(' + ');
    if(!near(have,r.q*r.cf,.001))m.push(w(r.cf>1&&L.some(i=>near(i.qty*s,r.q,.001)&&i.uom!=r.uom)?'x_unit':'x_qty',{item:r.item.name,want,got:shown}));
    else{const amt=L.reduce((a,i)=>a+(+i.rate||0)*(+i.qty||0),0)*s/(r.q*r.cf),one=(r.rate??r.usual)/(r.rate!=null?1:r.cf); // the price of one piece
      if(!amt)m.push(w('x_zero',{item:r.item.name}));else if(one&&Math.abs(amt-one)>Math.max(.02,one*.012)&&!r.item.batch)m.push(w('x_price',{item:r.item.name,want:num(r.rate??r.usual),got:num(L[0].rate)}))}
    if(r.item.tax==null)taxed=false;else tax+=L.reduce((a,i)=>a+Math.abs(+i.net_amount||+i.amount||(+i.rate||0)*(+i.qty||0)),0)*r.item.tax/100}
  rows.filter(i=>!x.rows.some(r=>r.item.id==i.item_code)).forEach(i=>m.push(w('x_extra',{item:i.item_name||i.item_code})));
  const bill=/Invoice/.test(d.doctype);
  if(bill&&X.india&&X.gstin&&taxed&&tax>.5&&!(x.no&&!x.party.gstin)){const t=Math.abs(+d.total_taxes_and_charges||0),kinds=(d.taxes||[]).filter(r=>+r.tax_amount||+r.base_tax_amount).map(r=>(r.gst_tax_type||r.account_head||'').toLowerCase()),igst=kinds.some(k=>/igst/.test(k));
    if(!t)m.push(w('x_tax0',{want:money(tax)}));else if(x.igst&&!igst)m.push(w('x_igst',{party:x.party.name,state:x.party.state}));else if(!x.igst&&igst&&(!x.party.st||x.party.st==X.gstin.slice(0,2)))m.push(w('x_cgst',{party:x.party.name}))}
  if(x.moves&&X.goods&&bill&&!(PLAN.goodsOut=='note'&&d.customer)&&!d.update_stock&&!rows.some(i=>i.delivery_note||i.dn_detail||i.purchase_receipt||i.pr_detail))m.push(w('x_stock'));
  if(x.no&&d.doctype=='Purchase Invoice'&&!same(d.bill_no,x.no))m.push(w('x_billno',{want:x.no,got:d.bill_no||w('x_none')}));
  if(x.order&&!rows.some(i=>[i.sales_order,i.against_sales_order,i.purchase_order,i.delivery_note,i.purchase_receipt].includes(x.order)))m.push(w('x_order',{want:x.order,make:x.make}));
  return m}
function judgePay(d,x){const m=[],recv=x.way=='Receive';
  if(d.payment_type!=x.way)return[w(recv?'x_way':'x_wayOut')];
  if(d.party!=x.party.id)m.push(w('x_party',{got:d.party_name||d.party||w('x_none'),want:x.party.name}));
  if(!near(d.paid_amount,x.amt))m.push(w('x_amt',{want:money(x.amt),got:money(d.paid_amount)}));
  const a=recv?d.paid_to:d.paid_from,cash=X.cash.some(z=>z.name==a),bank=X.bank.some(z=>z.name==a),short=String(a||'').replace(/ - [^-]*$/,'')||w('x_none');
  if(x.cash&&!cash&&X.cash.length)m.push(w('x_cash',{got:short}));if(!x.cash&&!bank)m.push(w(recv?'x_bank':'x_bankOut',{got:short}));
  if(!(d.references||[]).some(r=>r.reference_name==x.bill&&+r.allocated_amount))m.push(w('x_ref',{want:x.show||x.bill}));return m}
function judgeMove(d,x){const m=[],r=x.move,sh=z=>String(z||'').replace(/ - [^-]*$/,'')||w('x_none');
  if((d.purpose||d.stock_entry_type)!='Material Transfer')return[w('x_type')];
  const L=(d.items||[]).filter(i=>i.item_code==r.item.id);if(!L.length)return[w('x_item',{item:r.item.name})];
  const have=L.reduce((a,i)=>a+(+i.transfer_qty||(+i.qty||0)*(+i.conversion_factor||1)),0);if(!near(have,r.q*r.cf,.001))m.push(w('x_qty',{item:r.item.name,want:qw(r.q,r.uom),got:qw(L[0].qty,L[0].uom||r.uom)}));
  if(L[0].s_warehouse!=x.from)m.push(w('x_from',{want:sh(x.from),got:sh(L[0].s_warehouse)}));if(L[0].t_warehouse!=x.to)m.push(w('x_to',{want:sh(x.to),got:sh(L[0].t_warehouse)}));return m}
function judgeCount(d,x){const r=(d.items||[]).find(i=>i.item_code==x.count.id&&i.warehouse==x.wh);return r&&(near(r.qty,x.qty,.001)||d.docstatus==1&&near((+r.current_qty||0)-r.qty,1,.001))?[]:[w('x_count',{item:x.count.name,wh:x.wn,want:num(x.qty)})]}
function judgeExp(d,x){const v=(r,k)=>+r[k+'_in_account_currency']||+r[k]||0,m=[];if(!(d.accounts||[]).some(r=>X.root[r.account]=='Expense'&&near(v(r,'debit'),x.exp)))m.push(w('x_exp',{want:num(x.exp)}));if(!(d.accounts||[]).some(r=>X.bank.some(b=>b.name==r.account)&&near(v(r,'credit'),x.exp)))m.push(w('x_expBank',{want:num(x.exp)}));return m}
const judgeCust=(d,x)=>same(d.customer_name,x.name)?[]:[w('x_name',{want:x.name})];
const judge=(d,x)=>x.rows?judgeTrade(d,x):x.way?judgePay(d,x):x.move?judgeMove(d,x):x.count?judgeCount(d,x):x.exp?judgeExp(d,x):judgeCust(d,x);
// how much a document looks like an answer to this message: right party, right items
const like=(d,x)=>{const p=d.customer||d.supplier||d.party_name||d.party,ids=(d.items||[]).map(i=>i.item_code);return(x.party&&p==x.party.id?4:0)+(x.rows||(x.move?[x.move]:[])).filter(r=>ids.includes(r.item.id)).length*2+(x.old&&d.amended_from==x.old?5:0)+(x.ret&&d.is_return?5:0)+(!x.ret&&d.is_return?-9:0)+(d.docstatus==1?1:0)+(d.docstatus==2?-20:0)};

// messages of ERPNext, in plain words. The second value marks what belongs to the setup, not to the person
const SAYS=[[/expense head changed|item price (?:added|updated)/i,'fine'],[/item is required in row|item code is required in row/i,'row'],[/units of|needed in|negative stock|insufficient stock/i,'stock'],[/hsn/i,'hsn',1],[/reference no|reference date|cheque\/reference/i,'ref'],[/linked with|is linked|cannot (?:cancel|delete)/i,'linked'],[/must be a whole number|cannot be a fraction/i,'whole'],[/positive number|negative quantity/i,'minus'],[/credit limit/i,'limit'],[/fiscal year/i,'year'],[/not permitted|no permission|not have .*permission|insufficient permission/i,'perm',1],[/default .*account|account .*(?:missing|not found)|please (?:set|select) .*account/i,'acct',1],[/duplicate|already exists|exists in purchase invoice/i,'dup'],[/mandatory|missing (?:fields|values?)|value missing|is required/i,'empty']];
