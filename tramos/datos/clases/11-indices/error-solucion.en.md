---
original: 15228f240061
---
# Solution: the index report

The wrong ones are **2**, **5** and **7**. The tests were run in `labs/11-indices`, with SQLite 3.53.4.

## The three wrong ones

**2. It names an index, but it’s a SCAN.** It goes through the **entire** index: September is spread among the 20,000 passes. It uses it instead of the table because it has the only column needed and is smaller. **Minimal test:** count the steps of `SELECT count(*) FROM pasadas WHERE momento >= '2026-09-01 00:00:00'`. It gave 970,034: more than three for each of the 300,000 rows. If it went to the place, the count would depend only on September’s rows. **What was needed:** reading the first word of the plan, not the name that comes after.

**5. It comes out by time, and nothing guarantees it.** It’s a consequence of the path SQLite chose today. The documentation says that without `ORDER BY` the order is undefined. **Minimal test:** with the index in place, put `PRAGMA reverse_unordered_selects = ON;` in front of query A, in the same command. It’s a [SQLite setting](https://www.sqlite.org/pragma.html#pragma_reverse_unordered_selects) for finding programs that rely on an order they didn’t ask for. The plan still uses the index, and the listing comes out backwards: it starts on 20 September. Deleting the index on a copy also works: it shows that the order depended on the path. If the report needs that order, it has to ask for it. **What was needed:** separating “it came out like this” from “it’s promised”. With `ORDER BY momento`, moreover, the plan stays the same, because the rows already come in that order: keeping it doesn’t give SQLite any extra sorting work.

**7. SEARCH doesn’t mean “a small part”.** `paso` is in 291,146 of the 300,000 rows: 97 in every 100. **Minimal test:** count the steps with the index and without it; `resultado.sql` has the four queries. It gave 2,038,036 with the index and 2,064,625 without it: almost the same. In that run, it also took longer. **What was needed:** the count of rows, which is at the start of the report.

## The correct ones that look like them

- **8** is correct and looks like 7: the same index and the same word, SEARCH. What changes is how many rows are in the part that gets read. With `rechazado` it gave 61,991 steps against 935,429.
- **1** is correct and looks like 2: neither can go to the place, for the same reason. 1 says so; 2 gets carried away by the name of the index.
- **6** is correct and looks like 5: both are about what comes out. 6 compares rows without depending on the order, and talks only about the five queries it tried.
- **3** is correct: it’s the rule of working from the left, and §1.6 of “Query Planning” says it.
- **4** is correct: the plan says `SEARCH … USING INTEGER PRIMARY KEY` before and after, and the steps are the same.
- **9** is correct: inserting takes longer with the index, and a query doesn’t modify it. The space, on the other hand, is always taken up.

**7** is the one most worth remembering: the plan says which way it goes, and the data says how long the way is.
