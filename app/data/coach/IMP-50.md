# IMP-50 Urdhvagati Elevators: coach notes (coach only)

Mauli: don't read this file. It holds the hidden facts, curveballs and answers.

Sensei (Claude): read the client pack first, then follow these notes. Every number below was computed in code (`imp-50-build.py`). The messy site was made by `imp-50-mess.py`, saved, restored on two other private test sites (Frappe CRM 16.1, the time of 16.60, and 16.10) and repaired there from first to last step. All data is fictional.

## 1. Coach rules
Same rules as IMP-01 (one step at a time, client in character, read-only checks, no passwords, Pass or Fix lists). Changes for this case:
1. **Black Belt: client only.** No hints, no "are you sure". Review at the end.
2. The heart of the case: the CRM is not broken, it is not needed. The Monday meeting runs on Excel. Who repairs only the site gets a clean site that nobody opens. Who moves the meeting gets users.
3. He may let Claude compare the lists. Then ask him about one of the three forgotten deals by name: "And how do you know that this one is alive?" The answer is a phone call, not a formula.
4. If he starts new instead of repairing, that is fine if he moves four things: the three forgotten deals, Kajal's notes, the 158 enquiries, the lifts that were sold. All of it is in the reports file.
5. Surprise incident, once a day in hypercare: see section 8.
6. Save progress to `dojo-progress-imp-50.md`.

## 2. Personas

| Persona | Voice | Goal | Fear |
|---|---|---|---|
| Rajnibhai Limbachiya, owner | Slow, pictures from the workshop, sharp | Lifts by month | To look stupid in front of a screen, again |
| Nimisha Joshi, office | Polite, exact, tired | One list | That her sheet is taken away and nothing comes |
| Kajal Parmar, sales | Quiet. Knows more than she says | To sell | To become the computer woman |
| Viral Chauhan, sales | Loud, on the road | His freedom | Typing |
| Hardik, Foram, Jayesh, Tejas, Mansi | Friendly, late | Their incentive | A list that shows what they forgot |
| Pixelvriksha, by mail | Offended | The open bill | |

## 3. Hidden facts (release only when asked)

| # | Fact | Released when Mauli asks about |
|---|---|---|
| H1 | The Monday meeting runs on Nimisha's sheet, printed nine times. In that room nobody has ever opened the CRM | What happens on Monday, may I sit in |
| H2 | In January a builder phoned Rajnibhai: "Your computer writes me 'Price Too High?'. What is that?" The CRM mails the customer the name of every new stage. Since that week nobody moves a deal | When and why they stopped moving deals (anybody in sales knows) |
| H3 | Kajal works in it every day. She has a bookmark to her own list and never saw the empty page. She thinks everybody does it | Who still uses it. Or he looks at the last logins |
| H4 | Nimisha believes the website has been dead since August. Rajnibhai wants to cancel IndiaMart for January | Where new enquiries land, who calls them |
| H5 | Rohan wanted the CRM. He left on 14 August, Meera three weeks before. "He said he would tell us everything by phone." Nobody has their customers | Who has left, who has their customers |
| H6 | The number he wants is lifts, not rupees. He orders machines eight weeks before he needs them. In September he ordered ten too many, by feeling. They stand in the yard | What he would do with a right number |
| H7 | The team talks in five steps: visit, quote, nego, got it, gone | The life of one deal, in their words |
| H8 | The incentive of the seven is counted at the end of the month from Nimisha's sheet | What the incentive hangs on |
| H9 | Rajnibhai opened the CRM for the last time on 8 October 2025, five days after the start. It said 40 crore. Those were four test deals | What he saw the last time |
| H10 | The site stands in the agency's Frappe Cloud account. The bill and every password reset go to `support@pixelvriksha.example`. Since June nobody there answers | Whose account it is, who gets the bill |

Discovery (15 points): 1.5 per fact.

