---
original: e2d5d8f844a7
---
# Solution: the December report

The wrong ones are **3**, **5** and **8**.

## The three wrong ones

**3. Closing without doing anything doesn’t say what the alert was.** **Evidence:** A037, A038 and A039 are from “muchas lecturas”, were closed without action and belong to C19: the agent read members’ data, outside its task. **Smallest test:** put the `real` column from `casos` next to each of that rule’s alerts. You expect 29 with “no” and 3 with “sí” (yes). **What it took:** separating what the person on shift did from what was going on. That night there were nine alerts.

**5. The delay is worked out with the day it went off.** **Evidence:** C33 went off on Saturday 21 at 08:35 UTC. The next queue is on Monday 23 at 12:00: 51 hours, against the 20 it could wait. **Smallest test:** change only that decision and run `python3 guardia.py pasar`. You expect to see C33 with 51 h 24 min. **What it took:** looking at which day of the week it was. On a Tuesday at that time it would have been seen the same day.

**8. Silencing the first ones doesn’t group the ones that are left.** **Evidence:** C40 went off with values from 1 to 6 on the night of the 24th. With threshold 4, the 4, the 5 and the 6 are left: three interruptions, and the limit is 2. **Smallest test:** `corregir` with 4 and `python3 guardia.py pasar`. You expect one shift over the limit: 2026-11-24 noche, with 3. **What it took:** checking the shift with the real case, as well as the bus’s stops, which are indeed silenced.

## The ones that hold up and look similar

- **1** is correct: 5 shifts with 3, 2 with 4, 3 with 5, 2 with 6, one with 8 and one with 9 add up to 14. And 112 divided by 56 is 2.
- **2** is correct: there were 6 different cases. The other three repeated C17 once and C19 twice.
- **4** looks like 3 and 8, because it’s also about silencing a rule. It holds up because someone looked at which other rule sees it: “ingreso tras fallos” went off at 04:15, and the first one, at 04:12.
- **6** is correct: the average is 1.7 minutes, and it says how long they took, not what they did.
- **7** is correct: there are 15 cases in 16 alerts. Only C31 went off twice, both times in the same shift.
- **9** is correct: the limit is per shift. An average of 0.45 could hide a night with 9.
