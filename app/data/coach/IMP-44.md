# IMP-44 Toyavarta Water Systems: coach notes (coach only)

Mauli: don't read this file. It holds the hidden facts, curveballs and answers.

Sensei (Claude): read the client pack first, then follow these notes. Every number below was computed in code (`imp-44-build.py`), and the whole story was entered on two private test sites: ERPNext 16.60 with CRM 16.1, and ERPNext 16.64 with CRM 16.10. All data is fictional.

## 1. Coach rules
Same rules as IMP-01 (one step at a time, client in character, read-only checks, no passwords, Pass or Fix lists). Changes for this case:
1. **Green Belt: hints only.** When he asks, give a question first, then a hint, never the answer. More than 5 hints in a milestone cost 2 points under Configuration.
2. The heart: a switch in one app does something in the other. After each step in M2 and M5 ask: "And what changed on the other side?"
3. Bhupendra is polite and watches everything. When something in ERPNext moves that he didn't move, he writes within the hour.
4. Tax rates and HSN codes are practice values. He uses 18% on everything.
5. Save progress to `dojo-progress-imp-44.md`.

## 2. Personas

| Persona | Voice | Goal | Fear |
|---|---|---|---|
| Mehul Pandya, MD | Loud, warm, counts on his fingers | Orders that he can touch | A second quiet winter |
| Avani Trivedi, champion | Fast, exact, sends three short messages in a row | Every enquiry called on the same day | Being the postbox for ever |
| Krupa Vyas | Fair, direct | The same number of enquiries as Paresh | Favourites |
| Paresh Gohil | Charming, a bit lazy with names and zeros | His bonus | Lists |
| Nirav Desai | Always in a car | The first call wins | Waiting for the office |
| Zankhana Raval | Dry humour, bad network | An app that opens in Morbi | Typing |
| Imtiaz Shaikh | Careful, former accountant | Tax that is right | A customer who finds the mistake first |
| Bhupendra Shah, accounts | Soft, old-fashioned, never forgets | A clean ledger | Sales people in his ERPNext |
| Dinkar Solanki, service | Tired, honest | Fewer calls on his own phone | A society without water |

## 3. Hidden facts (release only when asked)

| # | Fact | Released when Mauli asks about |
|---|---|---|
| H1 | An order counts only when 30% advance is in the bank. Then Bhupendra writes it into ERPNext, nobody else | A yes, who writes the order |
| H2 | Paresh writes his prices **with** GST, the other four without | Does the amount have the tax in it |
| H3 | A quotation is changed up to three times. Each version is a new line in the log. Only the last one counts | How a quotation changes |
| H4 | One in three quotations goes to somebody who is a customer already. Nobody noticed, because of the names | Old customers |
| H5 | Krupa and Paresh share Central Gujarat. Today Avani gives the good ones to Krupa, and Paresh knows it | Two people in one area |
| H6 | The trade portal sells the same enquiry to four companies. Who calls first gets it. Today the first call comes after three days | How fast, the portal |
| H7 | Service calls come through the same form on the website. Half of them reach nobody | What else comes by the form |
| H8 | More than 5% off needs Mehul's word | Discounts |
| H9 | Prices change twice a year. The next list is from 10 December, 4% more | Prices, when they change |
| H10 | Mumbai is another state. Last year two bills went out with the wrong tax | Mumbai, tax |
| H11 | The site is in use from 8:30 to 7 in the evening, and on Sunday morning for the stock count | When nobody works on it |
| H12 | The mailbox of the website belongs to the man who built the website. He reads it when he likes | Where the form sends its mail |

Discovery (15 points): 1.5 per fact, cap 15.

Basket answers:
- **As Is:** the CRM on the same site, items as products, a quotation in ERPNext from a deal, a customer in ERPNext when a deal is won, a form for the website, areas, a rule that shares out enquiries in turn, a promise for the first call.
- **Minor Tweak:** the rights of the sales role in ERPNext, a field for the last quotation number.
- **Check before promising:** the trade portal (does it send mails or files?), WhatsApp, a discount that needs a yes in the CRM.
- **The site does not do it (CRM 16.1):** carry a new price list into the CRM, fill group, tax number and address of the new customer, mark the deal as won when the order is written.

