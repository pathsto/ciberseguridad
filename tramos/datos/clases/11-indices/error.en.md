---
original: 9795b83843ac
---
# The index report

Fictional case. Whoever made the change to the cable car’s database left this report. The table is the one from the practice, `pasadas`, with the index `pasadas_pase_momento` on `(pase, momento)`. They also tried, on a copy, an index on `(resultado)`. It has 291,146 rows with `paso` and 8,854 with `rechazado`.

**Three of the nine statements are wrong.**

For each statement, decide whether it’s correct. For each one you mark as wrong, write **the evidence that refutes it** and **the minimal test** that shows it: a query, a plan or a count of steps. Say what you expect it to give and, if you ran it, what it gave. For the correct ones, write what supports them.

> **Report**
>
> 1. “Who went through between 10:00 and 10:03” still gives SCAN. The moment is in the index, but only sorted inside each pass, so there’s no place to go to.
> 2. Counting the rows since September no longer reads everything: its plan says `SCAN pasadas USING COVERING INDEX pasadas_pase_momento`.
> 3. No other index on `(pase)` alone is needed: the two-column one already works for searching by pass.
> 4. Looking up a row by its `id` didn’t improve with the new index, because it was already a search in the table itself before it was created.
> 5. A pass’s listing now comes out by time, so `ORDER BY momento` can be dropped from the report: the index guarantees that order.
> 6. I compared the two listings of the five queries, the one from before and the one from after, with the lines sorted, and there were no differences. In them, the index didn’t change which rows come out.
> 7. On the copy, searching for the rows with `paso` went from SCAN to SEARCH. With that index only a small part is read.
> 8. On that same copy, searching for the ones that say `rechazado` does save almost the whole table: they’re about 3 in every 100.
> 9. Each new row is written to the table and also to the index. Whoever inserts pays that time, not whoever queries.

The next person is going to work with this report: whatever you don’t correct, they’ll believe.
