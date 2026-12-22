---
original: 998539c21dc2
---
**Help allowed:** None. Use your diagram of La Hornalla (class 10) and the tables on this page.

# The day's orders

## The root and the places (25 min)

**Fictional case: La Hornalla.** The owner of the takeaway asks you for help: “I want to know how someone could steal the day's orders and what I should fix first”. You will work on the diagram, on paper. Nothing is tested on any system.

These are the flows that matter here, with the usual codes:

| Flow | From → to | Data |
|---|---|---|
| F1 | E1 Customer → P1 Order taking | Products, name, phone number, address |
| F2 | P1 → E1 | Menu, payment link, order number and status |
| F6 | P1 → D1 Orders | Full order and payment result |
| F7 | D1 → P1 | Order number and status |
| F8 | D1 → P2 Kitchen and delivery | Paid orders: number, products, name, address |
| F11 | P2 → E3 Cook | Number and products |
| F12 | P2 → E5 Courier | Number, name, address; one message for each order that is ready |
| F14 | P3 Management → E4 Manager | The day's full orders |
| F15 | D1 → P3 | The day's full orders |

Two questions that matter here are still open. **Q1:** there are copies of the order list and there is no record of where they are or who reads them. **Q4:** the customer can come back to look at the status without having an account, and there is no record of how P1 knows which order to show her.

**1. Write the root (10 min).** “Steal the day's orders” can mean several things. Note two different readings and what is lost in each. The owner clarifies: “I'm not worried about the food. I'm worried that someone will end up with the names and addresses of everyone who bought from us”. Write the root in one sentence, so that it says which data, from how many orders and under what condition.

**2. Look for the places (15 min).** Before going flow by flow, note in how many places you expect to find the whole list. Then fill in the table. Include people and what is not on record.

| Place | Flow | Does it have name and address? | From how many orders? |
|---|---|---|---|
| | | | |

Write your root and your table in the result field. Only then open the reference.

**To pick up later:** copy the reference root onto a sheet in landscape, at the top and in the center. The next parts use it.
