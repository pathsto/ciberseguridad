---
original: ac309d28572b
---
# It has to exist on the other side

## The foreign key

Someone enters a visit to piano `P-99`. There’s no `P-99`. None of the previous rules notices: it’s a text, it isn’t missing and it isn’t repeated. To know whether it’s right you have to look at **another table**.

That’s what a **foreign key** does:

```sql
piano  TEXT NOT NULL REFERENCES piano (codigo)
```

It reads like this: whatever is in this column has to exist in the `codigo` column of the `piano` table. It goes with `NOT NULL` because, if the value is missing, the foreign key doesn’t check it.

It guards both sides. It doesn’t let you enter a visit to a piano that doesn’t exist, and it doesn’t let you delete a piano that has visits either:

```text
sqlite> PRAGMA foreign_keys = ON;
sqlite> INSERT INTO visita (piano, dia, minutos) VALUES ('P-99', '2027-04-07', 60);
Runtime error: FOREIGN KEY constraint failed (19)
sqlite> DELETE FROM piano WHERE codigo = 'P-01';
Runtime error: FOREIGN KEY constraint failed (19)
```

This message doesn’t name the column. If the table has two foreign keys, you have to check both.

## It’s written, but not always enforced

The first line of that example matters. A **connection** is an open session with the database: each time you open the console, or a program opens the file, a new one starts. SQLite comes with foreign keys turned **off**, and `PRAGMA foreign_keys = ON` turns them on only in the connection that runs it. It isn’t saved in the file.

This is the same file, a while later, in a new console:

```text
sqlite> INSERT INTO visita (piano, dia, minutos) VALUES ('P-99', '2027-04-07', 60);
sqlite> SELECT * FROM visita;
1|P-01|2027-04-06|90
2|P-99|2027-04-07|60
sqlite> PRAGMA foreign_keys = ON;
sqlite> PRAGMA foreign_key_check;
visita|2|piano|0
```

It went in. The table says `REFERENCES`, and anyone who reads its definition will believe it’s protected. Turning the keys on afterwards doesn’t fix what already got in either: you have to look for it with `PRAGMA foreign_key_check`, which shows the table, the row’s internal number, which table it points to and which of its foreign keys it is, counting from 0, not always in the order you wrote them. If it shows nothing, there are no rows like that **right now**.

Two habits follow from this:

- Every program that writes to the database turns the keys on when it opens the connection and asks with `PRAGMA foreign_keys;` whether they’re on: 1 is yes, 0 is no.
- To say “this is protected”, the test is done along the same path the program uses, not from your console.

The documentation also warns that this value could change in another version. That’s why you ask and don’t assume. The other constraints in this class don’t have to be turned on.

## What these constraints can’t say

Irma sets another rule: “no more than three visits a day”. A `CHECK`? A `CHECK` looks at the row that’s going in and can’t contain a query about the others. `UNIQUE`? It compares rows, but it can only say “this is already there”: it allows one or none, not three.

To know whether a rule fits, ask yourself what has to be looked at to decide:

- **A single value, or several from the same row:** `NOT NULL`, `CHECK`, `STRICT`.
- **Whether that value, or that combination, is already in another row:** `UNIQUE`, `PRIMARY KEY`.
- **Whether it exists in another table:** `REFERENCES`.
- **Counting, adding up or comparing with other rows in some other way:** these constraints aren’t enough. The rule is written somewhere else, for example in the program, or the columns are changed so that the rule becomes one of the above.
- **What happened outside the database:** no constraint can know.

A rule that was left out doesn’t disappear. Write it down, with who will take care of it and how it will be reviewed.

## Takeaways

- A constraint applies to everything that writes to the database, not only to the form that checks it well.
- For each one, ask yourself what it lets through. The answer almost always starts with `NULL`.
- In SQLite, a written foreign key isn’t enforced until each connection turns it on.
- A row going in shows that it meets the written rules. It doesn’t show that it’s true.

> **Source:** adapted from §§1 and 2 of [SQLite Foreign Key Support](https://www.sqlite.org/foreignkeys.html), from the `foreign_key_check` entry of [PRAGMA Statements](https://www.sqlite.org/pragma.html#pragma_foreign_key_check) and from §3.7 of [CREATE TABLE](https://www.sqlite.org/lang_createtable.html), by the SQLite project, in the [public domain](https://www.sqlite.org/copyright.html). Rules that count other rows appear as “enterprise constraints” in [chapter 9 of Database Design](https://eng.libretexts.org/Bookshelves/Computer_Science/Databases_and_Data_Structures/Database_Design_2e_(Watt)/01%3A_Chapters/1.09%3A_Integrity_Rules_and_Constraints), by Adrienne Watt and Nelson Eng, CC BY. Changes: translation, summary and our own examples. The outputs are from SQLite 3.51.0.
