---
original: c8d6f304450d
---
# Copying a database that is in use

## Six radios that change places

Fictional case. An amateur radio club keeps its equipment in a database. A database has **tables**, and a table is a list with fixed columns where each row states a fact. This is `equipos` (equipment), with the item and the place where it is (`lugar`):

| id | equipo | lugar |
| --- | --- | --- |
| 1 | Transmitter | workshop |
| 2 | Receiver | workshop |
| 3 | Power supply | workshop |
| 4 | Antenna | workshop |
| 5 | Microphone | workshop |
| 6 | Tuner | workshop |

The database is a SQLite one: a single file, `club.db`, that a program opens and changes. Today everything moves to the storeroom, and the program changes the six rows inside a **transaction**: a group of changes that are saved all together or not at all. It starts with `BEGIN` and ends with `COMMIT`, which confirms them, or with `ROLLBACK`, which undoes them.

For whoever asks the database, there are two possible states: six items in the workshop or six in the storeroom. Never three and three.

## What someone copying the file sees

In the middle of the move, a backup program runs this:

```sh
cp club.db copia.db
```

`cp` doesn't know what a transaction is. It reads the file from end to end just as it is at that moment, and SQLite may have written part of the changes there before the `COMMIT`. When you open `copia.db`, this may appear:

| id | equipo | lugar |
| --- | --- | --- |
| 1 | Transmitter | storeroom |
| 2 | Receiver | storeroom |
| 3 | Power supply | storeroom |
| 4 | Antenna | workshop |
| 5 | Microphone | workshop |
| 6 | Tuner | workshop |

That table **never existed**. It has an old part and a new one.

And the original database? It's fine. While it writes, SQLite keeps aside how to go back, in a neighbouring file called `club.db-journal`. If the power goes out, the next time someone opens the database it uses that file and returns to the previous state. The copy was made without it: it has no way of knowing that something is missing.

## Opening isn't enough

Sometimes a copy like that ends up damaged and SQLite says so: `database disk image is malformed`. That's the lucky case.

The other one is worse: it opens without complaint. SQLite comes with a check, `PRAGMA integrity_check`, which answers `ok` if the file is well built. In the mixture above every row is well written, so it may answer `ok`. The check looks at the **structure** of the file. It doesn't know that in this club the six items moved together.

## Asking the database for it

The way out is for the copy to be made by whoever knows about transactions:

```sql
VACUUM INTO 'copia.db';
```

This statement creates a new file with the contents of the database at a consistent moment: every confirmed change and none half done. Depending on what the other program is doing, one of two things happens:

- **The pending changes haven't reached the file yet.** The copy comes out with the complete previous state: six in the workshop.
- **SQLite is already writing to the file.** It answers `database is locked` and doesn't copy. You have to try again in a while.

The refusal is good news. `cp` always says yes, even when what it hands over is useless.

Three details:

- If `copia.db` already exists and isn't empty, `VACUUM INTO` gives an error and doesn't touch it.
- If the power goes out while it copies, the new file may be left incomplete. Don't use it without testing it.
- `cp` is also safe if the program **closed properly** and nobody else opens the database while it copies. With the program open, it isn't enough that nobody is writing: there may be confirmed changes in another file, as you'll see below.

## When the changes live in another file

Many programs use SQLite in **WAL** mode (*write-ahead log*). There the changes, including the ones already confirmed, are written first to `club.db-wal` and move to `club.db` later. Someone who copies only `club.db` can lose things that had their `COMMIT`. `VACUUM INTO` includes them.

> **Source:** why a copy made in the middle of a transaction can mix contents, and which ways are safe, adapted from §§1.2 to 1.4 of [How To Corrupt An SQLite Database File](https://www.sqlite.org/howtocorrupt.html); what `VACUUM INTO` does and what happens if it's interrupted, from §2.1 of [VACUUM](https://www.sqlite.org/lang_vacuum.html); that the `-wal` file is part of the database, from [Write-Ahead Logging](https://www.sqlite.org/wal.html). All three are SQLite documentation, public domain. Changes: summary, translation and our own case. The behaviour of `integrity_check` and `database is locked` was checked with the class lab.
