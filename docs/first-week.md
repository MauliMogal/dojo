# First week

Big ERP projects have a dress rehearsal before go-live. Small companies rarely get one. They get a training call, a login, and then Monday.

First week is that rehearsal. You put one page on a practice copy of the customer's site. People write to the champion, as they will next week: a supplier with a delivery, a customer on WhatsApp, the owner with a question. The champion does the work in the real ERPNext. The page looks at what they save and says in plain words what is not right yet.

So before go-live you know two things: what this person can do alone, and what the setup still makes hard.

![The page on a practice site. Left: a customer writes on WhatsApp, and the steps tick themselves. Right: ERPNext, with a blue frame around the next field](img/week.webp)

## See it in two minutes

Open Dojo, press **First week**, then **Try it**. It is the same page with a made-up shop. You need no site for it. Press "Make a mistake" once.

## Use it with a customer

**1. Add a customer in Dojo.** Paste your kickoff notes, without names. Claude picks the jobs and writes the messages so that they sound like this business. You can also choose everything by hand: goods or services, with or without delivery notes, which jobs never happen there, and the language.

**2. Make a practice copy of their site.** On Frappe Cloud: a new empty site. Then, on their site, take a backup and use **Restore Backup on another Site**. Do it after their items, customers and prices are in. Never use the live site: practice bills would be in their books.

**3. Cut the copy off.** A copy still has the settings of the real site. A practice bill could go to a real customer by email, or become a real e-invoice. On the copy, untick:

- **Enable Outgoing** on each Email Account
- **Enable API Features** in GST Settings
- **Enabled** on each Webhook

The page looks at these three when you open it with a System Manager login, and says what is still on. A login from accounts gets a warning if real e-invoices are still possible.

**4. Paste the page.** Dojo copies it for you. On the copy, make a new **Web Page**: title First week, route `first-week`, content type HTML. Paste, save. You need the role Website Manager.

**5. Look at it yourself.** Open `/first-week` with your own login. Under **Jobs** you see which items and customers the page has picked, and what it left out.

**6. Invite the champion.** Each person uses the login of their real job. It takes about two hours, in small steps, and it can stop at any point.

**7. Read the result.** The champion presses **Copy the result** and sends it to you. Paste it in Dojo. You get what they can do alone, what to change in the setup, and where they got stuck. Sensei can plan the last call from it.

**8. Drop the copy on go-live day.** Otherwise somebody types a real bill into it by mistake. On Frappe Cloud: the copy, **Actions**, **Drop site**.

## What happens in the week

| Day | Jobs |
|---|---|
| Monday | Goods come in from a supplier. Two sales, one of them paid in cash. The owner asks: how much did we bill today? |
| Tuesday | A new customer and the first order. A wrong bill to correct. A customer in another state. A payment by UPI |
| Wednesday | A quotation, the order from it, the bill from that. How many are left? |
| Thursday | Something comes back broken. An order to a supplier, and only a part of it arrives. Stock moves to the other counter. One piece is missing |
| Friday | Pay a supplier. Book the electricity bill. Who owes us the most? What did we bill this week? |

The items, customers, suppliers, prices and warehouses are the site's own. Jobs that a login may not do are left out by themselves. A billing clerk gets a short week, a storekeeper another one. So the week also tests the roles.

**While they work**

- A draft with a mistake gets a word before it is submitted: "The message says 48. You have 49."
- **Show me how** gives the steps. They tick themselves, and the next field gets a blue frame in ERPNext.
- When ERPNext shows an error, the page says what it means in everyday words.
- **I am stuck** opens a WhatsApp message to you, or keeps the question for the result.
- At the end, **Practise them now** repeats only the jobs that needed help, with other goods.

## What it does not do

- **It never changes anything.** Every request only reads. The build fails if the page contains a call that could write.
- **It sends nothing out by itself.** The champion decides to copy the result. The code in it holds numbers and the questions they typed, no names of customers, items or people.
- **No AI runs on the customer's site.** The checks are plain rules. So it answers at once, and it answers the same way every time.
- **It doesn't replace you.** It shows you where to spend the last training call.

## What you learn from many customers

The First week page in Dojo adds them all up: at which jobs champions need help, and what ERPNext refused. That is a list of what to fix, in the setup, in the training or in the product.

## What is tested, and what is not

- On private sites with version 16.60. The whole week was clicked through on the real screens. Then it was played again by script, through the same forms: with delivery notes and receipts, for a service business, for a trader in Dubai with ERPNext only, with a sales login and with a stock login. Plus about 25 different mistakes, a reload in the middle, a second computer and no internet.
- In Dojo: `python3 tests/test_week.py`.
- **Not yet:** a real champion, and a site on Frappe Cloud itself. The first person who uses it with a customer should write down what surprised them.
- It checks GST: that there is tax, about how much, and CGST with SGST or IGST. Outside India it doesn't check the tax.
- It needs a computer. On a phone the messages work, and ERPNext opens in a second tab.

## For developers

The page is one HTML file, `dist/first-week.html`, about 95 KB. It comes from `src/week/`:

| File | What is in it |
|---|---|
| `1-words.js` | Every text the champion reads |
| `2-site.js` | Reading the site: items, customers, prices, warehouses, and what could still go out |
| `3-jobs.js` | The week: who writes what, what must be in ERPNext after it, and the steps |
| `4-judge.js` | Is the document right? One function for each kind of document |
| `5-desk.js` | ERPNext in the frame: open a form, see what is on it, put a frame around a field |
| `6-state.js` | Where the person is. ERPNext holds the documents, the browser holds the rest |
| `7-ui.js`, `week.css` | The screen |
| `demo.js` | The made-up shop for "Try it". A customer's page never has it |

You can use the page without Dojo. Open the file and fill in the line that starts with `const PLAN=`:

```js
const PLAN={"start":"2027-01-04T04:00:00Z","kind":"goods","goodsOut":"bill","goodsIn":"bill","off":["igst"],"lang":"en","coach":{"name":"Asha","wa":""},"words":{}};
```

- `start`: documents made before this moment don't count.
- `kind`: `goods` or `service`. `goodsOut`: `bill` or `note`. `goodsIn`: `bill` or `receipt`.
- `off`: jobs to leave out: `cust fix igst quote order deliver ret buy po part move count paysup exp ask`.
- `coach.wa`: a WhatsApp number with the country code, or empty. Everyone who opens the page can see it.
- `words`: your own text for any key in `1-words.js`. Keep the parts in curly brackets.

Two rules when you change it. Never write two curly brackets in a row: Frappe would read the page as a template. And never add a call that writes.

This is not an official Frappe product.
