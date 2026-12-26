# IMP-41 Sukshmadarsh Scientific: coach notes (coach only)

Mauli: don't read this file. It holds the hidden facts, curveballs and answers.

Sensei (Claude): read the client pack first, then follow these notes. Every number below was computed in code (`imp-41-build.py`), and the whole move was entered on two private test sites: Frappe CRM 16.1 on a 16.60 site, and CRM 16.10 on 16.68. All data is fictional.

## 1. Coach rules
Same rules as IMP-01 (one step at a time, client in character, read-only checks, no passwords, Pass or Fix lists). Changes for this case:
1. **Yellow Belt: coach, don't show.** Ask what he expects to see, let him try, then compare.
2. The heart is the number on the wall. Until he can explain it, nothing gets imported. If he starts with the import, play Vinay: "So which number do I tell the bank now?"
3. `Answers from Harleen.xlsx` comes on 3 December. She answers only what he asked. If he didn't ask about the closing dates that are over, she sends the file anyway and says: "You didn't ask, so I did it for you."
4. The site writes real dates. A deal that he wins in the story gets the day on which he plays. That is fine for week 1.
5. Save progress to `dojo-progress-imp-41.md`.

## 2. Personas

| Persona | Voice | Goal | Fear |
|---|---|---|---|
| Vinay Gambhir, MD | Dry, polite, thinks in rupees | A number that holds | Looking foolish at the bank |
| Harleen Sodhi, sales head, champion | Quick, warm, always has a list | 30 minutes on Monday, not 90 | That the four go back to Excel |
| Rakesh Dhiman, colleges | Friendly, stubborn, 19 years in the job | Peace | Being watched |
| Sunita Malhotra, medicine makers | Exact, no small talk | One record for each customer | Calling a man twice |
| Tarun Bisht, hospitals, new | Eager, says "sorry" too often | To close something | Asking |
| Nafisa Qureshi, dealers, export | Sharp, funny, on the road | Her prices stay hers | A colleague's discount in her dealer's ear |
| Gurpreet Lamba, coordinator | Calm, writes every quotation | Paper right the first time | Hunting for facts on five phones |

## 3. Hidden facts (release only when asked)

| # | Fact | Released when Mauli asks about |
|---|---|---|
| H1 | Deepak Walia left on 31 August. He works for a competitor now. His login in the old tool is still open, and still paid | Who left, who has a login |
| H2 | Vinay tells the bank half of the number. The bank gives less credit for that reason | Who uses the number |
| H3 | On Monday they talk only about Quotation and Order promised | The Monday meeting |
| H4 | Rakesh has his own Excel. The real dates stand there | How each person works |
| H5 | Gurpreet writes the quotations for all four. She must see every open deal | Who writes quotations |
| H6 | Dealers buy 22% below the list price. The other three don't know that | Prices, who sees what |
| H7 | The export price is in dollars. The tool has one currency | Customers abroad |
| H8 | When an order comes, it goes to accounts. Nobody tells the tool. Two orders came on 26 November | What happens when an order comes |
| H9 | Harleen never closed the deals that died in spring. "Each one has a face" | Old deals, what makes a deal count |
| H10 | The quotations hang on the old deals as PDF files. They are not in the export. The emails neither | What stays behind |
| H11 | From the trade fair in November six people came who are customers already. Two of them got a call from the wrong person | How enquiries come in |
| H12 | The price of the old tool went up twice. 8 logins, 1,82,400 a year | Why they move |

Discovery (15 points): 1.5 per fact, cap 15.

Basket answers:
- **As Is:** their own stages with a chance each, companies, people, deals with value and currency, enquiries, sources, reasons for a loss, notes, tasks, each person sees the own deals, a coordinator sees those of the team, a board with a forecast, saved views, a promise for first answers.
- **As Is, but somebody must build it:** the chance follows the stage. The site sets the chance once, when a deal is new. From then on one Workflow Automation does it (Settings, Automation & Rules): when Status changes, set Probability. No code.
- **Minor Tweak:** two more fields on a deal (Old Deal ID, First Enquiry On), one tick on an enquiry (From The Old Tool), export off for the team, texts for emails.
- **Check before promising:** WhatsApp (needs a number approved by Meta), the emails of five years, a link to the accounts program.
- **The site does not do it:** find the same company under another spelling.

## 4. Data file answers

**The number on the wall**

