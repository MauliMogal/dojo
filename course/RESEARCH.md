# Dojo research: a practice system from onboarding specialist to team lead

Research report from 24 Dec 2026. **Update 25 Dec 2026:** the course now runs 3 months (25 Dec 2026 to 31 Mar 2027), implementation only. [PLAN.md](PLAN.md) replaces this report's 6-level full-year plan, weekly rhythm and leadership track (section E). Everything else here still applies. Numbers in [brackets] point to the sources list at the end. The report's own caveats apply: story counts are approximate, outcome figures in stories are marketing claims, Busy/Vyapar/Zoho/QuickBooks file layouts are guesses, and the v16 MCP server, Tally Migrator on Frappe Cloud, India Payroll install path, Frappe One, healthcare app status, eTIMS/ZATCA partner apps and some GST rules still need checking.

## Bottom line
Build the 2027 practice system as **6 levels and 36 core practice implementations (plus 12 reserve cases)**. Each case is a fictional client with its own Frappe Cloud site, real-looking legacy files and planted curveballs. Claude checks every site through the **MCP server built into Frappe v16**. The case mix follows Frappe's real customer stories: mostly Indian manufacturers and traders moving off Tally and Excel. A leadership strand runs through every level and takes over in the last level.

- **Structure:** 6 levels, 36 core cases, about 10 hours a week (three weekday evenings plus a weekend block), from a fresh no-data onboarding to reviewing other people's sites and training a new hire by Nov-Dec 2027. Real onboardings Mauli does become new cases that replace reserve cases.
- **What to practise most:** in Frappe's public stories, manufacturing is about 37% of roughly 123 stories found, India about 57%, and Tally the most named legacy system. Centre practice on "Indian SME off Tally/Excel onto ERPNext + India Compliance (+ Frappe HR)". Also include Middle East trading, African agriculture and manufacturing, and CRM/Helpdesk/HR-only cases.
- **How Claude checks the work:** Frappe v16 ships a built-in MCP server at `/api/v2/mcp` with 13 tools that respect the connecting user's permissions. Claude connects to it as a custom connector using OAuth or an API token [1]. Use a dedicated read-only "Coach" user on each practice site.

## 1. What Frappe's success stories say about real demand
frappe.io/stories shows 30 stories per page across 3 pages, with filters for more than 35 industries [2]. The blog's customer-stories category runs to 6 pages [3]. About 123 stories were catalogued; about 70 have checked details. Pages 2-3 of /stories and the erpnext.com case studies could not be loaded, so counts are approximate.

Selected verified stories (company, country, industry, legacy system, implementer, notable detail):
- Sandeep Enterprises, India, trading, Tally + Excel, ERPNext + Frappe HR, 30 custom print formats [4]
- Refex Industries, India, coal logistics, Tally, Tridots, custom fleet and trip apps [5]
- Walnut School, India, education, custom ERP, ERPNext + HR + Education + LMS [6]
- The Catalysts Group, India, enzymes, Tally + sheets, Kanak, custom PF/ESIC app [7]
- Sandra Shroff Gnyan Dham School, India, education, Tally, GreyCube, parent portal [8]
- CIIE-IIMA, India, incubator, QuickBooks (tried Zoho Books), GreyCube [9]
- Fabriclore, India, textile D2C, six tools incl. Tally, Shopify tools and Google Sheets consolidated [10]
- beadedstream, USA, IoT manufacturing, QuickBooks + Fishbowl + Pipedrive, claims about $60k a year saved [11]
- Multicolor Steel, India, steel, SAP ECC, self-implemented, claims about $500k a year licences saved [12]
- Vijay Mamra, India, food, SAP, Sanskar Technolab, live in 2 months [13]
- FR8, India, logistics, SAP B1, 3 months + 1 month parallel run [14]
- Rio Innobev, India, beverages, Tally + Excel, zero-customisation policy [15]
- MahaOnline, India, government, paper + Excel, phase 1 in 4 weeks [16]
- Aprazer Healthcare, India, pharma manufacturing, Zoho + Busy + Tally + custom pharma ERP, Matiyas [17]
- Global Calcium, India, pharma, manual HR, Girman [18]
- Bigger Steel, Cropchem, Meru Greens, Victory Farms, Kenya, Navari [19][20][21][22]
- DTRT Apparel, Ghana, Auriga [23]
- Newmatik, Germany, electronics, MS Navision, in-house [24]
- Al Kiyumi, Oman, switchgear, Tally + Excel + paper [25]
- Fashion Planet, UAE, retail with POS and Shopify sync [26]
- Zerodha, India, HR for 1,000+ employees [27]
- SELCO, India, 60 energy centres, implemented by Frappe [28]
- Genfocus, UAE, Craft Interactive, claims about 25% lower operating cost [29]
- Orient Electric, India, Frappe CRM only [2]
- Fixcent, India, CRM only [30]
- Gurukrupa Export, India, Helpdesk + Learning only [31]
- Aadarana, India, NGO donor management [2]
- The Green Acres Academy, India, 4,000+ students, 4 legal entities [2]
- Precious Alloys, India, replaced SAP [2]
- Kapila Cattle Feed, five plants on one cloud ERPNext [2]