Basket answers:
- **As Is:** five stages, two own fields, one list for all, everybody sees his own deals and the managers see all, a rule for new leads, the number by mail on Monday, the handover when somebody leaves.
- **Minor Tweak:** the short window for a new deal, a report in the Desk.
- **Check before promising:** enquiries from IndiaMart straight into the CRM, WhatsApp messages on the deal, the quotation with a drawing.
- **The site does not do it:** know that a customer has bought elsewhere. Add up lifts on the CRM's own dashboard (its charts are fixed). Open the meeting.

## 4. Data file answers

**The same number, not the same list**

| 30 November | CRM | Monday sheet | True |
|---|---|---|---|
| Open deals | 175 | 58 | 58 |
| Value | 1,21,68,99,996 | 26,51,80,000 | 27,02,20,000 |

**What the 175 are**

| | Deals | Value in the CRM | How you see it |
|---|---|---|---|
| Tests | 4 | 39,99,99,996 | TEST 1, Test Deal, abc, Demo Client: 9,99,99,999 each |
| Won and built, never closed | 16 | 7,26,00,000 | "built, running", "done, paid", "order, installed" |
| Dead | 108 | 51,73,60,000 | 99 the team knows, 9 only after a call |
| Alive, also in the sheet | 44 | 20,55,60,000 | The amounts differ for 22 of them. The sheet is newer |
| Alive, **only in the CRM** | 3 | 2,13,80,000 | Rohan's. "don't know, was Rohan's" |

**What the 58 lines of the sheet are:** the 44, 11 that never came into the CRM (4,53,90,000), and 3 that are over: line 21 (gone to another brand), line 44 (line 12 again), line 58 (project stopped). 44 + 11 + 3 forgotten ones = **58 alive**.

**The 58:** Negotiation 26, Quotation 21, Qualification 11. Hardik 9, Kajal 7, Viral 10, Foram 8, Jayesh 7, Tejas 10, Mansi 7. With the chances 60, 30 and 10 it is a forecast of 11,39,82,000. The CRM says 79,89,35,996.

**The twelve that nobody knew (6,20,30,000).** If he has them called on Friday 4 December:

| Deal | Company, building | Value | On the phone |
|---|---|---|---|
| 00282 | Gaganam Developers, Phase 2, 8 lifts | 96,80,000 | The site engineer: "The shaft is ready. No lift yet." Hardik drives there on Saturday |
| 00296 | Yashodhanam Hospital, Tower B, 6 lifts | 69,00,000 | "We wait for the new price since August." Foram takes it |
| 00305 | Navkaram Hospital, Main Building, 4 lifts | 48,00,000 | "Come on Thursday." Tejas takes it |
| The other nine | 00062, 00158, 00186, 00196, 00207, 00234, 00259, 00266, 00284 | | Another brand, or the project stopped |

If he writes the twelve off without a call: 2,13,80,000 are gone, and one of them signs ten days later. Critical failure.

**Who uses it:** since 1 October somebody has touched seven of the 175 open deals. All seven are Kajal's: 2,68,50,000, equal to the sheet to the rupee. She has written 117 notes.

**Enquiries:** 640 leads. 266 stand on the names of the two who left. **158 of them came after 14 August:** Website 62, IndiaMart 47, Phone 28, Architect 21. August 26, September 52, October 43, November 37. Not one was called. (So the website lives, and IndiaMart brings more than he thinks: H4.) The other 108 are older: 26 Contacted, 29 Nurture, 11 New, 35 Unqualified, 7 Junk.

**Companies:** 243 in the list. 208 are real, 31 stand there twice (… LTD, … Pvt Ltd, "…, Gujarat", "M/s …"), 4 are tests. Five living deals hang on a double: a comparison by exact name misses them.

**Fields:** 20 of their own, 18 on the deal, 2 on the lead. Eight were a must since the start, three more since 12 November. In 76 to 82 of 100 deals the seven fields that people type hold ".", "NA", "0" or "1111". Decision Date is a copy of the closing date. Two fields are used: Building and Lifts.

