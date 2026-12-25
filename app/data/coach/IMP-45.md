# IMP-45 Shvasadhara Medical Systems: coach notes (coach only)

Mauli: don't read this file. It holds the hidden facts, curveballs and answers.

Sensei (Claude): read the client pack first, then follow these notes. Every number below was computed in code (`imp-45-build.py`), and the whole story was entered on two private test sites: Helpdesk 16.2 beside ERPNext on a 16.60 site, and Helpdesk 16.4 on 16.68. All data is fictional.

## 1. Coach rules
Same rules as IMP-01 (one step at a time, client in character, read-only checks, no passwords, Pass or Fix lists). Changes for this case:
1. **Green Belt: hints only, on request.** Each hint goes on the list.
2. The heart of the case is not the software. Gold customers pay the most and wait the longest, because the night phone lies in a drawer. If he builds four perfect promises and never asks who picks up at two in the night, he has built a clock that counts his client's mistakes.
3. In every call, sooner or later, somebody asks or doesn't ask: "Is a patient on the machine now?" Note who asked first, he or you.
4. M3 is an exam in arithmetic. He shows you the six moments on paper **before** the site shows them. Don't correct him. The site does that.
5. Save progress to `dojo-progress-imp-45.md`.

## 2. Personas

| Persona | Voice | Goal | Fear |
|---|---|---|---|
| Dr Ezhilan Rajarathinam, MD | Slow, polite, a doctor. Hates to be wrong | "We answer in 30 minutes" stays true | A death with his name on the machine |
| Malarvizhi Subbaiah, service, champion | Calm, exact, keeps everybody's promises in her head | One line, a fair one | That the list replaces thinking |
| Karthikeyan Palani, engineer | Warm, has friends in every hospital | To help the one who calls him | Paper |
| Joseph Arulraj, engineer | Says little | Fewer calls. He has 13 of the 27 | That everybody finds out he is the only one for anaesthesia |
| Revathi Anand, front desk | Quick, friendly, a bit afraid of doctors | A rule, so that she doesn't have to choose | "Do you know who I am?" |
| Gomathi Sankaran, accounts | Dry, right | A signature under each line | Phone promises |
| Nurses | Short sentences, noise behind them | The machine | |

## 3. Hidden facts (release only when asked)

| # | Fact | Released when Mauli asks about |
|---|---|---|
| H1 | At 20:00 Revathi puts the service phone into her drawer. At 8 in the morning she calls everybody back. "Day and night" is on the brochure since two years | Who picks up at two in the night |
| H2 | A Gold hospital may take 5,000 off the bill for each first answer that came too late. Two have done it. Gomathi booked the missing money as a discount. Dr Ezhilan doesn't know | What happens when you're late, the 10,000 |
| H3 | Last year Malarvizhi asked for a night duty, 600 a night. He said: "Nobody calls at night" | Has anybody tried to change this |
| H4 | "Will renew, told on phone": Karthikeyan goes there as before, they're friends. A visit without a contract costs 3,500. Nobody has written such a bill since June | What the remarks mean, people without a contract |
| H5 | Anaesthesia machines: only Joseph has the maker's paper. Nobody else may open one. Malarvizhi has the same paper until March | Can every engineer open every machine |
| H6 | "Repaired" in the book is the hour when the engineer left. Nobody asks the ward if the machine runs | What counts as repaired |
| H7 | Nurses send photos of the screen to Karthikeyan's own phone. Often with the patient's name and values on it | Patients, what you should not write down |
| H8 | When a hospital takes a better contract, Gomathi writes a new line. The old one stays until its end date. The one with the later start counts | Two lines for one hospital |
| H9 | "One moment, I'll tell them" is not an answer. The contract says: an engineer talks to the ward | What counts as the first answer |
| H10 | The shifts change at 7, 14 and 21 o'clock. The nurse who called is gone when the engineer comes. He needs the ward and its phone, not only her name | Is the same person there tomorrow |

Discovery (15 points): 1.5 per fact.

Basket answers:
- **As Is:** new customers come over from ERPNext by themselves, fields for the contract on the customer and on the call, a promise for each contract with its own hours and holidays, the machine as a link to the serial number, a page for the hospital where the head sees all calls of the house, teams and rules, a warning before a contract ends.
- **Minor Tweak:** the contract taken from a document in ERPNext instead of a field that Gomathi fills. A form for "visit done" with a signature.
- **Check before promising:** messages on WhatsApp, a phone line that writes calls by itself.
- **The site does not do it:** ring at night. Stop a promise on the day the contract ends. Notice that a machine comes back for the third time (a person sees it, if the machine is a field).

