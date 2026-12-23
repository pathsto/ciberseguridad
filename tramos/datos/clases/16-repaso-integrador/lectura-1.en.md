---
original: 46cf5f5c9665
---
# From a rule to a query

In the other classes you knew where to look: it was in the title. Not here. You get a database that works, with no error in sight, and you have to decide whether it’s right.

A database doesn’t know what is wrong. It knows the rules somebody wrote into it. The people who use it hold the rest, so that’s where you start.

## A solved case

Fictional case. A salt works sells coarse salt in bags and keeps everything in two tables, `ventas` (sales) and `cobros` (payments):

```text
ventas                                       cobros
id | remito | cliente | bolsas | estado      venta | monto
 1 |    801 | Nerea   |     10 | pagada          1 |   100
 2 |    802 | Bruno   |      4 | pagada          2 |    40
 3 |    803 | Nerea   |      6 | pendiente       4 |    80
 4 |    804 | Elvio   |      8 | pagada
 5 |    802 | Bruno   |      4 | pendiente
 6 |    805 | Elvio   |      5 | pagada
```

A `remito` is the numbered delivery note that travels with the goods. `bolsas` are bags, and `estado` says whether the sale is paid (`pagada`) or pending (`pendiente`). We ask the salt works what always has to be true:

- **Rule 1.** Each delivery note is entered only once.
- **Rule 2.** A `pagada` sale has its payment. They are recorded together.

**Step 1: turn the rule around.** Don’t look for the rows that follow it. Ask for the ones that **break** it. If the rule holds, the query returns nothing.

```sql
SELECT remito, COUNT(*) AS veces FROM ventas GROUP BY remito HAVING COUNT(*) > 1;
```

```text
remito|veces
802|2
(1 fila)
```

(The course’s program says `fila` for row and `filas` for rows.)

**Step 2: read what it says and what it doesn’t.** Delivery note 802 is there twice. Rows 2 and 5 state the same fact. The query doesn’t say which one is the extra.

**Step 3: the other rule, with two tables.** A LEFT JOIN shows a sale with no match in `cobros`:

```sql
SELECT v.id, v.cliente FROM ventas AS v
LEFT JOIN cobros AS c ON c.venta = v.id
WHERE v.estado = 'pagada' AND c.venta IS NULL;
```

```text
id|cliente
6|Elvio
(1 fila)
```

Sale 6 says `pagada` and has no payment. Somebody did one half of something that belonged together.

## When nothing shows up

Suppose the second query returned no rows. Does the rule hold? Maybe. It could also be that the query can’t find them: an `INNER JOIN` in that spot never returns anything.

Before you believe an empty answer, show the query something it should find. In a **copy** of the database, delete a payment and run the same query. If the sale left on its own shows up, the query works. If it’s still empty, the query is wrong, not the database.

## One fault, one trace

| What happened | Where it shows |
| --- | --- |
| The same fact was entered twice | Two rows in a table that match in what shouldn’t repeat |
| An operation was left half done | Two places that talk about the same thing and contradict each other |
| A role can do too much | In the data, nowhere |
| The copy is incomplete | In the database, nowhere |

You won’t find the last two with more queries on the sales. We get to them in the third reading.

## Fill in the gaps

The salt works adds a rule: every sale belongs to somebody in the `clientes` (customers) table, by their `nombre` (name). Complete the query that looks for the ones that break it:

```sql
SELECT v.id FROM ventas AS v
____ JOIN clientes AS c ON c.nombre = v.cliente
WHERE ____;
```

The database is in SQLite and `ventas.cliente` has its foreign key written down. Why is it still worth running the query? Write it down before you go on.

> **Source:** reviews classes 1, 3, 4, 5, 8 and 9 of this stage, where the sources of each idea are. The case, the tables and the queries are our own; the repository’s CI runs them in SQLite.
