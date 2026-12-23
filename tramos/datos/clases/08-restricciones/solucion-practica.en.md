---
original: e77cb42d1f02
---
# Solution: thirteen rows and eight rules

Compare it with yours after writing it. The outputs are from SQLite 3.51.0 in the console and 3.53.4 in Python. In another version some detail of the text may change.

## 1. What the manual says

1. It doesn’t allow `NULL` if it’s `INTEGER PRIMARY KEY`, if the table is `WITHOUT ROWID`, if the table is `STRICT` or if it also says `NOT NULL`. In all other cases it allows it, because of an old bug that stayed.
2. As different. That’s why they can be repeated.
3. If the condition gives `NULL`, there’s no violation: the row goes in. It can’t contain a subquery, that is, a query about other rows.
4. Each connection, separately.
5. 1 if they’re on and 0 if they aren’t. If it returns nothing, that version doesn’t have them. It’s best not to assume the initial value because it may change in a future version.

## 2. From the rule to the constraint

```sql
CREATE TABLE sillon (
  codigo      TEXT PRIMARY KEY
) STRICT;

CREATE TABLE paciente (
  ficha       INTEGER PRIMARY KEY,
  nombre      TEXT NOT NULL CHECK (nombre <> ''),
  documento   TEXT UNIQUE,
  nacimiento  INTEGER
) STRICT;

CREATE TABLE turno (
  numero      INTEGER PRIMARY KEY,
  paciente    INTEGER NOT NULL REFERENCES paciente (ficha),
  sillon      TEXT NOT NULL REFERENCES sillon (codigo),
  dia         TEXT NOT NULL CHECK (dia IS date(dia)),
  hora        TEXT NOT NULL CHECK (hora IS strftime('%H:%M', hora)),
  minutos     INTEGER NOT NULL CHECK (minutos IN (20, 40, 60)),
  tipo        TEXT NOT NULL CHECK (tipo IN ('primera', 'control')),
  UNIQUE (sillon, dia, hora)
) STRICT;
```

| Rule | What would happen with only one |
| --- | --- |
| 1 | With `PRIMARY KEY` in an ordinary table, a chair without a code. What stops it is the table being `STRICT`. |
| 2 | With `UNIQUE` alone, a patient without a file number. `INTEGER PRIMARY KEY` doesn’t let that through: if it’s missing, the database fills in the number. |
| 3 | With `NOT NULL` alone, the name `''`. With `CHECK (nombre <> '')` alone, the name `NULL`. |
| 4 | Here one is enough. If you add `NOT NULL`, patients without a document can no longer go in, and the rule allows them. |
| 6 | With `REFERENCES` alone, an appointment without a patient. |
| 7 | With `CHECK` alone, an appointment without a length or without a type. |
| 8 | One is enough, but over the three columns together. `UNIQUE` on `hora` would leave a single appointment at 10:00 ever. |

There are other valid ways, and the program accepts them: `TEXT NOT NULL UNIQUE` instead of `TEXT PRIMARY KEY`, or `length(trim(nombre)) > 0`, which also stops a name made only of spaces.

**What this demonstrates:** that with these rules and the keys on, the good rows that were tested got through and the bad ones didn’t. **What it doesn’t:** that no rule is missing that the clinic didn’t mention.

## 3. Three that go in and ten that don’t

These rows meet the instructions. Yours may have other values.

