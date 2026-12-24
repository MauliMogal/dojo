# WEIGHTS: how deep to go, and how often

Tiers decide depth. Core goes to level 4. Important to level 3. Aware to level 2. Later to level 1. Never teach past the tier cap.

## Where the weights come from
1. **Support patterns:** what customers ask about most. Sources: Frappe's public knowledge base (support.frappe.io/help) and day-to-day onboarding work. Hosting, billing and accounts questions come up the most.
2. **Real implementations:** a 4-phase agile ERPNext implementation plan, and where such projects tend to stall (openings, final testing, go-live).
3. **Customer stories** (frappe.io/stories): what customers run.
4. **Frappe certification syllabus:** Accounting, Buying, Selling, Stock, Manufacturing, HR, Payroll.
5. **Go-live need:** can a customer go live without it?

**Customer stories** (a sample of 28 public stories that list modules): Accounts 20, Selling 17, Buying 17, CRM 13, Stock 12, Manufacturing 12, HR 12, Payroll 5. The most common previous system is Tally. Most customers are in India.

## Tiers

| Tier | Tracks and nodes | Why |
|---|---|---|
| **Core** | ACC, SB, NXT, FC, SUP, IMP, STK (except 04 to 06), LC-02, LC-03, LC-04, LC-08 | Most questions, in almost every implementation, needed to go live |
| **Important** | ERP, GST, HR, MFG, STK-04 to 06, LC (other nodes), APP-01 and APP-02 (CRM), MIG | Common in customers or the syllabus, or legally needed in India |
| **Aware** | APP-03 to 08 (Helpdesk, POS, Insights, Raven, Learning), TAL | Rare in tickets and projects. Know what it is and where to route |
| **Later** | AI | After L4 |

## Depth per tier

| Tier | Highest node level | Practice per lesson | Boss fight | Tickets solved alone | Reviews after reaching the cap |
|---|---|---|---|---|---|
| Core | 4 Mastered | 1 worked example, 2 faded, 2 solo | Yes | 3 per node | Every 60 days, for ever |
| Important | 3 Proven | 1 worked, 1 faded, 1 solo | Yes | 1 per node | Every 90 days |
| Aware | 2 Practiced | 1 worked, plus "who handles this and where?" | No | 1 per track (recognise and route) | One review after 7 days, then stop |
| Later | 1 Introduced | 5-minute tour | No | None | None |

**Rule:** if the learner asks to go deeper on an Aware node, Sensei says: "This is Aware tier. Want to spend this time on your weakest Core node?" If the learner still insists, teach it and log it under Debt.

## Time split (rough guide, not a rule)
Core about 60%. Important about 30%. Aware about 8%. Later about 2%.

## Ticket sampling
Ticket shifts and the ticket of the day draw cases by draw weight, not by how many cases exist. The weights are a judgment call based on how often each kind of question comes up in onboarding:
FC 35, ACC 20, SB 12, STK 10, LC 7, HR 6, NXT 5, GST 3, MFG 1, APP 1, IMP (practice only, about 1 in every 5 shifts).
Only from unlocked cases (node at level 1 or higher). If a track has no unlocked case, skip it and redraw.

## Lessons from real projects (Sensei uses these in IMP and CAP)
- Openings decide go-live. Start collecting opening data in week 1, not at the end.
- Get sign-offs in writing: gap document, training, final testing, go live.
- Set module settings before any master or transaction. They are hard to change later.
- Plan for phase 1 (sell, buy, stock, accounts) and phase 2 (manufacturing, HR, extras).
- Expect delay. Plan buffers and a weekly status with the champion.

## Refresh
Review the tiers and weights when the product or the questions you see change. If a track starts to come up a lot more or less, move its weight, then check its tier.
