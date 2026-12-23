---
original: 542213617404
---

# To compare · Turn a spreadsheet with repeated data into a database that is not left half done

**Open it once your work is finished.** Parts 1 and 2 have rows and results to test yours with. The solution appears from part 3 on.

It is for validating your work without an agent. Also for checking what one answered you.

Your tables can be different. Adapt each test to your columns.

## 1. Your tables

**Back to the spreadsheet.** Your query gives 10 rows. Against the spreadsheet there is one difference in each direction, and it is on purpose: Pampa, on the afternoon of 2027-08-02, had 555-0247 and now comes out with 555-0288, which is the cell phone from the most recent day.

**The Arce change** touches one row only and can be seen in four, rows 1, 2, 6 and 10. If you had to touch two or more, that cell phone is in more than one place.

**One place for each fact.** Answer with your tables in front of you. How many rows have to be corrected if you change…

- a family’s cell phone or its prepaid walks;
- a dog’s family;
- a walker’s cell phone;
- the park of an outing that is already loaded?

The answer is one for all of them. If you kept the park next to each signed-up dog, or beside the walker’s name, review that: in these ten rows Omar always goes to Norte, and no rule says it has to stay that way.

**Objective 1 is “achieved”** if all of that is true and if you can load Vera with no outings and a family with no dogs.

**Bad rows.** Try each one on a freshly built copy, with `PRAGMA foreign_keys = ON`. They all have to give an error.

| Rule | Row |
| --- | --- |
| 1 | Another Arce family |
| 1 | A family with −1 prepaid walks · with the text `'dos'` (two) · with `1.5` · with `NULL` |
| 2 | Another dog with tag 71 |
| 2 and 6 | A dog from a family that does not exist · a dog with `NULL` as its family |
| 3 | Another Julia · a walker with `NULL` as the cell phone |
| 4 | An outing on the shift `'noche'` (night) · another of Julia’s on the morning of 2027-08-02, to the park Río · one of a walker who does not exist |
| 4 and 6 | An outing with `NULL` as the shift, the day or the park |
| 5 | Tag 71 again on Julia’s outing on the morning of 2027-08-02 · tag 99 on that outing · tag 71 on an outing that does not exist |

**Good rows.** They all have to get in, in this order:

| Row | Rule that allows it |
| --- | --- |
| Vera, 555-0303, with no outings | 3 |
| Echagüe family, with no cell phone and 5 prepaid walks | 1 and 6 |
| Funes family, with 0 prepaid walks and cell phone 555-0223, the same as Bordón | 1 |
| Tag 91, a third Milo, of the Echagüe family | 2 |
| Vera’s outing on the morning of 2027-08-02, to Norte | 4 |
| Tag 91 on that outing | 5 |

**If something does not match,** look for it here:

| What happened | Why |
| --- | --- |
| `'dos'` got in | In a table without `STRICT`, SQLite stores the text. And `CHECK (a_favor >= 0)` lets it through, because for SQLite a text is greater than any number |
| A `NULL` shift got in | `CHECK` stops only what is false. With `NULL`, the condition is unknown: `NOT NULL` is missing |
| A dog from a family that does not exist got in | Foreign keys were not turned on in that connection |
| Julia’s second outing got in | The outing has a number of its own and nobody said that walker, day and shift are not repeated together |
| Tag 71 got in twice | The list of sign-ups has no key on outing and dog |
| Vera did not get in | Walkers are kept only inside the outings |
| The third Milo, or Funes, did not get in | There is a `UNIQUE` that no rule asks for |
| Vera’s outing did not get in | The day, the shift and the park were made the key |

**Objective 2 is “achieved”** if the bad ones gave an error and the good ones got in, and if your own tests cover rules 1 to 6.

## 2. Your program

Start each case with the freshly built database: 10 sign-ups and Arce 4, Bordón 1, Cueto 2, Dávila 0.

| Case | Sign-ups | Arce | Bordón | Cueto | Dávila | Why |
| --- | --- | --- | --- | --- | --- | --- |
| a | 11 | 3 | 1 | 2 | 0 | It was signed up and deducted |
| b | 10 | 4 | 1 | 2 | 0 | Dávila has no prepaid walks |
| c | 10 | 4 | 1 | 2 | 0 | Milo, Arce’s dog, was already on that outing |
| d | 10 | 4 | 1 | 2 | 0 | There is no tag 99 |
| e | 10 | 4 | 1 | 2 | 0 | That outing does not exist |
| f | 10 | 4 | 1 | 2 | 0 | The cut came before the `COMMIT` |

In b, c, d and e the program also says that it did not sign up the dog.

- **11 sign-ups and Dávila at 0 in case b:** the program reported the error and then ran `COMMIT`.
- **Arce at 3 and 10 sign-ups in c or e:** the same, with the changes in the other order.
- **11 sign-ups in d and nobody lost a walk:** the program did not turn on foreign keys and did not notice that the deduction changed zero rows.
- **11 sign-ups and Bordón at 1 in f:** there is no transaction holding the two changes together.

