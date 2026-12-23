---
original: 2770f5f96d58
---
**Help allowed:** None. Use your own model of La Hornalla, the C and N records, and the tables on this page. Before you start, open the first part of the class 10 practice (C1 to C13) and the third part of the class 12 practice (N1 to N7).

# Your model and an agent's

## Row against row (50 min)

**Fictional case: La Hornalla.** The owner shows you a threat model of her app. “An agent made it for me in a minute”, she says. “Do I use it?”

**The agent's model is fictional. We wrote it for this class, and it has two false threats placed on purpose.** You do not need to use any agent. False means that it **does not apply**: a record shows that what it names is not there. The app is the one from classes 10 to 12; the Assistant from class 13 is not part of this practice.

**1. Prepare yours (8 min).** Before reading the agent's table, choose eight rows from your class 11 list, with any you added or with a path from your class 12 tree. Note how many you expect to find on the other list too.

If you did not keep your work, use this model. The numbers are the ones from class 11:

| No. | Place | What could happen |
|---|---|---|
| 1 | E2 | Someone who is not the payment company gives notice that an order is paid |
| 3 | E4 | The manager denies a price change and nobody can show who made it |
| 4 | F2 | Someone sees the status of an order that is not theirs |
| 5 | P1 | The program stops responding and nobody can order through the page |
| 8 | P2 | Someone without permission changes the program |
| 14 | D1 | An outsider reads the order list in a copy |
| 15 | D1 | The order list is lost or cannot be read |
| 17 | F12 | Someone reads the orders' names and addresses on the courier's cell phone |

**2. Review the agent's (30 min).** Give each row a verdict: stays open, stays with a control or does not apply. Note the code that decides it and whether it was in your eight.

| Code | Place | Category | What could happen |
|---|---|---|---|
| G1 | E2 | Spoofing | A payment notice the payment company did not send gets an order prepared without being charged |
| G2 | D2 | Tampering | Someone without permission changes a price on the menu and the orders that follow are charged wrong |
| G3 | E4 | Spoofing | Someone gets the manager's password through deception and sees the day's phone numbers and addresses |
| G4 | D1 | Information disclosure | Someone opens the order list and copies the customers' card numbers |
| G5 | D1 | Tampering | Someone without permission marks as paid an order nobody paid for |
| G6 | P1 | Denial of service | On a Friday night the page does not respond and several hours of sales are lost |
| G7 | F12 | Denial of service | The message does not reach the courier and the order sits ready on the counter |
| G8 | E4 | Repudiation | The manager says she did not change a price and there is no way to know which account did it |
| G9 | F12 | Information disclosure | Someone reads the courier's messages and builds a list of the customers' phone numbers |
| G10 | D3 | Tampering | Someone without permission creates a staff account for themselves and logs in with it |
| G11 | P2 | Elevation of privilege | The program takes as a command what a customer typed in the address field |
| G12 | F2 | Information disclosure | Someone looks up the number and status of another person's order |

To check which data goes through each place, these are the usual flows:

| Flow | From → to | Data |
|---|---|---|
| F1 | E1 → P1 | Products, name, phone number, address |
| F2 | P1 → E1 | Menu with prices; payment link; order number and status |
| F3 | P1 → E2 | Order number, amount |
| F4 | E2 → P1 | Payment link; order number and payment approved or rejected |
| F5 | D2 → P1 | Products and prices |
| F6 | P1 → D1 | Order number, products, amount, name, phone number, address; payment result |
| F7 | D1 → P1 | Order number and status |
| F8 | D1 → P2 | Paid orders: order number, products, name, address |
| F9 | P2 → D1 | Order number and “ready” status |
| F10 | E3 → P2 | Username and password; number of the ready order |
| F11 | P2 → E3 | Order number and products |
| F12 | P2 → E5 | Order number, name, address |
| F13 | E4 → P3 | Username and password; changes to products and prices |
| F14 | P3 → E4 | The day's full orders |
| F15 | D1 → P3 | The day's full orders |
| F16 | P3 → D2 | Changes to products and prices |
| F17, F18 | D3 → P2, P3 | Account data to check the login |

If after one pass you have not found two, take each row, underline the data it names and look for it in the flow or the record for that place. If you marked more than two, reread the three reasons that are not enough to remove a row.

**3. Look the other way round (7 min).** What is on your list that the agent does not name? For each row, decide whether you keep it and with which record.

**4. Answer the owner (5 min).** Four lines: whether you would use it on its own or to compare, what you would remove, what you would add and how you checked it.

Write the verdicts, the two false ones with their record and the answer in the result field. Only then open the reference.

**To pick up later:** keep your joined list: yours, plus what stayed from the agent's. In the next part you will look for its controls.
