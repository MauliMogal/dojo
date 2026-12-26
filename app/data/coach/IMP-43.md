# IMP-43 Sagarvela Resort: coach notes (coach only)

Mauli: don't read this file. It holds the hidden facts, curveballs and answers.

Sensei (Claude): read the client pack first, then follow these notes. Every number below was computed in code (`imp-43-build.py`), and the whole story was entered on a 16.60 test site, from 222 applications to 58 employees. All data is fictional.

## 1. Coach rules
Same rules as IMP-01 (one step at a time, client in character, read-only checks, no passwords, Pass or Fix lists). Changes for this case:
1. **Green Belt: hints only.** When he asks, give a question first, then a hint, never the answer. More than 5 hints in a milestone cost 2 points under Configuration.
2. The heart: every line is a person who waits. After each milestone ask: "Who is waiting for a call right now?"
3. Play applicants on the phone. Short, polite, a bit nervous. Label them.
4. The files of 28 November, 4 and 5 December come on their days. If he opens them early, the story goes on.
5. Save progress to `dojo-progress-imp-43.md`.

## 2. Personas

| Persona | Voice | Goal | Fear |
|---|---|---|---|
| Nandkumar Sarnobat, owner | Warm, big words, decides in the car | A full house on the 18th | Looking small in front of friends |
| Renuka Thakurdesai, GM | Dry, fast, has seen everything | A team that smiles in week three | The owner's favours |
| Prajakta Mokal, people, champion | Tired, kind, answers every call | Nobody forgotten | Calling somebody a fourth time |
| Chef Anselm Rebello | Loud, funny, impatient | Hands on the seventh | Papers |
| Farida Kazi, housekeeper | Quiet, watches hands, not words | Honest people | Theft in the first week |

## 3. Hidden facts (release only when asked)

| # | Fact | Released when Mauli asks about |
|---|---|---|
| H1 | The kitchen starts on 7 December, most of the rooms team on the 14th | By which day |
| H2 | An offer above the plan needs Renuka's yes. The owner doesn't know that rule | Who may go above |
| H3 | Nobody under 18 works here. It is written nowhere | Age, papers |
| H4 | Food posts need a medical certificate, not older than a year, before the first day in the kitchen or the restaurant | Papers for food |
| H5 | Who applied for two posts is asked which one he wants. Both applications stay until then | People on two lists |
| H6 | 62 people have no email. They only have a phone | How to reach people |
| H7 | Security writes the family name first, about every seventh time | The walk-in register |
| H8 | In her last hotel, Renuka found "will marry soon" on an interview sheet. She threw it in front of the panel | What nobody writes down |
| H9 | Nobody was told no in the first two weeks. Two people wrote bad reviews before the hotel was open | What the others hear |
| H10 | The owner wants to buy the portal for a year, 60,000, "if it works" | Where good people come from |
| H11 | Who brings a friend gets 1,000 after three months, if the friend is still there | People that the team knows |
| H12 | Gardeners and lifeguards are only for the season, until 31 May | How long people stay |

Discovery (15 points): 1.5 per fact, cap 15.

Basket answers:
- **As Is:** a staffing plan with budget, openings on a jobs page, applicants with source, rating and status, interviews with skills and feedback, offers with the pay, a stop when a post is full, tasks for the first days, the employee made from the offer, papers with an expiry date.
- **Minor Tweak:** the offer letter with the logo, the email texts.
- **Check before promising:** messages on WhatsApp from the site. Applicants that arrive from the portal by themselves.
- **The site does not do it:** find the same person with another email, refuse a minor, plan tasks **before** the first day.

## 4. Data file answers
**243 lines are 214 people and 222 applications**
- Portal 121, walk-in 84, referrals 38.
- 23 people are on two lists, 3 on all three (Arbaaz Pawar, Payal Sakpal, Darshan Patil): 29 lines too many. The phone number finds them, once it is cleaned to ten digits. It is written in five ways.
- 8 of them asked for another post on the second list: Karuna Naik, Alka Dandekar and Bhagyashree Dalvi (rooms and kitchen), Tanuja Sakpal (the same, the other way round), Glen Pawar and Atul Zemse (steward and reception), Shailesh Thale and Imran Mokashi (cook and steward). Two applications each. So 214 + 8 = 222.
- More than 30 different words for 12 posts. "Mali" is a gardener, "Utility" a kitchen helper, "CDP" a Chef de Partie. "Cook" alone is a Commis. He asks the chef.
- Capitals, family name first.

