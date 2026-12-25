# IMP-19 Dentiva Dental Clinics: client pack

Dojo, Green Belt (Compliance and Operations), stretch case. Three clinics, five doctors, 40 visits a week, and a sheet that knows far too much about the patients.
Everything here is fictional practice data: the company, people, tax numbers, phone numbers and amounts.

You read this file. Don't open `imp-19-dentiva-coach-notes.md`: it holds the hidden facts, curveballs and answers.

## How this case works
- **Your site:** a fresh site on Frappe Cloud for this client only (ERPNext + Frappe HR + India Compliance). You do all the work on the site yourself.
- **Your coach:** Sensei plays the client (Dr Meera, Shilpa, the receptions, and a visiting doctor). Green Belt: hints only, and only when you ask. Every hint is written down.
- **Checks:** press "Check my site" in the chat. Sensei says what it wants to see: an export, a pasted report or a screenshot. Never send a password or an API key.
- **Story dates:** November and December 2026. Use the story dates on every document, not today's date. The site fills in today by itself, so watch these places:
  - Bills, receipts, payments, stock entries: change the date. On most of them you first tick "Edit Posting Date and Time".
  - Reports: set the date yourself. In the dues reports, keep "Age as on" on Report Date.
  - Stock typed in the wrong order: the site corrects the value in a job every hour. Wait for it before you compare.
- **Time:** about 12 hours, in 4 sittings.

## What is new here
- **A service, not a product:** the fee is easy. Who earned it, in which clinic, with what material: that is the question.
- **Doctors with a share:** some are on salary. Two come by the hour and get a part of the fee, after the lab.
- **Tax upside down:** most treatments have no GST. So the GST on gloves and lab work never comes back. It is a cost.
- **Health data:** the most private data there is. Decide what does **not** go into ERPNext, before you import a single row.
- **People:** a clinic without an assistant is closed. Leave is a business risk here.

## The handoff from sales
- **Client:** Dentiva Dental Clinics Private Limited, Bengaluru. Clinics in Indiranagar, Jayanagar, Whitefield. 14 staff, 2 visiting doctors. GSTIN 29AAICD4410M1ZG.
- **Now on:** a shared Google Sheet for visits, one card machine per clinic, an accountant with Excel.
- **Sold:** one Frappe Cloud site with ERPNext and Frappe HR. No per-user fees.
- **In scope:** billing of visits, dues, instalments, consumables in three places, revenue by doctor and clinic, visiting doctors' share, staff master, holidays and leave.
- **Out of scope:** medical records, X-rays, appointment booking online, payroll (step 2 in April), any custom code.
- **Promised date:** the first patient gets an ERPNext bill on Tuesday 1 December 2026.

## Client brief
Dr Meera started alone in 2019. Now she spends Sundays with the sheet: which doctor did what, who still owes, why did we buy gloves again. In November the visiting doctors got paid on the 19th, because nobody could agree on the number. Reception writes everything into one row: the treatment, the money, and "epilepsy, call Dr first".

In their words:
- Dr Meera: "I want to be a dentist on Sundays too. That means: asleep."
- Shilpa: "Every doctor has his own number for his share. Mine is the fourth."
- Reception, Jayanagar: "The patient stands there with a numb mouth. The bill must take one minute."

## People you will meet

| Person | Role | What they care about |
|---|---|---|
| Dr Meera Shenoy | Founder, decides | Fair shares, quiet Sundays |
| Shilpa Bhandary | Clinic Manager, Project Champion | One number for each doctor |
| Dr Fathima Noor | Visiting, root canals | Her share, on the 7th, explained |
| Lokesh, Mary, Sandhya | Receptions | One minute for each bill |
| Umesh Puthran | Accounts and stores | Gloves that don't vanish |

## Story calendar

| Date (2026) | What happens |
|---|---|
| Mon 16 Nov | Kickoff call (M0) |
| Tue 17 to Sat 28 Nov | Site, treatments, people (M1 to M4) |
| Mon 30 Nov, night | Count and opening (M5) |
| Tue 1 to Sat 5 Dec | Week 1 (M6) |
| Sat 5 Dec | Training and sign-off (M7) |
| Mon 7 to Fri 11 Dec | Hypercare (M8) |

## What the client sent you
Download these from the case page in the Dojo app, or from the course repo. Each sheet also has a text copy (`imp-19-….csv`).
1. `Fees stock staff balances.xlsx`: fee list, stock count, staff with leave, balances, suppliers.
2. `Visits 1 to 5 December.xlsx`: the reception's sheet. Use each day on its day.

They are not clean. Find the problems, write them in a cleaning log, and ask the client when you need an answer. Never change a number without asking whose number it is.

**Reconcile against:** the balances of the CA, the value of the count, and each evening the "Paid today" column of each clinic.

## Milestones

| # | Milestone | You are done when |
|---|---|---|
| M0 | Kickoff call and requirements | One page: what goes in, what stays out, who sees what |
| M1 | Site and wizard | Three clinics as cost centres and warehouses, accounts, GST |
| M2 | Users and roles | Reception bills in one clinic. Nobody sees another person's leave reason or pay |
| M3 | Treatments, doctors, patients | Fee list with right GST, five doctors for the reports, a rule for patient names |
| M4 | People | 14 staff, holidays, leave left |
| M5 | Opening | Dues, advances, stock, books as on 30 Nov |
| M6 | Week 1 | 40 visits, material used, leave, the doctors' numbers |
| M7 | Training and sign-off | Mary bills a patient in one minute. Shilpa shows a doctor his number |
| M8 | Hypercare | All support requests handled |
| M9 | Retrospective | Scored, with your checklist improved |

Checkpoints: the coach checks your site after M3, M5, M6 and M8.

## Kickoff call: questions worth asking
Don't read these out like a form.
- **A visit:** from the door to the bill, who writes what, where?
- **The share:** how is it counted? What comes off first? When is it paid?
- **Money later:** braces, crowns: who pays in parts? Who paid ahead?
- **Discounts:** who may give one? How do you find out?
- **GST:** what have you charged with GST, and what did you claim back?
- **Material:** who takes gloves from where? Who counts?
- **The sheet:** who can open it today? What must never leave the clinic?
- **Leave:** what happens when both assistants are away?

## Scoring (100 points)
Discovery 15. Requirements and scoping 15. Configuration correctness 25. Data and reconciliation 20. Client communication and curveballs 15. Documentation and handover 10.

A critical failure caps the score at 60: an unbalanced Trial Balance, Temporary Opening not zero, or medical notes of patients on the site.

## Retrospective (M9)
1. Your score, by area.
2. Time to first value: site created to first submitted document, in hours of your work.
3. Three things you did well. Three to do differently.
4. Add 3 lines to your onboarding checklist: one about private data, one about shares, one about tax that is a cost.
5. Teach back: explain to Dr Fathima how her share for one crown is counted.
