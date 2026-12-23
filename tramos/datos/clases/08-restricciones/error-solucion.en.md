---
original: 19fca5c77f32
---
# Solution: the notes on the piano database

The wrong ones are **3**, **5** and **8**. The outputs are from SQLite 3.51.0, with `ejemplo.sql`.

## The three wrong ones

**3. The message names another column.** It says `piano.codigo`, not `piano.serie`. What’s repeated is the code. SQLite writes `UNIQUE` also when a primary key is repeated. **Minimal test:** a piano with the used code and another serial number, and then the other way round.

```text
sqlite> INSERT INTO piano (codigo, lugar, serie) VALUES ('P-01', 'Iglesia', NULL);
Runtime error: UNIQUE constraint failed: piano.codigo (19)
sqlite> INSERT INTO piano (codigo, lugar, serie) VALUES ('P-04', 'Iglesia', '40118');
Runtime error: UNIQUE constraint failed: piano.serie (19)
```

**What was needed:** reading the column name before the word `UNIQUE`. Whoever follows the note will look for a serial number that’s fine.

**5. That only happens with `INTEGER PRIMARY KEY`.** `codigo` is `TEXT` and the table is `STRICT`: the database doesn’t make up a code and doesn’t accept a missing one either.

```text
sqlite> INSERT INTO piano (codigo, lugar, serie) VALUES (NULL, 'Iglesia', NULL);
Runtime error: NOT NULL constraint failed: piano.codigo (19)
```

**What was needed:** looking at the column’s type, not only at it being the primary key. If the table weren’t `STRICT`, the note would also be wrong, in another way: the piano would go in without a code.

**8. They’re turned on per connection.** What Irma turned on applied to her console, until she closed it. And `foreign_key_check` says that on that Monday there were no visits to nonexistent pianos, not that none will get in. **Minimal test:** opening the database again, without turning anything on.

```text
sqlite> PRAGMA foreign_keys;
0
sqlite> INSERT INTO visita (piano, dia, minutos) VALUES ('P-99', '2027-04-07', 60);
sqlite>
```

It went in. This console does the same as the night program: it connects and turns nothing on. **What was needed:** for the program to turn the keys on every time it connects, and to check it from that program, on a copy.

## The correct ones that look similar

- **1** is correct and looks like 5. The difference is the type: `INTEGER PRIMARY KEY` fills in the missing number and `TEXT PRIMARY KEY` doesn’t.
- **2** is correct. `NULL BETWEEN 30 AND 240` isn’t false, and `CHECK` only stops what’s false. If Irma entered visits after making them, a `NOT NULL` would be missing.
- **4** is correct and, unlike 8, it states the condition: with the keys on.
- **6** is correct. `STRICT` converts the text if nothing is lost; `SELECT typeof(minutos) FROM visita;` shows `integer`. With `'un rato'` no conversion is possible and it gives an error.
- **7** is correct: constraints are checked when adding and when changing.
- **9** is correct: with these columns you have to count rows. If you added an `orden` (order) column, with `NOT NULL`, `CHECK (orden IN (1, 2, 3))` and `UNIQUE (dia, orden)`, the rule would fit. That’s a different table, not a different `CHECK`.
