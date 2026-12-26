---
original: b75c71e8bd6c
---
# Could it have happened anyway? (10 min)

The previous calculation gave 8. One question is still missing: doesn’t the gap between the two pools change by 8 from one quarter to the next without anyone buying anything?

## How much it changes by itself

You look at the earlier quarters. **Fictional case**, the two pools:

| Quarter | Centro | Parque | Gap | How much it changed |
| --- | --- | --- | --- | --- |
| 1 | 29 | 28 | 1 | |
| 2 | 31 | 29 | 2 | +1 |
| 3 | 33 | 30 | 3 | +1 |
| 4 | 29 | 27 | 2 | −1 |
| 5 | 30 | 28 | 2 | 0 |
| **6, with the program** | 18 | 24 | −6 | **−8** |

Before the program, the gap had never changed by more than 1. With the program it changed by 8. That doesn’t look like what it did by itself.

The rule we’re going to use is short:

- find the **largest** change in the earlier quarters, upwards or downwards;
- if the change with the spending is larger, it can be attributed to it, with the condition from the previous reading;
- if it’s the same or smaller, the conclusion is **“with this data we can’t tell”**.

“We can’t tell” doesn’t mean “it didn’t work”. It means that a change like that also showed up without the spending.

Nor is it certain proof when it comes out well. In a simulation of two sites without any tool, with six quarters before and one after, about 7 times out of 100 the rule attributed a fall to something that didn’t exist. The program is in the practice solution.

## How many more quarters

A single quarter moves a lot. The average of several moves less. With four times as much data, it moves half as much: you divide by the **square root** of the number.

| Quarters before, and the same number after | The largest change is divided by |
| --- | --- |
| 1 | 1 |
| 2 | 1.41 |
| 3 | 1.73 |
| 4 | 2 |
| 5 | 2.24 |
| 6 | 2.45 |

If the gap between two sites had changed by as much as 10 by itself and the tool seems to bring it down by 6, one quarter isn’t enough. With two it comes to 10 ÷ 1.41, about 7.1: still not enough. With three it comes to 5.8, less than 6. You need at least three quarters on each side, and then you compare **the averages**.

This is an estimate for planning, not a guarantee. It assumes that the fall is sustained and that one quarter doesn’t carry over into the next.

## A case to complete

**Fictional case.** The same pools count the fake emails that someone opened:

| Quarter | Centro | Parque | Gap | How much it changed |
| --- | --- | --- | --- | --- |
| 1 | 14 | 10 | 4 | |
| 2 | 10 | 11 | −1 | −5 |
| 3 | 14 | 9 | 5 | ____ |
| 4 | 11 | 11 | 0 | ____ |
| **5, with a talk at Centro** | 7 | 10 | ____ | ____ |

Fill in the blanks, write the conclusion and work out how many quarters would be needed on each side. Keep it for the check.

## What didn’t happen

Some spending is against something that rarely happens. It didn’t happen, and someone says: “See? It worked”.

**Fictional case.** Each year, a warehouse has a 10% probability of a flood, whatever happens in the other years. It bought a water pump and in three years it hasn’t flooded. How likely was that **without** the pump?

- One year without a flood: 90%, that is, 0.9.
- Three years in a row: 0.9 × 0.9 × 0.9 = 0.729.

Without the pump, that happened about 73 times out of 100. The fact that it hasn’t flooded hardly distinguishes a good pump from a broken one.

In these cases it’s better not to wait. It’s better to measure something that happens more often and shows the same thing up close: switch the pump on every month and see how much water it removes.

> **Source:** that halving the error takes four times as many independent observations comes from [Standard error](https://en.wikipedia.org/wiki/Standard_error), Wikipedia contributors, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary in our own words and our own table. That this method often needs a lot of data is stated in Annex A of the Magenta Book, cited in the previous reading. The largest-change rule is our own simplification. So are the cases and the simulation.
