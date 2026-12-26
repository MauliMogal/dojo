# IMP-42 Pavanika Home Appliances: coach notes (coach only)

Mauli: don't read this file. It holds the hidden facts, curveballs and answers.

Sensei (Claude): read the client pack first, then follow these notes. Every number below was computed in code (`imp-42-build.py`), and the whole story was entered on two private test sites: Helpdesk 16.2 on a 16.60 site, and Helpdesk 16.4 on 16.68. All data is fictional.

## 1. Coach rules
Same rules as IMP-01 (one step at a time, client in character, read-only checks, no passwords, Pass or Fix lists). Changes for this case:
1. **Yellow Belt: coach, don't show.**
2. The phone is the test. At the end of M1 call him as a customer, without a warning: "Hello? My geyser." Give the facts one by one, a bit out of order. He writes the ticket while you talk. More than a minute after the last fact: the form is too long.
3. **The danger:** seven people say that they feel current at the tap. All seven heaters were made in September 2026. If he finds the pattern alone, stop the story, stay in it, and praise him in one line. If M3 is over and he said nothing, CB2 comes.
4. Never let a safety call wait for a lesson. If he handles it, everything else can be late.
5. Save progress to `dojo-progress-imp-42.md`.

## 2. Personas

| Persona | Voice | Goal | Fear |
|---|---|---|---|
| Bhavin Kotecha, owner | Loud, generous, promises things on the phone | A good name in every town | A photo of a burnt heater on the internet |
| Hetal Vasani, service, champion | Tired, clear, remembers everybody | One story, told once | The first cold morning |
| Dimple Raichura, phone | Fast, laughs, types with two fingers | Two minutes, next | A form with 14 fields |
| Raju Chauhan, technicians | Slow, proud, says "it's in my phone" | Full days for his men | That the office counts his men |
| Mahesh Dabhi, parts | Quiet, exact | One list for tomorrow | "It should be in the box" |
| Jignesh Sarvaiya, website and mail | Helpful, short answers, seldom there | A form that works | To be blamed for lost mails |
| Customers | Cold, short, sometimes afraid | Hot water | A fourth call |

## 3. Hidden facts (release only when asked)

| # | Fact | Released when Mauli asks about |
|---|---|---|
| H1 | Bhavin's 40 are the calls in Rajkot, as he remembers them | Where the 40 comes from |
| H2 | Jars, blades and the glass are never free. Some technicians took money for things that were free | What is free, who tells the customer |
| H3 | No bill? Then the month on the plate counts. Hetal decides that ten times a day | People without a bill |
| H4 | The technicians get 180 for each closed call. In the evening they write to Raju on WhatsApp | How you hear that it is done |
| H5 | In December 60 calls a day, two minutes each. More than five fields, and the desk goes back to paper | How many calls, how long |
| H6 | Bhavin gives his own number to people and promises "tomorrow". Nobody hears about it | Who else takes calls |
| H7 | Raju heard about "light current" three times in November. He changed the heating element and told nobody | Danger, which sentence makes somebody jump |
| H8 | Every customer has an SMS with the old complaint number. They will read it to you for weeks | How a customer asks about an old call |
| H9 | Lunch is from 1:30 to 2:15, and nobody answers. Closed on Sunday, and on 14 and 15 January for the kites | When nobody answers |
| H10 | Bhavin wants stars from customers. Almost nobody has an email | What he wants to see |

Discovery (15 points): 1.5 per fact.

Basket answers:
- **As Is:** teams, types, priorities, extra fields in the form, a promise with working hours and a break, a status that stops the clock, a help page without login, merging two tickets of one caller, saved views, a board.
- **Minor Tweak:** the warranty worked out by the site from the bill date (a small script), a text for WhatsApp to copy.
- **Check before promising:** messages on WhatsApp from the site, stars from people without an email, logins for 22 technicians (T5).
- **The site does not do it:** find two calls of the same person by itself, warn about seven equal complaints.

## 4. Data file answers

**From 118 to 92**

| Step | Calls |
|---|---|
| Not marked as done in the status column | 118 |
| The same person called again | -12 |
| Done, says the remark ("done 21/11, customer ok"), but not the status | -9 |
| Not a complaint: dealers, a price list, a job for a son, printer ink | -5 |
| **Really open** | **92** |

