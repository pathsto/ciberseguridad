---
original: d5738134d21f
---
# One condition for each row

## Six reports

Fictional case. A hillside funicular writes down the problems its devices have. Six of those reports, in a table:

| id | equipo | tipo | gravedad | fecha | estado |
| --- | --- | --- | --- | --- | --- |
| 1 | consola | acceso | 3 | 2026-03-02 | abierto |
| 2 | boletera | red | 1 | 2026-03-02 | cerrado |
| 3 | camaras | acceso | 1 | 2026-03-05 | abierto |
| 4 | boletera | red | 2 | 2026-03-09 | abierto |
| 5 | consola | disco | 3 | 2026-03-11 | cerrado |
| 6 | camaras | acceso | 2 | 2026-03-14 | cerrado |

The data stays in Spanish. The columns are device, type, severity, date and status. The devices are `consola` (console), `boletera` (ticket machine) and `camaras` (cameras); the types, `acceso` (access), `red` (network) and `disco` (disk); the statuses, `abierto` (open) and `cerrado` (closed).

Each **row** states a fact: row 4 says that on March 9 a network problem was reported on the ticket machine, with severity 2, and that it’s still open. Each **column** holds the same piece of data for every row. `id` is the number that tells one row apart from the others.

A **database** stores tables like this one, and a program answers questions about them. Here that program is **SQLite**, which keeps the whole database in one file. The questions are called **queries** and are written in a language, **SQL**.

## The first question

Irene, who coordinates maintenance, wants to know which reports are still open. This is how it looks in the SQLite console:

```text
sqlite> SELECT id, equipo, fecha FROM avisos WHERE estado = 'abierto';
id  equipo    fecha
--  --------  ----------
1   consola   2026-03-02
3   camaras   2026-03-05
4   boletera  2026-03-09
```

The console writes `sqlite>` when it’s waiting for a question. Irene wrote what follows, and the five lines below are the answer. The query has three parts:

1. `FROM avisos`: which table the rows come from. `avisos` means reports.
2. `WHERE estado = 'abierto'`: the condition. It’s evaluated **once for each row**, and only the rows where it comes out true get through.
3. `SELECT id, equipo, fecha`: which columns to show from the rows that got through.

Do it by hand with the table. Row 1: is `abierto` equal to `abierto`? Yes, it gets through. Row 2: is `cerrado` equal to `abierto`? No, it’s left out. And so on up to 6: rows 1, 3 and 4 get through.

`estado` decided which rows came out, and it doesn’t appear in the answer. You can filter by a column that isn’t shown, because the condition looks at the whole row. Without `WHERE`, all the rows come out; with `SELECT *`, all the columns.

A `SELECT` query doesn’t change the table. You can try, get it wrong and ask again.

## How it’s written

- **The semicolon** ends the query. If it’s missing, the console doesn’t answer: it shows `...>` and waits. Type `;` and Enter.
- **Text goes in single quotes**: `'abierto'`. Without them, SQLite looks for a column called `abierto` and reports `no such column`. Numbers go without quotes: `gravedad = 3`.
- **SQL’s own words** can be written in lower or upper case. The data can’t: `'Abierto'` and `'abierto'` are different texts.
- **The comparisons** are `=`, `<>` (not equal), `<`, `<=`, `>` and `>=`. You compare with a single `=`, not two as in Python.

The dates in this table are text. They can still be compared, because they’re written year, month and day, always with two digits for the month and the day. In that format, the order of the texts and the order of the dates match: `fecha < '2026-03-05'` lets through the reports from before March 5. The one from the 5th is left out; to include it, use `<=`.

## No error isn’t enough

SQLite tells you if it doesn’t understand what you wrote: a column that doesn’t exist, a word in the wrong place. It doesn’t know what Irene wanted to find out. If she asks for reports of type `'redes'`, there’s no error and no row comes out, because the table says `red`.

That’s why it helps to have an expectation **before** running the query: which rows should come out and why. In today’s tables no data is missing. When something is missing, the condition may come out neither true nor false, and working it out by hand needs one more rule.

> **Source:** adapted from “Selecting Data” and “Filtering”, in [Databases and SQL](https://swcarpentry.github.io/sql-novice-survey/03-filter.html), by The Carpentries, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: translation, cuts, another table and our own examples. That the condition is evaluated for each row and that SELECT doesn’t change the database, from §1 and §2.3 of [SELECT](https://www.sqlite.org/lang_select.html), SQLite documentation, in the public domain.
