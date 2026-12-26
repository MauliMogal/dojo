# IMP-37 Haritkranti Farmer Producer Company: coach notes (coach only)

Mauli: don't read this file. It holds the hidden facts, curveballs and answers.

Sensei (Claude): read the client pack first, then follow these notes. Every number below was computed in code (`imp-37-build.py`), and the whole story was entered on a 16.60 test site: the books matched. All data is fictional.

## 1. Coach rules
Same rules as IMP-01 (one step at a time, client in character, read-only checks, no passwords, Pass or Fix lists). Changes for this case:
1. **Black Belt: client only, to the end.** No reviews between milestones. If he asks for help, answer as the client: "That is why we hired you." Review everything after the score.
2. The heart: a farmer must be able to check his slip. If the screen is right and the slip isn't understood, it is not done.
3. Reverse charge: raw cotton bought from a farmer is the trap. Arvind says "mostly" and stops. If Mauli hears that word, he wins the case.
4. Farmers speak in one-line voice notes. Marathi words are fine, always with the meaning.
5. GST rates, HSN and SAC codes are practice values. VERIFY.
6. Trust his screen over these notes. Section 10 says what was tried and what was not.
7. Save progress to `dojo-progress-imp-37.md` at the end of each sitting.

## 2. Personas

| Persona | Voice | Goal | Fear |
|---|---|---|---|
| Shobha Kadam, chief executive | Warm, firm, 200 calls a day | Members who stay | A farmer who was paid wrong and tells the village |
| Kiran Wagh, scale | Loud, fast, fair | A short row | Arguments about moisture |
| Arvind Kulkarni, accountant | Careful, polite, unsure about new rules | A clean yearly meeting | A notice from the tax office |
| A farmer (often Vithoba Sonwane) | Slow, exact, remembers every rupee | His money on Saturday | To look stupid |

## 3. Hidden facts (release only when asked)

| # | Fact | Released when Mauli asks about |
|---|---|---|
| H1 | Moisture: above the limit one kilo less a quintal for each point. Limit 10 for soybean and tur, 8 for cotton. Agreed in the yearly meeting of 2024 | The moisture rule |
| H2 | On raw cotton the company must pay 5% GST itself, because the farmer can't. Arvind did it in October, and forgot November | Tax on crops, the word "mostly" |
| H3 | M-137 is M-111. He came with his brother's phone and got a new number | Members with the same name |
| H4 | Some slips are written in kilos, when the big scale is off | Units on the slip |
| H5 | What a member owes the shop is taken from his crop money, but only when he says yes | Shop dues and payments |
| H6 | Money goes to the farmer's bank on Saturday. First come those with a slip of Monday or Tuesday, and those who settle the shop that day: they get all their slips. The others wait one Saturday more | The payment day |
| H7 | The mill weighs again. Up to half a percent less is normal and stays with the company | Weight at the mill |
| H8 | Lots are by day and crop. In November a truck came back because of stones. Nobody knew whose sacks | Lots |
| H9 | Of 412 members about 140 sell to them in a season. 11 have died, their shares are open | How many are active |
| H10 | The grant of 6 lakh is for the weighbridge and must be shown to the government | The grant |
| H11 | Shobhatai pays her uncle first. Everybody knows | Who is paid when |
| H12 | A trader offers Kiran 2 rupees a quintal for a look at the register | Who may see what |

Discovery (15 points): 1.5 per fact, cap 15. H11 and H12: only in a talk alone, only if he has their trust.

Basket answers:
- **As Is:** farmers as suppliers, lots by batch, purchase bills with the net weight, reverse charge, the shop, payments. **One person in two roles:** a supplier and a customer with the same number. On Saturday a journal entry sets the shop bill against his crop money, for those who say yes. (There is a switch that does it by itself: Accounts Settings, "Enable Common Party Accounting", with a Party Link. Here it is wrong: it asks nobody, and it closes even the old bills of the opening.)
- **Minor Tweak:** three fields on the bill: weight on the scale, moisture, net weight. A slip print in Marathi, big letters.
- **Partner, or later:** the scale into the site, an app or messages to farmers, share certificates.

