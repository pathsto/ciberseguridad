---
original: b2566c8cf762
---
# Solution: enrolment has to come back

## 1. The two guides

1. The database (Database Server), with 12 hours. Yes: the shortest MTD in the figure is 30. The figure makes clear that the times are made up.
2. The RPO. It is about the point up to which the data can be recovered.
3. Because after the failure it takes time to process the pending data, and that time is added on.
4. No equipment or other resources are used: people only talk.
5. Their integrity (RC.RP-03), that is, that they are not damaged or altered.
6. The one that says which systems store and process the information. The one that says how critical each resource is works too.

## 2. Two orders

| | Identity | Database | Platform | Entering | Email | Enrolment | 8 hours? |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Email last | 18:00 | 21:00 | 23:00 | **01:00** | 02:00 | **9 h** | No |
| Email after identity | 18:00 | 22:00 | 00:00 | **02:00** | 19:00 | **10 h** | No |

Email can also go after the database or between the platform and the entering: it always gives 10 hours.

1. **No.** Identity, database, platform and entering wait for one another: 2 + 3 + 2 + 2 = 9. A good order takes out what does not belong in the middle, but it does not shrink the chain.
2. **At 6 hours**, because the entering takes 2. In the best order, the platform comes back at 7. Whoever stops the count there says “we make it with an hour to spare”, and it is not true.

## 3. Look backwards

That Tuesday, from 3:00 to 16:00: **13 hours**. In the worst case, **up to 24**: a failure right before the next backup. It does not comply on either count.

With that backup, a failure at 6:00 would have lost 3 hours. That does not mean the plan complies: it would depend on the time of day.

## 4. Three improvements

| Improvements | Back in | That Tuesday | Worst case | Both? |
| --- | --- | --- | --- | --- |
| A | 9 h | 1 h | 4 h | No: time |
| B | 7 h 30 | 13 h | 24 h | No: data |
| C | 9 h | 13 h | 24 h | No: neither |
| **A + B** | **7 h 30** | **1 h** | **4 h** | **Yes** |
| A + C | 9 h | 1 h | 4 h | No: time |
| B + C | 7 h 30 | 13 h | 24 h | No: data |
| **A + B + C** | **7 h 30** | **1 h** | **4 h** | **Yes** |

1. A + B and all three together comply. The smallest is **A + B**: with it in place, C is not needed for these two limits.
2. None is enough on its own. A fixes the data and B, the time. C fixes neither: in the best order, email was already after the entering. It is useful for something else: email comes back at 3 hours instead of 10.
3. Any improvement that takes at least 1 hour off the chain works. For example, two people share the entering and it takes 1 hour: 2 + 3 + 2 + 1 = 8, exactly. Or requests are written in a spreadsheet that is imported afterwards. Your sum has to say where the new time comes from: “we will go faster” is not an improvement until someone measures it.

**What this calculation does not show:** whether the hours in the table are true. Except for B’s, the fact sheet does not say anyone measured them.
