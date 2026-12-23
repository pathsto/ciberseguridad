---
original: 4047f8db71f1
---
# What a colour hides

## Two yellows (8 min)

A **risk matrix** crosses how many times something happens with how much it costs each time, and gives a colour. This is the one used in the class:

| Hours each time ↓ · Times a year → | Low: fewer than 1 | Medium: from 1 to 10 | High: more than 10 |
|---|---|---|---|
| **High:** more than 100 | Yellow | Red | Red |
| **Medium:** from 10 to 100 | Green | Yellow | Red |
| **Low:** fewer than 10 | Green | Green | Yellow |

The cut-off points are a decision, not a law. NIST also proposes a scale that ties each word to a number: in its table G-3, “moderate” is between 1 and 10 times a year. That table is for errors, accidents and acts of nature. G-2, the one for deliberate attacks, does not say how many times a year.

**Fictional case.** A watch repair shop has three measured problems and can withstand up to **400 hours** lost to a single event:

| Problem | Times a year | Hours each time | Colour | Hours a year |
|---|---|---|---|---|
| Swapped labels | 3 | 11 | Yellow | 33 |
| Lost appointments | 8 | 95 | Yellow | 760 |
| Flooded storeroom | 0.2 | 1000 | Yellow | 200 |

All three are yellow. The first two are in the same cell, and one costs 23 times as much as the other. The colour is useful for showing the overall picture. **To put them in order, go back to the numbers.**

## Two orders that do not match

- **By hours a year:** appointments (760), flood (200), labels (33).
- **By worst case**, what a single occurrence costs: flood (1000), appointments (95), labels (11).

Both are done correctly: they answer different questions. The first says where most work goes in the long run. The second, which blow is the biggest.

Be careful with the flood’s 200. It is an average: no year costs 200 hours. Most cost 0 and the odd one costs 1000, which is more than the shop can withstand. So before putting things in order, compare each worst case with the limit. If it goes over, looking at the average is not enough.

## When two ranges overlap

With ranges, the comparison has a rule. **A goes before B only if A’s minimum is greater than B’s maximum.**

- A: from 90 to 200. B: from 20 to 60. They do not overlap: A goes first.
- A: from 30 to 90. B: from 60 to 150. **They overlap** between 60 and 90. The right answer is: “with this data we cannot tell which goes first”.

Comparing the maximums or the midpoints to get out of it does not count. Saying **which piece of data would decide it** does: one that narrows a range until they no longer overlap. If you have to act today, choose by another criterion, such as the worst case, and write down which one you used.

## What hours do not count

Hours measure the organization’s work. They do not measure the harm to other people: having their address known, being given dangerous information. Write it down separately, next to the number. A scenario that is cheap in hours can go first because of it.

## Takeaways

- A scenario has a cause, an event and a consequence, and at the end of the year you can say whether it happened.
- Each number has a minimum, a maximum and its source. If there is no data, you say which piece is missing.
- The same colour can hide 33 and 760 hours a year.
- If two ranges overlap, you cannot tell which goes first. Say which piece of data would decide it.

> **Sources:** matrix adapted from table 5 of [A basic risk assessment and management method](https://www.ncsc.gov.uk/collection/risk-management/a-basic-risk-assessment-and-management-method), by the UK NCSC. Contains public sector information licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Changes: colours and numeric cut-off points. NIST, [SP 800-30 Rev. 1](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-30r1.pdf) (2012), tables G-2 and G-3 in appendix G, public domain in the U.S. The case, the two orders and the rule for ranges are our own.