Frequency (approximate, catalogued stories only):

| Dimension | Pattern |
|---|---|
| Industry | Manufacturing about 45; food and beverage 12; trading/distribution about 11; education about 11; retail/e-commerce about 7; agriculture/livestock 6; logistics 5; healthcare about 5; NGO 5; services about 6 |
| Region | India about 70; Middle East about 16; Africa about 10; Asia-Pacific outside India about 8; Europe about 6; Americas about 4 |
| Legacy system (where stated) | Tally 11; Excel/sheets about 8; paper about 6; SAP 5; QuickBooks 3; Zoho 2; custom 2; Busy 1; Navision, Oracle, Xentral, Freshworks 1 each. No Marg or Odoo migrations found |
| Products | ERPNext almost all; Frappe HR about 13; CRM about 12; Helpdesk 3; LMS 3; POS 3 |
| Implementer | Navari 4, GreyCube 3, about 14 other partners 1 each, Frappe direct (SELCO, Starfire), self-implemented about 5 |

Interpretation: published stories lean towards larger, partner-led showcase projects. Small self-serve Frappe Cloud customers (the kind Mauli onboards daily) are probably under-represented (inference). From January, log the industry, legacy system and modules of each real onboarding and re-weight the case mix every quarter.

Implementation archetypes, most to least common in the stories:
1. Indian manufacturer (discrete, process or food) moving off Tally/Excel, often with HR.
2. Indian trading/distribution company moving off Tally.
3. FMCG/food company with a distributor network.
4. School or education group (fees, multiple entities).
5. Middle East trading/retail (VAT, multi-currency, POS).
6. African agriculture or manufacturing, delivered by a partner.
7. Services/projects/professional firm replacing many SaaS tools.
8. Single-app customers (CRM-only, Helpdesk-only, HR-only, LMS-only).
9. Pharma/medical (batches, quality).
10. NGO/government.

Retail with POS, D2C with Shopify, multi-company groups and exporters each appear a handful of times.

## 2. Legacy data Indian SMEs actually hand over
**TallyPrime**
- Any report exports with Ctrl+E to Excel, PDF, XML or JSON [32].
- The list of ledgers with groups comes from Chart of Accounts > Ledgers [33].
- Bill-by-bill receivables (date, reference, pending amount, due date, overdue days) appear only if "Maintain bill-wise details" is on [34][35].
- Address, GSTIN and phone are not in the plain ledger list. They need extra export work, which is why real client files often arrive without GSTINs [33].
- Excel can silently damage numeric-looking fields, so check GSTIN and phone columns after export [33].
- The financial-statement export gives Trial Balance, Stock Summary (opening and closing), Sundry Debtors and Sundry Creditors, party-wise or bill-wise [36].
- Masters export as XML via Gateway > Export > Masters [37].

**Marg ERP (pharma/retail)**
- Batch-wise stock exports to Excel with item, batch, expiry, quantity and MRP [38][39].
- A real Marg to ERPNext migration repo records these quirks [40]: the stock export has quantities but no purchase rate (ERPNext needs a valuation rate); negative stock cannot be imported; the same batch number is reused across items; expired stock is mixed with saleable stock.

**Busy, Vyapar, Zoho Books, QuickBooks:** exact export layouts not verified. Specs below are informed guesses: test against a real client file first. ERPNext has a documented QuickBooks Migrator [41].

## 3. How implementations are actually done (Frappe sources)
**Frappe's partner playbook** (frappe.io/partner/implementation) [42]:
- Scope around business problems, not module lists, and use as many standard features as possible.
- Go live in phases: sales, purchase and inventory live within 1-2 months, not one big launch after 3-4 months.
- Name a customer-side **Project Champion** and give the customer their own tasks: sharing masters in the agreed format, explaining processes, the user and role matrix, testing.
- Separate staging and production sites when custom apps are involved.
- Weekly reviews and a 3-4 level escalation matrix on both sides.
- Never accept a customisation request verbally.
- Sort every requirement into three baskets: **Covered As Is / Minor Tweaks / Code Changes**.
- Written sign-offs for training and UAT.
- A go-live plan with contingency, and switch off the legacy system.
- **Go-live sign-off after about a month of stabilisation.**
- Post-implementation feedback on Overall, Clarity, Communication, Completeness and Timeliness.
- A handover form to support.

**Opening balances** (docs.frappe.io), loaded in this order, with a Trial Balance check after each stage [41]:
1. Opening Invoice Creation Tool (outstanding invoices, keeps ageing, no taxes added) [43][41]
2. Opening payments and advances [41]
3. Stock Reconciliation with purpose "Opening Stock" [41][44]
4. Assets [41]
5. Opening Journal Entry for whatever remains [41]

When everything is loaded, **Temporary Opening must be zero** [45]. Never put stock value in the opening Journal Entry: perpetual inventory already posts it [46].

