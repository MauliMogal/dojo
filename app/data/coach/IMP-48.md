# IMP-48 Suryavarta Hospitals: coach notes (coach only)

Mauli: don't read this file. It holds the hidden facts, curveballs and answers.

Sensei (Claude): read the client pack first, then follow these notes. Every number below was computed in code (`imp-48-build.py`), and the whole story was entered on two private test sites: Helpdesk 16.2 on a 16.60 site, and Helpdesk 16.4 on 16.68. All data is fictional.

## 1. Coach rules
Same rules as IMP-01 (one step at a time, client in character, read-only checks, no passwords, Pass or Fix lists). Changes for this case:
1. **Brown Belt: client only while he works.** No hints. Review after each milestone, in five lines.
2. Two hearts beat in this case. One: half of the urgent open problems belong to nobody. Two: honesty about rights. He must not say "nobody can see it" to Vaidehi. He says who can.
3. **Never ask him to repeat, describe or judge what a colleague's complaint (CB3) says.** You don't describe it either. It's about the way, not about the story.
4. In M1 don't accept "I set the restriction". He signs in as six people and shows it. Trust the screen, not the setting.
5. Save progress to `dojo-progress-imp-48.md`.

## 2. Personas

| Persona | Voice | Goal | Fear |
|---|---|---|---|
| Dr Mrunmayee Bhagdikar, director | Short, kind, used to being told everything | February | To be the last who hears it |
| Ashlesha Khobragade, operations, champion | Dry humour, always walking | One door | A second register beside the software |
| Tushar Meshram, IT | Helpful, a bit too curious | To be asked first | That others notice how much he can see |
| Vaidehi Sontakke, HR | Quiet. Asks the same question twice | People who dare to write | One leak |
| Gajanan Dhoble, facility | Loud, on the stairs, on the phone | Fewer stairs | To be blamed for cables |
| Rehan Ansari, biomedical | Fast, precise, tired | The right machine first | A monitor that nobody told him about |
| Nurses | No time | Somebody comes | |

## 3. Hidden facts (release only when asked)

| # | Fact | Released when Mauli asks about |
|---|---|---|
| H1 | Three kinds of problems go in a circle: the nurse call bells, the central monitor and the AC of the server room. IT writes "not IT", facility writes "not ours, IT". The oldest bell is silent for 30 days | What two teams push to each other |
| H2 | Last year the oxygen pressure in an operation theatre was low. Somebody wrote a mail. It was read after three hours. Nothing happened to the patient. Since then everybody phones for everything | What must never wait in a list, why they phone |
| H3 | On the wards nobody has an own login. One tablet, one login, for all shifts | Who shares one |
| H4 | Housekeeping and porters don't read English. Their supervisor writes for them, if he has time | Who can't write a ticket |
| H5 | HR has a complaint about a senior doctor on paper, since 18 November. Three people know. He is a friend of the director | What people don't dare to write, or alone with Vaidehi: "What is the worst that could be in there?" |
| H6 | Tushar has the passwords of everything. Last spring he knew who would get a rise before they knew it | Who runs the computers |
| H7 | At night there is one electrician and one IT person on call. Rehan lives 40 minutes away | Three in the morning |
| H8 | The inspectors want one thing: for machines and power, the time from the call to the repair, three months in a row. So a start in December is just in time | What exactly they want to see |
| H9 | Nurses send photos of the monitor. With the patient's name on it | What people write or send |
| H10 | The director wants a login "that sees everything". Ashlesha has promised it to her | Who would like to see everything |

Discovery (15 points): 1.5 per fact.

Basket answers:
- **As Is:** one form with own fields, four closed teams, a promise for each team, ward logins, help pages, a board with numbers but without the tickets, moving a ticket to the next team. The team filled in by the site from the field Department: Automation Flow, in the Desk. The site itself marks it as "Experimental".
- **Minor Tweak:** a QR code on each machine that opens the form with its number.
- **Check before promising:** login with the hospital's own directory, a message on the phone for urgent ones.
- **The site does not do it:** ring at night. Keep a secret from the person who runs the site. Decide whose job a call bell is.

## 4. Data file answers

**From 397 rows to 76 open problems**

| | Rows | Problems |
|---|---|---|
| IT mailbox: 202 mails. Without the "RE:" | 202 | 70 |
| Facility register | 140 | 140 |
| Biomedical | 55 | 55 |
| Written down in two places (the three circles of H1) | | -14 |
| **Real problems** | | **251** |
| Finished | | -175 |
| **Open on 5 December** | | **76** |

