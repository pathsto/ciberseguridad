---
original: 041b6ded3a0f
---
# Three logs, one table

The practice adds up to 175 minutes in six parts. You can stop at the end of any of them: the note “To pick up later” says what to keep. If you do it in two sessions, the best break is at the end of part 3.

**Help allowed: documentation** in parts 1 to 5: the class texts, the lab’s README and the linked pages. It’s for looking up how something is used, not for getting the finished program. In part 6, **no help**. Everything is free and needs no account.

**Before checking** write what you expect to see. **Afterwards** compare and explain the difference. Close each part with something your evidence shows and something it doesn’t.

**What you need.** Linux or macOS, with Bash and Python 3.9 or later. SQLite already comes inside Python: nothing gets installed. On Windows, WSL, the Linux that is installed inside Windows, or a virtual machine will do.

**If you can’t run Python,** do parts 1, 2 and 6 just the same, write the reader for part 4 on paper and compare with the output in the solution. Write “read”, not “ran”.

The case and the data are fictional. The programs read files from your folder and nothing uses the network after you download the lab. The programs’ names, comments and messages are in Spanish; the ones you need are explained here.

**If something fails, don’t go on to the next step.** Write down the command and the message, and look at “If something fails” in the lab’s README.

## 1. Four Elastic fields (25 min)

**Elastic Common Schema** (ECS) is a public schema: a list of field names so that different logs say the same thing with the same word. There’s nothing to install, only to read.