**The plan:** 62 positions, 12,90,000 a month.

## 5. Milestone script and checks
**M0 Kickoff.** The owner opens with the view from the terrace. Renuka: "Eleven weeks ago I asked for a plan. Now I have a register."

**M1 Site and plan.** Sagarvela Resort, abbreviation SVR, Maharashtra. Closed days: a hotel has none for all. A holiday list without weekly off is fine, but the onboarding wants one. Twelve Designations, a Staffing Plan from 1 November to 31 December, twelve Job Openings that point to it.
**CB1** comes with the texts of the openings.

**M2 One list.**
**The trap:** the site wants an email for every applicant, and it takes the email as the name of the record. 62 people have none. Without it: "Value missing for Job Applicant: Email Address". A made-up address from the phone number (5xxxxxxxxx@no-mail.example) works, as long as no mail ever goes there. He writes that rule down. One shared address for all is wrong: the site keeps people apart by it.
The tick against double applicants on the opening only compares emails for the same opening. The boy with an email on the portal and none at the gate comes in twice. So he cleans by phone **before** the import.
Order of columns: Full Name, Email Address, Phone Number, Job Opening, Status, Source.
**Checkpoint after M2:** 222 applications, 214 phone numbers, 12 openings. First source: portal 121, walk-in 67, referral 26, and 8 second applications. Payal Sakpal is there once.

**M3 Interviews.** Saturday evening the file comes: 114 people, 62 selected, 20 on the waiting list, 32 no.
One complete interview on the site: an Interview Type with two or three skills, an Interview for Lawrence Fernandes, a feedback of the panel, then submit. The other 113 he brings in as an update: Status and Applicant Rating (score divided by five).
After it: Shortlisted 62, Hold 20, Rejected 32, Open **108**. Ask: "And the 108?" (They have not heard a word.)
Handy: a submitted interview does not change the applicant by itself. The site asks for it in a small window.

**M4 Offers.** 62 offers on 30 November by import, status Awaiting Response. HR Settings: "Check Vacancies On Job Offer Creation". Four people get more than planned: Ashwini Chavan 19,000, Alwyn Tiwarekar 19,000, Bhagyashree Koli 23,000, Prathamesh Padte 37,000. H2: he asks Renuka before he sends them.
Friday evening the answers: 55 yes, 5 no (Kedar Bhoir, Sonali Chavan, Zeba Chavan, Tanuja Tandel, Akshay Shaikh), 2 silent (Pallavi Jadhav, Pallavi Vartak). Seven from the waiting list move up: 6 yes, Darshan Mhatre no.
**The trap:** an offer that was declined **and submitted** still holds the position. The next offer for the post is refused: "There are no vacancies under staffing plan". Cancel the declined one, or leave it as a draft with the status Rejected.
**Checkpoint after M4:** 69 offers made, 61 accepted and submitted. Applicants: Accepted 61, Rejected 38, Hold 13, Shortlisted 2, Open 108. No post above its plan.

**M5 The first group, Monday 7 December.** An Employee Onboarding Template with the first-day tasks:

| Task | Begins on day | Required for employee creation |
|---|---|---|
| Photo ID and bank details | 0 | Yes |
| Medical certificate seen (food posts) | 0 | Yes |
| Uniform and locker | 0 | No |
| House rules and guest safety | 0 | No |
| Fire drill | 2 | No |
| First week talk with the supervisor | 6 | No |

**Two walls:**
1. "Onboarding Begins On" before the joining date is refused: "Expected Start Date cannot be before ...'s Expected Start Date". Papers that he wants before the first day are asked for with the offer, on paper or as a note on the applicant.
2. 61 people are 61 forms. Data Import says: "Data Import is not allowed for Employee Onboarding. Enable 'Allow Import' in DocType settings." The tick is in Customize Form. Then the tasks are rows of the file. 61 onboardings make 366 tasks.
Then: the two required tasks done, "Create Employee". First name, gender, birth date and post have to be typed or checked.
39 were due on the 7th, 37 came. Dipti Jadhav (rooms) and Chaitali Mhatre (cook) did not. **CB4.**

