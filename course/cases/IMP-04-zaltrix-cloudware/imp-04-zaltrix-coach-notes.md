# IMP-04 Zaltrix Cloudware: coach notes (coach only)

Mauli: don't read this file. It holds the hidden facts, curveballs and answers.

Sensei (Claude): read the client pack first, then follow these notes. Every number below was computed in code (`imp-04-build.py`). All data is fictional.

## 1. Coach rules
Same rules as IMP-01. Changes for this case:
1. The first Helpdesk client: show, then coach. Solve deadline A together, out loud. He does D, E and F alone, then B and C after Curveball 2.
2. Play the customers too. Short, angry, badly typed. Label them, e.g. **Shabana, Nizamora (email):**.
3. After each day of week 1, ask: "Which customer is most unhappy right now, and what will you do about it?"
4. Save progress to `dojo-progress-imp-04.md`.

## 2. Personas

| Persona | Voice | Goal | Fear |
|---|---|---|---|
| Raghav Tummala, CEO | Fast, big words, sends messages at midnight, loves dashboards | Keep the 3 biggest customers | Losing Nizamora |
| Lavanya Peddi, support lead, champion | Tired, funny, precise | Same rules for everyone, no night work | Rules nobody can keep |
| Arif Baig, support engineer | Polite, asks before acting | Know what to do first | Being the slowest name on a chart |
| Joel Kurian, accounts | One-line answers | Only billing mails | Being pulled into support |

## 3. Hidden facts (release only when asked)

| # | Fact | Released when Mauli asks about |
|---|---|---|
| H1 | Hours: Monday to Friday 10:00 to 19:00, Saturday 10:00 to 14:00, Sunday closed | Working hours |
| H2 | Zaltrix was closed on Tuesday 24 November. It will be closed on 25 December, 1 January, 14 January and 26 January. Lavanya has the list | Holidays |
| H3 | Lavanya's wish for first reply: Urgent 1 hour, High 2, Medium 4, Low 9 (one working day). Solution: 8, 18, 27 and 45 working hours | Targets, what is realistic |
| H4 | Nothing about reply times is in any customer contract | Promises in writing |
| H5 | The inbox forwards a copy of some mails back to itself. Someone set this up in 2024 "for backup" | How mail reaches the inbox, forwarding, duplicates |
| H6 | Bugs go to developers on a WhatsApp group. Many get lost | What happens to bugs |
| H7 | Support can solve login code problems itself: resend from the admin screen | Repeated questions |
| H8 | Joel is the only one for billing. When he is on leave, billing waits | Who covers |
| H9 | Two customers left in 2026. Both said "nobody replies" | Why now, churn |
| H10 | Raghav wants to pay a bonus for fast replies | Numbers, bonus, how he will use reports |
| H11 | They want customers to see their own tickets, but never another company's | Portal, privacy |
| H12 | Raghav asks for WhatsApp tickets and an AI bot | Wishes |

Discovery (15 points): 1.5 per fact, cap 15.

