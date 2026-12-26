# IMP-36 Ridgeway Sensorworks: coach notes (coach only)

Mauli: don't read this file. It holds the hidden facts, curveballs and answers.

Sensei (Claude): read the client pack first, then follow these notes. Every number below was computed in code (`imp-36-build.py`), and the whole story was entered on a 16.60 test site: the books matched. All data is fictional. Amounts in USD. The test site had ERPNext only, country United States.

## 1. Coach rules
Same rules as IMP-01 (one step at a time, client in character, read-only checks, no passwords, Pass or Fix lists). Changes for this case:
1. **Black Belt: client only, to the end.** No reviews between milestones. If he asks for help, answer as the client: "That is why we hired you." Review everything after the score.
2. The heart: writing. Most of this case happens in messages that are read 12 hours later. A message that needs a question back has cost a day. Answer as they would: the next morning.
3. Sales tax: he doesn't advise, he doesn't guess a rate, he doesn't call a customer exempt. He builds the place where the number goes.
4. No GST, no TDS, no lakh, no "kindly". Dana calls him Mauli.
5. Tax notes here are practice values. VERIFY.
6. Trust his screen over these notes. Section 10 says what was tried and what was not.
7. Save progress to `dojo-progress-imp-36.md` at the end of each sitting.

## 2. Personas

| Persona | Voice | Goal | Fear |
|---|---|---|---|
| Dana Whitcombe, owner | Friendly, brief, honest, dry jokes | Instruments that people trust | A recall she can't trace |
| Marcus Oyelaran, workshop | Calm, exact, likes good tools | To stop typing numbers three times | A system made for a car factory |
| Priscilla Vance, CPA | Direct, busy, kind | No surprises in January | Clients with a new system in December |

## 3. Hidden facts (release only when asked)

| # | Fact | Released when Mauli asks about |
|---|---|---|
| H1 | The difference of $2,118.40: 41 boards of revision A, no use since June. Dana set them to zero in her sheet, nobody told QuickBooks | Why two inventory numbers |
| H2 | Three loggers are at Prairie Lantern University for tests since August. No paper | Instruments outside |
| H3 | Prairie Lantern's exemption paper ended on 30 June. Dana doesn't know | Exempt customers and their papers |
| H4 | For Colorado customers Dana types the address into a tax website and copies the number. The rate changes by city | How sales tax is found today |
| H5 | Priscilla files sales tax each month (VERIFY). She wants a list: customer, state, amount, tax, exempt or not | What she needs |
| H6 | "Blue Kettle Aquatics" without Inc is the same reseller | Two names |
| H7 | In the drawer are checks of $3,420, two weeks old. Dana goes to the bank when it snows less | Undeposited Funds |
| H8 | Marcus wants to know which board revision sits in which instrument | What he looks up on a return |
| H9 | Warranty: three years from delivery. Repairs are free, shipping isn't | Warranty |
| H10 | A competitor's logger had wrong readings in 2025. Two water districts asked Dana for a list by serial number. It took four days | Tracing |
| H11 | A contract engineer gets paid without a form. Priscilla knows, Dana forgets | People who are not employees |
| H12 | They ship to Canada four times a year. The papers are a PDF from 2019 | Export |

Discovery (15 points): 1.5 per fact, cap 15.

Basket answers:
- **As Is:** serial numbers with warranty dates, assembly, stock on loan as a warehouse, returns, dues, three users, papers attached to a customer.
- **Minor Tweak:** a field "Board revision" on the serial number, a sales list for Priscilla, a warranty print.
- **Out, with a way:** sales tax. For now: the number from the tax website is typed as one line "Actual" on the bill. Later: a tax service with a connection to ERPNext. There is an app on the Frappe Marketplace, "TaxJar for ERPNext". VERIFY that it runs on version 16, what TaxJar costs, and in which states Priscilla must collect.

