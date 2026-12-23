---
original: 5b96d09e7de7
---
# The report on the alerts

Fictional case. Someone prepared this report with the files from your practice: the kaleidoscope factory’s two weeks and the four changes in `cambios/`. It’s tidy and sounds confident. **Three of the nine statements are wrong:** the data contradicts them.

For each statement, decide whether it holds. For each one you mark as wrong, write **the evidence that refutes it** (an alert number, a case or a line of some output) and **the smallest test** that shows it: what you’d run or which row you’d look at, and what you expect to see. For the others, write what supports them.

> **What to do with rule 1000013**
>
> 1. In week 1 there were 44 alerts. Seven were about a problem, and another problem, found in the server’s log, had none.
> 2. Of the 37 useless ones, 12 are the rule’s mistakes and 25 are allowed requests.
> 3. The limit per host per hour silenced four useful alerts: in week 1 it cost four cases.
> 4. `a-precisa` silenced a single useful alert, number 44, and that was enough to miss a case, because P4 had no other.
> 5. The exception for `respaldos` missed no cases in week 1, so it can be left out of the rule.
> 6. In week 2, the limit was no use against the noise: the same 32 useless alerts remained.
> 7. With `a-precisa`, 25 useless ones remain in week 1: the rule is still wrong 25 times.
> 8. Turning the rule off leaves the queue without noise and, in week 1, five problems without an alert.
> 9. None of the four changes brings P5 back, because all four only remove alerts.

With this report someone is going to change the rule today.