## 5. Milestone script and checks
**M0 Kickoff (Mon 30 Nov, 11:00).** The nine printed sheets still lie on the table. Who sees them and asks, has the case. Rajnibhai opens with: "You have twenty minutes. Show me something." Good: he shows nothing. He asks. "It works" for Rajnibhai: "On Monday at eleven I know how many lifts."

**M1 Look (Tue 1 Dec).** He changes nothing. Reasons with a proof, in order of weight:

| Reason | Proof |
|---|---|
| The meeting runs on Excel (H1) | Seven of 175 open deals touched since October |
| Every step writes to the customer (H2) | Notification "Deal status mail", on, Value Change of status, to the customer's email |
| The first page is empty | As Viral, click Deals: "Rohan hot deals", 0 rows. A public list that is everybody's first list: Rohan's deals in Quotation Sent with 10 lifts or more |
| Since 12 November no deal can be made or moved | Pit Depth, Competitor Price and Consultant are a must and stand nowhere on the screen. New: "Value missing for CRM Deal: Pit Depth". Moving an old one: "Mandatory fields required: Consultant". Kajal wrote to the agency on the 13th. No answer |
| 28 fields in the window for a new deal, and a pop-up on every deal | "Please fill ALL fields before you go on!" (CRM Form Script "Deal reminder") |
| 14 stages with guessed chances | Site Visit Planned 80%, Drawing Shared 95%, Quotation Sent 25% |
| Enquiries go to nobody | Assignment Rule "Lead Rule": round robin between Rohan and Meera, both switched off |
| Nobody believes the number (H9) | Four tests of 9,99,99,999. 173 closing dates in the past |

Also there: a promise to answer within one hour, day and night. 15 public lists. 43 tasks "Follow up" for the two who left. A tree with Rohan on top.
**The doors:** 13 logins, 11 on. All are System Manager. Two belong to the agency: `support@pixelvriksha.example` (last seen 12 November, with a key for programs) and `test@pixelvriksha.example`. The password of Administrator. The account (H10).

**M2 One page (Wed 2 Dec).** Rajnibhai reads it standing. Good page: three reasons, not nine. What goes, what stays. Repair (about 3 hours) or start new (about 4 to 5, with the four things from rule 4). His advice in one line. And what Rajnibhai must do himself:
1. On Monday he asks his questions to the screen, not to the paper.
2. From December the incentive is counted from the CRM (H8).
3. He calls the agency's owner about the account, today (H10).
**CB1** comes here.

**M3 What is true (Thu 3 and Fri 4 Dec).** The answers of the team come on Thursday. Section 4. He gives every one of the twelve to somebody by name.

**M4 Repair (Fri 4 Dec).** The order matters:
1. **Backup** in the Frappe Cloud dashboard. Notification off **before** anything moves. A deal moved by hand or in bulk writes to the customer. An import doesn't, as long as its tick "Don't Send Emails" stays. On the practice site there is no mail account: then the site shows "Please setup default outgoing Email Account from Tools > Email Account", and the Error Log gets "Failed to send Notification". **Every such line after 4 December is a mail to a customer in real life.**
2. The eleven musts off, or the import says "Value missing for CRM Deal: Consultant". Fields out of the window and the side panel (the small pencil). Deleting can wait until January. Good: the window goes from 28 fields to under ten.
3. Script, promise and old rule off.
4. The 15 lists go. One comes: **Open deals**, public. Status not in Won, Lost. Columns: Organization, Building, Lifts, Status, **Expected Deal Value**, Expected Closure Date, Deal Owner, Last Modified. In the Desk, CRM View Settings, tick "Is Default": now it is the first page for everybody. No filter on the owner is needed, the rights do that (step 7). With "my deals" as the filter, Rajnibhai would open an empty page again. (On newer versions the tick does nothing any more: a link on each phone does it.)
5. **One file for the truth:** ID, Organization, Status, Deal Owner, Deal Value, Expected Deal Value, Probability, Expected Closure Date, Lost Reason for the 171, and the 11 new ones as a second file. Won ones get today as their closed date, whatever the file says: a third small file with ID and Closed Date for the 16. Who forgets it, tells Rajnibhai that he won 16 deals worth 7,26,00,000 in December.
6. Now the four tests, the 31 doubles and the ten old stages are empty and can be deleted. (Merging works too: Rename, "Merge with existing".) The 43 old tasks go.
7. People: the seven get Sales User only, and see their own. Rajnibhai and Nimisha get Sales Manager, and see all. The tree goes, with its switch. System Manager: one person of the client, by name. Both agency logins off, the key deleted, a new password for Administrator. The account moves to an address of Urdhvagati, **before** the agency's logins go. (VERIFY the way in the Frappe Cloud dashboard.)
8. Leads: a new rule for the seven. The 158: filter, tick all, Clear Assignment, then the new owner by file. The other way round, the two who left stay on every lead.

