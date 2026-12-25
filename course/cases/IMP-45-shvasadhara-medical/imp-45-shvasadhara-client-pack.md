# IMP-45 Shvasadhara Medical Systems: client pack

Dojo, Green Belt (Compliance and Operations), stretch case. They sell and repair ventilators. Some hospitals pay for help in 30 minutes, some for help on the same day, some for nothing. Today everybody waits in the same line. You put Frappe Helpdesk beside their ERPNext.
Everything here is fictional practice data: the company, people, phone numbers, machines and amounts.

You read this file. Don't open `imp-45-shvasadhara-coach-notes.md`: it holds the hidden facts, curveballs and answers.

## How this case works
- **Your site:** a fresh Frappe Cloud site for this client with **ERPNext and Helpdesk**. Their ERPNext runs since 2024. To play that, you bring in two of their lists first (M1).
- **Your coach:** Sensei plays the client (Malarvizhi, Dr Ezhilan, the engineers, Revathi, Gomathi) and the nurses. Green Belt: hints only, and only when you ask. Every hint is written down.
- **Checks:** press "Check my site" in the chat. Sensei says what it wants to see: an export, a pasted list or a screenshot. Never send a password or an API key.
- **No real mail:** all addresses here are made up. Switch on "Skip email workflow" (Settings, General) and don't connect a mailbox.
- **Story dates:** November and December 2026.
- **Time:** about 8 hours, in 4 sittings.

## What is new here
- **Not every customer gets the same promise.** A paper decides, and the paper is in another room.
- **A clock with rules:** nights, Sundays, holidays. You work out six deadlines by hand, and then the site must agree with you.
- **Two apps, one list of customers.** What you do in one of them, happens in the other.
- **The hospital's own door:** its biomedical head sees all calls of the house, a nurse sees hers.
- **Behind a call there can be a person who can't breathe without the machine.**

## The handoff from sales
- **Client:** Shvasadhara Medical Systems Pvt Ltd, Chennai. Ventilators, anaesthesia machines, patient monitors, syringe pumps, defibrillators. 30 people, six in service.
- **Now on:** ERPNext for sales, stock and accounts. The service has one mobile phone and an Excel, "the service book".
- **Sold:** Frappe Helpdesk on the site that they have. No per-user fees.
- **In scope:** calls by phone, mail and from the hospital's own page. Which hospital has which contract. The right deadline for each call. Who gets which call. A number for Dr Ezhilan.
- **Out of scope:** the bills for contracts, spare parts in stock, the route of the engineers, WhatsApp, any custom code.
- **Promised date:** the service works in Helpdesk from Monday 7 December.

## Client brief
Dr Ezhilan was an anaesthetist for 19 years. Then he started to sell the machines he trusted. In October a big hospital paid him 10,000 less than the bill, and nobody could tell him why. On the wall behind him hangs the sentence from the brochure: "Gold: we answer in 30 minutes, day and night."

In their words:
- Dr Ezhilan: "We are fast. Ask anybody here."
- Malarvizhi: "Who shouts first, gets the engineer first. The quiet ones pay the same."
- Karthikeyan: "I don't know who has a contract. I look at the machine, not at the paper."

## People you will meet

| Person | Role | What they care about |
|---|---|---|
| Dr Ezhilan Rajarathinam | Managing Director | The name of the house |
| Malarvizhi Subbaiah | Head of service, Project Champion | A fair line |
| Karthikeyan Palani, Joseph Arulraj, Nandhini Velan, Senthil Murugan | Engineers | Getting there once, with the right part |
| Revathi Anand | Front desk, the phone | Not having to decide who is important |
| Gomathi Sankaran | Accounts, contracts | Papers with a signature |
| Nurses and biomedical heads | 38 hospitals | The machine. Now |

## Story calendar