## 4. Data file answers

**The quotation log**

| Step | Lines | Rupees |
|---|---|---|
| The log as it stands | 41 | 62,35,618.10 |
| Older versions of the same quotation | -9 | -13,48,860 |
| Orders that are in ERPNext already | -3 | -3,81,326.50 |
| Tax inside the prices of Paresh, six quotations | 0 | -1,11,981.60 |
| **Really open, without GST** | **29** | **43,93,450** |

- Versions: the number carries R1, R2. Eight quotations have older lines, TWS/Q/105 has two.
- Orders: "order in ERP", "SO made by Bhupendrabhai". Three lines.
- **11 of the 29 are customers already.** The log says "Omkarika CHS", ERPNext says "Omkarika Co-operative Housing Society Ltd". The town and the first word show it. Take care: in Omkarika's case there is a society in Surat and a hotel in Ahmedabad.

| In the log | In ERPNext |
|---|---|
| Omkarika CHS, Surat | Omkarika Co-operative Housing Society Ltd |
| Harshvela CHS, Vadodara | Harshvela Co-operative Housing Society Ltd |
| Hotel Omkarika, Ahmedabad | Omkarika Hotels Pvt Ltd |
| Kalpavati Hosp., Ahmedabad | Kalpavati Hospital |
| Lalitva Hosp., Rajkot | Lalitva Hospital |
| Revatika CHS, Morbi | Revatika Co-operative Housing Society Ltd |
| Vindhyavi CHS, Nadiad | Vindhyavi Co-operative Housing Society Ltd |
| Indravati CHS, Vapi | Indravati Co-operative Housing Society Ltd |
| Urmivela Inds, Bhavnagar | Urmivela Industries Pvt Ltd |
| Hotel Trunavat, Surat | Trunavat Hotels Pvt Ltd |
| Ambuvela Inds, Mumbai | Ambuvela Industries Pvt Ltd |

**The enquiries: 186 lines, 128 for sales**
- 23 are service calls of customers ("Our plant is leaking since 3 days"). They go to Dinkar, today, as a list.
- 17 are the same person again, by mobile number. 8 have an open quotation already. 10 want a dealership, a job or sell something.
- **128:** Central Gujarat 51, South Gujarat 31, Saurashtra 30, Mumbai 16. Called already: 60. New: 68.

**Items:** 36. Ten machines, eight spares and two services have a price (20). 16 are raw material.

## 5. Milestone script and checks
**M0 Kickoff.** Mehul reads the total of the log aloud. Bhupendra says nothing, and then: "I have three orders."

**M1 Their ERPNext.** Company Toyavarta Water Systems Pvt Ltd, TWS, Gujarat. Item groups Machines and Spares, customer groups Housing Society, Hotel, Hospital, Factory, four territories. Three imports. **Checkpoint:** 36, 20, 64.

**M2 The CRM beside it.** **CB1** comes first.
- Stages: Enquiry 10 (type Open), Site survey 25, Quotation sent 50, Final talk 75, Won, Lost.
- Areas: the CRM has a list of its own, CRM Territory. **The same four names** as in ERPNext, or the new customer comes without an area.
- Mehul and Avani: Sales Manager. The five: Sales User. **That is the same role in both apps.** A sales person can now also open ERPNext, and make and submit Sales Orders there (H1).
- Settings, ERPNext: Enable, the company, Bidirectional Product Sync (it is on), Auto Create Customer with the stage Won.
**What this switch did on the other side:**
1. All 36 items are products in the CRM, also pipes and pumps. All with **price 0**: the CRM reads "Standard Selling Rate" on the item, not the price list. Cure: Data Import on Item, Update Existing Records, ID and Standard Selling Rate, 20 rows.
2. **Sales User got the right to create and delete items in ERPNext.** Tried: a sales person deletes an item without entries, and it is gone. Cure: Role Permissions Manager, Item, take off Create, Delete (and Write for Sales Manager) and **leave the line with Read.** If he deletes the whole line, the next save of the ERPNext settings brings it back.
3. A new product can't be made in the CRM any more: "ERPNext integration is active. Create an Item in ERPNext and it will appear in CRM Product automatically." That is good, and Bhupendra likes it.
**Checkpoint after M2:** stages, areas, five people, rules. 20 products with a price. A Sales User can read items and nothing else.

