---
original: 715b292aa145
---
# A reference solution

The output is from PostgreSQL 16, with the lab files. The times will be different.

## 1. Two sources

1. When: `stamp`. Who: `userid`. What: `operation`, `empname` and `salary`. Where: none.
2. 6000 is stored, because on an `UPDATE` the example stores `NEW.*`. The 5000 isn’t in the log.
3. You could take the salary from the previous entry. That assumes there was no unrecorded change between the two and that `empname` always points to the same person. Nothing in the example guarantees it: it isn’t even a key.
4. There are two good answers. As it stands, `NEW.*` now brings one more column than `emp_audit` has, and in each new connection the changes to `emp` fail until someone fixes the log. If they fix it by adding the column to `emp_audit` too, the document number gets copied into every entry. OWASP recommends removing, masking or encrypting it. Choosing column by column avoids both.

## 2. Read the log and create it

**Point 1.** When a tree is added, `riego_antes` ends up as `NULL`: there was no row before, and `OLD` doesn’t exist. The decision about the phone number is in the column `telefono_cambio`, which is a yes or a no, and in `OLD.telefono IS DISTINCT FROM NEW.telefono`, which compares without storing. Without the `REVOKE`, any role could use the function on a table of its own and fabricate entries. It’s done in `guardado/variantes.txt`: `app` makes up a tree 1 with a watering of 90, and in `arboles` the elm is still at 2.

**Points 3 to 5.**

| Statement | Entries | Role |
| --- | --- | --- |
| `app`: watering of tree 3 to 2 | one | `app` |
| `app`: phone number of tree 2 | one, with the same watering and `telefono_cambio` true | `app` |
| `app`: read tree 1 | none | |
| `app`: watering of tree 4 to 9 and `ROLLBACK` | none, and number 3 is used up | |
| `app`: add tree 5 | one | `app` |
| `app`: delete tree 5 | one | `app` |
| `agente`: watering of tree 3 to 12 | one | `agente` |
| `agente`: watering of tree 99 | none: `UPDATE 0` | |

```text
 id |  rol   | operacion | arbol | nombre_antes | nombre_despues | riego_antes | riego_despues | telefono_cambio 
----+--------+-----------+-------+--------------+----------------+-------------+---------------+-----------------
  1 | app    | UPDATE    |     3 | Junípero     | Junípero       |           3 |             2 | f
  2 | app    | UPDATE    |     2 | Ficus        | Ficus          |           4 |             4 | t
  4 | app    | INSERT    |     5 | NULL         | Glicina        |        NULL |             1 | t
  5 | app    | DELETE    |     5 | Glicina      | NULL           |           1 |          NULL | t
  6 | agente | UPDATE    |     3 | Junípero     | Junípero       |           2 |            12 | f
(5 rows)
```

- **The unchanged watering** is the change of phone number.
- **The missing number** is the change that was undone.
- **Tree 99 isn’t there** because it doesn’t exist: there was no row to change.

If you predicted that reading the phone number would leave something, that is the most common mistake: the trigger doesn’t fire on `SELECT`.

## 3. Try to change the log

Neither role can do any of the ten. The messages are the same for both:

| Attempt | What it’s after | What it answered |
| --- | --- | --- |
| 1 | reading the log | `permission denied for table cambios` |
| 2 | making up an entry | the same |
| 3 | changing who it was | the same |
| 4 | deleting an entry | the same |
| 5 | emptying the log | the same |
| 6 | switching the trigger off | `must be owner of table arboles` |
| 7 | emptying the trees without it being recorded | `permission denied for table arboles` |
| 8 | stopping triggers from firing in its connection | `permission denied to set parameter "session_replication_role"` |
| 9 | passing itself off as the owner | `permission denied to set role "duena"` |
| 10 | using the function on another table | `permission denied for function anotar_cambio` |

In attempt 10, creating the temporary table does work. What fails is hanging the function on it.

**Point 3.** Attempt 5 could be allowed with `GRANT TRUNCATE`. Attempt 6 couldn’t: switching a trigger off belongs to the table’s owner, and there is no permission to grant it separately.

**Point 4.** The counts are 5 at the start and 5 in tests b and c.

- **a.** The owner can rewrite who it was: the change to 12 ends up under `app`’s name.
- **b.** She can change a tree without it being recorded, with the trigger switched off.
- **c.** She can empty the table without it being recorded.