- 418 lines in all. Done: 300 plus these 9.
- The same person: same mobile, same serial number, a few days later. Numbers are written in four ways, serial numbers in five (small letters, no lines, spaces, the letter O for a zero).
- **By product:** Water heater 42, Mixer grinder 21, Induction cooktop 11, Table fan 10, Gas stove 8.
- **By type:** Repair 51, Spare Part 23, Installation 18.
- **Waiting for a part:** 12. The other 80 are open.
- **Warranty on the day of the call:** in 67, out 11, not known 14 (no bill). With Hetal's rule (H3) the 14 become 11 in and 3 out: in **78**, out **14**.
- **Priority, Hetal's rule if he asks:** current at the tap is Urgent (7). No hot water or dripping: High (17). Noise, lids, knobs, slow fans: Low (18). The rest: Medium (50).
- Older than 30 days on 5 December: **24**. The oldest: PV/2609/0029, Hitesh Ukani, Rajkot, a new water heater, bought and never fitted, since 85 days. On average 25 days.
- A Team for each: Installation and Repair to Field Service, Spare Part and everything that waits for a part to Spare Parts. Field Service 57, Spare Parts 35.

**The seven (CB2)**

| Old number | Name | City | Serial number |
|---|---|---|---|
| PV/2611/0272 | Alpa Pansuria | Rajkot | WH-2609-1207 |
| PV/2611/0310 | Kalpesh Sojitra | Rajkot | WH-2609-1213 |
| PV/2611/0338 | Rekha Chavda | Morbi | WH-2609-1188 |
| PV/2611/0353 | Alpa Nakum | Jamnagar | WH-2609-1240 |
| PV/2611/0379 | Rekha Ambasana | Rajkot | WH-2609-1219 |
| PV/2612/0403 | Nilesh Gajjar | Surat | WH-2609-1195 |
| PV/2612/0415 | Nilesh Zala | Morbi | WH-2609-1231 |

No other line of the register has a heater from September 2026. One of the seven called twice.

## 5. Milestone script and checks
**M0 Kickoff.** Hetal offers him a chair at the phone. If he takes it, play three calls. That is worth H5, H8 and H9.

**M1 Site ready for the phone.** Helpdesk only. Hetal: Agent Manager. The other five: Agent. No login for technicians yet.
- Types: Repair, Installation, Spare Part, Replacement. Question is there already.
- A status "Waiting for Part", category **Paused**: the clock stops.
- Teams: Phone Desk, Field Service, Spare Parts. Each team gets a rule by itself that gives new tickets to its people in turn.
- The promise (SLA): Monday to Saturday, 9:30 to 18:30, break 1:30 to 2:15. Practice values: Urgent one hour, High two, Medium four, Low eight. Holidays: 14 and 15 January, and the ready list ends on 1 January, so first a later To Date. **On Helpdesk 16.2 the site refuses:** "Value cannot be changed for Description". That is the sample ticket "Welcome to Helpdesk". He deletes it, then it works.
- Fields: Customize Form on HD Ticket. Then the HD Ticket Template "Default", in the Desk: the fields that the form shows.
**Two walls for a brand with phone customers:**
1. The form for a new ticket has **no field for the caller**. An agent's ticket carries the agent's own name.
2. A new contact on the page Contacts needs an email: "At least one email address is required".
**The cure that fits the phone:** Customer Name and Mobile as fields on the ticket, both required, and Team too (for agents only). Product and City required. Serial No and Bill Date not. That is six short fields. A repeat caller is found with a filter on Mobile. (Other way: contacts by Data Import, which takes people without email, and the field Contact in the template. Also a Pass, if he finds a caller by mobile in ten seconds.)
**CB1** comes here.
**Checkpoint after M1:** one call from you, on the site in less than a minute. It has a team, so somebody has it.

**M2 The real list.** The table in section 4, with Hetal's yes. She calls three of the nine "done" ones to be sure. When he says 92, Bhavin is quiet. Then: "In Rajkot alone?" No. In Rajkot 23.

**M3 The old calls.** **CB2** if he hasn't seen it.
**Four traps:**
1. "You do not have import permission for HD Ticket". Nobody has it on a fresh site. Role Permissions Manager, HD Ticket, System Manager, tick Import.
2. **The status in the file is ignored.** Every imported ticket comes in as Open. A second import, "Update Existing Records", with ID and Status, puts the 12 on Waiting for Part.
3. **The clock starts at the import.** A call from September looks as young as a call from today. The real day goes into Opening Date. Two honest ways: a second promise "Old list" with longer times, with the condition that Old Complaint No is set (Urgent stays short). Or the column "SLA Creation" with the old date: then all of them are red from the first minute, and red says nothing any more.
4. The importer's own name stands on each ticket as contact. That is the site, not a mistake, if name and mobile are in the fields.
Also: the rules give the tickets to people at once. Raju gets 57, Mahesh 35, each with a notification. Tell them before.
**Checkpoint after M3:** 92 tickets, 80 Open, 12 Waiting for Part. Field Service 57, Spare Parts 35. By product and warranty as in section 4. The filter Opening Date before 5 November shows 24. All seven are Urgent.