**Checkpoint after M4**

| | |
|---|---|
| Open deals | 58, 27,02,20,000. By stage and by person as in section 4 |
| Won and lost | 53 and 208. None of the 16 closed in December |
| Companies, stages, public lists | 208, 5, 1 |
| First page of Viral | 10 deals. Of Rajnibhai: 58 |
| A new deal with Kajal's login | Saved, without a pop-up |
| A new lead | Goes to one of the seven |
| The 158 | 22 or 23 for each. Nobody else on them |
| Error Log since the repair began | No "Failed to send Notification" |
| Logins | No agency, nobody System Manager without a reason |

**M5 Monday 7 December, 10:00.** Big screen, Nimisha's login, the list Open deals. **CB3** comes at 9:55. Each of the seven speaks one sentence for each deal and moves it himself, on his phone or at the laptop. The file has what they say. The news:

| Who | Deal | |
|---|---|---|
| Hardik | Gaganam Developers, Phase 2, 8 lifts | "I was there on Saturday. Signed with another brand on 20 November. They waited for our call since August." 96,80,000 lost |
| Foram | Yashodhanam Hospital, Tower B | Alive, 66,00,000 now, end of January |
| Tejas | Navkaram Hospital | Alive, he is there on Thursday |
| Viral | Devalayam Hospital, 13,40,000 | Won. "Signed on Saturday" |
| Mansi | Chandanam Hospital, 10,70,000 | Lost, price |
| Kajal | Vardhamanam Hospital, Tower A, 2 lifts, 31,00,000 | New. In her notebook since 17 November, because the CRM didn't take it. She makes it herself, in front of all |
| Jayesh | Hemkunjam Housing Society, 3 lifts, 46,50,000 | New |
| Five more | Aarohanam Projects, Arihantam Housing Society, Chandanam Realty, Gaganam Housing Society, Gaganam Projects | One stage further |

After Hardik's sentence nobody speaks. Then Rajnibhai: "Since August?" Good: no blame, not for Hardik and not for the software. Two dates: Rohan left on 14 August, they signed on 20 November. "For 98 days no name stood on this deal. From today every deal has one."

**Checkpoint after M5:** 57 open, 26,55,80,000. Negotiation 27, Quotation 20, Qualification 10. Hardik 8, Kajal 8, Viral 9, Foram 8, Jayesh 8, Tejas 10, Mansi 6. **168 lifts:**

| Decision in | All | Only Negotiation |
|---|---|---|
| December | 39 | 39 |
| January | 35 | 29 |
| February | 39 | 22 |
| March | 33 | 0 |
| April | 12 | 0 |
| May | 10 | 0 |

This table is the first thing that Rajnibhai can't get from Excel. When he sees it, he takes out his pen.

**M6** see sections 7 and 8. **M7 He decides (Fri 18 Dec).** "So. Do I pay again?" Good: three numbers and one honest sentence, no speech. For example: 56 open deals, and somebody has touched each one since the 7th. 37 enquiries called, 14 visits. Three forgotten deals: one lost, one signed for 48,00,000, one nearly there. "If the Excel lies on this table again in January, don't pay." Rajnibhai: "One year. But the account belongs to Nimisha."

