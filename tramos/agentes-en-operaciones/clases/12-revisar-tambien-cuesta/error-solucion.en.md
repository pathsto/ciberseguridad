---
original: 0d598fc0b1ba
---
# Solution: the report for management

The wrong ones are **2**, **5** and **8**.

## The three wrong ones

**2. It turns a saving per alert into free time.** **Evidence:** not one minute was left over that day: 150 were handled and 150 were left. **Minimum test:** 300 × 3.2 = 960 minutes, and the shift has 480. **What it took:** asking “free from which shift?”. The 2.8 is correct. The 840 comes from comparing with doing the 300 by hand, 1800 minutes that never existed.

**5. It takes “the count balances” as “everything was reviewed”.** **Evidence:** in the table “Close what doesn't fit”, day 2 has 150 closed, and nobody looked at them. **Minimum test:** that line: 150 handled and 150 closed. **What it took:** reading each column. The count says no alert is missing; it doesn’t say someone saw them.

**8. It turns “didn’t come with better decisions” into a cause.** **Evidence:** the authors write “We therefore do not infer that additional computation causes lower quality”. **Minimum test:** reading that sentence in §5.2. In four out of six comparisons, besides, Self-Consistency spent more than Direct-Prompt and had a better F1. **What it took:** telling what was seen together from what was proved.

## The correct ones that look like them

- **1** is correct: 480 − 120 × 3.2 = 96. It compares with the minutes of the shift, which is what 2 is missing.
- **3** is correct: 4.8 + 1.2 = 6. It’s the fifth line of the last table from `correr.py`.
- **4** is correct: the table “Leave it waiting” shows it, and it says under what condition, 120 per day. With 30 more false ones per day it wouldn’t hold.
- **6** is correct: 120 with the agent and 16 by hand, against 150.
- **7** is correct: 150 in both cases. What limits that day is Elsa’s hours and not the credits.
