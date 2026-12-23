---
original: 07efa3a82703
---
# From loose rows to groups

## Eight visits

Fictional case. A workshop restores tower clocks. Every time someone goes up a tower, they log the visit. This is the whole `visitas` (visits) table, just as the SQLite console shows it. The columns are the tower, the date, the minutes and the clockmaker:

```text
┌────┬───────────────┬────────────┬─────────┬──────────┐
│ id │     torre     │   fecha    │ minutos │ relojero │
├────┼───────────────┼────────────┼─────────┼──────────┤
│ 1  │ Municipalidad │ 2026-08-03 │ 90      │ Elsa     │
│ 2  │ Estación      │ 2026-08-04 │ 40      │ Elsa     │
│ 3  │ Municipalidad │ 2026-08-10 │ 30      │ NULL     │
│ 4  │ Parroquia     │ 2026-08-11 │ 120     │ Bruno    │
│ 5  │ Municipalidad │ 2026-08-17 │ 60      │ Bruno    │
│ 6  │ Estación      │ 2026-08-18 │ 50      │ NULL     │
│ 7  │ Parroquia     │ 2026-08-19 │ 30      │ Elsa     │
│ 8  │ Mercado       │ 2026-08-20 │ 45      │ Elsa     │
└────┴───────────────┴────────────┴─────────┴──────────┘
```

Each row is **one visit**. `NULL` means the value is missing: on visits 3 and 6 nobody wrote down who went.

In a query, `SELECT` says what to show and `FROM`, from which table. If there’s a `WHERE`, only the rows that meet that condition get through. How many visits were there, and how many minutes did they take in total?

```sql
SELECT COUNT(*), SUM(minutos) FROM visitas;
```

```text
┌──────────┬──────────────┐
│ COUNT(*) │ SUM(minutos) │
├──────────┼──────────────┤
│ 8        │ 465          │
└──────────┴──────────────┘
```

Eight rows went in and one came out. `COUNT` and `SUM` are **aggregate functions**: they take many rows and return a single value. The other common ones are `MIN`, `MAX` and `AVG`, the average.

## A summary by tower

The manager wants the same thing, but by tower. By hand you’d do this: sort the visits into piles, one per tower, and summarize each pile. `GROUP BY` makes those piles:

```sql
SELECT torre, COUNT(*) AS visitas, SUM(minutos) AS minutos
FROM visitas
GROUP BY torre;
```

```text
┌───────────────┬─────────┬─────────┐
│     torre     │ visitas │ minutos │
├───────────────┼─────────┼─────────┤
│ Estación      │ 2       │ 90      │
│ Mercado       │ 1       │ 45      │
│ Municipalidad │ 3       │ 180     │
│ Parroquia     │ 2       │ 150     │
└───────────────┴─────────┴─────────┘
```

`AS` gives a result column a name. The important thing changed silently: **each row of this result is no longer a visit, it’s a tower**.

**The control total.** Each visit landed in exactly one pile. So the counts of the piles have to add up to the total: 2 + 1 + 3 + 2 = 8 visits and 90 + 45 + 180 + 150 = 465 minutes. If they don’t, something is missing or something was counted twice.

**What doesn’t appear.** The workshop also looks after the Faro (lighthouse) tower, which had no visits in August. It doesn’t come out with a 0: it doesn’t come out. The piles are made from the rows that exist, and there are none for the Faro.

## The column that wasn’t grouped

Someone adds who went to the summary:

```sql
SELECT torre, relojero, COUNT(*) AS visitas
FROM visitas
GROUP BY torre;
```

```text
┌───────────────┬──────────┬─────────┐
│     torre     │ relojero │ visitas │
├───────────────┼──────────┼─────────┤
│ Estación      │ Elsa     │ 2       │
│ Mercado       │ Elsa     │ 1       │
│ Municipalidad │ Elsa     │ 3       │
│ Parroquia     │ Bruno    │ 2       │
└───────────────┴──────────┴─────────┘
```

It seems to say that Elsa made all three visits to the Municipalidad (town hall). Look at the table: she made one. Another was Bruno’s, and the third has no name.

The pile has three values of `relojero` and there’s room for one in the result. SQLite takes the one from some row in the pile and doesn’t warn you. **Most other engines reject this query with an error.** SQLite accepts it: if you work with SQLite, doing that check is up to you.

The rule works in any engine: every column in the `SELECT` is in the `GROUP BY` or inside an aggregate function.

## Grouping by something calculated

You can also group by part of a value. In SQLite, `strftime` builds a text from a date: `%Y` is the year, `%m` the month, `%d` the day and `%H` the hour.

```sql
strftime('%Y-%m-%d %H', '2026-09-14 09:03:12')   -- gives 2026-09-14 09
```

Two moments land in the same pile if that text is equal. Whatever you leave out of the text stops separating them.

```sql
SELECT strftime('%Y-%m', fecha) AS mes, torre, COUNT(*) AS visitas
FROM visitas
GROUP BY mes, torre;
```

```text
┌─────────┬───────────────┬─────────┐
│   mes   │     torre     │ visitas │
├─────────┼───────────────┼─────────┤
│ 2026-08 │ Estación      │ 2       │
│ 2026-08 │ Mercado       │ 1       │
│ 2026-08 │ Municipalidad │ 3       │
│ 2026-08 │ Parroquia     │ 2       │
└─────────┴───────────────┴─────────┘
```

With two columns in `GROUP BY` there’s one pile per combination: here, one tower in one month (`mes`). Four rows come out, because all the visits are from August.

> **Source:** the order of the explanation and the warning about the ungrouped column follow “Aggregation”, from [Databases and SQL](https://swcarpentry.github.io/sql-novice-survey/06-agg.html), by The Carpentries, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: our own explanation, case, data and queries. That other engines usually reject it, from §6 of [Quirks, Caveats, and Gotchas In SQLite](https://www.sqlite.org/quirks.html). `strftime`, from [Date And Time Functions](https://www.sqlite.org/lang_datefunc.html). Both are by the SQLite project, in the public domain. The outputs are from a run of our own with SQLite 3.51.0; in other versions, the way the borders are drawn may change.
