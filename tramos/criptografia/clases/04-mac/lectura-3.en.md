---
original: d077dddcff44
---
# Authentic doesn’t mean new

To compare with your table: with a single key, all three can, the bakehouse included, because it needs the key to verify. With one key per shop, the port and the bakehouse can; downtown can’t, because it doesn’t have the port’s key.

## An exact copy passes

It’s 9:00 and a notice arrives from the port: four trays of figaza. The MAC passes and they’re baked. At 9:01 the same bytes arrive with the same MAC. They pass again. And they’ll pass tomorrow, and for as long as the key doesn’t change.

You don’t need to have the key, or to mean any harm, for that. It could be someone who copied the notice and sends it again, which is called a **replay**. It could also be the shop’s program: it got no response and, just in case, it retried.

It isn’t a failure of the MAC. It answered what it knows how to answer. The question “have I already done this?” has to be answered by the bakehouse, and for that the notice has to carry something that tells it apart.

## Two pieces of data inside

```json
{"sucursal":"puerto","numero":101,"hora":1796893200,"pan":"figaza","bandejas":4}
```

- **The number** (`numero`) identifies the notice. The bakehouse writes down the ones it accepted. If one that’s written down arrives, it doesn’t bake again.
- **The time** (`hora`) says when it was sent. It’s a count of seconds since 1 January 1970, widely used between programs because it’s easy to subtract. The bakehouse compares it with its own clock and rejects whatever is further away than a margin, for example five minutes.

Both go **inside what the MAC covers**. If the number travelled next to it, whoever copied the notice would give it another number, the MAC would still pass and the bakehouse would take it for a new one.

Are both needed? Each one covers what the other leaves open:

| | What it stops | What it lets through on its own |
| --- | --- | --- |
| Only the time | Old copies | A copy sent right away, within the margin |
| Only the number | Any copy, as long as the bakehouse remembers it | Copies of notices whose number was deleted or lost |

OWASP’s guide recommends keeping the numbers for at least twice the margin: ten minutes, if the margin is five. The reason is the clock. A notice whose time is five minutes ahead is accepted now, and it stays within the margin for ten more.

## The details that make a receiver fail

- **The margin goes both ways.** A time that’s too far ahead is rejected too. Otherwise, a sender that by mistake sends a notice with tomorrow’s date leaves behind a copy that will work all day.
- **A retry carries the same number and a new time**, so it also has a different MAC. That’s why you compare the number and not the MAC. Since retries can go on for hours, to recognize them you have to remember the numbers for more than ten minutes. The bakehouse keeps them all day. The guide keeps two records: a short one against copies and a long one against retries. Here a single list does both jobs, because a day is enough for the copies and for these shops’ retries, which last hours.
- **Notices can arrive out of order.** Number 103 arriving after 104 doesn’t make it a repeat.
- **Only write down what you accept.** If someone sends a fake notice that says “102” and the bakehouse writes it down, it will then reject the real 102.
- **The answer to a repeat is “I already have it”**, not “error”. Otherwise the shop keeps retrying.

And if the list of numbers is only in the program’s memory, it’s lost when the program restarts.

> **Source:** adapted from “Replay Attack Protection” and “Idempotency and Duplicate Events”, in [Webhook Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Webhook_Security_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary, and our own table and case.

## To take away

- A MAC that passes says: someone with the key calculated this code for these bytes. Nothing about which of them, when, or whether it’s true.
- Verify what arrived, exactly as it arrived, before reading it. Compare with `compare_digest`.
- One key for each pair shortens the list of who it could have been. If it was copied, stop accepting it now.
- To reject a repeat you need a number and a time inside what’s authenticated, and a receiver that remembers.