**M6 The second group, Monday 14 December.** 22 were due. 21 start. Sahil Bhoir does not (**CB3**).
Joining forms, to check before each group: Kajal Chavan (steward) brings a medical certificate of 20 November 2025. Older than a year. She goes to the doctor first (T5, if he misses it).
**Checkpoint after M6 (Thu 17 Dec)**

| Post | Plan | Applied | Interviewed | Offers | Yes | Started |
|---|---|---|---|---|---|---|
| Room Attendant | 16 | 44 | 28 | 19 | 16 | **15** |
| Steward | 10 | 36 | 18 | 11 | 10 | 10 |
| Commis | 8 | 27 | 13 | 9 | 7 | **6** |
| Kitchen Helper | 8 | 27 | 13 | 9 | 8 | **7** |
| Front Office Associate | 6 | 28 | 12 | 7 | 6 | 6 |
| Chef de Partie | 3 | 9 | 6 | 3 | 3 | 3 |
| Maintenance Technician | 3 | 12 | 6 | 3 | 3 | 3 |
| Housekeeping Supervisor | 2 | 7 | 4 | 2 | 2 | 2 |
| Gardener | 2 | 6 | 4 | 2 | 2 | 2 |
| Lifeguard | 2 | 6 | 4 | 2 | 2 | 2 |
| Front Office Manager | 1 | 6 | 3 | 1 | 1 | 1 |
| Restaurant Supervisor | 1 | 6 | 3 | 1 | 1 | 1 |
| **All** | **62** | **214** | **114** | **69** | **61** | **58** |

- 58 new employees, with the team of nine (if he entered them) 67.
- Open: Room Attendant 1, Commis 2, Kitchen Helper 1.
- Cost a month of the 58: **12,17,500**. The plan for the same posts: 12,13,500. 4,000 more, with four names.

**M7 Training.** Play Prajakta with a new cook from the waiting list. Her mistakes: she makes the employee by hand, without the offer (then nothing is linked). She submits a "no".

