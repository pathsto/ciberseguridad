---
original: ebdfe735431e
---
# The removals report

**Fictional case.** A removals company simulated a thousand years of IT incidents with two probabilities per month. The costs come from a list of ten, all equally likely, with an average of 15,000. There’s at most one incident per month, and the months don’t influence each other.

| | With 2% per month | With 5% per month |
| --- | --- | --- |
| Years with no losses | 786 | 549 |
| Average per year | 3,560 | 8,918 |
| Median | 0 | 0 |
| 95th percentile (place 950) | 20,000 | 70,000 |
| Years over 25,000 | 45 | 123 |

The table is right. The 2 and the 5% are the lowest and highest estimates from the person who runs the systems: nobody knows which one is closer.

Someone wrote this report. **Three of the nine statements are wrong:** the table or a calculation with the case’s data contradicts them.

> **What incidents cost us**
>
> 1. With 2%, the separate calculation gives about 785 years with no losses out of every thousand, so the simulation’s 786 is reasonable.
> 2. With 2%, the average is 3,560: roughly half of the years lose more than that and the other half, less.
> 3. With 5%, the probability of going over 25,000 at least once in two years is around 23%.
> 4. Without drawing, the average with 2% is 3,600; the simulation giving 3,560 doesn’t point to a mistake.
> 5. With 5%, the 95th percentile is 70,000: at most 50 of the thousand simulated years lost more than that amount.
> 6. With 2%, the 95th percentile is 20,000: none of the thousand simulated years lost more than that amount.
> 7. If a hundred thousand years were simulated, the averages of the two columns would end up almost equal to each other.
> 8. Going over 25,000 is more than twice as frequent in the simulation with 5% as in the simulation with 2%.
> 9. If someone finds out that the real probability is close to 2%, the range that has to be reported shrinks, even if not one more year is simulated.

For each statement, decide whether it holds. For each wrong one, write down **the evidence that refutes it** (which figure from the table or the case you used) and **the shortest calculation** that shows it, with the result you expect before doing it. For the others, write down what supports them.
