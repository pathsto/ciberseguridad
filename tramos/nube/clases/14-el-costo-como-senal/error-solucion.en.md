---
original: ccc60662203e
---
# Solution: the ice rink's notes

The wrong ones are **2**, **5** and **7**.

## The three wrong ones

**2. The cost didn't go back.** **F3 refutes it:** on day 14 it cost 28, the same as on day 13 and as today. The first half is true: that day it doesn't alert. **Minimal test:** work out the median of days 7 to 13. They are 20, 20, 20, 28, 28, 28 and 28: it gives 28, and 28 isn't above it. **What it took:** telling the alert's silence apart from a drop in the cost. The rule got used to it.

**5. It does alert.** **F1 refutes it:** a day with no row counts as 0. **Minimal test:** the median of days 9 to 15 is 0, and 7 is above it by more than 6. **What it took:** counting what isn't there. A program that skips what has no history goes quiet precisely with what is newest, and the rule on the task sheet doesn't do that.

**7. Nothing is turned off.** **F6 refutes it:** it is alerts only. **Minimal test:** read which kind of budget it is on the provider's page. It isn't a good idea to test it by spending. **What it took:** separating alerting from cutting off.

## The ones that hold up

- **1:** sorted, they are 8, 8, 8, 8, 9, 9 and 30. The fourth is 8, and the day of 30 doesn't move it.
- **3:** the three conditions hold: a line that says what was done, the same service and day, and the sum, from 20 to 28.
- **4** looks like 2, because both talk about when it goes off. This one is right: the cost of day 10 arrives on the 11th at 14:00 (F1).
- **6** talks about the same cost as 5. The log is written by hand (F4) and something may be missing. It doesn't prove it was someone from the rink either: you have to look for who created it.
- **8:** it costs 0.02 credits (F7), and the margin is 6. It says it could have happened, not that it happened.
- **9** looks like 7. The difference is where the limit lives: the program counts its calls as it makes them.
