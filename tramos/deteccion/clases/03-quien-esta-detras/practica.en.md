---
original: 4e5c378704ed
---
# Amancay’s identity table

The practice adds up to 180 minutes in six parts. You can stop at the end of any of them: the note “To pick up later” says what to keep. If you do it in two sessions, the best break is at the end of part 3.

**Help allowed: documentation** in parts 1 to 5: the class texts, the lab’s README and the linked pages. It’s for looking up how something is used, not for being given the result. In part 6, **no help**. Everything is free and needs no account.

**Before checking** write down what you expect to see. **Afterwards** compare and explain the difference. Close each part with something your evidence shows and something it doesn’t.

**Choose a route** and write it down:

- **With Linux or macOS:** you need Bash and Python 3.9 or later, which already includes SQLite. Nothing else gets installed. On Windows, WSL, the Linux that installs inside Windows, or a virtual machine with Linux will do.
- **Without that:** you do the same work on paper with the saved outputs at the end, and correct yourself with the solution. Next to each result write “read”, not “ran”.

All the data is made up. The programs read files from their own folder: none of them uses the network.

**If something fails, don’t go on to the next step.** Write down the command and the message, and look at “If something fails” in the README.

## 1. The reading and the papers (25 min)

1. Get the lab, if you don’t have it: `git clone --depth 1 https://github.com/pathsto/ciberseguridad`. Without `git`, on that same page, **Code** and **Download ZIP**. If you downloaded the ZIP, the first folder is called `ciberseguridad-main`. Then:

   ```sh
   cd ciberseguridad/tramos/deteccion/labs/03-identidades
   python3 --version
   bash preparar.sh
   ls trabajo
   ```

   `python3 --version` has to show 3.9 or a higher number. `preparar.sh` creates `trabajo/` (work), with the database already loaded and the files you’re going to complete.
2. Read the item “DHCP Servers” in §6.4.2.1 of NIST’s guide [SP 800-86](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-86.pdf). It’s on the page numbered 6-14 at the bottom, and it’s two or three sentences. Answer in your own words:
   - Which three pieces of data can be logged for each lease?
   - How far do they let you get: to a person, to an account or to a machine?
   - What does the guide ask you to be careful about?

   If the page doesn’t open, use the summary in the first reading and write that down.
3. **The case, fictional.** The Biblioteca Rodante Amancay lends books from a bus and has a main building. Irene Paz, Tomás Luna and Rocío Vera work there. There is a service that makes backups, `copias`, and an AI agent that tidies the catalogue, `asistente-catalogo`. The computer in the main building is `puesto-1` and the one on the bus, `bibliobus`; `archivos` (files), `catalogo` (catalogue) and `agentes` (agents) are servers. The accounts and addresses belong to this lab only. These are the three papers that say who had each name:

   ```sh
   python3 amancay.py mostrar datos/altas.csv
   python3 amancay.py mostrar datos/prestamos.csv
   python3 amancay.py mostrar datos/permisos.csv
   ```

   | File | What it brings | Time |
   | --- | --- | --- |
   | `altas.csv` | When each account was opened (`alta`) or closed (`baja`), and whose it is (`de_quien`) | Local, `-03:00` |
   | `prestamos.csv` | Which machine (`equipo`) had each address | UTC |
   | `permisos.csv` | Which permission the agent received, who requested it (`pidio`) and until when | UTC |

   Three notes (`nota`) matter. `M3`: “Irene, Tomás and Rocío use it, without writing down when.” `M7`: “A single person uses it at a time.” `M11`: “With a new password.” In the column `fuente` (source) are the four logs: `ingresos` (sign-ins), `base` (changes in the catalogue database), `flujos` (flows: the connections that go out to the internet) and `agente` (agent).
4. Look at the events. The table `eventos` already brings the four logs together in the same columns: time, source, machine, who acted (`actor`), on whose behalf (`en_nombre_de`), origin, action and object. `consultar` runs an SQL query, and can’t change anything:

   ```sh
   python3 amancay.py consultar "SELECT id, hora, fuente, equipo, actor, en_nombre_de, origen, accion, objeto FROM eventos WHERE accion <> 'señal' ORDER BY hora, id"
   python3 amancay.py consultar "SELECT accion = 'señal' AS es_señal, COUNT(*) AS filas FROM eventos GROUP BY es_señal"
   ```

   The actions are signing in (`ingreso`), changing (`cambiar`), connecting (`conexión`), reading (`leer`) and deleting (`borrar`). `origen` (origin) is the address the action came from, if the line says so. The flows know nothing about accounts: there `actor` is empty and the only name is that address. In the agent’s log, `en_nombre_de` holds the number of a permission; in other logs it may hold the person directly. In the second output, `es_señal` asks whether the row is a signal: 1 means yes and 0 means no. The 432 signals come from six pairs of source and machine over 72 hours: 6 × 72.
