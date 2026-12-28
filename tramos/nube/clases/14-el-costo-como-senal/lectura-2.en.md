---
original: 5a7bec97c1e5
---
# What the total hides (7 min)

The total is a sum. In a sum, something that goes up and something that goes down hide each other.

## A solved case

**Fictional case.** A telescope club watches its costs with the rule from the previous reading: it alerts if a day is above the median by more than 6 credits.

| Service | Median | Today | Difference |
| --- | --- | --- | --- |
| `maquinas` (machines) | 20 | 20 | 0 |
| `modelo` (model) | 8 | 17 | **+9** |
| `almacenamiento` (storage) | 14 | 5 | −9 |
| **Total** | 42 | 42 | **0** |

1. **Looking at the total**, nothing happened. It is 42, as always.
2. **Looking by service**, `modelo` went up by 9. It alerts.
3. Why couldn't it be seen? Because that same day someone deleted old files, and `almacenamiento` went down by 9.

The two things may have nothing to do with each other. “We spent the same” doesn't mean “the same happened”.

## What it can be split by

The FinOps Foundation asks you to look at the detail, as well as the total. Providers usually give three columns that help:

- **Service:** what was used. Machines, storage, a model.
- **Region:** where in the world it is. A cost in a region nobody uses stands out, if someone looks at that column.
- **Tag** or **label:** a name set by whoever creates something, to say which work it belongs to. If nobody set it, you don't know whom to ask. That is a piece of data too.

With more detail you see **where**. But it isn't a good idea to look only at the finest detail: if something goes up by 3 credits in each of three regions, none goes past the margin, and the whole service went up by 9. You look at both levels.

## What is new has no history

There is one trap left. A cost appears in a region where there was never anything. What is it compared with, if there are no earlier rows?

There are two ways to program it:

- “I have no history, so I don't compare”. The oddest cost of all **goes by in silence**.
- “A day with no row is a day that cost **0**”. The median is 0, and any cost above 6 alerts.

The second one is the one that works. A program that skips what it doesn't know doesn't fail or give an error. It just stays quiet, and nobody finds out.

## One to complete

**Fictional case.** At a luthiers' workshop, where guitars are made, everything runs in the region `sur` (south). Today you see this:

| Service and region | Median | Today |
| --- | --- | --- |
| `maquinas / sur` | 30 | 29 |
| `maquinas / oeste` (west) | no rows until yesterday | 8 |
| `correo / sur` (email) | 12 | 5 |

Complete on your sheet, with the same margin of 6:

- The total goes from… to…, so the alert by total…
- The service `maquinas` goes from… to…, so the alert by service…
- In `maquinas / oeste` the median is…, because…

To compare: from 42 to 42, and it doesn't alert. From 30 to 37, which is 7 more, and it alerts, but it doesn't say where. It is 0, because a day with no row cost 0: it alerts and shows the place.

> **Sources:** looking by service, by account and by tag as well as at the total, adapted from “Definition” in [Anomaly Management](https://www.finops.org/framework/capabilities/anomaly-management/), by the FinOps Foundation, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: summary and our own examples. The club and the workshop are invented.
