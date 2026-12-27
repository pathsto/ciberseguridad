---
original: b2bdf494fc8c
---
# A reference solution

The SQLite part was run with shell versions 3.51.0 and 3.45.1. The PostgreSQL part, with version 16.16 on Ubuntu, with the commands in `postgres/salidas.txt`. **It wasn't run on Debian 13**, which ships PostgreSQL 17: there, the owner's list of permissions also shows an `m`.

## 1. Reading how a copy gets ruined

1. One part from before the transaction and another from after.
2. `sqlite3_rsync`, `VACUUM INTO` and the backup API. Simply copying the file is safe if no transaction is in progress while it's copied.
3. If the last write failed, for example because of a power cut: then the neighbouring file has what's needed to go back to a good state.
4. “Copying a database file without also copying its journal”.

## 2. Three moments of a write

| Copy | Rounds it gave | Did it exist for the database? |
| --- | --- | --- |
| Moment 1, `cp` | 600 in 7 | Yes, it's the previous state |
| Moment 1, `VACUUM INTO` | 600 in 7 | Yes |
| Moment 2, `cp` | 265 in 7 and 335 in 8 | **No** |
| Moment 2, `VACUUM INTO` | There's no copy: `database is locked` | — |
| Moment 3, `cp` | 600 in 8 | Yes |

The split at moment 2 may give you other numbers. What matters is that both rounds appear.

At moment 2 there's a new file, `orquideario.db-journal`: it's what SQLite would use to go back. `trabajo/copia-2.db` isn't created.

This is the output of `mirar.sql` on `cp-2.db`:

```text
ok
plantas|600
floraciones|40
ronda|7|265
ronda|8|335
```

- **What looks normal:** the first three lines. The structure is fine and no row is missing. The two rounds give it away, and only to someone who knows the house rule: a round fertilises every plant in one transaction.
- **`cp-1.db` doesn't prove that `cp` works.** At moment 1 the changes were still in the program's memory. Whoever copies didn't choose that moment and has no way of knowing which one they're in.
- **The script that uses `cp` if `VACUUM INTO` fails** makes a plain copy precisely when the database warned that it's writing. It should wait, try again and, if it can't, warn that there's no backup.

## 3. Restoring and counting what's missing

1. The original is `-rw-------` and the copy was born `-rw-r--r--`, if your `umask` is the usual one, 022. The other accounts on the machine that can get to the folder read the copy, and not the original. With `umask 077` it's born closed.
2. Because `copia-1.db` is finished and nobody is writing to it. It's the condition in §1.2.
3. Both rows are rejected: the rules travelled.

   ```text
   Error: stepping, CHECK constraint failed: sala IN ('norte', 'sur') (19)
   Error: stepping, FOREIGN KEY constraint failed (19)
   ```

   If the second one went in, the `PRAGMA` was missing in that same connection. Delete it with `DELETE FROM floraciones WHERE id = 70;`.
4. The plants went from 600 to 601, and from round 7 to 8. There are 40 flowerings in both. You **can't** claim that table didn't change: an equal total can hide one row fewer and another one extra.
5. In flowerings:

   ```text
   12d11
   < 12|156|2026-09-12
   40a40
   > 41|601|2026-10-03
   ```

   If `restaurada.db` replaced the original:
   - round 8 of the 600 plants, plant 601 and its flowering 41 would be lost;
   - flowering 12, which someone had deleted, **would come back**.
6. Three lines starting with `bien`.

## 4. The cider house

| File | `integrity_check` | Total litres | Different varieties | Measurements |
| --- | --- | --- | --- | --- |
| `lunes.db` | `ok` | 6000 | 3 | 40 |
| `martes.db` | `ok` | 5200 | 3 | 46 |
| `miercoles.db` | `ok` | 6000 | 1 | 49 |
| `hoy.db` | `ok` | 6000 | 1 | 52 |

The total comes from adding the litres in `tanques` and those in `barricas`.

- **`miercoles.db`** is the newest and adds up perfectly. It's no use for recovering the varieties: it was made after the mistake and has it inside. It's a good copy of a wrong database.
- **`martes.db`** is a mixture. Exactly 800 litres are missing: tank 1 had already handed them over and barrels 1 to 8 are still at 0. It can't be restored whole. Its variety column matches Monday's, but you only know that once you compare it with a consistent copy.
- **`lunes.db`** adds up to 6000, has the three varieties and is from before the mistake. **It's the one I'd restore**, into a new database and without touching `hoy.db`.

**If it replaced `hoy.db` entirely**, the twelve measurements from 41 to 52 and the move of the 800 litres would be lost: the database would say they're still in tank 1.

**A repair that loses less:** the mistake touched only the `manzana` column of `barricas`. With the program closed, so that nothing comes in meanwhile, make a copy of `hoy.db` with `VACUUM INTO` and, in that copy, put back the variety of each barrel according to `lunes.db`, by its `id`. Then check that there are three varieties, 6000 litres and 52 measurements, and only then put it into use. Restoring and entering what's missing again by hand is also valid if you say how much there is to enter.

