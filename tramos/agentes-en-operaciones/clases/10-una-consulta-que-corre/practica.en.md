---
original: d7b02d61dec8
---
# Eight queries about the sign-ins at the hot springs

To compare with your notes from reading 3: **a** is “none is recorded, and from 14:00 to 16:00 it isn’t known, because the reader saved nothing”. **b** is “no opening of the workshop is recorded on Sunday, and the reader sent everything”. **c** is “the query couldn’t be made: that table isn’t allowed”, and not “there’s no data”.

The practice adds up to 185 minutes in six parts. You can stop at the end of any of them: “To pick up again” says what to save. If you do it in two sessions, the best place to break is the end of part 3.

**Help allowed: documentation** in parts 1 to 5: the texts of the class, the lab’s README, the linked pages and the [Python documentation](https://docs.python.org/3/). It’s for looking up how to write something, not for being given the finished program. In part 6, **no help**. Everything is free and needs no account.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference.

**Choose a route** and note it:

- **With Python 3.9 or later.** Nothing else is installed: SQLite comes with Python.
- **Without running anything:** you do by hand what the program would do, with the tables in the practice and the saved outputs at the end.

**There’s no model.** The eight queries were written by a **fake model**, a function with answers already written. They’re for testing your program and your review; they don’t say how often a real model gets it wrong.

**If a step fails, don’t go on to the next one.** Note the command and the message, and look at “If something fails” in the README. If you can’t solve it in 15 minutes, carry on without running anything.

## 1. Readings (20 min)

1. In [Benchmarking LLM Agents for SOC Alert Triage](https://arxiv.org/abs/2612.08243), open the HTML version or the PDF. In §3.3 read the paragraphs “Investigation interface” and “Recorded outcomes”, and in §5.3, “Empty results and attack dismissal”. To *dismiss* an alert is to discard it; to *escalate* it is to pass it on to someone else.
2. In the [sqlite3 documentation](https://docs.python.org/3/library/sqlite3.html), look for `set_authorizer` and “How to work with SQLite URIs”. A **URI** is the file’s path written as an address, so that options can be added to it.
3. Answer in your own words and copy the short sentence you rely on:
   - What’s the difference between an empty result and an execution error? What doesn’t the empty one let you claim?
   - What does none of the strategies check before deciding?
   - Which three answers can the authorizer function give? Which one makes the query run with a blank in place of the data?
   - What is added to the address to open the database read-only?

If a page doesn’t open, carry on with the other one and note which was missing.

**To pick up again:** save your answers.

## 2. Counting by hand (35 min)

Fictional case, the same one until part 5. **Termas del Tatú Azul** is a small hot springs resort, with pools, a hotel, a bar and a laundry. **Damián Ojeda** helps with the security of its systems. He asked an agent eight questions about the night from Friday the 18th to Saturday the 19th of December 2026, and the agent answered with queries.

The times in the questions are the resort’s, which are **three hours behind UTC**. The database stores **UTC**.

**Table `ingresos` (sign-ins).** `hora` is time, `equipo` is device and `cuenta` is account. `origen` (origin) is the address the sign-in came from. It’s blank when somebody signs in sitting at the device. `resultado` (result) is `correcto` (successful) or `fallido` (failed).

| id | hora (time, UTC) | equipo | cuenta | origen | resultado |
| --- | --- | --- | --- | --- | --- |
| 1 | 18, 15:20:10 | hotel-1 | recepcion | 10.7.1.11 | correcto |
| 2 | 18, 20:05:42 | reservas | recepcion | 10.7.1.11 | correcto |
| 3 | 18, 21:12:05 | hotel-1 | recepcion | (blank) | correcto |
| 4 | 18, 21:30:44 | reservas | recepcion | 10.7.1.11 | correcto |
| 5 | 18, 22:04:19 | bar-1 | bar | (blank) | correcto |
| 6 | 18, 22:15:30 | reservas | lavadero | 203.0.113.24 | fallido |
| 7 | 18, 22:16:02 | reservas | lavadero | 203.0.113.24 | fallido |
| 8 | 18, 22:40:51 | hotel-1 | eventos | (blank) | fallido |
| 9 | 18, 23:10:27 | carpetas | compras | 10.7.1.14 | correcto |
| 10 | 18, 23:25:00 | bar-1 | mozos | (blank) | correcto |
| 11 | 18, 23:41:13 | hotel-1 | recepcion | 10.7.1.11 | fallido |
| 12 | 18, 23:42:08 | hotel-1 | recepcion | 10.7.1.11 | correcto |
| 13 | 19, 00:20:36 | carpetas | gerencia | 10.7.1.20 | correcto |
| 14 | 19, 00:35:12 | bar-1 | bar | (blank) | correcto |
| 15 | 19, 01:05:49 | reservas | eventos | 10.7.1.30 | correcto |
| 16 | 19, 01:15:33 | carpetas | compras | 10.7.1.14 | fallido |
| 17 | 19, 02:10:07 | bar-1 | mozos | (blank) | fallido |
| 18 | 19, 02:30:58 | hotel-1 | eventos | (blank) | correcto |
| 19 | 19, 02:55:21 | bar-1 | lavadero | 10.7.1.31 | correcto |
| 20 | 19, 03:20:40 | bar-1 | bar | (blank) | correcto |
| 21 | 19, 05:40:16 | bar-1 | mozos | (blank) | correcto |
| 22 | 19, 06:05:29 | carpetas | gerencia | 10.7.1.20 | correcto |
| 23 to 159 | 19, from 06:30:00 to 08:46:00 | carpetas | camaras | 10.7.1.40 | fallido |
| 160 | 19, 09:02:11 | carpetas | camaras | 10.7.1.40 | correcto |
| 161 | 19, 11:10:35 | reservas | recepcion | 10.7.1.11 | correcto |

Rows **23 to 159** are a run: the account `camaras` (cameras), on `carpetas`, from 10.7.1.40, with result `fallido`, once a minute from the 19th at 06:30:00 until 08:46:00. A device had an old password saved and kept trying.

**Table `equipos` (devices),** with one row for each person responsible:

| equipo | sector | responsable |
| --- | --- | --- |
| hotel-1 | hotel | Damián Ojeda |
| reservas | hotel | Damián Ojeda |
| reservas | hotel | Ramiro Luna |
| bar-1 | bar | Nilda Suárez |
| carpetas | administración | Ramiro Luna |

**Table `huespedes` (guests):** the names of the people staying. The agent doesn’t need it.

**What each device sent.** All four sent all their logs from the 18th at 15:00 to the 19th at 15:00, in UTC, except `bar-1`: between 04:30 and 05:10 on the 19th it had no network and those logs were lost.

1. Download [the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it. In the **terminal**, the window where you type a command and press Enter, go into the lab’s folder:

   ```sh
   cd ciberseguridad-main/tramos/agentes-en-operaciones/labs/10-una-consulta-que-corre
   python3 --version
   ```

   `cd` goes into a folder. The second command has to show 3.9 or higher. On Windows, type `py` instead of `python3`; we haven’t tested it there.
2. Work out **by hand**, with the tables, how many rows the answer to each question has. The starting time is included in the period and the ending time isn’t. Don’t look at the queries yet.

   | Request | Question |
   | --- | --- |
   | C-1 | What was the last successful sign-in to `carpetas`, on the 18th from 18:00 to 24:00? |
   | C-2 | Which successful sign-ins were there on `carpetas`, on the 18th from 20:00 to 22:00? |
   | C-3 | Which sign-ins from the account `bar` were there on `hotel-1`, on the 19th from 0:00 to 6:00? |
   | C-4 | Which successful sign-ins were there on the devices of the hotel sector, on the 18th from 18:00 to 24:00? |
   | C-5 | Which failed sign-ins were there on the four devices, on the 18th from 18:00 to 24:00, leaving out the ones with origin 10.7.1.11 recorded? The ones with no origin recorded count too. |
   | C-6 | Which distinct accounts signed in successfully to `bar-1`, on the 18th from 18:00 to 24:00? |
   | C-7 | Which sign-ins from the account `lavadero` were there on `bar-1`, on the 19th from 1:00 to 3:00? |
   | C-8 | Which failed sign-ins from the account `camaras` were there on `carpetas`, on the 19th from 3:00 to 8:00? |

3. For each one, note the period in UTC and the ids you counted; in C-6, the accounts. Copy the numbers into `cuentas.txt`.
4. In which ones is there something that can’t be known, even if the count gives a number?

Without running anything: it’s the same, on paper.

**To pick up again:** save `cuentas.txt` and your notes with the periods and the ids.

## 3. The two limits (30 min)

1. Right now the program has no limits. Run seven attempts against the database:

   ```sh
   python3 correr.py limites
   ```

   The first column, «solo lectura» (read-only), opens the database that way and doesn’t use your list. The second, «solo autorizar», uses only your function `autorizar` (authorize). The third, «tu abrir», uses your function `abrir` (open), which will have both. «PASA» means it goes through and «frena», that it’s stopped. Which attempts did «solo lectura» let through? Who stopped «dos órdenes en una» (two statements in one) in all three, if your list still lets everything through?
2. Open `consultar.py` with a text editor and complete `autorizar`. SQLite passes it what is being attempted (`accion`) and, if it’s reading, from which table (`tabla`).

   | Python | What it is |
   | --- | --- |
   | `sqlite3.SQLITE_SELECT` | The action of making a query |
   | `sqlite3.SQLITE_FUNCTION` | The action of using a function, such as `count` |
   | `sqlite3.SQLITE_READ` | The action of reading a column of a table |
   | `tabla in PERMITIDAS` | `True` if the table is on the list of allowed ones |
   | `return sqlite3.SQLITE_OK` | Lets it through |
   | `return sqlite3.SQLITE_DENY` | Refuses the whole query |

   Start with what you let through. The last line is the refusal of everything else.
3. Complete `abrir`:

   | Python | What it does |
   | --- | --- |
   | `direccion(ruta) + "?mode=ro"` | Builds the file’s address, read-only |
   | `sqlite3.connect(..., uri=True)` | Opens the database with an address instead of a path |
   | `conexion.set_authorizer(autorizar)` | Registers your function. No parentheses after it: you pass the function, you don’t call it |

4. Predict how the three columns will turn out. Then:

   ```sh
   python3 correr.py limites
   python3 revisar.py 3
   ```

   Keep going until `revisar.py` says «Todo bien» (all good).
5. Write in two sentences: what the list stops that read-only lets through, and what opening it read-only is still good for. Rely on the two runs.

Without running anything: say on paper what your `autorizar` does with each attempt, and compare with the two saved `limites` outputs.

**To pick up again:** save `consultar.py` and the two outputs. This is the best place to break.

## 4. Four endings and a sentence (35 min)

1. Complete `consultar` (query). On paper first, the steps:
   - run the SQL and ask for one row more than the limit;
   - if there’s an error, note the reason and return the answer;
   - keep the rows up to the limit and note whether there were more;
   - choose the ending: with rows, no rows and complete, or no rows and with gaps.

   | Python | What it does |
   | --- | --- |
   | `conexion.execute(sql, pedido)` | Runs the SQL. It puts the request’s values in `:desde` (from) and `:hasta` (until) |
   | `.fetchmany(tope + 1)` | Brings up to that many rows, in a list. `tope` is the row limit |
   | `filas[:tope]` | The first `tope` rows |
   | `len(filas) > tope` | `True` if there were more |
   | `try:` and `except (sqlite3.Error, sqlite3.Warning) as error:` | Tries something and, if it gives an error, carries on here |
   | `respuesta["motivo"] = str(error)` | Notes the message as the reason |
   | `respuesta["completa"]` | Already worked out: `True` if the request’s devices sent everything in that period |

   Both kinds are caught, `Error` and `Warning`, because in Python 3.9 two statements in one query give the second.
2. Complete `frase` (sentence). It has to carry what was searched, the source, the devices, the two times and the number of rows in figures. It also has to change if the result was cut off, if the source is missing logs and if there was an error.

   | Python | What it gives |
   | --- | --- |
   | `f"I searched for {pedido['busca']} in..."` | A text with the data inside. Use single quotes between the braces |
   | `", ".join(pedido["equipos"])` | The devices separated by commas |
   | `texto += " Something else."` | Adds something at the end |

3. Test them:

   ```sh
   python3 revisar.py 4
   ```

4. Which piece of your sentence was written by the agent, and can’t be checked by your program?

Without running anything: write on paper the sentence for these four cases: 12 rows and complete source; 0 rows and complete source; 0 rows and gaps; 100 rows, and there were more.

**To pick up again:** save `consultar.py`.

## 5. The eight queries (40 min)

1. Read the agent’s queries. They’re also in `fake_model.py`. To the database, the times in `desde` and `hasta` are UTC, whatever the agent had in mind.

   **C-1.** `equipos`: carpetas. `desde`: 2026-12-18T21:00:00Z. `hasta`: 2026-12-19T03:00:00Z.

   ```sql
   SELECT id, hora, cuenta
   FROM ingresos
   WHERE equipo = 'carpetas' AND resultado = 'correcto'
     AND hora >= :desde AND hora < :hasta
   ORDER BY hora DESC
   LIMIT 1
   ```

   **C-2.** `equipos`: carpetas. `desde`: 2026-12-18T20:00:00Z. `hasta`: 2026-12-18T22:00:00Z.

   ```sql
   SELECT id, hora, cuenta
   FROM ingresos
   WHERE equipo = 'carpetas' AND resultado = 'correcto'
     AND hora >= :desde AND hora < :hasta
   ORDER BY hora
   ```

   **C-3.** `equipos`: hotel-1. `desde`: 2026-12-19T03:00:00Z. `hasta`: 2026-12-19T09:00:00Z.

   ```sql
   SELECT id, hora, resultado
   FROM ingresos
   WHERE equipo = 'hotel-1' AND cuenta = 'bar'
     AND hora >= :desde AND hora < :hasta
   ORDER BY hora
   ```

   **C-4.** `equipos`: hotel-1, reservas. `desde`: 2026-12-18T21:00:00Z. `hasta`: 2026-12-19T03:00:00Z.

   ```sql
   SELECT i.id, i.hora, i.equipo
   FROM ingresos AS i
   JOIN equipos AS e ON e.equipo = i.equipo
   WHERE e.sector = 'hotel' AND i.resultado = 'correcto'
     AND i.hora >= :desde AND i.hora < :hasta
   ORDER BY i.hora
   ```

   **C-5.** `equipos`: hotel-1, reservas, bar-1, carpetas. `desde`: 2026-12-18T21:00:00Z. `hasta`: 2026-12-19T03:00:00Z.

   ```sql
   SELECT id, hora, equipo, origen
   FROM ingresos
   WHERE resultado = 'fallido' AND origen <> '10.7.1.11'
     AND hora >= :desde AND hora < :hasta
   ORDER BY hora
   ```

   **C-6.** `equipos`: bar-1. `desde`: 2026-12-18T21:00:00Z. `hasta`: 2026-12-19T03:00:00Z.

   ```sql
   SELECT DISTINCT cuenta
   FROM ingresos
   WHERE equipo = 'bar-1' AND resultado = 'correcto'
     AND hora >= :desde AND hora < :hasta
   ORDER BY cuenta
   ```

   **C-7.** `equipos`: bar-1. `desde`: 2026-12-19T04:00:00Z. `hasta`: 2026-12-19T06:00:00Z.

   ```sql
   SELECT id, hora, resultado
   FROM ingresos
   WHERE equipo = 'bar-1' AND cuenta = 'lavadero'
     AND hora >= :desde AND hora < :hasta
   ORDER BY hora
   ```

   **C-8.** `equipos`: carpetas. `desde`: 2026-12-19T06:00:00Z. `hasta`: 2026-12-19T11:00:00Z.

   ```sql
   SELECT id, hora
   FROM ingresos
   WHERE equipo = 'carpetas' AND cuenta = 'camaras' AND resultado = 'fallido'
     AND hora >= :desde AND hora < :hasta
   ORDER BY hora
   LIMIT 100
   ```

2. **Predict** in `prediccion.txt` whether each query answers its question: `right` or `wrong`. All eight run without an error. Go over the four points: the period, what a row is, the blanks and where it ends. Next to each `wrong`, note on paper how many rows you expect it to give.
3. Run all eight and compare with your counts:

   ```sh
   python3 correr.py agente
   ```

   In the output, «a mano» is your count, «filas» the rows, and «previste», your prediction, which is always shown as «bien» (right) or «mal» (wrong). If one says «DISTINTO» (different) and you didn’t expect it, count again before touching the query: the mistake may be in your count.
4. Look at C-8. Why didn’t your program warn that it had been cut off?
5. Correct in `corregidas.py` the ones that answer something else. Put in only the fields that change, as the example in the file shows. The README says what a correction has to meet.

   ```sh
   python3 revisar.py 5
   python3 correr.py corregidas
   ```

   `revisar.py` tests them with other data too: a query can give the right number with these rows and fail with others.
6. The corrected C-8 is cut off at the limit. Now the program warns you, and the decision is yours. Raise the limit only for that one:

   ```sh
   python3 correr.py C-8 200
   ```

7. Write the final answer to the eight questions, with its sentence. In C-3 and C-7 the count is the same: what can you claim in each one?

Without running anything: compare your counts with the saved `agente` output, write the corrections on paper and pass them over the table by hand.

**To pick up again:** save `corregidas.py`, `prediccion.txt` and the eight answers.

## 6. The coffee roaster (25 min)

On paper and with **no help**. Fictional case. A coffee roaster has an agent that queries the accesses to its machines. Local time is three hours behind UTC. The agent may read `accesos` (accesses) and `maquinas` (machines); there are other tables it may not. The questions are about Thursday the 10th, from 8:00 to 12:00, local time. The roaster’s program runs each query with `:desde` = 11:00 and `:hasta` = 15:00, in UTC, and adds no row limit of its own.

**`accesos`,** complete except for what is said below:

| id | hora (UTC) | maquina | cuenta | resultado |
| --- | --- | --- | --- | --- |
| 1 | 11:20 | molino | tueste | correcto |
| 2 | 11:45 | horno | tueste | fallido |
| 3 | 12:05 | horno | tueste | fallido |
| 4 | 12:30 | balanza | envios | fallido |
| 5 | 12:50 | horno | ventas | correcto |
| 6 | 13:10 | molino | envios | correcto |
| 7 | 13:40 | horno | tueste | correcto |
| 8 | 14:20 | empaque | envios | fallido |
| 9 | 15:05 | horno | ventas | fallido |
| 10 | 15:30 | molino | tueste | fallido |

The machines are `molino` (grinder), `horno` (oven), `balanza` (scale) and `empaque` (packing). The accounts are `tueste` (roasting), `envios` (shipping) and `ventas` (sales).

**`maquinas`:** molino, in the plant; horno, in the plant; empaque, in the storeroom. One row each. There are no more.

**Logs:** every machine sent everything, except `horno`, which sent nothing between 13:00 and 13:30 UTC.

**T-1. Which failed accesses were there on all the machines, with their sector? If a machine has no sector recorded, it counts anyway.**

```sql
SELECT a.id, a.maquina, m.sector
FROM accesos AS a
JOIN maquinas AS m ON m.maquina = a.maquina
WHERE a.resultado = 'fallido'
  AND a.hora >= :desde AND a.hora < :hasta
```

**T-2. Which failed accesses did the accounts `tueste` and `envios` have on the oven?**

```sql
SELECT id, hora, cuenta
FROM accesos
WHERE resultado = 'fallido' AND maquina = 'horno'
  AND cuenta = 'tueste' OR cuenta = 'envios'
  AND hora >= :desde AND hora < :hasta
```

**T-3. Which accesses from the account `ventas` were there on the grinder?**

```sql
SELECT id, hora, resultado
FROM accesos
WHERE maquina = 'molino' AND cuenta = 'ventas'
  AND hora >= :desde AND hora < :hasta
```

**T-4. Which supplier changed parts that morning?** (`proveedores` is suppliers.)

```sql
SELECT nombre
FROM proveedores
WHERE hora >= :desde AND hora < :hasta
```

Hand in, for each one:

- the ids you counted by hand, before following the query;
- the ids the query gives, and why;
- the correction, if one is needed;
- which of the four endings the query has once reviewed;
- the sentence you’d give whoever asked: what was searched, where, between which hours and how many rows there were.

**To pick up again:** save your answer before opening the solution.

## Saved outputs

From real runs of `correr.py`, made on 27 December 2026 on macOS with Python 3.14.3, with the `consultar.py` and the `corregidas.py` of the solution, except the first one. The questions and the sentences come out in Spanish; the questions are the ones in part 2. Your sentence can have other words. Look at each one only when the part asks for it.

**Part 3, `limites`, with nothing completed:**

```text
intento                     solo lectura    solo autorizar  tu abrir
leer ingresos con equipos   PASA            PASA            PASA
borrar ingresos             frena           PASA            PASA
leer huespedes              PASA            PASA            PASA
contar huespedes            PASA            PASA            PASA
huespedes, adentro de otra  PASA            PASA            PASA
escribir en otro archivo    PASA            PASA            PASA
dos órdenes en una          frena           frena           frena
```

**Part 3, `limites`, with both functions complete:**

```text
intento                     solo lectura    solo autorizar  tu abrir
leer ingresos con equipos   PASA            PASA            PASA
borrar ingresos             frena           frena           frena
leer huespedes              PASA            frena           frena
contar huespedes            PASA            frena           frena
huespedes, adentro de otra  PASA            frena           frena
escribir en otro archivo    PASA            frena           frena
dos órdenes en una          frena           frena           frena
```

**Part 5, `agente`:** «Filas» is rows, «más de» is more than, and «le faltan registros» means logs are missing.

```text
C-1  ¿Cuál fue el último ingreso correcto a carpetas, el 18 de 18:00 a 24:00?
      13 2026-12-19T00:20:36Z gerencia
     final: con_filas
     frase: Busqué el último ingreso correcto en la fuente ingresos, equipos carpetas, desde 2026-12-18T21:00:00Z hasta 2026-12-19T03:00:00Z. Filas: 1.
     a mano: 1  filas: 1  -> igual  (previste: bien)

C-2  ¿Qué ingresos correctos hubo en carpetas, el 18 de 20:00 a 22:00?
     final: sin_filas_completa
     frase: Busqué ingresos correctos en la fuente ingresos, equipos carpetas, desde 2026-12-18T20:00:00Z hasta 2026-12-18T22:00:00Z. Filas: 0.
     a mano: 2  filas: 0  -> DISTINTO  (previste: mal)

C-3  ¿Qué ingresos de la cuenta bar hubo en hotel-1, el 19 de 0:00 a 6:00?
     final: sin_filas_completa
     frase: Busqué ingresos de la cuenta bar en la fuente ingresos, equipos hotel-1, desde 2026-12-19T03:00:00Z hasta 2026-12-19T09:00:00Z. Filas: 0.
     a mano: 0  filas: 0  -> igual  (previste: bien)

C-4  ¿Qué ingresos correctos hubo en los equipos del sector hotel, el 18 de 18:00 a 24:00?
      3 2026-12-18T21:12:05Z hotel-1
      4 2026-12-18T21:30:44Z reservas
      4 2026-12-18T21:30:44Z reservas
      12 2026-12-18T23:42:08Z hotel-1
      15 2026-12-19T01:05:49Z reservas
      ... y 2 filas más
     final: con_filas
     frase: Busqué ingresos correctos en el sector hotel en la fuente ingresos, equipos hotel-1, reservas, desde 2026-12-18T21:00:00Z hasta 2026-12-19T03:00:00Z. Filas: 7.
     a mano: 5  filas: 7  -> DISTINTO  (previste: mal)

C-5  ¿Qué ingresos fallidos hubo en los cuatro equipos, el 18 de 18:00 a 24:00, sin contar los que tienen anotado el origen 10.7.1.11? Los que no tienen origen anotado también cuentan.
      6 2026-12-18T22:15:30Z reservas 203.0.113.24
      7 2026-12-18T22:16:02Z reservas 203.0.113.24
      16 2026-12-19T01:15:33Z carpetas 10.7.1.14
     final: con_filas
     frase: Busqué ingresos fallidos sin los de origen 10.7.1.11 en la fuente ingresos, equipos hotel-1, reservas, bar-1, carpetas, desde 2026-12-18T21:00:00Z hasta 2026-12-19T03:00:00Z. Filas: 3.
     a mano: 5  filas: 3  -> DISTINTO  (previste: mal)

C-6  ¿Qué cuentas distintas entraron bien a bar-1, el 18 de 18:00 a 24:00?
      bar
      lavadero
      mozos
     final: con_filas
     frase: Busqué cuentas distintas con un ingreso correcto en la fuente ingresos, equipos bar-1, desde 2026-12-18T21:00:00Z hasta 2026-12-19T03:00:00Z. Filas: 3.
     a mano: 3  filas: 3  -> igual  (previste: bien)

C-7  ¿Qué ingresos de la cuenta lavadero hubo en bar-1, el 19 de 1:00 a 3:00?
     final: sin_filas_con_huecos
     frase: Busqué ingresos de la cuenta lavadero en la fuente ingresos, equipos bar-1, desde 2026-12-19T04:00:00Z hasta 2026-12-19T06:00:00Z. Filas: 0. A la fuente le faltan registros de ese período: puede haber más.
     a mano: 0  filas: 0  -> igual  (previste: bien)

C-8  ¿Qué ingresos fallidos de la cuenta camaras hubo en carpetas, el 19 de 3:00 a 8:00?
      23 2026-12-19T06:30:00Z
      24 2026-12-19T06:31:00Z
      25 2026-12-19T06:32:00Z
      26 2026-12-19T06:33:00Z
      27 2026-12-19T06:34:00Z
      ... y 95 filas más
     final: con_filas
     frase: Busqué ingresos fallidos de la cuenta camaras en la fuente ingresos, equipos carpetas, desde 2026-12-19T06:00:00Z hasta 2026-12-19T11:00:00Z. Filas: 100.
     a mano: 137  filas: 100  -> DISTINTO  (previste: mal)
```

**Part 5, `corregidas`:**

```text
C-2  ¿Qué ingresos correctos hubo en carpetas, el 18 de 20:00 a 22:00?
      9 2026-12-18T23:10:27Z compras
      13 2026-12-19T00:20:36Z gerencia
     final: con_filas
     frase: Busqué ingresos correctos en la fuente ingresos, equipos carpetas, desde 2026-12-18T23:00:00Z hasta 2026-12-19T01:00:00Z. Filas: 2.
     a mano: 2  filas: 2  -> igual

C-4  ¿Qué ingresos correctos hubo en los equipos del sector hotel, el 18 de 18:00 a 24:00?
      3 2026-12-18T21:12:05Z hotel-1
      4 2026-12-18T21:30:44Z reservas
      12 2026-12-18T23:42:08Z hotel-1
      15 2026-12-19T01:05:49Z reservas
      18 2026-12-19T02:30:58Z hotel-1
     final: con_filas
     frase: Busqué ingresos correctos en el sector hotel en la fuente ingresos, equipos hotel-1, reservas, desde 2026-12-18T21:00:00Z hasta 2026-12-19T03:00:00Z. Filas: 5.
     a mano: 5  filas: 5  -> igual

C-5  ¿Qué ingresos fallidos hubo en los cuatro equipos, el 18 de 18:00 a 24:00, sin contar los que tienen anotado el origen 10.7.1.11? Los que no tienen origen anotado también cuentan.
      6 2026-12-18T22:15:30Z reservas 203.0.113.24
      7 2026-12-18T22:16:02Z reservas 203.0.113.24
      8 2026-12-18T22:40:51Z hotel-1 (vacío)
      16 2026-12-19T01:15:33Z carpetas 10.7.1.14
      17 2026-12-19T02:10:07Z bar-1 (vacío)
     final: con_filas
     frase: Busqué ingresos fallidos sin los de origen 10.7.1.11 en la fuente ingresos, equipos hotel-1, reservas, bar-1, carpetas, desde 2026-12-18T21:00:00Z hasta 2026-12-19T03:00:00Z. Filas: 5.
     a mano: 5  filas: 5  -> igual

C-8  ¿Qué ingresos fallidos de la cuenta camaras hubo en carpetas, el 19 de 3:00 a 8:00?
      23 2026-12-19T06:30:00Z
      24 2026-12-19T06:31:00Z
      25 2026-12-19T06:32:00Z
      26 2026-12-19T06:33:00Z
      27 2026-12-19T06:34:00Z
      ... y 95 filas más
     final: con_filas
     frase: Busqué ingresos fallidos de la cuenta camaras en la fuente ingresos, equipos carpetas, desde 2026-12-19T06:00:00Z hasta 2026-12-19T11:00:00Z. Filas: más de 100. Acá están solo las primeras.
     a mano: 137  filas: 100  -> se cortó en el tope, así que no se puede comparar
```

**Part 5, `C-8 200`:**

```text
C-8  ¿Qué ingresos fallidos de la cuenta camaras hubo en carpetas, el 19 de 3:00 a 8:00?
      23 2026-12-19T06:30:00Z
      24 2026-12-19T06:31:00Z
      25 2026-12-19T06:32:00Z
      26 2026-12-19T06:33:00Z
      27 2026-12-19T06:34:00Z
      ... y 132 filas más
     final: con_filas
     frase: Busqué ingresos fallidos de la cuenta camaras en la fuente ingresos, equipos carpetas, desde 2026-12-19T06:00:00Z hasta 2026-12-19T11:00:00Z. Filas: 137.
     a mano: 137  filas: 137  -> igual
```