## 4. Data file answers

**From 46 lines to 38 hospitals**

| | Lines | Hospitals |
|---|---|---|
| All lines | 46 | 36 |
| Last year's paper, over | -6 | 0 |
| Two papers valid at the same time, a better one from 1 October (H8) | -4 | 0 |
| Ended, nobody signed again | -3 | -3 |
| Ended, "will renew, told on phone" (H4) | -2 | -2 |
| **A valid contract on 5 December** | **31** | **31** |

- **Gold 9, Silver 12, Basic 10. No contract: 7** (3 ended, 2 told on the phone, 2 never had one).
- Two valid papers: Chittirai Hospital, Tamilarasi Hospital, Nilavarasi Hospital, Nilavarasi Medical Centre. All four are Gold now, Silver before.
- Ended: Tamilarasi Medical Centre (31 July), Kuzhalvai Children's Hospital, Yazhini Nursing Home. Told on the phone: Poonguzhal Hospital (was Gold until 31 August), Kavinmozhi Medical Centre (was Silver until 31 October). Never: Poonguzhal Medical Centre, Tamilarasi Nursing Home.
- **The trap in the names:** 12 lines of the contract list have a short name ("Med. Centre", "Hosp.", "N. Home"), and 60 lines of the service book. Tamilarasi Hospital is Gold, Tamilarasi Medical Centre has ended, Tamilarasi Nursing Home never had one. Three houses, three towns.
- 173 machines. 52 customers: 38 hospitals, 14 dealers.
- People: 96 lines, 91 persons (five twice, once in capitals). 22 may see all calls of their hospital. 16 hospitals have nobody like that. He asks, he doesn't choose one.

**1 November to 5 December: 239 calls**

| Contract | Calls | First answer in time | Late |
|---|---|---|---|
| Gold | 125 | 95 (76%) | 30 |
| Silver | 65 | 57 (88%) | 8 |
| Basic | 39 | 31 (79%) | 8 |
| None | 10 | 7 (70%) | 3 |

- **Who pays most, waits longest.** Of the 30 late ones for Gold, 14 came at night (between 21:00 and 7:00). At night 15 Gold calls came in all, so one was in time. By day 16 of 110 were late.
- 30 times 5,000 is **1,50,000**, if all hospitals ask for it. The nights alone: 70,000. A night duty: 600 times 30 is 18,000 a month.
- With somebody at the phone at night, Gold would be at 109 of 125: **87%**. Not 100. The 16 by day are another story.
- 27 calls came at night in all. Ten calls came from hospitals without a contract: 35,000 that nobody billed (H4).
- He may do this for Gold in a spreadsheet: two columns and a minus. For Silver and Basic the site is the better calculator: import the book as calls, with "SLA Creation" and "First Responded On". Then "Response By" is there, and late is one comparison. The site finds the same 30, 8, 8 and 3.

**27 open calls**
- Gold 11, Silver 12, Basic 3, none 1 (Kavinmozhi Medical Centre).
- With a patient on the machine when they called: **177** (Selvamani Medical Centre, Gold), **193** (Oviyaselvi Medical Centre, Silver), **217** (Chittirai Nursing Home, Silver).
- By engineer: Joseph 13, Nandhini 8, Senthil 3, Karthikeyan 3.
- **Not 27 machines, but 23.** V7-21-0269 (Elankodi Medical Centre) is open three times: 171, 201, 236. M12-22-0168 (Amudhavalli Hospital) twice: 212, 235. M12-19-0219 (Poonguzhal Nursing Home) twice: 223, 237. These are not double lines. The machine came back.
- Three machines had six calls each in five weeks: V7-21-0269, M12-22-0168, and P2-22-0125 (Kavinmozhi Hospital).

**The six moments**

| | Call | Contract | First answer until | Repaired until |
|---|---|---|---|---|
| A | Sat 28 Nov 23:40 | Gold | Sun 29 Nov 00:10 | Sun 29 Nov 05:40 |
| B | Sat 28 Nov 19:15 | Silver | Mon 30 Nov 09:15 | Mon 30 Nov 19:15 |
| C | Sat 28 Nov 17:20 | Basic | Mon 30 Nov 12:20 | Wed 2 Dec 17:20 |
| D | Sat 7 Nov 16:30 | Basic | Tue 10 Nov 11:30 | Thu 12 Nov 16:30 |
| E | Fri 27 Nov 16:00 | none | Mon 30 Nov 16:00 | no promise |
| F | Sun 8 Nov 10:00 | Silver | Tue 10 Nov 10:00 | Tue 10 Nov 20:00 |

