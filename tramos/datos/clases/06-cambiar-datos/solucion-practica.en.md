---
original: 174eeeaa495c
---
# Solution: five requests on a copy

The output is from SQLite 3.51.0. Almost every request has more than one correct condition. What has to match is the rows.

## 1. What the documentation says

1. “all rows in the table are modified” and “all records in the table are deleted”. All of them, in both cases.
2. No. “It is not an error”: it touches zero rows.
3. It leaves it. “Rows for which the expression is false or NULL are retained.” It deletes only where the condition is true.
4. In `INSERT` and `UPDATE`, the ones from after (“after the change has been applied”). In `DELETE`, the ones from before (“before the delete occurs”).
5. In any order: “arbitrary order”. That’s why you compare the `id`s and not the position.
6. The ones caused by foreign keys or triggers, which are rules of the database itself.

With `RETURNING *` you can rebuild a row removed with `DELETE`. From an `UPDATE`, you can’t: the earlier value doesn’t come out.

## 2 and 3. The five requests

| Request | `SELECT` | `RETURNING` | `despues` | `antes` | Rows |
| --- | --- | --- | --- | --- | --- |
| 1 | 0 | 1 | 1 | 0 | 17 comes in |
| 2 | 4 | 4 | 4 | 3 | 5, 6, 7 and 10 |
| 3 | 1 | 1 | 5 | 4 | 8 |
| 4 | 5 | 5 | 9 | 8 | 1, 2, 4, 16 and 17 |
| 5 | 3 | 3 | 9 | 11 | 11, 14 and 15 |

```sql
SELECT * FROM titeres WHERE nombre = 'Lechuza' AND obra = 'Faroles';
INSERT INTO titeres (nombre, obra, tecnica, caja, estado)
VALUES ('Lechuza', 'Faroles', 'varilla', 3, 'a reparar') RETURNING *;

UPDATE titeres SET caja = 7 WHERE obra = 'Luna' AND estado = 'listo' RETURNING *;

UPDATE titeres SET estado = 'listo' WHERE nombre = 'Bruno' AND estado = 'a reparar' RETURNING *;

UPDATE titeres SET caja = 2
WHERE obra = 'Faroles' AND (tecnica = 'guante' OR tecnica = 'varilla') RETURNING *;

DELETE FROM titeres WHERE obra = 'Circo' AND estado <> 'prestado' RETURNING *;
```

**Request 2.** `RETURNING` gives four and the comparison shows three changed, plus Lechuza from request 1:

```text
cuando   id  nombre   obra     tecnica  caja  estado
-------  --  -------  -------  -------  ----  ---------
antes    5   Marea    Luna     varilla  4     listo
despues  5   Marea    Luna     varilla  7     listo
antes    6   Sapo     Luna     guante   4     listo
despues  6   Sapo     Luna     guante   7     listo
antes    10  Grillo   Luna     varilla  4     listo
despues  10  Grillo   Luna     varilla  7     listo
despues  17  Lechuza  Faroles  varilla  3     a reparar
```

Pocera, 7, is missing. It was already in box 7: the statement touched it and it stayed the same. There’s nothing to fix.

**Request 3.** There are two Brunos. The `SELECT` by name alone shows 1 and 8, and the one to be repaired is 8, from Luna. `WHERE id = 8` is fine too, if you got there by looking at both rows. With just `nombre = 'Bruno'`, `RETURNING` gives back two and the comparison shows one, because the other was already ready. The result ends up right **by chance**: if the Bruno from Faroles had been on loan, that piece of data would have been lost. `check.sh` looks at how the row ended up, and in this request what gives the problem away is your counts.

The Bruno from Luna is now ready and still in box 5. That isn’t a mistake: request 2 was about what was ready **at that moment**. If you do 3 before 2, he ends up in box 7. That’s why the order matters.

**Request 4.** Without parentheses, `obra = 'Faroles' AND tecnica = 'guante' OR tecnica = 'varilla'` shows **ten** rows. SQLite resolves `AND` before `OR`, so all the rod puppets get in, from any show. The `SELECT` shows it before it does any harm. Among the five correct ones is Lechuza, which came in with request 1: in the comparison it appears only as `despues`, now in box 2, because it doesn’t exist in the original.

