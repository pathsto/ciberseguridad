---
original: 6ae02efc82dc
---
**Help allowed:** None. Work by hand, in pencil, and only with these records.

# La Hornalla's ordering app

## The pieces (36 min)

**Fictional case.** La Hornalla is a neighborhood takeaway that takes orders through a web page. You are asked for a data flow diagram of the app so that it can be reviewed. These are the records. Each has a code so you can cite it.

| Code | Record |
|---|---|
| C1 | The customer opens the page on her cell phone and sees the menu with prices. She sends the products she chose, her name, her phone number and her address. She does not need an account. |
| C2 | The order-taking program receives that submission. It reads products and prices from the menu, works out the amount, gives the order a number and saves it in the order list. |
| C3 | That program sends the payment company the order number and the amount. The company returns a payment link and the program passes it on to the customer. She enters her card on the company's page. Afterwards, the company tells the program the order number and whether the payment was approved or rejected. The program records that result in the order list. |
| C4 | The customer can go back to the page to see her order's number and status. The program looks them up in the order list. |
| C5 | The cook logs in to the kitchen and delivery program from a tablet, with a username and password. The program reads from the list the number, products, name and address of the paid orders. On the tablet it shows only the number and the products. |
| C6 | When the cook marks a number as ready, the kitchen and delivery program records that status in the order list. It also sends the courier a text message with the number, name and address. The courier is self-employed and uses their own cell phone. |
| C7 | The manager logs in to the management program from a computer, with a username and password. The program reads the day's full orders and shows them to her, with phone number and address. The manager also sends changes to products and prices, and the program writes them to the menu. To see how it turned out, she opens the page like any customer. |
| C8 | The kitchen and management programs read the account list to check the username and password. The cook's account does not open management. |
| C9 | The three programs and the three lists (orders, menu and accounts) are on a server rented in another city. The shop manages it. |
| C10 | The customer's cell phone, the tablet, the computer and the payment company communicate with the server over the internet, with TLS. |
| C11 | Orders that arrive by phone are written in a notebook. They are not entered in the app. |
| C12 | The programmer said: “There are copies of the order list”. There is no record of where they are, which program makes them or who can read them. |
| C13 | There is no record of who creates or changes the staff accounts, or with which program. |

**First, your prediction (6 of the 36 minutes).** Read the records once and cover them. Write down how many pieces of each type (E, P and D) you expect to draw and which places you think the customer's address reaches. Do not erase that sheet.

**Then, the list of pieces (the remaining 30 minutes).** Uncover the records and fill in one row per piece. Do not draw arrows yet.

| Code | Name | Type | Record | Why it is that type |
|---|---|---|---|---|
| | | | | |

Add two short lists:

- **Outside the diagram:** what appears in the records and is not part of the app, with the reason.
- **Open questions:** what you would need to know and is not on record.

**To pick up later:** keep the prediction, the table and the two lists. Have records C1 to C13 at hand: you will use them in the next two stages.