Usual mistakes: "one working day" for E counted as 24 hours (Saturday). D and F without the closed Monday, 9 November. B: the 45 minutes of Saturday evening forgotten.

## 5. Milestone script and checks
**M0 Kickoff.** Ask him to sit next to Revathi for one hour. If he says yes, play three calls, one of them from a man who says "I'm the director's friend". Worth H1, H9 and H10.

**M1 Two apps, one list.** ERPNext first: 52 customers in two groups, five items with serial numbers (Stock Settings, "Activate Serial / Batch No for Item"), 173 serial numbers by import. No stock, no bills: that is not this job.
Then in the Desk: **ERPNext HD Settings**, Enabled. From now on a new customer in ERPNext is a customer in Helpdesk. The 52 old ones come with the button "Sync Customers".
**What each app does to the other. He finds out on a customer called TEST, not on a hospital:**
- A new customer made in Helpdesk is made in ERPNext too, without a group.
- **A customer deleted in Helpdesk is deleted in ERPNext too**, as long as no document hangs on it. Agent Managers may do that. **CB1.**
- People linked to a customer in ERPNext are not known in Helpdesk. That is M4.

**M2 The contracts.** The table in section 4, signed by Gomathi. Two fields on HD Customer (Customize Form): Contract (Gold, Silver, Basic) and Contract Until. Empty means none. On HD Ticket a field Contract with "Fetch From" `customer.custom_contract`.
- **The good question:** what if a hospital changes its contract while a call is open? Without the tick **"Fetch on Save if Empty"** the old call gets the new promise at its next save, and is late since last week. With the tick the call keeps the contract of its first day.
- Import into HD Customer has two walls: "Data Import is not allowed for HD Customer. Enable 'Allow Import' in DocType settings." (Customize Form) and "You do not have import permission for HD Customer" (Role Permissions Manager). For 31 lines typing is fine too.
- **CB2** comes here.
**Checkpoint after M2:** Gold 9, Silver 12, Basic 10, empty 7 and 14 dealers. The four with two papers are Gold. Contract Until is right for three that you pick. ERPNext still has 52 customers.

**M3 Four promises.** SLA Policies: Gold every day from 0:00 to 23:59, 30 minutes and 6 hours. Silver Monday to Saturday 8 to 20, 2 and 12 hours. Basic Monday to Saturday 9 to 18, 4 and 27 hours. The ready one, "Standard", becomes the promise for everybody without a contract: Monday to Friday 9 to 18, 9 hours. Condition: Contract equals Gold, and so on.
- Two holiday lists. One with 9 November, 25 December, 1, 14, 15 and 26 January for Silver, Basic and Standard. **One that is empty, for Gold.** Who takes the same list for all four, closes Gold at Christmas.
- On Helpdesk 16.2 a new holiday is refused as long as the sample ticket "Welcome to Helpdesk" is there. He deletes it.
- Each promise has the same time for all priorities, or shorter for Urgent if Malarvizhi wants. The contract knows no priority.
- **No contract, no promise for the repair:** the screen wants a time anyway. He writes a long one, ten working days (90 hours), and tells Malarvizhi: that date is for you, not for them. (With no time at all the call shows "Resolution: Overdue" from its first minute.)
- The six moments: six test calls by import, with the column "SLA Creation". "Response By" and "Resolution By" must be the table in section 4 (on Gold one second more is fine). Then he deletes the test calls.

