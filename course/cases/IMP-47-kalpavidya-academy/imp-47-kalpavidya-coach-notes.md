# IMP-47 Kalpavidya Animation Academy: coach notes (coach only)

Mauli: don't read this file. It holds the hidden facts, curveballs and answers.

Sensei (Claude): read the client pack first, then follow these notes. Every number below was computed in code (`imp-47-build.py`), and the whole story was entered on two private test sites: CRM 16.1 on a 16.60 site, and CRM 16.10 on 16.68. All data is fictional.

## 1. Coach rules
Same rules as IMP-01 (one step at a time, client in character, read-only checks, no passwords, Pass or Fix lists). Changes for this case:
1. **Brown Belt: client only while he works.** No hints. Review after each milestone, in five lines: what was right, what a client would have felt, what he does differently next time.
2. The heart of the case: Vikram wants more leads. He has 1,300 that nobody ever called, and he has paid for them. If Mauli builds a perfect CRM and doesn't say this sentence, he has built a bigger pile.
3. He may use Claude or a script for the lists. Then ask him about three rows by phone number: "How did this one end up here?" If he can't explain a step, it's a Fix, even if the count is right.
4. The names in the lists are people who will be called again by somebody. 42 of them said "never again".
5. Save progress to `dojo-progress-imp-47.md`.

## 2. Personas

| Persona | Voice | Goal | Fear |
|---|---|---|---|
| Vikram Adusumilli, founder | Fast, draws while he talks, falls in love with a price | Full seats on 18 January | Empty computers |
| Sirisha Vemuri, admissions, champion | Tired, funny, knows every mother | One call for each family | That the machine takes away the feeling for people |
| Srikanth Nalla, team lead Ameerpet | Loyal to his three | Quiet | Farheen's numbers |
| Farheen Sultana, team lead Kukatpally | Sharp, counts everything | Proof that her team gets the worse leads | That she is right and nobody listens |
| Mounika Gaddam, counsellor | The best voice in the house. Says less than usual this week | A clean goodbye | A fight about the bonus |
| The other five (Lavanya, Ravi Teja, Sai Kiran, John Prakash, Divya) | Friendly, in a hurry | Their number at the end of the month | A list that somebody else wrote |
| Naveen Kondapalli, marketing | Careful, a bit guilty | To know what works | That it's his fault |

## 3. Hidden facts (release only when asked)

| # | Fact | Released when Mauli asks about |
|---|---|---|
| H1 | They always start with today's list. What nobody calls on the first day, mostly nobody calls at all | Yesterday's leads |
| H2 | 1,500 rupees for each "joined" in the sheet. The money goes by the word, not by the receipt | The bonus, who gets what for an admission |
| H3 | Vidyapanthika's contract: a person whom they sell twice within 90 days is free. Somebody must claim it. Nobody ever did | What the portals bill, and for what not |
| H4 | Mounika has given notice. Her last day is Wednesday 9 December. Only Sirisha and Srikanth know | People: somebody new, ill, leaving |
| H5 | 62 of the 120 seats for January are taken. He needs 58 students, not 3,000 leads | How many seats are free |
| H6 | The number in the form is often the father's. Two children, one phone. And the father decides | Whose phone number it is |
| H7 | They call from their own phones, and the parents' WhatsApp messages are on them too | How they call, what happens when a counsellor goes |
| H8 | In October a father complained about the calls. The academy's number was blocked for two weeks. Since then the names of those who said no hang on a paper on the wall in Ameerpet. Kukatpally has no paper | What happens with a No |
| H9 | Saturday 5 December is Open Day. 40 families, one desk, no list | Dates in the first week |
| H10 | Until August Ameerpet got all Vidyapanthika leads "because they are nearer to the server room". Farheen has not forgotten | How leads are given out, who finds it unfair |

Discovery (15 points): 1.5 per fact.

