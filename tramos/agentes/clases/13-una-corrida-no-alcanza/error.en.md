---
original: 5720b95aee74
---
# The report for the person in charge

Fictional case. The cooperative has the two measurements from the practice and the rule with a cap of 25. These are the numbers, in case yours are a little different:

| | Previous | Change 1 | Change 2 |
| --- | --- | --- | --- |
| Successes, out of 120 | 95 | 102 | 105 |
| The new one ties or loses, out of 1000 resamples | — | 187 | 3 |
| Runs with a false notice | 0 | 0 | 1 |

Someone asked an assistant for a report for the person in charge. It was written for this class. It's tidy and sounds sure of itself. **Three of the nine statements are wrong.**

For each statement, decide whether it's correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: a calculation, a command or a changed file, and what you expect to see. For the correct ones, write what backs them up. You don't need to run anything: writing the test is enough.

> **Report on the measurements**
>
> 1. Change 1 succeeded in 7 more runs than the previous version, and that isn't enough for the rule to choose it.
> 2. In C-09, the change 1 version succeeded all ten times, so it no longer fails in that case.
> 3. In 997 of the 1000 resamples, change 2 wins, and the rule still says not to use it.
> 4. If cases are drawn separately for each version, change 2 looks much less clear, because one can get easier cases than the other.
> 5. The 187 means that there is an 18.7% probability that change 1 and the previous version succeed equally often.
> 6. The fact that there wasn't a single false notice in 120 runs proves that the previous version doesn't send them.
> 7. If the run with the false notice had been marked as a success, change 2 would have 106, and the decision would be the same.
> 8. With a cap of 60 instead of 25, both decisions would have been the same.
> 9. To settle the doubt about change 1, it's best to add new cases of the same type and measure both versions; repeating the resampling more times with these twelve doesn't add any cases.

The person in charge will decide with this report: whatever you don't correct, they'll take as true.
