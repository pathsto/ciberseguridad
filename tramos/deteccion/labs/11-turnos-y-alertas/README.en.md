---
original: d3b1c1e5a49a
---
# Four weeks of shifts

Fictional case. At the Biblioteca Rodante Amancay, three people take turns dealing with 112 alerts in 56 shifts. You practise measuring the load of each shift, setting a limit, deciding what to do with each of eight rules and testing those decisions by running the four weeks again.

You need Linux or macOS, Bash and Python 3.9 or later, which already includes SQLite. Nothing gets installed and no accounts or special permissions are needed. On Windows, WSL or a virtual machine with Linux will do. Nothing uses the network.

## The files

| File | What it is |
| --- | --- |
| `datos/alertas.csv` | The 112 alerts, in UTC, with their `valor` (value), the `caso` (case) they belong to, how they were closed and in how many minutes. |
| `datos/turnos.csv` | The 56 shifts: who was on, from what time and until when. `dia` is the date it starts. |
| `datos/casos.csv` | What each case turned out to be, whether it was a `real` problem and, if so, how many hours it could wait. |
| `datos/reglas.csv` | The eight rules: when each one alerts, what its `valor` measures and its `umbral` (threshold). |
| `preparar.sh` | Creates `trabajo/`, with the files to complete. |
| `guardia.py` | `mostrar` writes a CSV in columns, `ver` shows what your query gives, `consultar` runs another SQL query and `pasar` runs the four weeks again with your decisions. |
| `por_turno.sql` | The query you’re going to correct. Work on the copy left in `trabajo/`. |
| `check.sh` | Reviews what you wrote and says what to look at. |

A `caso` gathers the alerts that have the same cause. A shift runs from `desde`, included, until `hasta`, which already belongs to the next one. The working-hours queue is looked at Monday to Friday at 12:00 UTC; public holidays aren’t taken into account.

`revisar.py` has the reference: open it after part 5. `probar.sh` is for whoever maintains the class and solves the practice: don’t open it before finishing.

## Using it

From this folder:

```sh
bash preparar.sh
nano trabajo/mano.csv
bash check.sh mano
python3 guardia.py ver
nano trabajo/por_turno.sql
bash check.sh turnos
nano trabajo/limite.txt
bash check.sh limite
nano trabajo/decisiones.csv
python3 guardia.py pasar
bash check.sh decisiones
```

In `nano`, Ctrl-O and Enter save, and Ctrl-X exits. `bash check.sh`, with nothing else, reviews everything. To start again, rename `trabajo/` and run `preparar.sh` once more.

- **`mano.csv`**: three whole numbers per shift.
- **`por_turno.sql`**: it has to be a single query and keep the column names. It can have others and be written differently.
- **`limite.txt`**: a single whole number, below the comment.
- **`decisiones.csv`**: `interrumpir`, `horario`, `agrupar`, `corregir` or `retirar`; `interrupt`, `working hours`, `group`, `fix` and `retire` work too. `umbral` is filled in only with `corregir`. If the reason has a comma, it goes in double quotes. The date, like `2026-12-15` or `15/12/2026`, with the day first.

`pasar` works out when each alert **arrives**, not when someone deals with it. And it can only run again what today’s rules already raised: that’s why it doesn’t let you lower a threshold.

## If something fails

- **“No such file or directory”** or **«No puedo abrir»** (I can’t open): you aren’t in the lab’s folder. `pwd` shows where you are.
- **«Ya existe trabajo»** (trabajo already exists): `preparar.sh` doesn’t overwrite what you did. Rename that folder.
- **«falta ese turno»** (that shift is missing): the join skips shifts with no alerts. Check whether it’s a `LEFT JOIN` starting from `turnos`.
- **«revisá interrupciones»** (review interruptions): it can be the shift’s start or end time, or a `COUNT(*)` that counts an empty shift’s row as an alert.
- **«quedó vacío»** (it was left empty): `SUM` gives `NULL` if there is nothing to add up. `COUNT` gives 0.
- **«SQLite no pudo correr la consulta»** (SQLite couldn’t run the query): the end of the message says near which word. It’s usually a comma or a bracket.
- **«no es una de las ocho reglas»** (it isn’t one of the eight rules): in `decisiones.csv`, leave the names as they were. If the reason has a comma without quotes, the row shifts along: check the person responsible and the date too.
- **«quedan 3 interrupciones»** (3 interruptions are left): run `python3 guardia.py mostrar datos/alertas.csv` with that shift’s times, and see which rules still go off.
- **With a limit of 1 there’s no way**: that’s right. During the day on 26 November there were two different matters from two rules that have to keep interrupting so as not to lose a real case. The limit that comes out of the calculation is a different one.

## Maintenance

`bash probar.sh` does the practice from start to finish in a temporary folder, in a few seconds: it accepts several correct ways of writing the same thing, rejects the most likely mistakes and checks that the outputs published in the class are the ones that come out. The expected counts are worked out in Python, without SQL. The 30 lists for the check are made up by `ronda`, in `revisar.py`, always the same. If you change a piece of data, look also at the numbers in the readings, the planted error and the solution.