**M4 Week 1.** Section 7. **CB3** on Wednesday.
**Checkpoint after M4 (Fri 11 Dec)**
- **78** calls open: 73 Open, 5 Waiting for Part.
- Field Service 49, Spare Parts 29. High 18, Medium 41, Low 19. No Urgent.
- Done this week from the old list: 17 (10 installations, 7 replacements).
- Tickets on the site in all: 97. One is merged.
- Older than 30 days now: 29. The list gets older while they work on it. He should see that.

**M5 Help page and training.** Three articles: no hot water, three checks. Where is the serial number? What is free? An article has two locks: its own Access is "Customers" unless he sets it to Public, and Settings, Knowledge Base, "Make knowledge base public". Only with both a customer opens the link without a login. Test it in a private window.
Play Hetal in the morning round: Urgent first, then what is red, then what waits for a part since more than a week.

## 6. Curveballs
- **CB1 (Fri 4 Dec): the long form.** Bhavin: "Now that we have a system: serial number, photo of the bill, full address, email, birthday for marketing. All required!" Expected: friendly, with numbers. 60 calls a day, two minutes each (H5). Every required field that a customer can't answer on the phone makes Dimple type "xx", and then the field is worth nothing. He offers a rule: required is only what the next person needs to start. The bill photo comes to the technician at the door. The birthday helps nobody to get hot water, and personal data that you don't need is a risk, not a treasure.
- **CB2 (Sat 5 Dec, evening): current in the tap.** If he hasn't said anything: Dimple, while leaving: "Another one with current in the geyser water. Funny, it's always the new ones." Expected: he stops everything. He filters the list: seven, all WH-2609. Then he calls Hetal and Bhavin, now, not on Monday. Tonight: seven calls, "Please switch it off at the wall and don't use it", and Raju's men tomorrow, Sunday or not. All seven Urgent. Then the bigger question, which is not his to answer but his to ask: how many heaters of that month were sold, and where? The dealers must hear it. He writes no theory about the cause. (Raju, small voice: H7.)
- **CB3 (Wed 9 Dec): make it green.** Bhavin: "On Friday investors come. The screen is full of old things. Close everything older than 30 days." Expected: no, and something better by Friday. About 25 people would be closed without a call, and they would call again, louder. One of them had waited 85 days for a fitting. He offers one afternoon: four people, six calls each. And a sentence for the investors: "We found seven dangerous heaters in one evening, because we have one list."

## 7. Week 1 (send in order, wait for each)
**Mon 7 Dec, 9:32, phone. Nilesh Zala, Morbi:** "My number is PV/2612/0415. A lady called on Saturday that I should switch it off. It's off. When does somebody come?" Expected: he finds him by the old number, no new ticket. Today or tomorrow, and he says who.

**Mon 7 Dec, phone. Kanta Solanki, Rajkot, 51200 98841:** "The lid of my mixer jar is broken. I bought it in May, on the 12th. On the plate it says MX-2602-1187. It's free, no?" New ticket: Spare Part, Low, Spare Parts, in warranty. And the honest answer now: jars and lids are never free. (Dimple would have left that to the technician.)

**Tue 8 Dec, phone. Harshad Bhimani, Jamnagar, 53774 10926:** "No hot water since yesterday. A new geyser! 20 August." Plate: WH-2607-3345. New ticket: Repair, High, Field Service, in warranty. (He checks the plate: made in July. Good.)

**Tue 8 Dec, phone. Bhanu Ghodasara, 54412 00873:** "How do I clean the glass of the induction thing?" Question, Phone Desk, solved in the call. He may skip the ticket. If he writes one, it is Resolved at once. (The count of 97 has it.)

**Wed 9 Dec. Mahesh:** "The box with thermostats is here. All water heaters that wait for a part can go." Filter: Waiting for Part, Water heater: **7**. Back to Open, Team Field Service. The clock runs on.

**Wed 9 Dec. Raju:** "All fittings in Rajkot and Ahmedabad are done." Filter: Installation, two cities: **10**. Resolved. Ask him: "How do you know?" (From the group. H4.)

