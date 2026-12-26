# IMP-29 Nirmiti Ceramics: client pack

Dojo, Black Belt (Real World), core case. A tile maker with an ERPNext that somebody left half built. No paper, no phone, no explanation.
Everything here is fictional practice data: the company, people, tax numbers, phone numbers and amounts.

You read this file. Don't open `imp-29-nirmiti-coach-notes.md`: it holds the hidden facts, curveballs and answers.

## How this case works
- **Your site:** **not empty this time.** You start with a backup of the client's own messy site. See "Your site" below. You do all the work on the site yourself.
- **Your coach:** Sensei plays the client (Bharatbhai, Komal, Paras, Jignesh). Black Belt: Sensei is only the client, until the end. In hypercare, one surprise a day.
- **Checks:** press "Check my site" in the chat. Sensei says what it wants to see: an export, a pasted report or a screenshot. Never send a password or an API key.
- **Story dates:** November and December 2026. Use the story dates on every document, not today's date. The site fills in today by itself, so watch these places:
  - Bills, receipts, payments, stock entries: change the date. On most of them you first tick "Edit Posting Date and Time".
  - Item prices: set "Valid From" to 1 Apr 2026, also as a column in an import file. Skip it, and your story bills come up with a rate of 0. The site lets you save them.
  - Reports: set the date yourself. In the dues reports, keep "Age as on" on Report Date.
  - Stock typed in the wrong order: the site corrects the value in a job every hour. Wait for it before you compare.
- **Time:** about 15 hours, in 4 or 5 sittings.

## What is new here
- **You inherit.** Somebody else set this site up. Some of it is right. You must find out what, before you touch anything.
- **Look first, change later.** A rescue starts with a report, not with a fix.
- **The books must meet the accountant's books** on one day, to the rupee. After that day, the site is the only truth.
- **People lost trust.** A right number is half of the work.

## Your site
1. Make a fresh site on Frappe Cloud, version 16.60, with ERPNext and India Compliance.
2. Restore the client's database into it: file `nirmiti-messy-database.sql.gz`. It was saved on version 16.60. A backup goes into the same version or a newer one, never into an older one. On the new Frappe Cloud: the site, Settings, Danger, Restore, "Upload files". On Classic: open the site in the dashboard and look for restoring from a file. (From the docs, not tried. Trust the screen.)
3. Log in as Administrator through the dashboard. No password from the old site works. That is on purpose.
4. **If the restore doesn't work:** don't lose an evening. Take `Reports from the messy site.xlsx`. All that you need for the report and the decision is in it. Then do the repair as a fresh start on an empty site, and tell Sensei.

The backup shows the evening of Monday 30 November. The talks before that day happen without a site: use the reports.

## The handoff from sales
- **Client:** Nirmiti Ceramics, Morbi. Floor, wall and parking tiles. 64 people, one kiln. Partnership of Bharat Detroja and his son. GSTIN 24AAMFN3357H1Z5.
- **Now on:** a half-built ERPNext site since October, and Tally at the accountant.
- **Sold:** a rescue. First a report with a clear answer, then the repair, then two weeks at their side.
- **In scope:** the state of the site, a decision, books as on 30 November, users, sales, purchases, kiln lots, dues.
- **Out of scope:** the freelancer's bill, a new design, tile design software, payroll, any custom code.
- **Promised date:** Tuesday 1 December 2026, one system.

## People you will meet

| Person | Role | What they care about |
|---|---|---|
| Bharat Detroja | Owner. Decides | A straight answer |
| Komal Vaghela | Office, Project Champion | That her two months were not for nothing |
| Paras Mehta | Outside accountant | His Tally |
| Jignesh Bhalodia | Yard and kiln | Boxes that are really there |

## Story calendar

| Date (2026) | What happens |
|---|---|
| Fri 20 Nov | Bharatbhai's mail |
| Sat 21 Nov | Kickoff call (M0) |
| Mon 23 to Wed 25 Nov | You look at everything, change nothing (M1, M2) |
| Thu 26 Nov | Your report and your answer: save it or start new (M3) |
| Mon 30 Nov, evening | Count in the yard, the accountant's numbers, the repair (M4, M5) |
| Tue 1 to Sat 5 Dec | Week 1 (M6) |
| Sat 5 Dec | Training and sign-off (M7) |
| Mon 7 to Fri 11 Dec | Hypercare, with a surprise a day (M8) |

## What the client sent you
Download these from the case page in the Dojo app, or from the course repo. The sheets also have text copies (`imp-29-….csv`).
1. `Mail from Bharatbhai.txt`
2. `nirmiti-messy-database.sql.gz`: the backup.
3. `Reports from the messy site.xlsx`: trial balance, stock, bills, payments, custom fields, scripts, users.
4. `Accountant and yard 30 November.xlsx`: what Paras has in Tally, what Jignesh counted.

**Reconcile against:** the accountant's trial balance total, his open bills, and the count. Find the cause of every difference. "It didn't match, so I made a journal" is not a cause.

## Milestones

| # | Milestone | You are done when |
|---|---|---|
| M0 | Kickoff call | You know who did what until when, and who can still get in |
| M1 | The doors | You know each user, and every door of the site |
| M2 | The inventory | A list of everything that isn't standard: field, script, print, setting. Used or not |
| M3 | Report and decision | Two pages: what is wrong, why, two ways out with hours and risk, your advice |
| M4 | Repair | Each fault gone, each step in a log. A backup before you start |
| M5 | The books meet | Trial balance of the site = accountant, on 30 Nov |
| M6 | Week 1 | Two kiln lots, three bills, one system |
| M7 | Training and sign-off | Komal works without fear. Paras has logged in once |
| M8 | Hypercare | All support requests and surprises handled |
| M9 | Retrospective | Scored, with your checklist improved |

Checkpoints: the coach checks your site after M3, M5, M6 and M8. In Black Belt nobody tells you how it went until the end.

## Kickoff call: questions worth asking
Don't read these out like a form.
- **The time:** when did he start, when did he stop, who has worked in it since?
- **The money:** which bills went to customers from the site, which from Tally?
- **Taxes:** from which system were the GST returns filed?
- **The trust:** who still believes the site? In which number?
- **Access:** who has a login, who has the Frappe Cloud account?
- **The end:** what must be true on 1 December, so that you say "it is saved"?

## Scoring (100 points)
Discovery 15. Requirements and scoping 15. Configuration correctness 25. Data and reconciliation 20. Client communication and curveballs 15. Documentation and handover 10.

A critical failure caps the score at 60: an unbalanced Trial Balance, Temporary Opening not zero, a change on the site before a backup, or somebody from outside still able to log in on 1 December.

## Retrospective (M9)
1. Your score, by area.
2. Time to first value: backup restored to "the books meet", in hours of your work.
3. Three things you did well. Three to do differently.
4. Add 3 lines to your onboarding checklist: one about the first hour on somebody else's site, one about custom fields, one about trust.
5. Teach back: explain to Komal, in one minute, why her work was not for nothing.
6. What would you advise with 10 bills in the site? With 2,000?