5. The `id` is the file and the line the event came from, and `original` keeps that line. Ask for one:

   ```sh
   python3 amancay.py consultar "SELECT original FROM eventos WHERE id = 'agente.jsonl:16'"
   ```

6. **Predict**, without completing anything yet: how many different names lead to Irene, adding up all the sources? Which name means different things in two sources?

**To pick up later:** keep your answers and your two predictions.

## 2. Completing the table by hand (45 min)

1. Open `trabajo/identidades.csv` with a text editor. It has the header and three rows already done, one from each paper. Notice where each piece of data comes from:

   ```text
   irene-paz,ingresos,ipaz,2026-03-02T12:00:00Z,
   puesto-1,flujos,10.6.1.20,2026-11-30T11:00:00Z,2026-12-01T21:00:00Z
   irene-paz,agente,P-21,2026-12-01T13:00:00Z,2026-12-01T15:00:00Z
   ```

   The first comes from `altas.csv`: 09:00 in local time is 12:00 UTC, because you add three hours. The account was never closed, so `hasta` stays empty, and the row ends in a comma.
2. Add the missing ones, one per line, for all the names in the three papers. The identities are written as in the first two lines of the file. The account several people use goes in a single row, with the mark `(compartida)` (shared).
3. **Before checking**, write down how many rows you ended up with and which one you’re least sure of.

   ```sh
   bash check.sh tabla
   ```

   It says which name to review and which part, not the answer. The order of the rows doesn’t matter. When everything is right it says that the names and the periods agree with the papers (“coinciden con los papeles”); that doesn’t mean the papers tell the truth.
4. When it’s right, load it into the database:

   ```sh
   python3 amancay.py cargar trabajo/identidades.csv
   python3 amancay.py consultar "SELECT * FROM identidades ORDER BY identidad, fuente"
   ```

   `cargar` (load) replaces what was in the table `identidades`. An empty `hasta` is saved as `NULL`.
5. Answer: why does `fichas` have two rows in the sign-ins and isn’t marked as shared, if two people used it?

Without Linux or macOS: write the table on paper with **outputs A**. The identities are `irene-paz`, `tomas-luna`, `rocio-vera`, `copias`, `asistente-catalogo`, `puesto-1`, `bibliobus` and `mostrador (compartida)`.

**To pick up later:** keep `identidades.csv`.

## 3. Twelve predictions (20 min)

There are twelve events in `trabajo/prediccion.csv`. Look for each one in the output from part 1 and complete, **using only your identity table**:

- `quien` (who): the identity of whoever acted. The name you look up is `actor` and, if it’s empty, `origen`. If it can’t be joined with anyone, `ninguna` (none). If it’s the shared account, `mostrador (compartida)`.
- `a_pedido_de` (at whose request): the identity of whoever requested it, if `en_nombre_de` has something. If not, leave it empty.

Alongside, on paper, write down the row of the table you relied on and the group: one identity, no identity or doubtful.

**Don’t run `check.sh` yet.** First write how many of the twelve go to each group and in which ones you had to look at the time more carefully. Then:

```sh
bash check.sh prediccion
```

If one doesn’t match, don’t change the answer right away. Look for which rule from the readings you didn’t apply, and write it down.

Without Linux or macOS: make the same table on paper, with the columns `id`, `quien` and `a_pedido_de`, for these twelve events from **outputs A**: `ingresos.log:41`, `base.csv:15`, `ingresos.log:48`, `agente.jsonl:16`, `base.csv:17`, `flujos.csv:22`, `flujos.csv:24`, `ingresos.log:115`, `ingresos.log:119`, `flujos.csv:42`, `agente.jsonl:44` and `base.csv:64`. Compare with part 3 of the solution only when you’ve finished all twelve.

**To pick up later:** keep `prediccion.csv` and the rules you wrote down. This is a good place to stop.

## 4. The join in SQL (40 min)

