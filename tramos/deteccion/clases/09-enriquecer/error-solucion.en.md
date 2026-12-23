---
original: cb5af8a3dca8
---
# Solution: the report on the twelve alerts

The wrong ones are **2**, **5** and **7**.

## The three wrong ones

**2. A change planned on that machine doesn’t explain everything that happened on that machine.** **Evidence:** C1 is the weekly backup **assigned to `copias`**, and the account in AL-03 is `irene`. **Smallest test:** put the alert’s `actor` column next to the change’s `cuenta` (account) column. In AL-02 they match; in AL-03 they don’t. Irene may have been watching the backup, but that has to be asked. **What was needed:** remembering that the join compares the machine and the time, and that the account and the action are looked at afterwards.

**5. The date it was written down isn’t the date it holds from.** **Evidence:** S5 says `198.51.100.77` was being used to hand out a harmful file from 7 December, and the alert is from the 8th. **Smallest test:** `python3 amancay.py ver AL-04`. You expect to see `señalada` (flagged), with S5 and the date 2026-12-10. **What was needed:** separating two questions. “Was it known on the 8th?” No. “Was it in use for that on the 8th, according to the list?” Yes, and that’s the one that matters for deciding today.

**7. An account missing from the list doesn’t mean it doesn’t exist.** **Evidence:** the alert itself: `prueba` signed in to `archivos`. In `cuentas` there is no row with that name, and that’s why the query says `sin dato` (no data). What the papers show is that the list is missing an account. **Smallest test:** open the line `ingresos.log:447` and look for `prueba` among the machine’s accounts. Until that’s done, there is nothing to support a logging error either. **What was needed:** reading “no data” as “we don’t know”, which here is a reason to look at it and not to close it.

## The ones that hold up and look similar

- **1** is correct: I5 holds until the 9th at 15:00, and the alert is from the 8th. The account belonging to today’s owner doesn’t change whose machine it was that day.
- **3** is correct: of the two rows with that address, S4 was the one that held at the time of AL-10.
- **4** looks like 2, and stays within what the papers show: three things match, and it says which one is still to be looked at.
- **6** looks like 5, because both are about dates on the list. S1 expired on 1 December, and an expiry isn’t a review.
- **8** is correct: the start is included. I6 begins at 15:00:00, the exact time of the sign-in.
- **9** is correct: C2 belongs to `catalogo` and showed up in AL-07, which is about `archivos`. The inherited query’s three extra rows came from AL-06, AL-09 and AL-10, because of other missing conditions.