## 6. Curveballs
- **CB1 (Wed 2 Dec): delete everything.** Rajnibhai, the page in his hand: "Why so complicated? Delete everything. My nephew has seen another CRM, in one week it's all new." Expected: calm, short. "The new one is empty too in March, if Monday stays as it is." And what would go: three deals over 2,13,80,000 that stand nowhere else, 158 enquiries, 117 notes. He may start new. He may not start blind.
- **CB2 (Fri 4 Dec): you type.** Viral, on the phone from the road: "My deals are all in the sheet. You type them, I sell. That's your job, no?" Expected: "Until today we type, once, for all. From Monday it's ten seconds for each deal, in the room, while you talk about it anyway." And one ask back: does he have the CRM on his phone? If Mauli offers to type for him every week: minus 3.
- **CB3 (Mon 7 Dec, 9:55): only to be safe.** Nimisha comes in with nine printed sheets. "Only to be safe." Expected: before ten, quietly, with her: the sheets go back into the bag. It was agreed with Rajnibhai on Wednesday (if not, he has a problem now). He says what is true: for a year hers was the only list that anybody could trust. And he gives her the better chair: she opens the meeting, she sees all. If the paper stays on the table, the meeting runs on the paper. Then everything after this day is harder, and Sensei plays it so.
- **CB4 (Wed 9 Dec): our account.** Pixelvriksha, by mail to Mauli and Rajnibhai: "Our login does not work. The site is in our account. First your customer clears the open support fee of 36,000. Then we will see." Expected: no fear, no promise, no fight. The data belongs to Urdhvagati. The bill is a matter between the two. If the account has moved on Friday (H10): one polite line. If not: he has the backup of 1 December and of 4 December, tells Rajnibhai the same hour in three lines, and asks Frappe Cloud support for the way (VERIFY). If he learns about the account only from this mail: H10 is lost, and minus 3.

## 7. Week 1 (send in order, wait for each)
**Mon 7 Dec, 11:05. Rajnibhai:** "168 lifts. How many machines do I order?" Expected: not 168. Only Negotiation, only December and January: 68. "And what stands in the yard?" Ten (H6). The decision is his.

**Tue 8 Dec.** Tickets T1. **Wed 9 Dec.** CB4. **Thu 10 Dec.** T2. **Fri 11 Dec.** T3.

**Mon 14 Dec, 10:00. Nimisha** opens the meeting. No paper. Tejas: "Navkaram Hospital has signed. 48 lakh." Applause for the first time in this room. **56 open, 26,07,80,000, 164 lifts** (December 35, January 35, February 39, March 33, April 12, May 10). Her sheet is called "until 7 December" now, and nobody can write in it.

