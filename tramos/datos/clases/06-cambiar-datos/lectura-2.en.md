---
original: 8f5c79e0d876
---
# Three questions and three answers

## Touching isn’t changing

We go back to the props as they were at the start. Another request: “Everything from Luna goes to box 2”.

```text
sqlite> SELECT * FROM utileria WHERE obra = 'Luna';
id  objeto        obra  caja  cantidad
--  ------------  ----  ----  --------
3   luna de tela  Luna  2     1
4   balde         Luna  3     2
sqlite> UPDATE utileria SET caja = 2 WHERE obra = 'Luna' RETURNING *;
id  objeto        obra  caja  cantidad
--  ------------  ----  ----  --------
3   luna de tela  Luna  2     1
4   balde         Luna  2     2
```

The `SELECT` showed two rows and `RETURNING` gave back two. They match. How many ended up different? One. The cloth moon (`luna de tela`) was already in box 2: the `UPDATE` touched it and wrote the same value.

`RETURNING` doesn’t say so. In an `UPDATE` it shows the **new** values, so its output doesn’t show which box the bucket was in. That piece of data, the 3, is no longer in the database.

## The copy from before

To find out, you need a copy made **before** the change. SQLite keeps the whole database in one file. If nobody is using it, copying it is enough.

With the changed database open, `ATTACH` adds the copy and gives it a name, here `original`. From then on there are two `utileria` tables: `main.utileria`, the one in the database you opened, and `original.utileria`.

```text
sqlite> ATTACH 'trabajo/ejemplo.db' AS original;
sqlite> SELECT * FROM original.utileria EXCEPT SELECT * FROM main.utileria;
id  objeto  obra  caja  cantidad
--  ------  ----  ----  --------
4   balde   Luna  3     2
sqlite> SELECT * FROM main.utileria EXCEPT SELECT * FROM original.utileria;
id  objeto  obra  caja  cantidad
--  ------  ----  ----  --------
4   balde   Luna  2     2
```

`EXCEPT` is set difference: the rows of the first `SELECT` that aren’t in the second, equal in every column. If there are repeated rows, it shows only one; that doesn’t happen here, because each has its own `id`. You ask in both directions:

- **Original minus the current one:** what the rows that changed or left were like.
- **The current one minus original:** how the ones that changed or came in ended up.

A row that changed appears in both. One that left, only in the first. One that came in, only in the second. The cloth moon appears in neither.

## Each check answers one question

| Check | Question it answers | What it doesn’t say |
| --- | --- | --- |
| `SELECT` with the same condition, before | Which rows am I going to touch? | Whether the request was about those |
| `RETURNING` | Which rows did it touch, and what values did they end up with? | What value they had, if it was an `UPDATE` |
| `EXCEPT` against the copy | What ended up different from before? | Who changed it or with which statement |

Two numbers that match help, but they aren’t enough. If the request names three objects and your condition finds another three, you get 3 and 3. That’s why you look at **the rows**, with their `id`, and compare them with the request. The order doesn’t matter: SQLite makes no promise about the order in which the `RETURNING` rows come out.

## Repeating the SELECT doesn’t always work

On the same database, with the bucket already in box 2, another request comes in: “Whatever is in box 3 goes to box 5”. After the change, someone repeats their `SELECT` to see how it turned out:

```text
sqlite> UPDATE utileria SET caja = 5 WHERE caja = 3 RETURNING *;
id  objeto  obra   caja  cantidad
--  ------  -----  ----  --------
5   aro     Circo  5     4
sqlite> SELECT * FROM utileria WHERE caja = 3;
sqlite>
```

Empty, and the change went fine. The condition was looking for box 3 and the hoop is no longer there. When `SET` changes the same column that `WHERE` looks at, the earlier `SELECT` stops finding what was changed.

Another rule follows from this: the `SELECT` is run **right before each change**. One made at the start of the afternoon describes a table that your own changes have since modified.

## Fill in the blanks

Same inventory as at the start. Request: “The Circo things go to box 4”. Fill in the three numbers and say which row explains the difference:

```text
SELECT * FROM utileria WHERE obra = 'Circo';                          … rows
UPDATE utileria SET caja = 4 WHERE obra = 'Circo' RETURNING *;        … rows
SELECT * FROM original.utileria EXCEPT SELECT * FROM main.utileria;   … rows
```

> **Source:** that `RETURNING` gives the new values in an `UPDATE` and the earlier ones in a `DELETE`, and that the order of its rows is arbitrary, from §§2 and 3 of [RETURNING](https://www.sqlite.org/lang_returning.html); `EXCEPT`, from “Compound Select Statements” in [SELECT](https://www.sqlite.org/lang_select.html); the names `main` and `original`, from [ATTACH DATABASE](https://www.sqlite.org/lang_attach.html). All three are by the SQLite project, in the [public domain](https://www.sqlite.org/copyright.html); changes: summary, translation and our own examples. The output is from SQLite 3.51.0.
