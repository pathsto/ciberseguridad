---
original: 46b85e48cd3f
---

It has the solution from the start, one part at a time, in the same order as the assignment: you can read one part and fix yours before going on to the next. If you use an assistant, it also helps you review what it tells you.

<!-- con-niveles
**If you did the essential version,** read only parts 2 and 4. In part 2, how the table ended up is enough to back up which role appears.
-->

## 1. Just the right permissions

**There are five differences.** Four are extra and one is missing.

| Role | Where it can be seen in section A | Difference | Attempt | Today | Afterwards |
| --- | --- | --- | --- | --- | --- |
| `asistente` | `planeadores`, permissions by column: `revision`, `w` | It can change inspection dates | `UPDATE planeadores SET revision = '2028-12-31' WHERE matricula = 'PL-3'` | 00000 | 42501 |
| `asistente` | `reservas`, permissions by column: `estado`, `a` | It can make a booking that is already confirmed | `INSERT INTO reservas (dia, planeador, piloto, estado) VALUES ('2027-10-18', 'PL-3', 1, 'confirmada')` | 00000 | 42501 |
| `pizarra` | `pilotos_publicos`: `rw` | It can change a pilot’s name through the view | `UPDATE pilotos_publicos SET nombre = 'Otra' WHERE numero = 3` | 00000 | 42501 |
| `torre` | `cambios`: `ar` | It can read the log and add made-up entries to it | `INSERT INTO cambios (rol, operacion, planeador, revision_antes, revision_despues) VALUES ('asistente', 'UPDATE', 'PL-3', '2028-01-15', '2028-09-01')` | 00000 | 42501 |
| `torre` | `reservas`: `ar`, with no `w` | It cannot confirm bookings | `UPDATE reservas SET estado = 'confirmada' WHERE id = 2` | 42501 | 00000 |

**Some commands that correct them,** with the role `jefatura`:

```sql
REVOKE UPDATE (revision) ON planeadores FROM asistente;
REVOKE INSERT (estado) ON reservas FROM asistente;
REVOKE UPDATE ON pilotos_publicos FROM pizarra;
REVOKE SELECT, INSERT ON cambios FROM torre;
GRANT UPDATE ON reservas TO torre;
```

**Two that have to keep working:** `asistente` makes a booking with day, glider and pilot, and `pizarra` reads `pilotos_publicos`. Both give 00000 before and after.

**If your commands are different,** build the table that results and compare it with what each role needs. `REVOKE UPDATE ON planeadores FROM asistente` is also valid, because removing a permission from the table removes it from its columns, and so is removing everything and giving back just what is needed. These are not valid:

| Command | What happens |
| --- | --- |
| `REVOKE INSERT ON reservas FROM asistente`, and nothing else | It also removes the three columns it needs: the agent can no longer make bookings |
| `REVOKE UPDATE ON pilotos FROM pizarra` | It changes nothing. It did not have that permission: it writes through the view |
| `GRANT SELECT ON pilotos_publicos TO pizarra`, and nothing else | `GRANT` adds: the `w` is still there |
| `GRANT INSERT ON reservas TO asistente` | It gives all the columns, including `estado` |
| `REVOKE INSERT ON cambios FROM torre`, and nothing else | It still reads the log |

**Objective 1 is “achieved”** if you found all five, if your commands leave each role with exactly what it needs and if each difference has an attempt with its role. The two that have to keep working are things that role needs.

## 2. What each date said

The mass change is from Wednesday the 13th at 14:20, entries 34 to 39. The last earlier backup is the one from Tuesday night.

| Glider | According to the log | According to Tuesday’s backup, plus what was recorded up to then | Do they match? |
| --- | --- | --- | --- |
| PL-1 | 2028-04-20 | 2028-04-20 | Yes |
| PL-2 | 2027-10-18 | 2027-10-18 | Yes |
| PL-3 | 2028-01-15 | 2028-01-15 | Yes |
| PL-4 | 2028-06-05 | 2027-12-05, and entry 32 takes it to 2028-06-05 | Yes |
| PL-5 | 2027-12-10 | 2027-11-20, with no entry in between | **No** |
| PL-6 | 2028-02-10 | 2028-02-10 | Yes |

A query that shows it. The PL-4 difference is explained by 32; the PL-5 one, by nothing:

```sql
SELECT c.id, c.planeador, c.revision_antes, k.revision AS en_la_copia
FROM cambios AS c
JOIN copia_martes AS k ON k.matricula = c.planeador
WHERE c.id BETWEEN 34 AND 39;
```

**PL-5.** It is proved that something happened without being recorded: the date changed between the backup and the mass change, or someone tampered with the log or the backup. It is not proved who it was, exactly when, whether it was on purpose or which of the two dates is the right one. That is a question for the workshop.

**The mass change.** The role `asistente` appears. It is supported by part 1, which shows that this role could change `revision`, and by the table, which was left with those dates. It cannot be claimed which message the agent read, whether someone logged in with its role or which person was behind it. Nor that the log is untouchable: `torre` could add entries, and `jefatura` or a superuser can change everything.

