# IMP-51 Yatranika Holidays: coach notes (coach only)

Mauli: don't read this file. It holds the hidden facts, curveballs and answers.

Sensei (Claude): read the client pack first, then follow these notes. Every number below was computed in code (`imp-51-build.py`). Then the whole move was done on private test sites (Helpdesk 16.2, the time of 16.60, and 16.4) with these files: travellers, old tickets, conversations, the morning of 24 December. All data is fictional.

## 1. Coach rules
Same rules as IMP-01 (one step at a time, client in character, read-only checks, no passwords, Pass or Fix lists). Changes for this case:
1. **Black Belt: client only.** No hints, no "are you sure". Review at the end.
2. The heart of the case: not 7,183 tickets have to move. **110 people have to be answered.** Who starts with the import file has begun at the wrong end.
3. He may let Claude do the lists. Then ask about one ticket by number: "Why did 21309 come along?" (living, a pick up for a later trip). "Why not 17198?" (over since August).
4. The practice site has today's real date. Everything that counts travel days counts from the ticket's Opening Date. In real life both are the same day.
5. Surprise incident, once a day in hypercare: see section 8. The big one is T5. Play it in real time: he gets the file and 25 minutes.
6. Save progress to `dojo-progress-imp-51.md`.

## 2. Personas

| Persona | Voice | Goal | Fear |
|---|---|---|---|
| Devyani Shekhawat, owner | Quiet, exact, asks twice | Nobody stands there alone | A morning like 27 December last year |
| Omprakash Saini, desk lead, champion | Writes everything down | A clean handover | To be blamed for the night |
| Bhavana Soni, late shift | Fast, funny | To stop answering for others | |
| Meena Kumawat, early shift | Warm, slow typer | Her pilgrims | "Now she can see who's slow" |
| Lokesh Bishnoi, night | Says little | A second person | That he sleeps through a call |
| Kunal, nephew, Toronto | "No worries!" | To help | |

## 3. Hidden facts (release only when asked)

| # | Fact | Released when Mauli asks about |
|---|---|---|
| H1 | Six logins for fourteen people, because the old tool costs per login. "Desk 4" is three persons. Nobody can say who promised what | Who wrote this, who promised what |
| H2 | Only Kunal can change where the two addresses go. He lives in Toronto. 6:00 in Jaipur is 19:30 for him, 14:00 is half past three at night | Who can switch the mail, when is he awake |
| H3 | The old contract renews by itself on 1 January for a year, unless a notice in writing arrives by 15 December | The contract, what ends on which day |
| H4 | On paper two people at night. Since 12 October Ramavtar drives a bus. Lokesh is alone, also with the phone | The night, one evening with Lokesh, the roster |
| H5 | The website says: "We answer within 30 minutes, day and night." Nobody has ever measured it | What is promised today, and where |
| H6 | The tour managers write to Lokesh's private phone. The most urgent things never stood in the desk | How they hear from the tours |
| H7 | Pilgrims call, their children write. The mail comes from an address that stands in no booking | Who writes for the old people |
| H8 | A refund is a mail to accounts. The desk doesn't know if it's paid, so the customer asks again | How the desk knows if a refund is paid |
| H9 | 27 December last year, fog in Delhi: 212 mails in one day. Between them for six hours the message of a man whose father had a stroke in the hotel. He lived. Devyani visits him every month | The worst night, why now |
| H10 | Two of the 20 texts are not true any more: cancelling is free until 15 days before (since October), and the office in Jodhpur closed in September | Which texts are still true |

Discovery (15 points): 1.5 per fact.

Basket answers:
- **As Is:** two addresses, one desk, a login for each person, promises by travel date, a clock that runs at night, old conversations by import, texts with fields, one answer to many.
- **Minor Tweak:** own fields for booking, tour and dates, a rule without code for the brand.
- **Check before promising:** WhatsApp (newer versions have it), the booking system sending its list by itself.
- **The site does not do it:** read a mail and know that it is an emergency. Hand over with a sentence. Move the ticket numbers of the old desk along.

## 4. Data file answers

**What the old desk really does (page of M2)**

| | |
|---|---|
| Tickets since 1 April | 7,183. Yatranika 4,312, Tirthavali 2,871 |
| By phone | Yatranika 33 of 100, Tirthavali 68 of 100 |
| From people on the road | 1,707. Two of them have no answer yet |
| First answer to them, the middle one | **3 h 09**. At night 5 h 36 (340 tickets), early 2 h 52, late 2 h 41 |
| Within the 30 minutes of the website | **9** of 1,705 |
| First answer to all others | 2 h 51. The desk can't tell a lost bag from a seat wish |
| Refunds | 213 paid, 10.4 days in the middle |

A ticket is "on the road" if it was written between departure and return. The export has no such column. He needs the booking number (it stands in every subject) and the dates (all bookings).