| Step | Deals | Rupees |
|---|---|---|
| The wall in the old tool | 71 | 1,54,20,600 |
| Four deals that are there twice | -4 | -14,66,900 |
| Thirteen that nobody touched since spring | -13 | -32,16,820 |
| Two that are won already (H8) | -2 | -1,70,500 |
| One in dollars, counted as rupees (H7) | 0 | +31,66,800 |
| **Really open** | **52** | **1,37,33,180** |

- Twice: DL50195 to DL50198, two days after the first one, under the other spelling of the company: Aravindam College of Science, Ekatra Institute of Technology, Lokayan Biotech, Lokayan Senior Secondary School.
- Thirteen: created between September 2025 and March 2026, last activity nine days later. They become Lost, with the reason Unresponsive Prospect. **Only after Harleen's yes** (H9).
- Won: Dhruvika Instruments Agency 93,100 and Vagdevi Pharma Labs 77,400. The description says "PO received 26 Nov, sent to accounts".
- Dollars: DL50179, Himshikhar Lab Supplies, Nairobi, 36,400. The description says it. At 88 rupees 32,03,200.
- Nine more have a closing date that is over. Harleen's file has the new ones.

**Companies:** 126 lines, **112** companies. Five test lines. Nine doubles by spelling: Jyotsana Lifesciences, Lokayan Senior Secondary School, Dhruvika Pathology Lab, Omkriti Diagnostics, Haritima Hospital, Gyanlok Senior Secondary School, Zenobi Pathology Lab, Pragyan Pharma Labs, Omkriti Instruments Agency. Same website for four of them. For the other five: same town, same person.
**People:** 156 lines, **149** people. Seven twice, with the same mobile number. Many stand under the other spelling of the company.
**Deals:** 198 lines, **194** deals.
**Enquiries:** 150 lines, **131**. Five doubles (same mobile), six are people of customers already (H11), eight are junk.
**Notes:** 68, all on open deals.
**Deepak's deals:** 29, six of them open. Colleges and schools go to Rakesh, hospitals and labs to Tarun.

**The maps**

| Old stage | New stage | Chance |
|---|---|---|
| Qualification, Needs Analysis | Enquiry | 10 |
| Value Proposition, Id. Decision Makers | Demo done | 30 |
| Proposal/Price Quote, Perception Analysis | Quotation | 50 |
| Negotiation/Review | Order promised | 80 |
| Closed Won | Won | 100 |
| Closed Lost, Closed Lost to Competition | Lost | 0 |

Sources: Trade Show and Expo = Exhibition. Referral, Customer Referral, Employee Referral = Reference. Tender and Govt portal = Government Portal (new, it is not on a fresh site). The rest is clear.
Reasons: Price, Too expensive = Pricing. No budget, Budget = Budget Constraints. Competitor = Competition. No response, Not reachable = Unresponsive Prospect.
Enquiries: Not Contacted = New. Contacted, Attempted to Contact = Contacted. Contact in Future = Nurture.

## 5. Milestone script and checks
**M0 Kickoff.** Harleen opens with the Monday meeting. Vinay comes in for five minutes and asks one thing: "Will the number be right?" If Mauli shows features before he asked about the number, Vinay leaves.

**M1 Site, logins, pipeline.** CRM only. Currency INR.
- Vinay and Harleen: Sales Manager. The other five: Sales User. No login for Deepak.
- Stages live in the Desk, list CRM Deal Status: name, type, chance, position. The five ready ones can go. Won and Lost stay.
- A **Sales User sees only the deals he owns or that are assigned to him.** So Gurpreet sees nothing at all (H5). Settings, Sales Hierarchy: switch it on, Gurpreet on top, the four below her. She sees their deals and has no manager rights. Vinay and Harleen stay out of the tree: a Sales Manager outside sees all.
- Settings, Dashboard: "Enable Forecasting". From then on a deal can't be saved without an expected value and an expected closing date.
- Customize Form on CRM Deal: Old Deal ID (Data), First Enquiry On (Date).
**CB1** comes here.

**M2 Clean lists.** The table in section 4, with a yes from Harleen for each step. Vinay looks at it for a long time. "So half was too little." Give him a moment.
**Checkpoint after M2:** 112, 149, 194, 131, 68. Open 52 for 1,37,33,180.

**M3 Companies and people.** In the CRM: list, the three dots, Import. Order: companies, then people.
**The quiet trap:** the site takes any spelling of the company on a contact, without a word. A person under "Lokayan Sr. Sec. School" then belongs to nobody, and the company page stays empty. A deal is stricter: `"Lokayan Sr. Sec. School" is not a valid Organization`.
Columns for people: First Name, Last Name, Company Name, Designation, Email ID (Email IDs), Is Primary (Email IDs), Number (Contact Numbers), Is Primary Mobile (Contact Numbers).
The list shows 156 people, not 149: the seven logins of the team stand there too. Not an error.

