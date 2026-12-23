---
original: 28fc1def86d7
---
# Testing a detection rule

Fictional case. The Biblioteca Rodante Amancay, a travelling library, wants an alert if someone exports the members list shortly after using `sudo` on the same host. Here you first write the cases, then the rule in SQL, and at the end you break the rule to see whether the cases uncover it.

You need Linux or macOS, Bash and Python 3.9 or later, which already brings SQLite. Nothing gets installed and no accounts or special permissions are needed. On Windows, WSL will do. All the logs are made up and the programs only read files in this folder.

## The files

| File | What it is |
| --- | --- |
| `preparar.sh` | Creates `trabajo/` with the files to complete. |
| `trabajo/casos.csv` | Your eight test events, one per line. |
| `trabajo/test_regla.py` | The tests, with `unittest`. One is missing, and you write it. |
| `trabajo/regla.sql` | The rule, to complete. |
| `trabajo/regla.yml` and `trabajo/ficha.md` | The same rule in Sigma and its card. No program reviews them. |
| `datos/dia.csv` | Four hours of logs from two sources, in the `eventos` table. |
| `correr.py` | Shows the day or runs the rule on it. |
| `apoyo.py` | What the tests use: the table, `agregar` (add) and `avisos` (alerts). |
| `check.sh` | Reviews the cases, the rule and the tests. |

`rotas/` brings four versions with one mistake each, and `revisar.py` knows the answers: open them in part 4 of the practice. `probar.sh` is for whoever maintains the class.

## Using it

From this folder:

```sh
bash preparar.sh
nano trabajo/casos.csv
bash check.sh casos
nano trabajo/test_regla.py
nano trabajo/regla.sql
bash check.sh regla
bash check.sh rotas
python3 correr.py ver
python3 correr.py senales
python3 correr.py
```

To run the tests with the `unittest` report: `cd trabajo`, `python3 -m unittest` and `cd ..`. `bash check.sh`, with nothing else, reviews all three parts. To start again, rename `trabajo/`.

In `casos.csv` the time goes like `14:05:00`. In `avisa`, `sí`, `si`, `yes` and `no` work. You can separate with commas or semicolons.

The rule has to be a single `SELECT` query, return an `id` column and give one row per export. Any way of writing it that meets the hypothesis is accepted.

The programs’ messages are in Spanish. “bien” means it’s right, “FALTA” that something is missing, “ojo” is a tip that isn’t a mistake and “Todavía no” means not yet.

## If something fails

- **“No such file or directory”**: you aren’t in the lab folder. `pwd` shows which one you’re in.
- **“No hay trabajo/”** (there’s no trabajo/): you still have to run `bash preparar.sh`.
- **“tiene 7 datos y van 8”** (it has 7 values and needs 8): that line has a comma too few or too many. An empty value is two commas in a row.
- **“SQLite no pudo correr la regla”** (SQLite couldn’t run the rule): the message says what the problem is close to. With `near "AND"`, look for a leftover `____` gap or an unclosed parenthesis.
- **`IndentationError`**: `test_repetida` has to start in the same column as `test_casos`, with spaces.
- **“tenía que avisar y calló”** (it should have raised an alert and stayed silent) or **“avisó y no tenía que avisar”** (it raised one and shouldn’t have): load that situation as a case of your own and see which condition decides it.
- **“avisó más de una vez por la misma exportación”** (it raised more than one alert for the same export): with a `JOIN` there’s one row for each `sudo`. Use `EXISTS`, or `SELECT DISTINCT`.
- **“Tus pruebas fallan con una regla que cumple la hipótesis”** (your tests fail with a rule that meets the hypothesis): the mistake is in the test. Read again what that case expects.

## Maintenance

`bash probar.sh` does the practice in a temporary folder, in less than a minute: it takes the cases, the test and the rule published in the solution, compares the output published in both languages with the output you get, accepts other ways of writing the rule and rejects the wrong ones. It also checks the statements in the planted error and the case in part 7.
