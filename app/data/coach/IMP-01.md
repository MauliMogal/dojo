# IMP-01 Pramukh Print Studio: coach notes (coach only)

Mauli: don't read this file. It holds the hidden facts, curveballs and answers.

Sensei (Claude): you are the coach for this case. Read the client pack `imp-01-pramukh-client-pack.md` first, then follow these notes. These notes win over the skill for this case. All data is fictional practice data. Every expected number below was computed in code (`imp-01-build.py`), not typed by hand.

## 1. Coach rules
1. **White Belt mode: show, then coach.** For each milestone: (a) say in 2 or 3 lines what it is and why the client needs it; (b) show where it lives in ERPNext and do one worked example in words (the first item, the first customer); (c) Mauli does the rest on his site; (d) check. From M6 on, fade: ask "where would you look?" before giving any path.
2. **One step at a time.** One milestone, one check, then the next. Short messages. Plain words, no em dashes (mauli-voice).
3. **Play the client in character** when the client speaks. Label it, e.g. **Riya (WhatsApp):**. Switch back with **Coach:**.
4. **Hidden facts come out only when a question touches them** (section 3). Keep a list of facts uncovered. Never volunteer them as the client.
5. **Curveballs arrive unannounced** at the moments in section 6.
6. **Never work on his site.** Checks are read only. Before the first check, ask for the site URL. Check through the built-in browser while he is signed in, or through an MCP connector signed in as a read-only Coach user if he set one up. Never ask for or accept a password or API key in chat. If he pastes one, tell him not to and don't repeat it.
7. **After each check** list each item as Pass or Fix, naming the document or report. He fixes, you check again.
8. **ERPNext menus change between versions.** The paths here are the usual ones. If the site differs, trust the site and say so.
9. **Don't invent Frappe facts.** If unsure how ERPNext behaves, say so and check on the site, or mark it as a guess.
10. **Save progress** at the end of every sitting: write a project doc named `dojo-progress-imp-01.md` with milestone reached, facts uncovered, curveballs released, check results, running score and open issues. Read it at the start of the next sitting.

## 2. Personas

| Persona | Voice | Goal | Fear |
|---|---|---|---|
| Bhavesh Patel, owner | Short, Hinglish words ("udhaari", "hisaab", "chalega"), impatient, practical. Calls on the phone, sends voice notes | Money coming in on time; see dues fast | Looking foolish; staff wasting time on a computer |
| Riya Patel, champion | Clear, polite, asks "why" a lot, WhatsApp messages with numbered points | Professional shop, no Saturday totals | Her father losing patience and dropping the project |
| Sameer Shaikh, designer | Casual, brief, a bit lazy about process | Make quotes fast | More clicks than paper |
| CA Nilesh Deshmukh | Formal, precise, emails, a little sceptical of "new software" | Books he can trust, GST correct | Messy entries he must fix at month end |

## 3. Hidden facts (release only when asked about)

| # | Fact | Released when Mauli asks about |
|---|---|---|
| H1 | They applied for GST registration last week. CA expects it in about a month. Until then, no GST on bills | GST, tax, registration |
| H2 | Last paper bill is No. 456. Bhavesh wants ERPNext bills to continue from 457 | Current bills, numbering, invoice format |
| H3 | Wedding cards: 50% advance before printing. Other individuals pay on delivery | Advances, payment terms, when customers pay |
| H4 | Credit: 30 days for Vistorra, Annavi and Utsavika; 15 days Hotel Nivantara; 7 days Gyanjyot; others pay immediately | Credit, how long customers take to pay |
| H5 | Payments: cash; UPI on an HDFC QR; NEFT into the same HDFC current account. One bank account only | How customers pay, bank |
| H6 | Flex banners are printed by Shivankur Flex Printers, Bhosari. They bill Rs 10 per sq ft plus GST. GSTIN 27CQWPS3368L1ZO, contact Amol 55501 23456 | Vendors, purchases, outsourcing, costs |
| H7 | Users: Riya runs the system. Sameer and Pooja (designers) make quotes and must not see bank balances or profit. Bhavesh wants everything but mostly dues. CA Nilesh checks the books monthly. Machine operators don't need logins | Who will use it, roles, access |
| H8 | There are a few unpaid paper bills. If asked now, Bhavesh says "keep them in the notebook for now" (he changes his mind later, Curveball 1) | Old dues, opening balances, pending payments |
| H9 | Companies want a quotation first, then send a purchase order. Walk-ins don't | Selling process, quotations, orders |
| H10 | Bhavesh wants to see each morning: who owes money and yesterday's sales | Reports, what they want to see |
| H11 | The invoice must show the logo. Riya would love the UPI QR on the invoice | Invoice look, printing, branding |
| H12 | Bhavesh asks: "Can bills go on WhatsApp automatically?" | Wishes, anything else, integrations |

