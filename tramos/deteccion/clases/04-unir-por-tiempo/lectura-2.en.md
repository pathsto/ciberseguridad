---
original: 7879f11eb117
---
# A window that moves with each event (10 min)

On paper, for each sign-in you looked five minutes back. SQL can do the same with a **window function**.

`GROUP BY` puts several rows together and returns one per group. A window function doesn’t put anything together: it leaves all the rows and adds to each one a count made over its neighbours. What says which neighbours to look at goes after `OVER`.

## The full example

**Fictional case.** The nursery keeps its sign-ins in a table called `ingresos` (sign-ins), with `id`, `hora` (time), `identidad` (identity) and `resultado` (result), which is `fallo` if it failed and `éxito` if it succeeded:

```sql
WITH con_segundos AS (
  SELECT id, hora, identidad, resultado,
         CAST(strftime('%s', hora) AS INTEGER) AS segundos
  FROM ingresos
)
SELECT id, identidad, substr(hora, 12, 8) AS reloj, resultado,
       COUNT(*) FILTER (WHERE resultado = 'fallo') OVER (
         PARTITION BY identidad
         ORDER BY segundos
         RANGE BETWEEN 300 PRECEDING AND CURRENT ROW
       ) AS fallos
FROM con_segundos
ORDER BY hora, id;
```

```text
id   identidad  reloj     resultado  fallos
v01  Marga      08:57:20  fallo      1
v02  Marga      08:58:40  fallo      2
v03  Marga      09:00:10  fallo      3
v04  Marga      09:01:00  éxito      3
v05  Dino       09:10:00  fallo      1
v06  Dino       09:12:30  fallo      2
v07  Dino       09:14:20  fallo      3
v08  Dino       09:16:00  éxito      2
```

One piece at a time:

| Piece | What it does |
| --- | --- |
| `WITH con_segundos AS (…)` | Gives a query a name, so that you can use it below as if it were a table. |
| `CAST(strftime('%s', hora) AS INTEGER)` | Turns the time into seconds counted from 1970. `strftime` returns text and `CAST` converts it into a number: numbers can be subtracted. |
| `COUNT(*) FILTER (WHERE …)` | Counts only the rows that meet that condition. |
| `PARTITION BY identidad` | Separates: each identity is counted with its own rows. |
| `ORDER BY segundos` | Puts them in order, and says which number the distance is measured on. |
| `RANGE BETWEEN 300 PRECEDING AND CURRENT ROW` | The window: from 300 seconds before up to the current row. |

Look at `v04`, Marga’s sign-in: it has 3 failures (`fallos`) in its window. In `v08`, Dino’s, there are 2, because `v05` happened 360 seconds before.

You still have to keep the successful sign-ins with 3 or more. SQL makes that count after the `WHERE`, so it can’t be used there. You give this query a name too, with another `WITH`, and filter outside:

```sql
SELECT id, identidad, fallos
FROM contados
WHERE resultado = 'éxito' AND fallos >= 3;
```

In `WITH`, the second query is separated from the first by a comma: `WITH con_segundos AS (…), contados AS (…)`.

## `RANGE` measures, `ROWS` counts rows

There’s another word that looks right, `ROWS`. With `ROWS BETWEEN 3 PRECEDING AND CURRENT ROW`, the window is the three previous rows and the current one, **no matter when they happened**. Dino would get 3 failures. So would someone who failed once in March, once in June and once in August. For a time limit you need `RANGE`.

`RANGE` has two details that decide cases:

- **The edge is in.** With `300 PRECEDING`, a row from exactly 300 seconds before is inside.
- **Ties go together.** Rows with the same value of `segundos` are treated as equals (*peers*), and `CURRENT ROW` includes all of them, whether they come before or after on the screen.

> **Source:** the types of window, the edge and the ties are adapted from §§2.2, 2.2.1 and 2.2.2 of [Window Functions](https://www.sqlite.org/windowfunctions.html), and the time in seconds, from [Date And Time Functions](https://www.sqlite.org/lang_datefunc.html), by the SQLite Project, public domain. Changes: summary and our own examples. You’ll read §§2.2.1 and 2.2.2 in the practice.

## To complete

At the nursery, Olga has four more sign-ins. The first two happened in the same second, from two different machines:

```text
id   identidad  reloj     resultado  fallos
v09  Olga       10:00:00  fallo      …
v10  Olga       10:00:00  fallo      …
v11  Olga       10:02:00  fallo      …
v12  Olga       10:05:00  éxito      …
```

Write the four numbers the same query would give, and why. Watch out for the first one. The answer is at the end of the practice solution.