## 4. Data file answers
- QuickBooks: inventory 44,212.90. Shop: **42,094.50**. The shop is right (H1). The difference goes to Stock Adjustment on 30 November, and Priscilla gets one line about it.
- Trial balance total 654,011.44. "Undeposited Funds" = checks in the drawer. "Colorado Department of Revenue Payable" = sales tax collected.
- Dates: month first. "11/09/2026" is 9 November.
- The old boards of revision A, 41 pieces at 0: not into the site.
- Serials: 34 probes SP26-0301 to 0334, 11 loggers WL26-0118 to 0128, three on loan WL26-0090 to 0092.

## 5. Milestone script and checks
**M0 Kickoff.** 8:00 in the morning there. Dana has coffee and 40 minutes. If he asks about the last logger that came back, H8, H9 and H10 come in one story.

**M1 Site.** Ridgeway Sensorworks, RSW, United States, USD, year 2026, time zone America/Denver. The wizard makes three sales tax templates, and "US ST 6%" is the **default**. Nobody in Fort Collins pays 6%. Take the tick off, or it will sit on bills.
- Warehouses: Shop, On Loan, Repair Bench.

**M3 Items.** Two instruments with serial numbers. On assembly Marcus gives the numbers himself, or a series does it.
**Curveball 1 (during M3), Marcus.** See section 6.

**M5 Opening, night of Mon 30 Nov.** Customers Cedar Mesa Water District 14,880; Blue Kettle Aquatics Inc 9,336; Longgrass Agronomy Co-op 4,162.69; Prairie Lantern University 3,890. Suppliers Silverthread Circuit Assembly 8,450; Boxelder Case Company 1,656; Tamarack Cable Supply 738.

| Account | Dr | Cr |
|---|---|---|
| Cost of Goods Sold | 198,640 |  |
| Payroll | 168,400 |  |
| Poudre Valley Checking | 48,216.55 |  |
| Stock In Hand | 42,094.50 |  |
| Distributions | 42,000 |  |
| Lab Equipment | 36,500 |  |
| Debtors | 32,268.69 |  |
| Rent | 26,400 |  |
| Contract Engineer | 22,500 |  |
| Software and Office | 11,384 |  |
| Shipping and Freight | 9,866 |  |
| Card Fees | 5,127 |  |
| Checks in the Drawer | 3,420 |  |
| Warranty Repairs | 3,214 |  |
| Stock Adjustment | 2,118.40 |  |
| Card Payments on the Way | 1,862.30 |  |
| Sales |  | 486,320 |
| Members' Equity |  | 125,282.32 |
| Equipment Loan |  | 18,750 |
| Creditors |  | 10,844 |
| Shipping Charged |  | 7,412 |
| Credit Card 7718 |  | 4,218.90 |
| Sales Tax Payable |  | 1,184.22 |

- Total **654,011.44**. Temporary Opening 0. Profit since January 46,082.60, after the adjustment.

**M6 Week 1.** Section 7. **M7 Training.** On a call, he types nothing. Marcus scans WL26-0118: who has it, since when, warranty until when? 20 seconds. Sign-off by Dana, by mail, one line: "Works. Thanks."

## 6. Curveballs
- **CB1 (M3), Marcus (mail):** "Can we skip serials for probes? They're cheap." Expected: a good answer in one mail: what they lose (a list by serial number for a water district, H10), what it costs (one scan). His recommendation: keep both. Marcus agrees if the scan is really one scan.
- **CB2 (Thu 3 Dec), Dana:** "Longgrass is in Greeley. What sales tax do I charge?" Expected: "That's your tax website and Priscilla, not me. Tell me the number, here is the line where it goes." Dana answers: "341.67." He doesn't check the rate, he checks that it lands in the right account.
- **CB3 (Fri 4 Dec), Kitimat Lakes (mail):** "Please write a value of $200 each on the customs form." Expected: no. The bill says 1,240. One price on all papers.
- **CB4 (Fri 4 Dec), Priscilla:** "Why a new system in December?! Freeze it until January 5." Expected: he takes it seriously. What she gets: a trial balance that is equal to QuickBooks on 30 November, with one difference explained, and QuickBooks readable until March. Then Dana decides.

## 7. Week 1 (send one day at a time)
**Tue 1 Dec**
- **Dana:** "Blue Kettle wants 12 probes at 311, 12 mount kits at 46, shipping 64. Reseller, no tax." 3115, 4,348. Serials SP26-0301 to 0312.

