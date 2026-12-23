---
original: 61f6ed90e5d6
---
# Three alerts with the same text

Fictional case. The Biblioteca Rodante Amancay has an AI agent that corrects book records, and a rule that raises an alert when it reads many files from a folder that is new to it. You practise investigating each alert by comparing explanations: which event or which search contradicts each one, and with which outcome it is closed. Everything reads local files: the network isn’t used and your computer’s logs aren’t looked at.

You need Linux or macOS, Bash and Python 3.9 or later, which already comes with SQLite. Nothing gets installed and no accounts or special permissions are needed. On Windows, WSL or a virtual machine with Linux will do.

## The files

| File | What it is |
| --- | --- |
| `preparar.sh` | Creates `trabajo/`, with the logs and one folder per alert. |
| `investigar.py` | Runs a query, shows it and writes it in that alert’s investigation log. It opens the logs for reading only. |
| `check.sh` | Checks your investigation and says what to look at. |

Inside `trabajo/`:

| File | What it is |
| --- | --- |
| `semana.db` | The logs for AL-31 and AL-34, always the same. |
| `otra.db` | The ones for part 5. |
| `alerta-1/`, `alerta-2/` and `alerta-3/` | AL-31, AL-34 and the one for part 5. |
| `numero.txt` | The round number for part 5. |

Inside each `alerta-N/`:

| File | What it is |
| --- | --- |
| `consultas.sql` | Your queries. Each one starts with a line `-- C1`, `-- C2`... |
| `tabla.csv` | The evidence in the rows and the explanations in the columns, with C, I or N. |
| `cierre.txt` | The outcome, what is left, with what evidence and what would change it. |
| `bitacora.csv` | What you ran: time, query, how many rows it gave and the SQL. `investigar.py` writes it. |

`armar.py`, `revisar.py` and `probar.py` contain what there is to find: open them after part 5.

## Using it

From this folder:

```sh
bash preparar.sh
nano trabajo/alerta-1/consultas.sql
python3 investigar.py 1 C1
python3 investigar.py 1 "SELECT * FROM alertas"
nano trabajo/alerta-1/tabla.csv
nano trabajo/alerta-1/cierre.txt
bash check.sh 1
```

In `nano`, Ctrl-O and Enter save, and Ctrl-X exits. `bash preparar.sh 3` always builds round 3 of the other alert. `bash check.sh`, with nothing else, checks all three. To start again, rename `trabajo/`.

In `salida` you can write `real problem`, `allowed activity`, `wrong rule` and `cannot be determined`, or the same in Spanish. If you add an explanation of your own, add a column `E5` to the table: `check.sh` looks at whether it is complete and has no opinion on it.

## The tables

`eventos` has one row per log line:

| Column | What it holds |
| --- | --- |
| `id` | The file and line number it came from, such as `agente.log:12` |
| `hora`, `hora_llegada` | When it happened and when it was stored, in UTC |
| `fuente`, `equipo` | Which log it is from and which machine sent it |
| `actor`, `en_nombre_de` | The account that acted and, in `agente` and `permisos`, the permission number |
| `accion`, `objeto`, `resultado` | What it did, to what and how it went. The hourly signal is one more `accion` |
| `origen` | The address it was done from, if the line says so |
| `original` | The line as it was, with everything that doesn’t fit in the other columns |
| `repite` | If it is the same as an earlier line from the same source, leaving out the arrival time, the `id` of the first |

Data the source doesn’t give stays as `NULL`. The `accion` values have accents and the letter ñ: `señal`. `alertas` has the `id`, the time, the rule and the text of each alert.

## What `check.sh` checks

- **The events cited:** that they exist and really contradict the explanation you marked with I.
- **The searches with no results:** it runs them on the logs and on an in-memory copy to which it adds what they should have found. It also counts that source’s signals. Any query that searches for the same thing is valid.
- **The count of different files:** it repeats it on a copy with fewer files and repeated lines. If your query counts lines instead of files, it isn’t valid.
- **The investigation log:** that each query you used was run, and that it is the same one.
- **The closing:** the outcome, what is left and that the evidence includes the main proof.

**It doesn’t read the free text:** you compare that with the solution.

## If something fails

The messages are in Spanish.

- **“No such file or directory”** or **«no encuentro trabajo/semana.db»** (can’t find it): you aren’t in the lab folder, or you still have to run `preparar.sh`. `pwd` shows where you are.
- **«falta «espero»»** (“espero” is missing): write down what you expect to see before running the query. It is part of the exercise.
- **«SQLite no pudo con la consulta»** (SQLite couldn’t run the query): the end of the message says near which word. Usually a comma, a quote or an `AND` is missing, or a `____` hasn’t been filled in.
- **“no such column”**: text goes in single quotes, `'agente'`. Without them, SQLite looks for a column with that name. If the query goes in the command, wrap it in double quotes.
- **«agregué … y tu búsqueda no lo encontró»** (I added … and your search didn’t find it): the message says what it added and at what time. Look for the condition that leaves it out: usually a date or a misspelled name.
- **«trae filas»** (it brings back rows): to show that something doesn’t appear, the query has to search for exactly that and give zero rows. `COUNT(*)` always gives one.
- **«senales: esos números no salen»** (those numbers don’t come out): there is one signal per hour between your `desde` and your `hasta`, which isn’t included.
- **«en E1 va C, I o N»** (E1 takes C, I or N): a letter is missing, or there is an extra comma in `evidencia`. Text with commas goes in double quotes.
- **«cambió después de la última vez que la corriste»** (it changed after you last ran it): run that query again with `investigar.py`.
- **«Ya existe trabajo»** (`trabajo` already exists): `preparar.sh` doesn’t overwrite what you did. Rename the folder.

## Maintenance

`bash probar.sh` does the practice from start to finish in a temporary folder, in a few seconds: it accepts several ways of solving it, rejects the most likely wrong ones and solves 90 rounds. In each one it compares what `revisar.py` works out from the logs with what `armar.py` put in. It also checks that the outputs published in the class are the ones that come out.