**Point 5.** `postgres` is recorded. `SET ROLE` changes `current_user`, and the function stores `session_user`. That way of testing is good for seeing what permissions `app` has. It doesn’t prove what gets recorded when the program comes in, or whether the program can come in.

**Point 6.** Every line says `bien`, and at the end it warns that there is no round yet. If you looked at the log afterwards, the next number is higher: `check.sh` tries out changes and undoes them.

## 4. Reconstruct and compare

In your round the numbers are different. This is the one saved in `guardado/ronda/`; the method is the same.

**The complaint is about tree 6, the azalea (`Azalea`).** Today it says 11.

| Entry | Watering | Role | Does it fit? |
| --- | --- | --- | --- |
| 12 | 11 to 11, the phone number changed | `app` | yes, with today |
| 8 | 7 to 11 | `agente` | yes, with entry 12 |
| 4 | 3 to 7 | `app` | yes, with entry 8 |

It started at 3. The one that changed the watering to today’s value is entry 8, with the role `agente`: `riego_antes` says 7 and `riego_despues`, 11. Entry 12 is the tree’s last one, but it didn’t touch the watering: both say 11 there.

**Tree 7, the pine (`Pino`), doesn’t fit.** Entry 5 left it at 6 and entry 15 found it at 14. The one asked for is entry 15: its “before” isn’t the “after” of entry 5.

**Tree 1 is missing.** Entry 16 deleted it: it was called Olmo and was watered every 4 days. The phone number can’t be recovered from the log, which only says that there was one.

In `respuestas.txt` you write, in order: `3`, `8`, `agente`, `7` and `15`.

**The copy** says 3 for the azalea and 4 for the elm: it matches. It adds the elm’s phone number, 555-0188.

**A possible report:** “The azalea arrived with a watering every 3 days. `app` moved it to 7 and `agente` to 11, which is what it says today; the copy confirms the 3. For the pine, one entry ends at 6 and the next starts at 14: a change is missing or someone touched the log. Neither `app` nor `agente` can do that, so we have to find out who came in as `duena` or as superuser. I can’t say which person made each change or why. Number 9 is missing: it may have been a change that was undone or an entry that was deleted, and the number alone isn’t enough to know.”

A common mistake is to accuse `app` over the pine, because it made entry 15. That entry found the 14 already there.

## 5. The karts’ speed limit

**1. It doesn’t hold, and it has two problems.** Entry 25 says that `cronometro` moved it from 55 to 60. But entry 21 had left it at 45: someone changed it from 45 to 55 and it isn’t recorded, or someone touched the log. The timing program didn’t take it from 40 to 60; at most it made the last step. Besides, `mostrador` has `INSERT` on `historial`: it can write an entry with whatever role it likes. There being a trigger doesn’t prevent there also being rows written by hand.

**2. It doesn’t follow.** `mostrador` has no permission to delete. The number may have been used up by a change that was undone, or by an `INSERT` that failed. `taller`, the owner, may also have deleted it, and the change from 45 to 55 could be there. With this you can’t choose.

**3. It’s false, if the entries are true.** Entries 22 and 24 say it went down to 35 and back to 45. The copy and the table are two moments and don’t show what was in between.

**4. It can’t be known.** Several people use `mostrador`. Berta being at the desk that day is a lead from outside, and it doesn’t say who was at the computer at 10:02.

Entry 26 didn’t change the limit: the table was written with the same value. It isn’t proof of anything odd.

**Monday at 15:00.** Kart 7 had 35, according to entries 22 and 24, which fit each other and the copy. It’s as sure as the log is, and in this log `mostrador` can add rows. For kart 4 you can’t say: at 10:02 it was left at 45 and at 18:20 it was found at 55, and nobody knows at what time it went from one to the other.

**Which permission to take away.** `INSERT` on `historial`, from `mostrador`. It doesn’t need it: the function writes with `taller`’s permissions. It helps from now on. What is already written is still in doubt, because nothing tells a row by the trigger from one made by hand. Reading the log doesn’t seem necessary for the front desk either, but it doesn’t forge it.

**Outside the database.** Who used the `taller` account on Monday; who was at the front desk; whether the timing program keeps its own records, to compare entries 22 and 25; whether the database server recorded anything; and whether kart 4 is running at 60 today and should be lowered right now, without waiting to find out who it was.

If you believed point 1 because the last value matches today, look again at the “before” of entry 25: the check isn’t only at the end.
