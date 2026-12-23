---
original: 83c472edcd9c
---
# Two sessions at once

A PostgreSQL database of your own, with two consoles to use side by side. The data belongs to a fictional caving group. The database is created with your user inside `trabajo/`, doesn't use `sudo` and opens no network ports: the consoles connect through a special file in `/tmp` that only your user can reach.

You need Linux with PostgreSQL, Bash and Python 3. On Debian: `sudo apt install postgresql python3`. Use it in your virtual machine. If you don't have one, read the transcripts in `guardado/`.

From the root of your copy of the path:

```sh
cd tramos/datos/labs/10-dos-sesiones
bash preparar.sh
bash base.sh arrancar
```

- `bash preparar.sh` creates the two files for your fixes: `trabajo/1-condicion.sql` and `trabajo/2-bloqueo.sql`.
- `bash base.sh arrancar` creates the database the first time and starts it.
- `bash base.sh consola A`, and `consola B` in another window, opens a session. You leave with `\q`.
- `bash base.sh de-nuevo` puts the tables back to the start. It can't if a transaction was left open: close it with `ROLLBACK;`.
- `bash base.sh apagar` stops it and closes the consoles. The data stays. Do it before shutting the machine down.

The prompt says what state the window is in: `A>` is waiting for a command, `A*>` has an open transaction, `A!>` had an error inside the transaction and accepts only `ROLLBACK;`. If it ends in `..>`, the semicolon is missing.

To check your fixes:

```sh
bash check.sh
```

It creates a separate database, opens two sessions, plays the part of the desk program and deletes everything at the end. It doesn't touch yours.

- **`bien`** (good): with one, three and no drills, and with the first session cancelling, what there was got lent. Your statement can be different from the one in the solution.
- **`MAL`** (bad): it says in which case and what happened. It exits with 1.
- **Any other message**: it couldn't test, because PostgreSQL or a file is missing. It exits with 2.

`check.sh` doesn't review the limit of places in part 6, and can't tell whether you understood why a session waits.

To delete everything, stop the database and delete the folder `trabajo/`. Before that, save the files you want to keep somewhere else.

## The transcripts

Each file in `guardado/` is a real run. `sesiones.py` types each command in one of two consoles, in the order of the script, and copies what they show. The program adds the lines starting with `---` and `(no responde: queda esperando)`, “it doesn't answer: it's left waiting”; that last one, when PostgreSQL reports that the session is waiting for another.

## Maintenance

`bash probar.sh` does the practice in a temporary folder, tests fixes that work and common mistakes, checks what the class states and runs the scripts again: they have to give the same as `guardado/`. With the `Dockerfile`, the CI repeats everything with Debian 13's PostgreSQL. Learners don't need Docker.
