---
original: 706bc314a5f2
---
# Restoring is the test

## A file isn't a recovery

The fictional club now copies its database properly. Can it say it's covered? Not yet. It has a file. What it will need on the bad day is a **working** database, with its data and its rules. The only way to know whether the file gives you that is to **restore** it: to build a database from the copy.

There's one rule for the rehearsal and for the bad day: **you restore into a new database, never over the original**. If the copy turns out to be bad, the original is still there. And even if the original is damaged, it may have rows the copy doesn't.

## The same rows aren't the same database

The club moved its database to **PostgreSQL**. Unlike SQLite, it's a server: a program that serves others over a connection and holds many databases at once. Everyone connects with a **role**, an account on the server, and each table has an owner and a list of permissions that says what each role can do.

The backup is made with `pg_dump`, which writes a file with the instructions to build the database again:

```sh
pg_dump club > club.sql
createdb -T template0 ensayo
psql -X ensayo < club.sql
```

The first line copies. The second creates an empty database, `ensayo` (rehearsal); `template0` is a template with nothing added. The third runs the file inside it. `pg_dump` gives a consistent snapshot even if people are working.

After restoring, you compare **three things**, because each can fail on its own:

| What | How | What slips by if you don't look |
| --- | --- | --- |
| Rows | The contents, not just how many | One row fewer and another one extra give the same total |
| Constraints | Read the definition and try a bad row | The data is there, but the database no longer rejects mistakes |
| Permissions | Connect with each role and try | Someone who should get in can't, or someone who shouldn't can |

A **constraint** is a rule the database enforces: that a key isn't repeated, that the item on loan exists.

## What doesn't travel

`pg_dump` copies **one database**. Roles belong to the whole server, so they aren't in the file. What is there is the command “this table belongs to `club_duenio`” or “`club_lectura` can read it”.

If you restore on a freshly installed server, those roles don't exist. Each of those commands fails:

```text
ERROR:  role "club_duenio" does not exist
```

And here's the trap: by default, `psql` **carries on** after an error and ends with code 0, which in the terminal means “no problems”. The tables are created and the rows go in. A script that looks only at the exit code will write down “restore successful”.

It's fixed in two parts:

1. **Create the roles before restoring.** `pg_dumpall --roles-only` writes out the roles of the whole server. That file includes the password hashes, which are what the server stores to check them: look after it as you would a password.
2. **Ask `psql` to stop:** `psql -X -v ON_ERROR_STOP=1 -1 ensayo < club.sql`. With `ON_ERROR_STOP` it stops at the first error and exits with code 3. With `-1`, everything goes in a single transaction: either it goes in complete or nothing does.

## Complete it yourself

Someone from the club restored on a new server, without creating the roles. They went in with the administrator role, which can do everything, and wrote this table. The last conclusion is missing:

| What they looked at | What they saw | What they can claim |
| --- | --- | --- |
| The contents of `equipos` in both databases | Identical | The rows of that table travelled |
| A repeated row, tried in `ensayo` | The database rejected it | That key travelled |
| A query with the administrator role | It returned rows | What does it say about the club's permissions? |

Think about who ran that query and who has to obey the list of permissions. You'll pick this up again in the check.

> **Source:** the use of `pg_dump`, `template0`, `ON_ERROR_STOP` and `-1`, and that roles aren't in the backup, adapted from [§25.1](https://www.postgresql.org/docs/17/backup-dump.html) of the PostgreSQL 17 documentation, © The PostgreSQL Global Development Group, [PostgreSQL License](https://www.postgresql.org/about/licence/). Changes: summary, translation and another case. Codes 0 and 3, from the [psql page](https://www.postgresql.org/docs/17/app-psql.html), and that role passwords are copied, from the [pg_dumpall](https://www.postgresql.org/docs/17/app-pg-dumpall.html) one, under the same licence. That what matters is the restoring procedure and not the copying one, from [Security-in-a-Box](https://securityinabox.org/en/files/backup/), Front Line Defenders, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), summarised. The case and the tables are our own.