**Tally Migrator** (frappe/tally_migrator):
- Free and open source [47].
- Takes a Tally Masters XML and migrates customers, suppliers, groups, items, units, warehouses, chart of accounts, cost centres, opening balances, outstanding receivables and payables, opening stock, price levels, BOMs and batches [47].
- Gives a reconciliation report against Tally's opening trial balance; runs can be reverted [48][49].
- Does not migrate historical vouchers. GST fields need India Compliance [48].
- Built and tested on ERPNext v16 with TallyPrime [48].
- The README says TDS/TCS and HR/Payroll are not yet supported, and foreign-currency advances and custom fields (UDFs) are left out, with skipped items in the Migration Log. The Frappe Forum launch post lists BOM co-products/by-products as unsupported.
- It is a bench app. frappe/pilot PR #487 (Sept 2026) records an install bug that a Frappe engineer said would be fixed, so test the install on Frappe Cloud before a case depends on it.

**India Compliance**
- In GST Settings, turn on API Features, e-Invoicing and e-way bill, then add GSP credentials [50][51].
- Developer docs: turn on "Use API in Sandbox Mode?"; sandbox calls are not billed; in the sandbox you cannot update transporter or vehicle details, and e-way bill distance must be a dummy value between 1 and 4000 km.
- GSTR-1 can be prepared, uploaded and filed from ERPNext. GSTR-3B is prepared in ERPNext and filed on the GST portal [52][53].
- Changes to periods whose GSTR-3B is filed are blocked [51].
- e-way bills can be made for job-work Stock Entries [54].
- Usual reasons an invoice is missing from GSTR-1: no GST rows, wrong GSTIN or period, or data changed after the return was generated [51].

**India payroll**
- In Frappe HR, PF, professional tax and income tax are salary components with formulas; income tax is "Variable Based On Taxable Salary" and needs a Payroll Period and Income Tax Slabs [55][56].
- Frappe's India Payroll app adds PF with the ECR file, ESI, state-wise PT, labour welfare fund and old/new tax regimes (partner sources) [57][58].
- Partners run a past month as a trial payroll and compare it with what was actually paid before go-live [59]. Good verification check to copy.

**Industry methodology:** SAP Activate has six phases: Discover, Prepare, Explore, Realize, Deploy, Run. Fit-to-standard workshops show standard processes in a working system and log the gaps; hypercare follows go-live [60][61][62]. Frappe's "standard features first" is the same idea [42].

