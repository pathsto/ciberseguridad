---
original: 826e9cc1f6fe
---
# Getting to know the organization: La Percha Andariega

The lab for phase 1 of the Final integrating project, and the organization the other phases use: a fictional association that lends costumes, with a website, a SQLite database, a shared folder, backups and a simulated agent. You need Python 3.10 or later and nothing else. No `sudo` or connection needed. The people, the data and the passwords are invented.

1. `python3 preparar.py --numero 27 --destino FOLDER` builds your copy. The same number gives the same copy. If the folder exists, it leaves it alone; `--forzar` deletes it and builds it again.
2. In your copy, start with `ficha.en.md`. `python3 web/servir.py` opens the website, and `python3 uso_normal.py`, in another terminal, runs the ten tasks of a normal week. `python3 uso_normal.py --levantar` does both.
3. `plantillas/en` has the files you submit, empty.
4. `sh check.sh YOUR_COPY YOUR_SUBMISSION` reviews your submission. Without `sh`, for example on Windows: `py comprobar.py YOUR_COPY YOUR_SUBMISSION`.

The website listens only on `127.0.0.1`, on port 8040. To use another one, change the `web` line in `conexion.json` or build the copy with `--puerto`. **It has flaws planted on purpose: don’t publish it or connect it to a network.** The agent’s notices are saved to a file and aren’t sent to anyone. There is no model.

The checker runs the ten tasks on a duplicate and then looks at whether your submission fits together:

- each end of an arrow is in the inventory, and some arrow crosses a boundary;
- each piece of evidence starts with a file that exists in your copy or in your submission;
- the access table has at least twelve rows, with some `no`;
- the agreement has its seven parts written, and something is noted under what is unknown.

It accepts tables separated with a comma, a semicolon or a tab, and the columns in any order. It doesn’t know whether what you wrote is true or whether something is missing: you validate that with the practice’s checklist.

If you are writing another phase, the names of files, tables, tools and ports are in `NOMBRES.md`, in Spanish.

Maintenance: `sh probar.sh` builds copies, opens the website on `127.0.0.1`, runs what the class publishes and compares its outputs. It also checks that each normal-use task fails if what it looks at is broken, that the flaws planted on purpose exist, that they can be fixed without interrupting normal use, and that `check.sh` accepts correct submissions and rejects those that don’t comply. It has the answers for this phase and gives away fixes from phases 3 and 4: don’t use it as a reference for the exercise.