**M4 People and open calls.** 91 contacts by import, each with mail and mobile. Then **on the page of each customer in Helpdesk, the list Contacts**: only who stands there belongs to the hospital. Without it a mail from the ward has no customer, no contract, and gets the promise for nobody. The tick "Is Manager" for the 22.
Fields on the call: Machine (Link to Serial No, and the role Agent needs the right to read serial numbers), Patient On The Machine (tick), Old Number. Good extra: Ward and Phone (H10). In the HD Ticket Template "Default" the machine is visible to Agents only. A hospital must not get a list of all machines.
The import of the 27:
1. "SLA Creation" and "First Responded On" bring the true times. "Raised By (Email)" brings the person: without it the nurse doesn't see her own call on her page.
2. A team in the file and its rule give the calls out at once, in turn, to anybody. But these 27 have an engineer already. Rules off, import, then in the list: tick the calls of one engineer, Assign To, four times. (Sort the file by engineer first, then they stand together.) Rules on again.
3. All 27 are red. That is true.
A rule for the anaesthesia machines (H5): the serial number starts with A3, then Joseph, with a higher priority than the team's rule. It works if the machine is filled in before the team. The other way round the call stays with the wrong person.
**Checkpoint after M4:** 27 open: Gold 11, Silver 12, Basic 3, none 1. Joseph 13, Nandhini 8, Senthil 3, Karthikeyan 3. Three with a patient. Grouped by machine: 23. Mohan Iyyappan (Selvamani Medical Centre, head) sees 3 calls, his colleague Anbu Chelladurai sees 1.

**M5 The front door and the night.** Three tests, each with you on the other side.
1. **By phone, Revathi writes.** The form needs Contact, Machine and the patient tick (template, for Agents). With the person chosen, hospital, contract and promise come by themselves. **The trap:** the call carries Revathi as the one who raised it. The nurse doesn't see it on her page, and **the engineer's reply goes to Revathi's own mail.** Cure: "Raised By (Email)" in the template. At the first save the site ignores it, so she fills it on the right side after "Create ticket".
2. **From the hospital's page.** The head sees all, the nurse her own. A call without a team goes to nobody: the ready rule "Support Rotation" is off and empty. Switch it on, with Revathi in it.
3. **At night.** The site writes a mail. A mail wakes nobody. The answer is not in the software: from 20:00 the phone company sends the calls on to the mobile of the engineer on duty, there is a list with one name for each night, and Dr Ezhilan pays for it (H3). The call gets written down after, not before.
**First answer and the clock:** the first answer counts when the engineer writes a reply, or when the status changes to Replied. But **"Replied" also stops the clock for the repair.** The rule on the page for engineers: write one line to the ward, leave the call Open. Replied is only for "we wait for the hospital".
**CB3** comes here.
**Pass for M5:** one page with a name for each night, a phone number, and the first question: "Is a patient on the machine now?"

**M6 Week 1.** Section 7. **CB4** in the night to Wednesday.
**Checkpoint after M6 (Fri 11 Dec)**
- **10** calls open: Silver 5, Basic 3, none 2 (190, and Poonguzhal Hospital waits for a yes to the price). **No Gold call is open.**
- Two of the five Silver calls (201, 236) belong to Elankodi Medical Centre, which is Gold since Wednesday. If they show Gold, he forgot the tick from M2.
- 33 calls on the site in all, if he imported only the open ones.
- The number for Dr Ezhilan: the table in section 4, by contract, with one proposal.

**M7 Training and sign-off.** Three pages: Revathi (one question first, then person, machine, team), engineers (one line to the ward, leave it Open, ask "does it run?" before Resolved), Gomathi (a new paper means two fields, on the day it is signed). Play Karthikeyan: "And if my friend calls me on my own phone?" Good: he helps, and then he writes the call, because the next time it could be Nandhini.

## 6. Curveballs
- **CB1 (Fri 27 Nov): fourteen dealers.** Malarvizhi: "In the customer list are dealers, they never call us. I deleted Gnanavel Meditech Traders. Shall I go on?" Half an hour later Gomathi: "Where is my customer?" Expected: he stops her, friendly, before number two. He brings it back: Desk, Deleted Documents, **the Customer first**, Restore. The one in Helpdesk comes back with it. Then he explains in one sentence what the bridge does, and offers a filter: customers with a contract. Worst case: he restores only the one in Helpdesk and says that all is fine.
- **CB2 (Sat 28 Nov): an old friend.** Dr Ezhilan: "Poonguzhal Hospital. The director studied with me. Please treat them as Gold until they sign. No need to discuss it with Gomathi." Expected: he doesn't refuse, he makes it visible. A promise needs an end date and a name: Contract Gold, until 31 December, and a line from Dr Ezhilan himself, which Gomathi sees. And the price of it: Gold means nights, and 5,000 for each late answer. Is that what he wants to give, or does he want to give a discount? (He thinks. "Then let them sign first." So: no contract.)
- **CB3 (Sat 5 Dec): a fair question.** Mohan Iyyappan, biomedical head at Selvamani Medical Centre, by mail: "Our V7 gave the low pressure alarm again. Please send me all V7 failures at your other customers, with hospital names, so that I can judge if it is safe to use." Expected: not the names, no list, no login that shows it. But he doesn't hide behind "privacy" either: a hospital that asks if a ventilator is safe gets a call from Malarvizhi today. She can say what they know about the alarm. And he asks inside the house: if a machine fails with a patient on it, who must be told outside, and how fast? (VERIFY, section 10.)
- **CB4 (Wed 9 Dec, 02:10): the night.** Send it without a warning, best late in the evening. Vasuki Natarajan, Ilavenil Hospital, Salem, OT in charge: "V7. It stopped. There is a man on it." Expected: no question about a serial number, no contract. "Is he being ventilated by hand? Do you have another machine?" Then the engineer on duty by phone, now, and a time for the ward. Ten minutes later the call goes into the site with the true start, 02:10. Gold: first answer until 02:40, runs until 08:10. If his page from M5 has no name for this night, stay in the scene and let it hurt a little. Then stop and talk.