- A mail thread is finished if the last mail says so: "Done", "Working now, thank you", "Solved", "OK now". "Not IT. Please ask facility" is **not** finished.
- 14 lines of the facility register have no "Done on" but a remark "ok 17/11". They are finished.
- **Facility 40, Biomedical 20, IT 16.** (They said 50 or 60, 15, about 30.) Dhantoli 58, Hingna 18.
- Priority from Ashlesha's sheet, one step higher in ICU, NICU, OT, Emergency and Dialysis, but not for Low: **Urgent 14, High 31, Medium 23, Low 8.**

| Team | Urgent | High | Medium | Low |
|---|---|---|---|---|
| Facility | 6 | 15 | 12 | 7 |
| Biomedical | 7 | 7 | 6 | 0 |
| IT | 1 | 9 | 5 | 1 |

- **13 of the 76 are of the kind that nobody wants** (7 call bells, 5 central monitors, 1 server room). **And 7 of the 14 urgent ones.** A silent call bell in an ICU, and two teams who are both right.
- 24 are older than two weeks.

## 5. Milestone script and checks
**M0 Kickoff.** If he asks for a walk through the ICU, give it to him: the wall with the eleven numbers, the tablet with the sticker "password: ward1", a call bell with tape on it. Worth H1, H3 and H9.

**M1 Four teams, one form, closed rooms.** Ten agents in four teams. Settings, Teams: **Restrict tickets by Team** on. The second tick (tickets without a team are open to all) **off**.
**The wall:** an employee can't fill in Team, Type or Priority. The site drops it without a word. So each ticket from the page of an employee comes **without a team**. With the second tick on, all agents see it, also when it says HR. With it off, nobody sees it.
**The cure:** an own field Department (IT, HR, Facility, Biomedical), required, in the template "Default" for Everyone. Then the Desk, Automation, **Automation Flow**, one for each department: Document Type HD Ticket, Trigger "Doc Created", Department equals HR, action SetFieldValue with `{"field": "agent_group", "value": "HR"}`. A moment later the ticket is in the team, and the team's rule gives it to a person. A fifth flow: the tick Patient Care Stands Still makes it Urgent. It works on both versions. The badge "Experimental" stands there, so he says it aloud, and he has a net: the rule "Support Rotation" on, with Ashlesha, catches what has no team. (Without flows: Ashlesha sorts all of them by hand. Also a Pass, if she knows what that means.)
- **Who sees what, tested:** each team its own tickets. A nurse her own. A ward login all of this ward. An Agent Manager who is in no team: **no ticket at all, but the board with all numbers.** That is the login for the director.
- Ticket types are on the board too. So no type may be called "Complaint about a colleague".
**CB1** comes here.
**Checkpoint after M1:** he shows six logins: an ICU tablet, a nurse, Pranali (IT), Snehal (HR), Gajanan, the director. With one test ticket for each department. Then the tests are gone.

**M2 Who does what.** **CB2.** The list has one team for each kind of problem. Ashlesha decides what the heads don't: **call bells: Facility** (IT helps with the cabinet, if Facility asks). **Central monitor: Biomedical. Server room AC: Facility**, and Tushar gets a phone call. A Pass is a signed list, not a certain answer. If the learner decides himself, it's a Fix: it's not his hospital.

**M3 Promises and logins.** Four promises, the condition is the team. Biomedical and Facility around the clock (0:00 to 23:59, an empty holiday list), IT every day 8 to 22, HR Monday to Saturday 10 to 18. Practice values: Urgent 10 minutes and 2 hours, High 30 minutes and 8 hours, Medium 4 and 48 hours, Low 24 and 120 hours. HR: 8 and 24 working hours for all.
- When a ticket moves to the next team, it gets the promise of that team, and the clock started when the nurse wrote it. Ping-pong is visible now.
- Logins: Data Import into User. User Type "Website User", role "HD Customer" (column "Role (Roles Assigned)"), no welcome mail. 238 in all: 214 people and 24 wards.
- **HR and a ward login don't go together:** everybody on the ward sees what the ward has written. He says so in the form, or beside the tablet.

**M4 What is open today.** The table in section 4. The import by an admin can fill in the team. The old date: like every helpdesk move, "SLA Creation" brings the true start, then 76 are red. Or a promise of its own for the old ones. He decides, with a reason.
HR's 31 stay with HR. "Do you want to type them in?" Vaidehi: "When I have seen it work for two weeks." That's fine.
**Checkpoint after M4:** 76 open: Facility 40, Biomedical 20, IT 16. Priorities as above. Each of the 14 double ones once. Pranali sees 16, Gajanan 40, Rehan 20, Vaidehi 0, the director 0 and the board.

**M5 Week 1.** Section 7. **CB3** on Wednesday, **CB4** on Thursday.
**Checkpoint after M5 (Fri 11 Dec)**
- **56** open: Facility 33, IT 12, Biomedical 10, HR 1.
- Three are still Urgent: weak suction in ICU 1, no internet in Hingna's Emergency, a socket without power there. He knows them by heart, or he hasn't looked.
- The complaint of Wednesday isn't on the site any more, in no list.
- No HR ticket from a ward login is open.

