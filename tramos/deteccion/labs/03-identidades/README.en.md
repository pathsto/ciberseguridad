---
original: 6d882443a42c
---
# Joining events by identity

Fictional case. The Biblioteca Rodante Amancay, a travelling library, brings together in one table what four logs wrote down: the sign-ins to its machines, the changes in its database, the connections to the internet and an AI agent’s actions. Each one names people in its own way. You practise completing a table that says who had each name and when, joining it with the events in SQL and checking that none was lost or repeated.

You need Linux or macOS, Bash and Python 3.9 or later, which already includes SQLite. Nothing gets installed and no accounts or special permissions are needed. On Windows, WSL or a virtual machine with Linux will do. Nothing uses the network.

## The files

| File | What it is |
| --- | --- |
| `datos/altas.csv` | Openings and closings of accounts, in local time (`-03:00`). |
| `datos/prestamos.csv` | Which machine had each address, in UTC. |
| `datos/permisos.csv` | The permissions the agent received, in UTC. |
| `datos/eventos.csv` | The 20 events the table `eventos` comes from. In the database they are complete and have their id. |
| `preparar.sh` | Creates `trabajo/`, with the database and the files to complete. |
| `amancay.py` | `mostrar` (show) writes a CSV in columns, `cargar` (load) takes your table to the database and `consultar` (query) runs an SQL query. |
| `pisados.sql` | Looks for overlapping periods. |
| `union.sql` | The starting point for the join. Work on the copy left in `trabajo/`. |
| `check.sh` | Reviews what you wrote and says what to look at. |

`revisar.py` knows the answers: open it after part 5. `probar.sh` is for whoever maintains the class and solves the practice: don’t open it before you finish.

## Using it

From this folder:

```sh
bash preparar.sh
nano trabajo/identidades.csv
bash check.sh tabla
python3 amancay.py cargar trabajo/identidades.csv
nano trabajo/prediccion.csv
bash check.sh prediccion
nano trabajo/union.sql
python3 amancay.py consultar trabajo/union.sql
bash check.sh union
```

In `nano`, Ctrl-O and Enter save, and Ctrl-X exits. `bash check.sh`, with nothing else, reviews the three parts. To start again, rename `trabajo/` and run `preparar.sh` once more.

- **`identidades.csv`**: the order of the rows doesn’t matter. `irene-paz` and `Irene Paz` are the same. The mark can be `(compartida)` or `(shared)`. A time with its zone, such as `2026-12-02T10:00:00-03:00`, is also valid: it’s saved in UTC. Lines starting with `#` don’t count.
- **`prediccion.csv`**: if nobody matches, write `ninguna` or `none`. For the shared account, `dudoso` or `doubtful` is also valid.
- **`union.sql`**: it has to be a single query and give the columns `id`, `quien`, `a_pedido_de` and `grupo`. It can have others and be written in another way.
- **`unidos`** (joined): the name `consultar` gives you to use the result of `trabajo/union.sql` inside another query. `consultar` can’t change the database.

## If something fails

- **«No such file or directory»** or **«No puedo abrir»** (I can’t open): you aren’t in the lab’s folder. `pwd` shows which one you’re in.
- **«Ya existe trabajo»** (`trabajo` already exists): `preparar.sh` doesn’t overwrite what you did. Rename that folder.
- **«falta»** (missing): that name is in a paper and not in your table, or not in that source.
- **«revisá «desde»»** or **«revisá «hasta»»** (review the start or the end): see whether the paper is in local time. If it is, add three hours.
- **«hay períodos que se pisan»** (some periods overlap): two rows for the same name hold at once. The time one ends can be the same as the time the other starts.
- **«no entiendo la hora»** (I don’t understand the time): the final `Z` is missing, or the form isn’t `2026-12-01T15:00:00Z`.
- **«van cinco datos»** (five items are needed): count the commas. An empty `hasta` leaves the row ending in a comma.
- **«SQLite no pudo correr la consulta»** (SQLite couldn’t run the query): the end of the message says near which word. It’s usually a missing `AND` or parenthesis.
- **«sale 2 veces»** (comes out twice), **«se perdió»** (was lost): compare the conditions in `ON` with reading 3.
- **It gives extra rows or empty identities, and the query is right**: another table may still be loaded. Run `python3 amancay.py cargar trabajo/identidades.csv` again.

## Maintenance

`bash probar.sh` does the practice from start to finish in a temporary folder, in a few seconds: it accepts several ways of writing the same table and the same join, rejects the most likely mistakes and checks that the outputs published in the class are the ones that come out. The expected answer is calculated in Python, without SQL. The 40 databases used for checking are made up by `ronda`, in `revisar.py`, and are always the same.

The addresses are private and the MAC addresses, from `00:00:5e:00:53:xx`, the range reserved for examples.