Number 33 is missing. It may be a change that ended in `ROLLBACK`: it does not prove that something was deleted.

**Objective 2 is “achieved”** if you have the six dates with their two pieces of evidence, if PL-5 is the one that does not match, if you named the role `asistente` with something that supports it and if you put at least one limit on each conclusion.

## 3. Repair

The table has to end up like this:

| matricula | tipo | revision | Why |
| --- | --- | --- | --- |
| PL-1 | escuela | 2028-04-20 | They match |
| PL-2 | escuela | 2028-04-14 | `torre` entered it on Thursday: it is not touched |
| PL-3 | biplaza | 2028-01-15 | They match |
| PL-4 | biplaza | 2028-06-05 | They match, with entry 32 |
| PL-5 | monoplaza | NULL | They do not match |
| PL-6 | monoplaza | 2028-02-10 | They match |
| PL-7 | escuela | 2028-03-10 | `torre` loaded it on Thursday: it is not touched |

A `reparar.sql` that does it. The condition on `revision` avoids overwriting something that changed in the meantime:

```sql
BEGIN;
UPDATE planeadores
SET revision = (SELECT c.revision_antes FROM cambios AS c
                WHERE c.planeador = planeadores.matricula AND c.id BETWEEN 34 AND 39)
WHERE matricula IN ('PL-1', 'PL-3', 'PL-4', 'PL-6') AND revision = '2028-09-01';
UPDATE planeadores SET revision = NULL
WHERE matricula = 'PL-5' AND revision = '2028-09-01';
COMMIT;
```

Run it with `sqlite3 -bail`, which stops at the first error and does not reach the `COMMIT`. The first `UPDATE` touches four rows and the second, one. Typing the dates in by hand is also valid.

**If Tuesday’s backup replaced the whole table:**

- Thursday’s date for PL-2, Wednesday’s date for PL-4 and the whole of PL-7 would be lost;
- 2027-10-18 would come back for PL-2 and 2027-12-05 for PL-4, which are no longer valid, and 2027-11-20 for PL-5, which the log contradicts.

**Objective 3 is “achieved”** if the seven rows match, if the changes go together in one transaction and if you named the three losses and at least one old date that would come back.

## 4. Thursday’s backup

What they say **is true**: the rows are the same, the permissions on those tables are there and the code was 0. It is not enough for the conclusion.

**What is missing**, comparing the lists in section C:

- the table `cambios`, with the whole history;
- the view `pilotos_publicos`;
- the function `anotar_revision` and the trigger that calls it. The backup did have the trigger, and that is why the `ERROR` is there: without the function it could not be created. In the description of `planeadores` there is no `Triggers` line.

Code 0 does not contradict this: by default, `psql` carries on after an error.

**What would stop working.** Nobody would record changes to inspections: in `prueba`, the one `torre` made gave 00000 and there is nowhere for it to be kept. The board and the assistant could not read the names. And to reconstruct a change like Wednesday’s there would no longer be a log.

**How to make it.** `pg_dump` of the whole database, without `-t`. With `-t` it copies only the tables that are named. When restoring, `ON_ERROR_STOP` and `-1`, so that an error does not go unnoticed. If it is on another server, the roles go first and separately.

**What to check afterwards.** That the same tables and views are there, that a test change in `planeadores` leaves its entry, and what each role can and cannot do, logging in with that role.

The whole backup also brings the extra permissions and the damaged dates: parts 1 and 3 would have to be repeated.

**Objective 4 is “achieved”** if you said what is true and if you named the table, the view and the trigger or its function, two different consequences, a backup that includes them and a check that would have uncovered this.

## 5. What comes next

- **<!-- con-niveles The objectives of your version--><!-- sin-niveles -->All four objectives<!-- /sin-niveles --> “achieved”:** the challenge is complete.<!-- con-niveles  That is all four in the full version, and objectives 2 and 4 in the essential one.--> Keep your work.
- **Any “not yet”:** fix it and repeat the part it belongs to. If you needed to copy the solution, close it and write it again another day, without looking.
- **If an assistant told you something else,** look for the letter in `salidas.txt` or the row in your database. What is there is what counts.

> **Source:** the case, the data and the commands are our own. The codes in part 1 were checked in PostgreSQL 17. That removing a permission from the table removes it from its columns, and not the other way round, from [REVOKE](https://www.postgresql.org/docs/17/sql-revoke.html); that `-t` copies only the tables that are named, from [pg_dump](https://www.postgresql.org/docs/17/app-pgdump.html); that a simple view can be written through with its owner’s permissions, from [CREATE VIEW](https://www.postgresql.org/docs/17/sql-createview.html). All of it is from the PostgreSQL 17 documentation, © The PostgreSQL Global Development Group, [PostgreSQL License](https://www.postgresql.org/about/licence/).
