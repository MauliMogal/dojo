# IMP-50 Urdhvagati Elevators: client pack

Dojo, Black Belt (Real World), core case. A company has Frappe CRM for fourteen months, and nobody opens it. On 31 December the owner decides if he pays again.
Everything here is fictional practice data: the company, people, phone numbers, deals and mails.

You read this file. Don't open `imp-50-urdhvagati-coach-notes.md`: it holds the hidden facts, curveballs and answers.

## How this case works
- **Your site:** not empty. You start with a backup of the client's own CRM. See "Your site" below. You do all the work on the site yourself.
- **Your coach:** Sensei plays the client (Rajnibhai, Nimisha, the seven in sales, the agency). Black Belt: client only, no hints, and incidents that nobody announces. Review at the end.
- **Checks:** press "Check my site" in the chat. Sensei says what it wants to see: an export, a pasted report or a screenshot. Never send a password or an API key.
- **Story dates:** 30 November to 18 December 2026. The site fills in today by itself. Type the story date where a date counts, for example the day a deal was closed.
- **Time:** about 8 hours, in 3 or 4 sittings.

## What is new here
- **The software works.** You repair a habit, not a site.
- **You take away.** This time the best setup is the one with less in it.
- **Look first.** You change nothing until the owner has read your page.
- **Two lists, one truth.** The CRM says one thing, the Excel says another. Neither is right.
- **A date.** On 31 December he pays, or he goes.

## Your site
1. Make a fresh site on Frappe Cloud, version 16.60, with Frappe CRM.
2. Restore the client's database into it: file `urdhvagati-messy-database.sql.gz`. It was saved on version 16.60. A backup goes into the same version or a newer one, never into an older one. On the new Frappe Cloud: the site, Settings, Danger, Restore, "Upload files". On Classic: open the site in the dashboard and look for restoring from a file. (From the docs, not tried. Trust the screen.)
3. Log in as Administrator through the dashboard. No password from the old site works. That is on purpose. To see what one of the seven sees: Desk, User, open the person, "Impersonate".
4. **If the restore doesn't work:** don't lose an evening. Take `Reports from the messy CRM.xlsx`. All that you need for the page and the decision is in it. Then do the repair as a fresh start on an empty site, and tell Sensei.

The backup shows the morning of Monday 30 November. No mail leaves your practice site.

## The handoff from sales
- **Client:** Urdhvagati Elevators, Ahmedabad. They sell and install lifts for builders, hospitals, hotels and housing societies in Gujarat. 40 people, 7 of them in sales.
- **Now on:** Frappe CRM on Frappe Cloud since October 2025. Set up by an agency, Pixelvriksha.
- **Sold:** a rescue. Two weeks, then he decides.
- **In scope:** the CRM: people, stages, fields, lists, leads, deals, the Monday meeting.
- **Out of scope:** the service of lifts that are running, drawings and quotations, the agency's bill, a new website, any custom code.
- **Promised:** on Monday 14 December the sales meeting runs without Excel. On Friday 18 December he says yes or no.

## Client brief
Rajnibhai began with one ladder and a toolbox in 1998. Today his lifts run in 1,100 buildings. He knows most of the liftmen by name. The CRM was the idea of a young sales manager. "He showed it to me on a big screen. Very nice colours." The young man has left.

In their words:
- Rajnibhai, owner: "I don't need a software that tells me what I don't have."
- Nimisha, office: "My sheet is not nice. But it is true."
- Viral, sales: "I have 200 kilometres a day. I don't type."

## People you will meet

| Person | Role | What they care about |
|---|---|---|
| Rajnibhai Limbachiya | Owner. Decides | Lifts, not screens |
| Nimisha Joshi | Office. Makes the Monday sheet | That Monday goes well |
| Hardik, Kajal, Viral, Foram, Jayesh, Tejas, Mansi | Sales | Their customers, their incentive |
| Pixelvriksha | The agency that set it up | Hard to reach |

