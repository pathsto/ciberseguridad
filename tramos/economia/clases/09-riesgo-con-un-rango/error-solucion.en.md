---
original: 742b9c63d329
---
# Solution: the removals report

The wrong ones are **2**, **6** and **7**.

## The three wrong ones

**2. It mixed up the average and the median.** **Evidence:** 786 of the thousand years lose nothing, and 0 is less than 3,560. **Shortest calculation:** 1,000 minus 786 is 214. Even if all of those lost more than 3,560, they’d be 21 out of every 100, not half. **What was needed:** looking at the median. That’s the value that splits the years into two halves, and here it’s 0.

**6. It took the 95th percentile as the maximum.** **Evidence:** in the same column, 45 years went over 25,000. **Shortest calculation:** 25,000 is more than 20,000, so at least 45 years lost more than the percentile. **What was needed:** remembering that 50 years are left after place 950, and that the percentile doesn’t say how much they lost.

**7. It believed that simulating more wipes out what isn’t known.** **Evidence:** each column uses a different probability, and that doesn’t change with the number of years. **Shortest calculation:** 12 times 0.02 times 15,000 is 3,600; 12 times 0.05 times 15,000, 9,000. With more years, each average gets closer to its own, not to the other column’s. **What was needed:** separating the chance in the draw from the probability someone wrote down.

## The ones that hold and look like them

- **1** is correct: 0.98 to the power of 12 is 0.785.
- **3** is correct: not going over 25,000 in one year is 0.877; in two in a row, 0.769. What’s missing to reach 1 is 0.231.
- **4** is correct: 12 times 0.02 times 15,000 is 3,600, and a difference of 40 is much smaller than the one between runs of a thousand years.
- **5** looks like 6 and is right: it talks about how many years can be above, it doesn’t say there aren’t any. From place 951 to 1,000 there are 50.
- **8** is correct: 123 divided by 45 is 2.7.
- **9** looks like 7 and is right: finding out the probability rules out the 5% column. That shrinks the range; the simulated years don’t.
