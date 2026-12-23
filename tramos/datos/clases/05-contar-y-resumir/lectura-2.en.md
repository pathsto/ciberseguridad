---
original: 2538922bb7f8
---
# Which rows get counted

## Before or after grouping

We’re still with the workshop’s eight visits. Two requests look alike:

- **A.** The towers that added up to more than 100 minutes.
- **B.** By tower, the visits of more than 100 minutes.

In B the condition is about **one visit**. You can decide by looking at one row, before grouping. It goes in `WHERE`:

```sql
SELECT torre, COUNT(*) AS visitas, SUM(minutos) AS minutos
FROM visitas
WHERE minutos > 100
GROUP BY torre;
```

```text
┌───────────┬─────────┬─────────┐
│   torre   │ visitas │ minutos │
├───────────┼─────────┼─────────┤
│ Parroquia │ 1       │ 120     │
└───────────┴─────────┴─────────┘
```

In A the condition is about **one tower**. No single visit is enough to know: you have to group and add up first. It goes in `HAVING`, which discards groups that are already made:

```sql
SELECT torre, COUNT(*) AS visitas, SUM(minutos) AS minutos
FROM visitas
GROUP BY torre
HAVING SUM(minutos) > 100;
```

```text
┌───────────────┬─────────┬─────────┐
│     torre     │ visitas │ minutos │
├───────────────┼─────────┼─────────┤
│ Municipalidad │ 3       │ 180     │
│ Parroquia     │ 2       │ 150     │
└───────────────┴─────────┴─────────┘
```

The Municipalidad has no visit of more than 100 minutes, and it added up to 180. With `WHERE` it was lost.

The order is always this: `WHERE` chooses rows, `GROUP BY` puts them together, the functions summarize and `HAVING` chooses groups.

**The control total changes.** With `HAVING`, 180 + 150 = 330 and not 465. That’s not a mistake: what’s missing is the 135 minutes of the two discarded groups, Estación and Mercado. To check a summary with `HAVING`, first run the same query without that line, check that it adds up to the total, and only then discard.

## Three ways to count

```sql
SELECT COUNT(*), COUNT(relojero), COUNT(DISTINCT relojero)
FROM visitas;
```

```text
┌──────────┬─────────────────┬──────────────────────────┐
│ COUNT(*) │ COUNT(relojero) │ COUNT(DISTINCT relojero) │
├──────────┼─────────────────┼──────────────────────────┤
│ 8        │ 6               │ 2                        │
└──────────┴─────────────────┴──────────────────────────┘
```

All three numbers are correct. They answer different questions:

| Query | What it counts | Here |
| --- | --- | --- |
| `COUNT(*)` | Rows | 8 visits |
| `COUNT(relojero)` | Rows where `relojero` isn’t `NULL` | 6 visits with a name |
| `COUNT(DISTINCT relojero)` | Distinct values, without `NULL` | 2 people with a name |

The difference between the first two, 8 − 6 = 2, is useful information: how many rows are missing that value. If `COUNT(column)` is used in the belief that it counts everything, those rows disappear from the report without warning.

`SUM`, `AVG`, `MIN` and `MAX` skip `NULL` too.

## Complete it: the pile with no name

```sql
SELECT relojero, COUNT(*) AS filas, COUNT(relojero) AS con_nombre
FROM visitas
GROUP BY relojero;
```

```text
┌──────────┬───────┬────────────┐
│ relojero │ filas │ con_nombre │
├──────────┼───────┼────────────┤
│ NULL     │ 2     │ 0          │
│ Bruno    │ 2     │ 2          │
│ Elsa     │ 4     │ 4          │
└──────────┴───────┴────────────┘
```

1. The rows with no name go together into one pile. So 2 + 2 + 4 = 8: none was lost.
2. Being together says that both are missing the value. It doesn’t say the same person went.
3. In that row, `filas` (rows) gives 2 and `con_nombre` (with a name) gives 0, because… Complete the reason before going on to the check.

> **Source:** the difference between `WHERE` and `HAVING`, from §2.7, “Aggregate Functions”, of the [PostgreSQL 17 documentation](https://www.postgresql.org/docs/17/tutorial-agg.html), by the PostgreSQL Global Development Group, under the [PostgreSQL License](https://www.postgresql.org/about/licence/). What `COUNT(*)`, `COUNT(X)` and `COUNT(DISTINCT X)` count, from [Built-in Aggregate Functions](https://www.sqlite.org/lang_aggfunc.html), and that `NULL`s go into the same group, from §2.4 of [SELECT](https://www.sqlite.org/lang_select.html), by the SQLite project, in the public domain. It’s explained with our own words, case and queries. The outputs are from a run with SQLite 3.51.0.