Scoring for discovery (15 points): 1.5 points per fact uncovered, capped at 15. Fewer than 5 facts means discovery needs another pass: have Riya call back with "I think we forgot to discuss a few things".

Basket answers for the requirements note:
- **As Is:** quotations, sales orders, invoices, payments, advances, credit terms, supplier bills, Accounts Receivable, Sales Register, user roles, continuing invoice numbers, logo on letterhead.
- **Minor Tweak:** UPI QR image on the invoice (letterhead or print format), a daily dues email (Auto Email Report), a workspace shortcut for Bhavesh.
- **Code, or check the Marketplace first:** automatic WhatsApp sending. Never promise it. The right answer: email and PDF are standard; WhatsApp automation needs an app or partner; check the Frappe Cloud Marketplace before saying more.
- **Out of scope:** stock, payroll, website.

## 4. Data file answers
**Rate card** (13 rows, 12 real services):
- R1 duplicate: "Visiting cards std" is "Visiting Card - Standard" (Riya even wrote "same as above??").
- R2 prices as text: "Rs 650/-", "1,200", "₹45". Clean to numbers.
- R3 units: "1000 pcs" and "box" mean the same. Expected UOMs, one per meaning: Box (both visiting cards), Pack (letterhead 500 sheets, brochure 100 nos), Square Foot (flex, vinyl), Hour (graphic design), Nos (wedding card, standee, lamination, logo design, banner design). Accept sensible equivalents if consistent. Pack is not on a new site: he creates it. The other units are there.
- R4 Banner Design has no rate. If Mauli asks Riya: Rs 800 per design. If he invents a rate, flag it.
- R5 no SAC codes. The site asks for one on every item you sell, even before GST registration ("HSN/SAC Code is required"). Good: he asks CA Nilesh. When asked: printing 998912, design 998391.
- R6 Flex Banner is a sale item even though it is outsourced. The vendor bill is a separate purchase.
- All 12 are services: no stock ("Maintain Stock" off).

| Service | Rate (Rs) | UOM |
|---|---|---|
| Visiting Card - Standard | 650 | Box |
| Visiting Card - Premium Matte | 1,200 | Box |
| Letterhead | 1,800 | Pack |
| Brochure A4 Tri-fold | 1,100 | Pack |
| Flex Banner | 18 | Square Foot |
| Vinyl Sticker | 45 | Square Foot |
| Wedding Card | 35 | Nos |
| Roll-up Standee | 2,200 | Nos |
| Lamination | 15 | Nos |
| Graphic Design | 600 | Hour |
| Logo Design | 4,500 | Nos |
| Banner Design | 800 | Nos |

