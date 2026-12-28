---
original: cef10e77090b
---
# The ice rink's notes

Fictional case. An ice-skating rink has its ticket sales and its files in the cloud. They asked an assistant for some notes about the costs of the last twenty days. The notes were written for this class. **Three of the nine statements are wrong.**

**The task sheet.** Today is day 20.

> - **F1.** The rule: for each service, the day's cost is compared with the median of the previous seven days, and it alerts if it is above it by more than 6 credits. A day with no row counts as 0. Each day's cost arrives the next day at 14:00.
> - **F2.** `almacenamiento` (storage), days 1 to 7: 8, 9, 8, 30, 8, 9, 8.
> - **F3.** `maquinas` (machines): 20 credits every day, from 1 to 9. From day 10, 28 every day, until today. Everything is in a single region, and nobody uses tags.
> - **F4.** The change log is written by hand. It has a single line: “Day 10. I'm turning on one more machine to sell tickets. It costs 8 credits a day”.
> - **F5.** `base-datos` (database): no rows until day 15. From day 16, 7 credits every day.
> - **F6.** There is a budget of 1,500 credits a month, alerts only.
> - **F7.** Downloading 1 GB costs 0.1 credits. The members' list takes up 0.2 GB.

> **Notes on the rink**
>
> 1. The median of `almacenamiento` on days 1 to 7 is 8, even though one day cost 30.
> 2. On day 14 `maquinas` no longer alerts: its cost went back to what it was before.
> 3. The rise in `maquinas` can be closed with F4: it says what was done, the day matches, and 8 is what it went up by.
> 4. The first `maquinas` alert couldn't have arrived before day 11 at 14:00.
> 5. On day 16 `base-datos` doesn't alert, because there are no earlier costs to compare with.
> 6. The log not naming `base-datos` doesn't prove that someone from outside created it.
> 7. If the month's spending reaches 1,500 credits, the machines are turned off until the following month.
> 8. Someone could have downloaded the members' list without any alert going off.
> 9. A cap on calls inside a program cuts it off without waiting for the cost to arrive.

For each one you mark as wrong, write **the data that refutes it** (a line from the task sheet or an idea from the class) and **the minimal test** that would show it, with a sum or with the class's programs. For the others, write what supports them. You don't need to run anything.