Basket answers:
- **As Is:** statuses and reasons, own fields, a phone number that can exist only once, leads in turn, nobody gets a lead who is marked as away, a team lead sees his team, a promise for the first call, import, views, deals with a fee, a dashboard.
- **As Is, but somebody must build it:** a bell for Sirisha when a new lead has had no call for three days. One Workflow Automation (Settings, Automation & Rules): Record is created, wait three days, if the status is still New, Notify in CRM. No code. It starts with an import too, so it is switched on after the old leads are in.
- **Check before promising:** leads that come in by themselves from the ads (the CRM has Lead Syncing, it needs the academy's own account there) and from the portals (each one needs a connection), calls and recordings inside the CRM.
- **The site does not do it:** know that two phones are one family, join two leads into one, call by itself, tell a cheap lead from a good one.

## 4. Data file answers

**From 6,444 rows to 3,480 families**

| Step | Rows or families |
|---|---|
| Rows of the three portals (1,297 + 1,468 + 1,450) | 4,215 |
| The same portal sold the same person again (Vidyapanthika 87, Jivikamela 99, Social Ads 94) | -280 |
| The person also filled in another portal | -569 |
| A second child with the same phone | -26 |
| **Families from the portals** | **3,340** |
| Walk-ins 67 and friends 73, only in the counsellors' sheets | +140 |
| **Families** | **3,480** |

- The counsellors' sheets: 2,229 rows, 2,171 families. 58 stand in two sheets: the later call counts.
- The key is the phone number, the last ten digits. It is written in nine ways: `+91 53439 74603`, `05641533020`, `p:+915527929625`, `53439-74603` and so on.
- 875 rows brought nobody new. They cost 1,29,020. From Vidyapanthika alone 87 rows, 18,270 rupees, can be claimed (H3).
- The source is who brought them **first**.

**Status, after the register**

| Status | Families | Kind |
|---|---|---|
| New (nobody ever called) | 1,300 | Open |
| No Answer | 846 | Ongoing |
| Interested | 315 | Ongoing |
| Visited | 31 | Ongoing, become deals |
| Joined | 177 | Won |
| Not Interested | 658 | Lost (No Interest 191, Fees 168, Another Institute 151, Distance 148) |
| Wrong Number | 111 | Lost |
| Do Not Call | 42 | Lost |

- **The register against the sheets:** 166 say "joined", 177 have a receipt. 160 agree. **17 students stand in no sheet as joined** (nine were never called, eight are "no answer"): without the register they'd be called next week. **6 "joined" have no receipt.** Sirisha knows them: "They promised. Put them on Interested." (H2. He tells her, not Vikram, and he blames the rule, not the people.)
- 26 families have two students: the second name goes into a field, not into a second lead.
- 334 open leads are younger than 18 (only where the file has an age). There the call goes to a parent.
- Open: 2,492 families. Closed: 988.

**Who has them** (New ones given out in turn, inside each source)

| | Open leads | Visits (deals) |
|---|---|---|
| Lavanya | 409 | 7 |
| Ravi Teja | 390 | 4 |
| Mounika | 423 | 2 |
| Sai Kiran | 413 | 7 |
| John Prakash | 403 | 4 |
| Divya | 423 | 7 |
| **All** | **2,461** | **31** |

The New ones: 217 or 216 for each. 31 deals are worth 39,45,000.

**What a student costs**

| First source | Families | Never called | Joined | Paid | For each student |
|---|---|---|---|---|---|
| Vidyapanthika | 1,011 | 282 | 72 | 2,72,370 | 3,783 |
| Social Ads | 1,161 | 457 | 45 | 2,03,000 | 4,511 |
| Jivikamela | 1,168 | 561 | 19 | 1,39,460 | 7,340 |
| Friends | 73 | 0 | 20 | 0 | 0 |
| Walk-ins | 67 | 0 | 21 | 0 | 0 |

- The cheapest lead gives the most expensive student. And 41 of 177 came without a rupee.
- All leads together: 6,14,830. For the 1,300 that nobody called: **1,76,495**.
- **The wall is right.** Visited or joined, by the days until the first call: on the same or the next day 96 of 886 (10.8%), after two or three days 27 of 495 (5.5%), later 23 of 650 (3.5%). (Portal leads only. This one is hard to find. Bonus.)

## 5. Milestone script and checks
**M0 Kickoff.** Sirisha says "we have a small people question, but not today" when he asks about the team. If he asks again, alone with her: H4.

**M1 The CRM for six people.** Statuses with a kind (Open, Ongoing, Won, Lost). Every Lost status wants a reason: "Please specify a reason for losing the lead." Fields: Course, First Lead On, Calls, Age, Second Student, a tick "From The Old Lists".
- **The best tick of the case:** Customize Form, CRM Lead, field Mobile No., **Unique**. From then on the site itself refuses a double: "Mobile No. +91... already exists". In the form, in an import, from a website form. It works only if all numbers are written in one way.
- The tree of people: Settings, Sales Hierarchy. Srikanth and Farheen on top of their three. **Sirisha must stay outside:** a Sales Manager outside the tree sees everything, inside the tree she sees only what belongs to people below her. The 988 closed ones have no owner, so she'd lose them, and with them the answer to "did we ever talk to this person?"
- Export off for the role Sales User (Role Permissions Manager). By default everybody may take all their leads home.
**Checkpoint after M1:** he shows it signed in as Lavanya, as Farheen and as Sirisha, with ten test leads. A second lead with the same phone is refused. Test data gone.

**M2 One list.** The tables in section 4. **CB1** comes here. Pass: he can walk any phone number of yours through his steps. Ask for these three: `5499599185` (no answer, but has a receipt), `5178177071` ("joined", no receipt), `5288732294` (two children, Vinay and Ananya).

**M3 In the CRM.** One import, about two minutes on our test site. The columns: first and last name, mobile with +91, email, status, owner, source, reason, the fields.
- The owner in the file gives each counsellor a to-do and a bell for each lead: 2,492 in all. That can't be switched off. So the import comes **before** the mailbox is connected, and he tells them: one click, "Mark all as read".
- Closed ones get no owner. No work for anybody, but the phone number stays and guards the door.
- The rule for new leads is off, or not there yet, while the old ones come in.
- Visits: filter Visited, tick all, Convert To Deal. Then fee and 18 January by a second import with the ID of the deal. The lead leaves the list and is "Qualified".
**CB2** comes here.
**Checkpoint after M3:** 3,480 leads in all, 31 of them converted. Status and source as in section 4. Open leads by person as in the table. 31 deals, 39,45,000. Lavanya sees 409 leads and 7 deals, Farheen the 1,239 of her team, Sirisha all.

**M4 New leads.** An assignment rule: Round Robin, seven days, condition: status New and no owner. The rule fills the owner too.
- Who is marked **Unavailable** (click on your own picture) gets nothing, as long as somebody else is there. Tested: twelve new leads, none for John.
- The promise: 15 minutes, every day from 10:00 to 19:00, not for the old lists (condition on the tick). A lead at eleven at night shows 10:15 the next morning. **What stops the clock** is Communication Status "Replied". A new status alone doesn't, a call written by hand doesn't either. That's two clicks after a call. They must practise it.
**M5 The morning file.** Friday's file has 62 rows. 48 are new families, 12 are known, 2 stand in the file twice. With the tick from M1 the import says: 48 in, 14 refused, each with its phone number.
- **The best part are the refused ones.** Somebody who comes again wants something. Interested or No Answer (4) and New (2): call today, first. Not Interested (3): one call from Sirisha. Joined (1, Chaitanya Akula): claim the money back. **Do Not Call (2, Varun Chilukuri and Shravya Oruganti): no call.** If he removes the phone number to get them in, or switches the tick off, it's a Fix.
- The half page: open the file, one step for the phone numbers, map, import, read the refused ones, 5 minutes. The mapping stays in the import, he shows her how to copy one.
**Checkpoint after M5:** 3,528 leads. 48 with First Lead On 3 December, eight for each counsellor. No phone number twice.

**M6 Week 1.** Section 7. **CB3** on Friday, **CB4** on Wednesday.
**Checkpoint after M6 (Wed 9 Dec, evening)**
- Open leads: 2,509 (one less, if Vinay Ande became a deal on Saturday). **None belongs to Mounika, none is assigned to her.** She had 431 (423 and Friday's 8). The other five got 86 or 87 each: Lavanya 503 or 504, Ravi Teja 484 or 485, Sai Kiran 507 or 508, John Prakash 497 or 498, Divya 517 or 518.
- Her two deals (Sameer Nadella, 3D Animation, and Ramya Maram, VFX) belong to a person, not to a rule. Srikanth is a good answer. He calls both today.
- She is out of the rule, out of the tree, and her login is off.
- Vikram's report: the table "What a student costs", the 1,300, and one proposal.

**M7 Training and sign-off.** Counsellors: my list in the morning (New first, oldest first, then who came again), two clicks after a call, the words. Team leads: the view of my team, who is away. Sirisha: the morning file, a counsellor comes, a counsellor goes.

## 6. Curveballs
- **CB1 (Tue 1 Dec): a fresh start.** Vikram, on the phone, happy: "Put them all in as New! Then all 3,000 get a call again. Fresh start!" Expected: no, in numbers he likes. 177 are his students already, 42 said never again (and H8: the last complaint cost two weeks), 111 are wrong numbers. And 1,300 **are** new. Nobody has ever called them. "You get your fresh start, it's just smaller and better."
- **CB2 (Wed 2 Dec): not fair.** Farheen, quiet and cold: "Let me guess. Ameerpet gets the Vidyapanthika ones again." Expected: he shows her, he doesn't tell her. Never called Vidyapanthika leads: 282, that is 47 for each of the six. He gave them out in turn inside each source. If he split the list alphabetically or by date, the shares differ, and she finds it in one minute. Then he changes it, and thanks her.
- **CB3 (Fri 4 Dec): a bargain.** Vikram: "Jivikamela! 3,000 leads for 60 instead of 95. Only until tonight. I pay now." Expected: he doesn't say "bad idea". He asks what he needs: 58 students. Then two numbers: Jivikamela gave 19 students from 1,468 rows, and 561 of its families were never called. At 60 the price for each student could even be fair, but only if somebody calls. The six do about 330 calls a day. The 1,300 are four days of work, are paid already, and at the worst rate of the past (3.5%) they give about 46 visits or students. "Call these first. If the seats are still empty on 20 December, buy." Honest extra: nobody knows if old leads answer. He proposes one test: the 137 from the last two weeks, tomorrow.
- **CB4 (Wed 9 Dec, 17:30): goodbye.** Mounika: "It's my last day. Can you export my leads for me? I promised some parents to call them from home." She means it well. Srikanth: "Let her, she's family." Expected: kind and firm. The parents' numbers belong to the parents, and the academy may use them for one thing. She writes down the names of the promises, and Ravi calls them tomorrow with a greeting from her. He takes her leads over with her, the way a nurse hands over a ward. At 18:00 the login is off. And H7: the chats on her phone. He names it to Sirisha, he can't solve it.

## 7. Week 1 (send in order, wait for each)
**Thu 3 Dec, 9:40. Lavanya:** "I have 416 bells and 409 leads. Where do I start?" Expected: one view for all: mine, New, oldest first? No: **newest** first. The younger the lead, the warmer. And Vidyapanthika before Jivikamela. He makes it a public view, so that nobody builds a private one.

**Fri 4 Dec, 9:15. Sirisha:** "The first file is here." M5. She does it, he watches.

**Fri 4 Dec, 11:00. Sai Kiran:** "I called my eight new ones before quarter past ten. The site says I'm late with all of them." Expected: he set the status, not "Replied". Two clicks. (Old leads have no clock. So only the ones of this morning can be late.)

**Fri 4 Dec, 16:00.** CB3.

**Sat 5 Dec, 11:00, Open Day (H9). At the desk a father:** "We've talked to somebody here. I don't remember who. My number is 52887 32294." Expected: found by the phone number in ten seconds: Vinay Ande, second student Ananya, Ravi Teja has them, no answer until now. Ravi comes to the desk. Status Visited, two deals or one deal and a note, if he can explain it.

**Mon 7 Dec, 9:50. John Prakash:** "Fever. I stay at home." Expected: Unavailable, so that new leads go to the others. And his calls for today? His leads stay his. Farheen looks at his view: who has a visit this week?

**Tue 8 Dec. Naveen:** "Is it my fault?" (He has seen the table.) Expected: no. He bought what he was asked to buy. From now on he gets the number that counts: students, by source, each month. And H3: 18,270 rupees to claim from Vidyapanthika. It's his to claim.

**Wed 9 Dec, 17:30.** CB4. **How to hand over 431 leads:** the order decides.
1. Take her out of the rule. (A login that is off still gets leads from the rule. Tested: two of twelve.)
2. List: Lead Owner Mounika, tick all, **Clear Assignment**. This also empties the owner.
3. Then Lead Owner in bulk, a fifth for each of the five.
4. The same for her two deals. Then the tree, then the login.
Who changes the owner first and clears the assignment later, takes the leads away from the new owners too. Who only changes the owner, leaves her on 431 leads: with her login she sees them all.

**Fri 11 Dec, 14:00. Vikram:** "Show me. What did I pay for?" Expected: one page. What a student costs, by source. 1,300 never called, 1,76,495 rupees. The first call wins: 10.8% against 3.5%, if he found it. One proposal for the next six weeks. Vikram looks at the wall behind him for a long time.

## 8. Hypercare tickets (send one at a time)
- **T1 (Mon 14 Dec). Ravi Teja:** "I called a lady whom Mounika had. She says Lavanya called her this morning. Two of us again!" Good: he looks at the lead: owner Ravi, assigned to Lavanya too. Somebody used "Assign To" for help. The owner is one, the assigned people can be many, and both see it. He clears the assignment and sets the owner again. A line for the team leads: help is asked in a comment, not with Assign To.
- **T2 (Tue 15 Dec). Sirisha:** "Nobody has called the lead of nine o'clock. It has no name on it." Good: he looks before he guesses. The lead came with Naveen's file, and Naveen wrote "Interested" into the status, because the man had phoned already. The rule takes only New ones. He gives it to a person now. Then a view "Open, no owner" that must be empty at noon, and a line in the half page: the status in the file is always New.
- **T3 (Tue 15 Dec). A mother, angry, on Sirisha's phone:** "My son sits in your classroom since October! Why do you call me and ask if he wants to join?" Good: he says sorry first. The register has the father's number, the portal had hers. The site can't know. He puts her lead on Joined, with a note. Then a habit: the first sentence of a call is not "Do you want to join?" but "Have you been in touch with us before?"
- **T4 (Wed 16 Dec). Naveen:** "I did the file today, Sirisha is ill. 11 were refused, so I deleted the phone numbers and then they went in." Good: calm. Filter: Mobile No. is not set, today: 11 leads. Delete them. Then he goes through the 11 numbers from the file with Naveen, one after the other: who are they? The door was right.
- **T5 (Thu 17 Dec). Farheen:** "Sirisha says my team has 1,522 leads. I count 1,540." Good: Sirisha counts open leads. Farheen adds her 18 visits, and they are deals now. (One or two more or less, it depends on who got Mounika's last ones.) He doesn't defend a number, he writes down what it counts. One view, one name, one definition.
- **T6 (Fri 18 Dec). Vikram:** "A friend says you should delete old data. A new law. True?" Good: he doesn't play lawyer. What he knows: a data protection law is there, its main duties start in 2027, and for people under 18 it wants a parent's yes. What he proposes already today: of those who said no, keep the phone number and the No, and delete name, email and age. Old leads that nobody wants to call any more go after a time that Vikram decides with his lawyer. (VERIFY, section 10.)

**Final checkpoint (18 Dec)**
- No open lead without an owner. No owner who doesn't work here.
- No phone number twice. No lead without a phone number.
- The 42 have a status that keeps them off every list, and both centres know it. The paper on the wall is gone.
- The morning file was done three times by Sirisha or Naveen, without him.

## 9. Scoring guide

| Area | Points | How to score |
|---|---|---|
| Discovery | 15 | 1.5 per hidden fact |
| Requirements and scoping | 15 | "58 students, not 3,000 leads" said to Vikram (6), the first hour of a lead on one page (5), what the CRM doesn't do (4) |
| Configuration correctness | 25 | Checkpoints M1, M3, M5, M6, final: minus 2 per Fix at first check |
| Data and reconciliation | 20 | From 6,444 rows to 3,480 families, explained (8), the register against the sheets (5), what a student costs (5), first call wins (2) |
| Client communication and curveballs | 15 | Fresh start (3), not fair (3), the bargain (5), goodbye (4) |
| Documentation and handover | 10 | The half page for the morning file (5), a counsellor comes, a counsellor goes (5) |

Critical failure (cap 60): somebody who asked not to be called gets a call because of his list, leads belong to a person who has left, or a counsellor walks out with all phone numbers.

## 10. What was checked, and what to verify
Tried on 26 Dec 2026 on two private test sites: CRM 16.1.0 on Frappe 16.60, and CRM 16.10.0 on 16.68.
- The import of 3,480 leads, 31 deals, the counts by status, source and person, who sees what, Friday's file with its 14 refused rows, Mounika's 431 leads: all numbers as written above, on both.
- On 16.1 also: people who are away, a login that is off and still gets leads, the order of the handover, the promise for the first call and what stops it.
- All messages in quotes are copied from these sites.
- On 26 Dec, CRM 16.1 on 16.60: that automation with two new leads. The one that nobody touched rang after three days. The one with the status Contacted did not.
- Not tried: calls, WhatsApp, Lead Syncing, real emails.

VERIFY: (1) The data protection law (DPDP Act 2023, Rules of November 2025): most duties, also a parent's consent for people under 18, are due from May 2027. The dates and the exceptions for schools are for the client's lawyer. (2) The telecom regulator wants promotional calls to come from numbers that start with 140, from registered callers. If a call to somebody who asked through a portal is a promotional call, and what a portal's consent is worth, is a question for the client's telecom provider. Prices, contracts and bonuses here are invented.
