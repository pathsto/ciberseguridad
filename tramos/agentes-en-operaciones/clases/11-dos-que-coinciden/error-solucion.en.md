---
original: 6bfbf94790e2
---
# Solution: the report for management

The wrong ones are **2**, **6** and **8**.

## The three wrong ones

**2. It uses the calculation with independent failures as if it were what happened.** 0.1 × 0.1 × 0.1 is one in a thousand. **Evidence:** in the data it’s 14 out of 200, 7%. **Minimum test:** the last line of `correr.py en`: let through 14, separately 0.2. **What was needed:** asking where the number comes from. One in a thousand comes from an assumption, and counting contradicts it.

**6. It looks at what the rule charges and not at what it escalates.** **Evidence:** with it, the needless escalations go from 12 to 41. **Minimum test:** 29 more, at 20 minutes each, are 9 hours and 40 minutes for whoever investigates. **What was needed:** counting both mistakes. That it uses no model says something about what it charges, not about how much work it gives.

**8. It changes what the 60% is calculated on.** **Evidence:** the study’s abstract says “models agree 60% of the time **when both models err**”, and it’s about one of the sets of questions. **Minimum test:** reading the whole sentence. **What was needed:** asking “60% of what?”. It’s the share of times they choose the same wrong answer, among the questions both got wrong.

## The correct ones that look like them

- **1** is correct: both parts are counted in the data. 2 is about the same thing and uses the calculation instead of the count.
- **3** is correct: `r1 + r4` lets 15 through. It says “helped little” in these cases, not that another company never helps.
- **4** is correct: both let 20 through alone; with `r1`, 3 against 15. What a look is worth alone doesn’t say how much it adds.
- **5** is correct: it comes from `correr.py en campos`. That’s why a forwarding calls for investigating and doesn’t prove a problem.
- **7** is correct: 3 out of 200 still get through. It admits what’s left uncovered, unlike 2.
