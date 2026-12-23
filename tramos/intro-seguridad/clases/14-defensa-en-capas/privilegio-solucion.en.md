---
original: 6d4d36191b8f
---
# Reference: just the right permission

**Fictional case: La Hornalla.** The row where nothing is too much is the manager's.

| Who | What is too much | Change | Has to fail | Has to keep working |
|---|---|---|---|---|
| Technician | Everything | Make that password useless to them: change it | Logging in with the old password | The programmer logging in and the programs starting |
| Programmer | Sharing the account, and using it for everything | An account of their own. The permission to change programs, only when there is a fix | Deleting a copy with the everyday account | Publishing a fix, with that day's permission |
| P1 | Reading accounts, changing the menu, touching copies and programs | An account of its own for P1 with its four permissions | P1's account reading the account list or changing a price | Taking a test order and noting its payment |
| Copies | Changing or deleting orders and old copies | An account of its own that reads the list and only adds | Deleting yesterday's copy | Tonight's copy appearing |
| Courier | The time: messages for orders already delivered | Delete on delivery, and look at closing time | Finding at closing time a message for a delivered order | Delivering an order with what the message says |
| Manager | Nothing on record: she uses the phone number to call, the address to confirm it and the rest to check the sales | Leave it | — | Calling a customer and changing a price |

In the courier's row “the attempt” is looking: if an old message turns up, the change is not in place.

## Which one first

There are two good answers:

- **The technician.** They have no task, so there is nothing to negotiate. A password known by someone who no longer works there stops being any use. Since the programs use the same account (K11), you have to check that they start after the change.
- **P1.** It is the program anyone writes to, without an account. If it fails, today it can reach the accounts, the copies and the programs. With its own account it can still do harm within its own part, such as adding orders or marking a payment, but it does not reach the rest.

Your choice is valid if it says what no longer falls. The technician still having the password does not mean they used it.

## The two cuts too many

- **“She shouldn't see the phone numbers.”** Calling the customer is part of her task. If you take that away, she will ask for the number some other way, and nobody controls that route. It stays. If you wanted to narrow it, one option is to show the phone number only when an order is opened.
- **“P1 should only add.”** P1 also notes whether the payment was approved (C3). Without that permission the order does not appear as paid and does not reach the kitchen, which reads only the paid ones (C5). What can be done: let it change the payment result and not the address or the products.

## Other answers

- **Giving the programmer two accounts**, one for every day and another for fixes. It is equivalent.
- **Changing the “hornalla” password and nothing else.** It takes the technician out. The programs can still do everything: it is a start.
- **Taking the address away from the courier.** They cannot deliver.
- **Marking something as too much for the manager**, such as seeing all the orders together. It is valid if you explain how she would do each part of her task without that.

> **Source:** testing that the planned permissions are enforced and reviewing that they do not become too much over time is adapted from [Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html), section “Enforce Least Privileges”, by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary. The table and the case are our own.
