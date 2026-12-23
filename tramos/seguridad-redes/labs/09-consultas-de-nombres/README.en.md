---
original: 08340950c4e5
---
# Matching name queries, leases and flows

Fictional case. A soda siphon works keeps the queries its name server (DNS) receives, the address leases (DHCP) and the flows that pass through its router. With one day’s logs you practise saying which host asked for a name, whether it connected afterwards and what can’t be known. The programs read files: none of them queries names, captures traffic or uses the network.

You need Linux or macOS, Bash and Python 3.9 or later. Nothing gets installed and no accounts or special permissions are needed. On Windows, WSL or a virtual machine with Linux will do.

## The files

| File | What it is |
| --- | --- |
| `registros.py` | `mostrar` (show) writes a file in columns, whole or filtered, and `resumir` (summarize) counts a series of queries. |
| `datos/consultas.csv` | What the works’ name server was asked, in UTC. |
| `datos/prestamos.csv` | Which host had each address, in local time (`-03:00`). |
| `datos/flujos.csv` | Who sent packets to whom, in UTC. |
| `datos/rafaga.csv` and `datos/largos.csv` | Two series of odd queries, in UTC. |
| `preparar.sh` | Creates `trabajo/`, with the files for your answers and the logs of another day. |
| `check.sh` | Reviews what you wrote and says what to look at. |

`revisar.py` and `rondas.py` build the round and know the answers: open them after part 5. `probar.sh` is for whoever maintains the class and solves the practice: don’t open it before you finish.

## Using it

From this folder:

```sh
bash preparar.sh
python3 registros.py mostrar datos/consultas.csv
python3 registros.py mostrar datos/flujos.csv 10.7.1.34
nano trabajo/respuestas.txt
bash check.sh cruces
bash check.sh ronda
nano trabajo/linea.csv
bash check.sh linea
bash check.sh sueltos
python3 registros.py resumir datos/rafaga.csv
bash check.sh series
```

In `nano`, Ctrl-O and Enter save, and Ctrl-X exits. `bash preparar.sh 3` always sets up round 3. To start another one, rename `trabajo/`. `bash check.sh`, with nothing else, reviews all five parts: the matches (`cruces`), the round (`ronda`), the timeline (`linea`), the flows with no query (`sueltos`) and the two series (`series`).

In `respuestas.txt`, `F7` and `F07` are the same, and the order of the data within a line doesn’t matter. `with` (for `con`), `without` (for `sin`) and `none` (for `ninguno` or `ninguna`) also work. In `linea.csv` you can separate with commas, semicolons, tabs or `|`, and the time goes in UTC, alone (`11:20:02`) or with the date (`2026-11-18T11:20:02Z`).

`check.sh` says “todo coincide” when everything matches and “todavía no coincide” when something is still wrong. “Falta” means it’s missing.

## If something fails

- **“No such file or directory”** or **“No puedo abrir”** (I can’t open): you aren’t in the lab folder. `pwd` shows which one you’re in.
- **“revisá el préstamo”** (review the lease): check at what UTC time each lease of that address starts and ends. The times in the file are local.
- **“revisá la dirección”** (review the address): it comes from the `respuestas` column of that query. If it brought more than one, it’s the one the flow went to.
- **“revisá el flujo”** (review the flow): it has to be from the same host, later than the query and towards an address it received. If there isn’t one, write `ninguno`.
- **“revisá la vuelta”** (review the way back): look for a flow with the same addresses and ports, swapped.
- **“no entiendo”** (I don’t understand): compare your line with the examples at the top of `respuestas.txt`.
- **“esa hora no es la de”** (that isn’t the time of): the time in the timeline is that of the record you cite, in UTC. For leases and flows, the start or the end will do.
- **“Falta citar el registro que muestra”** (you still have to cite the record that shows): your timeline is missing a step. The message says which one, not with which record.
- **“Ya hay una ronda”** (there’s already a round): `preparar.sh` doesn’t overwrite your work. Rename `trabajo/`.

## Maintenance

`bash probar.sh` does the practice from end to end in a temporary folder, in less than a minute: it rebuilds the two series and compares them, accepts several ways of writing the same thing, rejects the most likely wrong answers and solves 61 rounds by a different path from the one in `revisar.py`. It also checks that the output published in the class is the output you get.

The day’s logs are written by hand, and `rondas.py` makes up the series and the rounds. The names end in `.example` or `.test`, the internet addresses are from the documentation ranges and the MACs, from `00:00:5e:00:53:xx`, the range reserved for examples.
