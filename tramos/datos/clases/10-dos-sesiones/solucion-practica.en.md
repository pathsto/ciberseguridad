---
original: ee2c56fb6cee
---
# A reference solution

The answers come from the transcripts in `guardado/`, which the lab checks again with PostgreSQL 16 and 17. Your sentences can be different.

## 1. Follow “Read Committed Isolation Level”

1. The one in the first paragraph saying that two successive `SELECT`s “can see different data, even though they are within a single transaction”, if another transaction commits changes between the start of the first and the start of the second. Each one takes its own photo.
2. If the first one cancels, its changes don't count and the second goes on with the row it had found. If it commits, the second tries its operation on the row as changed; if the first deleted it, the second ignores it.
3. The `WHERE` condition, on the updated version of the row.
4. The updated version of the row, which also ends up reserved.

## 2 and 3. The thirteen steps

| Step | Window | What it answers | Waits? |
| --- | --- | --- | --- |
| 1 | A | `BEGIN` | no |
| 2 | A | 1 | no |
| 3 | B | `BEGIN` | no |
| 4 | B | 1 | no |
| 5 | A | `UPDATE 1` | no |
| 6 | A | 0 | no |
| 7 | B | 1: A's change isn't committed | no |
| 8 | A | `INSERT 0 1` | no |
| 9 | B | nothing yet | **yes** |
| 10 | A | `COMMIT`; that's when B gets `UPDATE 1` | no |
| 11 | B | -1 | no |
| 12 | B | `INSERT 0 1` | no |
| 13 | B | `COMMIT` | no |

`INSERT 0 1` means it added one row; the 0 is a number left over from old versions.

The ending:

```text
A> SELECT disponibles FROM equipos WHERE id = 1;
 disponibles
-------------
          -1
(1 row)
A> SELECT * FROM prestamos;
 equipo | persona
--------+---------
      1 | Ema
      1 | Ciro
(2 rows)
```

B decided with the 1 from step 4. It stopped being valid when A committed, in step 10. Its `UPDATE` waited, but had no condition on the amount: it subtracted anyway. Control count: -1 + 2 = 1. **It balances**, and even so there are two loans of one drill. What gives the failure away here is the negative number.

With `SET disponibles = 0`, the steps are the same and the ending changes:

```text
A> SELECT disponibles FROM equipos WHERE id = 1;
 disponibles
-------------
           0
(1 row)
A> SELECT * FROM prestamos;
 equipo | persona
--------+---------
      1 | Ema
      1 | Ciro
(2 rows)
```

Now both numbers look normal. The count gives 0 + 2 = 2, and there was only one drill: **it doesn't balance**. This failure is harder to notice, because `disponibles` says what you expect to see. You have to compare the two tables.

Both signals are needed: the count finds the subtraction that was lost, and the negative shows that something was lent that wasn't there.

## 4. The condition in the change

```sql
UPDATE equipos SET disponibles = disponibles - 1 WHERE id = 1 AND disponibles > 0;
```

`disponibles >= 1` works too. `disponibles = 1` doesn't: with three drills it wouldn't lend any.

With `UPDATE 1`, the loan is recorded and committed. With `UPDATE 0`, `ROLLBACK;` and say there are none left.

- **A commits.** B was waiting and answers `UPDATE 0`: when it checked the condition, it found 0. It cancels. One loan is left, Ema's. Count: 0 + 1 = 1.
- **A cancels.** B answers `UPDATE 1`: the row stayed at 1. It records Ciro and commits. There is a single loan here too.

The part of `3-condicion.txt` that matters:

```text
--- paso 6, ventana B
B*> UPDATE equipos SET disponibles = disponibles - 1 WHERE id = 1 AND disponibles > 0;
(no responde: queda esperando)
--- paso 7, ventana A
A*> INSERT INTO prestamos VALUES (1, 'Ema');
INSERT 0 1
--- paso 8, ventana A
A*> COMMIT;
COMMIT
--- paso 8, ventana B: ahora responde
UPDATE 0
--- paso 9, ventana B
B*> ROLLBACK;
ROLLBACK
```

## 5. Read and reserve

```sql
SELECT disponibles FROM equipos WHERE id = 1 FOR UPDATE;
```

