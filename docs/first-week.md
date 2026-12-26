# First week

Big ERP projects have a dress rehearsal before go-live. Small companies rarely get one. They get a training call, a login, and then Monday.

First week is that rehearsal. You put one page on a practice copy of the customer's site. People write to the champion, as they will next week: a supplier with a delivery, a colleague who needs leave, somebody who asks for a price, a customer whose machine stands still. The champion does the work in the real app. The page looks at what they save and says in plain words what is not right yet.

So before go-live you know two things: what this person can do alone, and what the setup still makes hard.

There is one page for each app:

| App | Address on the copy | Jobs | Time | Who writes to the champion |
|---|---|---|---|---|
| ERPNext | `/first-week` | 23 | 2 hours | Customers, suppliers, the owner, helpers |
| Frappe HR | `/first-week-hr` | 17 | 1.5 hours | Colleagues, the owner |
| Frappe CRM | `/first-week-crm` | 19 | 1.5 hours | People who ask for a price, old customers, the owner |
| Helpdesk | `/first-week-helpdesk` | 18 | 1.5 hours | Customers with a problem, the owner |

![The page on a practice site. Left: a customer writes on WhatsApp, and the steps tick themselves. Right: ERPNext, with a blue frame around the next field](img/week.webp)

![The same page beside Frappe CRM. Somebody wants to be called again, and the steps for the reminder tick themselves](img/week-crm.webp)

![Helpdesk: the owner tells something that the customer must not read. The page checks that it became a comment, not a reply](img/week-helpdesk.webp)

## See it in two minutes

Open Dojo, press **First week**, then **Try it**, and choose an app. It is the same page with a made-up company. You need no site for it. Press "Make a mistake" once.

## Use it with a customer

**1. Add a customer in Dojo.** Choose the app. Paste your kickoff notes, without names. Claude picks the jobs and writes the messages so that they sound like this business. You can also choose everything by hand: which jobs never happen there, and the language. A customer with two apps gets two weeks: in the menu of the customer, press **Same customer, another app**. The notes come along.

**2. Make a practice copy of their site.** On Frappe Cloud: a new empty site. Then, on their site, take a backup and use **Restore Backup on another Site**. On the new Frappe Cloud, where the customer has a server of their own: make the new site on the same server, open the backup's menu on their site, press **Restore…** and choose the new site under **Restore into**. Do it after their own data is in. Never use the live site: practice bills would be in their books.

**3. Cut the copy off.** A copy still has the settings of the real site. A practice bill could go to a real customer by email. A real lead or a real mail could land in the copy, where nobody sees it. On the copy, untick:

| Where | What | For |
|---|---|---|
| Each Email Account | **Enable Outgoing** and **Enable Incoming** | Every app |
| Each Webhook | **Enabled** | Every app |
| GST Settings | **Enable API Features** | ERPNext |
| Each Lead Sync Source | **Enabled** | Frappe CRM |
| The settings of Twilio or Exotel | **Enabled** | Frappe CRM, if they call from it |

For Helpdesk, also **tick** "Skip e-mail workflow" in HD Settings. Then a reply on a ticket is saved, and no mail goes out. Without it, a copy that can't send mail refuses every reply.

The page looks at these when you open it with a System Manager login, and says what is still on.

**4. Paste the page.** Dojo copies it for you. On the copy, make a new **Web Page**. Dojo tells you the title and fills in the address. Paste, save. You need the role Website Manager.

**5. Look at it yourself.** Open it with your own login. Under **Jobs** you see what the page has picked from the site, and what it left out.

**6. Invite the champion.** Each person uses the login of their real job. It goes in small steps, and it can stop at any point. On another computer, or in another browser, the page finds its place again from what is on the site.

**7. Read the result.** The champion presses **Copy the result** and sends it to you. Paste it in Dojo. You get what they can do alone, what to change in the setup, and where they got stuck. Sensei can plan the last call from it.

**8. Drop the copy on go-live day.** Otherwise somebody types a real bill into it by mistake. On Frappe Cloud: the copy, **Actions**, **Drop site**. On the new one: **Settings**, **Danger**, **Drop**.

## What happens in the week

**ERPNext**

| Day | Jobs |
|---|---|
| Monday | Goods come in from a supplier. Two sales, one of them paid in cash. The owner asks: how much did we bill today? |
| Tuesday | A new customer and the first order. A wrong bill to correct. A customer in another state. A payment by UPI |
| Wednesday | A quotation, the order from it, the bill from that. How many are left? |
| Thursday | Something comes back broken. An order to a supplier, and only a part of it arrives. Stock moves to the other counter. One piece is missing |
| Friday | Pay a supplier. Book the electricity bill. Who owes us the most? What did we bill this week? |

**Frappe HR**

| Day | Jobs |
|---|---|
| Monday | Two days of leave. A day at a customer without a punch. How many days do I have left? Who is away on Monday? |
| Tuesday | A new colleague, and leave days for them. A leave to correct. Another shift for a week |
| Wednesday | An expense claim with two bills. Something extra on the salary. How many people work for us? |
| Thursday | Half a day of leave. A new mobile number. A leave that gets a no. Somebody gives notice |
| Friday | A salary slip, only as a draft. What does this person get on the bank account? |

**Frappe CRM**

| Day | Jobs |
|---|---|
| Monday | Two new leads. "Call me again on Monday at 11." Something important to write down. How many leads did we get today? |
| Tuesday | A new phone number. A private person. A lead for a colleague. A lead becomes a deal |
| Wednesday | The amount, the offer, a deal with an old customer, and when to ask them again |
| Thursday | A yes. A no, with the reason. A lead that was never one. The reminder is done |
| Friday | How many deals are open? Which one is the biggest? How many did we win? |