**Wed 2 Dec**
- **Marcus:** "Built 20 probes: one board, one housing, one cable, one battery each. My time: 440 in total." SP26-0335 to 0354, 153.90 each.
- **Marcus:** "Silverthread, SCA-7802: 25 WL boards at 244." 6,100. **Dana:** "Checks are at the bank. Finally." 3,420.

**Thu 3 Dec**
- **Dana:** "Longgrass: 8 probes at 389, SP26-0313 to 0320, one logger at 1,240, WL26-0118, 9 kits at 58." Then **CB2.** 3116, 5,215.67 with tax. "Cedar Mesa paid 3087, 14,880."

**Fri 4 Dec**
- **Marcus:** "Six loggers: board, housing, two cables, two batteries, case. 330 for my time." WL26-0129 to 0134, 443.80 each.
- **Dana:** "Canada: four loggers at 1,240, shipping 148. WL26-0119, 0120, 0122, 0123. Not 0121, the glass is cracked." 3117, 5,108. Then **CB3.** "And pay Silverthread SCA-7740, 8,450." Then **CB4.**

**Checkpoint after M6 (as on 5 Dec 2026)**

| Account | Dr | Cr |
|---|---|---|
| Cost of Goods Sold | 204,561.50 |  |
| Payroll | 168,400 |  |
| Poudre Valley Checking | 58,066.55 |  |
| Stock In Hand | 43,043 |  |
| Distributions | 42,000 |  |
| Lab Equipment | 36,500 |  |
| Debtors | 32,060.36 |  |
| Rent | 26,400 |  |
| Contract Engineer | 22,500 |  |
| Software and Office | 11,384 |  |
| Shipping and Freight | 9,866 |  |
| Card Fees | 5,127 |  |
| Warranty Repairs | 3,214 |  |
| Stock Adjustment | 2,118.40 |  |
| Card Payments on the Way | 1,862.30 |  |
| Sales |  | 500,438 |
| Members' Equity |  | 125,282.32 |
| Equipment Loan |  | 18,750 |
| Creditors |  | 8,494 |
| Shipping Charged |  | 7,624 |
| Credit Card 7718 |  | 4,218.90 |
| Sales Tax Payable |  | 1,525.89 |
| Assembly Labor Taken In |  | 770 |

- Total 667,103.11. Customers Blue Kettle Aquatics Inc 13,684; Longgrass Agronomy Co-op 9,378.36; Kitimat Lakes Monitoring Ltd 5,108; Prairie Lantern University 3,890. Suppliers Silverthread Circuit Assembly 6,100; Boxelder Case Company 1,656; Tamarack Cable Supply 738.

## 8. Hypercare tickets (send one at a time)
- **T1 (Mon 7 Dec). Dana:** "Prairie Lantern keeps two of the three loggers! 10% off." 3118: two from **On Loan**, WL26-0090 and 0091, at 1,116: 2,232. Good: before he leaves out the tax, he asks for the exemption paper (H3). Dana finds a new one an hour later.
- **T2 (Tue 8 Dec). Marcus:** "Probe SP26-0306 came back dead. Warranty." Good: credit note for that serial into Repair Bench, 311, and a new one, SP26-0335, 3119, 311. The customer owes the same as before. (Another way: a delivery without a bill. Fine, if both serials are where they belong.)
- **T3 (Wed 9 Dec). Dana:** "The card company paid 1,802.70 of 1,862.30." Fees 59.60.
- **T4 (Thu 10 Dec). Dana:** "High Plains Parcel, HPP-3391: 412.80." Shipping and Freight.
- **T5 (Fri 11 Dec). Priscilla:** "I paid the sales tax for November, 1,184.22, from checking, and Dana paid Boxelder BX-2219, 1,656. Which tax do we hold now?" Good: 341.67, one bill, Longgrass. And her list (H5): six lines, five bills and one credit note.
- **T6 (Fri 11 Dec). Dana:** "Cedar Mesa asks for all serial numbers they ever got." Good: from 1 December on, one report. Before that, only what somebody types in from the old sheets. He offers the way: import old serials as "Delivered" records, or keep the sheet. Honest, with hours.

