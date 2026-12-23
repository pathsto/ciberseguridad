---
original: b7ef60cfa7b7
---
# Look first, change later

## A box written down wrong

Fictional case. A puppet company keeps its props, the objects it uses on stage, in a database: a file with tables that you query and change with a language, SQL. The program that handles it is SQLite. This is the `utileria` (props) table, just as the shell shows it. Its columns are the number, the object, the show, the box and how many there are:

```text
sqlite> SELECT * FROM utileria;
id  objeto          obra     caja  cantidad
--  --------------  -------  ----  --------
1   farol de chapa  Faroles  1     3
2   escalera corta  Faroles  2     1
3   luna de tela    Luna     2     1
4   balde           Luna     3     2
5   aro             Circo    3     4
6   balde           Circo    4     1
```

What you need in order to follow along:

- Each **row** is an object. The `id` column has a different number in each one and lets you name it without confusion.
- `SELECT * FROM utileria` shows rows. It changes nothing. The `*` means “all the columns”.
- `WHERE` sets a condition, and only the rows that meet it are left. Text goes in single quotes.
- Every statement ends with `;`.

A request comes in: “The bucket (`balde`) from Luna goes to box 2”.

## First, what is going to be touched

The person entering the data looks for the bucket before changing it:

```text
sqlite> SELECT * FROM utileria WHERE objeto = 'balde';
id  objeto  obra   caja  cantidad
--  ------  -----  ----  --------
4   balde   Luna   3     2
6   balde   Circo  4     1
```

Two rows, and the request was about one. Nothing has happened yet: they only looked. They adjust the condition:

```text
sqlite> SELECT * FROM utileria WHERE objeto = 'balde' AND obra = 'Luna';
id  objeto  obra  caja  cantidad
--  ------  ----  ----  --------
4   balde   Luna  3     2
```

One row, and it’s the one in the request. They note down **1** and write the change with **the same condition**:

```text
sqlite> UPDATE utileria SET caja = 2 WHERE objeto = 'balde' AND obra = 'Luna' RETURNING *;
id  objeto  obra  caja  cantidad
--  ------  ----  ----  --------
4   balde   Luna  2     2
```

`UPDATE` changes rows that are already there. `SET` says which column and with what value. `RETURNING *` is an extra at the end: it asks the statement to show the rows it touched. Without it, the shell says nothing. One row came back, the one they expected.

## Removing and adding

The hoop (`aro`) broke and leaves the inventory. Same order: look, note down, delete.

```text
sqlite> SELECT * FROM utileria WHERE obra = 'Circo' AND objeto = 'aro';
id  objeto  obra   caja  cantidad
--  ------  -----  ----  --------
5   aro     Circo  3     4
sqlite> DELETE FROM utileria WHERE obra = 'Circo' AND objeto = 'aro' RETURNING *;
id  objeto  obra   caja  cantidad
--  ------  -----  ----  --------
5   aro     Circo  3     4
```

`DELETE` removes whole rows. Here `RETURNING` shows what they were like, because they are no longer there.

A rope (`soga`) comes in and nobody has counted how many there are:

```text
sqlite> INSERT INTO utileria (objeto, obra, caja) VALUES ('soga', 'Circo', 4) RETURNING *;
id  objeto  obra   caja  cantidad
--  ------  -----  ----  --------
7   soga    Circo  4
```

`INSERT` adds a row. The values go in the same order as the columns you named. In this table, SQLite supplied the `id`. `cantidad` was left empty: it holds **NULL**, the mark for “not known”, which isn’t the same as zero. To make the shell write it instead of leaving a gap, there is the command `.nullvalue NULL`.

An addition has no rows to look at beforehand, but it does have a question: could it be there already? Another `SELECT` answers that.

## When nobody meets the condition

```text
sqlite> UPDATE utileria SET caja = 9 WHERE objeto = 'trompeta' RETURNING *;
sqlite>
```

No rows and no error. For SQLite this isn’t a failure: no row met the condition and it touched zero. If you expected one, the silence is your warning.

> **Source:** what `UPDATE`, `DELETE`, `INSERT` and `RETURNING` do, adapted from [UPDATE](https://www.sqlite.org/lang_update.html), [DELETE](https://www.sqlite.org/lang_delete.html), [INSERT](https://www.sqlite.org/lang_insert.html) and [RETURNING](https://www.sqlite.org/lang_returning.html), by the SQLite project, in the [public domain](https://www.sqlite.org/copyright.html); changes: summary, translation and our own examples. The case and the table are our own. The output is from SQLite 3.51.0, with `.mode column`. Another version may align the columns differently or show other text before what you type.