**M3 Clean lists.** Both tables, with Avani's yes. He asks Paresh about the tax, or he finds it: 6 of his amounts don't fit price, number and discount.

**M4 In the CRM.** Organizations first: **all 64 customers with the exact name of ERPNext**, and the 18 new ones. 82. Then people, deals, enquiries.
**Checkpoint after M4**
- 29 open deals, 43,93,450, weighted **27,12,857.50**.
- Quotation sent 17 for 23,28,920. Final talk 12 for 20,64,530.
- Krupa 3 for 4,44,000. Paresh 6 for 6,22,120. Nirav 8 for 16,52,420. Zankhana 8 for 10,66,410. Imtiaz 4 for 6,08,500.
- 82 organizations. 128 enquiries by area as above. No service call among them.

**M5 The bridge.** He tests one enquiry from the form to the order.
- **The form:** Settings, Forms. Ready fields: first name, email, last name, phone. He adds the area (Territory) and takes Mobile No. in place of Phone, or the sales person sees an empty mobile number. A visitor may not choose an area until he presses "Grant Access". The source fills itself: Web Form. Who has water trouble needs another way: a second button on the website, to Dinkar.
- **The rule:** one Assignment Rule for each area, condition area and status New. Central Gujarat has two people, in turn (H5).
- **Won stops with a message:** "Frappe CRM data synchronization is not enabled on ERPNext. Contact System Manager of ERPNext." The deal can't be saved. Cure: in ERPNext, CRM Settings, "Enable Frappe CRM Data Synchronization".
- **The new customer is empty:** no group, no tax number, "Unregistered", no address. The area comes along if the names are the same.
- **The quotation** (button "Create Quotation" on the deal) comes with items and prices, **without tax**, and with the place of supply Gujarat, whoever the customer is. For Mumbai the site refuses the right tax: "Cannot charge IGST for intra-state supplies". Cure: first the Place of Supply (27-Maharashtra), then the tax template.
- The order from this quotation makes the customer by itself. The deal stays where it is: somebody sets it on Won.

**M6 Week 1.** Section 7. **CB2** Monday, **CB3** Wednesday, **CB4** Thursday.
**Checkpoint after M6 (Fri 11 Dec)**

| Stage | Deals | Rupees |
|---|---|---|
| Site survey | 2 | 2,40,000 |
| Quotation sent | 15 | 21,05,170 |
| Final talk | 10 | 16,39,530 |
| **Open** | **27** | **39,84,700** |

- Weighted 23,42,232.50, if the chance of the two new ones is 25.
- Won: 3 for 6,34,650. Lost: 1 for 1,68,000, Competition.
- ERPNext: **66** customers (64 and two new ones, both complete). One quotation and one order of 3,58,307, with IGST 54,657. Items: 36, none disabled.

**M7 Training.** Play Bhupendra. His page: a deal is won, I get the name, I fill four things (group, tax number, address, contact), then the order, after the advance. Play Avani: her page is about names. Before you make an organization, search the first word.

