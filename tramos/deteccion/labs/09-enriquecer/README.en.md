---
original: 0c7cb375c51b
---
# Twelve alerts and four papers

Fictional case. The Biblioteca Rodante Amancay has twelve alerts that say little: a rule, a time and a machine. You practise adding what helps you decide (whose machine it was, what the account does, whether a change was planned and whether the address is flagged), with the source and date of each value, and making sure that what you add doesn’t make anything up.

You need Linux or macOS, Bash and Python 3.9 or later, which already includes SQLite. Nothing gets installed and no accounts or special permissions are needed. On Windows, WSL or a virtual machine with Linux will do. Nothing uses the network: no address is really looked up.

## The files

| File | What it is |
| --- | --- |
| `datos/alertas.csv` | The twelve alerts, in UTC. `evento` says which log line each one came from; those logs don’t come with this lab. |
| `datos/inventario.csv` | The machines, with their owner and importance. |
| `datos/cuentas.csv` | The accounts, with their identity and role. |
| `datos/cambios.csv` | The planned changes: on which machine, assigned to which account and at what time. |
| `datos/sospechosas.csv` | A made-up list of flagged addresses. |
| `datos/fuentes.csv` | Up to which day each paper is current. |
| `preparar.sh` | Creates `trabajo/`, with the database and the files to complete. |
| `amancay.py` | `mostrar` writes a CSV in columns, `ver` shows what your query gives and `consultar` runs another SQL query. |
| `contexto.sql` | The query you’re going to correct. Work on the copy left in `trabajo/`. |
| `check.sh` | Reviews what you wrote and says what to look at. |

In the four papers, each row holds from `desde`, included, until `hasta` (or `vence`), which is not. An empty `hasta` means it is still in force. `anotado` is the day someone wrote the row.

`revisar.py` knows the answers: open it after part 5. `probar.sh` is for whoever maintains the class and solves the practice: don’t open it before finishing.

## Using it

From this folder:

```sh
bash preparar.sh
nano trabajo/filas.csv
bash check.sh filas
python3 amancay.py ver
nano trabajo/contexto.sql
python3 amancay.py ver AL-06
bash check.sh contexto
nano trabajo/afuera.csv
bash check.sh afuera
```

In `nano`, Ctrl-O and Enter save, and Ctrl-X exits. `bash check.sh`, with nothing else, reviews all three parts. To start again, rename `trabajo/` and run `preparar.sh` once more.

- **`filas.csv`**: each cell gets a row’s id, such as `I1`, or `ninguna` (`none` works too).
- **`contexto.sql`**: it has to be a single query and keep the names of the columns. It may have others and be written differently. The texts it adds, such as `sin dato`, stay as they are in the file or in the instructions, in Spanish.
- **`afuera.csv`**: `si` or `no` (`yes` works too), and a reason in your own words. The program checks that there is a reason, but doesn’t read it: you compare it with the solution.
- **`contexto`**: it’s the name with which `consultar` lets you use your query’s result inside another one. `consultar` can’t change the database.

## If something fails

The messages are in Spanish.

- **“No such file or directory”** or **«No puedo abrir»** (I can’t open): you aren’t in the lab’s folder. `pwd` shows which one you’re in.
- **«Ya existe trabajo»** (it already exists): `preparar.sh` doesn’t overwrite what you did. Rename that folder.
- **«sale 2 veces»** (it comes out twice): that alert found two rows in the same paper. See whether the join compares the dates.
- **«se perdió»** (it was lost): there is a `JOIN` without `LEFT`, or a condition in `WHERE` that should be in `ON`.
- **«revisá …»** (review): the value isn’t the one that held at that time. Run `python3 amancay.py ver AL-06`, with your alert, and look in the paper for the row that `fuente` names.
- **«quedó vacío»** (it was left empty): write what that empty value means, for example `sin dato`.
- **«Con Amancay da bien, pero con otros datos inventados no»** (right with Amancay, but not with other made-up data): it’s usually an edge. Compare your `<=` and `<` signs with the ones in the join with `cuentas`.
- **«SQLite no pudo correr la consulta»** (SQLite couldn’t run the query): the end of the message says near which word. It’s usually a missing `AND` or bracket.

## Maintenance

`bash probar.sh` does the practice from start to finish in a temporary folder, in a few seconds: it accepts several correct ways of writing the same thing, rejects the most likely mistakes and checks that the outputs published in the class are the ones that come out. The expected answer is worked out in Python, without SQL. The 40 databases in the check are made up by `ronda`, in `revisar.py`, always the same. In no paper are there two rows for the same machine, account or address that hold at the same time; if you add one, the program stops.

The outside addresses are from the ranges reserved for examples (`192.0.2.0/24`, `198.51.100.0/24` and `203.0.113.0/24`).