## 4. What other ERP vendors do that is worth borrowing
- **Odoo:** functional certification of about 120 questions in 1.5 hours, 70% pass mark, negative marking (per exam guides; Odoo's own page not opened). Partner methodology uses a Project Leader / SPoC / key-user model [63]. Partner "points" for deploying in fewer hours than quoted, success in 3 industries, going live with no outside help [63]. **Borrow:** a points ledger, a timed knowledge check per level, "3 industries" breadth goals.
- **SAP Activate:** **borrow** fit-to-standard demos on a pre-configured site before configuration is discussed, and quality gates between phases [64][62].
- **NetSuite SuiteSuccess:** industry pre-configured editions with roles, dashboards and KPIs; marketed as go-live in as little as 100 days. **Borrow:** an industry starter-kit checklist per archetype.
- Microsoft Business Central, Zoho and Tally certification were not researched.

## 5. Learning science, turned into rules
- **Cognitive apprenticeship** (Collins, Brown and Newman): model while thinking aloud, then coach, scaffold, fade; the learner explains and reflects [65][66][67]. In practice: Claude demonstrates in Level 1, coaches in Level 2, hints only in Levels 3-4, plays client-only in Level 5.
- **Worked examples help beginners but hinder experts** (expertise reversal). Fade worked steps gradually [68][69][70][71]. In practice: each new skill appears first fully walked through, then partly completed, then open.
- **Desirable difficulties** (Bjork): spacing, interleaving, retrieval practice and generating answers first lower practice performance but improve retention. Retrieval only helps if it mostly succeeds; practice that is too hard hurts confidence [72][73][74]. In practice: aim for about 70-85% success on drills (design target, not a research figure), and mix modules within a case.
- **Engagement and drop-off:** no specific research found; the engagement rules here are design judgement.

## 6. Leading onboarding / customer success
Frappe's partner model already names the pieces: a Frappe-side Customer Success Manager in the escalation path, project analysis by active / behind schedule / overdue tasks, sign-offs, feedback scores and a support handover [42]. Metric definitions below are standard SaaS practice, not Frappe figures:

| Metric | Definition to practise |
|---|---|
| Time to first value | Signup to first real transaction (first submitted invoice or payroll) |
| Time to go-live | Kickoff to legacy system switched off |
| Activation | Share of paying sites with the core workflow live by day 30 |
| Onboarding completion | Milestones done / planned |
| 90-day churn / downgrade | Cancellations in the first 90 days |
| CSAT/NPS | Post-go-live feedback, using Frappe's five parameters |
| Rework rate | Review findings per site |

## 7. Practical set-up
**MCP server built into Frappe v16** (docs.frappe.io):
- Endpoint `https://<site>/api/v2/mcp`, on by default on new sites (System Settings > AI Agents) [1][75].
- Auth: OAuth, or an API token sent as `Authorization: token KEY:SECRET` [1].
- 13 tools incl. search_doctypes, get_doctype_schema, list_documents, get_document, count_documents, create/update/delete_document, call_method, call_document_method [1].
- Enforces Frappe permissions and needs a Desk user [1].
- The Frappe Marketplace guide says it needs Frappe **v16.53.0 or later**, not on v15; v16.53.0 dated 22 Oct 2026 with settings flagged beta (Transformance.ai survey). The older frappe/mcp library is deprecated.
- Connect in Claude: Settings > Connectors > Add custom connector [1][76].
- **Recommendation:** on every practice site, create a "Coach" user with read-only roles and connect as that user, so the checker can never change Mauli's work. REST API is the fallback.
- A 403 means checking that the user has Desk access and that CORS allows the origin; OAuth clients need "Enable Dynamic Client Registration" in OAuth Settings. Confirm with the Frappe Cloud team.

**Frappe Cloud sites:** new Frappe Cloud hosting from $25 / Rs 2,500 a month (Starter), 7-day trial [77][78]; Frappe Cloud Classic from $10 / Rs 820 a month, 14-day trial [77]; no per-user fees [79][80][77]. Level-1 cases fit in a trial. Keep 2-4 sites live and drop each after its retrospective. Rough cost about Rs 2,000-10,000 a month (estimate). Ask internally whether employees get free demo sites. Site deletion/restore not verified.

**Frappe One** (from 1 Jan 2027): no public docs found. Treat as unknown; add a case once it ships.

## A. Levels, case counts and time plan

| Level | When (2027) | Core cases (reserve) | Coach role | Typical case | Hours per case |
|---|---|---|---|---|---|
| 1 First Live | Jan-Feb | 4 (1) | Models, then coaches | Fresh, no data, 1-3 modules | 6 |
| 2 Small Migrations | Mar-Apr | 6 (2) | Coaches | Excel/Tally/Marg masters + opening balances | 10 |
| 3 Multi-module + Compliance | May-Jul | 8 (2) | Hints only | Stock + GST e-invoice + HR or POS | 14 |
| 4 Complex | Aug-Oct | 8 (2) | Client only; reviews afterwards | Manufacturing, multi-company, job work, export | 20 |
| 5 Global + Partner Handoff | Oct-Nov | 5 (2) | Client + partner personas | UAE/Africa/EU/US, enterprise scoping | 18 |
| 6 Lead and Review | Nov-Dec | 5 (3) | Plays juniors and an executive | Review, train, run a queue | 10 |

About 500 hours over about 50 weeks. Why 6 levels: each level adds exactly one new kind of difficulty: data, then breadth, then complexity, then other contexts, then other people. Going up a level needs an average retrospective score of at least 75% on the last two cases and no "critical" verification failures.

Weekly rhythm (about 10 hours):
- Mon, Wed, Thu evenings, 45-60 min: a client email or ticket from the current case, data cleaning, and a 10-minute retrieval drill.
- Saturday, 3-4 hours: main build session.
- Sunday, 2 hours: UAT/role-play with Claude as the client, Claude's verification pass, the retrospective, 20 minutes on the leadership track.
- Every 6th week is a light week.
- Real onboardings: a 10-line summary after each; once a month Claude turns the most instructive one into a new case that replaces a reserve case.

## B. Case catalogue (48 cases; * = core path)
Names are invented and not collision-checked. Run a quick web search before using a name.

**Level 1: First Live (no legacy data)**
1. * **Pramukh Print Studio**: print shop, 6 staff, Pune. Selling/Accounts, India Compliance. Data: photos of a paper invoice book. Scenarios: setup wizard, chart of accounts, SAC-coded service items, quotation to invoice to payment, logo print format. Curveballs: invoice numbering continues from paper #457; gets GST registration next month. FC NXT ERP SB ACC GST LC.
2. * **Mitravan Interiors**: interior design, 8 staff, Mumbai. Frappe CRM only. Data: Instagram lead list. Lead sources, deal stages, email templates, assignment. Curveballs: demands WhatsApp integration (marketplace/partner question); sales head and owner disagree on stage names. FC APP IMP.
3. * **Zaltrix Cloudware**: SaaS, 25 staff, Hyderabad. Helpdesk only. Email account, teams, SLAs with a holiday list, canned replies, knowledge base. Curveballs: forwarding loop creates duplicate tickets; CEO wants priority SLAs for 3 VIP customers. FC APP LC.
4. * **Rasvanti Kitchenware Traders**: new trading firm, 10 staff, Indore. Stock/Buying/Selling/GST, 2 warehouses. Curveballs: sells by box and by piece; first customer is out of state (IGST). NXT SB STK GST ACC.
5. **Tarangini Day Care**: 3 centres, 30 staff, Ahmedabad. Frappe HR: holidays, leave, attendance, simple payroll with PF and Gujarat PT. Curveballs: one centre has a different weekly off; owner wants salary advances. HR LC.

**Level 2: Small Migrations**
6. * **Bhavyam Electricals Distributors**: Nagpur, 15 staff. Tally: List of Ledgers, Bills Receivable/Payable, Trial Balance, Stock Summary. Tally Migrator vs Data Import. Curveballs: duplicate parties ("Sharma Elec" / "Sharma Electricals"); mid-year cutover against books dated 1 April. TAL MIG ACC STK GST.
7. * **Kalakriti Handloom Boutique**: Jaipur, 5 staff. POS + item variants. Google Sheet stock. Curveballs: "XL / X-L / Extra Large"; loyalty points asked mid-project. STK SB APP MIG LC.
8. * **Ekansh Pipes and Fittings**: Ludhiana trader. Busy exports. Curveballs: HSN missing on 30% of items; negative stock in Busy. MIG STK GST.
9. * **Saptak Digital Agency**: Pune, 20 staff. Zoho Books to ERPNext Projects/Timesheets billing. Curveballs: open invoices in USD; monthly retainer billing. MIG ACC APP.
10. * **Arogyadhan Medicals**: 2 pharmacies, Nashik. Marg batch stock to POS with batch and expiry. Curveballs: one batch number shared by two medicines; expired stock still on the shelf. MIG STK APP GST.
11. * **Kesarvan Cafe and Bakery**: Kochi. POS + simple BOMs. Curveballs: restaurant GST with no input tax credit; table-wise kitchen order tickets (not standard). APP MFG GST IMP.
12. **Prakashpath Education Trust**: Pune NGO. Excel donor list; cost centres per project. Curveballs: FCRA funds need separate bank accounts and ledgers; 80G receipt print format. ACC LC MIG.
13. **Vidyankur Public School**: 800 students. Excel fee register; Education app or ERPNext fees. Curveballs: sibling discount; instalments with late fees. APP ACC MIG.

**Level 3: Multi-module + Compliance**
14. * **Dhanvarsha Agro Inputs**: Rajkot, 40 staff. Full Tally; e-invoice and e-way bill; batches. Curveballs: turnover crosses the e-invoice threshold; 12 invalid GSTINs. TAL MIG GST STK.
15. * **Kinetik Fabricators**: Pune, 60 staff. BOMs, work orders, Tally + Excel BOMs. Curveballs: BOM sheet in kg vs stock in pieces; scrap. MFG STK MIG.
16. * **Rangreza Apparels**: Tiruppur. Variants, stitching job work, Tally. Curveballs: 2,000-SKU variant explosion; job worker returns short. MFG STK GST TAL.
17. * **Shilpanjali Infra Builders**: Nashik. Projects, cost centres, material requests, RA bills. Curveballs: retention money; site stores as warehouses. APP ACC STK.
18. * **Dentiva Dental Clinics**: 3 clinics, Bengaluru. Invoicing, consumables stock, Frappe HR. Curveballs: per-doctor revenue reports; healthcare app status unclear (check before promising). APP HR LC.
19. * **Zestora Naturals**: D2C skincare. Shopify + ERPNext; Zoho Inventory export. Curveballs: marketplace returns; second state GSTIN mid-project. APP STK GST MIG.
20. * **Ksheera Valley Milk Producers**: dairy. Process manufacturing, batches, short shelf life. Curveballs: fat-based milk pricing; daily route-wise deliveries. MFG STK SB.
21. * **Prabal Security Services**: 450 guards. Excel payroll to Frappe HR + India Payroll. Curveballs: mid-year start needs YTD tax figures; PT for Maharashtra and Karnataka. HR MIG.
22. **Vayuveg Transport Co.**: Surat. Trip-sheet Excel; vehicles as assets; freight billing. Curveball: GST for goods transport agencies (verify current rules). ACC GST LC.
23. **Annapurti Mini Marts**: 4 stores. Busy POS to POS profiles, central warehouse. Curveballs: barcode duplicates; cash short at POS closing. APP STK MIG.

**Level 4: Complex**
24. * **Trivikram Group**: 3 companies (trading, manufacturing, rentals); 3 Tally companies. Curveballs: inter-company balances don't match; consolidated statements. TAL MIG ACC IMP.
25. * **Ksharam Specialty Chemicals**: Vapi. Batches, quality inspection, by-products, job work inward. Curveballs: QC-failed batch already dispatched; e-way bill for job work. MFG STK GST.
26. * **Precisia Auto Components**: Chakan. Subcontracting (plating), ITC-04. Curveballs: scrap returned by job worker; OEM's ASN label format. MFG GST LC.
27. * **Aushadhalaya Pharma Distributors**: Marg; schemes (free qty), near-expiry returns, drug licence fields. Curveballs: 20 reused batch IDs; Marg stock without purchase rates. MIG STK GST LC.
28. * **Kashida Handicraft Exports**: Moradabad. USD/EUR, LUT exports, packing list. Curveballs: exchange gain/loss on advances; buyer changes the Incoterm. ACC SB GST LC.
29. * **Ushmak Boilers**: engineer-to-order + milestone billing. Curveball: sales promised a feature that needs code (partner handoff). MFG APP IMP.
30. * **Vistarak Packaging**: SAP Business One to ERPNext, 200 users. Curveballs: 8 years of history demanded; power user blocks UAT. MIG IMP MFG.
31. * **Nirmiti Ceramics**: rescue of a half-built site left by a freelancer. Curveballs: undocumented custom fields; wrong valuation method. IMP LC STK.
32. **Haritkranti Farmer Producer Co.**: farmer procurement, crop batches. Curveball: purchases from unregistered farmers (check reverse charge). STK GST ACC.
33. **Suryadhara Solar EPC**: projects + installation + subsidy tracking. Curveball: subsidy delayed, receivables disputed. APP ACC.

**Level 5: Global + Partner Handoff**
34. * **Sahil Crest General Trading LLC**: Dubai. UAE VAT, AED/USD; QuickBooks export. Curveball: re-export and designated-zone VAT question (route to a partner). ACC MIG SB.
35. * **Mlima Fresh Exporters**: Nairobi. Horticulture exports; QuickBooks. Curveball: KRA eTIMS e-invoicing needs a partner app (verify). MIG ACC IMP.
36. * **Bruckwerk Engineering GmbH**: Germany. Projects + DATEV export (precedent: ELAN e.V. [81]). Curveball: works council objects to timesheets. APP IMP.
37. * **Ridgeway Sensorworks**: Colorado, USA. QuickBooks Online + inventory sheet (precedent: beadedstream [11]). Curveball: sales tax automation out of scope. MIG MFG IMP.
38. * **Suvarnabhoomi Foods Ltd**: 6 plants, 1,200 staff. Frappe scopes, a partner builds custom work. Deliverable: fit-gap in three baskets + partner handoff document. IMP MFG HR.
39. **Lautan Biru Seafood Trading**: Malaysia. Multi-currency, batches. IMP STK ACC.
40. **Wadi Qamar Contracting**: Saudi Arabia. ZATCA e-invoicing via partner app (verify); Arabic print format. LC IMP.

**Level 6: Lead and Review**
41. * Review a "junior's" trading site with 9 planted errors (Temporary Opening not zero, missing HSN, wrong GST template, etc.). Write findings and coaching notes.
42. * Review a payroll site: PT state wrong, ESI ceiling ignored, YTD figures missing.
43. * Executive escalation: CFO of case 24 furious after a failed month-end close. Run the call, root-cause analysis and recovery plan.
44. * Train a new hire: design their first 2 weeks using Level 1 cases; Claude plays the new hire and Mauli marks their teach-back.
45. * Run a queue: triage 20 fictional signups into self-serve, assisted or partner, then run 3 parallel onboardings with Claude playing juniors.
46. Metrics review: cohort dashboard of 30 onboardings; find the bottleneck stage and propose a fix.
47. Partner escalation: partner is late and the customer threatens to churn.
48. Write the team playbook v1 from all retrospectives.

## C. Legacy file specifications (plant 3-6 problems per file)

| Source / file | Sheets and columns | Sample row | Problems to plant |
|---|---|---|---|
| Tally - List of Ledgers.xlsx | Ledger Name, Under (Group), Opening Balance, Dr/Cr, GSTIN/UIN, State, Address, Pincode, PAN | "Sharma Elec / Sundry Debtors / 48,250.00 / Dr / 27ABCDE1234F1Z5 / Maharashtra" | Duplicate parties; GSTIN with wrong check digit or 14 chars; state "MH"/"Maha"/"Maharashtra"; GSTIN state code not matching state; GSTIN in scientific notation |
| Tally - Bills Receivable / Payable | Date, Ref No, Party, Pending Amount, Due On, Overdue by days | "12-Nov-26 / SI/245 / Sharma Elec / 18,000 Dr / 12-Dec-26 / 12" | Ledger total not equal to sum of bills; "On Account" lines; advances shown as Cr |
| Tally - Trial Balance | Particulars, Debit, Credit (groups expandable) | "Sundry Debtors / 6,42,300" | Difference in opening balance; P&L lines carried into a mid-year opening |
| Tally - Stock Summary | Item, Group, Unit, Closing Qty, Rate, Value (godown-wise optional) | "PVC Wire 1.5mm / Wires / Coil / 120 / 1,150 / 1,38,000" | Negative qty; blank rate; "Nos/NOS/pcs"; missing HSN; value with zero qty |
| Tally - Day Book | Date, Particulars, Voucher Type, Vch No, Debit, Credit | - | Reference only; tests "we want all history" scope creep |
| Tally - Masters.xml | XML export for Tally Migrator | - | Cutover date left blank (opening balances land a year late, a documented risk) [82] |
| Marg - Batch Stock.xls | Item, Company, Pack, Batch, Expiry (MM/YY), Qty, MRP | "Paracip 500 / ABC Pharma / 10x10 / PB2311 / 08/27 / 45 / 32.50" | No purchase rate; reused batch across items; expired lines; negative qty; expiry as text |
| Marg - Party/Outstanding | Party, Area, DL No, GSTIN, Bill No, Date, Amount | - | Missing drug licence numbers; credit notes not adjusted |
| Busy (guessed layout) - Item Master, Account Master, Outstanding | Name, Alias, Group, Unit, HSN, Tax Category, Op. Qty/Value | - | Duplicate alias codes; tax category "GST 18%" vs "18" |
| Excel - Customers.xlsx | Name, Mobile, City, GST No, Credit Days, Balance | - | Merged cells, totals row, "Rs 12,000/-" as text, two people in one cell |
| Google Sheets - Stock (tab per godown) | Item, Size, Colour, Qty, Cost | - | Tabs out of sync; #REF! errors; colours spelt three ways |
| Zoho / QuickBooks (guessed layout) - Customer, Invoice, Item CSVs | Standard CSV exports | - | Multi-currency balances; inactive customers still in the file |

**Fixed rule:** every file carries a "client's own total" (e.g. "Debtors as per Tally: Rs 6,42,300") that Mauli must reconcile against.

## D. Standard template for one practice implementation
1. **Client brief (1 page):** business, size, products, pains phrased as problems, deadline, budget sensitivity.
2. **Personas (3-4):** owner/sponsor, Project Champion, sceptical accountant or power user, end user. Each has a goal, a fear and a speaking style.
3. **Kickoff/discovery role-play:** Claude plays the client. Mauli must uncover at least 5 hidden facts using a question bank (volumes, GST registrations, approvals, reports they rely on, who resists).
4. **Requirements document:** problems to requirements to three baskets (As Is / Minor Tweak / Code to partner). Client sign-off. Nothing verbal.
5. **Plan with milestones:** M1 site and setup; M2 masters; M3 opening balances; M4 transactions UAT; M5 training; M6 go-live; M7 hypercare. Include customer tasks.
6. **Data files:** from section C, with a data-cleaning log.
7. **Checkpoints:** Claude verifies at M2, M3, M4 and M6.
8. **Verification checks** (read-only Coach user):
   - Masters: counts match the source; no duplicate customers by GSTIN; every stock item has HSN and a valid UOM; addresses carry state and GST category.
   - Opening: Trial Balance equals the client's; Temporary Opening = 0; receivable/payable ageing matches the bill list; stock value equals the stock summary.
   - Transactions: test invoice carries the correct GST template (intra vs inter-state); e-invoice in sandbox; e-way bill where relevant.
   - Payroll: trial month matches the past payslip.
   - Configuration: roles per user matrix; naming series; print format.
   - Hygiene: no Administrator use by end users; backups on.
9. **Curveballs:** at least 2 per case, unannounced, as client emails.
10. **Training and teach-back:** Mauli trains a persona; Claude plays the confused user and asks for the process back.
11. **Go-live sign-off:** checklist plus "legacy switched off".
12. **Hypercare:** 5-8 first-week tickets.
13. **Retrospective and rubric (100 points):** Discovery 15, Requirements and scoping 15, Configuration correctness (site checks) 25, Data migration and reconciliation 20, Client communication and curveball handling 15, Documentation and handover 10. Plus Frappe's five feedback parameters from the client persona. Critical failures (unbalanced Trial Balance, wrong GST) cap the score at 60.

## E. Leadership track woven through the levels
- Level 1: write your own onboarding checklist; log time to first value for every case.
- Level 2: segmentation drill: classify each case as self-serve, assisted or partner, and justify.
- Level 3: track activation and rework across your cases; draft handover-to-support forms.
- Level 4: escalation-matrix role-plays; fit-gap and partner-handoff documents; quality-review your own Level 2 sites.
- Level 5: price the effort; decide what Frappe keeps in-house vs partners; set a weekly review cadence.
- Level 6: review others' work, coach, train a new hire, run a queue and cohort dashboard, write playbook v1.
- Throughout: turn each real onboarding into a case.
- AI at scale: the Coach-user check is a prototype of an automated quality-review step a future team could run on every onboarding site (proposal, not current Frappe practice).

## F. Top 10 rules for keeping it engaging all year
1. Build from day one: every week ends with something live on a real site.
2. One client, one story: personas, deadlines and consequences carry through the case.
3. Unannounced curveballs: at least two per case, as emails or tickets.
4. Fast, specific feedback: a site check within 24 hours of each milestone.
5. Fade the coach: from demonstrating to client-only; less help is earned.
6. Mix and space: old skills return in new industries; 10-minute drills three times a week.
7. Visible progress: points ledger, level badge, "industries conquered" map.
8. Real feeds the sim: monthly cases from real onboardings.
9. Protect the rhythm: fixed slots, a light week every 6th week, a 10-hour cap.
10. Every case ends in a retrospective: score it, write one playbook rule, teach it back.

## Sources
1. https://docs.frappe.io/framework/guides-integration/mcp
2. https://frappe.io/stories
3. https://frappe.io/blog/customer-success-stories
4. https://frappe.io/stories/Sandeep%20Enterprises
5. https://frappe.io/stories/Refex%20Industries%20Limited
6. https://frappe.io/stories/Walnut%20School
7. https://frappe.io/stories/The%20Catalysts%20Group
8. https://frappe.io/stories/Sandra%20Shroff%20Gnyan%20Dham%20School
9. https://frappe.io/stories/CIIE-IIMA
10. https://frappe.io/stories/Fabriclore%20Retail%20Private%20Limited
11. https://frappe.io/stories/beadedstream
12. https://frappe.io/stories/Multicolor%20Steel
13. https://frappe.io/stories/Vijay%20Mamra
14. https://frappe.io/stories/FR8
15. https://frappe.io/stories/Rio
16. https://frappe.io/stories/Maha%20Online
17. https://frappe.io/stories/Aprazer%20Healthcare%C2%A0Pvt.%C2%A0Ltd.
18. https://frappe.io/stories/Global%20Calcium%20Pvt%20Ltd
19. https://frappe.io/stories/Bigger%20Steel
20. https://frappe.io/stories/Cropchem
21. https://frappe.io/stories/Meru%20Greens
22. https://frappe.io/stories/Victory%20Farms
23. https://frappe.io/stories/DTRT%20Apparel%20Group
24. https://frappe.io/stories/Newmatik
25. https://frappe.io/stories/Al%20Kiyumi%20Electric%20And%20Trading%20Co.%20LLC
26. https://frappe.io/stories/Fashion%20Planet
27. https://frappe.io/blog/customer-success-stories/erpnext-at-zerodha
28. https://frappe.io/blog/customer-success-stories/erpnext-helps-selco-decentralize-its-operations
29. https://frappe.io/blog/customer-success-stories/transformations-are-about-value-creation
30. https://frappe.io/stories/Fixcent
31. https://frappe.io/stories/Gurukrupa%20Export%20Pvt.%20Ltd.
32. https://ankeshan.com/compare/export-tally-to-excel/
33. https://aspara.in/guides/export-data-from-tallyprime
34. https://creditouch.ai/blog/export-receivables-from-tally
35. https://fundreap.com/guides/tally-outstanding-report
36. https://help.tallysolutions.com/prepare-financial-statements/
37. https://www.caclubindia.com/forum/how-to-export-tally-data-to-excel-format--615067.asp
38. https://dawaqr.in/blog/marg-stock-export
39. https://aushadhidarpan.in/blog/marg-stock-upload
40. https://github.com/drkathirpi/mmpharmaerp
41. https://docs.frappe.io/erpnext/opening-and-closing
42. https://frappe.io/partner/implementation
43. https://docs.erpnext.com/docs/v12/user/manual/en/accounts/opening-invoice-creation-tool
44. https://mith.tech/blog/erpnext-stock-reconciliation
45. https://docs.erpnext.com/docs/v13/user/manual/en/accounts/opening-balance
46. https://docs.frappe.io/erpnext/import-advances-unallocated-payments-bank-stock-and-asset-balances
47. https://discuss.frappe.io/t/tally-migrator-simplifying-tally-to-erpnext-migrations/163267
48. https://github.com/frappe/tally_migrator
49. https://www.metageeks.tech/insights/tally-to-erpnext-migration
50. https://docs.frappe.io/erpnext/india-gst-help
51. https://www.esoftech.com/blog/erpnext-gst-compliance-in-india-setup-returns-e-invoicing-and-e-way-bills/
52. https://docs.indiacompliance.app/
53. https://docs.indiacompliance.app/docs/getting-started/introduction
54. https://docs.indiacompliance.app/docs/ewaybill-and-einvoice/generating_e_waybill
55. https://docs.frappe.io/hr/salary-component
56. https://docs.frappe.io/hr/salary-structure
57. https://mith.tech/services/erpnext-hrms
58. https://www.metageeks.tech/insights/frappe-hr-payroll-india
59. https://www.girmantech.com/services/frappe-hr-payroll
60. https://noeldcosta.com/mastering-sap-implementation-a-step-by-step-guide-for-2025/
61. https://loop-wise.com/glossary/what-is-sap-activate/
62. https://spvcllc.com/blog/sap-implementation-guide/
63. https://www.odoo.com/web/content/27370198 (Odoo partner methodology PDF)
64. https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-members/s4hana-green-field-implementation-activate-methodology-deliverables-3/ba-p/14010838
65. https://www.aft.org/ae/winter1991/collins_brown_holum
66. https://arxiv.org/pdf/2601.08035
67. https://bcltraining.com/learning-library/cognitive-apprenticeship/
68. https://www.sciencedirect.com/science/article/abs/pii/S0361476X12000677
69. https://en.wikipedia.org/wiki/Worked-example_effect
70. https://link.springer.com/article/10.1007/s11251-009-9102-0
71. https://thesuperskills.com/research/what-is-the-expertise-reversal-effect
72. https://arxiv.org/pdf/2309.13060
73. https://math.kilowatto.com/en/research/mc-05-spacing-retrieval-interleaving/
74. https://glasp.co/articles/desirable-difficulties
75. https://github.com/frappe/frappe/pull/44431
76. https://mith.tech/blog/connect-erpnext-chatgpt-claude-mcp
77. https://frappe.io/erpnext/pricing
78. https://frappe.io/cloud/new/pricing
79. https://ceylond.com/services/erpnext
80. https://walue.ai/faq
81. https://frappe.io/stories/ELAN%20e.V
82. https://cloud.frappe.io/marketplace/apps/tally_migration
