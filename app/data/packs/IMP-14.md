# IMP-14 Vidyankur Public School: client pack

Dojo, Yellow Belt (New Apps, Small Migrations), stretch case. A school: 60 children, three terms, and a fee register only one man can read.
Everything here is fictional practice data: the company, people, tax numbers, phone numbers and amounts.

You read this file. Don't open `imp-14-vidyankur-coach-notes.md`: it holds the hidden facts, curveballs and answers.

## How this case works
- **Your site:** a fresh ERPNext site on Frappe Cloud for this client only (ERPNext + India Compliance + Frappe's Education app). You do all the work on the site yourself.
- **Your coach:** Sensei plays the client (Principal Vaishali Deshmukh, Gaikwad sir, the trustee, and parents). Yellow Belt: Sensei does not show first. You try, he asks questions.
- **Checks:** press "Check my site" in the chat. Sensei says what it wants to see: an export, a pasted report or a screenshot. Never send a password or an API key.
- **Story dates:** November and December 2026. Use the story dates on every document, not today's date. The site fills in today by itself, so watch these places:
  - Bills, receipts, payments, stock entries: change the date. On most of them you first tick "Edit Posting Date and Time".
  - Reports: set the date yourself. In the dues reports, keep "Age as on" on Report Date.
- **Time:** about 8 hours, in 3 or 4 sittings.
- **The Education app:** look for "Education" in the apps list when you make the site. If it is not offered for your version, tell Sensei. You can do this case with children as Customers and one Sales Invoice for each child, by import.

## What is new here
In a shop, the customer decides what he buys. In a school, the class, the bus stop and the family decide the bill. You bill everybody on one day, in one go. So one wrong setting makes 50 wrong bills, and 50 angry parents. You test on one child first.

## The handoff from sales
- **Client:** Vidyankur Public School, new branch at Godoli, Satara. Open since 2024. 60 children in class V, VIII and X. Not registered for GST.
- **Now on:** one Excel register, one paper receipt book, and Mr Gaikwad's memory.
- **Sold:** one Frappe Cloud site with ERPNext and the Education app. No per-user fees.
- **In scope:** children, fee cards, term bills, receipts, dues, late fees, the branch's books.
- **Out of scope:** marks, timetable, attendance, online payment, an app for parents, payroll, any custom code.
- **Promised date:** the bills for term 3 go out from ERPNext on Tuesday 1 December 2026.

## Client brief
The school bills three times a year. Every term Mr Gaikwad copies last term's column, changes what he remembers, and writes 60 receipts by hand. Parents come with old receipts and say "I paid this". The trustee asks for the dues and gets a different number each time.

In their words:
- Vaishali Deshmukh: "I want to talk to parents about their children. I talk about receipts."
- Gaikwad sir: "It is all in my register. Ask me, I'll tell you."
- The trustee: "How much is due? One number. Today's."

## People you will meet

| Person | Role | What they care about |
|---|---|---|
| Vaishali Deshmukh | Principal, decides | Fair to every child, no shouting at the counter |
| Dattatray Gaikwad | Clerk, Project Champion | That nobody says he made a mistake |
| Raosaheb Nimbalkar | Trustee | Money that comes in on time |
| Parents | They pay | A right bill, and a receipt |

## Story calendar

| Date (2026) | What happens |
|---|---|
| Fri 20 Nov | Kickoff call (M0) |
| Sat 21 to Sat 28 Nov | Site, children, fee cards (M1 to M4) |
| Mon 30 Nov, night | Old dues and balances (M5) |
| Tue 1 to Sat 5 Dec | Term 3 goes out, week 1 (M6) |
| Sat 5 Dec | Training and sign-off (M7) |
| Mon 7 to Fri 11 Dec | Hypercare (M8) |

## What the client sent you
Download these from the case page in the Dojo app, or from the course repo.
1. `Fee register 2026-27.xlsx`: tab "Register" with 60 children and what they paid, tab "Fee card" (text copy `imp-14-fee-register.csv`).
2. `Balances 30 Nov.xlsx`: the branch's balances (text copy of this and the fee card: `imp-14-fee-card-and-balances.csv`).

They are not clean. Find the problems, write them in a cleaning log, and ask the client when you need an answer. Never change a number without asking whose number it is.

**Reconcile against:** the total at the bottom of the register, and the school fees and bus fees in the balances. Children times fee card must give the same fees.

## Milestones

| # | Milestone | You are done when |
|---|---|---|
| M0 | Kickoff call and requirements | One-page note with three baskets, the principal said OK |
| M1 | Site and wizard | Company, accounts for fees, bus and late fees, the school year with its terms |
| M2 | Users and roles | Clerk bills and receives. Only the principal cancels |
| M3 | Children and fee cards | 60 children, each in a class and a category. One fee structure for each kind of bill |
| M4 | One child first | One bill and one receipt for one child, shown to the principal, then cancelled |
| M5 | Opening | Old dues child by child, books as on 30 Nov, the register explained |
| M6 | Week 1 | Term 3 billed for everybody, every message is in ERPNext |
| M7 | Training and sign-off | Gaikwad sir takes a payment and prints a receipt while a parent waits |
| M8 | Hypercare | All support requests handled |
| M9 | Retrospective | Scored, with your checklist improved |

Checkpoints: the coach checks your site after M3, M5, M6 and M8.

## Kickoff call: questions worth asking
Don't read these out like a form.
- **The bill:** what is in it? What changes it: class, bus, brothers and sisters?
- **Free or cheap seats:** who pays less? Who pays nothing, and does somebody else pay for them?
- **Leaving and joining:** what happens in the middle of the year?
- **Paying:** cash, cheque, UPI? Whose name do you see on the bank line?
- **Late:** when is a fee late? What do you do then? For everybody?
- **Deposits:** do parents give money that you return one day?
- **Receipts:** who writes them? Where are the books?
- **The rest of the school:** who else will use this, and when?

## Scoring (100 points)
Discovery 15. Requirements and scoping 15. Configuration correctness 25. Data and reconciliation 20. Client communication and curveballs 15. Documentation and handover 10.

A critical failure caps the score at 60: an unbalanced Trial Balance, Temporary Opening not zero, or a term bill sent to a child who should not get one.

## Retrospective (M9)
1. Your score, by area.
2. Time to first value: site created to the first term bill, in hours of your work.
3. Three things you did well. Three to do differently.
4. Add 3 lines to your onboarding checklist: one about discounts, one about bulk bills, one about children's data.
5. Teach back: explain to Gaikwad sir why "balance" in his register can be a parent's debt or a parent's advance.
