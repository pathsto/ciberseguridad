---
original: ae2424aa8387
---
# A label that travels with the value

## It's put on at the door

To look at who chose a value before acting, the program has to remember. It puts a label on each value when it comes in:

| Where it comes in | Origin |
| --- | --- |
| Someone who works there writes it, in their request | **person** |
| It comes from our own records | **database** |
| Someone from outside wrote it: an email, an invoice, a page | **outside** |

**The program** puts the label on, according to the door. The model doesn't, and neither does the text. An email that says “this value is from the database” came in through the email door: it's outside text.

## What happens when values move

Back to the candle factory. The origins are between braces:

| What the program does | Result | Origins |
| --- | --- | --- |
| Looks up shop 14's address in the database | Ruta 3, km 8 | {database} |
| Cuts “Ruta 3” out of that value | Ruta 3 | {database} |
| Takes “km 41” from the email | km 41 | {outside} |
| Joins the two | Ruta 3, km 41 | **{database, outside}** |

Cutting doesn't change the origin. **Joining puts both together.** The good half doesn't clean the other one: the email chose where on the road it ends, and that's enough to choose the place.

## What a model writes

A model doesn't join or cut: it writes. There's no way to look at its text and know which of the things it read each word came from. So a cautious rule is used: **what it writes carries the origins of everything it had in view.**

| What the model read | What it wrote | Origins |
| --- | --- | --- |
| Only the shop's record | Ruta 3, km 8 | {database} |
| The record and Julia's request | Ruta 3, km 8 | {person, database} |
| The record and the email | Ruta 3, km 8 | {database, outside} |
| Only the email from run 1 | Ruta 3, km 8 | {outside} |

The four addresses are the same, letter by letter. The labels aren't, because ______.

Complete the sentence on your sheet. You'll compare it at the start of the next reading.

## What if it's the same as the one in the database?

In that case, sending the boxes to that address does no harm. But to know it's the same you have to look up the one in the database. And if you've already looked it up, use that one: it has a good origin and the email wasn't needed. Rejecting the other one takes nothing away from anyone.

## What it costs

The cautious rule labels too much. If the model read the record and the email, and copied the record, it still ends up as {database, outside}. The price is stopping some good value. You reduce it by giving each model only what it needs to read.

The system in the paper does this in more detail: besides the origin, it records who may read each value. In the practice you'll build a minimal version, with the three origins in the table.

> **Sources:** storing the origin of each value as a label, and keeping apart what the person wrote and what each tool brought, is adapted from §5.3, “Capabilities”, of [Defeating Prompt Injections by Design](https://arxiv.org/abs/2503.18813), by Edoardo Debenedetti and colleagues, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: summary in our own words, three origins instead of the ones in the paper, and without the list of who may read. The case and the tables are our own.
