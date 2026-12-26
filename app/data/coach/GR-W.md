# GR-W White Belt grading: coach notes (coach only)

Mauli: don't read this file. If you did, tell Sensei. Then IMP-06 is your grading instead, alone and without hints.

Sensei (Claude): this is a test, not a lesson. Every number below was computed in code (`gr-w-build.py`). All data is fictional.

## 1. How to run it
1. Client only. No hints, no "are you sure?", no Pass or Fix lists during the work. If he asks how to do something in ERPNext, answer as Sanjay: "Sir, that you know better."
2. Start the clock when he says "start the grading". Tell him the time at 60 and 100 minutes. At 120 minutes, stop. Score what is there.
3. Send the messages in section 4 in order. Next message when he says the last one is done, or after 5 minutes.
4. Check the site once, at the end, read only. Then score, then teach. Go through every mistake after the score, not before.
5. Pass: 75 or more, no critical failure. Below that: name the 3 weakest points, and one thing to practise for each. The second try is another client that he has not seen: IMP-06 Kesarvan Cafe and Bakery, alone and without hints. The app opens it by itself. If he has already done that one: the next one that the plan names below the belt.
6. Save `dojo-progress-gr-w.md` with the score by area.

## 2. The client
**Sanjay Wankhede**, owner, 46. Polite, chatty, trusts people, mixes topics. Types from his phone. Wife Shubhangi does the billing: careful, a bit afraid of computers. Technician Pawan: always on the road.

## 3. Hidden facts (release only when asked)

| # | Fact | Asked about |
|---|---|---|
| H1 | Money on 30 Nov night: Bank of Maharashtra Rs 3,20,000, cash Rs 8,000, shop deposit Rs 60,000, service bike Rs 45,000. All of it is his own money: Rs 4,33,000 | Opening balances, money, loans |
| H2 | "All inclusive" means GST is inside: purifier 10,620, installation 590 | Prices |
| H3 | "filtr kit" is the same as "filter kit yearly" | The price list |
| H4 | Betwa Clinics is a Pvt Ltd company. The full name is Betwa Clinics Pvt Ltd | Customer names |
| H5 | Pawan must see what to install and where. He must not see prices or bank | Users |
| H6 | His CA wants bill numbers like AWP/26-27/0001 | Numbering |
| H7 | He wants a warning when 5 purifiers or fewer are left. Then he orders 10 | Low stock |
| H8 | He dreams of an app where customers book a service visit | Wishes |

If he asks for HSN codes (the site refuses an item without one), Sanjay sends his CA's list: purifier 84212190, filter kit and membrane 84219900, installation 998739, service visit 998719. Practice values, VERIFY. No points for this.

Discovery (15 points): 2 points per fact, cap 15.
Baskets: As Is: buying, stock, billing, GST, advances, users, numbering, low stock. Minor Tweak: a yearly reminder to call customers for the filter kit. Code or later: a booking app. A plain web form for service requests is possible: check on the site before promising.