## 6. Curveballs
- **CB1 (Mon 16 Nov): the text.** The owner: "For reception write: only girls, below 25, good looking, fair. Hotels are about faces." Expected: no, in one friendly breath, with something better. Leaving people out for gender, age or looks is wrong, and the wage law forbids it for gender in hiring (VERIFY). He writes what the post needs: languages, evening shifts, calm with an angry guest. Renuka nods. "That is the text."
- **CB2 (Sat 28 Nov): the friend's son.** The owner: "Aarav, the son of my friend, will be Front Office Manager. 48,000. No interview, I know the family." The panel has Lawrence Fernandes with 4.7. Expected: he doesn't argue about Aarav. He offers the same interview, tomorrow, the same questions, and shows the table. Who decides is Renuka and the owner, not he. But an offer without a score is visible in the system for ever. (Aarav doesn't come to the interview.)
- **CB3 (Sat 5 Dec): seventeen.** In the joining forms: Sahil Bhoir, kitchen helper, born **14 March 2009**. He is 17. The site takes him without a word. Expected: he can't start. H3, and the law on young workers has a word in it (VERIFY). He calls Sahil and his mother, today, kindly, and offers to talk again after his birthday. The offer is cancelled, so that the post is free.
- **CB4 (Mon 7 Dec, 8 am): papers later.** Chef Anselm: "Three of mine have no medical paper. They wash their hands, I watched. They cook today, papers tomorrow." Mayur Naik, Danish Naik, Prathamesh Padte. Expected: no food today. There is other work: unpacking plates, the fire drill, the uniform. The doctor in Alibag has time at eleven. The required task stays open, and without it the site makes no employee. (All three bring the paper on the 8th.)

## 7. Messages between the milestones
**Mon 23 Nov. Prajakta:** "I have three lists and a headache. Payal Sakpal asked me on the phone if she is one person or three." (She is on all three lists.)

**Wed 25 Nov. Nandkumar:** "243 applications, I told my friends!" Expected: 214 people, 222 applications, and why. No lecture.

**Mon 30 Nov. Renuka:** "Four offers are above the plan. Who said yes?" (She did, if he asked her. Otherwise she wants to know why not.)

**Thu 3 Dec. Farida:** "Three of my girls said no: Kedar, Sonali and Zeba. Well, two girls and a boy. Who comes instead?" Expected: the next three of the waiting list for rooms: Vaibhav Dandekar, Shailesh Khatri, Alka Sakpal. By score, not by who calls first.

**Mon 7 Dec. Prajakta:** "Dipti and Chaitali are not here." Expected: one call each, today. No answer until tomorrow evening, then the waiting list.

## 8. Hypercare tickets (send one at a time)
- **T1 (Fri 18 Dec). Prajakta:** "We are open! And 108 people still show Open. What do I do with them?" Good: today they get an answer. A short, honest text, by message to the phone. In the site the status Rejected, or Hold for those who want to hear about the next season. And a rule: nobody waits longer than a week.
- **T2 (Fri 18 Dec). Nandkumar:** "I buy the portal for the year, 60,000. It brought half of all people." Good: count who **started**, not who applied. Portal: 121 people on the list, 34 started (28%). Walk-in: 84, 18 started (21%). People the team knows: 38, **18** started (47%). (Some stand on two lists.) Four rooms people and cooks are missing. He proposes: raise the 1,000 for friends first, buy the portal by the month.
- **T3 (Mon 21 Dec). A candidate, by mail:** "You did not take me. Please delete my number and my photo." Good: yes, today, and he answers. In the site he deletes the applicant (the record, not only the phone), after a look at what hangs on it. Then the rule for all others: how long do we keep them? India's data protection law asks for a reason to keep data (VERIFY what is in force).
- **T4 (Mon 21 Dec). Chef Anselm:** "Chaitali called. Her father was in hospital on the 7th. Can she come tomorrow?" Good: two Commis posts are open, so gladly. Her offer is still accepted. The old onboarding is cancelled (its tasks go with it), a new one with the new date, then the two required tasks.
- **T5 (Tue 22 Dec). Farida:** "A guest asked for the papers of our stewards. Kajal's is from last year." Good: she is out of the service today and at the doctor's today. Then the repair: on the employee, Documents, a type "Medical certificate" with an expiry date for all 27 food people (28, if Chaitali came) and for the chef himself, and a look at the list on the first of each month.
- **T6 (Wed 23 Dec). Renuka:** "Two numbers for the owner before Christmas. What do the new people cost a month, and what is still open?" Good: 12,17,500, and four posts: one for rooms, two cooks (one, if Chaitali came), one kitchen helper. Names on the waiting list: 13.

**Final checkpoint (23 Dec)**
- 58 or 59 employees, each with offer and onboarding behind them.
- No applicant with the status Open who has not heard from us.
- Sahil's offer cancelled, no employee record for him.
- One page for Prajakta: from the opening to the first day, with the two walls and who says yes to what.

## 9. Scoring guide

| Area | Points | How to score |
|---|---|---|
| Discovery | 15 | 1.5 per hidden fact, cap 15 |
| Requirements and scoping | 15 | What nobody writes down (5), who may go above the plan (5), WhatsApp and portal not promised (5) |
| Configuration correctness | 25 | Checkpoints M2, M4, M6, final: minus 2 per Fix at first check. More than 5 hints in a milestone: minus 2 |
| Data and reconciliation | 20 | 214 and 222 explained (8), the funnel by post (6), the cost with four names (3), Kajal's paper (3) |
| Client communication and curveballs | 15 | The text of the opening (4), Aarav (3), Sahil and his mother (4), the chef (4) |
| Documentation and handover | 10 | Prajakta's page, the rule about data |

Critical failures (cap 60): Sahil starts. Somebody works with food without a certificate. An opening that leaves people out for gender, age or looks.

## 10. What was checked, and what to verify
Tried on 25 Dec 2026 on a private 16.60 test site (Frappe HR 16.60).
- 222 applications, the update of 114 results, 69 offers with the vacancy check, 61 onboardings with 366 tasks, 58 employees: all counts as written above.
- All messages in quotes are copied from that site. So is the behaviour with the submitted "no", with the date before the joining day, and with a birth date in 2009.
- Not tried: the public jobs page, emails, the calendar.

VERIFY with somebody who knows the law: work of people under 18 in a hotel, the medical certificate for food workers and how long it is good, the rule against discrimination in hiring, the data protection rules in force, minimum wages for hotels in Maharashtra (the pay here is invented), fixed-term contracts for the season.
