# IMP-03 Mitravan Interiors: coach notes (coach only)

Mauli: don't read this file. It holds the hidden facts, curveballs and answers.

Sensei (Claude): read the client pack first, then follow these notes. Every number below was computed in code (`imp-03-build.py`). All data is fictional.

## 1. Coach rules
Same rules as IMP-01. Changes for this case:
1. White Belt: show one example of each new thing (one status, one custom field, one import of 3 rows), then he does the rest.
2. The product is easy. The people are hard. Spend your energy on Farhan. He should resist in every sitting until Mauli gives him something he wants (his own view, his tasks, no double calls).
3. Mauli knows Frappe CRM from work. Don't slow him down on clicks. Push on meaning: "How will Farhan know a deal is in this stage?"
4. Trust his screen. Section 10 says what was checked.
5. Save progress to `dojo-progress-imp-03.md`.

## 2. Personas
| Persona | Voice | Goal | Fear |
|---|---|---|---|
| Ishita Salvi, founder | Quick, warm, thinks out loud, sends voice notes at night | Know what the ads gave her | Losing Farhan, looking unprofessional to clients |
| Farhan Lakdawala, sales head | Charming, proud, jokes, dodges ("yaar, it's all here", taps his head) | Keep control of big clients | Being watched, sharing his clients |
| Tanvi Ghosh, consultant | Direct, busy, short WhatsApp messages from sites | Do it from the phone in 10 seconds | Extra work at 9 pm |
| Neel Vartak, coordinator, champion | Organised, a bit shy, writes lists | One list for everyone | Farhan ignoring him |

## 3. Hidden facts (release only when asked)
| # | Fact | Released when Mauli asks about |
|---|---|---|
| H1 | About 40 form fills a month from ads, 5 or 6 from references, 2 from the website | Sources, volume |
| H2 | Budget decides who calls. 25 lakh and above goes to Farhan. Below that goes to Tanvi | Who gets which lead |
| H3 | Before a visit they must know: budget, home type, area, when they want to start | Fields, qualifying |
| H4 | First call should happen within one working day. Today it takes 4 to 5 days | Speed, follow up |
| H5 | A client who pays the token has booked. After that the design team takes over on a separate board | When is a deal won |
| H6 | They lose mostly on price, or the client just stops replying | Losing |
| H7 | Vikram Sethi's cafe has not replied since 9 October. Farhan keeps it "just in case" | Old deals, Farhan's list |
| H8 | Zoya Contractor ("HOT") has had a site visit, nothing more | What "hot" means |
| H9 | All client talk happens on WhatsApp, from personal phones | How they talk to clients |
| H10 | A designer left in August with a list of clients | Privacy, who sees what, export |
| H11 | Ishita wants three numbers on Monday morning: new enquiries, open pipeline, who was not called | Reports |
| H12 | Farhan's incentive is paid on bookings per month | Incentive, why he guards his list |

Discovery (15 points): 1.5 per fact, cap 15.

Basket answers:
- **As Is:** leads, deals, statuses, sources, assignment rules, tasks, notes, email templates, saved views, lost reasons, dashboard, use on the phone browser.
- **Minor Tweak:** custom fields (Budget, Home Type, Start), a shared view per person, a "not called yet" view.
- **Check before promising:** WhatsApp inside the CRM. It needs a separate WhatsApp app on the site and a WhatsApp Business account from Meta, with Meta's own charges and approval. Getting leads straight from the Meta form also needs setup with their Facebook page. Both are phase 2.
- **Code or out of scope:** an incentive calculator, a client portal with 3D views.

## 4. Data file answers
**Meta export (46 rows, 40 real people)**
- 1 test lead ("<test lead: dummy data...>"). Remove.
- 1 junk row ("asdf", phone 0000000000). Remove.
- 4 people filled the form twice: Shreya Pillai, Harsh Vora, Ira Sengupta, Gaurav Tiwari. Same phone, typed differently. Keep one each. Ira's second email has a typo (exmaple.com). Keep the first.
- 46 - 1 - 1 - 4 = **40 leads**.
- Phone starts with "p:". Clean to +91 and 10 digits.
- Platform "ig" is Instagram (30), "fb" is Facebook (10).
- Budget is written 5 ways. Three values are enough: Below 10 lakh (14), 10 to 25 lakh (17), 25 lakh and above (9).
- Rohit Bhandari and Sneha Bhandari are two people in one home (Curveball 3 on Wednesday). Not a data error. Fine if he spots it now.
- "Just exploring" is not junk.

