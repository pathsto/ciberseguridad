---
original: 4e173e2417af
---
# The six-week report

Fictional case. The Red de Ludotecas Perinola Violeta, the network of toy libraries, has another model, which sorts requests for books. Irma chose six separate weeks, from A to F, and asked an assistant to summarise them. The text is written for this class. It is tidy and sounds confident. **Three of the nine statements are wrong.** A statement is wrong if the data contradicts it or if the reason it gives is not enough for what it concludes.

This is the data, complete, and the calculations are right. The rule was written down beforehand: the words raise an alert from a distance of 0.20, and the sample, from 8 failures. Each week 60 requests were drawn at random, labelled with that day's rule without seeing the model's answer, and given to both versions.

| Week | Distance of the words | Failures of the version in use, of 60 | Failures of the previous one, of 60 |
| --- | --- | --- | --- |
| A | 0.08 | 3 | 4 |
| B | 0.27 | 4 | 5 |
| C | 0.11 | 14 | 3 |
| D | 0.09 | 2 | 4 |
| E | 0.24 | 16 | 15 |
| F | 0.10 | 3 | 5 |

- A false alarm is a week in which the words raise an alert and the sample does not.
- In week E a new branch opened: 12 of the 16 failures are requests from that branch.
- The 95% interval of 3 failures in 60 goes from 1.7% to 13.7%.
- The distance is calculated from how many times each word appears in the week. The rare words go together, as “others”.

> **Six weeks: summary**
>
> 1. In week B the words raised an alert and the sample did not: with this rule, it is a false alarm.
> 2. In week C the model worked well, because the distance of the words was 0.11 and did not reach the threshold.
> 3. In week C, the previous version failed on 3 of the same 60 requests: that is a good reason to roll back to it.
> 4. In week E you have to roll back to the previous version, because the one in use failed on 16 and that already worked in week C.
> 5. In week E both measures raised an alert, and most of the failures are requests from the new branch.
> 6. Having failed on 3 of 60 in week A is not enough to promise that it fails on less than 10%.
> 7. With the threshold for words at 0.30 the one in week B would not have gone off, and the words would still have raised an alert in the weeks with many failures.
> 8. To calculate these distances again, the word counts of each week are enough: you do not need the name of whoever made each request.
> 9. Even though neither measure raised an alert in weeks D and F, there were wrongly sorted requests in those weeks' samples, so “it raised no alert” does not mean “it did not fail”.

For each statement, decide whether it is right. For each one you mark as wrong, write **the evidence that refutes it**, with the fact from the case, and **the smallest test** that would show it: what you would look at or try, and what you expect to see. For the right ones, write what supports them.

Nélida will decide with this summary: whatever you do not correct will be taken as true.
