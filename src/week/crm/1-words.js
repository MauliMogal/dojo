// ---------- the words of the week in Frappe CRM ----------
Object.assign(WORDS,{
  few2:'The week needs this first:',fewWon:'A status for deals with the type Won, and one with the type Lost',fewOpen:'Two statuses for deals that are still open',
  usesT:'The people who call are made up. The statuses, reasons, colleagues and old customers are your own.',
  day0t:'New people call',day1t:'The second talk',day2t:'The offer',day3t:'Yes and no',day4t:'The owner asks',

  // the messages: the page writes the people, days and amounts in the places with curly brackets
  lead_open:'Hello, I am {name} from {org}. I found you on the internet. What would it cost for our shop? My number is {mobile}.',
  leadm_open:'{name} here, from {org}. Please send me your prices. My number is {mobile}, my email is {mail}.',
  leadp_open:'Hello, {name} here, my number is {mobile}. I need one for my flat. Do you sell to private people too?',
  task_open:'I am driving now. Please call me again on {date} at 11.',
  note_open:'One more thing for your offer: we are {n} people in two shops, and we need it before the next festival.',
  cask1_open:'How many new leads did we get today?',
  cnum_open:'I gave you an old number, sorry. The new one is {mobile}.',
  give_open:'{who} knows {org} well. Please give this lead to {who}.',
  conv_open:'That sounds good. Please send us an offer.',convf_open:'That sounds good. Please send us an offer. We can spend about {amt}, and we decide by {date}.',
  amt_open:'What can {org} bring us? I think {amt}. Please put it on the deal.',
  stage_open:'The offer for {org} went out by mail. Please put the deal on “{stage}”, so that I can see it.',
  deal_open:'You know us, we have bought from you before. Now we open a second place and need the same again.',dealf_open:'You know us, we have bought from you before. Now we open a second place and need the same again. We can spend about {amt}, and we decide by {date}.',
  again_open:'My partner is away this week. Ask me again on {date} at 11.',
  won_open:'We take it. When can you start?',
  lost_open:'Thank you for your offer. We bought from somebody else. Your price was too high for us.',
  junk_open:'{name} wanted one for a flat. We only sell to companies. Please close this lead.',
  tdone_open:'Did you call {org} again, as you promised? Then tick it off.',
  cask2_open:'How many deals are open right now?',cask3_open:'Which of our open deals is the biggest?',cask4_open:'How many deals did we win this month?',

  // the jobs, for the list at the end
  j_lead:'Enter a new lead',j_ctask:'Set a reminder',j_cnote:'Write a note',j_cask:'Find a number in the CRM',j_cnum:'Correct a phone number',j_give:'Give a lead to a colleague',j_conv:'Turn a lead into a deal',j_amt:'Put an amount on a deal',j_stage:'Move a deal forward',j_deal:'Enter a deal of an old customer',j_won:'Win a deal',j_lost:'Lose a deal, with the reason',j_junk:'Close a wrong lead',j_tdone:'Tick off a reminder',
  n_CRMLead:'lead',n_CRMDeal:'deal',n_CRMTask:'task',n_FCRMNote:'note',n_change:'change',
  safe_sync:'New leads still come in here, from {list}. The real site may miss them. Open `Lead Sync Source` and untick `Enabled`.',safe_phone:'The phone is still connected to this copy. Open `{list}` and untick `Enabled`.',
  lo_who:'There is no second person in the CRM yet:',lo_amt:'A deal shows no field for the amount:',lo_old:'There are no old customers in the CRM yet:',
  faster:'Your first lead took {a} min. Your last one took {b} min.',resBill:'A lead took {a} min at first, {b} min at the end.',

  // what can be wrong
  x_ref:'It does not hang on {want}. Open {want}. In the tab `Activity`, press `New`, then `{item}`.',x_hour:'The time should be {want}. You have {got}.',x_nobody:'Nobody has this task, so nobody is reminded. Set `Assigned To` to yourself.',x_note:'Write down what matters: how many people, two shops, and when they need it.',
  x_conv:'It does not come from the lead {want}. Open that lead and press `Convert to Deal`. The notes and the number come along.',x_reason:'The reason should be the price, for example {want}. You have {got}.',x_noreason:'The reason is missing. Without it nobody learns from this deal.',x_type:'`Status` should be {want}. You have {got}.',

  mendNew:'Correct it there.',mendTask:'Open `Tasks` on the left. Correct it there and press `Update`.',mendNote:'Open `Notes` on the left. Correct it there and press `Update`.',

  // messages of the site, in plain words
  e_forecast:'The CRM wants an amount and a date for every deal. Ask the customer, or put in your best guess.',

  // the steps
  c_new:'Open `{menu}` on the left. Press `Create`.',c_add:'In the tab `Activity`, press `New`, then `{item}`.',c_said:'`{label}`: write down what they said.',c_due:'`{label}`: {v}. Choose the day, then the time below it.',c_side:'On the right, `{label}`: {v}. Press Enter.',c_status:'Press the status at the top, `{btn}`, then `{item}`.',c_owner:'Press the name at the top, then choose {who}.',c_old:'Switch on `Choose Existing Organization`, so that you don’t type the same company twice.',c_done:'Open the task “{v}”.',
  c_count:'Press `Filter`, then `Add Filter`. {v} The number stands at the bottom right.',c_today:'`Created On`, today.',c_open:'`Status`, `Not In`, then the ones for won and lost.',c_big:'Press `Columns` and add the amount, if it is not there. Then look only at the open deals.',c_won:'`Status`, {v}, and `Closed Date` in this month.',
});
