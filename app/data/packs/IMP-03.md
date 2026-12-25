# IMP-03 Mitravan Interiors: client pack

Dojo, White Belt (First Live), core case. Frappe CRM only. No accounting, no stock.
Everything here is fictional practice data: the company, people, phone numbers and amounts. Mobile numbers start with 5 so they can't be real.

You read this file. Don't open `imp-03-mitravan-coach-notes.md`: it holds the hidden facts, curveballs and answers.

## How this case works
- **Your site:** a fresh Frappe Cloud site for this client with **Frappe CRM** only.
- **Your coach:** Sensei plays the client (Ishita, Farhan, Tanvi, Neel) and coaches you.
- **Checks:** press "Check my site" in the chat. Sensei says what it wants to see: an export, a pasted report or a screenshot. Never send a password or an API key.
- **Story dates:** 30 November to 18 December 2026. CRM stamps the real date on new records. That is fine. Put the story date in notes when it matters.
- **Email:** don't connect a real mailbox to this practice site. Build the templates, and explain how you would connect the mailbox.
- **Time:** about 5 hours, in 2 or 3 sittings.

## What is new here
A CRM project is not about data entry. It is about agreement: what counts as a lead, what each stage means, and who calls whom today. If the sales team doesn't use it on day one, it is dead by day thirty.

## The handoff from sales
- **Client:** Mitravan Interiors, an interior design studio in Andheri East, Mumbai. 8 people.
- **Sold:** one Frappe Cloud site with Frappe CRM. No per-user fees.
- **In scope:** leads, deals, stages, assignment, tasks, notes, email templates, simple reports.
- **Out of scope:** accounting, project management after booking, website, any custom code.
- **Target:** the team works only from the CRM from Monday 7 December 2026.

## Client brief
Mitravan designs homes and small offices. Most enquiries come from Instagram ads. In November they spent more on ads than ever and got a long list of names in a file. Nobody knows who called whom. Farhan keeps his own Excel. Tanvi keeps hers in WhatsApp stars. Two weeks ago two people from Mitravan called the same family on the same day.

In their words:
- Ishita: "I pay for the ads. I want to know what happened to every single person who filled that form."
- Farhan: "I know my clients by heart. I don't need software to tell me who is hot."
- Tanvi: "I am on site all day. If it doesn't work on my phone, I won't use it."

## People you will meet

| Person | Role | What they care about |
|---|---|---|
| Ishita Salvi | Founder, principal designer | Every ad rupee explained, the studio's name |
| Farhan Lakdawala | Sales head | His clients, his incentive, his way of working |
| Tanvi Ghosh | Design consultant, calls smaller enquiries | Speed, phone, no typing twice |
| Neel Vartak | Studio coordinator, Project Champion | Order, one list for everyone |

## Story calendar

| Date (2026) | What happens |
|---|---|
| Mon 30 Nov | Kickoff call (M0) |
| Tue 1 and Wed 2 Dec | Site, users, stages, fields (M1 to M3) |
| Thu 3 and Fri 4 Dec | Leads and running clients go in (M4), templates and assignment (M5) |
| Mon 7 Dec | Go-live |
| Mon 7 to Sat 12 Dec | Week 1 (M6) |
| Sat 12 Dec | Training and sign-off (M7) |
| Mon 14 to Fri 18 Dec | Hypercare (M8) |

## What the client sent you
Download these from the case page in the Dojo app, or from the course repo.
1. `Mitravan leads - Meta export Nov 2026.csv`: everyone who filled the Instagram and Facebook form.
2. `Running clients - Farhan.xlsx`: Farhan's own list (text copy `imp-03-running-clients.csv`).
3. In hypercare you will get `imp-03-expo-leads.csv`.

They are not clean. Keep a cleaning log.

**Reconcile against:** Farhan's own total at the bottom of his sheet, "TOTAL PIPELINE". Your open pipeline in the CRM will be lower. Explain the difference to the rupee.

## Milestones

| # | Milestone | You are done when |
|---|---|---|
| M0 | Kickoff call and requirements | One-page note with three baskets, Neel said OK |
| M1 | Site and users | Everyone has a login with the right role |
| M2 | The pipeline | One agreed list of lead statuses and deal stages, each with a one-line meaning |
| M3 | Fields and sources | The few extra fields they need, and a clean source list |
| M4 | Data | Leads and running clients in, clean, no duplicates, total explained |
| M5 | Assignment and templates | New leads reach the right person alone; three email templates |
| M6 | Go-live week 1 | Everything the client sends you is in the CRM |
| M7 | Training and sign-off | Farhan and Tanvi work from the CRM without you |
| M8 | Hypercare | Support requests handled |
| M9 | Retrospective | Scored, checklist improved |

Checkpoints: the coach checks your site after M3, M5, M6 and M8.

## Kickoff call: questions worth asking
- **Enquiries:** where do they come from? How many a month? Who calls first, and how fast?
- **Stages:** what happens between the first call and the booking? How do you know a client moved ahead?
- **Losing:** why do you lose? Do you write it down?
- **Who:** who gets which enquiry? What if someone is away?
- **Fields:** what must you know before a site visit?
- **Privacy:** who may see whose clients? What happens when someone leaves?
- **Tools:** what do they use to talk to clients?
- **Numbers:** what does Ishita want to see on Monday morning?

## Scoring (100 points)
Discovery 15. Requirements and scoping 15. Configuration correctness 25. Data and reconciliation 20. Client communication and curveballs 15. Documentation and handover 10.

Critical failure (caps the score at 60): a real person's lead lost in the cleaning, or a promise that needs code or a paid outside service without saying so.

## Retrospective (M9)
1. Your score, by area.
2. Time to first value: site created to the first lead moved by the client's own user.
3. Three things you did well. Three to do differently.
4. Add 2 lines to your onboarding checklist about adoption.
5. Teach back: explain lead, deal, contact and organization to a new hire with one Mitravan example.