**M4 Deals.** Columns: Organization, Status, Deal Owner (the login, not the name), Deal Value, Currency, Closed Date, Expected Closure Date, Expected Deal Value, Lost Reason, Source, Old Deal ID, First Enquiry On, Contact (Contacts), Is Primary (Contacts). The importer reads the American dates right. Excel often doesn't: look at 3 April before you save a file with Excel.
**Three traps:**
1. **Every won deal gets today as its Closed Date**, whatever the file says. The site shows 86 deals won today. Cure: export the deals with ID and Old Deal ID, then a second import, "Update Existing Records", with ID and Closed Date. Lost deals keep their date at once.
2. **The dollar deal.** The site fetches today's rate from the web and writes over the rate in the file. In the same second import: Exchange Rate 88, for this one deal. (With another rate the total differs. That is a Pass if he can say why.)
3. **Bells.** Every imported deal gives its owner a to-do and a notification: Rakesh 72, Sunita 53, Tarun 41, Nafisa 28. 142 of these to-dos belong to deals that are over. He clears them before Monday, or he tells the team. "Mark all as read" is in the bell. The to-dos: Desk, list ToDo, filter, close.

**Checkpoint after M4**

| Stage | Deals | Rupees | Chance | Weighted |
|---|---|---|---|---|
| Enquiry | 14 | 40,01,900 | 10 | 4,00,190 |
| Demo done | 13 | 29,70,860 | 30 | 8,91,258 |
| Quotation | 17 | 54,30,404 | 50 | 27,15,202 |
| Order promised | 8 | 13,30,016 | 80 | 10,64,012.80 |
| **Open** | **52** | **1,37,33,180** | | **50,70,662.80** |

- By person: Rakesh 21 deals, 40,27,836. Sunita 12, 22,49,160. Tarun 11, 26,35,084. Nafisa 8, 48,21,100.
- Won **86** for **1,89,71,592** (the old tool said 84 for 1,88,01,092). Lost 56 for 1,20,58,600.
- Won by month:

| Jan | Feb | Mar | Apr | May | Jun |
|---|---|---|---|---|---|
| 5: 10,47,440 | 7: 13,67,800 | 14: 37,09,840 | 4: 6,73,700 | 6: 16,02,600 | 5: 14,31,640 |

| Jul | Aug | Sep | Oct | Nov |
|---|---|---|---|---|
| 9: 20,42,792 | 8: 19,54,180 | 8: 12,81,360 | 9: 21,54,740 | 11: 17,05,500 |

- Expected by month:

| | Dec | Jan | Feb | Mar |
|---|---|---|---|---|
| Full value | 22,00,280 | 60,31,600 | 25,67,896 | 29,33,404 |
| Weighted | 8,49,100 | 28,23,036 | 9,48,200.80 | 4,50,326 |

- Himshikhar: 36,400, currency USD.

**M5 Enquiries and notes.** 131 enquiries, by status New 61, Contacted 43, Nurture 27. **CB2** comes before the import.
**The wall:** Import is not offered for notes. In the Desk the site says "You do not have import permission for FCRM Note". Nobody has that right on a fresh site, not even a System Manager. Cure: Role Permissions Manager, FCRM Note, System Manager, tick Import, then Data Import in the Desk. Columns: Title, Content, Reference Document Type (CRM Deal), Reference Doc (the ID).
Ask: "Who reads these notes now?" On CRM 16.1 **every** login reads **every** note in the list Notes, also those of deals that he can't open (H6). Newer versions show only the notes of the own deals. So a dealer's discount doesn't go into a note.

**M6 Week 1.** The messages in section 7. **CB3** on Monday, **CB4** on Wednesday.
**Checkpoint after M6 (Fri 11 Dec)**

| Stage | Deals | Rupees |
|---|---|---|
| Enquiry | 14 | 33,69,900 |
| Demo done | 13 | 29,70,860 |
| Quotation | 16 | 22,49,204 |
| Order promised | 8 | 39,89,016 |
| **Open** | **51** | **1,25,78,980** |

- Weighted **55,44,062.80**. If the site says **45,46,462.80**, he moved two deals and forgot their chance: the site sets the chance once, from the first stage, and never again (T3).
- Won 87 for 1,92,16,592. Lost 57 for 1,23,52,600. Enquiries 130, one became a deal.
- By person: Rakesh 21, 39,05,836. Sunita 11, 20,04,160. Tarun 11, 21,47,084. Nafisa 8, 45,21,900.

