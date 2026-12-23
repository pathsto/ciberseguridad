---
original: 216ee070a271
---
# Three logs, one table

The lab for class 2 of Detection and security operations. It turns a text log, a CSV and a file with one JSON per line into a single SQLite table. The Biblioteca Rodante Amancay, its accounts and its logs are fictional.

**What you need:** Linux or macOS, with Bash and Python 3.9 or later, which already brings SQLite. It asks for no `sudo`, installs nothing and doesn’t use the network. On Windows, WSL or a virtual machine with Linux will do.

From the root of your copy of the path:

```sh
cd tramos/deteccion/labs/02-una-misma-forma
bash preparar.sh
cd trabajo
```

`preparar.sh` copies `inicial/` to `trabajo/`. If `trabajo/` already exists, it doesn’t touch it: to start from scratch, move it somewhere else.

| In `trabajo/` | What it is |
| --- | --- |
| `datos/` | The three logs and `fuentes.json`, the card for each one. Don’t change them |
| `lectores.py` | One reader per format. `leer_texto` is still to be completed |
| `normalizar.py` | Loads everything into `eventos.db`. No need to touch it |
| `consulta.py` | `python3 consulta.py "SELECT ..."` queries the database without being able to change it |
| `cuentas.py` | The three counts. It runs the load again. With a number, `python3 cuentas.py 7`, it always picks the same ten events |

## The card for each source

| | `ingresos.log` | `catalogo.csv` | `agente.jsonl` |
| --- | --- | --- | --- |
| What it records | Sign-ins and use of `sudo` | Changes in the catalogue | The AI agent’s actions |
| Shape | `<llegada>\|<fecha> <hora> <equipo> <accion> [clave=valor ...]`. A value with spaces goes between double quotation marks | Eight fields, with no header. The order is in `fuentes.json` | One object per line |
| Zone | Local time, `-0300` all year round | Each line brings it. If it’s missing, nobody knows what it is | Each line brings it |
| Success and failure | `aceptado` and `rechazado` | `ok` and `error` | `hecho` and `denegado` |

- The arrival time is written by whoever receives the line, always in UTC.
- Every line, except the signal, has to bring a result. Those in `ingresos.log` also bring the user. In `ingresos.log`, `usuario` goes to `actor`; `orden`, to `objeto`; and `desde`, to `origen`. The last two may be missing.
- What the line doesn’t say is left as NULL, not as an empty text.
- Times in the table are written like this: `2026-11-10T11:02:10Z`.
- A record takes up a single line of the file. A blank line is also a line: it goes to `rechazados`.

## The checker

```sh
bash check.sh
```

You run it from the lab’s folder, or as `bash ../check.sh` from `trabajo/`. It copies your programs to a temporary folder and doesn’t touch your `eventos.db`. It loads the practice data and then other data, built at random, for which it knows what has to come out. Each line starts with `bien` (right) or `FALLA` (it fails), and it exits with 0 only if everything is right. `bash check.sh 1234` always repeats the same lines.

It looks at the tables and not at the code. A reason for rejection can say anything, as long as it isn’t empty. It doesn’t review your predictions or your explanations.

## If something fails

- `No such file or directory` or `can't open file`: you’re not in `trabajo/`.
- `ingresos.log: falta completar su lector`: the `raise NotImplementedError` line is still there.
- `unable to open database file` in `consulta.py`: you still have to run `python3 normalizar.py`.
- `no such table: eventos` in `cuentas.py`: the same. Delete the empty `eventos.db` that was left and load.
- `IndentationError` or `SyntaxError`: look at the line it points to and the one before.
- `AttributeError: 'NoneType' object has no attribute 'pop'`: your reader returns nothing. The `return` is missing.
- You changed the reader and the table is still the same: delete `eventos.db` and load again.
- `… cambió desde la última carga` (it changed since the last load): some file in `datos/` is different. Copy it again from `inicial/datos/`, delete `eventos.db` and load.

## Maintenance

`bash probar.sh` takes the reader published in the solution, runs the practice in a temporary folder and compares the output with the class’s. It also tests that `check.sh` accepts other valid ways and rejects readers that don’t comply. It has the answers: don’t use it as a reference for the exercise.
