---
original: 781afaf62032
---
# A database with several faults

The database of a fictional hat workshop, which has several faults: in the data, in the permissions and in the copy. You have to find them, repair them and check that the rest still works.

**Where it runs.** The SQLite part, on any computer with Python 3.8 or later and SQLite 3.35 or later, with nothing to install. The PostgreSQL part, on your Debian 13 virtual machine as your regular user, with the packages `postgresql` and `python3`. The server lives in `trabajo/`, opens no ports and doesn’t use the one Debian installs. It lets you in as any role without a password: that’s fine for practice, because only your account can reach it, and not for keeping anything real.

From the root of your copy of the path:

```sh
cd tramos/datos/labs/16-repaso-integrador
bash preparar.sh
```

| Command | What it does |
| --- | --- |
| `bash preparar.sh 2` | Sets up another database, with other faults. Without a number, number 1. The same number always gives the same |
| `python3 sombreros.py correr trabajo/sombrereria.db "SELECT * FROM fieltros"` | Runs a query, or a `.sql` file. If something fails, it undoes the transaction |
| `python3 sombreros.py usar` | Tries seven everyday things in a copy in memory: the database doesn’t change |
| `bash servidor.sh iniciar` and `parar` | Start and stop the practice PostgreSQL, with the same database. The data stays |
| `. trabajo/entorno` | In each terminal: makes `psql` go to that server |
| `bash intentar.sh agente "SELECT * FROM fieltros"` | Tries a statement as that role, shows its code and undoes it |
| `python3 sombreros.py usar postgres` | Tries sixteen tasks, each as the role that needs it, and undoes them |
| `bash check.sh` | Checks `trabajo/dictamen.txt`, the SQLite database and the seven everyday things. On Windows without Bash, `py sombreros.py revisar` |
| `bash check.sh postgres` | Checks the data, each role’s permissions and that `ensayo2` is the same as `sombrereria` |

`check.sh` prints one line per test, with **`bien`** (right), **`MAL`** (wrong) or **`falta`** (missing), and exits with 0 only if everything is there. It doesn’t check the OWASP list, your explanations or the report.

In `trabajo/` you write in `reparar.sql`, `permisos.sql` and `dictamen.txt`. `original.db` is the untouched database: to start over, copy it onto `sombrereria.db`. For another database, stop the server, move `trabajo/` somewhere else and run `preparar.sh` with another number.

**Don’t open before you’ve solved it:** `sombreros.py`, `servidor.sh`, `trabajo/pg/` or `mantenimiento/`. The faults or the solutions are in there.

## Without the virtual machine

`guardado/1/` and `guardado/2/` have the PostgreSQL output for those two databases, with the command above each one:

They were saved from a run of this lab with PostgreSQL 16. On Debian 13, which has version 17, the owner has one more letter in `1-permisos.txt`, the `m`; the rest is the same.

- `1-permisos.txt`: roles, owners and permissions.
- `2-intentos.txt`: eleven attempts, before the repair.
- `3-copia.txt`: restoring the copy, and its comparison.
- `4-despues.txt`: all of the above after the repair. It has the solution for the permissions: open it at the end.

## For whoever maintains the class

`bash probar.sh` solves the practice with eight databases and tries repairs that have to fail. It needs PostgreSQL and doesn’t use `sudo`. It also compares `guardado/` with what the practice gives: if the program changes, take that output from the CI log. The `Dockerfile` is for CI.
