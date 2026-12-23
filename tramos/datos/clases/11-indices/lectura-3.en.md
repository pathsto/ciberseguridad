---
original: dbbfd5221e48
---
# What doesn’t change and what it costs

## The same rows, perhaps in another order

An index changes the path, not the answer: if the query returns every row that meets the condition, the same ones come out with an index or without one. If that ever fails, something is broken. `LIMIT 2` is different, because it stops after two rows: if you didn’t ask for an order, the index can change which two come out.

What can change is the **order**. This is the query for pass P07 without the two-column index and with it:

```text
1|09:02|M03
5|09:20|M01
8|09:08|M12
```

```text
1|09:02|M03
8|09:08|M12
5|09:20|M01
```

Without the index they came out as they are in the table, by `id`. With the index, as they are in the index: by moment. The query didn’t ask for any order, so both answers are right. **Without `ORDER BY`, the order isn’t promised**, even if today it comes out just as you wanted. If it matters to you, ask for it: `ORDER BY momento, id`.

A rule for checking comes out of this: to know whether two results have the same rows, first sort both the same way.

## SEARCH says how, not how much

Let’s move to the practice table: 300,000 rows, with 291,146 that say `paso` and 8,854 that say `rechazado`. We create an index on `resultado`, and both searches go from SCAN to SEARCH. We count the **steps**, the instructions SQLite executes internally, and the time:

| Searching for | Without an index | With an index |
| --- | --- | --- |
| `paso` | 2,064,625 steps, 13.7 ms | 2,038,036 steps, 17.2 ms |
| `rechazado` | 935,429 steps, 8.9 ms | 61,991 steps, 3.3 ms |

With `rechazado`, the index leaves out 97 of every 100 rows. With `paso`, “one part” is almost everything, and on top of that it has to go back to the table for each row. That time it took **longer** than scanning it. The times are from a single machine: on yours they’ll be different.

It also happens the other way round. A plan can say `SCAN pasadas USING COVERING INDEX …`. It names an index, but it’s a SCAN: it goes through **all of it**. It uses it because it has every column the query asks for (a *covering index*) and is smaller than the table. Look at the first word, not the name that comes after.

## What you pay

An index is a list that someone has to keep sorted, and that someone is the database:

- **Space.** Each index repeats its columns and the `id` of every row.
- **Time when writing.** For each new row, an entry also has to be placed in each index. Deleting a row touches all of them. Changing a value touches the ones that include it.

Whoever queries gains; whoever writes pays. An event log writes all day and is queried once in a while, so the cost shows there. And you can change your mind: `DROP INDEX` deletes the index and doesn’t touch the table. The PostgreSQL documentation advises removing the ones that are hardly used.

Before creating one, three questions:

1. Which specific query does it improve, and who is waiting for it?
2. Which part of the table does it leave unread?
3. How often is that table written to?

Nor is an index a control: it doesn’t decide who can read a row. In an investigation it helps you find quickly what a pass did, and read the complete data instead of giving up on a slow query.

## To take away

- Without order you have to read everything. An index is a sorted list that leads to the rows.
- A two-column index works from the left.
- SCAN and SEARCH say how you get there. How much is read depends on how many rows are in that part.
- The rows are the same; the order, only if you ask for it. Whoever writes pays the cost.

> **Source:** that an index never changes the answer and what a covering index is, from §§1.5 and 1.7 of [Query Planning](https://www.sqlite.org/queryplanner.html); that SCAN includes going through an entire index, from §1.1 of [EXPLAIN QUERY PLAN](https://www.sqlite.org/eqp.html); that without ORDER BY the order is undefined, from §4 of [SELECT](https://www.sqlite.org/lang_select.html). They’re by the SQLite project, in the [public domain](https://www.sqlite.org/copyright.html). The cost of maintaining an index and the advice to remove the ones that aren’t used, from [§11.1 of the PostgreSQL 17 documentation](https://www.postgresql.org/docs/17/indexes-intro.html), by The PostgreSQL Global Development Group, under the [PostgreSQL License](https://www.postgresql.org/about/licence/). Changes: translation and summary. The measurements are our own, with SQLite 3.53.4: `resultado.sql`, in the lab, repeats them.