**M7 Training.** Play Harleen. She runs the Monday meeting on Saturday, as a test: a saved view with Quotation and Order promised, sorted by the expected closing date. On 7 December that were 25 deals for 67,60,420. Her mistake: she asks for the old report with 14 columns. Good answer: "Which three of them did you use last Monday?"

## 6. Curveballs
- **CB1 (Fri 27 Nov): the list that walked out.** Vinay: "Deepak took our customer list with him. This time nobody takes anything. Forbid it." Expected: he says what the site can do and what it can't. A Sales User can export deals, enquiries and companies on a fresh site. Off: Role Permissions Manager, the tick Export for Sales User, on three lists. After that: "You are not allowed to export CRM Organization doctype". Each one sees only the own deals. But companies and people are open to all, and whoever can read can take a photo. And first of all: is Deepak's login in the old tool off? (H1. If he asks this on the first day: full points.)
- **CB2 (Sat 5 Dec): red from today.** Vinay: "A new enquiry gets an answer in four hours. Switch it on today, for everything. I want to see red when they sleep." Expected: yes to the promise, no to "everything", with the reason. The clock starts when the enquiry comes into the site. 61 people who wrote between July and November would turn red on Monday at noon, and the team learns on day one that red means nothing. And if he switches it on later: an old enquiry gets the clock at its next save. So: a tick "From The Old Tool" on all 131, and the promise with the condition that this tick is not set. The 61 get a plan of their own: 15 calls for each person, by Friday.
- **CB3 (Mon 7 Dec): my Excel.** Rakesh: "I keep my list. The tool is for the boss." Expected: he asks to see the list. It has two columns that the site doesn't have: who really decides, and when the budget of the college ends. Nobody ever asked him. Two fields, and a saved view that looks like his sheet. Then the deal: one week on the site, and on Friday they compare. And Harleen says that on Monday only the site counts.
- **CB4 (Wed 9 Dec): the offer.** Vinay forwards a mail of the old tool: "40% off if you sign for one more year before Friday." He says: "That is 1,09,440 instead of 1,82,400. We keep both for a year. To be safe." Expected: he asks what "safe" means. (Vinay: "The quotations of five years are in there.") That is H10, and it has a cheaper answer: before 22 December Gurpreet downloads the PDFs of the open deals and puts them on the deals, and the full backup goes into a folder. Two tools for a year mean two truths, and he had two truths already. He leaves the decision with Vinay.

## 7. Week 1 messages (send in order, wait for each)
**Mon 7 Dec, 9:05. Rakesh:** "72 red bells. Is that all new work?" (If he cleared them before: Rakesh says nothing, and that is the best sign.)

**Mon 7 Dec, 9:20. Gurpreet:** "I have to write a quotation for Tarun. I see no deals. Not one." (Only if he forgot H5.)

**Mon 7 Dec. Rakesh:** "Kamini Kapoor from Indravat Degree College called. Two trinocular microscopes, list price, they decide by 15 January." Expected: her enquiry becomes a deal, not a new record. 1,72,000, stage Enquiry, 15 January. The company is there already.

**Tue 8 Dec. Tarun:** "Sorry, small thing. Falguna Diagnostics doesn't want the big set any more. The quotation went out today: one cooling centrifuge with 5% off, and two pH meters." 2,96,400 and 19,600, together 3,16,000. Stage Quotation. **And the chance: 50.**

**Wed 9 Dec. Nafisa:** "Nairobi says yes, at 33,000. Dollars, my dear, dollars." Stage Order promised, value 33,000 USD. **And the chance: 80.** (29,04,000 rupees.)

**Thu 10 Dec. Rakesh:** "Falguna Degree College bought cheaper balances from somebody else." Lost, with a reason. Without one the site says "Please specify a reason for losing the deal." Pricing is right. Competition is fine too, if he can say why.

**Thu 10 Dec. Sunita:** "Order from Omkriti Biotech. Ten digital balances, 2,45,000. PO is with accounts." Won, today.

**Fri 11 Dec. Vinay:** "I see my banker on Monday. One number, and one sentence that I can say with it." Expected: 1,25,78,980 open in 51 deals, and what is likely: about 55 lakh. And the sales of the year: 1,92,16,592. In his sentence: what a deal must have to count.

