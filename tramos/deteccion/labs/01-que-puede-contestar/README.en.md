---
original: 059667615736
---
# A week of logs with gaps

Fictional case. The Biblioteca Rodante Amancay, a travelling library, keeps logs from four sources, and each source on each machine sends one signal per hour. With a week saved in SQLite you practise deciding which questions can be answered: what’s missing, what arrived late and what arrived twice. Everything reads local files: the network isn’t used and your computer’s logs aren’t looked at.

You need Linux or macOS, Bash and Python 3.9 or later, which already brings SQLite. Nothing gets installed and no accounts or special permissions are needed. On Windows, WSL or a virtual machine with Linux will do.

## The files

| File | What it is |
| --- | --- |
| `preparar.sh` | Creates `trabajo/`, with the two databases and the files to complete. |
| `consultar.py` | Runs a query, written in the command or in a `.sql` file. It opens the database read-only. |
| `consultas/` | Two finished queries, `cuenta.sql` and `demora.sql`, and one to complete, `huecos.sql`. |
| `check.sh` | Compares what you wrote with the databases and says which value to look at. |

Inside `trabajo/`:

| File | What it is |
| --- | --- |
| `semana.db` and `respuestas.txt` | The class’s week and what you write about it. |
| `otra.db` and `otra.txt` | The week for part 6 and what you write about it. |
| `huecos.sql` | Your copy of the query to complete. |
| `numero.txt` | The round number. |

`semana.py` builds the weeks and `revisar.py` has the solution: open them after part 6. `probar.sh` is for whoever maintains the class and solves the practice: don’t open it before you finish.

## Using it

From this folder:

```sh
bash preparar.sh
python3 consultar.py trabajo/semana.db consultas/cuenta.sql
nano trabajo/huecos.sql
python3 consultar.py trabajo/semana.db trabajo/huecos.sql
nano trabajo/respuestas.txt
bash check.sh semana
bash check.sh otra
```

In `nano`, Ctrl-O and Enter save, and Ctrl-X exits. `bash preparar.sh 3` always builds round 3 of the other week; the class’s week is always the same. To start another round, rename `trabajo/`. `bash check.sh`, with nothing else, reviews both.

The programs write their messages in Spanish. These are the ones from `check.sh`: “falta” (missing), “revisá” (review), “hay uno. Volvé a contar” (there is one, count again), “tiene que llevar” (it has to have), “en esta base no hay ninguno” (there is none in this database) and “todo coincide” (everything matches).

## The `eventos` table

| Column | What it holds |
| --- | --- |
| `id` | The file and the number of the original line, like `flujos.log:271` |
| `hora`, `hora_llegada` | When it happened and when it was stored, in UTC |
| `fuente`, `equipo` | Which log it’s from and which machine sent it |
| `actor`, `en_nombre_de` | The account that acted and, if it’s the agent, who asked it to |
| `accion`, `objeto`, `resultado` | What it did, on what and how it turned out. The signal is one more `accion` |
| `origen` | The address the action came from, like `10.4.1.21`, if the line says it |
| `original` | The line as it was |
| `repite` | If it’s the same as an earlier line from the same source, leaving out the arrival, the `id` of the first |

A piece of data the source doesn’t bring is left as `NULL`.

## If something fails

- **“No such file or directory”** or **“No encuentro trabajo/semana.db”**: you’re not in the lab’s folder, or `preparar.sh` still has to be run. `pwd` shows which one you’re in.
- **“no such column: ____”**: there’s a `____` left to complete in `huecos.sql`.
- **“near … syntax error”**: look at the word it names and the line before. Usually a comma, a quote or an `AND` is missing.
- **The query gives zero rows and you didn’t expect it**: check the `ñ` in `señal` and that the hour looks like `2026-11-09T14`.
- **The query takes a long time**: Ctrl-C stops it. Usually the comparison of the hour in the `LEFT JOIN` is missing.
- **“revisá hasta”**: it’s the first hour that no longer has the problem, not the last one that has it.
- **“Ya hay una ronda”** (there’s already a round): `preparar.sh` doesn’t overwrite your work. Rename `trabajo/`.

## Maintenance

`bash probar.sh` does the practice end to end in a temporary folder, in less than a minute: it runs the solution’s queries, accepts several ways of writing the answers, rejects wrong answers and solves 31 rounds with the same queries. It also checks that the outputs published in the class are the ones that come out.
