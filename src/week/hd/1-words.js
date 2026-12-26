// ---------- the words of the week in Helpdesk ----------
Object.assign(WORDS,{
  few2:'The week needs this first:',fewCust:'Two customers, best with a person for each',fewAgent:'You, as an agent. Without that you can’t take a ticket',
  usesT:'The customers, colleagues and teams are your own. What they say is made up.',
  day0t:'The first calls',day1t:'Questions and colleagues',day2t:'The same case twice',day3t:'Solved, or not',day4t:'The owner asks',

  // the messages: the page writes the people, teams and types in the places with curly brackets
  tick_open:'{name} here, from {org}. The machine does not start since this morning. The red light is on.',tick_title:'Machine does not start, red light',
  prio_open:'Nobody can work here. Is our case marked as urgent?',
  take_open:'Who looks after {org}? Please put your own name on the ticket.',
  reply_open:'Did you get my message? What happens now?',
  hask1_open:'How many tickets are open right now?',
  tick2_open:'{name} here, from {org}. How often should the machine be cleaned? We find nothing in the papers.',tick2_title:'How often to clean the machine',
  type_open:'At {org} nothing is broken. Please set the type of their ticket to “{type}”, so that we can count them later.',
  inner_open:'{org} has not paid the last bill. Tell the others on the ticket about the machine. The customer must not read it.',
  team_open:'The team “{team}” takes care of this one. Please give them the ticket of {org}.',
  tick3_open:'{org} sent a mail to me, not to you: “The machine still does not start.” Please make a ticket from it. We tidy up after that.',tick3_title:'Machine still does not start',
  merge_open:'Now {org} has two tickets for one machine. Please merge the new one into the old one.',
  wait_open:'I can send you a photo of the red light tonight, not before.',
  solve_open:'It runs again. Your man was here at nine. Thank you!',
  again_open:'I thanked you too early. It stopped again, with the same red light.',
  art_open:'This is the third one this month. What helps: pull the plug, wait one minute, plug it in again. Please write it down for everybody, with a title that people find.',art_title:'The red light is on: what helps',
  reply2_open:'What can we do ourselves when it happens again?',reply2_help:'Write to them what helps: pull the plug, wait one minute, plug it in again.',
  hask2_open:'How many tickets did we get today?',hask3_open:'Which customer has the most open tickets?',

  // the jobs, for the list at the end
  j_tick:'Enter a new ticket',j_prio:'Mark a ticket as urgent',j_take:'Put your name on a ticket',j_reply:'Answer a customer',j_hask:'Find a number in Helpdesk',j_type:'Set the type of a ticket',j_inner:'Write a comment only for colleagues',j_team:'Give a ticket to another team',j_merge:'Merge two tickets',j_wait:'Let a ticket wait for the customer',j_solve:'Solve a ticket',j_again:'Open a ticket again',j_article:'Write down what helps, for everybody',
  n_HDTicket:'ticket',n_Communication:'reply',n_Comment:'comment',n_HDArticle:'article',n_change:'change',t_Communication:'your reply on #{n}',t_Comment:'your comment on #{n}',
  safe_reply:'A reply on a ticket still goes out as a real email. Open `HD Settings` and tick `Skip e-mail workflow`.',
  lo_mail:'This copy can’t send a reply. In `HD Settings`, `Skip e-mail workflow` is off:',lo_team:'There is no second team yet:',lo_type:'There are no ticket types yet:',
  faster:'Your first ticket took {a} min. Your last one took {b} min.',resBill:'A ticket took {a} min at first, {b} min at the end.',

  // what can be wrong
  x_subj:'The subject says too little. Write what it is about, for example “{want}”. Press it at the top to change it.',x_head:'The title says too little. Write what it is about, for example “{want}”.',x_short:'It is nearly empty. Write one full sentence.',x_out:'That went to the customer. For colleagues only, press `Comment`.',x_in:'That is a comment. The customer does not see it. Send it as `Reply` or `Email`.',x_again:'You made a new ticket. It is the same case. Open {want} again, so that the whole story stays in one place.',x_draft:'It is still a draft, so nobody finds it. Press `Publish`.',x_state:'The status should be {want}. You have {got}.',x_into:'It went into {got}. It belongs to {want}.',x_mine:'Your name is not on it yet.',

  // messages of the site, in plain words
  e_mail:'This copy can’t send mail. That belongs to the setup. Tell {coach}: `HD Settings`, `Skip e-mail workflow`.',

  // the steps
  h_reply:'At the bottom, press `Reply` (or `Send a reply`). If the box shows `Email` and `Comment`, choose `Email`.',h_write:'Write to them what happens now.',h_comment:'At the bottom, press `Comment`, the speech bubble. If the box shows `Email` and `Comment`, choose `Comment`.',h_inner:'Write what your colleagues should know.',h_more:'Press the three dots at the top, then `Merge Ticket`.',h_pick:'`Select Ticket`: {v}. Press `Merge`.',h_wait:'Press the status at the top, `{btn}`, then `{item}`. The clock for this ticket stops until they answer.',
  h_kb:'Open `Knowledge Base` on the left. Press `Create`, then `Article`.',h_text:'Below it, write what helps.',h_publish:'Press `Publish`. Choose who may read it. Press `Publish` again.',h_state:'`Status Category`, {v}.',h_group:'Press `Group`, then `Customer`. Look only at the open tickets.',
});