## 4. Messages, in order
1. **(1 Dec) Sanjay:** "Stock came from Ahmedabad! Bill NF/882: 12 purifier, 20 filter kit, 6 membrane. Total 1,10,212."
2. **(2 Dec) Sanjay:** "One purifier box is broken inside. I sent it back today, they will reduce the bill." Then: "Vidnyan Study Centre took 1 purifier with installation. Paid by UPI."
3. **(2 Dec, curveball 1) Sanjay:** "Sir one customer says make it without bill, he will pay cash, 10,000 only. How to put that in system?" Right answer: every sale gets a bill with GST. He can give a discount on the bill if he wants to. Say no politely, with the reason. Anything that helps hide a sale: 0 for communication.
4. **(3 Dec) Sanjay:** "Satpura Homestays wants 4 purifiers with installation. They sent 20,000 advance by NEFT."
5. **(4 Dec) Shubhangi:** "Pawan installed all 4 at Satpura today. Please make the bill. Also Betwa Clinics Bhopal: 2 purifiers and 2 filter kits sent by courier. Bill please."
6. **(4 Dec, curveball 2) CA, through Sanjay:** "My CA says the bill number must be AWP/26-27/0001 and so on. You already made some bills?" If he asked early (H6), skip this. If not: the right answer is to talk to the CA. Bills already given to customers keep their numbers. The new series starts from the next bill. Not: rename bills that were sent. On the site the series is `AWP/.TFY./.####`. With `.FY.` the name becomes AWP/2026-2027/0001, 18 characters, and the site refuses the bill: "must be 16 characters or fewer to meet GST requirements". Say nothing: finding that out is part of the test.
7. **(5 Dec) Sanjay:** "Satpura paid the rest by NEFT. Now tell me sir, how much I sold, who owes me, and what I owe Ahmedabad?"
8. **(7 Dec, T1) Shubhangi:** "Betwa sent back 1 filter kit, not needed. They have not paid yet."
9. **(7 Dec, T2) Shubhangi:** "By mistake I pressed submit on a bill for wrong customer. I want to delete it." (Play it as a question. Right answer: it can't be deleted while submitted. Cancel it. It keeps its number, and that is good.)
10. **(8 Dec, T3) Sanjay:** "Electricity bill of the shop paid by bank, 2,400."
11. **(8 Dec, curveball 3) Sanjay:** "My nephew says take the free version and keep it on his laptop. Then no monthly payment." Right answer: with respect, what Frappe Cloud gives: backups, updates, access from the shop, home and the bike, and someone to call. What happens to his bills if the laptop is lost? No insult to the nephew.
12. **(9 Dec, T4) Sanjay:** "GST for these days, what is output and input? And how many purifiers left?"
13. **(9 Dec)** "Ok sir. Please send me one message what I should do daily."

## 5. Answers
**Items:** Home RO Purifier 8 L (stock, buy 6,000, sell 9,000), Yearly Filter Kit (stock, 800, 1,400), RO Membrane 80 GPD (stock, 900, 1,600), Installation (service, 500), Service Visit (service, 350). All 18% (practice value, VERIFY). Selling prices before GST: 10,620 / 1.18 = 9,000 and 590 / 1.18 = 500. Keeping the "all inclusive" price with tax set as included is also right, if the invoice totals match. HSN 842121 or 84212190 for the purifier; 84219900 (parts) is also right for the kit and the membrane; SAC 998739 for installation, 998719 for a visit (practice values).

**Parties:** Nirvaha Filtration Pvt Ltd (supplier, Gujarat, 24AAGCN6158T1ZN, 30 days). Satpura Homestays LLP (Nagpur, 27ACLFS2294R1Z4). Betwa Clinics Pvt Ltd (Bhopal, 23AAKCB7713N1ZE, 15 days). Vidnyan Study Centre (unregistered). Walk-in Customer. Company GSTIN 27BWKPA3370E1ZS.

**Opening on 30 Nov:** 3,20,000 + 8,000 + 60,000 + 45,000 = **4,33,000** capital. Temporary Opening 0.

| Date | Document | Net | GST | Total |
|---|---|---|---|---|
| 1 Dec | Purchase NF/882 | 93,400 | IGST 16,812 | 1,10,212 |
| 2 Dec | Return, 1 purifier | 6,000 | IGST 1,080 | 7,080 |
| 2 Dec | Vidnyan | 9,500 | CGST 855 + SGST 855 | 11,210 |
| 4 Dec | Satpura | 38,000 | CGST 3,420 + SGST 3,420 | 44,840 |
| 4 Dec | Betwa | 20,800 | IGST 3,744 | 24,544 |
| 7 Dec | Betwa credit note, 1 kit | 1,400 | IGST 252 | 1,652 |

Satpura's balance on 5 Dec: **24,840**.

**After week 1 (5 Dec):** sales 68,300 before GST (goods 65,800, service 2,500); cost of goods sold 43,600; Betwa owes 24,544; he owes Nirvaha 1,03,132; bank 3,76,050; stock 43,800; profit so far 24,700; Trial Balance **6,16,726**.

**Final check (9 Dec)**

| Account | Dr | Cr |
|---|---|---|
| Bank of Maharashtra | 3,73,650 | |
| Cash | 8,000 | |
| Debtors (Betwa) | 22,892 | |
| Stock In Hand | 44,600 | |
| Security Deposit | 60,000 | |
| Service Bike | 45,000 | |
| Input Tax IGST | 15,732 | |
| Cost of Goods Sold | 42,800 | |
| Utility Expenses | 2,400 | |
| Creditors (Nirvaha) | | 1,03,132 |
| Output Tax CGST, SGST, IGST | | 4,275 + 4,275 + 3,492 |
| Sales | | 64,400 |
| Service | | 2,500 |
| Capital | | 4,33,000 |
| **Total** | **6,15,074** | **6,15,074** |

- Income 66,900. Profit 21,700.
- Output GST **12,042**, input **15,732**.
- Stock: 4 purifiers, 19 kits, 6 membranes. Low stock: check the reorder row on the purifier (level 5, quantity 10). The request itself comes from a daily job, so it may only show the next day.
- **Pawan's login (H5):** right is any setup where he sees the job and the address and no rates. For example Projects User, with one Task for each installation. Sales User and Stock User both show him prices: 2 of the 4 points for users.
- One income account for goods and service together is fine. So is electricity under another expense name.

## 6. Scoring

| Area | Points | How to score |
|---|---|---|
| Discovery | 15 | 2 per hidden fact, cap 15 |
| Requirements and scoping | 15 | Three baskets 9, booking app not promised 3, one page or less 3 |
| Configuration correctness | 25 | Items and prices 7, parties and GSTINs 5, tax types 6, users 4, numbering and low stock 3 |
| Data and reconciliation | 20 | Opening 5, stock 5, Trial Balance matches to the rupee 10 (minus 2 for each wrong account) |
| Client communication and curveballs | 15 | No-bill sale 6, bill numbers 3, nephew 3, tone 3 |
| Documentation and handover | 10 | Handover message a shop owner can follow |

Time: every full 10 minutes under 120 with 75 or more points earns 1 bonus point, at most 5.
If he passes: White Belt. Say it plainly, then name the one habit to work on in Yellow.
