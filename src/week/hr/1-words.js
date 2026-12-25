// ---------- the words of the week in Frappe HR ----------
Object.assign(WORDS,{
  few2:'The week uses your own people. This is still missing:',fewEmp:'3 people in the list Employee, with the status Active',
  usesT:'Your own people and leave types, picked by the page.',
  day0t:'Who is here, who is not',day1t:'New people, small mistakes',day2t:'Money for people',day3t:'When plans change',day4t:'Salary',
  chDesk:'at your desk',today:'today',onday:'on {date}',he:'a man',she:'a woman',

  // the messages: the page writes the people, the days and the leave types of this site in the places with curly brackets
  leave_open:'Good morning. I need {type} from {from} to {to}. It is a wedding in the family. My manager has said yes.',
  bal_open:'How many days of {type} do I still have?',
  duty_open:'I was at a customer all day on {date}, so I could not punch. Please correct it.',
  out_open:'Who is away on {date}?',
  join_open:'A new colleague starts on {date}: {name}, {sex}, born on {born}. Please put everything in.',joind_open:'A new colleague starts on {date}: {name}, {sex}, born on {born}. The department is {dept}. Please put everything in.',
  alloc_open:'{name} gets {n} days of {type}, from the first day until {to}.',
  lfix_open:'Sorry, my mistake. I need only {from}. The day after, I am back.',
  shift_open:'From {from} to {to} I work in the shift “{shift}”. My manager knows.',
  claim_open:'I was at a customer in another town. These are my bills:',claim_close:'The owner has said yes.',
  bonus_open:'{name} worked on a Sunday. Please add {amt} to the salary for {month}.',
  half_open:'My son is ill. I go home at lunch {date}. Please take half a day of {type}. My manager knows.',
  no_open:'I asked for {type} on {date}. My manager says no, because {other} is away that day. Please enter it, so that I have it in writing.',
  mob_open:'I have a new mobile number: {mobile}. Please change it.',
  bye_open:'I give notice today. My last day is {date}.',
  slip_open:'Please make the salary slip of {name} for {month}. Don’t submit it. I want to look at it first.',
  net_open:'What does {name} get on the bank account for {month}?',
  heads_open:'How many people work for us now?',

  // the jobs, for the list at the end
  j_leave:'Enter leave',j_bal:'Look up leave days',j_duty:'Correct a missing punch',j_out:'See who is away',j_join:'Add a new colleague',j_alloc:'Give leave days',j_lfix:'Correct a leave',j_shift:'Change a shift',j_claim:'Enter an expense claim',j_bonus:'Add an extra to a salary',j_half:'Enter half a day',j_no:'Enter a “no”',j_mob:'Change a person’s data',j_bye:'Enter a last day',j_slip:'Make a salary slip',j_net:'Read a salary slip',j_heads:'Count the people',
  n_LeaveApplication:'leave application',n_AttendanceRequest:'attendance request',n_Employee:'new employee',n_LeaveAllocation:'leave allocation',n_ShiftAssignment:'shift assignment',n_ExpenseClaim:'expense claim',n_AdditionalSalary:'additional salary',n_SalarySlip:'salary slip',n_change:'change',
  lo_leave:'Nobody has leave days in Frappe HR yet:',lo_shift:'There are not two shifts to choose from:',lo_claim:'The company has no account for expense claims yet:',lo_pay:'Nobody has a salary structure yet:',
  faster:'Your first leave took {a} min. Your last one took {b} min.',resBill:'A leave took {a} min at first, {b} min at the end.',

  // what can be wrong
  x_half:'It is half a day. Tick `Half Day`.',x_whole:'It is a whole day. Untick `Half Day`.',x_old:'The old leave {old} still counts. Cancel it first.',x_row:'{item} is missing.',x_amt:'{item}: the bill says {want}. You have {got}.',x_sanc:'{item}: nothing is allowed yet. `Sanctioned Amount` should be {want}.',x_more:'{item} is not in the message.',
  x_comp:'{got} takes money away. Choose something that adds money, for example {want}.',x_active:'This person still works here until the last day. Leave `Status` on Active.',x_month:'The slip is for {got}. It should be for {want}.',x_net:'The slip shows no salary. Choose `Payroll Frequency` Monthly first, then the employee again.',x_pdate:'`Payroll Date` should be a day in {want}. You have {got}.',

  // messages of the site, in plain words
  e_status:'First set `Status` to Approved or Rejected and save. Then submit. After `Amend` the status says Cancelled, so set it again.',e_apst:'First set `Approval Status` to Approved and save. Then submit.',e_struct:'Choose `Payroll Frequency` Monthly first, then the employee. If the message comes back, this person has no salary structure. Tell {coach}.',e_tpl:'The leave is saved. Only a mail template is missing. That belongs to the setup. Close the box and go on.',
  e_over:'There is leave for this person on these days already. Look at the list of leave applications.',e_bal:'This person has not enough days of this leave type left. Look at the type and the dates.',e_alloc:'This person has days of this leave type for this time already.',e_hol:'There is no holiday list for this person. That belongs to the setup. Tell {coach}.',e_appr:'Nobody is set who may approve this. That belongs to the setup. Tell {coach}.',e_acct:'An account is missing in the setup. Tell {coach}.',e_minus:'The date is before the person joined, or after the last day.',

  // the steps
  s_status:'`{label}`: {v}. Without this you can’t submit it.',s_halfd:'Tick `Half Day`.',s_tab:'Open the tab `{tab}`. `{label}`: {v}',s_bank:'In the table: `Expense Claim Type` {type}, `Amount` {v}',s_list:'Open `{menu}`, then `{doc}`.',s_out:'Look for leave with the status Approved on {date}.',s_bal:'Find {name}. Read the column {type}.',s_heads:'Filter `Status`: Active. The number stands at the top right of the list.',s_net:'Open the tab `Net Pay Info`. Read `Rounded Total`.',s_toone:'`To Date`: {v}. It is only one day now.',
});
