---
original: cdadab921d0e
---
# Defending the systems: La Percha Andariega

The lab for phase 3 of the Integrative final project. It has what you need to test defences on your copy of La Percha, the one built in `../01-conocer-la-organizacion`. You need Python 3.10 or later and nothing else. No `sudo` or connection needed.

| File | What it’s for |
| --- | --- |
| `plantillas/en` | The files you submit, empty |
| `caso.py` | The support for your tests: before each one it duplicates the copy, opens the website on a free port of `127.0.0.1` and deletes everything when it finishes |
| `comparar.py` | `python3 comparar.py ONE_DATABASE ANOTHER_DATABASE` compares two databases, table by table and row by row |
| `check.sh` | `sh check.sh YOUR_COPY YOUR_SUBMISSION` reviews your submission. Without `sh`, for example on Windows: `py comprobar.py YOUR_COPY YOUR_SUBMISSION` |
| `despliegue/` | A `Dockerfile`, a `compose.yaml` and an invented policy, for the optional part. **They’re only for reading: they have flaws on purpose, don’t use them** |

`caso.py` and `comparar.py` are copied into `etapa-3`, next to `percha`.

The checker works on duplicates. It doesn’t change your copy or your submission:

- it runs the ten normal-use tasks;
- it builds an initial version and runs your tests on both: each one has to fail there on an `assert`, not because of an error, and pass on your copy;
- it asks for at least six checked defences from four groups, each with its complete decision and a commit that exists;
- it makes a backup, restores it and compares it, and looks at whether your `restauracion.txt` ends in a comparison that matches;
- if you noted something as not checked, it asks which test is missing and why.

It accepts tables separated with a comma, a semicolon or a tab, and the columns in any order. **It runs the code of your tests and of your copy: only use it with your own files.** It doesn’t know whether a test looks at what its name says or whether you chose well: you validate that with the practice’s checklist. What it can’t decide, it marks with `mirá` (“take a look”). Its messages are in Spanish.

Maintenance: `sh probar.sh` runs what the class publishes and compares its outputs. It applies the solution’s changes one at a time, takes them out again, restores backups, and checks that `check.sh` accepts correct submissions, including one done another way, and rejects those that don’t comply. The files in `despliegue/` are read, not run. It has the answers for this phase: don’t use it as a reference for the exercise.
