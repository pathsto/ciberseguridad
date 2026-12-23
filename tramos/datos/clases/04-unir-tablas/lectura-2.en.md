---
original: 14ab4e50ba2f
---
# Losing nobody

## LEFT JOIN: the first table comes out whole

We’re still with the fictional group. The INNER JOIN showed three loans and the table has five. To see them all, change one word:

```sql
SELECT p.id, p.equipo, p.socio, s.numero, s.nombre
FROM prestamos AS p
LEFT JOIN socios AS s ON p.socio = s.numero;
```

```text
┌────┬───────────────┬───────┬────────┬────────┐
│ id │    equipo     │ socio │ numero │ nombre │
├────┼───────────────┼───────┼────────┼────────┤
│ 1  │ Reflector 114 │ 11    │ 11     │ Nadia  │
│ 2  │ Refractor 70  │ 12    │ 12     │ Bruno  │
│ 3  │ Binoculares   │ 11    │ 11     │ Nadia  │
│ 4  │ Trípode       │ NULL  │ NULL   │ NULL   │
│ 5  │ Refractor 90  │ 19    │ NULL   │ NULL   │
└────┴───────────────┴───────┴────────┴────────┘
```

A **LEFT JOIN** does the same as the INNER JOIN and adds something: each row of the table on the left, the one written first, that was left without a match still comes out, once, with `NULL` in the other table’s columns.

There are two kinds of `NULL` in that result. The one in `p.socio` for loan 4 was already stored in the table. The ones in `numero` and `nombre` were put there by the join, to say “I found no match”.

## The count, before running it

With the arrows drawn, you get the number of rows without a computer:

- **INNER JOIN:** the number of arrows.
- **LEFT JOIN:** the number of arrows, **plus** the rows of the first table that have none.

Starting from loans: 3 arrows + 2 loans with no arrow = 5 rows.

## Starting from the other table answers something else

Inés still doesn’t appear. The LEFT JOIN above looks after the loans, not the members. To see every member you have to start from them:

```sql
SELECT s.numero, s.nombre, p.id, p.equipo
FROM socios AS s
LEFT JOIN prestamos AS p ON p.socio = s.numero;
```

The arrows are the same three. What changes is who gets an extra row. Fill in the last line before moving on to the check:

| Member | Arrows | Rows contributed |
| --- | --- | --- |
| Nadia | 2 | 2: one with the reflector and one with the binoculars |
| Bruno | 1 | 1, with refractor 70 |
| Inés | 0 | how many? What do `id` and `equipo` say? |

Do loans 4 and 5 appear here? Think about which table they belong to and which one comes out whole.

## Keeping only the ones that found nothing

Often what you want is precisely what is missing. Add `WHERE`, which filters the rows **after** they are joined, and look for the `NULL`s the join put there:

```sql
SELECT p.id, p.equipo, p.socio
FROM prestamos AS p
LEFT JOIN socios AS s ON p.socio = s.numero
WHERE s.numero IS NULL;
```

```text
┌────┬──────────────┬───────┐
│ id │    equipo    │ socio │
├────┼──────────────┼───────┤
│ 4  │ Trípode      │ NULL  │
│ 5  │ Refractor 90 │ 19    │
└────┴──────────────┴───────┘
```

Two things to watch:

- **Look at the column you joined on, on the second table’s side.** If there was a match, `s.numero` is certain to hold a number. Another column, such as a phone number, may be empty for a member who does exist, and you would mistake them for a missing one.
- **A `WHERE` on the second table can undo the LEFT JOIN.** With `WHERE s.nombre <> 'Nadia'` (not equal to Nadia) only one row comes out, Bruno’s. In loans 4 and 5 the name is `NULL`, the comparison isn’t true and `WHERE` removes them. A condition placed in `ON` decides who is matched with whom; one placed in `WHERE` decides which rows are left at the end.

> **Source:** what a LEFT JOIN adds, and that the rows with `NULL` are added after `ON` and before `WHERE`, from §§2.1 and 2.3 of [SELECT](https://www.sqlite.org/lang_select.html), SQLite documentation, public domain. That each row on the left comes out at least once, from [§2.6 of the PostgreSQL tutorial](https://www.postgresql.org/docs/17/tutorial-join.html), which is only linked. The case, the counting with arrows and the tables are our own.