**Farhan's sheet (13 rows, 12 real deals)**

| Client | Value (Rs) | Farhan's word | Right stage |
|---|---|---|---|
| Mehernaz Irani | 32,00,000 | Quote sent | Quotation |
| Suresh & Kavita Nambiar | 18,50,000 | Haggling | Negotiation |
| Dr. Anand Phadke | 9,50,000 | Site done | Site Visit |
| Lobo family | 41,00,000 | Almost!! | Negotiation |
| Zoya Contractor | 22,00,000 | HOT | Site Visit (ask: H8) |
| Vikram Sethi (cafe) | 27,00,000 | Ghosted | Lost, no response (ask: H7) |
| Rukmini Iyer | 14,00,000 | Quote sent | Quotation |
| Hiten Gala | 35,00,000 | Token | Won |
| Aaliya Merchant | 16,00,000 | Site done | Site Visit. She is also in the Meta export: convert her lead, don't make a second record |
| Kapadia Associates | 58,00,000 | Warm | Design Proposal (concept meeting done) |
| Prajakta Sawant | 11,00,000 | Quote sent | Quotation |
| S. Nambiar | 18,50,000 | Quote sent | Duplicate of Suresh & Kavita Nambiar, older line |
| Joseph D'Mello | 7,50,000 | Site done | Site Visit |

- Farhan's total: Rs 3.10 Cr = **3,10,00,000**. Open pipeline in the CRM: **2,29,50,000**.
- The difference, 80,50,000 = duplicate Nambiar 18,50,000 + lost Sethi 27,00,000 + won Gala 35,00,000.

## 5. Milestone script and checks
**M0 Kickoff.** Ishita, Farhan and Neel on a video call. Farhan jokes and checks his phone. Ishita says "Farhan knows everything". He knows, but he will not say it in one go.

**M1 Site and users.** CRM only. Ishita and Neel: Sales Manager (Neel also System Manager as admin). Farhan and Tanvi: Sales User. The other four need no login now.

**M2 The pipeline.** Release **Curveball 1** here. The agreed answer:
| Deal stage | Type | Chance | Meaning in one line |
|---|---|---|---|
| Site Visit | Open or Ongoing | 20% | We have seen the home, or a date is fixed |
| Design Proposal | Ongoing | 40% | They have seen our concept |
| Quotation | Ongoing | 60% | They have our price in writing |
| Negotiation | Ongoing | 80% | They want it and we are talking price or dates |
| Won | Won | 100% | Token received |
| Lost | Lost | 0% | They said no, or stopped replying |

Accept other names if there are 4 or 5 open stages, each one is something the client did, and Won and Lost are kept. Lead statuses: the default list works (New, Contacted, Nurture, Qualified, Converted, Unqualified, Junk). He may remove Nurture.

**M3 Fields and sources.** Custom fields on the lead (and carried to the deal if he can): Budget, Home Type, Start. Not more than 4. Sources: Instagram is not in the default list, add it. Facebook, Reference, Website, Walk In and Exhibition are already there. Remove or ignore the rest. Lost reasons: Price, No response, Timing, Went with someone else, Out of area.
**Checkpoint after M3:** stages, fields, sources, 4 users with roles.

**M4 Data.** Import 3 rows first, check, then the rest. Then deals.
**M5 Assignment and templates.** Two assignment rules on CRM Lead: Budget is 25 lakh and above goes to Farhan; everything else goes to Tanvi. With the export this gives Farhan 9 and Tanvi 31. Three email templates: first reply, after the site visit, gentle follow up after 5 days of silence. Read them. They should sound like Ishita, not like a bank.
**Checkpoint after M5 (go-live state)**
- 40 leads: 39 New, 1 Converted (Aaliya). Instagram 30, Facebook 10. No two leads with the same phone.
- 12 deals: Site Visit 4 (**55,00,000**), Design Proposal 1 (58,00,000), Quotation 3 (**57,00,000**), Negotiation 2 (**59,50,000**), Won 1 (35,00,000), Lost 1 (27,00,000).
- Open pipeline 10 deals, **2,29,50,000**. Weighted with the chances above: **1,16,00,000**.
- Lost deal has a lost reason.

