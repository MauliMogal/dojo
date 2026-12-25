# IMP-37 Haritkranti Farmer Producer Company: client pack

Dojo, Black Belt (Real World), stretch case. 412 farmers own this company, sell to it, and buy from it. Often on the same day.
Everything here is fictional practice data: the company, people, tax numbers, phone numbers and amounts.

You read this file. Don't open `imp-37-haritkranti-coach-notes.md`: it holds the hidden facts, curveballs and answers.

## How this case works
- **Your site:** a fresh ERPNext site on Frappe Cloud for this client only (ERPNext + India Compliance). You do all the work on the site yourself.
- **Your coach:** Sensei plays the client (Shobhatai, Kiran, Arvind, and the farmers at the scale). Black Belt: Sensei is only the client, until the end. In hypercare, one surprise a day.
- **Checks:** press "Check my site" in the chat. Sensei says what it wants to see: an export, a pasted report or a screenshot. Never send a password or an API key.
- **Story dates:** November and December 2026. Use the story dates on every document, not today's date. The site fills in today by itself, so watch these places:
  - Bills, receipts, payments, stock entries: change the date. On most of them you first tick "Edit Posting Date and Time".
  - Item prices: set "Valid From" to 1 Apr 2026, also as a column in an import file. Skip it, and your story bills come up with a rate of 0. The site lets you save them.
  - Reports: set the date yourself. In the dues reports, keep "Age as on" on Report Date.
  - Stock typed in the wrong order: the site corrects the value in a job every hour. Wait for it before you compare.
- **Time:** about 10 hours, in 3 or 4 sittings.

## What is new here
- **The suppliers are the owners.** 412 of them. Many can't read a bill, all of them can count.
- **The scale slip is the purchase.** Weight, moisture, rate. A mistake of one comma is a family's month.
- **One person, two roles:** he sells soybean here and owes for urea in the shop next door.
- **Farmers have no GST number.** Find out what that means, crop by crop.

## The handoff from sales
- **Client:** Haritkranti Farmer Producer Company Limited, Ausa Road, Latur. Buys soybean, tur and cotton from its members, stores, sells to mills. Runs a shop for seed and fertiliser. Seven employees. GSTIN 27AAECH5571Q1ZW.
- **Now on:** paper slips, a register, Tally at a part-time accountant.
- **Sold:** one Frappe Cloud site with ERPNext and India Compliance. No per-user fees.
- **In scope:** members, crop purchase from the scale, lots, sales to mills, the input shop, farmers' dues and payments, books.
- **Out of scope:** share certificates, loans to members, the government's procurement portal, an app for farmers, any custom code.
- **Promised date:** Tuesday 1 December 2026. The soybean season is running.

## Client brief
From nine in the morning the tractors stand in a row. Kiran weighs, sticks the moisture meter in, shouts a number, writes a slip. The farmer gets the pink copy. A week later he comes for his money, and Shobhatai looks for the yellow copy. In October two farmers were paid twice and one not at all.

In their words:
- Shobhatai: "When we pay late, they sell to the trader. He pays today, and cheats today."
- Kiran: "Moisture is moisture. I don't make it wet."
- Arvind: "It's all agriculture, sir. No tax. Mostly."

## People you will meet

| Person | Role | What they care about |
|---|---|---|
| Shobha Kadam | Chief executive, a farmer's daughter. Decides | Right money, in a week |
| Kiran Wagh | Weighbridge and godown | A row of tractors that gets shorter |
| Arvind Kulkarni | Accountant, two days a week, Project Champion | Books for the yearly meeting |
| Members | Farmers | The number on the pink slip |

## Story calendar

| Date (2026) | What happens |
|---|---|
| Tue 17 Nov | Kickoff call (M0) |
| Wed 18 to Sat 28 Nov | A morning at the scale, site, members, a trial slip (M1 to M4) |
| Mon 30 Nov, night | Opening (M5) |
| Tue 1 to Sat 5 Dec | Week 1 (M6) |
| Sat 5 Dec | Training and sign-off (M7) |
| Mon 7 to Fri 11 Dec | Hypercare, with a surprise a day (M8) |

## What the client sent you
Download these from the case page in the Dojo app, or from the course repo. Each sheet also has a text copy (`imp-37-….csv`).
1. `Office 30 November.xlsx`: trial balance, open bills, stock with lots, buyers and suppliers.
2. `Members and scale register.xlsx`: the first 36 members, and the slips of 1 to 4 December. Use each day on its day.

They are not clean. Find the problems, write them in a cleaning log, and ask the client when you need an answer. Never change a number without asking whose number it is.

**Reconcile against:** the trial balance total, stock by lot, what farmers owe the shop. And each evening: quintals on the slips = quintals in the godown.

## Milestones

| # | Milestone | You are done when |
|---|---|---|
| M0 | Kickoff call | One sack on paper, from the tractor to the money in the farmer's account |
| M1 | Site and wizard | Crop godown, input shop, rejected crop |
| M2 | Users and roles | Kiran types five fields, not fifteen |
| M3 | Members, crops, shop | A member is one person, on both sides |
| M4 | Trial slip | Weight, moisture, rate, bill, shop dues, payment. Then cancelled |
| M5 | Opening | Books, lots and members' dues as on 30 Nov |
| M6 | Week 1 | Twelve slips, two mills, first Saturday payments |
| M7 | Training and sign-off | A farmer gets a slip that he can check |
| M8 | Hypercare | All support requests and surprises handled |
| M9 | Retrospective | Scored, with your checklist improved |

Checkpoints: the coach checks your site after M3, M5, M6 and M8. In Black Belt nobody tells you how it went until the end.

## Kickoff call: questions worth asking
Don't read these out like a form.
- **The slip:** what stands on it? What happens to the yellow copy?
- **Moisture:** how do you take it off? Who agreed to that rule?
- **The money:** when, how, and what is taken off before?
- **The shop:** who may buy on credit, until when?
- **Lots:** if the mill says no to a truck, whose soybean was it?
- **Tax:** what did you file for October, crop by crop?
- **The members:** how many of the 412 sell to you? How many are alive?

## Scoring (100 points)
Discovery 15. Requirements and scoping 15. Configuration correctness 25. Data and reconciliation 20. Client communication and curveballs 15. Documentation and handover 10.

A critical failure caps the score at 60: an unbalanced Trial Balance, Temporary Opening not zero, or a farmer paid twice.

## Retrospective (M9)
1. Your score, by area.
2. Time to first value: site created to the first paid farmer, in hours of your work.
3. Three things you did well. Three to do differently.
4. Add 3 lines to your onboarding checklist: one about people without screens, one about one person in two roles, one about tax on crops.
5. Teach back: explain a slip to a farmer, in four sentences, without the word "system".