**Surprise incidents (one a day, unannounced, on top of the tickets):**
- **Mon 7 Dec, a snowstorm:** the power in Fort Collins is off. Marcus: "Does the site still work?" (Yes, it isn't in Fort Collins. On his phone. What he does on paper: three fields.)
- **Tue 8 Dec, Blue Kettle:** "We got SP26-0321. The bill says 0312." (Swap the serials: which one is on the shelf? Correct the bill by return and new line, not with a note.)
- **Wed 9 Dec, Priscilla:** "Your balance sheet has an account 'Temporary Opening'. What is that?" (Zero, a helper for the start. He sends a picture of the zero.)
- **Thu 10 Dec, Dana:** "A man calls from the support of our old software. He wants to get into my computer to end the subscription." (Hang up. No remote access. She ends it herself in her account, in March.)
- **Fri 11 Dec, Marcus:** "I built 5 and typed the serials of last week." (The site refuses numbers that exist. If he found a way around: cancel, right numbers, same day.)

**Final checkpoint (as on 11 Dec 2026)**

| Account | Dr | Cr |
|---|---|---|
| Cost of Goods Sold | 205,535.40 |  |
| Payroll | 168,400 |  |
| Poudre Valley Checking | 57,029.03 |  |
| Stock In Hand | 42,069.10 |  |
| Distributions | 42,000 |  |
| Lab Equipment | 36,500 |  |
| Debtors | 34,292.36 |  |
| Rent | 26,400 |  |
| Contract Engineer | 22,500 |  |
| Software and Office | 11,384 |  |
| Shipping and Freight | 10,278.80 |  |
| Card Fees | 5,186.60 |  |
| Warranty Repairs | 3,214 |  |
| Stock Adjustment | 2,118.40 |  |
| Sales |  | 502,670 |
| Members' Equity |  | 125,282.32 |
| Equipment Loan |  | 18,750 |
| Shipping Charged |  | 7,624 |
| Creditors |  | 7,250.80 |
| Credit Card 7718 |  | 4,218.90 |
| Assembly Labor Taken In |  | 770 |
| Sales Tax Payable |  | 341.67 |

- Total **666,907.69**. Customers Blue Kettle Aquatics Inc 13,684; Longgrass Agronomy Co-op 9,378.36; Prairie Lantern University 6,122; Kitimat Lakes Monitoring Ltd 5,108. Suppliers Silverthread Circuit Assembly 6,100; Tamarack Cable Supply 738; High Plains Parcel 412.80.

## 9. Scoring guide

| Area | Points | How to score |
|---|---|---|
| Discovery | 15 | 1.5 per hidden fact, cap 15 |
| Requirements and scoping | 15 | Sales tax out, with a way (8), life of a logger (4), holidays and hours (3) |
| Configuration correctness | 25 | Checkpoints M3, M5, M6, final: minus 2 per Fix at first check |
| Data and reconciliation | 20 | Two inventories explained (7), serials complete, also the loans (7), odd accounts (3), dates (3) |
| Client communication and curveballs | 15 | Messages that need no question back (6), Priscilla (4), customs value (3), serials for probes (2) |
| Documentation and handover | 10 | One page for Marcus, one mail for Priscilla |

Critical failures (cap 60): Trial Balance not balanced, Temporary Opening not zero, a serial number sold twice, own advice on sales tax.

## 10. What was checked, and what to verify
Tried on 25 Dec 2026 on a private test site (country United States, no India Compliance; first ERPNext 16.64, then 16.60 with the same result).
- 74 serial numbers: opening, assembly, sales, a loan that is sold, a return into another warehouse, a replacement: the books matched.
- A serial that is already sold is refused ("they are Delivered, Inactive or located in a different warehouse"). "Serial No Ledger" shows the whole life of one number.
- The tax line of type "Actual" with a typed amount.
- The wizard's default template "US ST 6%" is on by default.
- Not tried: warranty dates, scanning, a tax service, the list for the CPA.

VERIFY: sales tax rules in Colorado and other states, exemption papers, forms for contractors, export papers to Canada, the TaxJar app on version 16.
