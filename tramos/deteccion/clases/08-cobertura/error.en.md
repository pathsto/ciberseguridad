---
original: 619b8ba59fd1
---
# The quarterly report

Fictional case. Someone prepared this report with the tables from your practice: the data for 9 December, tests P01 to P22 and the rules running today. “Ways” are the ones written down in the `formas` table. It’s tidy and sounds confident. **Three of the nine claims are wrong:** the data contradicts them.

For each claim, decide whether it holds. For each one you mark as wrong, write **the evidence that refutes it** (a row, a test number or an output) and **the smallest test** that shows it: what you would run or look at and what you expect to see. For the others, write what supports them.

> **Coverage as of 10 December**
>
> 1. The table has one row for each hypothesis and machine in `alcance`: there are 55, and 12 say `probada` (tested).
> 2. H06 has two rules, and on `catalogo` there was a test with an alert for each of its two ways.
> 3. R1 doesn’t miss any hour on `movil-2`, because P07 went well.
> 4. On `puesto-3`, R2 raised an alert on a permitted case, so P16 is no use for moving H02 to `probada`.
> 5. If `respaldo` stops sending all of its logs, five rows move to `sin dato` (no data).
> 6. H02 is tested on five machines, and on all five both of its ways were seen.
> 7. No rule looks for H10, although its source arrived complete from the three machines where it could happen.
> 8. T7 adds no `probada` rows, so after doing it you see the same as before.
> 9. Of the three ways written down for H01, R1 raised an alert on one, and that holds for four of nine machines.

Someone is going to use this report to decide how January’s hours are spent.