```sql
-- v2 espera: entra
INSERT INTO paciente (ficha, nombre, documento, nacimiento) VALUES (15, 'Darío Funes', NULL, 1990);
-- v3 espera: entra
INSERT INTO turno (paciente, sillon, dia, hora, minutos, tipo) VALUES (14, 'S1', '2027-03-03', '10:00', 20, 'control');
-- m2 espera: PRIMARY KEY
INSERT INTO sillon (codigo) VALUES (NULL);
-- m3 espera: NOT NULL
INSERT INTO paciente (ficha, nombre, documento, nacimiento) VALUES (15, NULL, 'D-503', 1990);
-- m4 espera: CHECK
INSERT INTO paciente (ficha, nombre, documento, nacimiento) VALUES (15, '', 'D-503', 1990);
-- m5 espera: UNIQUE
INSERT INTO paciente (ficha, nombre, documento, nacimiento) VALUES (15, 'Darío Funes', 'D-501', 1990);
-- m6 espera: STRICT
INSERT INTO paciente (ficha, nombre, documento, nacimiento) VALUES (15, 'Darío Funes', 'D-503', 'no sabe');
-- m7 espera: FOREIGN KEY
INSERT INTO turno (paciente, sillon, dia, hora, minutos, tipo) VALUES (99, 'S2', '2027-03-02', '10:00', 40, 'control');
-- m8 espera: CHECK
INSERT INTO turno (paciente, sillon, dia, hora, minutos, tipo) VALUES (14, 'S2', '2027-03-02', '10:00', 30, 'control');
-- m9 espera: CHECK
INSERT INTO turno (paciente, sillon, dia, hora, minutos, tipo) VALUES (14, 'S2', '2027-03-02', '10:00', NULL, 'control');
-- m10 espera: UNIQUE
INSERT INTO turno (paciente, sillon, dia, hora, minutos, tipo) VALUES (14, 'S1', '2027-03-02', '10:00', 20, 'control');
```

```text
v1   esperabas entra        pasó entra
v2   esperabas entra        pasó entra
v3   esperabas entra        pasó entra
m1   esperabas PRIMARY KEY  pasó PRIMARY KEY  UNIQUE constraint failed: sillon.codigo
m2   esperabas PRIMARY KEY  pasó NOT NULL     NOT NULL constraint failed: sillon.codigo
m3   esperabas NOT NULL     pasó NOT NULL     NOT NULL constraint failed: paciente.nombre
m4   esperabas CHECK        pasó CHECK        CHECK constraint failed: nombre <> ''
m5   esperabas UNIQUE       pasó UNIQUE       UNIQUE constraint failed: paciente.documento
m6   esperabas STRICT       pasó STRICT       cannot store TEXT value in INTEGER column paciente.nacimiento
m7   esperabas FOREIGN KEY  pasó FOREIGN KEY  FOREIGN KEY constraint failed
m8   esperabas CHECK        pasó CHECK        CHECK constraint failed: minutos IN (20, 40, 60)
m9   esperabas CHECK        pasó NOT NULL     NOT NULL constraint failed: turno.minutos
m10  esperabas UNIQUE       pasó UNIQUE       UNIQUE constraint failed: turno.sillon, turno.dia, turno.hora
Predicciones que coinciden: 11 de 13.
```

The two wrong predictions were left on purpose, because they’re the most common ones:

- **`m2`.** What stops it comes from the primary key, and the idea is right. But in a `STRICT` table the key has a `NOT NULL` inside, and that’s what the message names.
- **`m9`.** The `CHECK` never stops it: `NULL IN (20, 40, 60)` gives `NULL`. The `NOT NULL` stops it. If you hadn’t written it, the row would have gone in.

In `m1`, the message says `UNIQUE` and the program says `PRIMARY KEY`. The program looks at which columns make up that table’s key, which is what you have to do when you read the message in the console.

**Step 5.** Without `STRICT` on `sillon`, `m2` goes in: a text primary key in an ordinary table allows `NULL`. The other twelve turn out the same.

## 4. The same database, another connection

The first console:

```text
sqlite> PRAGMA foreign_keys;
0
sqlite> PRAGMA foreign_keys = ON;
sqlite> INSERT INTO turno (paciente, sillon, dia, hora, minutos, tipo) VALUES (99, 'S2', '2027-03-04', '10:00', 20, 'control');
Runtime error: FOREIGN KEY constraint failed (19)
sqlite> .quit
```