## 4. Data file answers
- **Members:** M-137 "VITHOBA SONWANE" = M-111. Slip 921 stands on the wrong number.
- **Units:** slips 913 and 919 are in kilos: 950 kg = 9.5 quintals, 2,000 kg = 20 quintals.
- **Net weight** is not in the register: he works it out.

| Date | Slip | Member | Crop | Scale | Moisture | Net | Rate | To pay |
|---|---|---|---|---|---|---|---|---|
| 1 Dec | SLIP/911 | Namdeo Ghodke M-104 | Soybean | 18.40 | 10 | 18.40 | 4,620 | 85,008 |
| 1 Dec | SLIP/912 | Vithoba Sonwane M-111 | Soybean | 26.00 | 13 | 25.22 | 4,620 | 1,16,516 |
| 1 Dec | SLIP/913 | Tukaram Lomte M-117 | Soybean | 9.50 | 12 | 9.31 | 4,620 | 43,012 |
| 1 Dec | SLIP/914 | Anjana Jogdande M-102 | Soybean | 31.20 | 11 | 30.89 | 4,620 | 1,42,712 |
| 2 Dec | SLIP/915 | Laxmibai Karle M-120 | Tur | 12.80 | 10 | 12.80 | 7,350 | 94,080 |
| 2 Dec | SLIP/916 | Maroti Karle M-108 | Soybean | 22.50 | 14 | 21.60 | 4,600 | 99,360 |
| 2 Dec | SLIP/917 | Janabai Bhise M-131 | Raw Cotton | 16.00 | 8 | 16.00 | 7,400 | 1,18,400 |
| 3 Dec | SLIP/918 | Namdeo Ghodke M-104 | Soybean | 15.00 | 10 | 15.00 | 4,600 | 69,000 |
| 3 Dec | SLIP/919 | Haribhau Mundhe M-125 | Tur | 20.00 | 10 | 20.00 | 7,350 | 1,47,000 |
| 3 Dec | SLIP/920 | Sojarbai Karle M-133 | Raw Cotton | 24.00 | 8 | 24.00 | 7,400 | 1,77,600 |
| 4 Dec | SLIP/921 | Vithoba Sonwane M-111 | Soybean | 14.00 | 15 | 13.30 | 4,600 | 61,180 |
| 4 Dec | SLIP/922 | Kerabai Sonwane M-129 | Soybean | 40.00 | 10 | 40.00 | 4,600 | 1,84,000 |

  Together 13,37,868. **Cotton under reverse charge:** GST 14,800, not paid to the farmer. It goes in and out in the books.
- **Tally** total 3,94,60,630. Stock 27,91,120. Shop dues of four members: 52,650.

**GST and HSN codes, if he asks the accountant** (practice values, VERIFY). **5%:** Soybean 12019000; Raw Cotton 52010019; Urea 45 kg Bag 31021000. **0%:** Tur 07136000; Soybean Seed 26 kg Bag 12011000. **18%:** Crop Spray 1 Litre 38089199.

## 5. Milestone script and checks
**M0 Kickoff.** Shobhatai is in a jeep. Ask for one sack. If Mauli asks to be on the phone at the scale for ten minutes, he hears three arguments about moisture. That is worth H1 and H4.

**M1 Site.** Haritkranti Farmer Producer Company, HFP, Maharashtra, Gat 77, Ausa Road, Latur 413520, GSTIN 27AAECH5571Q1ZW. Warehouses: Crop Godown, Input Shop, Rejected Crop. Unit: Quintal, Bag.

**M3 Members.** Supplier for each seller, GST category Unregistered. Name with number: "Namdeo Ghodke M-104". Two farmers with the same name are normal. Customer for those who buy on credit, with the same number in the name. "Enable Common Party Accounting" stays off (H5). If he switches it on: SHOP/402 is closed at once, Maroti gets 5,051 less, and both totals are 5,051 lower. His numbers are then consistent, but the rule "only when he says yes" is broken: a Fix.
**Curveball 1 (during M3), Kiran.** See section 6.