1. Open `trabajo/union.sql`. It has the result’s columns and the `CASE`, which picks a text according to the first condition that is met. The texts are `sin identidad` (no identity), `dudoso` (doubtful) and `una identidad` (one identity). `LIKE '%(compartida)'` means “ends in (compartida)”. The conditions of the two joins are missing; the comments say where.
2. Run as it is, without completing it, it joins each event with all the identities in its source. How many rows will it give: more, fewer or the same as the 20 events? Check it. `unidos` (joined) is the name you can use to query what your `union.sql` gives:

   ```sh
   python3 amancay.py consultar "SELECT COUNT(*) AS filas, COUNT(DISTINCT id) AS eventos FROM unidos"
   ```

   `filas` are the rows.
3. Complete the first join, the one for whoever acted, with the missing conditions. Look at the result and compare the twelve events with your prediction:

   ```sh
   python3 amancay.py consultar trabajo/union.sql
   ```

4. Complete the second join, the one for whoever requested it.
5. **The control count.** First write what these three queries have to give for the count to add up:

   ```sh
   python3 amancay.py consultar "SELECT COUNT(*) AS eventos FROM eventos WHERE accion <> 'señal'"
   python3 amancay.py consultar "SELECT COUNT(*) AS filas, COUNT(DISTINCT id) AS eventos FROM unidos"
   python3 amancay.py consultar "SELECT grupo, COUNT(*) AS eventos FROM unidos GROUP BY grupo"
   ```

6. Check the join:

   ```sh
   bash check.sh union
   ```

   It tries it with Amancay’s events and with another 40 made-up databases, which bring cases at the borders. If one fails, it says which case it is.
7. Ask for everything that leads to Irene, no matter how each source named her:

   ```sh
   python3 amancay.py consultar "SELECT u.id, e.hora, e.fuente, e.actor, u.a_pedido_de FROM unidos AS u JOIN eventos AS e ON e.id = u.id WHERE u.quien = 'irene-paz' OR u.a_pedido_de = 'irene-paz' ORDER BY e.hora"
   ```

   Which of those rows can you sum up as “Irene’s account did it”, and which one can’t you?
8. **Break it on purpose.** Keep a copy with `cp trabajo/union.sql trabajo/union-buena.sql`. Make one change at a time in the first join of `trabajo/union.sql`, **predict** what changes in the control count and run the queries from step 5 again:
   - `e.hora < a.hasta` becomes `e.hora <= a.hasta`;
   - `(a.hasta IS NULL OR e.hora < a.hasta)` becomes `e.hora < a.hasta`;
   - `a.fuente = e.fuente` becomes `1 = 1`, which is always met. Look also at what comes out for `base.csv:17`.

   Before each change and when you finish, go back to the good one with `cp trabajo/union-buena.sql trabajo/union.sql`. Which of the three mistakes **doesn’t** show when you compare rows with events?

Without Linux or macOS: write the two joins on paper, and compare with the outputs in the solution.

**To pick up later:** keep `union.sql`, the control count and your three predictions.

## 5. Breaking the table (20 min)

Now the query stays right and the mistake is in the data.

1. Make a copy: `cp trabajo/identidades.csv trabajo/otra.csv`. In `otra.csv` (other), in the two rows for `fichas` in the sign-ins, change the time of the change of owner, `2026-12-02T13:00:00Z`, to `2026-12-02T10:00:00Z`. That’s what you get if someone copies the local time without converting it.
2. **Predict** what the control count will say and who will appear in `ingresos.log:115`. Then:

   ```sh
   python3 amancay.py cargar trabajo/otra.csv
   python3 amancay.py consultar "SELECT COUNT(*) AS filas, COUNT(DISTINCT id) AS eventos FROM unidos"
   python3 amancay.py consultar "SELECT id, quien FROM unidos WHERE id IN ('ingresos.log:115', 'ingresos.log:119') ORDER BY id, quien"
   ```

3. Copy the good table to `otra.csv` again. This time delete Rocío’s `hasta` for `fichas` in the sign-ins, as if nobody had written down that it was closed, and run the same three commands.
4. `pisados.sql` (overlapping) compares the identity table with itself and shows the pairs of periods that overlap. Open it and look for the two conditions on the times. Run it with this table:

   ```sh
   python3 amancay.py consultar pisados.sql
   ```

   Would the control count have found it if nobody had used `fichas` after the change?
5. Load the good table again and check that everything is as it was before:

   ```sh
   python3 amancay.py cargar trabajo/identidades.csv
   python3 amancay.py consultar pisados.sql
   bash check.sh
   ```

