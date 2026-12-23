---
original: 7ecb882e50bc
---
# Indexes · local practice

For class 11 of Data and databases. It runs on any computer with Python 3.9 or later, with no network, with nothing to install and as your regular user. The `sqlite3` shell is optional.

```sh
bash preparar.sh     # builds trabajo/pasadas.db and trabajo/respuestas.txt, without overwriting existing ones
bash check.sh        # checks the ten plans, the index and the rows; exits with 0 if everything is right
```

| `pasadas.py` command | What it does |
| --- | --- |
| `sql DATABASE SQL` | runs a query and shows it like the SQLite shell, plans included |
| `pasos DATABASE SQL` | counts the instructions SQLite executes internally and gives the middle time of five runs, without showing the rows |
| `costo` | builds the table without the index and with it, three times each, in a temporary folder that it deletes |
| `semillas` | builds `trabajo/semillas.db`, the database for part 5 |

`SQL` is a query in quotes or a `.sql` file. If you give it a database that doesn’t exist, it warns you. The `sqlite3` shell, on the other hand, creates it empty.

| File | What it has |
| --- | --- |
| `mini.sql` | the eight rows from readings 1 and 2. Run it with `python3 pasadas.py sql :memory: mini.sql` |
| `consultas.sql` and `planes.sql` | the five queries from the practice, and the same ones with `EXPLAIN QUERY PLAN` |
| `resultado.sql` | the comparison from reading 3 |

To repeat the comparison from reading 3, do it on a copy: `check.sh` expects a single index in `pasadas.db`.

```sh
cp trabajo/pasadas.db trabajo/copia.db
python3 pasadas.py sql trabajo/copia.db "CREATE INDEX pasadas_resultado ON pasadas (resultado);"
python3 pasadas.py pasos trabajo/copia.db resultado.sql
```

## What its messages mean

The program writes in Spanish:

| It says | It means |
| --- | --- |
| `consulta`, `filas`, `pasos` | query, rows, steps |
| `sin índice`, `con índice` | without the index, with the index |
| `espacio`, `insertar (s): las tres`, `la del medio` | space, inserting (s): all three, the middle one |
| `Todavía no:` | not yet: the list of what’s left follows |
| `falta SCAN o SEARCH` | that prediction is blank or isn’t one of the two words |
| `el plan dice otra cosa` | the plan says something else |
| `tiene que tener un solo índice` | there has to be a single index, the one asked for: check which there are and their columns |
| `estadísticas de ANALYZE` | someone ran `ANALYZE` and the plans may change: build the database again |
| `no salen las mismas filas` | the rows aren’t the same with the index and without it |
| `no tiene 300000 filas` | something was loaded or deleted |
| `ya hay una carpeta trabajo/` | there’s already a `trabajo/` folder: rename it, your answers are in there |
| `no encuentro la base` | it can’t find the database |
| `Bien: los diez planes coinciden…` | right: the ten plans match and the rows are the same |

In `respuestas.txt`, `antes` is before and `despues` is after. It also accepts `before` and `after`.

## The data

It’s invented and comes from a fixed seed: 300,000 rows from 20,000 passes through 12 turnstiles, from 1 June to 28 September 2026. Turnstile M12 sends its rows at each day’s closing time, so its `id` doesn’t follow the time. The draws are even; a real cable car would have peak hours and passes used much more than others.

`check.sh` works out the expected plans with your own version of SQLite: it’s for practicing, not for proving who answered.

## Versions

The plans were compared by SCAN and SEARCH with SQLite 3.45.1, 3.51.0 and 3.53.4. The steps change from one version to another and the times, from one machine to another.

## Maintenance

`bash probar.sh`, as a regular user, checks in a temporary folder the data, the plans, the rows, the databases `check.sh` has to reject and the counts the class cites. It doesn’t check the times.