**Request 5.** Two are left from Circo: Leona, 12, on loan, and Trapecista, 13, with no state. `estado <> 'prestado'` gives “not known” when the state is NULL, and `DELETE` deletes only where the condition is true. Here that matches what the note asked for. The notice: “I didn’t remove Trapecista: nobody wrote down whether it’s on loan. Can you confirm?” If the `SELECT` for all of Circo gave you five and the one with the condition three, with one on loan, one row is left to explain: that’s where it shows.

**Control:** 16 + 9 − 11 = 14 rows. It works because each row has its `id` and no two are the same.

**What it doesn’t show:** that the boxes are really like that. The database says what someone wrote down.

## 4. Without WHERE

`RETURNING` gives back **16** rows and the comparison shows **15** `antes` and **15** `despues`. The missing one is Pocera, which was already in 7.

In that copy, Nube’s box says 7, and so does `RETURNING`. The 5 is only in `original.db`.

One possible sentence: “Before pressing Enter, this would have been stopped by building the `UPDATE` with the `WHERE` copied from a `SELECT` that showed the request’s four rows, and rereading it before the `;`”. If the `SELECT` was missing its `WHERE` too, what would have stopped it is seeing 16 rows where the request was about four. A well-made `SELECT` isn’t enough if the `UPDATE` is then written from memory: they are two statements and nothing ties them together. `RETURNING` isn’t a valid answer: it arrives when the change has already been made.

## 5. The museum’s report

The comparison gives six different radios: 4, 5, 6, 7, 9 and 12.

```text
cuando   id  tipo      sala  estado
-------  --  --------  ----  -----------
antes    4   mesa      3     en taller
despues  4   mesa      2     funciona
antes    5   portatil  3     funciona
despues  5   portatil  2     funciona
antes    6   pie       3     funciona
despues  6   pie       2     funciona
antes    7   auto      3     en taller
despues  7   auto      2     funciona
antes    9   portatil  1     en taller
despues  9   portatil  1     funciona
antes    12  mesa      4     funciona
despues  12  mesa      4     no funciona
```

1. **The change is right and the conclusion isn’t.** The two numbers, 2 and 1, answer different questions. 11 was already set to `no funciona`: it was touched and stayed the same. None is missing. Running it again would do no harm, but there’s no need.
2. **It’s wrong, even though 3 equals 3.** The request names 3, 4 and 7. The ones listed as in the workshop were 4, 7 and **9**. 9 ended up as working and nobody said so. 3 is still `no funciona`, because nobody had written down that it was in the workshop. Quantities were compared, not rows.
3. **It’s wrong, and the 7 was the warning.** The second `UPDATE` had to touch four. It touched seven because the three from room 2 had already moved to room 3. The `SELECT` from the start was true when it was run and stopped being true with the first `UPDATE`. All seven ended up in room 2, and room 3 empty.

**The ones that ended up wrong** are 1, 2, 3 and 9. Of those, 1, 2 and 3 **don’t appear** in the comparison: the first two went and came back, and 3’s state wasn’t changed. The comparison shows what changed. What had to change and didn’t has to be looked for with the request in hand.

**The correction**, with its `SELECT` before each one:

```sql
UPDATE radios SET estado = 'no funciona' WHERE sala = 4 RETURNING *;             -- 2: 11 and 12
UPDATE radios SET estado = 'funciona'
WHERE id = 3 OR id = 4 OR id = 7 RETURNING *;                                    -- 3
UPDATE radios SET sala = 99 WHERE sala = 2 RETURNING *;                          -- 3: 1, 2 and 3
UPDATE radios SET sala = 2 WHERE sala = 3 RETURNING *;                           -- 4: 4, 5, 6 and 7
UPDATE radios SET sala = 3 WHERE sala = 99 RETURNING *;                          -- 3: 1, 2 and 3
```

Room 99 doesn’t exist: it’s a free spot so that the two don’t mix. Before using it you have to check that nobody else does. Noting down the `id`s of each room before starting and changing by `id` works too.

**What can’t be known:** whether 9 really is still in the workshop, whether 3 was there, who made the mistake when recording it and whether the radios were moved in the rooms.

> **Source:** the quotes, from [UPDATE](https://www.sqlite.org/lang_update.html), [DELETE](https://www.sqlite.org/lang_delete.html) and [RETURNING](https://www.sqlite.org/lang_returning.html); that `AND` is resolved before `OR`, from the operator table in [SQL Language Expressions](https://www.sqlite.org/lang_expr.html). All by the SQLite project, in the [public domain](https://www.sqlite.org/copyright.html). The cases and the output are our own.