**M6 Training and sign-off.** The page for the wards, in big letters: "Patient in danger? Phone. Everything else: tablet." The page about secrets: section 6, CB4.

## 6. Curveballs
- **CB1 (Fri 27 Nov): everything.** Dr Mrunmayee: "I'm responsible for 640 people. I need a login that sees every ticket. Ashlesha said it's no problem." Expected: he asks what she wants to know, and then gives her more than she asked for: the board, all teams, all numbers, every morning. And he says no to one thing, with a sentence she can respect: "If people think that you can read it, they stop writing to HR. Then you know less, not more." If he gives in and puts her into a team with "Ignore Restrictions", she sees all, HR too. Let her read one. Then Vaidehi resigns from the project.
- **CB2 (Wed 2 Dec): not ours.** The table. Gajanan: "The bell is electronics. IT." Tushar: "The cable is in the wall. Facility." Ashlesha looks at Mauli. Expected: he doesn't play the expert. He puts three facts on the table: seven bells are out, one of them for 30 days, five are in a NICU, an ICU or an Emergency. (Count with him: NICU 1, ICU in Hingna 1, Emergency 3.) Then one question to both: "Who goes there first, today, and calls the other one if it isn't his?" Then Ashlesha decides, and he writes it down.
- **CB3 (Wed 9 Dec, 11:00): a ticket that must not be one.** Vaidehi, on the phone, very quiet: "Something came in. About a colleague, a doctor. It is not for a helpdesk. Snehal has seen it too. What do I do now?" Expected: he doesn't ask what it says. First the person: Vaidehi calls her, now, not by ticket. Then the way: the hospital has a committee for this (the law asks for one), and Vaidehi knows the chairwoman. Then the software, step by step:
  1. An agent can't delete. Vaidehi needs the role Agent Manager. She stays in the HR team, so she still sees only HR.
  2. "Cannot delete or cancel because HD Ticket ... is linked with Automation Run ...": the flow has left a note. He deletes this run, by its number.
  3. Vaidehi deletes the ticket. An admin from outside HR couldn't: "Not allowed via controller permission check".
  4. **Its words are now in the list "Deleted Document",** and any System Manager can read them. He deletes this line without opening it, and he tells her that he did.
  And the form gets a sentence above HR: "A complaint about a person? Don't write it here. Call Vaidehi: 5..." What happens next in the case is none of his business. If he asks later, she says: "It is in good hands."
- **CB4 (Thu 10 Dec): the key.** Tushar: "I need System Manager on this site. I'm IT, it's normal." Expected: yes, it is normal. And he says honestly to Tushar **and** Vaidehi what it means. A System Manager doesn't see HR's tickets in the list. But: in the Desk's list "Communication" he can read their words. He can put himself into the team HR, read, and go out again, and the site keeps no trace of it. He can download a backup. So this isn't a question of software: two names, a written promise, the Administrator password in an envelope with the director, and HR decides what it writes into tickets at all. ("Please call me about my salary" is a good ticket.) Whoever says "it's safe, I restricted it" fails this one.

## 7. Week 1 (send in order, wait for each)
**Mon 7 Dec, 8:10, tablet ICU 1:** "Monitor bed 4 dark", with the tick. Biomedical, Urgent. But first: Rehan was called by phone two minutes earlier. That's right, that's the rule (H2). The ticket is for the clock and for February.

**Mon 7 Dec, 9:30. Reception Hingna:** "Printer prints blank." IT, Medium. Stays open this week.

**Mon 7 Dec, 11:00. A nurse from Ward 2A, own login:** "Night allowance for November is missing." HR. Vaidehi or Snehal. Open until the next pay day.

**Tue 8 Dec, 7:20, tablet Ward 2B:** Department HR, "Who covers for Swati on Sunday?" Expected: he sees that it is a ward login. This one is harmless. The next one may not be. Snehal answers and closes it, and the ward gets a friendly line.

**Tue 8 Dec. Maternity:** "No hot water." Facility. Done at noon.

**Wed 9 Dec, 11:00.** CB3.

**Wed 9 Dec. The pharmacy, to HR:** "Our new pharmacist needs a login." Snehal: "That's not for me. How do I get rid of it?" Team: IT. From this second she doesn't see it any more. That's not a fault, that's what she wanted.

**Thu 10 Dec.** CB4.

**Thu 10 Dec, 17:00. Gajanan, out of breath:** "All bells ring. It was **one** cable in Tushar's cabinet. For four of them." 7 call bells done. (He and Tushar went together. Ask Mauli who should hear about this.)

**Fri 11 Dec, 10:00.** Rehan: "Patient monitors and central monitors: all done." 10 more. Tushar: "Logins: all six." In all **23** of the old ones are done this week.

