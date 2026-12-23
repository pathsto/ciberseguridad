---
original: 9f99414f8172
---
# Solution: three hundred thousand rows

Compare it with yours after writing it. The outputs are from a run with SQLite 3.53.4. Your plans may have other text after SCAN or SEARCH, and your steps and times will be different. What has to match are the words SCAN and SEARCH, the rows and which queries change.

## 1. What the documentation says

| Idea | Where | Words from the text |
| --- | --- | --- |
| a | §1.2 | “SQLite can find the correct row using a binary search” |
| b | §1.5 | “indices should never change the answer” |
| c | §1.6 | “if we have Idx3, we do not really need Idx1 any more” |

**Point 2.** It ignores it: “by simply ignoring the "state" column of Idx3”. The `Peach` entries are together, and the state only sorts them among themselves.

**Point 3.** In that index the states end up spread out: each fruit starts over with its own. An entry with `CA` can be next to any fruit, so you have to look at them all.

## 2 and 3. The plans

| | Before | After | Why |
| --- | --- | --- | --- |
| A | SCAN | SEARCH, `(pase=?)` | the pass is the first column of the index |
| B | SCAN | SEARCH, `(pase=? AND momento>? AND momento<?)` | it uses both: the pass fixed and a range of moments |
| C | SCAN | **SCAN** | the moment is only sorted inside each pass |
| D | **SEARCH** | SEARCH | the table is already sorted by `id` |
| E | SCAN | SCAN | neither the turnstile nor the result is in the index |

There are two most common mistakes: putting SCAN for D because “there are no indexes yet”, and putting SEARCH for C because “the moment is in the index”.

**The one left out is C.** For example, these entries of the index, in their order:

```text
P00001  2026-06-03 10:15:00
P00001  2026-07-14 10:01:10   <-
P00001  2026-09-20 16:40:00
P00002  2026-06-11 09:30:00
P00002  2026-08-02 12:00:00
P00003  2026-07-14 10:02:40   <-
P00003  2026-07-30 15:20:00
P00004  2026-06-01 11:11:00
P00005  2026-07-14 09:59:00
P00005  2026-07-14 10:00:30   <-
```

The marked ones are from the three minutes. There’s one with P00001, another with P00003 and another with P00005, and there could be one with any of the 20,000 passes. There’s no place to go to. An index that **starts** with `momento` would make it search.

E also stayed the same, for another reason: its columns aren’t in the index.

**Are they the same rows?** `diff` shows this:

```text
4d3
< 75196|2026-07-01 09:49:45|M05|paso
5a5
> 75196|2026-07-01 09:49:45|M05|paso
19d18
< 75196|2026-07-01 09:49:45|M05|paso
20a20
> 75196|2026-07-01 09:49:45|M05|paso
```

It’s the same row, which changed place: once in A and again in B. Its neighbor is `77281|2026-07-01 09:11:20|M12|paso`. M12 had no network and sent its rows at closing time, so that row has a higher `id` and an earlier time. Without the index they come out by `id`; with it, by moment.

Compared without depending on the order, there are no differences:

```sh
sort trabajo/antes.txt > trabajo/antes-ordenado.txt
sort trabajo/despues.txt > trabajo/despues-ordenado.txt
diff trabajo/antes-ordenado.txt trabajo/despues-ordenado.txt
```

It also works to add `ORDER BY momento, id` to the queries and repeat both runs. Counting the lines isn’t enough: one could be missing and another extra.

**The steps:**

| | Rows | Before | After |
| --- | --- | --- | --- |
| A | 18 | 900,112 | 174 |
| B | 5 | 900,087 | 54 |
| C | 12 | 1,092,293 | 1,092,293 |
| D | 1 | 12 | 12 |
| E | 1 | 950,975 | 950,975 |

In A that’s about 50,000 steps per returned row before, and about 10 after. C, D and E give the same: their plan didn’t change.

**What it proves.** That in this database, with this version of SQLite, A and B read much less and all five return the same rows. **What it doesn’t.** That any other query improves, or that another version chooses the same path.

## 4. What it costs

```text
300000 filas, en una sola transacción, tres veces cada una
                   espacio      insertar (s): las tres    la del medio
sin índice         13.4 MB            0.16  0.16  0.14            0.16
con índice         25.1 MB            0.70  0.76  0.67            0.70
```

- **Space.** The index adds almost another table: the passes and the moments are a good part of what is stored, and each entry also repeats the `id`.
- **Time.** Here, inserting took more than four times as long. The three measurements in each row are much more alike than the two rows are to each other, so the difference isn’t noise.
- **Point 4.** The **space** can be carried over to the real case, with 300,000 similar rows. That each turnstile entry is also written to the index, too. The **ratio of times** can’t: one at a time, each insertion commits its changes to disk, and that work, which is there with or without the index, can weigh more than the index. With 2,500 rows in nine hours, one every thirteen seconds, very probably nobody will notice, and it would have to be measured that way to claim it.

## 5. The seed bank

| Proposal | P | Steps for P | Q | Steps for Q |
| --- | --- | --- | --- | --- |
| no index | SCAN | 184,398 | SCAN | 210,259 |
| 1. `(momento, tarjeta)` | SEARCH | 36,826 | SEARCH | 3,843 |
| 2. `(tarjeta, momento)` | SEARCH | **1,267** | SCAN | 210,259 |
| 3. `(tarjeta)` | SEARCH | 8,781 | SCAN | 210,259 |

**Number 2 is the best fit.** P is the one asked many times a day and with someone waiting. With the card first and the moment second, only the 176 entries that are returned get read.

- **Number 1** says something true: both give SEARCH. But for P it goes to 1 March and reads the 7,217 openings of the two weeks, from all 40 cards, to keep 176. SEARCH says how you get there, not how much is read. It greatly improves Q, which nobody is waiting for.
- **Number 3** is also right that it takes up less and that it searches for P. It reads the card’s 1,458 openings over the four months, goes to the table for each one and discards almost all of them. And it gets worse on its own: the more history there is, the more it discards.
- **What would make me change.** If Q were asked all day with someone waiting, or if P asked about two weeks of **all** the cards, number 1 would be the better fit. If there could be two indexes, with one row every three minutes the cost of writing is low: number 2 and one on `(momento)`.
- **What isn’t known.** How long the person on duty waits today. With 60,000 rows, the full scan takes a few milliseconds on an ordinary computer. The delay may come from somewhere else, and no index fixes that. Nor is it known what other queries there are.

If you chose number 1 for a reason that comes from the case, for example that you’d rather neither of the two scanned everything, your answer holds up if it also says what it pays: P reads forty times more entries than it returns. What doesn’t hold up is “it’s the best because both say SEARCH”.
