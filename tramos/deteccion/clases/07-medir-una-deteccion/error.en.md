---
original: a9c2ae33762a
---
# The distributor’s report

Fictional case. A seed distributor has a rule that raises an alert when a file is shared with someone outside and it seems it shouldn’t have been. This is all the data there is:

| What was done | Result |
| --- | --- |
| **Test:** 80 wrongly shared files and 80 rightly shared ones | It raised an alert on 76 of the first and on 4 of the others |
| **A month of use:** 12,000 shared files | 630 alerts, one per file |
| **Sample of alerts:** 50 drawn from the 630, with the criterion written beforehand | 7 useful. 95% range: from 39 to 165 in the 630 |
| **Planted cases:** 35 files wrongly shared on purpose from the web, on different days and accounts | It raised an alert on all 35 |
| **Sample of what raised no alert:** 50 drawn from the other 11,370 | None was a problem |

With that data someone wrote this report. It’s tidy and sounds sure of itself. **Three of the nine statements are wrong:** the data contradicts them or isn’t enough to support them.

For each statement, decide whether it holds. For each one you mark as wrong, write **the evidence that refutes it** (a piece of data from the table or a sum) and **the smallest test** that would show it: what you’d run or look at, and what you expect to see. For the others, write what supports them. You can use `rango.py` or a calculator.

> **How the shared-files rule is doing**
>
> 1. In the test, the rule detected 76 of the 80 wrongly shared files, a sensitivity of 95%.
> 2. Also in the test, 76 of the 80 alerts were true, so the precision was 95%.
> 3. In the month’s sample 14% of the alerts were useful: the rule detects worse than when it was tested.
> 4. If instead of drawing 50 alerts we had taken the 50 newest, the range wouldn’t hold for the month’s 630.
> 5. Of files wrongly shared from the web, in conditions like those of the planted cases, up to about 9% could get away.
> 6. For the range of useful alerts to be half as wide it’s enough to review 100 instead of 50.
> 7. With this data we can’t give the month’s sensitivity, because we don’t know how many wrongly shared files there were in total.
> 8. Among the files that raised no alert there are hardly any problems left: we reviewed 50 at random and there were none.
> 9. The sample doesn’t let us rule out that only 1 in every 12 of the month’s alerts was useful.

With this report someone is going to decide whether the rule is kept, corrected or switched off.