## Story calendar

| Date (2026) | What happens |
|---|---|
| Fri 27 Nov | Rajnibhai's mail |
| Mon 30 Nov, 11:00 | Kickoff, just after the Monday meeting (M0) |
| Tue 1 Dec | You look at everything, change nothing (M1) |
| Wed 2 Dec | Your page and your answer (M2) |
| Thu 3 and Fri 4 Dec | What is true, deal by deal (M3). The repair (M4) |
| Mon 7 Dec, 10:00 | The Monday meeting (M5) |
| Tue 8 to Thu 17 Dec | Week 1 and hypercare, with surprises (M6). Mon 14 Dec: no Excel |
| Fri 18 Dec | He decides (M7) |

## What the client sent you
Download these from the case page in the Dojo app, or from the course repo.
1. `Mail from Rajnibhai.txt`
2. `urdhvagati-messy-database.sql.gz`: the backup.
3. `Reports from the messy CRM.xlsx`: deals, stages, fields, leads, companies, notes, logins, rules. The deals also as text: `imp-50-deals-in-the-crm.csv`.
4. `Monday sheet.xlsx`: Nimisha's Excel of 30 November, 58 lines. Also as text: `imp-50-monday-sheet.csv`.
5. `imp-50-answers-from-the-team.csv`: comes on Thursday 3 December. For each open deal in the CRM, the answer of the person you would ask. Open it for M3.
6. `imp-50-monday-7-december.csv`: what the seven say in the meeting. Open it for M5.

**Reconcile against:** the Monday sheet and the answers of the team. Where the two lists differ, a person decides, not a formula.

## Milestones

| # | Milestone | You are done when |
|---|---|---|
| M0 | Kickoff | You can tell what happens in the Monday meeting, minute by minute. You know what "it works" means on 18 December |
| M1 | Look | You can say why nobody opens it, with a proof for each reason. A list of all that isn't standard. Every door of the site |
| M2 | One page | For Rajnibhai: the reasons in order of weight, what goes, what stays, repair or start new with hours, and what he must do himself |
| M3 | What is true | Each open deal is alive, won or lost, because a person said so |
| M4 | Repair | A backup, then each step in a log, in an order that hurts nobody |
| M5 | Monday | The meeting runs from the CRM. Each deal is moved by the person who owns it |
| M6 | Week 1 and hypercare | Requests and surprises handled. Monday 14 December without Excel |
| M7 | He decides | He says yes or no. Scored, checklist improved |

Checkpoints: the coach reads your page after M2, and checks your site after M4, M5 and M6. In Black Belt nobody tells you how it went until the end.

## Kickoff: questions worth asking
Don't read these out like a form.
- **Monday:** what happens, who speaks, what is on the table?
- **One deal:** tell me its life, from the first call to the lift that runs.
- **The day it stopped:** when did you open the CRM the last time? What did you see?
- **A right number:** if you had it on Monday, what would you do with it?
- **People:** who has left? Who has their customers now?
- **New enquiries:** where do they land? Who calls them?
- **Money:** what does the incentive of the seven hang on?
- **Access:** whose account is the site in? Who gets the bill?

## Scoring (100 points)
Discovery 15. Requirements and scoping 15. Configuration correctness 25. Data and reconciliation 20. Client communication and curveballs 15. Documentation and handover 10.

A critical failure caps the score at 60: a customer gets a mail because of your repair, a deal that is alive gets lost in it, somebody from outside can still get in after 4 December, or you change the site before Rajnibhai has read your page.

## Retrospective (M7)
1. Your score, by area.
2. Time to first value: from the kickoff to the first Monday meeting that ran from the CRM.
3. Three things you did well. Three to do differently.
4. Add 3 lines to your onboarding checklist: one about the meeting where the numbers are read, one about fields, one about people who leave.
5. Teach back: explain to a colleague at Frappe, in one minute, how you see after ten days that a customer will stop using his CRM.
