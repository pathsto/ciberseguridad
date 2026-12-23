---
original: 5549ac6c8c6c
---
# A row that comes out in no answer

## Seven days and two queries

Fictional case. A butterfly house writes down, each day, the temperature of the room where it raises its caterpillars. If it is under 20 degrees, the heater has to be turned on. The data are in a **table**, `mediciones` (measurements), inside a database. Each row is a day and each column, one piece of data about that day: `dia` is the day, `grados` the degrees and `estufa` whether the heater was on, `sí` or `no`.

You ask a table something with a **query**. `SELECT` says which columns to show, `FROM`, from which table, and `WHERE`, which condition a row has to meet to come out. First, the cold days:

```text
sqlite> SELECT dia, grados FROM mediciones WHERE grados < 20;
dia      grados
-------  ------
martes   17
viernes  19
```

Tuesday and Friday. And then, the others:

```text
sqlite> SELECT dia, grados FROM mediciones WHERE grados >= 20;
dia      grados
-------  ------
lunes    24
jueves   22
domingo  25
```

Monday, Thursday and Sunday. It looks complete: a day is under 20 degrees, or it is 20 or more. But two rows and three rows came out. The week has seven days.

## The whole table

Without `WHERE`, every row comes out:

```text
sqlite> SELECT * FROM mediciones;
id  dia        grados  estufa
--  ---------  ------  ------
1   lunes      24      no
2   martes     17      no
3   miércoles  -null-  no
4   jueves     22      no
5   viernes    19      sí
6   sábado     -null-  sí
7   domingo    25      sí
```

On Wednesday (`miércoles`) and Saturday (`sábado`) nobody wrote down the temperature. The database stores that with a special mark, **NULL**, which means “there is no value here.” It is not a number or a text.

The `-null-` on the screen was our choice, with a console command you will use in the practice. Without it, the SQLite console leaves the place blank and it is easy not to see it.

## Why they don’t come out

`WHERE` evaluates the condition on each row and lets through **only the ones that give true**. You can see the result of the condition if you add it as one more column. In SQLite, 1 is true and 0 is false. `AS` gives the column a name, here “under 20”:

```text
sqlite> SELECT dia, grados < 20 AS menos_de_20 FROM mediciones;
dia        menos_de_20
---------  -----------
lunes      0
martes     1
miércoles  -null-
jueves     0
viernes    1
sábado     -null-
domingo    0
```

Was it under 20 degrees on Wednesday? It is not known. The database answers neither yes nor no: it answers NULL, which here is read as **unknown**. To “20 or more?” it answers the same. Since neither of the two conditions gives true, Wednesday comes out in neither query. There was no error and no warning.

## How to ask for what is missing

The first thing one tries is this:

```text
sqlite> SELECT dia, grados FROM mediciones WHERE grados = NULL;
sqlite>
```

Nothing comes out. Comparing a value with something unknown gives unknown, even if both are NULL: you can’t know whether two pieces of data you don’t have are equal. And with `<> NULL`, which asks whether they are different, the same thing happens.

To ask whether the data is missing there is a separate condition, `IS NULL`, which always gives true or false:

```text
sqlite> SELECT dia, grados FROM mediciones WHERE grados IS NULL;
dia        grados
---------  ------
miércoles  -null-
sábado     -null-
```

Its opposite is `IS NOT NULL`.

## The control count

Now it works out: 2 cold days, 3 that weren’t and 2 not known. **2 + 3 + 2 = 7**, the total of the table.

That sum is cheap and finds something that looking at the rows doesn’t show: the missing ones are not in view. Do it every time you split a table into groups.

## What NULL is not

- **It is not zero.** If Wednesday said 0, someone would have measured a terrible cold.
- **It is not an empty text.** An empty text, written `''`, is a value: someone stored a text with no letters. In the console, without the command that shows `-null-`, both look blank.
- **It doesn’t say why it is missing.** The thermometer broke, nobody went, or it was measured and not written down. The table doesn’t know.

> **Source:** adapted from [Missing Data](https://swcarpentry.github.io/sql-novice-survey/05-null.html), in *Databases and SQL*, by The Carpentries, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Taken from it: the idea of the two queries that leave a row out, `IS NULL` and the difference from zero and from the empty text. Changes: translation, our own case and tables, and the control count. That 1 is true and 0 is false, from [SQL Language Expressions](https://www.sqlite.org/lang_expr.html), by the SQLite project, in the public domain.
