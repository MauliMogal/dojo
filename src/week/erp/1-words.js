// ---------- the words of the ERPNext week ----------
Object.assign(WORDS,{
  few2:'The week uses your own items, customers and suppliers. These are still missing:',fewItems:'2 items that you sell, with a price',fewCust:'2 customers',
  day0t:'Goods in, goods out',day1t:'New people, small mistakes',day2t:'From quotation to bill',day3t:'When things go wrong',day4t:'Money',
  helper2:'The other counter',
  chGate:'at the gate',chCounter:'at the counter',chShop:'in the shop',

  // the messages: an opening, then the lines (the page writes them, with the site's own items), then an end
  buy_open:'Delivery for you. Please check it and sign.',buy_close:'My bill number is {no}. Everything is in {wh}.',buyr_close:'Everything is in {wh}. My bill comes later.',
  rbill_open:'Here is my bill for the goods I brought, receipt {name}. The bill number is {no}.',dbill_open:'{cust} has the goods of delivery note {name}. Please send them the bill.',
  sell_open:'Good morning. Please send me today:',sell_close:'Same price as always. I pay next week.',
  counter_open:'I would like to take this with me:',counter_close:'I pay in cash.',
  cash_open:'Here is the money for bill {bill}: {amt}, in cash.',
  bank_open:'I paid your bill {bill} by UPI: {amt}. The reference is {ref}.',
  ask1_open:'How much did we bill today, all together?',ask2_open:'How many {item} are left? All places together.',ask3_open:'Who owes us the most money right now?',ask4_open:'What did we bill this week, all together?',
  cust_open:'Hello, we are new here and would like to buy from you every week. Our name is {name}. Mobile {mobile}. We have no GST number.',
  first_open:'Our first order, please:',first_close:'The usual price is fine.',
  fix_open:'Sorry, my mistake! I said {q1} {item}. I need {q2}. Can you correct the bill?',
  igst_open:'Please send these to us in {state}, by courier:',igst_close:'We need our GST number on the bill.',
  quote_open:'What do you charge for this? Please send me a quotation.',quote_close:'I need it today.',
  order_open:'The price is good. I take all of it. Please deliver by {date}.',
  deliver_open:'The order of {cust} is packed and the tempo is waiting. Please make the bill.',
  ret_open:'One {item} from bill {bill} is broken. I am sending it back.',
  po_open:'{item} is running low. Please order {q} from {supp}.',
  part_open:'I have only {q} {item} today. The rest comes next week. My bill number is {no}.',
  move_open:'We have no {item} left at {to}. Please send {q} from {from}.',
  count_open:'I counted {item} in {wh}. The site says {n}. I found {m}. One is missing.',
  paysup_open:'I paid {supp} from the bank today: bill {bill}, {amt}. The reference is {ref}. Please enter it.',
  exp_open:'The electricity bill came: {amt}. I paid it from the bank. Please enter it.',

  // the same messages, for a business that sells services
  day0t_s:'The first bills',chShop_s:'in the office',sell_open_s:'Good morning. Please do this for us this week:',counter_open_s:'I need this today:',first_open_s:'Please start with this for us:',
  igst_open_s:'We are in {state}. Please do this for us:',order_open_s:'The price is good. Please start. We need it by {date}.',deliver_open_s:'The work for {cust} is done. Please make the bill.',

  // and for a company outside India
  bank_open_x:'I paid your bill {bill} by bank transfer: {amt}. The reference is {ref}.',cust_open_x:'Hello, we are new here and would like to buy from you every week. Our name is {name}. Mobile {mobile}.',deliver_open_x:'The order of {cust} is packed and the van is waiting. Please make the bill.',

  // the jobs, for the list at the end
  j_buy:'Book goods from a supplier',j_sell:'Make a bill',j_cash:'Take a payment',j_ask:'Find a number',j_cust:'Add a new customer',j_igst:'Bill a customer in another state',j_fix:'Correct a wrong bill',j_quote:'Send a quotation',j_order:'Take an order',j_deliver:'Bill an order',j_delivern:'Deliver an order',j_dbill:'Bill a delivery',j_rbill:'Book the supplier’s bill',j_ret:'Take goods back',j_po:'Order from a supplier',j_part:'Book a part delivery',j_move:'Move stock',j_count:'Correct the stock',j_paysup:'Pay a supplier',j_exp:'Book an expense',

  // what the page says about the work
  n_SalesInvoice:'bill',n_PurchaseInvoice:'supplier bill',n_PaymentEntry:'payment',n_Quotation:'quotation',n_SalesOrder:'sales order',n_PurchaseOrder:'purchase order',n_PurchaseReceipt:'purchase receipt',n_DeliveryNote:'delivery note',n_StockEntry:'stock entry',n_StockReconciliation:'stock reconciliation',n_JournalEntry:'journal entry',n_Customer:'customer',
  faster:'Your first bill took {a} min. Your last one took {b} min.',
  lo_wh:'There is only one place for stock:',lo_igst:'There is no customer in another state:',lo_supp:'There is no supplier yet:',lo_stock:'You don’t sell goods from stock:',lo_bank:'There is no bank account in ERPNext yet:',
  usesT:'Your own items, customers and places, picked by the page.',
  resBill:'A bill took {a} min at first, {b} min at the end.',

  // what can be wrong, each with what to do
  x_item:'{item} is missing.',x_extra:'{item} is not in the message.',x_qty:'{item}: the message says {want}. You have {got}.',x_unit:'{item}: the message says {want}. You have {got}. Open the row with the pencil and change `UOM`.',
  x_zero:'{item} has no price. The rate is 0.',x_price:'{item}: the price should be {want}. You have {got}.',x_tax0:'There is no GST on it. It should be about {want}.',x_igst:'{party} is in {state}, another state. So the tax must be IGST.',x_cgst:'{party} is in your own state. So the tax must be CGST and SGST.',
  x_stock:'The goods did not move. `Update Stock` is not ticked.',x_billno:'The supplier’s bill number is {want}. You have {got}.',
  x_ret:'This is a normal bill. It must be a return: tick nothing, open the old bill and press `Create`, `Return / Credit Note`.',x_against:'It is not linked to bill {want}. Open that bill and press `Create`, `Return / Credit Note`.',
  x_order:'It is not linked to {want}, so {want} stays open. Open {want} and press `Create`, `{make}`.',x_old:'The old bill {old} still counts. Cancel it, or the customer has two bills.',
  x_amt:'The amount should be {want}. You have {got}.',x_ref:'The money is not matched to bill {want}, so that bill stays open.',x_cash:'It went into {got}. The money came in cash.',x_bank:'It went into {got}. The money went through the bank.',x_bankOut:'It was paid from {got}. The money went through the bank.',x_way:'This is money that goes out. The customer pays you, so choose `Receive`.',x_wayOut:'This is money that comes in. You pay the supplier, so choose `Pay`.',
  x_from:'It should leave {want}. You have {got}.',x_to:'It should go to {want}. You have {got}.',x_type:'Choose `Material Transfer` as `Stock Entry Type`.',x_count:'{item} in {wh}: type the quantity you found, {want}.',x_exp:'One line must be an expense account, with {want} in `Debit`.',x_expBank:'One line must be your bank account, with {want} in `Credit`.',
  x_name:'The name should be {want}.',

  // messages of ERPNext, in plain words
  e_stock:'There is not enough stock in that place. The goods are somewhere else, or not booked in yet. Look at the warehouse on the row.',e_stockIn:'There is not enough stock in that place. {item} is in {wh}. Change the warehouse, then save again.',e_hsn:'The item has no HSN code. That belongs to the setup, not to you. Tell {coach}.',e_row:'There is an empty row in the table. Tick that row, press `Delete`, and save again.',e_ref:'Money through the bank needs a reference. Type the number and the date.',e_whole:'This item is counted in whole pieces. Type a number without a point.',e_minus:'A normal bill has no minus. Goods that come back need a return.',e_year:'The date is outside the financial year. Look at the date.',e_limit:'This customer is over the credit limit. Ask who may allow it.',e_acct:'An account is missing in the setup. Tell {coach}.',

  // the steps
  s_bill:'Open bill {name}.',s_cust:'`Customer`: {v}',s_supp:'`Supplier`: {v}',s_party:'`Party`: {v}',s_billno:'`Supplier Invoice No`: {v}',s_stock:'Tick `Update Stock`. The goods move with this bill.',s_wh:'`{label}`: {v}',s_row:'In the table: {item}. `{qty}` {q}',s_rate:', `Rate` {v}',s_uom:'Press the pencil at the end of that row. Set `UOM` to {v}.',s_save:'Press `Save`. Look at the tax and the total.',
  s_create:'Press `Create`, then `{v}`. On a small screen `Create` is behind the three dots.',s_mode:'`Mode of Payment`: {v}',s_ref:'`Cheque/Reference No`: {v}, and today as the date.',s_qty:'Change the quantity of {item} to {v}.',s_date:'`{label}`: {v}',s_only:'Keep only {item}. Tick the other rows and press `Delete`.',s_type:'`Stock Entry Type`: Material Transfer',s_move:'In the table: `Source Warehouse` {from}, `Target Warehouse` {to}',s_count:'In the table: {item}. `Warehouse` {wh}, `Quantity` {v}',s_exp:'First line: account {acc}, `Debit` {v}',s_expB:'Second line: account {acc}, `Credit` {v}',s_name:'`Customer Name`: {v}',s_mob:'`Mobile Number`: {v}',s_purpose:'`Purpose`: Stock Reconciliation',
  s_repDate:'Set both dates to today.',s_repWeek:'Set the first date to {v}, the second to today.',s_repItem:'Set `Item` to {v}.',s_repSum:'The last line is the sum. Look at `Grand Total`.',s_repBal:'Add up the column `Balance Qty`.',s_repAR:'The column `Outstanding Amount` shows who owes what.',
});