1. Open [Base fields](https://www.elastic.co/docs/reference/ecs/ecs-base) and read `@timestamp`. Then, in [Event fields](https://www.elastic.co/docs/reference/ecs/ecs-event), read `event.created`, `event.ingested`, `event.original` and `event.outcome`. Last, the [allowed values of event.outcome](https://www.elastic.co/docs/reference/ecs/ecs-allowed-values-event-outcome).
2. Complete the table in your own words and copy the short sentence you rely on:

   | ECS field | What it holds | Our column | How they differ |
   | --- | --- | --- | --- |
   | `@timestamp` | … | … | … |
   | `event.ingested` | … | … | … |
   | `event.outcome` | … | … | … |
   | `event.original` | … | … | … |

3. Answer:
   - If the source doesn’t bring the time of the event, what does ECS usually put in `@timestamp`? What does our program do? What does each one gain and lose?
   - When does ECS say `event.outcome` is not filled in? Which rows of our table are in that case?
   - Do `unknown` and our `desconocido` mean the same thing?
4. Explain in **one** sentence the difference between `hora` and `hora_llegada`.

If the pages don’t open, answer from the readings and note that you didn’t check it against them.

**To pick up later:** keep the table and your sentence.

## 2. Seven lines by hand (30 min)

1. Get the lab, if you don’t have it: `git clone --depth 1 https://github.com/pathsto/ciberseguridad`. Without `git`, on that same page, **Code** and **Download ZIP**; the first folder will be called `ciberseguridad-main`. Then:

   ```sh
   cd ciberseguridad/tramos/deteccion/labs/02-una-misma-forma
   python3 --version
   bash preparar.sh
   cd trabajo
   ```

   `preparar.sh` copies the programs and the data to `trabajo/`, which is where you’ll write. Everything that follows is run from there.
2. Read `datos/fuentes.json`: it’s the card for the three sources. What zone (`zona`) does each one give? Which result words (`resultados`) does it know?
3. Look at these lines. `sed -n '5p'` shows only line 5 of a file:

   ```sh
   sed -n -e '1p' -e '8p' -e '10p' -e '16p' -e '20p' datos/ingresos.log
   sed -n '4p' datos/catalogo.csv
   sed -n '4p' datos/agente.jsonl
   ```

4. For each one decide, **on paper and without running anything else**, whether it goes to `eventos` or to `rechazados`. If it’s an event, complete the thirteen columns; if not, write the reason. For line 20 you have to look in the file for an identical line before it.

   In `ingresos.log`, `usuario` is the actor; `orden` (command), the object; and `desde` (from), the origin.
5. Mark which one you trust least and why.

**To pick up later:** keep the seven lines worked out by hand. You’ll use them to know whether your reader understands correctly.

## 3. The two readers that are already there (25 min)

1. Open `lectores.py` (readers). Read `a_utc` (to UTC), `exigir` (require), `evento`, `leer_csv` and `leer_json`. Don’t read `leer_texto` (read text) yet. Answer:
   - In what order does `a_utc` try the three rules about the zone?
   - Which line turns a result the card doesn’t name into `desconocido`?
   - `exigir` doesn’t ask for `resultado` when the action is `señal`. Why?
   - What does `leer_csv` put in `comparar` (compare), and what is it used for?
2. Try what cutting at the commas does. Open the console with `python3` and paste this; you close it with `exit()`:

   ```python
   import csv
   linea = 'irene.paz,alta,"Mapas, postales y otros papeles",ok'
   print(linea.split(","))
   print(next(csv.reader([linea])))
   ```

3. **Prediction.** With the files in view, write down how many events and how many rejected lines `catalogo.csv` and `agente.jsonl` will give, and the reason for each rejection.
4. Check it:

   ```sh
   python3 normalizar.py
   python3 consulta.py "SELECT id, motivo FROM rechazados"
   python3 consulta.py "SELECT id, hora, actor, en_nombre_de, accion, resultado, repite FROM eventos ORDER BY id"
   ```

   `consulta.py` runs a query on `eventos.db` without being able to change it. The column `motivo` is the reason. The program says the reader for `ingresos.log` is missing (`falta completar su lector`): that’s what you’re going to write.
5. Compare with the two lines you worked out by hand: `catalogo.csv:4` and `agente.jsonl:4`.
6. `agente.jsonl:3` and `catalogo.csv:3` talk about the same change. Why does neither have `repite`? What do you know with both that you wouldn’t know with one?

**To pick up later:** keep your predictions and the output. This is a good place to stop.

## 4. The text reader (45 min)

1. **Prediction.** `ingresos.log` has 22 lines. How many events, how many rejected lines and how many events with `repite` will come out?
2. In `lectores.py`, complete `leer_texto`. The arrival is already cut off and the words are already separated. `shlex.split` cuts at the spaces and keeps together what goes between double quotation marks. The comments give the five steps that are missing:

   1. If there are fewer than four words, reject the line and say why.
   2. The first four are the date, the time, the machine and the action (`fecha`, `hora`, `equipo` and `accion`).
   3. The others are `clave=valor` (key=value). Save them in a dictionary, `campos` (fields). A value can have another `=` sign inside: `"a=b=c".partition("=")` gives `("a", "=", "b=c")`.
   4. Require what every line has to bring, except the signal.
   5. Return `evento(...)`. The card says which key goes in each column.

   Delete the `raise NotImplementedError` line when you finish. The format is always:

   ```text
   <llegada>|<fecha> <hora> <equipo> <accion> [clave=valor ...]
   ```

   `comparar` gets `resto` (the rest), which is the line without the arrival. You don’t need to touch any other function, or `normalizar.py`.
3. Run the load from scratch, and repeat this pair of commands **every time you change the reader**:

   ```sh
   rm -f eventos.db
   python3 normalizar.py
   ```

   What would happen to the old rows if you didn’t delete `eventos.db`?
4. Compare with your prediction and with the five lines you worked out by hand:

   ```sh
   python3 consulta.py "SELECT * FROM eventos WHERE id IN ('ingresos.log:1', 'ingresos.log:8', 'ingresos.log:20')"
   python3 consulta.py "SELECT id, motivo FROM rechazados WHERE fuente = 'ingresos'"
   python3 consulta.py "SELECT id, repite FROM eventos WHERE fuente = 'ingresos' AND repite IS NOT NULL"
   ```

   If a column doesn’t match, use the line and the card to decide who got it wrong: you or the program.
5. A line can be cut anywhere. In the Python console, try your reader with cuts that aren’t in the file. **Before** each one, write down what has to happen:

   ```python
   import json
   from lectores import leer_texto
   ficha = json.load(open("datos/fuentes.json", encoding="utf-8"))["ingresos.log"]
   leer_texto("2026-11-10T11:05:42Z|2026-11-10 08:05:40 catalogo-1 ingreso usua", ficha)
   ```

   Also try one cut in the middle of the time and an empty line, `""`. In all three cases `lectores.NoSeEntiende` has to come out. If another exception comes out, the whole program would stop because of a single line. If you fix the reader, close the console with `exit()` and open it again: the one that is open keeps using the earlier version.

   There is one cut the reader can’t notice: the one that falls inside the last value. `resultado=recha` goes in as `desconocido`.
6. Run the checker. It’s one folder up:

   ```sh
   bash ../check.sh
   ```

   It builds new lines at random, whose answer it knows, and compares every column. `bien` means right and `FALLA`, that something fails; then it says which column and which line to look at. It looks at what ends up in the tables: your code can be different from the solution’s, and you can word the reasons as you like.

**To pick up later:** keep `lectores.py` and the checker’s output.

## 5. Three counts, and what they don’t see (25 min)

1. **Prediction.** What will the three counts say? Check it (`da` means it adds up; `NO DA`, that it doesn’t):

   ```sh
   python3 cuentas.py
   ```

2. Choose two of the ten events that came out and make the way back by hand, with `sed` and with `consulta.py`.
3. Now break something on purpose. In `evento`, inside `lectores.py`, change `"desconocido"` to `"éxito"`. **Predict** what the three counts and the checker will say. Check it:

   ```sh
   rm -f eventos.db
   python3 normalizar.py
   python3 cuentas.py
   bash ../check.sh
   ```

   Put `"desconocido"` back and load again from scratch.
4. For each count, write an error it **would** find. Then, two errors that would pass all three.
5. A real question: **who withdrew “Afiches repetidos” (duplicate posters)?** The action is `baja`. Look first in `eventos` and then in `rechazados`:

   ```sh
   python3 consulta.py "SELECT id, hora, actor, accion, resultado FROM eventos WHERE objeto = 'Afiches repetidos'"
   python3 consulta.py "SELECT id, motivo, original FROM rechazados WHERE original LIKE '%Afiches repetidos%'"
   ```

   What would you have answered with the first query alone? What do you answer now, what don’t you know, and what would you ask whom?

**To pick up later:** keep the output and your answer to point 5.

## 6. No help: the mountain hut (25 min)

On paper. Fictional case, with another source. A mountain hut rents out equipment and its log, `alquileres.txt` (rentals), arrives in a shared folder. The card says:

- fields separated by semicolons: arrival, time, desk, who, action and result;
- the time is local, zone `-0300`;
- `listo` (done) is `éxito` and `cancelado` (cancelled) is `fallo`.

```text
2026-08-02T12:00:04Z;2026-08-02 09:00:00;caja;;señal;
2026-08-02T12:10:09Z;2026-08-02 09:10:07;caja;lidia;alquiler;listo
2026-08-02T12:10:31Z;2026-08-02 09:10:29;caja;lidia;alquiler;listo
2026-08-02T12:40:03Z;2026-08-02 12:40:00Z;caja;lidia;devolucion;listo
2026-08-02T12:52:11Z;2026-08-02 09:52:10;caja;lidia;alquiler;a medias
2026-08-02T12:55:40Z;2026-08-02 09:55:38;caja;lidia;alqu
2026-08-02T15:40:00Z;2026-08-02 09:10:29;caja;lidia;alquiler;listo
```

An `alquiler` is a rental; a `devolucion`, a return; and `a medias` means halfway. Whoever built the table left this summary:

1. “Seven lines, six events and one rejected: the count adds up, so the table is right.”
2. “There were three completed rentals.”
3. “The return was at 15:40 in UTC, because the card says `-0300`.”
4. “The 9:52 rental failed.”
5. “The last line was sent again, because it arrived three and a half hours later. It can be deleted.”

Hand in:

- a table with the seven lines: `id`, `hora` in UTC, `resultado` and `repite`, or the reason for the rejection;
- a verdict on each sentence: which part holds, which part doesn’t and because of which line;
- the first question you’d ask whoever maintains that system, and what would change in the table depending on the answer.

**To pick up later:** keep your answer before opening the solution.
