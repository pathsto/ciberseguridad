---
original: 39cb019a32d5
---
# Measuring a rule: how many alerts are useful and how much gets away

Fictional case. The Biblioteca Rodante Amancay, a mobile library, has a rule that raises an alert when someone changes the database with the library closed. In four weeks it raised 400 alerts. With a sample of 40 and 30 cases planted on purpose, you practise saying how good it is, over how many cases it was measured and what isn’t known. At the end the full list is opened. The programs read files in this folder: none of them looks at your network or uses it.

You need Linux or macOS, Bash and Python 3.9 or later, which already comes with SQLite. Nothing gets installed and no accounts or special permissions are needed. On Windows, WSL or a virtual machine with Linux will do.

## The files

| File | What it is |
| --- | --- |
| `regla.sql` | The rule, written as a query. |
| `consultar.py` | Runs a query over the logs. It only reads. |
| `muestra.py` | `sortear` (draw) picks 40 alerts; `ver` (see) shows each one with the tasks written down for that night. |
| `rango.py` | Gives a 95% range from a sample. |
| `preparar.sh` | Creates `trabajo/`, with your round’s logs and the files for your answers. |
| `check.sh` | Reviews what you wrote and says what to look at. With `abrir` (open), it shows the full list. |
| `guardado/` | The output of round 16, for those who can’t run the lab. `final.txt` has the answers. |

`generar.py` and `revisar.py` know the answers: open them after part 6. `probar.sh` is for whoever maintains the class and solves the practice: don’t open it before you finish.

## The logs

`trabajo/registros.db` is a SQLite database with three tables. Times are in UTC.

- **`eventos`** (events): what the library’s database logged, one row per thing that happened. `hora` is when it happened and `hora_llegada`, when the record arrived. `actor` is the account that did it and `en_nombre_de`, who asked the agent for it. `repite` holds the id of the first identical line, if it arrived twice. Each machine also sends a signal every hour, with «señal» in `accion`. `accion` and `resultado` are written with their Spanish accents: «señal», «éxito». `id` is the file and line it came from, and `origen`, the address it was done from. The other columns are `fuente` (source), `equipo` (machine), `objeto` (object), `resultado` (outcome) and `original` (the line as it arrived).
- **`tareas`** (tasks): the work planned for when the library is closed. It gives account, machine, `desde` (start), `hasta` (end) and when it was written down (`anotada`).
- **`alertas`** (alerts): the 400 the rule raised, with the event’s id.

`trabajo/ensayo.db` has the same tables, with the 30 cases planted on purpose.

## Using it

From this folder:

```sh
bash preparar.sh
nano trabajo/cuenta.py
python3 trabajo/cuenta.py
nano trabajo/respuestas.txt
bash check.sh dia
python3 consultar.py regla.sql
nano trabajo/criterio.txt
bash check.sh prueba
python3 muestra.py sortear
python3 muestra.py ver
nano trabajo/muestra.csv
python3 rango.py 6 30 300
bash check.sh muestra
python3 consultar.py regla.sql ensayo
bash check.sh puestos
bash check.sh abrir
```

In `nano`, Ctrl-O and Enter save, and Ctrl-X exits. `bash preparar.sh 16` always sets up round 16. To start another one, rename `trabajo/`.

In `muestra.csv`, the decision is `util` (useful), `no` or `duda` (doubt). `útil`, `useful`, `yes`, `inútil`, `not useful` and `doubt` also work. If you write a comma in `por_que` (why), put the text in quotation marks. The range can go in alerts (`de 20 a 90`, or `20 to 90`) or as a percentage (`5% to 22.5%`), with a decimal comma or point. In answers with numbers you can leave the sum in view: `3 ÷ 30 = 10%`.

These are the names in `respuestas.txt`. Write after the colon, on a single line:

| Name | What goes there |
| --- | --- |
| `prediccion_dia`, `prediccion_muestra`, `prediccion_puestos` | What you expected, before checking |
| `alertas_dia`, `utiles_dia` | Part 2: the day’s alerts and how many of them are useful |
| `prueba1` to `prueba5` | Part 3: your decision on each test alert |
| `rango` | Part 4: the range |
| `puestos_avisados`, `tope` | Part 5: planted cases with an alert, and the ceiling as a percentage |

`check.sh` says “todo coincide” when everything matches and “todavía no” when something is still wrong. “Falta” means it’s missing.

## If something fails

- **“No such file or directory”** or **“No encuentro”** (I can’t find): you aren’t in the lab folder. `pwd` shows which one you’re in.
- **“Antes de sortear, escribí tu criterio”** (before drawing, write your criterion): fill in the three lines of `trabajo/criterio.txt`, after the colon and without breaking the line.
- **“Ya sorteaste”** (you’ve already drawn): the sample is chosen only once. Carry on with the one you have.
- **“cuenta.py: no corre”** (it doesn’t run): the message includes Python’s error. The most common cause is a line with different indentation.
- **“falta la decisión, o no la entiendo”** (the decision is missing, or I don’t understand it): look at that line of `muestra.csv`. It has to look like this: `A017,util,no task`.
- **“rango: no sale de tu muestra”** (it doesn’t come from your sample): count again how many you marked `util` and run `rango.py` with that number, 40 and 400.
- **“Ya hay una ronda”** (there’s already a round): `preparar.sh` doesn’t overwrite your work. Rename `trabajo/`.

## Maintenance

`bash probar.sh` does the practice from end to end in a temporary folder, in less than a minute. With another query, written separately, it checks that the list of answers for 30 rounds is correct; it accepts several ways of giving the same answer, including a range made with another method, and rejects the most likely mistakes. It also compares the output published in the class and in `guardado/` with what comes out. To redo `guardado/`: `bash probar.sh guardar`.

Everything is invented by `generar.py` from the round number. In each round, between 48 and 108 of the 400 alerts are useful; between 1 and 5 night problems get away because their record arrived late, and between 14 and 30 happen during the day, where the rule doesn’t look. The 30 planted cases are drawn the same way as the night problems, without the ones that arrive late: that’s why none is ever missed. The names are fictional.