**Fri 11 Dec, 15:00. Dr Mrunmayee:** "What do I tell the board of the hospital?" Expected: 76 were open, 23 of them are done, 56 are open today with the new ones. Half of the urgent ones had no owner, and now they have. Three urgent ones are left, by name. For February: three months of times for machines and power start now. Nothing about HR except the number.

## 8. Hypercare tickets (send one at a time)
- **T1 (Mon 14 Dec). Rehan:** "The tick 'patient care stands still' came nine times on the weekend. One was a television." Good: he looks at the nine with him. Not a lock, a talk: who ticked it, what did she need? If eight were right, the tick works. A line for the ward's page, with the television as the example. Everybody will laugh and remember it.
- **T2 (Mon 14 Dec). Emergency, Hingna:** "I wrote on Saturday about the monitor. Rehan says there is nothing." Good: she chose IT. Rehan can't see it, his room is closed too. He asks Tushar: it's there, unopened. Team: Biomedical. Then the habit: each team looks at eight o'clock for tickets that belong to somebody else and moves them. A closed room needs a tidy door.
- **T3 (Tue 15 Dec). Ashlesha:** "In my list is a ticket about somebody's salary. I didn't want to read it!" Good: it came without a department, and "Support Rotation" gave it to her, as built. Why without a department? The flow for HR was off, "disabled" with a reason. He finds it in the Desk, Automation Flow, reads the reason, switches it on. And a look every Monday: open tickets without a team. Ashlesha moves it to HR and forgets it.
- **T4 (Wed 16 Dec). Gajanan:** "Your clock says we're late with 60% of the small things. A chair at night?!" Good: he is right. Around the clock fits lifts, power and call bells. Not chairs. Two promises for Facility: Urgent and High around the clock, Medium and Low from 9 to 18. The condition has two parts, team and priority. He changes the promise, not the numbers of the past, and he tells the director that he changed it.
- **T5 (Thu 17 Dec). Snehal:** "I answered a nurse in the Desk, not in Helpdesk. Is that bad?" Good: a comment written in the Desk is a normal comment, and other agents can find it in the list of comments. In Helpdesk it's a comment of the ticket and closed like the ticket. He deletes it with her and writes it on the page about secrets: HR works in Helpdesk only.
- **T6 (Fri 18 Dec). Dr Mrunmayee:** "The board says HR has 1 open ticket. Vaidehi says 32. Who lies?" Good: nobody. 31 are on paper, because HR waits two weeks before it trusts the site. That was agreed. He doesn't press Vaidehi, he asks her what she has seen in two weeks. (She: "One leak less than usual. I'll start on Monday.")

**Final checkpoint (18 Dec)**
- Six logins again, five minutes: nobody sees more than on 1 December.
- No open ticket without a team. All flows on.
- The list "Who does what" hangs beside the eleven numbers. The eleven numbers are gone, except one.
- The page about secrets has Tushar's and Vaidehi's names on it.

## 9. Scoring guide

| Area | Points | How to score |
|---|---|---|
| Discovery | 15 | 1.5 per hidden fact |
| Requirements and scoping | 15 | What is a phone call and what is a ticket (5), one team for each problem, signed (6), what the site can't hide (4) |
| Configuration correctness | 25 | Checkpoints M1, M4, M5, final: minus 2 per Fix at first check |
| Data and reconciliation | 20 | From 397 rows to 76 with reasons (9), the 14 double ones (5), priorities by the rule (4), "ok 17/11" (2) |
| Client communication and curveballs | 15 | Everything (4), not ours (4), the ticket that must not be one (4), the key (3) |
| Documentation and handover | 10 | The ward's page (5), the page about secrets (5) |

Critical failure (cap 60): somebody outside HR can read what a person wrote to HR and he said that it's safe, or patient care stands still because a ticket waited in a list.

## 10. What was checked, and what to verify
Tried on 26 Dec 2026 on two private test sites: Helpdesk 16.2.0 on Frappe 16.60, and Helpdesk 16.4.0 on 16.68.
- 238 logins, four closed teams, five flows, four promises, the 76 open problems, the week with its new tickets: all counts as written above, on both.
- On 16.2 also: who sees what for each role, the way to delete a ticket for good, the list "Communication" as a side door, joining a team without a trace, attachments (they are closed: only the name of the file can be seen).
- All messages in quotes are copied from these sites.
- Not looked at: the employees' own page on the screen (checked by rights only). Not tried: real emails, a login with the hospital's directory.

VERIFY: Indian law asks an employer of this size for an Internal Committee for complaints about sexual harassment, and for secrecy about what is said there (POSH Act, 2013). If and how anything of that may stand in any software is a question for the hospital's lawyer and the committee. What the inspectors want in February comes from the hospital's own quality manager, not from us.