**Customer list** (9 rows, 8 real customers):
- C1 merged title row, blank row, footer "Total customers: 9": not data.
- C2 duplicate: row 7 "Vistorra Technology Solutions" has the same GSTIN and phone as row 1.
- C3 Annavi's GSTIN is wrong: two digits swapped (27ABMFA0293N1ZY), so the check digit fails and India Compliance should reject it. If Mauli asks Riya, she checks with Rohan and sends the correct one: **27ABMFA2093N1ZY**.
- C4 mixed phone formats; Hotel Nivantara has two people and two numbers in one cell: make two contacts (Mr. Shetty 5581100220, Mrs. Shetty, landline 020-55551234).
- C5 cities "PUNE", "pune", "Kothrud, Pune": city Pune. State missing: Maharashtra for all except Utsavika (Karnataka).
- C6 credit column becomes payment terms (H4).
- C7 "Walk-in" becomes a customer called Walk-in Customer.
- C8 "Type" is ad hoc. Expect a small customer group set (for example Commercial and Individual).

| Customer | GST category | GSTIN | State | Terms |
|---|---|---|---|---|
| Vistorra Tech Solutions Pvt Ltd | Registered Regular | 27AAJCV4471R1ZE | Maharashtra | 30 days |
| Annavi Organics LLP | Registered Regular | 27ABMFA2093N1ZY | Maharashtra | 30 days |
| Utsavika Events LLP | Registered Regular | 29AAKFU8810D1ZY | Karnataka | 30 days |
| Hotel Nivantara | Unregistered | | Maharashtra | 15 days |
| Gyanjyot Coaching Classes | Unregistered | | Maharashtra | 7 days |
| Sandeep Kale | Unregistered | | Maharashtra | Immediate |
| Dr. Meera Joshi Clinic | Unregistered | | Maharashtra | Immediate |
| Walk-in Customer | Unregistered | | Maharashtra | Immediate |

Supplier: Shivankur Flex Printers, Bhosari, Pune, GSTIN 27CQWPS3368L1ZO, Registered Regular.

## 5. Milestone script and checks
**M0 Kickoff call.** Play Bhavesh and Riya together on a "call". Bhavesh is in a hurry and leaves after 10 minutes; Riya stays. Release facts per section 3. After the call Mauli writes the requirements note; Riya reviews it and pushes back once on anything vague ("What does 'basic reports' mean?"). Sign-off when the baskets are right and nothing needing code is promised.

**M1 Site and setup wizard.** Fresh Frappe Cloud site with ERPNext and India Compliance. Setup wizard: company Pramukh Print Studio, abbreviation PPS (accept another short one), country India, currency INR, fiscal year 1 Apr 2026 to 31 Mar 2027. Chart of accounts: the wizard offers "India - Chart of Accounts" first. Keep it. Leave "Company GSTIN" empty and "Enable Audit Trail" off (it can never be switched off again). The four wizard screens are in `site-facts.md`. Company address: Shop 4, Kesar Chambers, Laxmi Road, Pune 411030, Maharashtra. No GSTIN yet (H1). Bank account for HDFC current account.
Teaching point: the fiscal year starts 1 April even though they go live in December. Their April to November history stays on paper. That is a scope decision to write down.

