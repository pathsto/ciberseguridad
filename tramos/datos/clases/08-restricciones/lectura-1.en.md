---
original: addf5b5895ad
---
# The database enforces the rule

## Three lines nobody stopped

Fictional case. Irma tunes pianos in schools and clubs, and records each visit in a **database**: a file where data is kept in **tables**. A table has columns, which say what’s recorded, and rows, which are the lines. You talk to the database in a language, SQL. Here it’s handled by a free program, SQLite, from its console.

`CREATE TABLE` creates a table and `INSERT INTO` adds a row to it. `SELECT * FROM` shows what’s there. In the examples, `visita` is a visit, `numero` its number and `minutos` its length in minutes:

```text
sqlite> CREATE TABLE visita (numero, piano, minutos);
sqlite> INSERT INTO visita VALUES (1, 'P-01', 90);
sqlite> INSERT INTO visita VALUES (1, NULL, -90);
sqlite> INSERT INTO visita VALUES (2, 'P-01', 'un rato');
sqlite> SELECT * FROM visita;
1|P-01|90
1||-90
2|P-01|un rato
```

Each line at the end is a row, with the columns separated by bars. Newer versions of the console draw a box, but the content is the same. Between the two bars in the second row there’s nothing: that’s `NULL`, the mark for a missing value.

The database accepted all three. Now there are two visits with number 1, a visit to no piano that took minus ninety minutes and another that took “un rato” (a while). When Irma wants to add up how much she worked in the month, the total will come out wrong, and nobody warned her on the day it could have been corrected.

## The same table, with rules

A **constraint** is a rule written in the table itself. The database checks it every time someone adds or changes a row:

```sql
CREATE TABLE visita (
  numero   INTEGER PRIMARY KEY,
  piano    TEXT NOT NULL,
  minutos  INTEGER CHECK (minutos BETWEEN 30 AND 240)
) STRICT;
```

Each column now states its **type**: `INTEGER` is a whole number and `TEXT`, a text. After the type come the rules:

- `PRIMARY KEY`: the number identifies the visit. It isn’t repeated.
- `NOT NULL`: it can’t be missing.
- `CHECK (…)`: the condition has to hold. Here, between 30 and 240 minutes.
- `STRICT`, at the end: the type is mandatory. Without that word, SQLite stores a text in an `INTEGER` column without complaint.

The same attempts, plus one more that changes a row that was already there:

```text
sqlite> INSERT INTO visita VALUES (1, 'P-01', 90);
sqlite> INSERT INTO visita VALUES (1, 'P-02', 60);
Runtime error: UNIQUE constraint failed: visita.numero (19)
sqlite> INSERT INTO visita VALUES (2, NULL, 60);
Runtime error: NOT NULL constraint failed: visita.piano (19)
sqlite> INSERT INTO visita VALUES (2, 'P-01', -90);
Runtime error: CHECK constraint failed: minutos BETWEEN 30 AND 240 (19)
sqlite> INSERT INTO visita VALUES (2, 'P-01', 'un rato');
Runtime error: cannot store TEXT value in INTEGER column visita.minutos (19)
sqlite> UPDATE visita SET minutos = -90 WHERE numero = 1;
Runtime error: CHECK constraint failed: minutos BETWEEN 30 AND 240 (19)
sqlite> SELECT * FROM visita;
1|P-01|90
```

When it works, the console says nothing. When a constraint stops the row, the error appears and the table stays as it was: the `SELECT` at the end shows only the first row.

## Reading the message

The message says two things: what kind of constraint it was and in which column. The 19 is SQLite’s code for a constraint that wasn’t met.

Look closely at the first one. The `numero` column is `PRIMARY KEY`, but the message says `UNIQUE`. SQLite uses that word for any repeated value that can’t be repeated. That’s why it’s worth reading the column name and looking in the table for the rule it has.

## Why in the database

Irma could put the same check in the form on her page. It’s useful, because it warns right away and in better words. But that check guards a single door. If tomorrow visits are also entered by a program that runs at night, or by an agent that reads customers’ messages, each would have to bring its own copy of the rule, without mistakes. The constraint is in the only place they all go through.

It has two limits:

- **It doesn’t say that the value is true.** If the visit took 60 minutes and someone writes 90, it goes in. The database knows that 90 meets the rule, nothing more.
- **It doesn’t protect against whoever can change the tables.** That person can also remove the rule. In SQLite, anyone who can write to the file can do it.

> **Source:** adapted from §§3.5 to 3.8 of [CREATE TABLE](https://www.sqlite.org/lang_createtable.html), from §§1 and 2 of [STRICT Tables](https://www.sqlite.org/stricttables.html) and from entry 19 of [Result and Error Codes](https://www.sqlite.org/rescode.html#constraint), by the SQLite project, in the [public domain](https://www.sqlite.org/copyright.html). That a constraint is a rule the system checks, from [chapter 9 of Database Design](https://eng.libretexts.org/Bookshelves/Computer_Science/Databases_and_Data_Structures/Database_Design_2e_(Watt)/01%3A_Chapters/1.09%3A_Integrity_Rules_and_Constraints), by Adrienne Watt and Nelson Eng, CC BY. Changes: translation, cuts and our own examples. The outputs are from SQLite 3.51.0.
