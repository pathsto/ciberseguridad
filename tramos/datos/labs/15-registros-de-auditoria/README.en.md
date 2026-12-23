---
original: 0d64c575e220
---
# A change log in PostgreSQL

A temporary database of your own, with three roles, where you create an audit log, try to alter it and reconstruct an earlier value. The case, a bonsai boarding service, is fictional.

**Where it runs:** on your Debian 13 virtual machine, as your regular user. The only packages it needs are `postgresql` and `python3`. The database lives in `trabajo/`, opens no ports and doesn’t use the one Debian installs. It lets you in as any role without a password: that’s fine for practice, because only your user can reach it, and not for keeping anything real.

From the root of your copy of the path:

```sh
cd tramos/datos/labs/15-registros-de-auditoria
bash preparar.sh
```

| Command | What it does |
| --- | --- |
| `bash base.sh registro` | Creates the `cambios` table, the function and the trigger in `registro.sql`, as `duena` |
| `bash base.sh entrar app` | Opens the shell as that role: `duena`, `app`, `agente` or `postgres`. Leave with `\q` |
| `bash base.sh entrar app < pasos/1-app.sql` | Runs a file as that role and shows each statement |
| `bash base.sh ronda` | Builds the `ronda` database: random changes, a complaint and an earlier copy, in `trabajo/ronda/` |
| `bash base.sh entrar duena ronda` | Opens the shell in that database |
| `bash base.sh apagar` and `encender` | Stop and start; the database stays as it was |
| `bash check.sh` | Tests the log as each role and checks `trabajo/ronda/respuestas.txt` |

`check.sh` prints one line per test, with **`bien`** (right), **`MAL`** (wrong) or **`falta`** (missing), and exits with 0 only if everything is right. It leaves no changes in the trees or in the log, though it does use up numbers in `cambios`: after running it you’ll see a gap. It doesn’t check parts 1 and 5 or what you wrote for Haydée.

To start again, run `bash base.sh apagar`, move `trabajo/` somewhere else and run `preparar.sh` again. For another round, move only `trabajo/ronda/`.

## Without the virtual machine

- `guardado/sesiones.txt`: every statement in parts 2 and 3, with its result. Open it after writing your predictions.
- `guardado/variantes.txt`: what happens if a single thing in the function is changed.
- `guardado/ronda/`: a complete round for part 4. Check it with `python3 revisar.py guardado/ronda`, on any system with Python 3.8 or later.

They are real output, saved from a run of this lab with PostgreSQL 16.

## Maintenance

`bash probar.sh` does the whole practice in a temporary folder, with a PostgreSQL it builds and deletes, without sudo and without ports. It checks that the saved output is what the practice gives, except for the time. It doesn’t touch `trabajo/`. In CI it runs twice: with the machine’s PostgreSQL 16 and, through the `Dockerfile`, with Debian 13’s version 17. Learners don’t need Docker.
