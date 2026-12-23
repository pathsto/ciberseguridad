---
original: 107d09a5bd39
---
# Reading everything or going to the place

## Eight rows

Fictional case. A mountain cable car records every pass through its turnstiles in a table. These are the first eight:

| id | momento | molinete | pase | resultado |
| --- | --- | --- | --- | --- |
| 1 | 09:02 | M03 | P07 | paso |
| 2 | 09:05 | M01 | P02 | paso |
| 3 | 09:05 | M03 | P05 | rechazado |
| 4 | 09:11 | M02 | P02 | paso |
| 5 | 09:20 | M01 | P07 | paso |
| 6 | 09:31 | M03 | P02 | rechazado |
| 7 | 09:40 | M02 | P01 | paso |
| 8 | 09:08 | M12 | P07 | paso |

The lab’s names are in Spanish: `momento` is the moment, `molinete` the turnstile, `pase` the ski pass, and `resultado` the result, which is `paso` (went through) or `rechazado` (rejected).

Row 8 isn’t wrong: turnstile M12 lost its network connection and sent its row later. The `id` counts the order of **arrival** at the database, not the time.

A query in SQL asks for rows and columns of a table. This one asks for three columns of the rows for pass P07:

```sql
SELECT id, momento, molinete FROM mini WHERE pase = 'P07';
```

`mini` is the name of the table, and `WHERE` sets the condition each row has to meet. The SQLite shell, the program where you type the queries, answers like this:

```text
1|09:02|M03
5|09:20|M01
8|09:08|M12
```

How many rows did it have to look at? All eight. It found them in places 1, 5 and 8, but no row tells it where the next one is. To be able to say “it’s these three”, it has to reach the end. That’s a **full table scan**. With eight rows you don’t notice. With three hundred thousand, it reads three hundred thousand to return a handful.

## A sorted list next to it

An **index** is another list, stored in the same database and **sorted** by the column you choose. Each entry holds the value and the `id` of the row it came from. You create it like this:

```sql
CREATE INDEX mini_pase ON mini (pase);
```

| pase | id |
| --- | --- |
| P01 | 7 |
| P02 | 2 |
| P02 | 4 |
| P02 | 6 |
| P05 | 3 |
| P07 | 1 |
| P07 | 5 |
| P07 | 8 |

Now the search for P07 changes:

1. **Go to the place.** Since the list is sorted, you look in the middle and discard one half. Repeat with what’s left. That’s a binary search. Halving, eight entries come down to one in three steps; three hundred thousand, in nineteen at most.
2. **Read while it matches.** The P07s are all together. When another value appears, or the list ends, there can’t be any more.
3. **Go back to the table.** The index doesn’t have the turnstile. Each `id` is used to find the full row.

The third step is fast too, and for the same reason: the table is stored sorted by `id`, which is its primary key (`INTEGER PRIMARY KEY`). That’s why a query with `WHERE id = 5` **already searches, without creating any index**.

## Asking SQLite what it’s going to do

There’s no need to guess. `EXPLAIN QUERY PLAN` in front of a query shows the **plan**, the way SQLite is going to resolve it, and doesn’t return its rows:

```sql
EXPLAIN QUERY PLAN SELECT id, momento, molinete FROM mini WHERE pase = 'P07';
```

Without the index, and then with the index:

```text
QUERY PLAN
`--SCAN mini
```

```text
QUERY PLAN
`--SEARCH mini USING INDEX mini_pase (pase=?)
```

The first word is the one that decides:

- **SCAN**: it goes through everything.
- **SEARCH**: it goes to one part, and the parentheses say which condition it used to get there. The `?` stands in for the value.

The query for `id = 5` gives `SEARCH mini USING INTEGER PRIMARY KEY (rowid=?)`: it searches in the table itself. `rowid` is the name SQLite uses internally for that number.

The rest of the text changes between versions, and the documentation warns that you shouldn’t depend on it. Compare **SCAN and SEARCH**, not the whole line.

> **Source:** adapted from §§1.1 to 1.4 of [Query Planning](https://www.sqlite.org/queryplanner.html) and from §§1 and 1.1 of [EXPLAIN QUERY PLAN](https://www.sqlite.org/eqp.html), by the SQLite project, in the [public domain](https://www.sqlite.org/copyright.html). Changes: translation, summary and another example. The table and its outputs are our own: they’re in `mini.sql`, in the lab, and were run with SQLite 3.51.0 and 3.53.4.
