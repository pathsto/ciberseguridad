---
original: 3c311b244962
---
# What would be seen and what wouldn’t

Fictional case. The Amancay Mobile Library (Biblioteca Rodante Amancay) has nine machines, ten hypotheses about things that could happen and six rules. With one day of logs and the list of tests for each rule, you practise building a table that says where it would find out and where it wouldn’t. Everything reads a local database: it doesn’t use the network, it doesn’t look at your computer’s logs and it doesn’t run any technique. The rules’ tests are rows already written.

You need Python 3.9 or later, which already includes SQLite, on Linux, macOS or Windows. Nothing gets installed and no accounts or special permissions are needed.

## The files

| File | What it is |
| --- | --- |
| `cobertura.py` | Prepares the practice, shows tables, runs queries and works on copies. |
| `datos.sql` | The hypotheses, the scope, the ways, the rules and the tests. |
| `senales.sql` | How many signals arrived from each source on each machine. |
| `ejemplo.sql` | The query from the third reading. |
| `R1.sql` | Rule R1, which runs over the `ensayo` table. |

`preparar` creates `trabajo/`, with the database `cobertura.db` and three files to complete: `a-mano.csv` (by hand), `cobertura.sql` and `decision.csv`.

`revisar.py` has the calculation your query is compared with: open it after part 3. `probar.sh` is for whoever maintains the class and solves the practice: don’t open it before you finish.

## Using it

From this folder:

```sh
python3 cobertura.py preparar
python3 cobertura.py tabla pruebas
python3 cobertura.py consulta senales.sql
python3 revisar.py mano
python3 cobertura.py consulta trabajo/cobertura.sql
python3 revisar.py consulta
python3 cobertura.py quitar archivos
python3 cobertura.py resumen
python3 cobertura.py simular T1 T6
python3 revisar.py decision
```

On Windows the command may be `py` instead of `python3`. With Bash, `bash preparar.sh` and `bash check.sh` work too; the second one, with nothing else, reviews all three things. To start again, rename `trabajo/`.

## The tables

| Table | One row is… |
| --- | --- |
| `eventos` | a line from a log. Each hour’s signal is one more row, with `señal` (signal) in `accion` |
| `periodo` | the day under review: `desde` is included and `hasta` isn’t |
| `equipos` | a machine that should be sending logs |
| `hipotesis` | something that could happen, and the source where it would leave a trace |
| `alcance` | a machine where a hypothesis could happen |
| `formas` | a way of doing what the hypothesis says |
| `reglas` | a rule, with the version running today |
| `pruebas` | a test of a rule on a machine: which version, what was expected and what came out |
| `ensayo` | a test event for `R1.sql` |

`eventos` has the columns used throughout the stage: `id`, `hora` (time) and `hora_llegada` (arrival time) in UTC, `fuente` (source), `equipo` (machine), `actor`, `en_nombre_de` (on behalf of), `accion` (action), `objeto` (object), `resultado` (result), `origen`, `original` and `repite`. `id` is the file and the line number, `origen` is the address the action came from, if the line gives it, and `repite` holds the `id` of the first identical line. In this class, each machine sends its own network flows, and `base` also records what is read, not only the changes.

## If something fails

- **“can't open file”** or **“No such file or directory”**: you’re not in the lab’s folder. `pwd` shows which one you’re in.
- **«No encuentro trabajo/cobertura.db»** (I can’t find it): you still have to run `preparar`.
- **«todavía no tiene una consulta»** (it has no query yet): the file is empty or has only comments. Check that you saved it.
- **«SQLite no pudo correr la consulta»** (SQLite couldn’t run the query): the rest of the message says which word the problem is near. The most common ones are an extra comma before `FROM` or an unclosed parenthesis.
- **«faltan … estados»** (states missing): some row in `a-mano.csv` is still incomplete.
- **«revisá «…»»** (check): that state doesn’t match. Ask the questions again in order: the data, the rule, the test.
- **«sale 2 veces y va una sola»** (it comes out twice and should come out once): a join repeated the row.
- **«al quitar los registros de … no»** (not when that machine’s logs are removed): some state doesn’t come from `eventos`.
- **«con otros no»** (not with other data): a day, a machine or a hypothesis is written into the query, or a condition doesn’t show with the class data.

`trabajo/otra.db` is a database like yours, with other data. To look at it, rename yours, put this one in its place as `cobertura.db` and then put them back as they were.

## Maintenance

`bash probar.sh` does the practice from start to finish in a temporary folder, in under a minute. It runs the query published in the solution, tries other valid ones and rejects the ones with the predictable mistakes, each because of the right row. It also checks that the outputs published in the class, in both languages, are the ones that come out. It doesn’t touch `trabajo/`.