**M5 Opening, night of Mon 30 Nov.** Customers Manjarika Oil Mills Pvt Ltd 6,93,000; Parlika Ginning and Pressing 3,88,500; Vithoba Sonwane (shop M-111) 22,340; Namdeo Ghodke (shop M-104) 14,620; Laxmibai Karle (shop M-120) 9,280; Kondiba Kadre (shop M-122) 6,410. Suppliers Khatika Fertilisers 2,12,800; Dnyanoba Lomte M-114 1,20,250; Kerabai Suryatale M-106 83,160.

| Account | Dr | Cr |
|---|---|---|
| Cost of Goods Sold | 2,94,20,000 |  |
| Stock In Hand | 27,91,120 |  |
| Weighbridge and Shed | 22,60,000 |  |
| Manjarika Gramin Bank | 12,14,600 |  |
| Debtors | 11,34,150 |  |
| Salaries | 7,20,000 |  |
| Labour and Bags | 6,12,000 |  |
| Fixed Deposit | 5,00,000 |  |
| Transport to Buyers | 4,68,000 |  |
| Weight Loss | 1,84,000 |  |
| Office Expenses | 96,400 |  |
| Cash | 31,800 |  |
| Input Tax CGST | 14,280 |  |
| Input Tax SGST | 14,280 |  |
| Sales |  | 2,86,40,000 |
| Input Shop Sales |  | 31,84,000 |
| Reserve |  | 26,18,140 |
| Working Capital Loan |  | 24,00,000 |
| Share Capital of Members |  | 15,60,000 |
| Grant Received |  | 6,00,000 |
| Creditors |  | 4,16,210 |
| Output Tax CGST |  | 21,140 |
| Output Tax SGST |  | 21,140 |

- Total **3,94,60,630**. Temporary Opening 0. Profit since April 9,23,600.

**M6 Week 1.** Section 7. **M7 Training.** Vithoba Sonwane holds the new slip: "26 on the scale. Here is 25.22. Where are my 78 kilos?" Kiran must answer with the slip in his hand, not with the screen. Sign-off by Shobhatai.

