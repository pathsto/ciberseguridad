---
original: 7b2bb32c8fc3
---
# What each one stops and what it lets through

To choose a constraint it isn’t enough to know what it stops. You also have to know what it lets through, because that’s where bad rows slip in.

| Constraint | What it stops | What it lets through |
| --- | --- | --- |
| `NOT NULL` | a missing value | an empty text, `''` |
| `CHECK (condition)` | the condition being false | not knowing whether it holds, because the value is missing |
| `UNIQUE` | a value that’s already in another row | every row where that value is missing |
| `PRIMARY KEY` | a repeated value | it depends on the column: see below |
| `STRICT` | a value that isn’t of the column’s type | a text that converts without losing anything: `'90'` goes in as 90 |

## When the value is missing

`NULL` means “not known” or “there isn’t one”. It isn’t zero or an empty text. If you compare something with `NULL`, the answer is neither true nor false: it’s also `NULL`.

The visits table now also has the day, `dia`. The full table is further down.

`CHECK` stops a row **only if the condition is false**. Is “not known” minutes between 30 and 240? It isn’t known. The row goes in:

```text
sqlite> INSERT INTO visita (piano, dia, minutos) VALUES ('P-01', '2027-04-08', NULL);
sqlite> INSERT INTO visita (piano, dia, minutos) VALUES ('P-01', '2027-04-07', -90);
Runtime error: CHECK constraint failed: minutos BETWEEN 30 AND 240 (19)
```

Is it wrong for the first one to go in? It depends on the rule. If Irma records visits before making them, the length isn’t known yet and the row is fine. If she records them afterwards, both things have to be written: `INTEGER NOT NULL CHECK (…)`.

Something similar happens with `UNIQUE`. Irma doesn’t want two pianos with the same serial number, but on some it has worn off. SQLite takes each `NULL` as different from the others, so this table allows many pianos without a serial number (`serie`) and no repeated one. `codigo` is the code Irma gives each piano and `lugar`, the place where it is:

```sql
CREATE TABLE piano (
  codigo   TEXT PRIMARY KEY,
  lugar    TEXT NOT NULL,
  serie    TEXT UNIQUE
) STRICT;
```

Not every database engine does the same. If you work with another one, test it before relying on it.

## The primary key has a past

A primary key identifies the row, so it should never be missing. In SQLite that depends on how it’s written:

- **`TEXT PRIMARY KEY` in an ordinary table:** it allows `NULL`. It’s an old SQLite bug, and they don’t fix it so as not to break programs that already depend on it.
- **`TEXT PRIMARY KEY` in a `STRICT` table:** it doesn’t allow `NULL`. The message says `NOT NULL constraint failed`, even if you didn’t write those words.
- **`INTEGER PRIMARY KEY`:** if it’s missing, the database gives it a number that isn’t in use. There’s no error.

That’s why this class always uses `STRICT`, and why you can enter a visit without giving its number. `STRICT` has existed since SQLite 3.37, from November 2021.

## A rule over several columns

Irma doesn’t go to the same piano twice on the same day. To the same piano another day, yes. To another piano the same day, also yes. What isn’t repeated is the **pair**, and it’s written on a separate line, after the columns. `dia` is the day:

```sql
CREATE TABLE visita (
  numero   INTEGER PRIMARY KEY,
  piano    TEXT NOT NULL,
  dia      TEXT NOT NULL,
  minutos  INTEGER CHECK (minutos BETWEEN 30 AND 240),
  UNIQUE (piano, dia)
) STRICT;
```

`UNIQUE` on each column separately would be a different rule: a single visit per piano ever and a single one per day.

A `CHECK` can also go on its own line and look at several columns **of the same row**. For example, `CHECK (desde < hasta)`, where `desde` is the start and `hasta`, the end.

Two other forms you’ll use: `<>` means “different from”, as in `lugar <> ''`, and `IN` requires one of a list, as in `color IN ('negro', 'blanco')` (black, white). Texts go in single quotes.

SQLite has no type for dates. Here they’re stored as text, with the year first: `'2027-04-06'`. Written that way, the order of the text is the order of the days.

## Fill in what’s missing

Irma wants to add a `nota` column, a grade from 1 to 10, for the quality of the sound when she finishes. The rule says: “every visit has its grade”. Someone wrote:

```sql
nota  INTEGER CHECK (nota BETWEEN 1 AND 10)
```

Think about which row breaks the rule and still goes in, and which words are missing. There’s a similar case in the check.

> **Source:** adapted from §§3.5 to 3.8 of [CREATE TABLE](https://www.sqlite.org/lang_createtable.html), from §2 of [STRICT Tables](https://www.sqlite.org/stricttables.html), from §5 of [Quirks, Caveats, and Gotchas In SQLite](https://www.sqlite.org/quirks.html) and from [NULL Handling in SQLite](https://www.sqlite.org/nulls.html), by the SQLite project, in the [public domain](https://www.sqlite.org/copyright.html). Changes: translation, summary in the table and our own examples. The outputs are from SQLite 3.51.0.
