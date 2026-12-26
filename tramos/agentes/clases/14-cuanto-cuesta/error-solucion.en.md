---
original: 5ab015ce0128
---
# Solution: the report for the cooperative

The wrong ones are **3**, **6** and **8**.

## The three wrong ones

**3. With the minute free, the cheapest is the stepped one, and the small one is still the most expensive.** The review makes it more expensive, but it isn't the only thing: it spreads 292.40 credits of model over four tasks. **Evidence:** 73.10 credits per completed task, against 66 for the large one and 50 for the stepped one. **Smallest test:** `python3 tabla.py 0`. **What was needed:** separating the two causes before choosing one.

**6. It spent less in total, not on each task.** On the ones that moved to the large model it paid for both attempts. **Evidence:** on task 4, the stepped one spent 8.10 + 62.50 = 70.60 credits and the large one, 62.50. On 7, 9 and 10 it also spent more. **Smallest test:** adding up the calls of task 4 in both designs, by hand or with `costo_corrida`. **What was needed:** not going from the total to each case. A smaller sum doesn't say that each part is smaller.

**8. They do raise it.** It's true that you divide by eight, but on top is what all ten spent. **Evidence:** tasks 6 and 10 add up to 95.35 credits of model and 9 minutes. Without them, the cost per completed task would be 56.83 instead of 80. **Smallest test:** skipping the uncompleted ones in `resumir`, as in part 5, and comparing. **What was needed:** looking at what is on top of the division, not only at the bottom.

## The correct ones that look like them

- **1** is correct: 124 − 46 = 78, and the first four cost 46.
- **2** is correct: 2.44 credits per call and 292.40 in total are the lowest in the table; 173.10 per completed task is the highest. It looks like 3, which adds a wrong cause.
- **4** is correct: 106 against 110 for the stepped one and 273.10 for the small one.
- **5** is correct: the large one would go from 2 minutes to 1 and the stepped one, from 3 to 1.50. The difference drops from 1 minute to half, and 16 ÷ 0.50 = 32.
- **7** is correct: with one task turning out differently in each design, the order could change. The table counts what happened in those ten.
- **9** is correct: the large one took 54 seconds on its longest; the stepped one, 78, and the small one, 80. With that limit only one is left, and cost no longer decides.

The wrong ones aren't the longest in the list: the longest, 7 and 2, are correct.