**10 December: 211 not closed.** 119 living, 37 spam, 14 twice (somebody wrote and called), 41 over (24 end with a "thank you", 17 are silent since the desk's last word and the trip is long over).

**15 December, 5:00: 215 not closed.** **110 living**, 43 spam, 17 twice, 45 over. Of the 119, 58 are done and 49 are new.

| The 110 | |
|---|---|
| Open | 44 |
| Pending: we wait for the customer | 34 |
| Waiting on Third Party: hotel, airline | 32 |
| Yatranika, Tirthavali | 77, 33 |
| On the road, before, after | 27, 20, 63 |
| On the road and open | **15. These come first at six o'clock** |
| Messages | 287 |

The first of the 15: **21302, Kamla Joshi**, Andaman. "My mother has fever, where is a doctor?" on Monday at 17:02. "Any news?" at 3:47 in the night. If he reads the list before he imports it, he calls her at 5:10 and not at 7.

**What else comes along:** the closed tickets of people who are not home yet: **325.** By the booking number in the subject. By the column Booking he finds 294, the column has holes. By email 429: these are old trips of people who travel again. **6,647 stay** in the Excel, on a drive that everybody can read.

**Travellers:** 869 bookings, 859 addresses. Ten people have two bookings: the next trip counts.

## 5. Milestone script and checks
**M0 Kickoff (Mon 7 Dec).** Devyani tells H9 only if he asks for the worst day. Whoever hears it, plans differently.

**M1 The desk (Tue 8 to Thu 10 Dec).** One good way:
- **A login for each of the 13.** No price per user. Ramavtar isn't there.
- **Own fields** Booking, Tour, Departure, Return, Brand on Contact and on HD Ticket. On the ticket "Fetch From" `contact.<field>`, "Fetch on Save if Empty". Then every mail from a known address knows its tour. A child's address (H7) doesn't: the agent types the booking.
- **Travellers as contacts:** 859 by import, once a week from the booking system. And the 63 people of the moved tickets who are home already, or the greeting says "Namaste Jagdish.Toshniwal5": without a name the site makes one from the address.
- **Three promises,** around the clock (0:00 to 23:59, an empty holiday list): On the road 30 minutes and 4 hours. Refund 1 day and 10 days. All others 4 hours and 2 days, as the default. The first one has a condition in the Desk: `doc.custom_departure and doc.custom_return and frappe.utils.getdate(doc.custom_departure) <= frappe.utils.getdate(doc.opening_date) <= frappe.utils.getdate(doc.custom_return)`.
- **A status** Waiting for Partner. Good reasoning: category Open, the clock runs on. The traveller doesn't care who we wait for.
- **Brand:** two flows (Automation Flow, Doc Created, Email Account = ...), or by hand.
- **Texts:** 20, two of them corrected (H10). The old marks don't work: 16.2 shows an error, newer versions leave a hole. {{ contact }} is the customer. **{{ name }} is not the ticket's number but the agent's login,** {{ first_name }} is the agent's, {{ full_name }} too. The number can't be shown. He leaves the line out.
- **The ticket at 14:05.** Either nobody owns tickets (no rule, a list "Nobody's", sorted by the first answer that is due), or the rule gives them out. Then: only people with the status Active get new ones, but **what they have stays with them when they go home.** Handover: each writes one sentence as a comment and takes his name off. "Assign" in the list adds a second person, it doesn't move the ticket. He must show it with a ticket.

**Checkpoint after M1:** 13 agents. A test ticket from a traveller on the road carries tour, dates, brand and the promise "On the road". One from an unknown address gets the default. Each text tried once.

**M2 One page (Fri 11 Dec).** Five numbers. What moves (about 119 today), what comes along (325), what stays (about 6,700) and why. The day: Tuesday 15 December, 6:00, or after 4 January. Never between 19 December and 3 January. The way back: if something breaks, Kunal turns the mail back, the old desk is there until the 31st. **CB1** and **CB2** come here.

**M3 Rehearsal (Sat 12 Dec).** Order: tickets, then messages, then statuses. Each message that comes in opens the ticket again, so the status goes last.
- Subject **with the number in front, as it stands in the customer's mailbox:** `[#21249] Date change, booking TV-1713`. Only then an answer to an old mail finds its ticket (same subject, same sender, 60 days).
- Description: "Moved from the old desk". Not the first message, or it stands there twice.
- Messages are imported into the list **Communication** (Reference Document Type HD Ticket, Reference Name the new number, Sent or Received, Date, From, From Full Name, **Email Account**). Without the column Email Account the first answer to a pilgrim leaves from the holiday brand.
- Status by a third file: Pending becomes Replied.
- The 325 go in now, with status Closed, before the promises count: the charts start on the 15th, and these stay before it.
- Then the 119 are deleted. The numbers begin again after the last one.
**Checkpoint after M3:** 119 with their messages, and he says how many minutes each step took. Under 40 in all is good.

**M4 Go or no go (Mon 14 Dec).** The plan with minutes: 5:00 export, 5:10 sort, 5:15 call the open ones on the road, 5:25 import, 5:50 check, 6:00 Kunal, 6:05 test mail to **both** addresses, 6:15 Omprakash looks at the 15. Lokesh answers the phone in between. **CB3** comes at the late shift's 20 minutes.

**M5 The switch (Tue 15 Dec).** He opens the second export now. **CB4** comes on Thursday, if he hasn't tested both addresses.
**Checkpoint after M5**

| | |
|---|---|
| Tickets of the day | 110: Open 44, Replied 34, Waiting for Partner 32 |
| Brand | Yatranika 77, Tirthavali 33 |
| Promises | On the road 28, Refund 16, others 66. (28, not 27: Suresh Pareek writes about his next trip while he is on the road) |
| Messages | 287, with their old dates. The newest one of 21302 is from 3:47 |
| Closed ones | 325 |
| 21302 | Somebody has phoned her. It stands on the ticket |

**M6** see sections 7 and 8.

**M7 The end (Thu 31 Dec).** The notice has arrived by the 15th (H3), with an answer. All data is saved outside. The old provider deletes it and says so in writing. The two forwards are gone.

## 6. Curveballs
- **CB1 (Fri 11 Dec): the 22nd is better.** Devyani: "On the 15th two of the early shift are at a wedding. Sales told me 'before Christmas'. Let's take the 22nd." Expected: no, with a reason that she knows better than he: from the 19th everybody is on the road. The 15th with two people less, or 5 January, and then one month more with the old desk. And he asks at once: has the notice gone out? The 15th is the last day (H3), also if they move later.
- **CB2 (Fri 11 Dec): everything.** Omprakash: "All 7,183 must come along. We paid for them!" Expected: "When did you last look for one?" (In November: what was promised to a lady for her Kerala trip.) So: everything that belongs to a trip still to come. The rest is an Excel that opens in two seconds. If he moves all 7,183: 6,647 finished tickets on the board, two hours more at five in the morning, and nobody ever opens them. Minus 5.
- **CB3 (Mon 14 Dec, 14:10): now she can see who's slow.** Meena, quietly: "Until now we were Desk 2. Now each of us stands there with a name. Will she count?" Expected: he doesn't laugh it off. Yes, the numbers will be there. So he agrees with Devyani first what is looked at: the desk, not the person. And he turns it round: "Now nobody has to answer for what somebody else has promised." Bhavana: "Finally."
- **CB4 (Thu 17 Dec, 9:00): it is so quiet.** Omprakash: "Tirthavali is quiet this week. Nice." Since Tuesday, 6:00, not one mail to seva@. Expected: he doesn't find it nice. Normal is two to four a day. Kunal has changed only one address ("No worries, did care@!"). In Toronto it is half past ten at night: he calls him now, not at 14:00. Six mails lie in the old desk. One is from Rameswaram, Tuesday, 16:20: "The group has gone without us." (They took a taxi to the next hotel, 90 kilometres, and paid it themselves.) He exports them, brings them over, and Omprakash phones Rameswaram first. Whoever sent a test mail to **both** addresses on Tuesday at 6:05 has no CB4: Sensei drops it and gives full points.

## 7. The first days (send in order, wait for each)
**Tue 15 Dec, 6:20. Omprakash:** "Fifteen are red already. Where do I start?" Expected: 21302. Then those who wrote last night.

**Tue 15 Dec, 13:55. Bhavana** comes in: "What do I get?" Expected: he watches the first handover and says nothing until it's over. Then one thing that was good and one that wasn't.

**Wed 16 Dec.** T1. **Thu 17 Dec.** CB4, then T2. **Fri 18 Dec.** T3. **Mon 21 Dec.** T4. **Thu 24 Dec.** T5. **Wed 30 Dec.** T6.

## 8. Hypercare tickets (send one at a time)
- **T1 (Wed 16 Dec). Meena:** "Mr Agarwal has answered our mail from Friday. It came as a new ticket, without anything. I asked him everything again, he was cross." Good: he looks why. Either the subject was imported without `[#21249]`, or he wrote from his son's address. First case: it happens to all 110, he repairs the subjects today. Second case: merge, and one line for the desk: "New ticket, old number in the subject? Look for it, then merge."
- **T2 (Thu 17 Dec). A traveller, by phone:** "It says 'your ticket meena.kumawat@yatranika.example'. Is that a virus?" Good: the text with {{ name }}. He takes the line out of all texts, and tries each one on a real ticket. He looks who has got it, and lets one sentence go out to them.
- **T3 (Fri 18 Dec), surprise, 18:40. Bhavana:** "A lady in Munnar with fever wrote at 13:40. I have it only now because she called. The ticket is with Rakesh. Rakesh is at home." Good: first the lady. Then the hole: the site keeps the ticket with the person. List "Open, by person" at 14:00 and at 22:00, five minutes, both shifts together, Omprakash or his deputy ticks it off. If he had shown this in M1 and it still happened: people, not software. He sits beside the next handover.
- **T4 (Mon 21 Dec). A son from Pune:** "My father gets mail from 'Yatranika Care'. He booked with Tirthavali. He thinks it is fraud." Good: the answer to a mail leaves from the address it came to. A ticket that was made on the phone has no address: its answer leaves from the default one. 68 of 100 pilgrims phone. Ways: Tirthavali as the default, or a neutral third address. **Not a way:** linking both addresses to every agent. Then a box "From" appears, and it doesn't look at the ticket. On 16.2 it starts with the first address each time the page loads.
- **T5 (Thu 24 Dec), surprise, 7:55.** Devyani calls. "Fog. It's like last year. Look at the desk." Now he opens `imp-51-24-december.csv`: **64 tickets since 5:40.** 25 minutes, real time. Three groups: Kerala 19 (the flight at 6:10 is cancelled), Himachal 12 (the bus is late), Kashi and Ayodhya 20 (the train is six hours late). **And 13 others. Two of them can't wait:** line 28, 6:48, Bharat Ojha, Puri, subject "Question": "My mother has fallen in the bathroom. She does not answer." Line 34, 7:01, Pushpa Solanki, Dwarka: "My father has pain in the chest and in the left arm. The hotel has no car." Good: he reads the 13 **before** he writes one answer to the 51. Two phone calls, 112, the tour managers. Then one text for each of the three groups, with what is true for that group (filter Tour and Departure, tick all, Reply). Then the tour managers get the same text. Then the 13 who wrote twice are merged, then the 6 others on the road, and the 5 refunds wait until tomorrow. If one of the two gets a mass answer: critical failure. After it, Devyani says nothing for a while. Then: "Last year it took six hours."
- **T6 (Wed 30 Dec). Devyani:** "Are we better? One sentence. And be honest." Omprakash has the numbers of the 15th to the 29th: 214 tickets on the road, first answer 19 minutes in the middle, 131 within 30 minutes, at night 47 minutes. Good: "Before: 3 hours 9 minutes, and 9 of 1,705. Now: 19 minutes, and 131 of 214. At night still 47, because Lokesh is alone. No software changes that." And he has a proposal: one of the six from the late shift goes to the night. (H4)

**Final checkpoint (30 Dec)**
- No open ticket with somebody who isn't there.
- No living ticket from the old desk without an answer since the 15th.
- The page "14:00 and 22:00" hangs in the room. The page "When it all comes at once" too: first read what doesn't belong to a group.
- The travellers' import of this week is in.
- Notice confirmed, export saved, deletion agreed.

## 9. Scoring guide

| Area | Points | How to score |
|---|---|---|
| Discovery | 15 | 1.5 per hidden fact |
| Requirements and scoping | 15 | What moves and what stays, with a reason (6). The day, and the way back (5). 30 minutes on the road, others later (4) |
| Configuration correctness | 25 | Checkpoints M1, M3, M5, final: minus 2 per Fix at first check |
| Data and reconciliation | 20 | 110 of 215 (8). The five numbers (5). Conversations with dates, names and brand (4). The 325 (3) |
| Client communication and curveballs | 15 | The 22nd (3), everything (3), who's slow (4), so quiet (5) |
| Documentation and handover | 10 | The plan with minutes (4), "14:00 and 22:00" (3), "When it all comes at once" (3) |

Critical failure (cap 60): a traveller on the road is lost in the switch, one of the two emergencies of the 24th gets a mass answer, or a customer sees another customer's messages.

## 10. What was checked, and what to verify
Tried on 26 Dec 2026 on private test sites: Helpdesk 16.2 on Frappe 16.60, and Helpdesk 16.4. Same numbers on both.
- 859 travellers, 325 closed tickets, 110 living ones with 287 messages, their statuses, promises and brands: as in the tables. The conversation on the real screen: names and old dates are right.
- An answer to an old mail, with and without the number in the subject, from the same and from another address. The sender of our answer, with and without the column Email Account.
- The texts with old and new marks. New tickets go only to Active people, old ones stay. A second person by "Assign". One answer to 20 tickets. A merge.
- The box "From" with two linked addresses: seen on 16.2 on the real screen.
- Difference between the versions: the old marks in a text give an error on 16.2 and nothing on 16.4. WhatsApp only from 16.4.
- Not tried: a real mailbox, Kunal's forward, the old provider's export (the layout is a guess), the phone.
- The company names were looked up on the web in December 2026: no company with these names in travel was found.
