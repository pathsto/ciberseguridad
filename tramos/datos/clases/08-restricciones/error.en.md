---
original: 3596af399a35
---
# The notes on the piano database

Fictional case. Irma asked an assistant to write notes for the person who will look after her database. The tables are the ones from the readings and they’re complete in `ejemplo.sql`, in the lab folder:

```sql
CREATE TABLE piano (
  codigo   TEXT PRIMARY KEY,
  lugar    TEXT NOT NULL,
  serie    TEXT UNIQUE
) STRICT;

CREATE TABLE visita (
  numero   INTEGER PRIMARY KEY,
  piano    TEXT NOT NULL REFERENCES piano (codigo),
  dia      TEXT NOT NULL,
  minutos  INTEGER CHECK (minutos BETWEEN 30 AND 240),
  UNIQUE (piano, dia)
) STRICT;
```

**Three of the nine statements are wrong.**

For each one, decide whether it’s correct. If you mark it as wrong, write **the evidence that refutes it** and **the minimal test** that shows it: one or two commands and what you expect the database to answer. If it’s correct, write what supports it.

Do it on paper first. Then you can try things out in a practice database. To start again, change the file name:

```sh
sqlite3 trabajo/pianos.db ".read ejemplo.sql"
sqlite3 trabajo/pianos.db
```

> **Notes for looking after the database**
>
> 1. A visit entered without a number still goes in, and the database gives it one. It isn’t a flaw: the column is `INTEGER PRIMARY KEY`.
> 2. A visit with `minutos` as `NULL` also goes in, because the `CHECK` doesn’t stop it. It’s useful for recording the ones that haven’t been made yet.
> 3. If entering a piano gives `UNIQUE constraint failed: piano.codigo`, the serial number is repeated, since that’s the table’s `UNIQUE` column.
> 4. With foreign keys on, deleting piano `P-01` gives an error as long as it has visits.
> 5. The database also gives a code to a piano entered without one, because that column is the primary key.
> 6. Entering the minutes in quotes, `'90'`, does no harm even though the table is `STRICT`: the number 90 is stored.
> 7. The rules also apply to changes. Setting a visit that was already there to 300 minutes gives an error, just like entering it that way.
> 8. On Monday I turned on foreign keys in my console and `foreign_key_check` showed nothing. That’s enough: since then, the night program, which turns nothing on when it connects, can’t enter visits to pianos that don’t exist either.
> 9. The rule “no more than three visits a day” can’t be written in a `CHECK` on this table. You’d have to count the other rows, and a `CHECK` can’t contain a query. It has to be taken care of somewhere else, for example in the program that enters the visits.

The next person will work with these notes: whatever you don’t correct, they’ll believe.
