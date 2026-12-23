---
original: 6425b2ab1666
---
# Cards for searching for a hypothesis

Fictional case. The Biblioteca Rodante Amancay, a travelling library, keeps logs from four sources, and each source on each machine sends one signal per hour. With two weeks saved in SQLite you practise writing what you would see if a suspicion were true, searching for it and saying what the search answers. Everything reads local files: the network isn’t used and your computer’s logs aren’t looked at.

You need Linux or macOS, Bash and Python 3.9 or later, which already brings SQLite. Nothing gets installed and no accounts or special permissions are needed. On Windows, WSL or a virtual machine with Linux will do.

## The files

| File | What it is |
| --- | --- |
| `preparar.sh` | Creates `trabajo/`, with the two databases and the cards to complete. |
| `consultar.py` | Runs a query, written in the command or in a `.sql` file. It opens the database read-only. |
| `check.sh` | Reviews your cards and says what to look at. |

Inside `trabajo/`:

| File | What it is |
| --- | --- |
| `semana.db` | The case’s week, always the same. |
| `h1.sql`, `h2.sql` and `h3.sql` | The cards for the three suspicions: comments at the top and your query below. |
| `antes/` | The copy of what you wrote before searching. `check.sh antes` creates it. |
| `otra.db` and `otra.sql` | The week for part 5 and its card. |
| `numero.txt` | The round number of the other week. |

`armar.py`, `revisar.py` and `datos/` have what you need to find: open them after part 5. `probar.sh` and `probar.py` are for whoever maintains the class and solve the practice: don’t open them before you finish.

## Using it

From this folder:

```sh
bash preparar.sh
nano trabajo/h1.sql
bash check.sh antes
python3 consultar.py trabajo/semana.db trabajo/h1.sql
python3 consultar.py trabajo/semana.db "SELECT * FROM tareas"
bash check.sh 1
bash check.sh otra
```

In `nano`, Ctrl-O and Enter save, and Ctrl-X exits. `bash preparar.sh 3` always builds round 3 of the other week. To start over, rename `trabajo/`. `bash check.sh`, with nothing else, reviews the four cards. In `resultado` you can also write `appears`, `does not appear` and `cannot be seen`, and where `ninguno` or `nada` goes, `none`.

The cards are in Spanish. This is what each suspicion says:

- **`h1.sql`:** someone uses the permission of the agent `asistente-catalogo` outside the task it was given: it creates, changes or deletes in the database something the task doesn’t name, or does so with no open task. The whole week of Monday 16 to Sunday 22 November 2026.
- **`h2.sql`:** someone logs in, or tries to, with the account `pasante` after it was supposed to be closed, on any of the five machines. From Monday 16 November 2026 at 15:00 UTC to the end of Sunday 22.
- **`h3.sql`:** someone looks, with the account `mostrador`, at a member’s record without needing it for a loan: they read it in the database and change nothing. The whole week of Monday 16 to Sunday 22 November 2026.
- **`otra.sql`:** a connection goes out from the library to a destination (address and port) that isn’t on the list of known destinations. The whole week of Monday 23 to Sunday 29 November 2026.

## The tables

`eventos` (events) has one row per log line:

| Column | What it keeps |
| --- | --- |
| `id` | The file and the line number it came from, such as `base.log:12` |
| `hora`, `hora_llegada` | When it happened and when it was saved, in UTC |
| `fuente`, `equipo` | Which log it’s from and which machine sent it |
| `actor`, `en_nombre_de` | The account that acted and, if it’s the agent, who asked it to |
| `accion`, `objeto`, `resultado` | What it did, on what and how it went. The signal is one more `accion` |
| `origen` | The address it was done from, if the line says so |
| `original` | The line exactly as it was |
| `repite` | If it’s the same as an earlier line from the same source, leaving out the arrival, the `id` of the first |

Data the source doesn’t bring is left as `NULL`. The values of `accion` have accents and ñ: `señal` (signal), `conexión` (connection).

- `tareas` (tasks): what the agent was asked to do in the case’s week. `objetos` is a pattern for `LIKE`, and the end (`hasta`) isn’t included.
- `destinos` (destinations): the known internet destinations, with their address and port.
- `esperados` (expected): which machines send each source.

## What `check.sh` reviews

It runs your query on the logs. Then it runs it on a copy in memory to which it adds one row at a time: some belong to the suspicion and have to come out, and others look like them and don’t. So any query that searches for the same thing is valid. It also counts the signals for the source, the machines and the period on your card. **It doesn’t read the free text:** you compare that with the solution.

There has to be a single query and it has to show the column `id`, except in the third card.

## If something fails

- **«No such file or directory»** or **«No encuentro trabajo/semana.db»** (can’t find it): you aren’t in the lab’s folder, or you still have to run `preparar.sh`. `pwd` shows which one you’re in.
- **«near … syntax error»**: look at the word it names and the line before. Usually a comma, a quote or an `AND` is missing, or there’s a `____` left to complete.
- **«no such column»**: text goes in single quotes, `'base'`. Without them, SQLite looks for a column with that name.
- **«falta la consulta»** (the query is missing): it has to be at the end of the file, without `--` in front.
- **«prueba de control: agregué … y tu consulta no lo encontró»** (control test: I added … and your query didn’t find it): the message says which row it added and at what time. Look for the condition that leaves it out.
- **«prueba de control: agregué … y tu consulta lo trajo»** (… and your query returned it): that row doesn’t belong to the suspicion. A condition is missing.
- **«senales: esos números no salen»** (those numbers don’t come out): it’s one signal per hour and per machine, and only between your start and your end.
- **«huecos: revisá las horas»** (check the times): it goes from the first hour without a signal to the next one that has it, on the hour.
- **«después de buscar cambiaste…»** (after searching you changed…): that’s allowed. Write in `cambios` what you changed and why.
- **«Ya existe trabajo»** (it already exists): `preparar.sh` doesn’t overwrite what you did. Rename the folder.

## Maintenance

`bash probar.sh` does the practice from start to finish in a temporary folder, in less than a minute: it accepts several different queries, rejects the most likely wrong ones and solves 60 rounds by a different route from `revisar.py`’s. It also checks that the outputs published in the class are the ones that come out.

The events of the case’s week are in `datos/`, along with the signals, and `armar.py` invents the other week. The internet addresses are from the documentation ranges.