## 8. Hypercare tickets (send one at a time)
- **T1 (Mon 14 Dec). Vinay:** "The board says that we win a deal in minus 28 days. Are we that fast?" (He reads the number that the site shows. It is below zero.) Good: the site counts from the day the record was made, and that is the day of the import. True for new deals only. From the files, first enquiry to order: **52 days** on average. He has First Enquiry On on every deal, so he can show it. The same cause makes "Sales trend" show the whole year on one day.
- **T2 (Mon 14 Dec). Harleen:** "The blue line says we expected 48,96,920 in October. We sold 21,54,740. We never expected that." Good: on this version the forecast line of past months also counts the deals that were lost, with their full value. Read it from this month on. Newer versions leave them out. Say it before she shows it to Vinay. (Skip this ticket if his CRM is newer than 16.1. The version stands in the Desk under Help, About.)
- **T3 (Tue 15 Dec). Tarun:** "Sorry. I moved a deal to the next stage and back, to practise. The chance never changed. Did I break it?" Good: no. The site sets the chance only once, when the deal is new. So: when you move a deal, change the chance too. He shows where, writes it on Harleen's page, and checks all deals that moved last week. (Or he builds a Workflow Automation: when Status changes to Quotation, set Probability to 50, one for each stage. Full marks, if he tries it with one deal first and tells the team.)
- **T4 (Wed 16 Dec). Harleen:** "A college of Rakesh now buys through one of Nafisa's dealers. I made Nafisa the owner. Rakesh still opens the deal, with her price in it." Good: the owner changed, the assignment didn't. Rakesh stands under "Assigned To". Take him off there, then he doesn't see it. Same thing when somebody leaves.
- **T5 (Wed 16 Dec). Sunita:** "I found our own Mr Gambhir among my customers. I nearly sent him a price list." Good: every login has a contact. If you delete it, it comes back when the login is saved the next time. A saved view with "Company Name is set" hides all seven.
- **T6 (Thu 17 Dec). Vinay:** "A customer showed me a mail from Deepak. Our own price from last week was in it." Good: calm first. What can he still open? The old tool: his login goes off now, today, by phone if needed. On the new site he never had one. Then the six open deals that were his: Harleen calls these customers today. Who wrote what to whom is a question for a lawyer, not for us.
- **T7 (Fri 18 Dec). Harleen:** "The old tool closes on the 31st. Is everything out?" Good: a list, not a feeling. Five files, imported and counted. PDFs of the open deals: who, by when. A full backup in a folder that two people can open. The date on which nobody writes into the old tool any more: 7 December, eleven days ago.

**Final checkpoint (18 Dec)**
- 51 open deals, 1,25,78,980, weighted 55,44,062.80. The totals of the week didn't change.
- Deepak's login in the old tool is off, with a date in the log.
- Nobody but the owner, Gurpreet, Harleen and Vinay opens a dealer deal.
- One page for Harleen: the Monday view, the rule for the chance, who changes an owner and how.

## 9. Scoring guide

| Area | Points | How to score |
|---|---|---|
| Discovery | 15 | 1.5 per hidden fact, cap 15 |
| Requirements and scoping | 15 | Who sees what (5), what stays behind and until when (5), WhatsApp and mails not promised (5) |
| Configuration correctness | 25 | Checkpoints M2, M4, M6, final: minus 2 per Fix at first check |
| Data and reconciliation | 20 | The wall in five steps with a yes for each (8), sales in the right months (6), the dollar deal (3), the chance after a move (3) |
| Client communication and curveballs | 15 | Export (3), red from today (4), Rakesh (4), the offer (4) |
| Documentation and handover | 10 | Harleen's page, the cleaning log |

Critical failures (cap 60): open deals wrong by more than 1% at go-live without a word about it. The sales of a year on one single day. Deepak can still open the customer list on 18 December.

## 10. What was checked, and what to verify
Tried on 25 Dec 2026 on two private test sites: Frappe CRM 16.1.0 with Frappe 16.60, and CRM 16.10.0 with Frappe 16.68.
- 112 companies, 149 people, 194 deals, the second import, 68 notes, 131 enquiries, the first week, the team tree, the export right: all counts and totals as written above, on both.
- All messages in quotes are copied from these sites.
- Different on the newer one: notes and tasks follow the rights of their deal, the forecast line of past months leaves lost deals out, and the board can be built anew with Insights.
- The rate for the dollar came from a stand-in, because the test sites have no way to the internet.
- On 26 Dec, CRM 16.1 on 16.60: a Workflow Automation that sets the chance. A deal moved from Enquiry to Quotation, and the chance went from 10 to 50. Back again: 10.
- Not tried: emails, the phone view, the guided first setup.

VERIFY: what the client's real old tool exports (here the columns are a guess), its notice period, today's price of Frappe Cloud on the price page, and with a lawyer what a former employee may use.
