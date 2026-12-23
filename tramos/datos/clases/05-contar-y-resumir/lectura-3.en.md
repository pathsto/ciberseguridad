---
original: bf0717d8c246
---
# The total that grew

## A row changed its meaning

The workshop also logs every part it replaces, in the `repuestos` (parts) table. Each row is **one part**, and `visita` says on which visit it was replaced:

```text
┌────────┬───────────┐
│ visita │   pieza   │
├────────┼───────────┤
│ 1      │ cable     │
│ 1      │ buje      │
│ 1      │ pasador   │
│ 4      │ engranaje │
│ 4      │ cable     │
│ 5      │ buje      │
│ 8      │ aguja     │
└────────┴───────────┘
```

Someone wants to see the minutes next to the parts and joins the two tables. `JOIN` makes one row for each pair that meets the `ON` condition:

```sql
SELECT visitas.id, torre, minutos, pieza
FROM visitas
JOIN repuestos ON repuestos.visita = visitas.id;
```

```text
┌────┬───────────────┬─────────┬───────────┐
│ id │     torre     │ minutos │   pieza   │
├────┼───────────────┼─────────┼───────────┤
│ 1  │ Municipalidad │ 90      │ cable     │
│ 1  │ Municipalidad │ 90      │ buje      │
│ 1  │ Municipalidad │ 90      │ pasador   │
│ 4  │ Parroquia     │ 120     │ engranaje │
│ 4  │ Parroquia     │ 120     │ cable     │
│ 5  │ Municipalidad │ 60      │ buje      │
│ 8  │ Mercado       │ 45      │ aguja     │
└────┴───────────────┴─────────┴───────────┘
```

The join is done right. But now each row is **one part replaced on one visit**. The 90 minutes of visit 1 appear three times, and nobody worked 270.

If you ask for `COUNT(*)` and `SUM(minutos)` on top of this, you get 7 rows and 615 minutes. The workshop’s total was 465. Two things happened at once:

- **Visits with more than one part were repeated**: visit 1 counts three times and visit 4, twice. That’s 180 + 120 = 300 minutes too many.
- **Visits with no parts were lost**, 2, 3, 6 and 7: 40 + 30 + 50 + 30 = 150 minutes too few.

465 + 300 − 150 = 615. What’s extra and what’s missing get mixed into a single number. Here the total grew; with other data it could shrink or **come out the same**. That’s why a matching total doesn’t prove that the join left everything untouched.

## What to count after joining

`LEFT JOIN` keeps all the rows of the first table. Where one finds no match, it puts `NULL` in the second table’s columns. That way no visit is lost any more, but they’re still repeated:

```sql
SELECT torre, COUNT(*) AS filas,
       COUNT(DISTINCT visitas.id) AS visitas,
       COUNT(repuestos.pieza) AS piezas
FROM visitas
LEFT JOIN repuestos ON repuestos.visita = visitas.id
GROUP BY torre;
```

```text
┌───────────────┬───────┬─────────┬────────┐
│     torre     │ filas │ visitas │ piezas │
├───────────────┼───────┼─────────┼────────┤
│ Estación      │ 2     │ 2       │ 0      │
│ Mercado       │ 1     │ 1       │ 1      │
│ Municipalidad │ 5     │ 3       │ 4      │
│ Parroquia     │ 3     │ 2       │ 2      │
└───────────────┴───────┴─────────┴────────┘
```

- `COUNT(DISTINCT visitas.id)` counts each visit once, because the `id` isn’t repeated in `visitas`. It adds up to 8: it matches the source.
- `COUNT(repuestos.pieza)` skips the `NULL`s that `LEFT JOIN` put in. It adds up to 7: it matches too.
- `COUNT(*)` adds up to 11. That’s neither the number of visits nor the number of parts.

**For sums there’s no equivalent shortcut.** `SUM(DISTINCT minutos)` discards repeated minutes, not repeated visits. Visits 3 and 7 took 30 minutes each, and that 30 would be added only once. The safe way is to add up the minutes on `visitas`, before joining, and count the parts in another query.

## Decide with no help

The manager asks for the minutes worked and the parts replaced, by tower. Before the check, write down:

1. what one row stands for in each table;
2. whether you solve it with one query or two;
3. which two totals you’ll check the result against.

## Takeaways

- Before counting or adding up, complete this sentence: “here, one row is…”. A join and a `GROUP BY` change it.
- `WHERE` discards rows; `HAVING` discards groups.
- `COUNT(*)` counts rows and `COUNT(column)`, rows where that value isn’t missing.
- Compare each summary with the source total. If it doesn’t match, something happened. If it does, there may still be a loss and a repetition that cancel out: also count how many distinct `id`s are left.

> **Source:** that `JOIN` keeps the combinations that meet `ON` and that `LEFT JOIN` adds the unmatched rows with `NULL`, from §2.1 of [SELECT](https://www.sqlite.org/lang_select.html). That `DISTINCT` discards repeated values before the function receives them, from [Built-in Aggregate Functions](https://www.sqlite.org/lang_aggfunc.html). Both are by the SQLite project, in the public domain. The case, the queries and the calculations are our own. The outputs are from a run with SQLite 3.51.0.