| Date (2026) | What happens |
|---|---|
| Thu 26 Nov | Kickoff call (M0) |
| Fri 27 Nov | Helpdesk beside ERPNext (M1) |
| Sat 28 Nov | The contracts (M2) |
| Mon 30 Nov and Tue 1 Dec | Four promises, six moments (M3) |
| Wed 2 to Sat 5 Dec | People and open calls (M4). The last calls of the book are from Saturday |
| Sat 5 Dec, evening | The front door and the night (M5) |
| Mon 7 to Fri 11 Dec | Week 1 (M6) |
| Sat 12 Dec | Training and sign-off (M7) |
| Mon 14 to Fri 18 Dec | Hypercare (M8) |

## What the client sent you
Download these from the case page in the Dojo app, or from the course repo. The Excel files also have a text copy (`imp-45-….csv`).
1. `From their ERPNext.xlsx`: 52 customers (hospitals and dealers), and the machines with serial number and hospital. This one is clean.
2. `Service contracts.xlsx`: Gomathi's list, 46 lines, and a second sheet with what each contract promises.
3. `imp-45-people.csv`: 96 lines, the people in the hospitals.
4. `imp-45-service-book.csv`: Revathi's book, 239 calls from 1 November to 5 December. Where "Repaired" is empty, the call is open.

The last three are not clean. Keep a cleaning log: what you changed, how many, and who said yes.

**Reconcile against:** what Dr Ezhilan says about November: "We are always in time." Are they? And for whom?

## Six moments (for M3)
Work these out on paper first, from the second sheet of the contract list. Until when must somebody answer? Until when must the machine run? Then ask your site.

| | A nurse calls on | Contract |
|---|---|---|
| A | Saturday 28 November, 23:40 | Gold |
| B | Saturday 28 November, 19:15 | Silver |
| C | Saturday 28 November, 17:20 | Basic |
| D | Saturday 7 November, 16:30 | Basic |
| E | Friday 27 November, 16:00 | none |
| F | Sunday 8 November, 10:00 | Silver |

## Milestones

| # | Milestone | You are done when |
|---|---|---|
| M0 | Kickoff call and requirements | One page: who gets which promise, who answers at night, what happens when you are late, three baskets |
| M1 | Two apps, one list | Customers and machines are in ERPNext and known in Helpdesk. You can say what each app does to the other |
| M2 | The contracts | From 46 lines to one contract or none for each of the 38 hospitals. Gomathi has signed the list |
| M3 | Four promises | Your six moments and the site say the same |
| M4 | People and open calls | Every open call has its hospital, machine, true start, promise and engineer. The right people may see the right calls |
| M5 | The front door and the night | A call by phone, one from the hospital's page, one at night: each reaches a person. You have a page that says who and how |
| M6 | Week 1 | Calls handled in the right order. Dr Ezhilan has his number, by contract |
| M7 | Training and sign-off | Revathi, an engineer and Gomathi each have one page |
| M8 | Hypercare | Support requests handled |
| M9 | Retrospective | Scored, checklist improved |

Checkpoints: the coach checks your site after M2, M4, M6 and M8.

## Kickoff call: questions worth asking
- **The call:** a nurse rings on Sunday at two in the night. Tell me everything that happens until the machine runs again.
- **The paper:** where is written who has which contract? Who changes it? What if it ends?
- **Late:** what happens if you are late? Has it happened?
- **An answer:** what counts as the first answer? What counts as repaired?
- **People:** who calls? Is the same person there tomorrow? Can every engineer open every machine?
- **Patients:** what do people tell you on the phone that you should not write down?
- **The number:** what did you tell the hospitals about the last three months?

## Scoring (100 points)
Discovery 15. Requirements and scoping 15. Configuration correctness 25. Data and reconciliation 20. Client communication and curveballs 15. Documentation and handover 10.

Critical failure (caps the score at 60): a call with a patient on the machine waits in a list because of something you set up, a hospital sees the calls of another hospital, or customers disappear from their ERPNext.

## Retrospective (M9)
1. Your score, by area.
2. Time to first value: site created to the first call that showed the right deadline by itself.
3. Three things you did well. Three to do differently.
4. Add 3 lines to your onboarding checklist: one about contracts, one about the clock, one about what the software can't do at night.
5. Teach back: explain to Karthikeyan, in three sentences, why his next call is not the one that shouts loudest.
