---
original: 5ea551c3b4f8
---
# Backups that restore

Fictional case. An orchid house records its plants in a database. With this lab you copy the database while a program is writing to it, restore the copy into another database and look for what's missing. It has two parts that don't depend on each other. The data is made up.

## SQLite part

You need Python 3.8 or later and Bash. The `sqlite3` shell (3.27 or later) is optional. It uses neither the network nor special permissions.

```sh
cd tramos/datos/labs/14-copias-que-se-restauran
bash preparar.sh
python3 orquideas.py usar
```

`preparar.sh` creates `trabajo/`, with `orquideario.db` and the four databases in `trabajo/sidreria/`. `usar` is the orchid house program: it stops at three moments and waits for Enter while you copy from **another** terminal.

To run SQL, with the shell or with Python:

```sh
sqlite3 -readonly -list trabajo/copia-1.db < mirar.sql
python3 orquideas.py correr trabajo/copia-1.db mirar.sql
```

`correr` accepts a `.sql` file or the text of the statement in quotes.

To check your copies:

```sh
bash check.sh
```

- **`bien`** (correct): `copia-1.db` and `restaurada.db` have the contents and the rules of moment 1, and nobody can open them who can't open the original. `orquideario.db` is as the program left it.
- **`MAL`** (wrong): it says what it found, in Spanish. It exits with 1.

It doesn't matter which command you used for each copy. It doesn't review the cider house case, and it doesn't know whether you understood what would be lost.

Without Bash, `python3 orquideas.py nueva` and `python3 orquideas.py revisar` do the same as the two scripts. On Windows the command may be `py`, and file permissions aren't compared there. In PowerShell `<` doesn't work: use `correr`.

## PostgreSQL part

It goes on a virtual machine of your own with Debian, with the `postgresql` package and your regular account.

```sh
bash postgres/servidor.sh iniciar
. trabajo/pg/entorno
```

`servidor.sh` sets up two servers with your account, `origen` and `nuevo`, inside `trabajo/pg/`. **They open no ports** and don't touch the server Debian installs. They let you in with any role and no password, because they can only be reached through a folder in `/tmp` that your account opens: don't copy that configuration on a real server.

`entorno` applies to the terminal where you load it. It defines `$ORIGEN`, `$NUEVO` and the administrator role, `postgres`.

```sh
bash check.sh postgres
bash postgres/servidor.sh parar
```

The first compares the `ensayo2` database on the new server with what `orquideario` had when it was copied: rows, constraints, owners, permissions, roles and who can get in. The second shuts both servers down and keeps the data. After restarting the machine, `iniciar` turns them back on and `entorno` has to be loaded again.

`postgres/salidas.txt` has the outputs of the whole part, run with PostgreSQL 16, for anyone without the virtual machine. With PostgreSQL 17, the one in Debian 13, the owner's list of permissions shows one more letter, `m`.

## Starting again

Shut the servers down, if you used them, move `trabajo/` somewhere else and run `preparar.sh`.

## Maintenance

`bash probar.sh` solves both parts in a temporary folder, tries copies that must not pass and compares the PostgreSQL part with `postgres/salidas.txt`. `postgres/resolver.sh` is that solution: don't open it before you finish. Without PostgreSQL, `probar.sh` warns that that part wasn't tested; in CI, it fails.