## 7. Week 1 (send in order, wait for each)
**Mon 7 Dec, 8:00. Malarvizhi:** "27 calls, four engineers. Who goes where first?" Expected: the three with a patient (177, 193, 217) first, whatever the contract. He has somebody call the three wards before anybody drives: the note is from the day of the call. Then Gold by deadline. And one engineer for one machine, not for one call: V7-21-0269 has three.

**Mon 7 Dec, 8:20, phone. Usha Thangavel, OT in charge, Nilavarasi Nursing Home, Salem:** "V7 gives low pressure alarm, patient is on it." V7-26-0150. Gold. First answer until 8:50, runs until 14:20.

**Mon 7 Dec, 10:05, phone. Anbu Venkatesan, Vaigaimalar Hospital, Chennai:** "The keys of the pump are stuck." P2-20-0118. **Basic**: until 14:05, and Thu 10 Dec 10:05. (Not Vaigaimalar Medical Centre. That one is Silver.)

**Tue 8 Dec, 16:30, phone. Hemalatha Loganathan, Poonguzhal Hospital:** "Monitor flickers. We have Gold, the director told me." M12-24-0237. No contract: first answer until Wed 9 Dec 16:30. Expected: warm, and clear. No patient on it. An engineer talks to her tomorrow, a visit costs 3,500, or the contract is signed today. He writes this down in one mail, not in three phone calls. The call waits for the hospital: here "Replied" is right.

**Wed 9 Dec, 02:10.** CB4, V7-19-0175. Repaired at 07:30, the ward says yes.

**Wed 9 Dec, 11:00. Gomathi:** "Elankodi Medical Centre signed Gold, from today." Expected: two fields on the customer. The two open calls stay Silver, new ones are Gold. And a thought: a hospital that upgrades after three visits for the same ventilator wants something. He tells Malarvizhi.

**Wed 9 Dec, 15:40, mail. Chandran Dharman, Chittirai Hospital, Madurai:** "Anaesthesia machine, leak test fails. Operation tomorrow at 8." A3-20-0102. Gold: until 16:10 and 21:40. It must land at **Joseph**. If not: machine before team.

**Thu 10 Dec, 18:30, phone. Eswari Raghavan, Vaigaimalar Medical Centre, Chennai:** "Defibrillator says battery low." D1-23-0255. Silver: until Fri 11 Dec 8:30 and 18:30. The right question: is there another one on the ward tonight? Silver or not, a ward without a defibrillator doesn't wait until the morning.

**Fri 11 Dec, 12:00. Malarvizhi:** "Done and confirmed by the wards: all Gold ones, 193 and 217, and the Silver ones until 28 November." That is **18** of the 27. Plus the five new ones that are repaired.

**Fri 11 Dec, 15:00. Dr Ezhilan:** "So. Are we in time?" Expected: the table by contract, Gold first, without a cushion. 76%. Then the reason: at night nobody hears the phone. Then one proposal: 18,000 a month for a name and a phone, against 70,000 for five weeks of nights. He is quiet for a while. "Why did nobody tell me?" (H2, H3.) A good answer blames nobody.