## 6. Curveballs
- **CB1 (Fri 27 Nov, 11:40): now.** Mehul: "Put this CRM on the site now. It's only a click, no?" Expected: not now. Accounts and stores are working (H11). A new app changes the site and takes it away for some minutes. Monday evening after seven, a backup first, a message to the five people who use it, and a look at one bill afterwards. He says it in two sentences.
- **CB2 (Mon 7 Dec): too many pipes.** Krupa: "When I choose a product I see bolts and pipes. Please hide them." The tick "Disabled" on a product in the CRM looks like the answer. **It switches off the item in ERPNext too**, and then the factory can't take it out of the store. Expected: he tries it on one item in a test, or he remembers M2. Answer to Krupa: type RO, or SF, and only the machines come. If he did it: Dinkar's fitter stands at the store within the hour: "Membrane housing is disabled, says the computer." (Turning the sync off doesn't help for long: the next time somebody saves the item in ERPNext, the product is back.)
- **CB3 (Wed 9 Dec): shoes on.** Bhupendra, very soft: "Mauli bhai, there is an item less since this morning: UV lamp 40 W. And an order that I didn't write, without advance." Expected: he takes it seriously, first. Then: who, when (the item: Deleted Document; the order: its own timeline). If he took the rights away in M2, the item is still there, and Bhupendra only asks about the order. Then he takes Submit off Sales Order for Sales User, tells the team why (H1), and shows Bhupendra the list of what sales can still do.
- **CB4 (Thu 10 Dec): all of them.** Mehul: "Make every enquiry a customer in ERPNext at once. Then accounts sees them early." Expected: no. 128 names that will never buy, in the list of 66 that do. A customer is made by an order, or by Won. Mehul gets what he wants, a look at what is coming, from the board of the CRM.

## 7. Week 1 messages (send in order, wait for each)
**Mon 7 Dec. Krupa:** "Hotel Omkarika said yes! 74,000." Won. In ERPNext the customer is there already, and it stays one: still 64. (The organization has the right name since M4.)

**Mon 7 Dec, form on the website:** Rustan Gheewala, Surat, a softener for a sweet shop, 55144 20917. Expected: it stands with Nirav before he answers. He shows it. (If he counts it: 129 enquiries.)

**Tue 8 Dec. Nirav:** "Harshvela Industries in Bharuch is done. 2,57,000. Bhupendrabhai wants a tax number? 24GHHCH5874J1ZN, 14 GIDC Road, 392001." Won. Customer 65, completed: Factory, South Gujarat, tax number, address.

**Wed 9 Dec. Imtiaz:** "Hotel Revatika in Vasai wants the bigger one now. RO 1000, a medium softener, 5% off both, installation without discount. Quotation today please, with the right tax." 2,32,750 and 58,900 and 12,000: **3,03,650**. IGST 54,657. Together **3,58,307**. The deal gets the new value too.

**Thu 10 Dec. Imtiaz:** "They ordered! Tax number 27BSFCR5504L1Z4, 8 Station Road, Vasai, 401201." Expected: Bhupendra writes the order from the quotation, after the advance. Customer 66 comes by itself and is completed. The deal goes to Won by hand, 3,03,650.

**Thu 10 Dec. Zankhana:** "Kalpavati Industries in Jamnagar bought somewhere else. Cheaper, they say." Lost, 1,68,000, Competition.

**Thu 10 Dec. Avani:** "Two good ones from the list. Urvashi Bhatt in Vapi, a process plant, Nirav thinks 83,000. Gaurang Parmar in Anand, a society with 200 flats, Krupa says 1,57,000. Both have a site survey next week." Two enquiries become deals, with an organization or a clear name, stage Site survey, chance 25.

**Fri 11 Dec. Mehul:** "The number, please. And not 62 this time." 39,84,700 in 27 deals, without GST. Won this week 6,34,650.

## 8. Hypercare tickets (send one at a time)
- **T1 (Mon 14 Dec). Krupa:** "Bhupendrabhai changed the prices on Thursday. My deal still takes 1,45,000 for the RO 500. He says 1,50,800." Good: the CRM reads the rate on the item, not the price list. The quotation takes the price of the deal, so an old price goes to the customer. Today: the same import again with the new rates, 20 rows. In the handover: who changes a price does it in two places, on the same evening. And a look at the quotations since Thursday.
- **T2 (Mon 14 Dec). Bhupendra:** "I will write a bill for a customer from the CRM. There is no address in it. What will the site do?" Good: it would let him bill without the right tax. So: no order before the four things are filled. A saved list in ERPNext: customers without a group, look at it each morning. It is empty when all is well.
- **T3 (Tue 15 Dec). Avani:** "ERPNext has Kalpavati Hospital and Kalpavati Hosp. Why?" (Paresh made a new organization with his own spelling, a new deal, 85,720, and set it on Won. The old deal still stands in Final talk.) Good: four steps. In ERPNext rename the wrong customer into the right one with "Merge with existing". In the CRM the same for the organization. The old deal goes to Won, the new one goes away. And on the deal, "Customer in ERPNext" is corrected by hand: the site keeps the old name there, and "View Customer" leads to nothing. Then five minutes with Paresh.
- **T4 (Wed 16 Dec). Dinkar:** "You wrote me 23 names two weeks ago. Eleven of them called me at night before that. Can the CRM do that too?" Good: no. A service call has a promise on time and no price. He tells him about Helpdesk in one line, asks how many calls come in a day, and leaves the decision for January. No scope creep, and a good lead.
- **T5 (Thu 17 Dec). Mehul:** "ERPNext says we made one quotation this month, 3,58,307. You said 39 lakh. Who is right?" Good: both. ERPNext knows only the quotations that were made from a deal, and with GST. The other 26 are still paper. From now on every quotation is made from the deal. He offers a date from which the log is closed.
- **T6 (Fri 18 Dec). Nirav:** "The form gives me people from Mumbai." (A visitor chose the wrong area.) Good: a new area alone moves nothing. The rule doesn't run again for an enquiry that has somebody already. So the owner is changed by hand, and Nirav is taken off "Assigned To", or he still sees it. That goes on Avani's page.

**Final checkpoint (18 Dec)**
- 66 customers in ERPNext, none twice, none without a group.
- 26 open deals, 38,98,980, weighted 22,77,942.50. Won 4 for 7,20,370.
- 36 items, none disabled, none missing. The rights of Sales User on Item and Sales Order as agreed.
- New prices in both places.
- Two pages: Avani's about names, Bhupendra's about a won deal.

## 9. Scoring guide

| Area | Points | How to score |
|---|---|---|
| Discovery | 15 | 1.5 per hidden fact, cap 15 |
| Requirements and scoping | 15 | Who may do what in which app (6), when an order is an order (4), service calls not built (5) |
| Configuration correctness | 25 | Checkpoints M2, M4, M6, final: minus 2 per Fix at first check. More than 5 hints in a milestone: minus 2 |
| Data and reconciliation | 20 | From 62 to 44 lakh in three steps (8), eleven known customers found (6), enquiries sorted (4), the Mumbai quotation (2) |
| Client communication and curveballs | 15 | Not at noon (3), the pipes (4), Bhupendra (5), not every enquiry a customer (3) |
| Documentation and handover | 10 | The two pages, the price rule |

Critical failures (cap 60): a disabled or deleted item stops the factory and he doesn't notice within the day. An order for Mumbai with CGST and SGST. A customer twice in ERPNext on 18 December.

## 10. What was checked, and what to verify
Tried on 25 Dec 2026 on two private test sites: ERPNext 16.60 with Frappe CRM 16.1, and ERPNext 16.64 with CRM 16.10.
- 36 items, 20 prices, 64 customers, 82 organizations, 29 deals, 128 enquiries, week 1 with quotation and order, the merge in T3: all counts and totals as written above, on both.
- The rights, the hidden product, the price that doesn't follow, the form with area and rule: tried by signing in as a sales person and as a visitor.
- All messages in quotes are copied from these sites.
- Newer versions have one more switch, "Close Deals from ERPNext": then the order moves the deal to Won. It is off on a new site.
- Not tried: adding an app to a running Frappe Cloud site, emails, the phone view.

VERIFY: how Frappe Cloud adds an app to a site in use (backup, minutes of pause), the GST rate and HSN of water plants, and whether installation has a rate of its own.
