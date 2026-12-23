---
original: b8553429395e
---
# Two columns, a single order

## The complete question

At the cable car, people almost never ask about a pass alone. They ask about a pass **within a stretch of time**: where P07 was from 09:05 on. An index can have two columns:

```sql
CREATE INDEX mini_pase_momento ON mini (pase, momento);
```

This is how it looks, with the same eight rows:

| pase | momento | id |
| --- | --- | --- |
| P01 | 09:40 | 7 |
| P02 | 09:05 | 2 |
| P02 | 09:11 | 4 |
| P02 | 09:31 | 6 |
| P05 | 09:05 | 3 |
| P07 | 09:02 | 1 |
| P07 | 09:08 | 8 |
| P07 | 09:20 | 5 |

It’s sorted by pass. The second column **only breaks ties**: it sorts by moment inside each pass. It’s like a directory of people by surname and, among those with the same surname, by first name.

Look down the `momento` column without looking at the pass: 09:40, 09:05, 09:11, 09:31, 09:05… It isn’t sorted.

## A worked example

| Question | Do the rows end up together in the index? | Plan |
| --- | --- | --- |
| `WHERE pase = 'P07'` | yes: three entries in a row | SEARCH, with `(pase=?)` |
| `WHERE pase = 'P07' AND momento >= '09:05'` | yes: the last two of those three | SEARCH, with `(pase=? AND momento>?)` |
| `WHERE momento = '09:05'` | no: one is with the P02s and the other with the P05s | SCAN |

The third question is left out. It isn’t that the index lacks the moment: it has it in every entry. But 09:05 can be with any pass, and to find them all you have to look at all of them. Nobody looks up a directory by first name.

Three rules come out of this:

- **An index works from the left.** The one on `(pase, momento)` works for `pase` alone and for both together. That’s why, next to it, an index on `(pase)` alone is almost always redundant.
- **The order that matters is the index’s, not the `WHERE`’s.** `momento >= '09:05' AND pase = 'P07'` is the same question written the other way round, and gives the same plan.
- **First the column compared with `=`, then the one with the range.** With the pass fixed, the moments are together and in order. If the index were `(momento, pase)`, it would have to read **all** the rows from 09:05 on, for any pass, and discard.

Look at that third rule carefully: with `(momento, pase)`, the plan for the second question would also say SEARCH. It does go to one part, but to a much bigger part.

## There are exceptions

If `ANALYZE` is run, SQLite collects statistics: roughly how many rows there are for each value. With them, when each value of the first column **is repeated a lot**, it sometimes jumps from one to the next and uses the second. `ANY(...)` appears in the plan. Other engines have similar tricks. Don’t run `ANALYZE` in this class: we want to see the rule before the exception.

## To complete

On the same table there is now a single index, `(molinete, momento)`. Copy and complete on paper:

- `WHERE molinete = 'M03' AND momento >= '09:05'`: the rows end up ____, because ____. The plan says ____.
- `WHERE pase = 'P02'`: the plan says ____, because the index ____.
- `WHERE momento >= '09:30'`: the plan says ____, because ____.

To check it, write out the eight entries of that index, in order, and mark the rows each question asks for.

> **Source:** adapted from §§1.5 and 1.6 of [Query Planning](https://www.sqlite.org/queryplanner.html); the order of the conditions and the exception, from §§2 and 6 of [The SQLite Query Optimizer Overview](https://www.sqlite.org/optoverview.html), by the SQLite project, in the [public domain](https://www.sqlite.org/copyright.html). Changes: translation, summary and another example. The table, the plans and the comparison with the directory of people are our own; the plans in the table are in `mini.sql`.