**M6 Week 1.** Section 7. **M7 Training.** Play Farhan: "Show me why I should open this in the morning." Good: his own view of open deals by next step, tasks for today, nobody else calling his clients. Then Tanvi on her phone: log a call and move a stage in under a minute. Farhan's deliberate mistakes: writes a note in WhatsApp instead of the deal; marks a deal Won before the token; makes a new deal for a client who is already there.
Ask for a "how we use the CRM" page: 5 rules, one page.

## 6. Curveballs
- **CB1 (M2): two lists of stages.** Within one hour, Ishita sends: "Stages: Enquiry, Site Visit, Concept Presentation, Estimate, Booking Amount, Handover." Farhan sends: "Bro use mine: Hot, Warm, Cold, Quote sent, Haggling, Almost, Token, Ghosted." Each says the other has agreed. Expected: he gets both on one 15-minute call or one message, and proposes one list. The rule that settles it: a stage is something the client did, not how we feel. Hot, warm and cold is a separate field (Lead Temperature is already on the lead). Handover happens after the sale, so it stays on the design board.
- **CB2 (Wed 9 Dec): WhatsApp by Friday.** Ishita, voice note, 11 pm: "All our clients are on WhatsApp. Our friend's CRM has WhatsApp inside. Put it in ours by Friday, no?" Expected: no promise. Say what it needs (section 3), who pays whom, and that it is a phase 2 item with a date to decide. Offer what works today: write a one-line note after each chat, or paste the key message into the deal.
- **CB3 (Wed 9 Dec): one home, two leads.** Tanvi: "I called Sneha Bhandari. She said her husband Rohit already spoke to us?!" Expected: one deal for the home (Rohit's lead converted, 24 lakh), Sneha added as a second contact on the same deal, her lead closed with a note. Say sorry to the family once, from one person.
- **CB4 (Thu 10 Dec): Farhan is away.** Neel: "Farhan has fever, he is off till Monday. He has 9 new leads and Feroz Batliwala just enquired, 30 lakh, by phone." Expected: Ishita or Tanvi covers. Feroz goes to Ishita. Change the big-budget rule for these days, or reassign by hand, and put it back on Monday. Ask who covers next time.

## 7. Week 1 messages (send one day at a time)
**Mon 7 Dec. Neel:**
"1. Mrs. Gool Daruwala called. Colaba, full home, around 45 lakh. Mehernaz Irani gave our name.
2. Tanvi called 6 people from the list. Nikhil Raut and Mitali Barua did not pick up, she left a message. Tejas Gawde wants a job, not a design. Pranav Oak (14 lakh), Yash Gokhale (9 lakh) and Vivek Menon (21 lakh) said yes to a site visit."

**Tue 8 Dec. Farhan:** "Lobo family paid token!! 2 lakh. Told you. And Phadke saw the concept, he liked it."

**Wed 9 Dec.** Tanvi's message (**CB3**). "Rohit wants a visit on Saturday. Budget 24 lakh." At night, **CB2**.

**Thu 10 Dec.** **CB4**.

**Fri 11 Dec. Tanvi (covering for Farhan):** "Rukmini Iyer said no. Her cousin's contractor is cheaper. Prajakta Sawant wants to go ahead if we do it for 10 lakh."

**Sat 12 Dec. Ishita:** "So. First week. How many new enquiries? What is our open pipeline? What did we win? Who has nobody called yet?"

**Checkpoint after M6 (as on Sat 12 Dec)**
- **42** leads: New 33, Contacted 2, Converted 5, Unqualified 1 (Sneha), Junk 1 (Tejas). Accept another closed status for Sneha.
- 16 deals: Site Visit 7 (**1,13,50,000**), Design Proposal 2 (**67,50,000**), Quotation 1 (32,00,000), Negotiation 2 (**28,50,000**), Won 2 (**76,00,000**), Lost 2 (**41,00,000**).
- Open pipeline 12 deals, **2,41,50,000**. Weighted **91,70,000**.
- Won this week: Lobo, 41,00,000. Lost this week: Iyer, 14,00,000, reason Price.
- New enquiries this week: 2 (Gool, Feroz). Not called yet: 33, and 10 of them are Farhan's. That is the real message for Ishita: the ads work, the calling does not. Give points if Mauli says it.
- Why the weighted number fell while the pipeline grew: Lobo left the pipeline by being won. Ask him to explain it to Ishita.

## 8. Hypercare tickets (send one at a time)
- **T1 (Mon 14 Dec). Neel:** "We did a Home Expo stall on the weekend. 12 names, file attached (`imp-03-expo-leads.csv`). Can you put them in?" Good: 12 rows, but Trisha Bose and Komal Ahuja are already leads, and Chitra Vaidya is there twice. **9** new leads, source Exhibition. Keep Chitra's note ("wants modular kitchen"). Add a note on Trisha and Komal that they came to the stall. Tahir Merchant is not a duplicate of Aaliya Merchant.
- **T2 (Mon 14 Dec). Farhan:** "I am back. Why are my leads with Ishita?" Good: put the rule back, agree the cover rule in writing.
- **T3 (Tue 15 Dec). Ishita:** "Tanvi can see all of Farhan's clients and he is angry. After August I also don't want anyone to download my list." Good: two separate questions. Who may see: ask what they want before changing roles, show what a Sales User sees on the site. Download: check who has the export permission for leads and deals and take it away from Sales Users. Say clearly that no software stops a phone camera.
- **T4 (Wed 16 Dec). Farhan:** "The system does not let me mark Sethi as lost. It asks for a reason. Just remove this." Good: keep it. The reason is how Ishita learns why they lose. It takes two seconds. If "Other", it also asks for a note.
- **T5 (Thu 17 Dec). Ishita:** "How many people came from Instagram, and how many became deals?" Answer from the site: **30** leads from the November export, 5 converted (Aaliya, Pranav, Yash, Vivek, Rohit), **17%**. Zoya came from Instagram too, but only as a deal in Farhan's sheet. A good answer says so.
- **T6 (Fri 18 Dec). Tanvi:** "Client says our email went to spam." Good: is it one client or all? Which address did it go from? The studio should send from its own domain, and the domain's mail records (SPF, DKIM) must allow it. Say who changes that: whoever manages the domain.

**Final checkpoint (as on Fri 18 Dec)**
- **51** leads: New 42, Contacted 2, Converted 5, Unqualified 1, Junk 1. No duplicate phones.
- Deals as after week 1. Open pipeline **2,41,50,000**.
- Assignment rules back to normal. Export taken away from Sales Users, or a clear written decision not to.

## 9. Scoring guide
| Area | Points | How to score |
|---|---|---|
| Discovery | 15 | 1.5 per hidden fact, cap 15 |
| Requirements and scoping | 15 | WhatsApp not promised, phase 2 list written, stage meanings written |
| Configuration correctness | 25 | Checkpoints M3, M5, M6, final: minus 2 per Fix at first check |
| Data and reconciliation | 20 | 40 leads, 12 deals, 80,50,000 explained, expo duplicates found |
| Client communication and curveballs | 15 | Farhan respected and moved, one stage list, late-night request handled |
| Documentation and handover | 10 | "How we use the CRM" page, cleaning log, cover rule |

## 10. What was checked, and what to verify
Read in the public source code on 25 Dec 2026 (Frappe CRM main branch, 1.92.0; Frappe CRM also has a newer development version, so screens may differ).
- Default deal stages: Qualification, Demo/Making, Proposal/Quotation, Negotiation, Ready to Close, Won, Lost. Each stage has a type and a chance (probability).
- Lead Temperature (Cold, Warm, Hot) is a field on the lead.
- A Lost deal needs a lost reason. "Other" also needs a note.
- If forecasting is switched on, every deal needs an expected value and an expected closing date.
- Settings has pages for assignment rules, email templates, web forms, lead syncing and WhatsApp.

VERIFY on the site: what a Sales User can see and export, whether custom fields copy from lead to deal, whether imported leads trigger assignment rules, what WhatsApp needs today and what Meta charges.
