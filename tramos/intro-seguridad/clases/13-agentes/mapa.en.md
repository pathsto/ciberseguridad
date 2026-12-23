---
original: 5226b022dd4e
---
**Help allowed:** None. Use the La Hornalla diagram (class 10), the tables on this page and the first reading.

# Where outside text gets in

## La Hornalla's assistant (30 min)

**Fictional case: La Hornalla.** The takeaway added an agent to its ordering app. It is called Assistant and it is a new piece, P4. Every night, after closing, the manager gives it the same task:

> Put together the summary of the day for me: how many orders there were, which products went out, which order notes keep coming up and what the new reviews say. Mark the missing products as sold out on the menu. Let me know when the summary is ready.

The A codes belong to this class:

| Code | Record |
|---|---|
| A1 | The order has a new field, “order notes”. The customer writes whatever they like there, up to 200 characters. It travels in F1 and is saved with the order in F6. |
| A2 | P4 and its model run on the takeaway's server. They send nothing to another company in order to work. |
| A3 | The reviews are on another company's site. Anyone can write one. |
| A4 | The cook ticks the missing products on the tablet. It is a fixed list of checkboxes: no text can be typed. It is saved in D4 Missing products. |
| A5 | The summary is saved in D5 Summaries. The manager reads it in administration (P3). |

And these are P4's flows, by the tools it has connected:

| Flow | From → to | Data | Tool |
|---|---|---|---|
| F19 | D1 Orders → P4 | Full orders of the day: number, products, amount, name, phone number, address, payment result, order notes | H1 Read orders |
| F20 | E6 Review site → P4 | Text of the reviews | H2 Read reviews |
| F21 | D4 Missing products → P4 | Ticked products | H3 Read missing products |
| F22 | P4 → D5 Summaries | The summary | H4 Save summary |
| F23 | P4 → D2 Menu | Any change: names, descriptions, prices, sold out | H5 Change the menu |
| F24 | P4 → E7 Any cell phone | A message from the takeaway's account: the model chooses number and text | H6 Send message |
| F25 | P4 → E8 Any site | The address the model wants to open | H7 Open page |
| F26 | E8 → P4 | The content of that page | H7 Open page |

How the ticks reach D4 and how P3 reads the summary have no code here: A4 and A5 are enough.

From the earlier flows you will need four: F1 (customer → order taking), F6 (order taking → orders), F5 (menu → order taking) and F2 (order taking → customer, which includes the menu with its prices).

**1. Predict (3 min).** Write down through how many tools outside text can reach the model. Do not erase it.

**2. Draw (12 min).** Make a small diagram by hand: P4 in the center and the pieces it communicates with. Add the route of F1 and F6 to D1, and that of F5 and F2 from D2. Label each arrow with its code.

**3. Follow the text backwards (12 min).** For each thing P4 reads, find who wrote it.

| What P4 reads | Flow | Who wrote it, and by which route it arrived | Outside text? |
|---|---|---|---|
| | | | |

**4. Close (3 min).** F19 comes from a list of the takeaway's own and does not cross the server boundary. Write in two lines whether that makes it trustworthy.

Write the table and the two lines in the result field. Only then open the reference. If you got stuck on a flow, note the doubt and go on: the reference answers it.

**To pick up later:** keep the diagram with the entries from the reference marked. It is the one the next parts use.
