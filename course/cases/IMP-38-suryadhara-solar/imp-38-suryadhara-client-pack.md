# IMP-38 Suryadhara Solar EPC: client pack

Dojo, Black Belt (Real World), stretch case. Roofs in Jaipur: 14 projects a month, a subsidy that isn't theirs, and 5 lakh that somebody won't pay.
Everything here is fictional practice data: the company, people, tax numbers, phone numbers and amounts.

You read this file. Don't open `imp-38-suryadhara-coach-notes.md`: it holds the hidden facts, curveballs and answers.

## How this case works
- **Your site:** a fresh ERPNext site on Frappe Cloud for this client only (ERPNext + India Compliance). You do all the work on the site yourself.
- **Your coach:** Sensei plays the client (Ritu, Devendra, Pooja, and their customers). Black Belt: Sensei is only the client, until the end. In hypercare, one surprise a day.
- **Checks:** Sensei looks at your site, read only. You sign in yourself. Never paste a password or API key into the chat.
- **Story dates:** November and December 2026. Use the story dates on every document, not today's date. The site fills in today by itself, so watch these places:
  - Bills, receipts, payments, stock entries: change the date. On most of them you first tick "Edit Posting Date and Time".
  - Reports: set the date yourself. In the dues reports, keep "Age as on" on Report Date.
  - Stock typed in the wrong order: the site corrects the value in a job every hour. Wait for it before you compare.
- **Time:** about 10 hours, in 3 or 4 sittings.

## What is new here
- **Many small projects** instead of a few big ones. The danger is not the plan, it is forgetting one.
- **One plant, two taxes:** a part is goods, a part is work.
- **A subsidy** that the government pays to the house owner. It is in everybody's talk and in nobody's books.
- **A dispute:** a customer who holds money back. With a reason.

## The handoff from sales
- **Client:** Suryadhara Solar EPC, Chandpole, Jaipur. Rooftop plants for homes and small firms. 24 people, two vans, one fitting team outside. Owner: Ritu Rathore. GSTIN 08AAQFS7743G1ZM.
- **Now on:** Tally, a project sheet, a WhatsApp group for each roof.
- **Sold:** one Frappe Cloud site with ERPNext and India Compliance. No per-user fees.
- **In scope:** projects with steps, stock, material per roof, bills by stage, dues, subsidy status, service contracts, books.
- **Out of scope:** the government's portal, drawings, an app that shows the sun, payroll, any custom code.
- **Promised date:** Tuesday 1 December 2026.

## Client brief
Ritu left a bank to put modules on roofs. In summer they did 19 in a month, and forgot to bill two. A house owner pays the last part when "the subsidy comes". Whose problem is it when it doesn't come? A cold storage in Bagru says his plant is smaller than promised, and holds back 5,28,000. Devendra climbs, measures, and says: "It's the winter sun."

In their words:
- Ritu: "I know the price of a kilowatt. I don't know the price of a roof."
- Devendra: "Everything is in the group. Scroll up."
- Pooja: "Is the subsidy ours? Then where do I book it?"

## People you will meet
| Person | Role | What they care about |
|---|---|---|
| Ritu Rathore | Owner. Decides | Money that comes before the next module bill |
| Devendra Shekhawat | Sites | Dry days |
| Pooja Agrawal | Accounts, Project Champion | A list without holes |
| Mr Bagruka | Cold storage in Bagru | 60 kilowatts, as written |

## Story calendar
| Date (2026) | What happens |
|---|---|
| Wed 18 Nov | Kickoff call (M0) |
| Thu 19 to Sat 28 Nov | One roof, site, projects, a trial roof (M1 to M4) |
| Mon 30 Nov, night | Opening (M5) |
| Tue 1 to Sat 5 Dec | Week 1 (M6) |
| Sat 5 Dec | Training and sign-off (M7) |
| Mon 7 to Fri 11 Dec | Hypercare, with a surprise a day (M8) |

## What the client sent you
Download these from the case page in the Dojo app, or from the course repo. Each sheet also has a text copy (`imp-38-….csv`).
1. `Tally 30 November.xlsx`: trial balance, open bills and advances, stock, parties.
2. `Projects.xlsx`: Ritu's sheet, the payment stages, cost of the two big projects.

They are not clean. Find the problems, write them in a cleaning log, and ask the client when you need an answer. Never change a number without asking whose number it is.

**Reconcile against:** the trial balance total, open bills and advances by name, stock. And the sheet against Tally: does each roof appear in both?

## Milestones
| # | Milestone | You are done when |
|---|---|---|
| M0 | Kickoff call | One roof on paper, with four dates and five amounts |
| M1 | Site and wizard | Stores and van, the two kinds of income |
| M2 | Users and roles | Devendra ticks steps on his phone |
| M3 | Projects | A template for homes, seven live projects, subsidy status |
| M4 | Trial roof | Advance, material, fitted, billed with two taxes. Then cancelled |
| M5 | Opening | Books as on 30 Nov, history of the two big projects |
| M6 | Week 1 | Three roofs move, two are billed |
| M7 | Training and sign-off | Pooja finds a finished roof that isn't billed |
| M8 | Hypercare | All support requests and surprises handled |
| M9 | Retrospective | Scored, with your checklist improved |

Checkpoints: the coach checks your site after M3, M5, M6 and M8. In Black Belt nobody tells you how it went until the end.

## Kickoff call: questions worth asking
Don't read these out like a form.
- **One roof:** from the first call to the last rupee, how many days? Where does it wait?
- **The subsidy:** who applies, who gets it, what if it is refused?
- **The two taxes:** what stands on the bill, and since when?
- **The dispute:** what exactly was written? What was measured, by whom, when?
- **The end:** what is "finished"? Who signs?
- **After:** who cleans, who repairs, who pays for that?

## Scoring (100 points)
Discovery 15. Requirements and scoping 15. Configuration correctness 25. Data and reconciliation 20. Client communication and curveballs 15. Documentation and handover 10.

A critical failure caps the score at 60: an unbalanced Trial Balance, Temporary Opening not zero, the subsidy booked as income or as a debt of the government to the firm, or a finished roof without a bill.

## Retrospective (M9)
1. Your score, by area.
2. Time to first value: site created to first submitted document, in hours of your work.
3. Three things you did well. Three to do differently.
4. Add 3 lines to your onboarding checklist: one about many small projects, one about subsidies, one about disputes.
5. Teach back: explain to Pooja, in one minute, whose money the subsidy is.