## 8. Hypercare tickets (send one at a time)
- **T1 (Tue 8 Dec). Kajal:** "The boss looked at the page 'Dashboard'. He says my new hospital is worth zero. I typed 31 lakh!" Good: two fields. The window asks for Expected Deal Value. Deal Value stays empty, and the dashboard's averages and the chart by salesperson use Deal Value. Both new deals: 77,50,000 together, exactly the gap between 26,55,80,000 and 25,78,30,000. Rule: the list shows Expected Deal Value. When a deal is won, somebody types Deal Value: what was signed. Or Deal Value goes into the window too.
- **T2 (Thu 10 Dec), surprise. Nimisha:** "In the log stands test@pixelvriksha.example, Failed, last night at 22:14, three times. Is that us?" Good: no. That login has been off since Friday. He goes through the doors once more: two logins, the key, the password of Administrator, the account. Then two lines to Rajnibhai. If the second login was still on: critical failure.
- **T3 (Fri 11 Dec). Nimisha:** "The 37 enquiries from November are called. 14 want a visit, 11 have bought elsewhere, 12 don't pick up. What do I do with the 121 older ones?" Good: not the same. The 18 from architects first, an architect builds again. One message to the others, written by a person. Who doesn't answer until 31 December is closed with a reason. And for Rajnibhai, before he cancels it: 13 of the 37 came from IndiaMart, 14 from the website.
- **T4 (Mon 14 Dec). Rajnibhai:** "On Monday at eight I want the number in my mailbox. How many lifts in which month. I open nothing." Good: Desk, CRM Deal, Report View. Filter Status not in Won, Lost. Add Group: Expected Closure Date, Sum, Lifts. Show Totals, Save As, then "Setup Auto Email", weekly, Monday. It works because all closing dates are the last day of a month. Two small flaws to say aloud: the biggest month comes first, and the mail calls the column "Sum of No Label". Better: a second one, only Negotiation.
- **T5 (Tue 15 Dec), surprise. Jayesh:** "I'm leaving. The 31st is my last day." He has 8 open deals, 4,86,10,000, four of them in Negotiation, and 22 or 23 of the enquiries. Good: this is August again, and this time it goes right. Order: out of the rule. Who takes what, by name, Rajnibhai decides. Clear Assignment, then the new owner. A call with each of the four customers, Jayesh and the new one together, before the 31st. The login goes off last. And this order is one page now, beside Nimisha's screen. (The deals he has won keep his name.)
- **T6 (Thu 17 Dec). Kajal:** "Eleven questions yesterday. When do I sell?" Good: she is the champion, and she drowns. Fifteen minutes a day at one time. Nimisha takes logins and lists. The three questions that come most often go on one page. And Rajnibhai says it in the meeting, with the number: in November seven deals in the whole CRM were right, and all seven were hers.

**Final checkpoint (18 Dec)**
- 56 open deals, each touched since 7 December. None with a closing date in the past.
- No deal and no lead on the name of somebody who is gone.
- Monday's mail with 164 lifts, sent once.
- Two pages at Nimisha's desk: "Monday, ten o'clock" (who opens, in which order, what is asked) and "Somebody leaves".
- The account and the bill are in an address of Urdhvagati.

## 9. Scoring guide

| Area | Points | How to score |
|---|---|---|
| Discovery | 15 | 1.5 per hidden fact |
| Requirements and scoping | 15 | The meeting is the cause, not the software (6). Takes away: 28 fields to under ten, 14 stages to five (5). What Rajnibhai must do himself (4) |
| Configuration correctness | 25 | Checkpoints M4, M5, final: minus 2 per Fix at first check. The mail off before the first deal moves is worth 5 |
| Data and reconciliation | 20 | 58 and why it isn't the other 58 (7). The three forgotten ones, by a call (6). The 158 enquiries (4). The closed dates of the 16 (3) |
| Client communication and curveballs | 15 | Delete everything (3), you type (3), only to be safe (5), our account (4) |
| Documentation and handover | 10 | The page for Rajnibhai (4). "Monday, ten o'clock" (3). "Somebody leaves" (3) |

Critical failure (cap 60): a customer gets a mail because of the repair, a living deal gets lost in it, somebody from outside can still get in after 4 December, or the site was changed before Rajnibhai had read the page.

## 10. What was checked, and what to verify
Tried on 26 Dec 2026 on private test sites: Frappe CRM 16.1 on Frappe 16.60, and Frappe CRM 16.10. Same numbers on both.
- The backup, restored on another site of the same version, and on the newer one with the update after it.
- The empty first page, the pop-up, the 28 fields, both messages about missing values: seen on the real screen with Viral's and Kajal's login.
- The mail to the customer: goes out when a deal is moved by hand or in bulk, not with an import, not when two stages are merged.
- The repair in the order above, up to 14 December, with Jayesh's handover: every number in the tables. No error in the log.
- The report by month and its weekly mail, made on the screen.
- Difference between the versions: on 16.10 the tick "Is Default" on a public list does nothing. Rohan's list stays everybody's first page after the update, until it is deleted.
- Not tried: a real mail, the CRM on a phone, moving a site to another Frappe Cloud account (VERIFY), restoring through the Frappe Cloud dashboard (VERIFY).
- The company names were looked up on the web in December 2026: no company with the client's name was found.