**Helpdesk**

| Day | Jobs |
|---|---|
| Monday | A machine stands still: the ticket, urgent, with your name on it, and a first answer. How many tickets are open? |
| Tuesday | A question, with the right type. Something that only colleagues may read. A ticket for another team |
| Wednesday | A second ticket for the same case, and the two become one. A ticket that waits for the customer |
| Thursday | Solved. Not solved after all. What helps, written down for everybody, and sent to the customer |
| Friday | How many tickets came in today? Which customer has the most? |

The items, people, customers, prices, teams and statuses are the site's own. The people who call in the CRM are made up. Jobs that a login may not do are left out by themselves. A billing clerk gets a short week, a storekeeper another one. So the week also tests the roles.

**While they work**

- A mistake gets a word right away: "The message says 48. You have 49." In ERPNext and Frappe HR that comes before the document is submitted.
- **Show me how** gives the steps. They tick themselves, and the next field or button gets a blue frame in the app.
- When the app shows an error, the page says what it means in everyday words.
- **I am stuck** opens a WhatsApp message to you, or keeps the question for the result.
- At the end, **Practise them now** repeats only the jobs that needed help, with other goods or people.

## What it does not do

- **It never changes anything.** Every request only reads. The build fails if a page contains a call that could write.
- **It sends nothing out by itself.** The champion decides to copy the result. The code in it holds numbers and the questions they typed, no names of customers, items or people.
- **No AI runs on the customer's site.** The checks are plain rules. So it answers at once, and it answers the same way every time.
- **It doesn't replace you.** It shows you where to spend the last training call.

## What you learn from many customers

The First week page in Dojo adds them all up: at which jobs champions need help, and what the site refused. That is a list of what to fix, in the setup, in the training or in the product.

## What is tested, and what is not

Everything ran on private sites, never on a customer's.

| App | Version | How |
|---|---|---|
| ERPNext | 16.60 | Clicked through on the real screens. Then by script through the same forms: with delivery notes and receipts, for services, for a trader in Dubai, with a sales login and with a stock login. About 25 different mistakes |
| Frappe HR | 16.60 | The whole week by script through the real forms. Five jobs with mistakes by clicking |
| Frappe CRM | 16.1 and 16.10 | Clicked through on the real screens of both versions, with forecasting on and off. Once more with mistakes |
| Helpdesk | 16.2 and 16.4 | Clicked through on the real screens of both versions. Once more with mistakes |

- For all four: a reload in the middle, and a second computer. For ERPNext also no internet.
- In Dojo: `python3 tests/test_week.py`. It plays every app's try-out to the end.
- **Not yet:** a real champion, and a site on Frappe Cloud itself. The first person who uses it with a customer should write down what surprised them.
- ERPNext: it checks that there is GST, about how much, and CGST with SGST or IGST. Outside India it doesn't check the tax.
- Frappe HR: it doesn't check the salary itself, only that the slip is for the right person and month.
- Frappe CRM: a new site shows no amount on a deal until forecasting is on. Then two jobs are left out, and Dojo tells you.
- It needs a computer. On a phone the messages work, and the app opens in a second tab.

## For developers

Each page is one HTML file, 85 to 105 KB: `dist/first-week.html`, `dist/first-week-hr.html`, `dist/first-week-crm.html` and `dist/first-week-helpdesk.html`. They come from `src/week/`. Most of it is shared:

| File | What is in it |
|---|---|
| `words.js` | The texts that every app needs. `desk-words.js` and `spa-words.js`: the steps for one kind of screen |
| `site.js` | Reading a site: who is logged in, one list, one document, and what could still go out |
| `frame.js` | The blue frame |
| `desk.js` | The app in the frame, for ERPNext and Frappe HR: open a form, see what is on it |
| `spa.js` | The same for Frappe CRM and Helpdesk, which look different |
| `state.js` | Where the person is. The site holds the records, the browser holds the rest |
| `ui.js`, `start.js`, `week.css` | The screen |
| `demo.js` | The pretend app for "Try it". A customer's page never has it |

And each app has a folder, `erp/`, `hr/`, `crm/` and `hd/`:

| File | What is in it |
|---|---|
| `1-words.js` | The messages, the names of the jobs, the hints |
| `2-site.js` | What the page picks from the site: items, people, statuses, teams |
| `3-jobs.js` | The week: who writes what, what must be there after it, and the steps |
| `4-judge.js` | Is it right? And what the app's own errors mean |
| `demo.js` | The made-up company for "Try it" |

What Dojo says about each app (the jobs in groups, the advice, the setup steps) is in `src/js/7c-apps.js`. The build brings the names of the jobs and the messages from the folders above.

You can use a page without Dojo. Open the file and fill in the line that starts with `const PLAN=`:

```js
const PLAN={"start":"2027-01-04T04:00:00Z","kind":"goods","goodsOut":"bill","goodsIn":"bill","off":["igst"],"lang":"en","coach":{"name":"Asha","wa":""},"words":{}};
```

- `start`: records made before this moment don't count.
- `off`: jobs to leave out. Their short names are the ones that start with `j_` in `1-words.js`.
- `coach.wa`: a WhatsApp number with the country code, or empty. Everyone who opens the page can see it.
- `words`: your own text for any key in `1-words.js`. Keep the parts in curly brackets.
- Only for ERPNext: `kind` is `goods` or `service`, `goodsOut` is `bill` or `note`, `goodsIn` is `bill` or `receipt`.

Two rules when you change it. Never write two curly brackets in a row: Frappe would read the page as a template. And never add a call that writes.

This is not an official Frappe product.
