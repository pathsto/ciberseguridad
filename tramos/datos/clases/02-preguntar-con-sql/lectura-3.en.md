---
original: 5529990c6bb3
---
# You have to ask for the order

## The most serious first

Irene wants the reports by severity, from highest to lowest:

```text
sqlite> SELECT id, equipo, gravedad, fecha FROM avisos ORDER BY gravedad DESC, fecha;
id  equipo    gravedad  fecha
--  --------  --------  ----------
1   consola   3         2026-03-02
5   consola   3         2026-03-11
4   boletera  2         2026-03-09
6   camaras   2         2026-03-14
2   boletera  1         2026-03-02
3   camaras   1         2026-03-05
```

`ORDER BY` sorts the rows that already got through the filter. It goes from lowest to highest; with `DESC` (descending), from highest to lowest. `DESC` applies only to the column next to it: here `gravedad` goes down and `fecha` goes up.

The second column **breaks ties**. Reports 1 and 5 have severity 3. With `ORDER BY gravedad DESC` and nothing else, both would be at the top, but SQLite doesn’t define which goes first.

Text is sorted letter by letter, not by what it means. If severity were `'alta'` (high), `'media'` (medium) and `'baja'` (low), from lowest to highest it would come out alta, baja, media.

## Keeping the first ones

`LIMIT 3` lets out three rows at most. It’s the last thing applied: first the rows are filtered, then sorted and finally cut. It’s written in that same order:

```text
sqlite> SELECT id, equipo, gravedad FROM avisos WHERE estado = 'abierto' ORDER BY gravedad DESC LIMIT 2;
id  equipo    gravedad
--  --------  --------
1   consola   3
4   boletera  2
```

Report 5 has severity 3 and isn’t there: it was left out earlier, by the filter.

## LIMIT without ORDER BY

`SELECT id FROM avisos LIMIT 3;` returns three reports. Which ones? If you try it, you’ll probably get 1, 2 and 3. But nobody asked for that: the SQLite documentation says that, without `ORDER BY`, the order of the rows is **undefined**. The program hands them over in whatever way is most practical for reading them, and that can change even if the data is the same. In the practice you’ll make it happen.

That the output looks sorted, or that it comes out the same a hundred times, describes what happened. It isn’t a promise. “The first three” needs to say first **by what**.

The same goes for a tie at the cut. There are two reports with severity 3. `ORDER BY gravedad DESC LIMIT 1` shows one, and which one is left undecided. Worse: whoever reads the answer doesn’t find out there was another. Two ways to solve it are to add a column that breaks the tie or to ask for all the ones with the highest severity. It depends on what the list is for.

## To decide without help

Irene asks: “What’s the latest report that’s still open?”. Bruno writes:

`SELECT id, equipo, fecha FROM avisos WHERE estado = 'abierto' ORDER BY fecha LIMIT 1;`

Before the check, find in the table which report should come out and which one does. Decide whether you accept the query. The reading doesn’t resolve it.

## To take with you

- `WHERE` evaluates a condition on each row; the ones where it’s true get through. `SELECT` chooses the columns.
- `NOT` is grouped first, then `AND` and last `OR`. If you mix `AND` and `OR`, use parentheses.
- Without `ORDER BY` no order is promised, and `LIMIT` cuts whatever is there. Decide the ties too.
- Write down which rows you expect before running the query, and look for a row that could make it fail.

> **Source:** that without ORDER BY the order is undefined, also between tied rows, and what LIMIT does, from §4 and §5 of [SELECT](https://www.sqlite.org/lang_select.html), SQLite documentation, in the public domain. The examples and queries are our own.