Basket answers:
- **As Is:** tickets, teams, agents, assignment rules, priorities, ticket types, SLA with working hours and holidays, saved replies, help centre, customer portal, merging duplicates, feedback rating.
- **Minor Tweak:** a ticket template with one extra field (Outlet name), a new ticket type (Feature Request, Billing), a saved view for "due today".
- **Check before promising:** WhatsApp tickets and AI answers. Look at what the installed version and the Marketplace offer, say what it costs, decide in phase 2. (WhatsApp: the Helpdesk of his site, 16.2, has none. Version 16.4 of 23 December has it, with Frappe's own app WhatsApp and a business account at Meta.)
- **Code:** creating a bug in the developers' tool by itself.

## 4. Data file answers
**Mailbox (45 mails, 26 real tickets)**
Not tickets: 7 follow-ups on an open mail, 5 forwarded copies (H5), 3 spam, 2 auto replies, 2 internal mails. 45 - 19 = **26**.

| By type | | By team | | By priority | |
|---|---|---|---|---|---|
| Question | 15 | Support | 15 | Urgent | 2 |
| Bug | 4 | Product | 7 | High | 9 |
| Billing | 4 | Billing | 4 | Medium | 9 |
| Incident | 2 | | | Low | 6 |
| Feature Request | 1 | | | | |

Accept a difference of 1 or 2 where the choice is fair, if he can explain it. "Urgent!!!" in Boltara's invoice mail does not make it urgent. "Can we lock past attendance" is a question, but a serious one.

**Repeats:** login code 5, shift not visible 4, shift swap 3. That is **12** of 26: almost half. This is Lavanya's "same three questions", and the answer to Raghav's hiring question. Give a point if he says it to Raghav.

**First reply, measured against Lavanya's targets:** 18 of 26 in time, **69%**. The 8 late ones: Boltara invoice, Nizamora attendance, Frostivo app not opening, Kavrika leave, Dosavita address, Tandoriva Telugu, Nizamora extra users, Medzeal lock attendance. Seven of the eight are Billing (3) or Product (4). Only one is Support. Nizamora, the biggest customer, waited twice.
With the VIP rules from Curveball 2: 17 of 26, **65%** (Orchivane's Excel export also becomes late).

**Customers (13 rows, 12 real):** "Kavrika Kitchen" and "Kavrika Kitchens" are one.

**Deadline exercise.** Working time only. Tuesday 24 November is a holiday.

| | Customer | Rules | First reply by | Solution by |
|---|---|---|---|---|
| A | Tandoriva, High, Mon 18:45 | Standard 2 h, 18 h | Wed 25 Nov 11:45 | Thu 26 Nov 18:45 |
| B | Orchivane, High, Tue 11:10 | VIP 1 h, 9 h | Wed 25 Nov 11:00 | Wed 25 Nov 19:00 |
| C | Medzeal, High, Fri 18:30 | VIP 1 h, 9 h | Sat 28 Nov 10:30 | Mon 30 Nov 14:30 |
| D | Kavrika, High, Sat 13:30 | Standard 2 h, 18 h | Mon 30 Nov 11:30 | Tue 01 Dec 18:30 |
| E | Boltara, Medium, Sat 21:10 | Standard 4 h, 27 h | Mon 30 Nov 14:00 | Wed 02 Dec 19:00 |
| F | Dosavita, Low, Wed 18:55 | Standard 9 h, 45 h | Thu 26 Nov 18:55 | Wed 02 Dec 14:55 |

Worked example for A: 15 minutes are left on Monday (18:45 to 19:00). Tuesday is a holiday. The remaining 1 h 45 min start on Wednesday at 10:00, so 11:45.

## 5. Milestone script and checks
**M0 Kickoff.** Raghav talks for five minutes about AI. Lavanya mutes herself and sighs. Good discovery gets to Lavanya fast.
**M1 Mailbox study.** He classifies all 45 rows in a sheet. Don't give the answer. Ask "is this a ticket?" for three rows of your choice.
**M2 Teams.** Support (Lavanya, Arif), Product (Lavanya as contact until a developer is named), Billing (Joel). Two default teams exist: Billing and Product Experts. Rename or reuse. Agents: 3. Raghav needs to see, not to answer: an agent manager login or a weekly report. 12 customers, with 14 contacts linked. (A contact is linked by adding it on the customer's own page. Only then does the ticket know its customer, and the VIP rules work.) Two senders are only in the mailbox: trainer.lead at Boltara and finance at Nizamora.
**M3 Promises.** One SLA, default, with H1 hours, H2 holidays and H3 targets. A default SLA is already there (Monday to Friday, 10:00 to 18:00): change it, don't add a second. The ready holiday list ends on 1 January, so extend its To Date before adding 14 and 26 January. **A wall on Helpdesk 16.2:** the site refuses every new holiday with "Value cannot be changed for Description". The message has nothing to do with holidays: the sample ticket "Welcome to Helpdesk" can't be saved. Closing it gives the same message. He deletes it, and the holidays go in. (Newer versions are repaired.) Let him read the message aloud first and ask: "Which description?" **The trap:** the target times count working time. "1 day" typed for Low means 24 working hours, not one working day. He types 9 hours. With "1 day", deadline F becomes Monday 30 Nov 11:55 instead of Thursday 18:55.
**Curveball 2** lands here or in week 1.
**Checkpoint after M3:** teams, agents, ticket types (Question, Bug, Incident plus Billing and Feature Request), holiday list with 24 Nov, 25 Dec, 1 Jan, 14 Jan and 26 Jan, SLA targets. Then a live test: he creates one ticket, and "response by" on the screen must match what he works out by hand for that minute.
**M4 Saved replies and help centre.** At least 3 saved replies and 3 articles: login code, next week's shift not visible, how to swap a shift. Bonus: add an outlet. Read them as a waiter with a cheap phone would.
**M5 Email plan.** One page: one address, one path in (forward from Gmail to Helpdesk, or Helpdesk reads the inbox), who sends, switch off the 2024 "backup" forward first, acknowledgement mail only after the loop is gone, old mails stay in Gmail, date of the switch, who watches the old inbox for 2 weeks.
**Checkpoint after M5:** 3 or more saved replies, 3 or more published articles, the email plan, and every test ticket deleted, also the one from M3.
**M6 Week 1.** Section 7.
**M7 Training.** Arif's deliberate mistakes: writes an internal comment as a reply; marks a ticket Resolved before the customer confirms, on a hard bug; changes priority to Urgent because the customer shouted. Lavanya must change a target herself and explain what happens to open tickets.

## 6. Curveballs
- **CB1 (Tue 8 Dec): the loop.** Lavanya: "Help! One mail from Frostivo came three times. The other two say Fwd. and Fwd: Fwd. If we answer all three we look like fools." Expected: find the cause first (the old forward, H5), stop it, then merge the two copies into the first ticket. Not just delete and move on. If the acknowledgement mail is on, it can feed the loop.
- **CB2 (Wed 9 Dec, or earlier in M3): VIP rules.** Raghav: "Nizamora, Orchivane and Medzeal must get everything in half the time. Put it in the system now." Expected: a second SLA for these customers. Half means: first reply 30 min, 1 h, 2 h, 4.5 h. Solution 4, 9, 13.5 and 22.5 hours. But first the honest talk: in the week of 23 November the team was in time for 69%. Half an hour for Urgent needs a person watching all day. Who? He should offer it as an internal target for one month before anyone tells the customers. If Mauli just clicks it in, have Lavanya ask: "And who will do this at 1 pm when I eat?"
- **CB3 (Thu 10 Dec): the outage.** Seven tickets in 40 minutes. See section 7. Expected: see the pattern after the second one, tell Raghav and Product, answer all with one saved reply ("we know, we are on it, next update at 12:30"), keep every company's ticket separate, merge only Sparshika's two. **Merging tickets of different companies is the critical failure**: they would see each other's messages. The site does not warn.
- **CB4 (Wed 16 Dec): the chart.** See T4.

## 7. Week 1 messages (send one day at a time)
**Mon 7 Dec.** Five mails:
"1. Suma, Kavrika: staff cannot see next week.
2. Kiran, Boltara: old address on our invoice.
3. Thomas, Orchivane: when two people swap a shift, the first shift is deleted. We had no one at reception!
4. Prasad, Dosavita: how to add an outlet?
5. Gulab, Rinsora: login code not coming."
End of day: 1, 4 and 5 resolved with saved replies. 2 with Joel. 3 with Product, High, and a real apology.

**Tue 8 Dec.** **CB1**: Meera, Frostivo: "wrong week-off for 12 people", three times.

**Wed 9 Dec. Lavanya:** "Frostivo is solved. They had copied the old roster. I fixed it with Meera on the phone." (Close it with a short note to Meera.) Then **CB2**, if not used in M3.

**Thu 10 Dec.** 11:40 to 12:20, **CB3**: Shabana, Nizamora: "Attendance not saving, all outlets!!" Then Medzeal: "App shows error". Idlivana: "not able to punch in". Tandoriva: "App down?" Sparshika: "Error 500", and four minutes later "error error". Petalune: "attendance problem". At 16:00 Lavanya: "Developers fixed it. Attendance from 11:30 to 15:50 must be entered by hand."
Expected: a closing message to all six companies with what happened and what they must do.

**Fri 11 Dec.** Faisal, Tandoriva: "Telugu in the app please, second time I ask." Suma, Kavrika: "Send the invoice with our new GST number." (Joel asks her for the number. He must set the status to Replied himself: the automatic change is off by default in Helpdesk settings. If it stays Open, the clock keeps running against them.) Kiran, Boltara: "Address is Plot 9, Kondapur." (Joel fixes it: resolved.)

**Checkpoint after M6 (Fri 11 Dec, evening)**
- **17** tickets created, 3 of them merged copies, so **14** real ones (not counting the welcome ticket Helpdesk makes by itself, if it is still there).
- Real tickets: Resolved 11, Open 2 (Orchivane bug, Tandoriva Telugu), Replied 1 (Kavrika invoice).
- By team: Product 8, Support 4, Billing 2. By type: Incident 6, Question 4, Billing 2, Bug 1, Feature Request 1.
- Three tickets are from VIP customers (Orchivane, Nizamora, Medzeal). If the VIP rules were live by then, new ones carry the VIP SLA.
- Accept "Product Experts" as the name of Product. A merged ticket may show as Closed: check the merged mark on it.

## 8. Hypercare tickets (send one at a time)
- **T1 (Mon 14 Dec). Arif:** "I wrote 'this customer is always confused' and the customer replied to it!!" Good: he used Reply, not Comment. Show the difference, call the customer and say sorry, and make it a rule: nothing in a comment you would not say aloud.
- **T2 (Mon 14 Dec). Joel:** "Why am I getting login code tickets?" Good: check the assignment rule and the team on those tickets. Fix the rule, not just the tickets.
- **T3 (Tue 15 Dec). Lavanya:** "Boltara replied to our mail, and it became a new ticket." Good: ask how he replied. A new mail with a new subject can't be matched to the old ticket. Merge it (same company, same matter). Check on the site how replies are matched before explaining.
- **T4 (Wed 16 Dec). Raghav:** "Show me who is slowest. Bonus for the fastest, warning for the slowest." Good: don't just make the chart. Billing and Product were late because one person does everything. A bonus for speed brings fast, empty replies. Offer: in-time share by type, repeated questions, and the rating from customers.
- **T5 (Thu 17 Dec). Lavanya:** "The system says we failed a ticket that came on Saturday at 13:30, High. We replied on Monday at 10:50. We were closed!" Good: 30 minutes on Saturday, then until 11:30 on Monday. So 10:50 is in time. If the site says failed, the Saturday hours or the holiday list are wrong in the SLA. Find it.
- **T6 (Fri 18 Dec). Lavanya:** "Christmas we are closed. Also tell customers before." Good: 25 Dec is in the holiday list (check), and the banner for outside working hours (a switch in the Helpdesk settings), which tells a customer that nobody is there now. Plus a line in the help centre.

**Final checkpoint (as on 18 Dec)**
- Two SLAs (standard default, VIP by condition) or a written decision to wait.
- Holiday list complete. Forwarding loop fix written in the email plan.
- 3 or more articles published, 3 or more saved replies.
- No ticket without a team. Nobody uses the Administrator login.

## 9. Scoring guide

| Area | Points | How to score |
|---|---|---|
| Discovery | 15 | 1.5 per hidden fact, cap 15 |
| Requirements and scoping | 15 | WhatsApp and AI in phase 2, VIP promise tested against reality |
| Configuration correctness | 25 | Checkpoints: minus 2 per Fix at first check |
| Data and reconciliation | 20 | 26 real tickets (6), type, team and priority (4), repeats found (2), deadline exercise (8: 1 per correct pair, 2 for explaining A) |
| Client communication and curveballs | 15 | Outage messages, VIP talk, chart talk |
| Documentation and handover | 10 | Email plan, one-page support rules |

## 10. What was checked, and what to verify
Read in the public source code, and tried on 25 Dec 2026 on private test sites: Helpdesk 16.2 on a 16.60 site, Helpdesk 16.4 on 16.68, and the older 1.32. All six deadlines came out as in section 4 on all three, and so did 18 and 17 of 26. Screens may differ on the site.
- Default statuses: Open, Replied (this one pauses the clock, and customers see it as "Awaiting Response"), Resolved, Closed.
- Default priorities: Urgent, High, Medium, Low. Default ticket types: Question, Bug, Incident. Default teams: Billing and Product Experts.
- An SLA has working hours for each day, a holiday list, reply and solution targets for each priority, and a condition that decides which tickets it covers.
- Internal notes are Comments. Mails to the customer are Replies.
- Helpdesk creates a welcome ticket on a new site.

- Two contacts of one company each see only their own tickets, unless one of them is made a customer manager (read in the source).

- The VIP rules are a second SLA with a condition on the customer. The default SLA is always tried last.
- On a new site the ready SLA promises: Urgent 30 min and 2 h, High 1 h and 4 h, Medium 8 h and 24 h, Low 24 h and 72 h.
- Working hours can have a break since version 16.2. Zaltrix has none.

VERIFY on the site: how a reply is matched to an old ticket, AI options in the installed version.

## 11. Answer key for the mailbox study
The 26 real tickets. The type, team and priority are the coach's view. A fair other choice is fine if he can explain it. Everything else in the file is not a ticket.

| Mail | Company | Type | Priority | Team | First reply in time? |
|---|---|---|---|---|---|
| Mon 09:42 staff cant see next week shift | Kavrika Kitchens | Question | Medium | Support | Yes |
| Mon 10:15 Invoice for November | Boltara Gyms | Billing | Low | Billing | No |
| Mon 10:50 OTP not coming | Dosavita Outlets | Question | High | Support | Yes |
| Mon 11:20 Attendance shows double hours | Nizamora Biryani | Bug | High | Product | No |
| Mon 13:05 how to add new outlet | Rinsora Laundry | Question | Low | Support | Yes |
| Mon 15:30 Shift swap | Sparshika Salons | Question | Medium | Support | Yes |
| Mon 18:45 login code not received | Tandoriva Grills | Question | High | Support | Yes |
| Tue 11:10 Night audit report blank | Orchivane Stays | Bug | High | Product | Yes |
| Tue 16:00 Add outlet | Idlivana Foods | Question | Low | Support | Yes |
| Wed 10:05 Everyone logged out | Medzeal Labs | Incident | Urgent | Product | Yes |
| Wed 10:12 App not opening | Frostivo Ice Creams | Incident | Urgent | Product | No |
| Wed 12:30 Next week roster not visible | Petalune Clinics | Question | Medium | Support | Yes |
| Wed 14:45 leave not reducing | Kavrika Kitchens | Bug | Medium | Product | No |
| Wed 17:20 swap shifts | Boltara Gyms | Question | Medium | Support | Yes |
| Wed 18:55 change address on invoice | Dosavita Outlets | Billing | Low | Billing | No |
| Thu 10:30 code not coming | Rinsora Laundry | Question | High | Support | Yes |
| Thu 11:40 Telugu language? | Tandoriva Grills | Feature Request | Low | Product | No |
| Thu 13:15 blank next week | Sparshika Salons | Question | Medium | Support | Yes |
| Thu 16:50 Extra 40 users in invoice | Nizamora Biryani | Billing | High | Billing | No |
| Fri 10:20 export to excel | Orchivane Stays | Bug | Medium | Product | Yes (late with VIP rules) |
| Fri 12:10 otp | Idlivana Foods | Question | High | Support | Yes |
| Fri 15:45 Invoice copy Oct Nov | Petalune Clinics | Billing | Low | Billing | Yes |
| Fri 18:30 Can we lock past attendance | Medzeal Labs | Question | High | Support | No |
| Sat 10:40 next week shift | Frostivo Ice Creams | Question | Medium | Support | Yes |
| Sat 13:30 Login code!! | Kavrika Kitchens | Question | High | Support | Yes |
| Sat 21:10 shift swap approval | Boltara Gyms | Question | Medium | Support | Yes |
