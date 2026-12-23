---
original: ea163f002648
---
# Two tables and a condition

## Two lists that don’t know each other

Fictional case. A group of amateur astronomers lends telescopes to its members. It keeps two **tables** in a database. A table is a list with fixed columns, where each row states a fact. This is `socios` (members), just as the SQLite shell shows it, with their number (`numero`) and name (`nombre`):

```text
┌────────┬────────┐
│ numero │ nombre │
├────────┼────────┤
│ 11     │ Nadia  │
│ 12     │ Bruno  │
│ 13     │ Inés   │
└────────┴────────┘
```

And this is `prestamos` (loans), with the item lent (`equipo`) and the member (`socio`):

```text
┌────┬───────────────┬───────┐
│ id │    equipo     │ socio │
├────┼───────────────┼───────┤
│ 1  │ Reflector 114 │ 11    │
│ 2  │ Refractor 70  │ 12    │
│ 3  │ Binoculares   │ 11    │
│ 4  │ Trípode       │ NULL  │
│ 5  │ Refractor 90  │ 19    │
└────┴───────────────┴───────┘
```

The `socio` column says **who** it was lent to, by number. The name is in the other table. Two rows have something odd:

- Loan 4 has `NULL`: nobody wrote down who took it. `NULL` means “not known”.
- Loan 5 says 19, and there is no 19 in `socios`. This database has no rule to prevent that.

Today’s question looks simple: who has each item?

## First, every pair

To answer it you have to put rows from the two tables together. A **join** does that. The easiest way to understand it is in two steps: build every possible pair and keep the ones that meet a condition.

A query is written with `SELECT`, which says which columns you want, and `FROM`, which says where they come from:

```sql
SELECT p.id, p.equipo, p.socio, s.numero, s.nombre
FROM prestamos AS p
JOIN socios AS s;
```

`AS p` gives the table a short name, and `p.id` is the `id` column of that table. This query has no condition, so each loan comes out with each member: 5 × 3 = 15 rows. These are the first three:

```text
│ 1  │ Reflector 114 │ 11    │ 11     │ Nadia  │
│ 1  │ Reflector 114 │ 11    │ 12     │ Bruno  │
│ 1  │ Reflector 114 │ 11    │ 13     │ Inés   │
```

Only the first one says something true. SQLite doesn’t know what each column means: you have to tell it which pairs count.

## Then, the condition

`ON` carries the condition. Only the pairs where it is true remain:

```sql
SELECT p.id, p.equipo, p.socio, s.numero, s.nombre
FROM prestamos AS p
JOIN socios AS s ON p.socio = s.numero;
```

```text
┌────┬───────────────┬───────┬────────┬────────┐
│ id │    equipo     │ socio │ numero │ nombre │
├────┼───────────────┼───────┼────────┼────────┤
│ 1  │ Reflector 114 │ 11    │ 11     │ Nadia  │
│ 2  │ Refractor 70  │ 12    │ 12     │ Bruno  │
│ 3  │ Binoculares   │ 11    │ 11     │ Nadia  │
└────┴───────────────┴───────┴────────┴────────┘
```

This is an **INNER JOIN**. You can write `INNER JOIN` or just `JOIN`: they are the same.

## Counting with arrows

On paper you don’t need to write out the 15 pairs. Draw an **arrow** from each loan to each member that meets the condition:

| Loan | `socio` | Arrows |
| --- | --- | --- |
| 1 | 11 | one, to Nadia |
| 2 | 12 | one, to Bruno |
| 3 | 11 | one, to Nadia |
| 4 | `NULL` | none |
| 5 | 19 | none |

**Each arrow is one row of the INNER JOIN.** Three arrows, three rows.

Look at what happened to the other two:

- **Loan 4 has no arrow** because `NULL = 11` is neither true nor false: it isn’t known. `ON` lets through only what is true.
- **Loan 5 has no arrow** because no member has number 19.
- **Inés doesn’t appear either**, because no arrow reaches her row.

The query said nothing about any of this. There was no error and no message: the result looks complete. The rows are still in their tables, but anyone who reads only this result will believe there are three loans.

> **Source:** the idea of starting from every combination and filtering with `ON` is adapted from [Combining Data](https://swcarpentry.github.io/sql-novice-survey/07-join.html), by Software Carpentry, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: a different case, arrows for counting, and rows with no match. That `JOIN` and `INNER JOIN` are the same and that `ON` keeps only what is true, from §§2.1 and 2.2 of [SELECT](https://www.sqlite.org/lang_select.html), SQLite documentation, public domain. The case and the tables are our own.