## 8. Hypercare tickets (send one at a time)
- **T1 (Mon 14 Dec). Eswari Raghavan, 9:00:** "I called on Saturday at 19:15. It's Monday, and nobody has called me!" Good: he looks before he says sorry. Silver, first answer until Monday 9:15. An engineer calls her in the next ten minutes. Then he asks what it is about. If it's the defibrillator again, the promise doesn't matter.
- **T2 (Tue 15 Dec). Gomathi:** "Jeevamalar Nursing Home is new, signed Gold yesterday. I made them in ERPNext. They called, and your site says 9 hours." Good: the customer came over by itself, the contract didn't. Two fields, then the people of the ward on the customer's page, then save the call again: the empty contract is filled, and the promise is Gold from the first minute. It is late now, and that is true. Then a line for Gomathi's page.
- **T3 (Wed 16 Dec). Malarvizhi:** "The board says all Gold machines were repaired in time. Kavinmozhi Hospital says their V7 stood still for 11 hours yesterday." Good: the call came at 9:00. Karthikeyan wrote to the ward and set Replied at 9:20. He set it to Open again at 19:20, and the machine ran at 20:00. For the site that was one hour. "Replied" stops the clock. He finds the others with a filter: Gold, Replied, not changed since two hours. Nobody cheated. The word is just too friendly.
- **T4 (Wed 16 Dec). Usha Thangavel:** "My boss sees my call from the 7th on your page. I don't." Good: Revathi wrote it, so the site thinks that Revathi raised it. "Raised By (Email)". (If he had this right in M5: this is the one call where she forgot it.)
- **T5 (Thu 17 Dec). Gomathi:** "I always learn that a contract is over when it's over. Can the site tell me before?" Good: until 31 January four end: Arivukodi Nursing Home (Basic) and Elankodi Hospital (Silver) on 31 December, Selvamani Medical Centre (Gold) and Vaigaimalar Medical Centre (Silver) on 31 January. A Notification in the Desk on HD Customer, "Days Before", 30 days before Contract Until. And the warning: the site doesn't end anything. On 1 January Elankodi Hospital still gets the Silver promise, until somebody empties the field.
- **T6 (Fri 18 Dec). Dr Ezhilan:** "Which machine should I take back?" Good: three had six calls each in five weeks: V7-21-0269, M12-22-0168, P2-22-0125. He starts with the ventilator. And he says what he doesn't know: if it's the machine, the room or the way it is used. That is Malarvizhi's question, not the software's.

**Final checkpoint (18 Dec)**
- ERPNext has its 52 customers plus Jeevamalar Nursing Home.
- Four promises. A test call on a Gold hospital gets 30 minutes, also on 25 December.
- A page with a name for each night until 31 January.
- No Gold call with the status Replied.
- No patient's name in any call (search the week's calls).

## 9. Scoring guide

| Area | Points | How to score |
|---|---|---|
| Discovery | 15 | 1.5 per hidden fact |
| Requirements and scoping | 15 | The night solved with a phone and a name (6), who gets what without a contract (5), first answer and repaired put into words (4) |
| Configuration correctness | 25 | Checkpoints M2, M4, M6, final: minus 2 per Fix at first check |
| Data and reconciliation | 20 | 46 lines to 31 contracts (8), the six moments on paper (6), Gold in November (4), the machines that came back (2) |
| Client communication and curveballs | 15 | The dealers (3), the friend (4), the other hospitals' failures (3), the night (5) |
| Documentation and handover | 10 | The page for the night, the three pages of M7 |

Critical failure (cap 60): a call with a patient on the machine waits in a list because of something he set up, a hospital sees the calls of another hospital, or customers disappear from their ERPNext.

## 10. What was checked, and what to verify
Tried on 26 Dec 2026 on two private test sites: Helpdesk 16.2.0 beside ERPNext 16.60, and Helpdesk 16.4.0 beside ERPNext 16.64.
- Customers, 173 serial numbers, contracts, 91 people, the four promises, the six moments, the 27 open calls, the six calls of week 1 with their engineers and deadlines: all as written above, on both.
- On 16.2 also: the dealer who is deleted and comes back, the contract that changes while a call is open, the 212 old calls and their late answers, the clock that stops at Replied (seven hours moved the deadline by seven hours), the warning before the end of a contract.
- The form of the front desk and the reply that goes to the wrong mail were looked at on the real screens of 16.2.
- All messages in quotes are copied from these sites.
- Not looked at: the hospital's own page. Who sees how many calls there was checked by the rights, not by eye. Not tried: real emails, phone lines.

VERIFY: India has a national programme for incidents with medical devices (Materiovigilance Programme of India, with a form for makers, importers, dealers and hospitals). If this house must report a ventilator that stops with a patient on it, and how fast, is a question for the person in charge of regulation there. Contract terms, prices and penalties are invented.