6. Write in two sentences what the control count finds, what `pisados.sql` finds and what neither of them finds.

Without Linux or macOS: make the predictions with the table on paper, and compare with the solution.

**To pick up later:** keep your two sentences.

## 6. The bird observatory (30 min)

Both routes do this part the same way, on paper and with **no help**. Fictional case.

Ada, Bruno and Delia work at a bird observatory. It’s 21 September 2026, and all the times are in UTC. This is what is known about the names:

| Source | Name | What the papers say |
| --- | --- | --- |
| door | card 14 | Bruno had it since July. He returned it on the 21st at 12:00. Ada received it on the 21st at 15:00 |
| door | card 30 | It says “Visitors”. Whoever takes it signs the notebook, and nobody uses it without signing. On the 21st these signed: Delia, from 10:00 to 11:00; Ada, from 13:00 to 14:30; and Bruno, from 14:00 to 15:00 |
| station | `bruno` | It was created for Bruno in March. The password is stuck to the monitor: all three use it, without writing down when |
| station | `delia` | It was created for Delia in March. Only she has the password |
| agent | `avisador` | AI agent that sends notices, since May |
| agent | permission K-3 | Delia requested it. It holds on the 21st, from 9:00 to 13:00 |

And these are the day’s events:

| | Time | Source | Actor | On behalf of | What happened |
| --- | --- | --- | --- | --- | --- |
| 1 | 10:20 | door | card 30 | | Opened the ringing room |
| 2 | 10:41 | station | `bruno` | | Changed count 7 |
| 3 | 12:00 | door | card 14 | | Opened the storeroom |
| 4 | 12:30 | agent | `avisador` | K-3 | Sent notice 12 |
| 5 | 14:10 | door | card 30 | | Opened the storeroom |
| 6 | 14:40 | agent | `avisador` | K-3 | Read count 7 |
| 7 | 16:05 | station | `delia` | | Changed count 9 |

Hand in:

1. the rows of the identity table for card 30 and for the account `bruno`;
2. for each event, who acted, at whose request and the group, with the piece of data that decides it;
3. the control count;
4. what the SQL join would give with event 5, what you would find out and where you put it if it can’t be found out;
5. a sentence about event 7 that can be supported. Delia was on leave that day;
6. your answer to this comment: “Card 30 is shared, because it says Visitors. The account `bruno` is Bruno’s, because it was created for him.”

**To pick up later:** keep your answer before opening the solution.

## Saved outputs

These are real outputs from this lab, run on 23 December 2026 on macOS with Python 3.14.3 and SQLite 3.53.4. `probar.sh` compares them with what comes out on Ubuntu every time the lab changes. The data is always the same, so on your machine they have to match.

**Outputs A.** The papers and the events:

```text
$ python3 amancay.py mostrar datos/altas.csv
id   hora                       movimiento  fuente    cuenta              de_quien                   nota
M1   2026-03-02T09:00:00-03:00  alta        ingresos  ipaz                Irene Paz                  -
M2   2026-03-02T09:00:00-03:00  alta        ingresos  tluna               Tomás Luna                 -
M3   2026-03-02T09:00:00-03:00  alta        ingresos  mostrador           Mostrador                  La usan Irene, Tomás y Rocío, sin anotar cuándo
M4   2026-03-02T09:00:00-03:00  alta        ingresos  copias              Servicio de copias         -
M5   2026-03-02T09:00:00-03:00  alta        base      irene               Irene Paz                  -
M6   2026-03-02T09:00:00-03:00  alta        base      rocio               Rocío Vera                 -
M7   2026-08-03T09:00:00-03:00  alta        ingresos  fichas              Rocío Vera                 La usa una sola persona por vez
M8   2026-10-01T09:00:00-03:00  alta        base      fichas              Agente asistente-catalogo  -
M9   2026-10-01T09:00:00-03:00  alta        agente    asistente-catalogo  Agente asistente-catalogo  -
M10  2026-12-02T10:00:00-03:00  baja        ingresos  fichas              Rocío Vera                 Le pasa las fichas a Tomás
M11  2026-12-02T10:00:00-03:00  alta        ingresos  fichas              Tomás Luna                 Con contraseña nueva
M12  2026-12-02T18:00:00-03:00  baja        base      rocio               Rocío Vera                 -
(12 filas)

$ python3 amancay.py mostrar datos/prestamos.csv
id  direccion  mac                equipo     desde                 hasta
D1  10.6.1.20  00:00:5e:00:53:11  puesto-1   2026-11-30T11:00:00Z  2026-12-01T21:00:00Z
D2  10.6.1.20  00:00:5e:00:53:12  bibliobus  2026-12-01T22:30:00Z  2026-12-03T15:00:00Z
D3  10.6.1.21  00:00:5e:00:53:11  puesto-1   2026-12-01T22:40:00Z  -
D4  10.6.1.22  00:00:5e:00:53:12  bibliobus  2026-12-03T15:05:00Z  -
(4 filas)

$ python3 amancay.py mostrar datos/permisos.csv
permiso  agente              pidio             desde                 hasta
P-21     asistente-catalogo  Irene Paz         2026-12-01T13:00:00Z  2026-12-01T15:00:00Z
P-22     asistente-catalogo  Tomás Luna        2026-12-03T13:00:00Z  2026-12-03T14:00:00Z
P-23     asistente-catalogo  Cuenta mostrador  2026-12-02T17:00:00Z  2026-12-02T18:00:00Z
(3 filas)

The events, without the signals:
id                hora                  fuente    equipo     actor               en_nombre_de  origen     accion    objeto
ingresos.log:19   2026-12-01T05:00:00Z  ingresos  archivos   copias              NULL          NULL       ingreso   NULL
ingresos.log:41   2026-12-01T12:05:10Z  ingresos  puesto-1   ipaz                NULL          NULL       ingreso   NULL
base.csv:15       2026-12-01T13:40:00Z  base      catalogo   irene               NULL          NULL       cambiar   socio 118
ingresos.log:48   2026-12-01T14:20:00Z  ingresos  puesto-1   mostrador           NULL          NULL       ingreso   NULL
agente.jsonl:16   2026-12-01T14:30:00Z  agente    agentes    asistente-catalogo  P-21          NULL       cambiar   ficha 0417
base.csv:17       2026-12-01T14:30:05Z  base      catalogo   fichas              NULL          NULL       cambiar   ficha 0417
flujos.csv:22     2026-12-01T20:50:00Z  flujos    router     NULL                NULL          10.6.1.20  conexión  198.51.100.7:443
flujos.csv:24     2026-12-01T21:40:00Z  flujos    router     NULL                NULL          10.6.1.20  conexión  198.51.100.7:443
ingresos.log:115  2026-12-02T12:41:07Z  ingresos  archivos   fichas              NULL          10.6.1.20  ingreso   NULL
ingresos.log:119  2026-12-02T13:00:00Z  ingresos  bibliobus  fichas              NULL          NULL       ingreso   NULL
flujos.csv:42     2026-12-02T14:10:00Z  flujos    router     NULL                NULL          10.6.1.20  conexión  198.51.100.7:443
agente.jsonl:44   2026-12-02T17:30:00Z  agente    agentes    asistente-catalogo  P-23          NULL       leer      ficha 0555
ingresos.log:168  2026-12-03T05:00:00Z  ingresos  archivos   copias              NULL          NULL       ingreso   NULL
ingresos.log:169  2026-12-03T05:00:00Z  ingresos  archivos   copias              NULL          NULL       ingreso   NULL
base.csv:61       2026-12-03T09:00:00Z  base      catalogo   NULL                NULL          NULL       borrar    temporales
base.csv:64       2026-12-03T11:15:00Z  base      catalogo   rocio               NULL          NULL       borrar    reserva 52
agente.jsonl:65   2026-12-03T13:30:00Z  agente    agentes    asistente-catalogo  P-22          NULL       leer      ficha 0932
agente.jsonl:66   2026-12-03T14:00:00Z  agente    agentes    asistente-catalogo  P-22          NULL       cambiar   ficha 0932
flujos.csv:68     2026-12-03T15:30:00Z  flujos    router     NULL                NULL          10.6.1.21  conexión  198.51.100.7:443
ingresos.log:209  2026-12-03T18:10:30Z  ingresos  bibliobus  mostrador           NULL          NULL       ingreso   NULL
(20 filas)

The signals and the events:
es_señal  filas
0         20
1         432
(2 filas)

The original line of agente.jsonl:16:
original
{"hora": "2026-12-01T14:30:00Z", "agente": "asistente-catalogo", "permiso": "P-21", "accion": "cambiar", "objeto": "ficha 0417", "resultado": "éxito"}
(1 fila)
```