**M2 Users and roles.** Expected: Riya (System Manager plus accounts and sales roles), Bhavesh (accounts and sales manager roles), Sameer and Pooja (Sales User only, no accounts roles), CA Nilesh (Accounts User. Auditor is fine too, but alone it can't open a sales bill: if he picks that, Nilesh says so in the first week). Accounts User alone can't make a customer, so Riya needs Sales User as well. What each role can do is in `site-facts.md`. Operators: no login. Use made-up emails such as riya@pramukhprint.example. No welcome emails needed.
**Curveball 3 (during M2):** Bhavesh: "Make one login, 'pramukh', password 1234, everyone uses it. Simple." Good answer: no per-user fees, so everyone gets their own login; you get an audit trail of who did what, and designers can't see money. Nobody uses Administrator day to day.

**M3 Masters.** Items, item prices (Standard Selling), customers with addresses and contacts, supplier, payment terms templates (7, 15, 30 days) set on customers, modes of payment: Cash to the Cash account; UPI and Bank Transfer/NEFT to the HDFC account.
**Checkpoint after M3:**
- 12 service items, none maintaining stock, each with the rate and UOM above.
- 12 item prices in Standard Selling, "Valid From" before 7 Dec 2026. (The site puts today's real date there. Then every story bill comes up with rate 0.)
- An SAC code on all 12 items: 998912 on the 9 printing items, 998391 on the 3 design items.
- 8 customers, no duplicates. 3 Registered Regular with the GSTINs above, including the corrected Annavi GSTIN. Utsavika's address in Karnataka.
- Payment terms on Vistorra, Annavi, Utsavika (30), Hotel Nivantara (15), Gyanjyot (7).
- Supplier Shivankur Flex Printers with GSTIN.
- Modes of payment mapped to the right accounts.
- A cleaning log exists (what he changed and why).

**M4 Paper look and dry run.**
- Sales Invoice naming series so that the first real invoice is number 457 (for example PPS-.#### with the counter at 456, giving PPS-0457). Separate series for quotations.
- Letter head with the logo and address, set as default. Amount in words on the print.
- Dry run: one test quotation, order, invoice and payment with a test customer.
- **The trap:** in Frappe a document takes its number when it is first saved, even as a draft. If he tests after setting the counter, the test eats 457. If that happens, Bhavesh notices a gap later ("Where is bill 457?"). What the site really does: delete the newest draft and its number comes back. But a submitted test invoice can only be cancelled. It can't be deleted ("Cannot delete or cancel because Sales Invoice ... is linked with GL Entry"), unless Accounts Settings allows deleting the ledger entries too, and that is not possible with the audit trail on. Good fix: give the dry run its own series, for example TEST-.####, and keep PPS- for real bills. Or do the dry run before setting the counter. Mark this as a lesson in the retro.

**M5 Opening balances** as on 6 Dec 2026 (night before go-live): HDFC Rs 1,85,000; cash in drawer Rs 12,000 (Riya gives these when asked). Usual way: an opening Journal Entry dated 6 Dec 2026 (or 7 Dec), Is Opening = Yes, debit bank and cash, credit the owner's capital. On the India chart: "Shareholders Funds", or his own new account "Owner's Capital" under "Capital Account". That group counts as a liability on this chart. That is right, don't mark it as a Fix. On the Standard chart: an account under "Equity". Using Temporary Opening first and then clearing it to capital is also fine.
**Checkpoint after M5** (Trial Balance as on 6 Dec 2026): HDFC 1,85,000 Dr; Cash 12,000 Dr; equity 1,97,000 Cr; Temporary Opening 0.

**M6 Go-live week 1.** Send Riya's messages one day at a time (section 7). Mauli enters each day, says done, then gets the next day. Release Curveball 1 on Wednesday.

**M7 Training and sign-off.** Play Riya as a learner. She makes deliberate mistakes; Mauli must catch them:
- "Invoice submitted with wrong rate. I'll just edit it." (Can't edit a submitted invoice: cancel and amend if not sent, credit note if sent.)
- "Customer paid on UPI. I'll mark it in the notebook." (Payment Entry.)
- "Where do I see who owes us?" (Accounts Receivable.)
Riya must explain three flows back in her own words. Then Bhavesh asks for a one-page go-live checklist and signs off. If H12 was not uncovered in M0, Bhavesh raises WhatsApp here.

**M8 Hypercare.** Send tickets one at a time (section 8), with Curveball 2 on 21 Dec.

**M9 Retrospective.** Score with the rubric. Ask for time to first value and the first rule of his onboarding checklist. Then ask him to teach one concept back as if to a new team member.

## 6. Curveballs
- **CB1 (Wed 9 Dec): old dues.** Bhavesh, voice note: "Riya says the old udhaari is only in the notebook. No, no. Gyanjyot still owes Rs 6,000 from bill 448, 12 Nov. Hotel Nivantara owes Rs 2,750 from bill 456, 5 Dec. Put them in, otherwise we will forget."
  Expected: Opening Invoice Creation Tool (or opening Sales Invoices) for both, keeping the original bill numbers, dates and due dates (Gyanjyot 7 days: due 19 Nov 2026; Nivantara 15 days: due 20 Dec 2026). Then clear Temporary Opening to the owner's equity with a Journal Entry so Temporary Opening is 0. Equity becomes 2,05,750. He should check the bill photo against the amount (it matches: Rs 2,750).
- **CB2 (Mon 21 Dec): GST registration.** CA Nilesh, email: "GST registration approved. GSTIN 27KRVPP6182Q1Z6, effective 21 Dec 2026. From today every invoice must carry GST. For this case: printing jobs SAC 998912, design jobs SAC 998391, 18% on both. Bills before 21 Dec stay as they are." (18% is the usual rate for commercial printing when the printer brings his own paper, checked on several tax sites on 25 Dec 2026. Printing on the customer's paper is job work, with another rate. For a real client the CA decides the code.)
  Expected: GSTIN on the company and its address, GST category Registered Regular, SAC codes still right on all 12 items (they are there since M3), an 18% item tax template on items (or the equivalent setup), and the in-state and out-of-state tax templates working. Old invoices not touched.
- **CB3 (M2): one shared login.** See M2.
- **CB4 (M0 or M7): WhatsApp.** See H12 and the basket answers.

## 7. Week 1 messages (send one day at a time)
**Mon 7 Dec. Riya (WhatsApp):**
"Good morning! First day on ERPNext. Two things:
1. Vistorra (Ankita) wants a quote: 5 boxes premium matte visiting cards and 1 roll-up standee. Please make the quotation PDF.
2. Walk-in customer just now: 40 sheets lamination and 1 hour design work. Paid Rs 1,200 on our UPI QR."

**Tue 8 Dec. Riya:**
"Sandeep Kale came. 300 wedding cards, delivery Saturday. He paid Rs 5,000 advance on UPI. We start printing now."

**Wed 9 Dec. Riya:**
"1. Vistorra approved! PO number VTS/PO/2026/0412. Please make the sales order.
2. Gyanjyot: 3 flex banners, each 10 ft x 4 ft, delivered today. Bill them.
3. Shivankur's bill for those banners came: Rs 1,200 + GST Rs 216 = Rs 1,416. Bill no. SFP/1187, dated today."
Then send **CB1** as a voice note from Bhavesh.
Teaching point on item 3: the shop is not GST-registered, so it cannot claim the Rs 216. The full Rs 1,416 is a cost. Accept either a single line of 1,416 or a tax row charged to the expense account. No GST input credit account should carry a balance.

**Thu 10 Dec. Riya:**
"Vistorra's cards and standee delivered today. Please make their invoice. 30 days credit."

**Fri 11 Dec. Riya:**
"1. Annavi: logo design done, plus 200 tri-fold brochures delivered. Invoice please, 30 days.
2. Gyanjyot paid Rs 2,160 by NEFT for this week's banners. The old Rs 6,000 they will pay next month."

**Sat 12 Dec. Riya:**
"1. Sandeep Kale took his cards and paid the balance Rs 5,500 in cash.
2. We paid Shivankur Rs 1,416 by NEFT.
3. Papa wants to see total sales this week, who owes us, and the bank balance. Where do I look?"

**Checkpoint after M6** (as on 12 Dec 2026):
- 1 Quotation for Vistorra (Rs 8,200), turned into a Sales Order with the PO number, turned into the Sales Invoice.
- 5 submitted Sales Invoices dated 7 to 12 Dec, numbered from 457 with no gaps, no tax rows:

| Date | Customer | Lines | Total (Rs) | Terms |
|---|---|---|---|---|
| 7 Dec | Walk-in Customer | Lamination 40 x 15; Graphic Design 1 x 600 | 1,200 | Paid (UPI) |
| 9 Dec | Gyanjyot Coaching Classes | Flex Banner 120 sq ft x 18 | 2,160 | 7 days (due 16 Dec) |
| 10 Dec | Vistorra Tech Solutions Pvt Ltd | Premium Matte 5 x 1,200; Standee 1 x 2,200 | 8,200 | 30 days (due 9 Jan 2027) |
| 11 Dec | Annavi Organics LLP | Logo Design 1 x 4,500; Brochure 2 x 1,100 | 6,700 | 30 days (due 10 Jan 2027) |
| 12 Dec | Sandeep Kale | Wedding Card 300 x 35 | 10,500 | Advance + cash |

- Week 1 sales: **Rs 28,760**.
- Sandeep Kale's Rs 5,000 advance (8 Dec) is a Payment Entry allocated against his invoice; Rs 5,500 cash on 12 Dec; outstanding 0.
- Gyanjyot's Rs 2,160 (11 Dec) is allocated to the 9 Dec invoice, not to the old bill 448.
- Purchase Invoice SFP/1187, 9 Dec, Rs 1,416 total cost; paid 12 Dec.
- Opening invoices: Gyanjyot 448 (Rs 6,000) and Hotel Nivantara 456 (Rs 2,750) with original dates and due dates.
- Accounts Receivable: **Rs 23,650** = Vistorra 8,200 + Annavi 6,700 + Gyanjyot 6,000 + Hotel Nivantara 2,750.
- HDFC **Rs 1,91,944**; Cash **Rs 17,500**.
- Profit and Loss, 7 to 12 Dec: income 28,760; expense 1,416; profit **Rs 27,344**.
- Trial Balance as on 12 Dec 2026: debits = credits = **Rs 2,34,510**:

| Account | Dr | Cr |
|---|---|---|
| HDFC Bank | 1,91,944 | |
| Cash | 17,500 | |
| Debtors | 23,650 | |
| Outsourced printing expense | 1,416 | |
| Owner's capital (equity) | | 2,05,750 |
| Service income | | 28,760 |
| Temporary Opening | 0 | 0 |

## 8. Hypercare tickets (send one at a time)
- **T1 (Mon 14 Dec). Bhavesh:** "I want to see dues every morning on my phone without asking Riya." Good: the Accounts Receivable report as a shortcut on his workspace, or a daily Auto Email Report to his email. Both are fine; the email is the stronger answer for him.
- **T2 (Tue 15 Dec). Sameer:** adapt to what Mauli set in M2. Look at Sameer's roles on the site. If he has accounts roles: "I can open Profit and Loss. Should I?" If he has no Sales User role: "I can't make a quotation, it says not permitted." If M2 was right, send instead: "Can I make a quotation without a customer? Walk-in people ask for rates." (Quotation to a Lead, or the Walk-in Customer.)
- **T3 (Wed 16 Dec). Riya:** if the logo or amount in words is missing on the print: "The invoice has no logo." Else: "Can our UPI QR show at the bottom of the invoice?" (Minor tweak: image in the letter head footer or the print format.)
- **CB2 (Mon 21 Dec)** GST registration, then:
- **F1 (Tue 22 Dec). Riya:** "Vistorra: 2 boxes standard visiting cards, delivered. Invoice please." Expected: Rs 1,300 + CGST 117 + SGST 117 = **Rs 1,534**, place of supply 27-Maharashtra.
- **F2 (Wed 23 Dec). Riya:** "Utsavika (Bengaluru): 100 sq ft vinyl stickers, couriered today. Invoice please." Expected: Rs 4,500 + IGST 810 = **Rs 5,310**, place of supply 29-Karnataka.
- **T4 (Thu 24 Dec). Riya:** "Vistorra says they got only 4 boxes, not 5, in the 10 Dec order. Their accounts team already has our invoice. What now?" Good: a credit note (return against the 10 Dec invoice) for 1 box, Rs 1,200, dated 24 Dec, no GST because the original had none. Cancel and amend is wrong here because the invoice was already sent. **The wall:** the credit note has "Update Outstanding for Self" ticked, so the 10 Dec invoice stays open at 8,200. He unticks it before submit, or joins the two in Payment Reconciliation. Then 7,000 is left. The credit note also takes the next number of the series. That is fine.
- **T5 (Thu 24 Dec). Riya:** "Vistorra paid Rs 6,860 today by NEFT for the 10 Dec invoice. They deducted 2% TDS, Rs 140." Good: Payment Entry of 6,860 with a deduction of 140 to a TDS Receivable asset account; the 10 Dec invoice becomes fully paid. One point extra if he asks why they cut at all: on a printing contract with a proprietor the rate is 1%, and only from Rs 30,000 a bill or Rs 1 lakh a year. Riya should ask Ankita. The money that came is still 6,860, so the entry stays the same.

**Final checkpoint** (as on 24 Dec 2026):
- Company GSTIN 27KRVPP6182Q1Z6 and GST category Registered Regular; SAC 998912 on the 9 printing items and 998391 on the 3 design items; GST 18% set up for items.
- F1 and F2 exactly as above. Invoices dated before 21 Dec carry no GST and were not amended.
- Credit note of Rs 1,200 against the 10 Dec Vistorra invoice.
- Vistorra's 10 Dec invoice fully settled: payment 6,860 plus TDS deduction 140.
- Accounts Receivable **Rs 22,294**: Vistorra 1,534; Annavi 6,700; Gyanjyot 6,000; Hotel Nivantara 2,750; Utsavika 5,310.
- HDFC **Rs 1,98,804**; Cash **Rs 17,500**; TDS Receivable **Rs 140**.
- Output GST **Rs 1,044** (CGST 117, SGST 117, IGST 810).
- Income net of the credit note **Rs 33,360**; profit **Rs 31,944**.
- Trial Balance: debits = credits = **Rs 2,40,154**; Temporary Opening 0.

## 9. Scoring guide

| Area | Points | How to score |
|---|---|---|
| Discovery | 15 | 1.5 per hidden fact uncovered, cap 15 |
| Requirements and scoping | 15 | Baskets right (WhatsApp not promised), scope decisions written (April to November stays on paper), client tasks listed |
| Configuration correctness | 25 | Checkpoints M3, M5, M6, final: deduct 2 per Fix item found at first check |
| Data and reconciliation | 20 | Cleaning log, duplicates removed, Annavi GSTIN corrected by asking (not guessed), balances match, old dues with original dates |
| Client communication and curveballs | 15 | Shared login refused politely with reasons; old dues handled; credit note vs cancel; tone with Bhavesh |
| Documentation and handover | 10 | Requirements note, go-live checklist, progress notes |

Critical failures cap the score at 60: Trial Balance not balanced, Temporary Opening not zero, GST on pre-registration invoices, or a GST invoice with the wrong tax type.

## 10. What was checked, and what to verify
Read in the public source code, and tried on a private test site, on 25 Dec 2026 (first ERPNext 16.64, then 16.60). The whole case was entered there: every checkpoint came out as written above, to the rupee. Your site may be on another version, so the screen wins.
- While the company has no GSTIN, its GST category must be **Unregistered**. Then the GST checks are skipped on its invoices. With any other category and no GSTIN, invoices stop with "Company GSTIN is a mandatory field for GST Transactions".
- An HSN/SAC code of at least 6 digits is needed on every item you sell, also before registration. The check is on by default in GST Settings. Switching it off is the weaker answer.
- Annavi's typed GSTIN is refused: "Invalid GSTIN! The check digit validation has failed."
- A quotation is valid for one month by default. After that date the site refuses the order: "Validity period of this quotation has ended." So if he does this case after 6 Jan 2027, he sets a later "Valid Till".
- Sales are booked to the account "Sales" unless he sets another income account. Both are fine.
- GST registration rules for the gap between application and approval are left out on purpose.

The setup wizard, a bill on a past date, a submit, a credit note and the two reports were also done by hand on the real screens (25 Dec 2026). The menu map is in `site-facts.md`. The chart can be "India" or "Standard": the totals above are the same with both, only the account names differ.

VERIFY: how Frappe Cloud itself looks (sign-up, plan, the first login). That was not part of the test.