B waits in its `SELECT`. When A commits, it gets 0, cancels and doesn't lend:

```text
--- paso 4, ventana B
B*> SELECT disponibles FROM equipos WHERE id = 1 FOR UPDATE;
(no responde: queda esperando)
--- paso 5, ventana A
A*> UPDATE equipos SET disponibles = disponibles - 1 WHERE id = 1;
UPDATE 1
--- paso 6, ventana A
A*> INSERT INTO prestamos VALUES (1, 'Ema');
INSERT 0 1
--- paso 7, ventana A
A*> COMMIT;
COMMIT
--- paso 7, ventana B: ahora responde
 disponibles
-------------
           0
(1 row)
--- paso 8, ventana B
B*> ROLLBACK;
ROLLBACK
```

**If only A reserves**, B reads with a plain `SELECT`, doesn't wait and sees 1. Then it waits in its `UPDATE`, which has no condition, and subtracts anyway: two loans and -1. The reservation protects if everyone who decides with that row uses it.

| | Condition in the `UPDATE` | `SELECT ... FOR UPDATE` |
| --- | --- | --- |
| Where B waits | when changing | when reading |
| What it looks at to know there are none | the number of rows changed: 0 | the number read: 0 |
| When it suits | the decision fits in a condition | you have to see the value before deciding |

`check.sh`, with both fixed, says that with two sessions at once nothing was lent too much or too little:

```text
bien  1-condicion.sql: con dos sesiones a la vez no se prestó de más ni de menos
bien  2-bloqueo.sql: con dos sesiones a la vez no se prestó de más ni de menos
```

That doesn't prove that every program using the database is right: it tested your two statements, with sessions that do the right thing after reading the answer.

## 6. Places for the cave

**Proposal 1: 4 people can end up signed up.** It's a single statement, but the number comes from counting other rows. An order that shows it: A runs its `INSERT` and doesn't commit; B runs its own, counts 2, because Ema's row isn't committed, and gets in without waiting; both commit. Each one added a different row, and no row made them go one at a time.

**Proposal 2: 4 people can end up signed up here too.** It's the most deceptive, because B **does wait**. A reserves Nora's and Iván's rows; B asks for the same ones and is left waiting. A signs Ema up and commits. B gets two rows, Nora and Iván, not three:

```text
--- paso 4, ventana B
B*> SELECT persona FROM anotados WHERE salida = 1 FOR UPDATE;
(no responde: queda esperando)
--- paso 5, ventana A
A*> INSERT INTO anotados VALUES (1, 'Ema');
INSERT 0 1
--- paso 6, ventana A
A*> COMMIT;
COMMIT
--- paso 6, ventana B: ahora responde
 persona
---------
 Nora
 Iván
(2 rows)
--- paso 7, ventana B
B*> INSERT INTO anotados VALUES (1, 'Ciro');
INSERT 0 1
```

Ema's row didn't exist for B when its statement started. `FOR UPDATE` brings up to date the rows B had found, and doesn't look for others. Both share a place, but what B reads there doesn't tell it that another person signed up.

**Proposal 3: it doesn't go over 3.** Both sessions reserve the same row, the trip's, and B waits at that step. When its turn comes, it counts with a **new** statement, which takes another photo and sees 3:

```text
--- paso 5, ventana B
B*> SELECT cupo FROM salidas WHERE id = 1 FOR UPDATE;
(no responde: queda esperando)
--- paso 6, ventana A
A*> INSERT INTO anotados VALUES (1, 'Ema');
INSERT 0 1
--- paso 7, ventana A
A*> COMMIT;
COMMIT
--- paso 7, ventana B: ahora responde
 cupo
------
    3
(1 row)
--- paso 8, ventana B
B*> SELECT count(*) FROM anotados WHERE salida = 1;
 count
-------
     3
(1 row)
--- paso 9, ventana B
B*> ROLLBACK;
ROLLBACK
```

I would choose 3. It works if every program that signs people up reserves the trip's row first, and if it counts after reserving, not before. Another correct way is to keep in `salidas` how many places are left and take them off with the condition in the `UPDATE`, as with the drill.

What decides isn't whether there is a single statement or whether someone waits. It's whether both sessions go through one same row **before** looking at the number they decide with.
