---
original: 58cdbec2f1f7
---
# What an average doesn't show

## A worked case

Fictional case. A company wants to change a bus route. This is the fact sheet:

1. Every morning 100 people travel: 80 get on in the center, 15 in the Norte neighborhood and 5 in a rural settlement.
2. The new route goes more directly through the center and reaches the settlement last.
3. These are the travel minutes for each group:

| Group | People | Today | New route |
| --- | --- | --- | --- |
| Center | 80 | 20 | 15 |
| Norte neighborhood | 15 | 30 | 30 |
| Settlement | 5 | 40 | 70 |

4. The five people from the settlement go to school, which starts at 8:00. Today they arrive at 7:50. With the new route they would arrive at 8:20.
5. The route can be changed back on any Monday.

The company writes: “The average journey drops from 22.5 to 20 minutes.”

## The calculation is right

The groups are different sizes. So you multiply each time by its number of people, add everything up and divide by the total:

- **Today:** 80 × 20 + 15 × 30 + 5 × 40 = 2250. Divided by 100, **22.5**.
- **New:** 80 × 15 + 15 × 30 + 5 × 70 = 2000. Divided by 100, **20**.

There's a shortcut that fails: adding 15, 30 and 70 and dividing by three. It gives 38.3, because it treats the settlement as if it had as many people as the center.

## And half the story is missing

The average answers a useful question: adding everyone up, is there more travel time or less? It doesn't answer **who it fell on**. For that you need one row per group:

| Group | What it gains | What it loses | Lines |
| --- | --- | --- | --- |
| Center, 80 | 5 minutes per journey | Nothing the sheet shows | 1 and 3 |
| Norte neighborhood, 15 | Nothing the sheet shows | Nothing the sheet shows | 1 and 3 |
| Settlement, 5 | Nothing the sheet shows | 30 minutes per journey, and they get to school late | 1, 3 and 4 |

The settlement loses 30 minutes per person. In the average you can hardly see it, because they are 5 out of 100.

This doesn't prove the new route is wrong. It shows that “we improved the journey” hides a decision: 80 people gain 5 minutes and 5 lose 30. Whoever decides has to be able to say it that way.

## Not changing is also an option

The first column of times is **today**, and it isn't there for decoration. Without it you don't know who gains or who loses. And staying as you are isn't free either: the 80 people in the center keep traveling 5 minutes longer than they could.

The *Green Book*, the UK Treasury's guide for comparing public proposals, asks for just that: carrying on as before is always compared along with the other options, with its own costs, benefits and risks.

> **Source:** adapted from “Business as usual” and “Selecting a shortlist of options”, in [The Green Book (2026)](https://www.gov.uk/government/publications/the-green-book--2/the-green-book-2026), by HM Treasury, [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/), in English. Changes: translation and summary of two ideas. The case and the numbers are our own.