The second, without the 30-minute appointment, which still gives `CHECK constraint failed: minutos IN (20, 40, 60) (19)`:

```text
sqlite> PRAGMA foreign_keys;
0
sqlite> INSERT INTO turno (paciente, sillon, dia, hora, minutos, tipo) VALUES (99, 'S2', '2027-03-04', '10:00', 20, 'control');
sqlite> SELECT * FROM turno;
1|12|S1|2027-03-02|10:00|60|primera
2|13|S1|2027-03-02|11:00|20|control
3|99|S2|2027-03-04|10:00|20|control
sqlite> PRAGMA foreign_keys = ON;
sqlite> PRAGMA foreign_key_check;
turno|3|paciente|1
sqlite> DELETE FROM turno WHERE paciente = 99;
sqlite> PRAGMA foreign_key_check;
sqlite> .quit
```

Patient 99’s appointment goes in, and turning the keys on afterwards neither removes it nor warns about it: you have to look for it. The `CHECK` still stops rows, because it doesn’t have to be turned on.

**Step 6.** I’d ask them to turn the keys on every time they open the connection and, if `PRAGMA foreign_keys;` doesn’t answer 1, not to write. What would convince me is the page and the agent trying to enter, each along its own path, an appointment for a patient who doesn’t exist in a copy of the database, and seeing it fail. It failing in my console says nothing about them.

## 5. Four more rules

| Rule | What has to be looked at | Can it be done? |
| --- | --- | --- |
| A | Two values in the same row | Yes: `CHECK (tipo <> 'primera' OR minutos = 60)` |
| B | Whether that pair is already in another row | Yes: `UNIQUE (paciente, dia)` |
| C | The start **and the length** of the chair’s other appointments | No, with these columns |
| D | The paper document | No, with any column |

**A** is a promise with “if”: only a first visit that doesn’t last 60 breaks it. The condition says “it isn’t a first visit, or it lasts 60”.

**B** seems to ask for counting other rows, which is why it’s easy to rule out. But “no two have the same” is exactly what `UNIQUE` can do. In the middle of a treatment it may be a bad rule, if someone needs to come back in the afternoon. That’s a question for Elvira, not for the database.

**C** is the one these constraints don’t express. `UNIQUE` compares whether they’re equal, not whether they overlap. This row goes in:

```sql
-- m1 espera: entra
INSERT INTO turno (paciente, sillon, dia, hora, minutos, tipo) VALUES (14, 'S1', '2027-03-02', '10:20', 20, 'control');
```

```text
m1   esperabas entra        pasó entra           <- ENTRÓ
```

From 10:20 to 10:40 chair `S1` is taken by the 10:00 appointment, which lasts 60 minutes. The row meets the eight rules, A and B. If yours didn’t go in, look at which constraint stopped it: maybe the patient you chose already had an appointment that day and B stopped it.

Is there a way out? Yes, by changing the columns: if each row were a 20-minute block and not a whole appointment, `UNIQUE (sillon, dia, bloque)` would be enough (`bloque` is the block). It can also be checked in the program, taking care that two of them don’t enter at the same time, or with a *trigger*, code that the database runs on each change. All three are outside this class. PostgreSQL also has a constraint for cases like this, `EXCLUDE`: it’s in the bibliography.

**D** can’t be shown by any row. One with the wrong document is the same, to the database, as one with the right one.

**An answer for Elvira:** “The database doesn’t let anyone enter an appointment for a patient or a chair that doesn’t exist, with an odd length, or two that start together in the same chair. The part about patients and chairs depends on the page and the agent turning the keys on, and it has to be tested in each one. It doesn’t stop two appointments from overlapping if they start at different times: until we change the table, the page checks that before entering, and you look over the next day’s schedule. It doesn’t know whether the document is the right one either: it’s compared with the paper one at the first visit”.

**What would make me change my mind:** a row that breaks one of the eight rules and goes in with the keys on, or a good appointment that the database rejects.