**Objective 3 is “achieved”** if all six cases match.

## 3. A solution

`base.sql`:

```sql
PRAGMA foreign_keys = ON;
CREATE TABLE familias (
  familia TEXT PRIMARY KEY,
  celular TEXT,
  a_favor INTEGER NOT NULL CHECK (a_favor >= 0)
) STRICT;
CREATE TABLE perros (
  chapa INT PRIMARY KEY,
  nombre TEXT NOT NULL,
  familia TEXT NOT NULL REFERENCES familias (familia)
) STRICT;
CREATE TABLE paseadores (
  paseador TEXT PRIMARY KEY,
  celular TEXT NOT NULL
) STRICT;
CREATE TABLE salidas (
  dia TEXT NOT NULL,
  turno TEXT NOT NULL CHECK (turno IN ('mañana', 'tarde')),
  paseador TEXT NOT NULL REFERENCES paseadores (paseador),
  plaza TEXT NOT NULL,
  PRIMARY KEY (dia, turno, paseador)
) STRICT;
CREATE TABLE anotados (
  dia TEXT NOT NULL,
  turno TEXT NOT NULL,
  paseador TEXT NOT NULL,
  chapa INTEGER NOT NULL REFERENCES perros (chapa),
  PRIMARY KEY (dia, turno, paseador, chapa),
  FOREIGN KEY (dia, turno, paseador) REFERENCES salidas (dia, turno, paseador)
) STRICT;

INSERT INTO familias
SELECT DISTINCT familia, cel_familia, a_favor FROM planilla
WHERE familia <> 'Dávila' OR dia = '2027-08-03';
INSERT INTO perros SELECT DISTINCT chapa, perro, familia FROM planilla;
INSERT INTO paseadores SELECT DISTINCT paseador, cel_paseador FROM planilla;
INSERT INTO salidas SELECT DISTINCT dia, turno, paseador, plaza FROM planilla;
INSERT INTO anotados SELECT dia, turno, paseador, chapa FROM planilla;
```

The key of each table comes from a rule: the family, from 1; the tag, from 2; the walker, from 3; the day, the shift and the walker together, from 4; and those three with the tag, from 5. The tag is `INT` and not `INTEGER` on purpose: with `INTEGER PRIMARY KEY`, if the number is missing, SQLite makes one up.

The query from part 2:

```sql
SELECT a.dia, a.turno, a.paseador, q.celular AS cel_paseador, s.plaza,
       a.chapa, p.nombre AS perro, p.familia, f.celular AS cel_familia, f.a_favor
FROM anotados AS a
JOIN salidas AS s ON s.dia = a.dia AND s.turno = a.turno AND s.paseador = a.paseador
JOIN paseadores AS q ON q.paseador = a.paseador
JOIN perros AS p ON p.chapa = a.chapa
JOIN familias AS f ON f.familia = p.familia;
```

`anotar.py`:

```python
import os
import sqlite3
import sys

dia, turno, paseador = sys.argv[1:4]
chapa = int(sys.argv[4])
con = sqlite3.connect("paseos.db", isolation_level=None)
con.execute("PRAGMA foreign_keys = ON")
con.execute("BEGIN")
try:
    con.execute("INSERT INTO anotados VALUES (?, ?, ?, ?)", (dia, turno, paseador, chapa))
    if "--cortar" in sys.argv:
        os._exit(9)
    cambio = con.execute(
        "UPDATE familias SET a_favor = a_favor - 1 "
        "WHERE familia = (SELECT familia FROM perros WHERE chapa = ?)", (chapa,))
    if cambio.rowcount != 1:
        raise ValueError("no walk was deducted")
    con.execute("COMMIT")
    print("Signed up.")
except (sqlite3.Error, ValueError) as error:
    con.execute("ROLLBACK")
    print("Nothing was signed up:", error)
    sys.exit(1)
```

`--cortar` (cut) is there only for case f. The program looks at two things before the `COMMIT`: that no statement gave an error and that the deduction changed one row.

**Another way.** A `salidas` table with a number of its own and `UNIQUE (dia, turno, paseador)`, and the sign-ups with that number and the tag. It follows the same rules. If yours is different from both and passes parts 1 and 2, it is valid.

## 4. What comes next

- **All three objectives “achieved”:** the challenge is complete. Keep your files.
- **Any “not yet”:** fix it and repeat the part it belongs to. If you needed to copy the solution, close it and write it again another day, without looking.
- **If an agent told you something else,** run its row or its request on a copy of your database. What the database answers and what the rule says are what count.

> **Source:** the case, the data, the tables and the program are our own. That a text is greater than any number when they are compared, from §4.1 of [Datatypes In SQLite](https://www.sqlite.org/datatype3.html), by the SQLite project, in the public domain.