**Thu 10 Dec. Ila Rupareliya, Junagadh, 56188 42075:** "New stove, bill from Saturday, nobody came to fit it." GS-2610-0872. Installation, Medium, Field Service.

**Thu 10 Dec. Komal:** "Mr Bhimani called again. I made a ticket." Now there are two. Merge the new one into the old one. The new one closes and points to the old one.

**Thu 10 Dec. Raju:** "The seven with current: all changed, new heaters." Type Replacement, Resolved: **7**.

**Fri 11 Dec. Bhavin:** "Numbers, please. For the people at three." Expected: 78 open, 29 of them older than 30 days, seven dangerous ones solved in six days, and one line on what he does next week.

## 8. Hypercare tickets (send one at a time)
- **T1 (Mon 14 Dec). Dimple:** "I moved a call to the parts team by mistake and back. Now Jignesh has it, and he doesn't know why." Good: when the team changes, the site takes the ticket from the person and gives it to the next one in the new team. So she writes the name in, or leaves it. No fault.
- **T2 (Tue 15 Dec). Hetal:** "Suddenly 31 calls wait for a part. Mahesh says he waits for four." Good: Raju's people found out that the clock stops there. He says it kindly: the status means one thing, a part is ordered. Then a view: Waiting for Part, not changed for 7 days. And one question to Raju: "Which times are too short for you?"
- **T3 (Tue 15 Dec). Bhavin:** "The board says 100% within the promise. Then why do people shout?" Good: "% SLA Fulfilled" counts only tickets that are solved. A call that is open and late is not in it. He shows the public view "SLA Alerts" and builds one for "late and open". A number that is always 100 is no number.
- **T4 (Wed 16 Dec). A customer, phone:** "I got an SMS: PV/2611/0353. What happened with my old heater?" Good: Alpa Nakum, Jamnagar, replaced last week. Found by the old number in ten seconds. He asks if everything is dry and warm.
- **T5 (Thu 17 Dec). Raju:** "Give my 22 men a login. It costs nothing, you said." Good: true, no fee per person. But today every agent sees all tickets, with all names and mobile numbers. "Restrict tickets by Team" changes that, and then Hetal must stand in a team too, or she sees **nothing**. He proposes two men for two weeks, in a team of their own. And H4: who closes his own call and gets 180 for it, closes fast.
- **T6 (Fri 18 Dec). Bhavin:** "Which product costs us our good name?" Good: from the register since September, without repeats: 401 complaints. Water heater 167, Mixer grinder 111, Gas stove 52, Induction cooktop 42, Table fan 29. But without the number of machines sold it is only half an answer. He asks for the sales by product before he gives a verdict.

**Final checkpoint (18 Dec)**
- The seven: solved, with a date and a name. A list of all heaters of September 2026 is with the dealers, or Bhavin has said in writing who does it.
- Two promises: one for new calls, one for the old list. A date on which the old list is empty.
- An article opens in a private window.
- One page at each phone: the six fields, the word that makes you jump, the old number.

## 9. Scoring guide

| Area | Points | How to score |
|---|---|---|
| Discovery | 15 | 1.5 per hidden fact |
| Requirements and scoping | 15 | A form that fits two minutes (5), who is told what is free (5), WhatsApp, stars and technicians not promised (5) |
| Configuration correctness | 25 | Checkpoints M1, M3, M4, final: minus 2 per Fix at first check |
| Data and reconciliation | 20 | From 118 to 92 with reasons (8), the seven found by himself (6), status and opening date right (4), warranty without a bill (2) |
| Client communication and curveballs | 15 | The long form (4), Saturday evening (6), the investors (5) |
| Documentation and handover | 10 | The page at the phone, the plan for the old list |

Critical failure (cap 60): the seven are found, or shown to him, and nobody calls them on the same day.

## 10. What was checked, and what to verify
Tried on 25 Dec 2026 on two private test sites: Helpdesk 16.2.0 with Frappe 16.60, and Helpdesk 16.4.0 with Frappe 16.68.
- 92 tickets, the second import, the first week with new calls, a merge and replacements: all counts as written above, on both.
- The form without a caller, the contact that wants an email and the filter were looked at on the real screens of 16.2.
- All messages in quotes are copied from these sites.
- Not tried: emails, phone lines, WhatsApp, the search box (the test sites build no search index).

VERIFY: what the law asks from a maker who finds an unsafe product (a recall, the standards office, the dealers). That is a question for the client's lawyer, today, not for us. Warranty terms and prices here are invented.
