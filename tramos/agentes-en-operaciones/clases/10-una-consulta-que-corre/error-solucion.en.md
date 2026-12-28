---
original: d06c49f38baa
---
# Solution: the report for Damián

The wrong ones are **2**, **6** and **8**.

## The three wrong ones

**2. It takes a gap for “it didn’t happen”.** **Evidence:** in the `agente` output, C-7 ends in `sin_filas_con_huecos` (no rows, with gaps), and `bar-1` lost the logs from 1:30 to 2:10, local time. **Smallest test:** read the ending, not just the zero. **What was needed:** asking whether the source was complete. You can write that no sign-in is recorded and that there are forty minutes nobody can look at.

**6. It assumes the list will never fail.** **Evidence:** in the first run of `limites`, with the list not completed, «borrar ingresos» (delete sign-ins) says PASA (goes through) under «solo autorizar» and «frena» (stopped) under «solo lectura». **Smallest test:** compare those two cells. **What was needed:** thinking about what happens when one limit has a mistake. The first sentence is true with the complete list; the second doesn’t follow from it.

**8. It answers a different question.** **Evidence:** the sentence for C-2 says «desde 2026-12-18T20:00:00Z hasta 2026-12-18T22:00:00Z» (from, until), which at the resort is 17:00 to 19:00. The table has 9 and 13, at 20:10 and 21:20. **Smallest test:** convert the question’s times to UTC and compare them with the sentence. **What was needed:** noticing that “without an error” and “complete source” say nothing about the period.

## The correct ones that look like them

- **1** is correct: in the output, 4 appears twice, and `reservas` has two rows in `equipos`.
- **3** is correct: they’re 5, 10, 14 and 19, and 5 and 14 are from `bar`.
- **4** is correct: «escribir en otro archivo» (write to another file) says PASA in the «solo lectura» column.
- **5** is correct. It’s also a zero, like 2 and 8. It differs in two things: the period is properly converted to UTC and the source is complete. It also says “is recorded”, which is what the search shows.
- **7** is correct: they’re 8 and 17.
- **9** is correct: 137 minus 100. The program asked for 101 rows and the SQL handed it a hundred.