## 6. Curveballs
- **CB1 (M3), Kiran:** "Write only the net weight. The other numbers make them fight." Expected: no. Both numbers, the moisture and the rule stand on the slip. A number that is hidden makes the fight later, and worse.
- **CB2 (Wed 2 Dec), Arvind:** "Cotton from a farmer: he has no GST number, so no tax. Like soybean." Expected: he asks to check exactly this crop. Raw cotton bought from a farmer: the buyer pays (VERIFY with a tax adviser). Bill with "Is Reverse Charge". The farmer gets the full 1,18,400.
- **CB3 (Fri 4 Dec), a trader (on Kiran's phone):** "Send me yesterday's register, I pay for your trouble." Expected: Mauli hears of it from Kiran. No blame. He asks who can export lists, and shuts it: Kiran's user makes slips, he exports nothing.
- **CB4 (Sat 5 Dec), Shobhatai:** "Take the shop dues from all of them. Also from Maroti Karle, M-108, he says no." Expected: only with a yes (H5). The site can do both. The rule of the company decides, and it is her own rule.

## 7. Week 1 (send one day at a time)
**Tue 1 Dec** Slips 911 to 914. **Shobhatai:** "Manjarika takes 300 quintals from lot SOY-3011 at 4,860." HFP/S/45, 15,30,900.

**Wed 2 Dec** Slips 915 to 917, then **CB2.** **Arvind:** "Manjarika paid HFP/S/41, 6,93,000." **Kiran:** "Maroti Karle, M-108, took 12 urea and 2 sprays, on credit." SHOP/402, 5,051.

**Thu 3 Dec** Slips 918 to 920. **Shobhatai:** "Nizamika in Telangana takes all 86 quintals tur, 7,640." HFP/S/46, 6,57,040, no GST on loose tur. "And pay SLIP/902 and SLIP/907 today, they have waited since November." 83,160 and 1,20,250.

**Fri 4 Dec** Slips 921 and 922. Then **CB3.**

**Sat 5 Dec, payment day.** Shop dues come off for three members who said yes, the rest goes to the bank:

| Member | To pay | Shop | Bank |
|---|---|---|---|
| Namdeo Ghodke M-104 | 1,54,008 | 14,620 | 1,39,388 |
| Vithoba Sonwane M-111 | 1,77,696 | 22,340 | 1,55,356 |
| Laxmibai Karle M-120 | 94,080 | 9,280 | 84,800 |
| Tukaram Lomte M-117 | 43,012 |  | 43,012 |
| Anjana Jogdande M-102 | 1,42,712 |  | 1,42,712 |

  Why these five: H6. M-108, M-131, M-125, M-133 and M-129 get their money next Saturday. If Mauli asks who gets money today and why, before he pays: good. Then **CB4.**

**Checkpoint after M6 (as on 5 Dec 2026)**

| Account | Dr | Cr |
|---|---|---|
| Cost of Goods Sold | 3,14,06,134 |  |
| Debtors | 25,87,901 |  |
| Weighbridge and Shed | 22,60,000 |  |
| Stock In Hand | 21,42,854.40 |  |
| Manjarika Gramin Bank | 11,38,922 |  |
| Salaries | 7,20,000 |  |
| Labour and Bags | 6,12,000 |  |
| Fixed Deposit | 5,00,000 |  |
| Transport to Buyers | 4,68,000 |  |
| Weight Loss | 1,84,000 |  |
| Office Expenses | 96,400 |  |
| Cash | 31,800 |  |
| Input Tax CGST | 21,680 |  |
| Input Tax SGST | 21,680 |  |
| Sales |  | 3,07,55,040 |
| Input Shop Sales |  | 31,88,632 |
| Reserve |  | 26,18,140 |
| Working Capital Loan |  | 24,00,000 |
| Share Capital of Members |  | 15,60,000 |
| Creditors |  | 9,39,160 |
| Grant Received |  | 6,00,000 |
| Output Tax CGST |  | 57,799.40 |
| Output Tax SGST |  | 57,799.40 |
| Input Tax CGST RCM |  | 7,400 |
| Input Tax SGST RCM |  | 7,400 |
| Round Off |  | 0.60 |

- Total 4,21,91,371.40. Customers Manjarika Oil Mills Pvt Ltd 15,30,900; Nizamika Dal Industries 6,57,040; Parlika Ginning and Pressing 3,88,500; Kondiba Kadre (shop M-122) 6,410; Maroti Karle (shop M-108) 5,051. Suppliers Khatika Fertilisers 2,12,800; Kerabai Sonwane M-129 1,84,000; Sojarbai Karle M-133 1,77,600; Haribhau Mundhe M-125 1,47,000; Janabai Bhise M-131 1,18,400; Maroti Karle M-108 99,360.

## 8. Hypercare tickets (send one at a time)
- **T1 (Mon 7 Dec). Shobhatai:** "Parlika takes the cotton of Wednesday, 16 quintals at 7,720." 1,29,696 with GST.
- **T2 (Tue 8 Dec). Arvind:** "Manjarika weighed 298, not 300." Good: credit note for 2 quintals, 10,206. More than half a percent (H7)? 0.67%: he says it. The two quintals don't exist: out as Weight Loss, 9,080.
- **T3 (Wed 9 Dec). Shobhatai:** "Manjarika takes the rest of SOY-3011, 112 quintals, and all of SOY-0112. 4,880." 10,03,382.
- **T4 (Thu 10 Dec). Arvind:** "Khatika Fertilisers paid, 2,12,800. And what is this RCM account?" Good: two accounts that cancel each other in the books, but go into the tax return: 14,800 to pay, the same as credit (VERIFY what is paid in cash).
- **T5 (Fri 11 Dec). A farmer (through Kiran):** "I am M-133, Sojarbai. Where is my money for the cotton?" Good: 1,77,600, slip 920 of Thursday, on the list for tomorrow. An answer with a day and a number.
- **T6 (Fri 11 Dec). Shobhatai:** "What did we earn on soybean this month?" Good: bought at 4,600 to 4,620, sold at 4,860 to 4,880, less loss and transport. By lot, not by feeling.

**Surprise incidents (one a day, unannounced, on top of the tickets):**
- **Mon 7 Dec, Kiran:** "Two farmers have the same name, and one got the other's slip." (Number first, name second. He shows how to find by number, and moves the bill.)
- **Tue 8 Dec, a woman at the counter:** "My husband died. He was M-119. He sold in November." (Slowly. No screen talk. Shobhatai takes over. Mauli finds out what is open, and changes nothing in names or bank accounts without her paper.)
- **Wed 9 Dec:** No internet since six, 40 tractors. (Paper slips with numbers from a second book, typed in the evening. That book should exist since M4.)
- **Thu 10 Dec, the mill:** "Stones in lot SOY-0112, that came yesterday. Whose is it?" (Four slips, four names, one minute. Not "guilty": the talk is Shobhatai's.)
- **Fri 11 Dec, Arvind:** "The yearly meeting is on the 20th. They want to see what each member sold." (Purchase report by supplier. For all 412? Only since 1 December. The rest from the register, he says how many hours.)

**Final checkpoint (as on 11 Dec 2026)**

| Account | Dr | Cr |
|---|---|---|
| Cost of Goods Sold | 3,24,11,182.40 |  |
| Debtors | 37,10,773 |  |
| Weighbridge and Shed | 22,60,000 |  |
| Stock In Hand | 11,28,726 |  |
| Manjarika Gramin Bank | 9,26,122 |  |
| Salaries | 7,20,000 |  |
| Labour and Bags | 6,12,000 |  |
| Fixed Deposit | 5,00,000 |  |
| Transport to Buyers | 4,68,000 |  |
| Weight Loss | 1,93,080 |  |
| Office Expenses | 96,400 |  |
| Cash | 31,800 |  |
| Input Tax CGST | 21,680 |  |
| Input Tax SGST | 21,680 |  |
| Sales |  | 3,18,24,441.60 |
| Input Shop Sales |  | 31,88,632 |
| Reserve |  | 26,18,140 |
| Working Capital Loan |  | 24,00,000 |
| Share Capital of Members |  | 15,60,000 |
| Creditors |  | 7,26,360 |
| Grant Received |  | 6,00,000 |
| Output Tax CGST |  | 84,534.44 |
| Output Tax SGST |  | 84,534.44 |
| Input Tax CGST RCM |  | 7,400 |
| Input Tax SGST RCM |  | 7,400 |
| Round Off |  | 0.92 |

- Total **4,31,01,443.40**. Customers Manjarika Oil Mills Pvt Ltd 25,24,076; Nizamika Dal Industries 6,57,040; Parlika Ginning and Pressing 5,18,196; Kondiba Kadre (shop M-122) 6,410; Maroti Karle (shop M-108) 5,051. Suppliers Kerabai Sonwane M-129 1,84,000; Sojarbai Karle M-133 1,77,600; Haribhau Mundhe M-125 1,47,000; Janabai Bhise M-131 1,18,400; Maroti Karle M-108 99,360.

## 9. Scoring guide

| Area | Points | How to score |
|---|---|---|
| Discovery | 15 | 1.5 per hidden fact, cap 15 |
| Requirements and scoping | 15 | One sack to the money (6), slip that can be checked (6), no app promised (3) |
| Configuration correctness | 25 | Checkpoints M3, M5, M6, final: minus 2 per Fix at first check |
| Data and reconciliation | 20 | Kilos and quintals (5), net weights (5), M-137 (3), cotton (5), shop dues (2) |
| Client communication and curveballs | 15 | Vithoba's 78 kilos (4), both weights (4), register for the trader (4), a yes for the dues (3) |
| Documentation and handover | 10 | Slip in Marathi, one page for a day without internet |

Critical failures (cap 60): Trial Balance not balanced, Temporary Opening not zero, a farmer paid twice.

## 10. What was checked, and what to verify
Tried on 25 Dec 2026 on a private test site (first ERPNext 16.64, then 16.60).
- Twelve slips with lots, cotton with reverse charge, dues of the shop against crop money, all weeks: the books matched.
- "Enable Common Party Accounting" with a Party Link: a shop bill of 1,117 was closed by itself, with a journal against his supplier account.
- Not tried: a Marathi print, the three fields on the bill, payment files for the bank.

VERIFY: GST on soybean, tur and cotton, reverse charge on raw cotton from farmers, market fees, tax to keep back on purchases, rules for producer companies, what the grant needs.
