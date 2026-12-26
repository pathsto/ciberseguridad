---
original: f4edbe559432
---
# From alerts to a queue of cases

Fictional case. The Biblioteca Rodante Amancay, a travelling library, received 60 alerts in one day. Here they’re grouped into cases, first by hand and then with a program, and ordered with a written criterion.

You need Linux or macOS, Bash and Python 3.9 or later. Nothing gets installed and no accounts or special permissions are needed. On Windows, WSL will do. All the data are invented and the programs only read files from this folder. File names and output are in Spanish.

## The files

| File | What it is |
| --- | --- |
| `datos/alertas.csv` | The 60 alerts, in order of arrival and with their context already added. |
| `datos/equipos.csv` | The inventory: each machine’s importance, with source and date. |
| `datos/calendario.csv` | The jobs planned for that day. |
| `preparar.sh` | Creates `trabajo/` with the files to fill in. |
| `trabajo/mano.csv` | The first fifteen alerts, to group by hand. |
| `trabajo/criterio.md` | Your criterion, in writing. No program checks it. |
| `trabajo/cola.py` | The program, with six gaps and three weights to fill in. |
| `ver.py` | Shows alerts, cases and queues. On its own, it says which commands it has. |
| `apoyo.py` and `cargar.py` | Read the data, summarize a case and bring in your program. |
| `check.sh` | Checks what you wrote. |

`revisar.py` has the grouping rule solved: open it when you finish part 4 of the practice. `probar.sh` and `probar.py` are for whoever maintains the class.

## The columns of the alerts

| Column | What it says |
| --- | --- |
| `id` | Arrival number. An alert can arrive after another that is more recent. |
| `hora` | When it happened, in UTC. |
| `gravedad` | The severity set by the tool: `alta` (high), `media` (medium) or `baja` (low). |
| `identidad` | Who acted, already unified. `(compartida)` means several people use it. Empty: not known. |
| `equipo` and `origen` | Where it happened, and which address someone acted from. |
| `importancia` | The machine’s importance, from the inventory: `alta`, `media` or `baja`. |
| `evidencia` | `dos fuentes` (two sources): two different logs show what is worrying. `una fuente` (one source): only one shows it. `indicio` (hint): it may point to a problem, but doesn’t show it. |
| `espera` | `ahora` (now): it’s still going on and gets worse all the time. `hoy` (today): there’s a known hour after which it’s worse. `igual` (same): waiting changes nothing that is known. |
| `previsto` | The calendar line that explains that alert in full, if there is one. |

An empty value means it isn’t known.

In a case with several alerts, each factor takes the highest value. If one of them is missing the value, the case’s value is only known when another already has the highest. Alerts explained by the calendar don’t count, unless the calendar explains all of them.

## Using it

From this folder:

```sh
bash preparar.sh
python3 ver.py alertas 15
nano trabajo/mano.csv
bash check.sh mano
python3 ver.py ip
nano trabajo/cola.py
bash check.sh casos
python3 ver.py caso A01
python3 ver.py gravedad
bash check.sh cola
python3 ver.py cola
python3 ver.py mover evidencia 3
python3 ver.py barrido
python3 ver.py huecos
```

`bash check.sh`, on its own, checks everything. To start again, rename `trabajo/`.

In `mano.csv` the case name is up to you: `1`, `a` or `mostrador`. Two alerts go together if they carry the same one.

The checker doesn’t compare your order with a right one, because there isn’t just one. It looks at whether it meets what any criterion in this class has to meet: a higher value never moves a case down, a missing value is visible and doesn’t count as the lowest, what’s planned goes after something equal and unexplained, and the same data give the same order.

## If something fails

- **“No such file or directory”**: you aren’t in the lab’s folder. `pwd` shows which one you’re in.
- **«No hay trabajo/»**: `bash preparar.sh` is missing.
- **«queda un hueco ____ en «agrupar»»**: that function in `cola.py` still has a gap. If the gap belongs to a part you haven’t done yet, go on with the practice.
- **«Python no la entiende»**: Python doesn’t understand that line. Look at it and at the previous one. It’s usually a parenthesis, some quotation marks or an `=` where `==` goes.
- **`KeyError`**: the column name is misspelled. They go in quotation marks, as in `a["identidad"]`.
- **«le falta alguna que va con ella»**: an alert that belongs with it is missing. Look for the previous alert from the same identity and the same machine, and count the minutes.
- **«Tienen la misma clave»**: there are two cases your key can’t tell apart. Add something that is different in the two.
- **`mover` or `barrido` change nothing**: it may be a result, if your order is firm. If it doesn’t change with very different weights either, such as 1 and 20, check that `puntaje` uses `PESOS`.

## Maintenance

`bash probar.sh` does the practice in a temporary folder, in less than a minute: it uses the gaps, the cases and the weights published in the solution, compares the published output in both languages with what comes out, accepts other valid answers and rejects the ones that don’t comply. It also does the sums in the readings, the planted error, the self-assessment and the case in part 7.