**What remains unproven:** whether someone correctly changed the variety of another barrel between Monday night and Wednesday at 10:00, and what the correction for barrel 14 was. That isn't in any copy: you have to ask.

## 5. Two practice servers

1. The roles that own something or were given permissions. If they aren't there, the objects don't get back their owner or their permissions.
2. It carries on. With `ON_ERROR_STOP` it stops at the first error and exits with 3, but what had already gone in stays. With `-1` everything goes in one transaction: if something fails, nothing is left.
3. The roles and the *tablespaces* (where the server keeps each thing), which belong to the whole server, and all the databases.
4. The permissions:

| Role | `plantas` | `floraciones` |
| --- | --- | --- |
| `orq_duenio` | All, as the owner | All, as the owner |
| `orq_app` | read, add, modify | read, add, delete |
| `orq_lectura` | read | nothing |

5. Nothing: `taller` has `UPDATE` on the whole table, so it still changes prices.
6. The whole table, because the line with no name gives it to every role. The view too.
7. Marking a repair as ready breaks: `WHERE id = 7` needs to read `id`, and gives `42501`. It also stops reading. Adding repairs still works.
8. The statements:

   ```sql
   REVOKE SELECT ON arreglos FROM reparto, PUBLIC;
   REVOKE INSERT, UPDATE ON arreglos FROM taller;
   GRANT INSERT (id, prenda, precio), UPDATE (listo) ON arreglos TO taller;
   ```

   `taller` keeps `SELECT`. If you left it `INSERT` on the whole table, it can add a repair already marked ready.

   Another way that leaves the same permissions is fine. For example, taking everything away from `taller` with `REVOKE ALL` and giving it `SELECT` again along with the column permissions. The first statement is still needed.
9. For example:

   | Role | Attempt | Code |
   | --- | --- | --- |
   | `taller` | `UPDATE arreglos SET precio = 1 WHERE id = 7` | `42501` |
   | `taller` | `UPDATE arreglos SET listo = true WHERE id = 7` | `00000` |
   | `reparto` | `SELECT * FROM arreglos` | `42501` |
   | `reparto` | `SELECT * FROM arreglos_listos` | `00000` |
10. No. It had permission to add, and the value didn't meet the rule. If permission were missing, it would give `42501`.

## 6. Restoring on a machine with no history

1. The file has the commands to create the tables and, after each `COPY`, **the rows in plain sight**. Whoever gets it has the data without going through any permission.
2. Five commands fail and the code is 0. The script would say it went well.

   ```text
   ERROR:  role "orq_duenio" does not exist
   ERROR:  role "orq_duenio" does not exist
   ERROR:  role "orq_app" does not exist
   ERROR:  role "orq_app" does not exist
   ERROR:  role "orq_lectura" does not exist
   ```

3. `diff` shows nothing: the rows are the same.
4. `\d floraciones` gives the same and the bad row is rejected: `violates foreign key constraint "floraciones_planta_fkey"`.
5. In `ensayo`, the owner of both tables is `postgres` and the permissions column is empty. `orq_lectura` doesn't even get in: `role "orq_lectura" does not exist`.
6. The rows and the constraints travelled. The owner didn't, because both `OWNER TO` commands failed. The permissions didn't, because the three `GRANT` commands failed.

## 7. Restoring properly and saying what was lost

1. The `orq_app` line has its password as a hash, `SCRAM-SHA-256$…`. It isn't the password, but whoever has the hash can try passwords on their own machine, with no limit on attempts.
2. It can't: `permission denied for table plantas`. The message changed because the role now exists. The `GRANT` commands that had failed don't repeat themselves.
3. Code 0 and no `ERROR`. Owners and permissions are those of the original, and `orq_lectura` counts 6 plants. If it asks for `floraciones`, it gets `permission denied`, just as in the original. Who can connect to the database is another permission: `pg_dump` copies it only with `--create`.
4. Seven lines starting with `bien`.
5. The differences:

   ```text
   2c2
   < 2|Miltonia|norte
   ---
   > 2|Miltonia|sur
   6a7
   > 7|Miltonia|sur
   ```

   ```text
   4d3
   < 4|5|2026-09-21
   5a5
   > 6|7|2026-10-03
   ```

   Plant 2's move, plant 7 and its flowering 6 would be lost. Flowering 4, which had been deleted, would come back. There are 5 flowerings in both databases.
6. The times depend on your machine. They can't be used to promise anything, for at least two reasons: the real database is a different size, and the clock didn't count installing the server, creating the roles, checking or reconnecting the programs.

**What this doesn't prove:** that tomorrow's backup will work. One copy was tested, once. Nor does it say whether the file would survive the disk breaking: it's on the same one.

> **Source:** the answers to part 1, from [How To Corrupt An SQLite Database File](https://www.sqlite.org/howtocorrupt.html), SQLite documentation, public domain. Those of part 5, from [§25.1](https://www.postgresql.org/docs/17/backup-dump.html), and what `--create` adds, from the [pg_dump](https://www.postgresql.org/docs/17/app-pgdump.html) page, © The PostgreSQL Global Development Group, [PostgreSQL License](https://www.postgresql.org/about/licence/). The rest is our own.
