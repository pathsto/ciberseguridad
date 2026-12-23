---
original: 22a464f6a50b
---
# Six questions and a week with gaps

The practice adds up to 175 minutes in seven parts. You can stop at the end of any of them: the “To pick up again” note says what to save. If you do it in two sessions, the best place to stop is the end of part 3.

**Help allowed: documentation** in parts 1 to 6: the texts of the class, the lab’s README, the SQLite documentation and the NCSC guidance. It’s for looking up how something is used, not for being given the result. In part 7, **no help**. Everything is free and needs no account.

**Before checking**, write what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence shows and something it doesn’t.

**Choose a route** and write it down:

- **With Linux or macOS:** you need Bash and Python 3.9 or later, which already brings SQLite. Nothing else gets installed. On Windows, a virtual machine with Linux or WSL, the Linux that is installed inside Windows, will do.
- **Without that:** you do the same work on paper and use the saved output at the end. Next to each result write “read”, not “run”.

All the data is invented. Nothing uses the network after downloading the lab.

**If something fails, don’t go on to the next step.** Write down the command and the message, and look at “If something fails” in the README.

## The case

**Fictional case.** The Biblioteca Rodante Amancay is a travelling library that lends books at a main site and on a bus. Irene Paz, Tomás Luna and Rocío Vera work there. There’s also an account they share, `mostrador` (front desk); a service that copies files every hour, `copias`; and an AI agent that tidies the catalogue, `asistente-catalogo`.

The logs are from the week of Monday 9 to Sunday 15 November 2026. All times are in UTC, and “Tuesday” means Tuesday in UTC. This is the card for each source:

| Source | Machines that should be sending | Since | What it records | What it doesn’t record |
| --- | --- | --- | --- | --- |
| `ingresos` (sign-ins) | `archivos`, `bibliobus`, `catalogo`, `puesto-1`, `puesto-2` | Monday 9 | Each sign-in, with its account, and each use of `sudo`, which runs a command with administrator permissions | Which files are opened after signing in |
| `flujos` (flows) | `router` | Monday 9 | Each connection going out to the internet: to which address and port | Which machine it came from, and what happens inside the library |
| `base` (database) | `catalogo` | Wednesday 11 | Each change in the database tables: which account and which record | Queries that only read |
| `agente` (agent) | `agentes` | Monday 9 | Each file `asistente-catalogo` reads: which one and at whose request | The changes it makes in the database, or what people do |

`archivos` holds the shared documents and `catalogo`, the book database. `bibliobus` is the computer on the bus.

The **six questions**:

1. Who read `archivos:/listas/socios.csv` on Tuesday 10?
2. Which accounts signed in to `archivos` on Wednesday 11, between 02:00 and 07:00?
3. Which accounts signed in to `archivos` on Thursday 12, between 02:00 and 07:00?
4. Which accounts used `sudo` on `puesto-1`, `puesto-2` and `bibliobus` in the whole week?
5. Which accounts changed the record `libros/1482` between Monday 9 and Thursday 12?
6. How many connections went out to `198.51.100.7:443` on Friday 13?

In every time range, the first hour is included and the last is not: from 02:00 to 07:00 is five hours.

## 1. Start from the questions (20 min)

1. Read steps **A** and **D** of [Introduction to logging for security purposes](https://www.ncsc.gov.uk/guidance/introduction-logging-security-purposes), from the NCSC. They open with “Show”. In the tables of step A read the column of questions and choose three rows. Answer in your own words and copy the short phrase you rely on:
   - What does step A start with: the questions or the tools?
   - Which sources does it suggest for “Who has viewed or downloaded a specific document?”?
   - What two ways does step D give of finding out that a log stopped arriving?
2. Get the lab, if you don’t have it: `git clone --depth 1 https://github.com/pathsto/ciberseguridad`. Without `git`, on that same page, **Code** and **Download ZIP**. If you downloaded the ZIP, the first folder is called `ciberseguridad-main`. Then:

   ```sh
   cd ciberseguridad/tramos/deteccion/labs/01-que-puede-contestar
   python3 --version
   bash preparar.sh
   ls trabajo
   ```

   `python3 --version` has to show 3.9 or a higher number. `preparar.sh` creates `trabajo/`, with two SQLite databases: `semana.db`, the one for this case, and `otra.db`, for part 6.

**To pick up again:** save your three answers.

## 2. Before counting (25 min)

Don’t query the database yet. Using the card for the sources, build a table with one row per question:

| | Source and field that answer it | Machines in the question | Since which day are there logs? | My prediction | What I’d have to check |
| --- | --- | --- | --- | --- | --- |

- The prediction is “it can be answered”, “partly” or “it cannot be answered”.
- In the last column, which count would make you change your mind.
- Two questions can already be decided in part from the card alone. Which ones, and which part is left out?
- Questions 2 and 3 are the same, except for the day. What would have to happen for their answers to be different?

**To pick up again:** save the table. Don’t change it later: in part 5 you compare against it.

## 3. What should be there (40 min)

The database has three tables:

- `eventos` (events): one row per line received. In this part you use `fuente` (source), `equipo` (machine), `hora` (time), `accion` (action) and `repite` (repeats). The signal is one more row, with `accion` set to “señal”. If a line is the same as an earlier one, leaving out the arrival time, `repite` holds the `id` of the first; if not, it’s empty (`NULL`).
- `esperados` (expected): the card’s eight pairs of source and machine, with `desde` (since), their first hour.
- `horas` (hours): the 168 hours of the week, written like `2026-11-09T00`.

`consultar.py` takes a database and a query, or a `.sql` file, and shows the result. It opens the database read-only, so you can’t break anything.

1. **Count what arrived.** A week has 168 hours. **Predict** how many signals there should be from each pair and run the query that’s already written:

   ```sh
   cat consultas/cuenta.sql
   python3 consultar.py trabajo/semana.db consultas/cuenta.sql
   ```

   How many rows come out and how many did you expect? Which numbers aren’t 168? Don’t explain them yet: write them down.
2. **Look for who’s missing.** `EXCEPT` returns the rows of the first query that aren’t in the second:

   ```sh
   python3 consultar.py trabajo/semana.db "SELECT fuente, equipo FROM esperados EXCEPT SELECT fuente, equipo FROM eventos"
   ```

   Why didn’t step 1 show it?
3. **Look for the missing hours.** Open `trabajo/huecos.sql` with a text editor and complete the three `____`:
   - from which hour each pair is asked for data (remember `base`);
   - what each event’s hour is compared with, `substr(v.hora, 1, 13)`, which keeps the first 13 characters: `2026-11-09T14`;
   - which rows you want to see: those with no signal. Add `AND e.equipo <> '…'` with the machine from step 2, so that its 168 hours don’t hide the rest.

   ```sh
   python3 consultar.py trabajo/semana.db trabajo/huecos.sql
   ```

   Five rows have to come out, one after another. If you get 53, the first `____` isn’t looking at since when each source is expected.
4. **Look for the quiet hours.** On `archivos`, the `copias` service signs in every hour. Copy the file, `cp trabajo/huecos.sql trabajo/tranquilas.sql`, and work on the copy. Change only the `HAVING` to see the hours of `archivos` that **have a signal and have no events**. How many are there?
5. Put the five hours from step 3 side by side with those from step 4. If there were no signals, what would you see in each case?
6. In `trabajo/respuestas.txt`, fill in the lines `nunca` (never), `sin-datos` (no data) and `tranquilas` (quiet). The start of the file shows the format. “Desde” is the first hour of the problem and “hasta”, the first one that no longer has it.

Without Linux or macOS: **output A**.

**To pick up again:** save `respuestas.txt`, `huecos.sql` and `tranquilas.sql`. This is a good place to stop.

## 4. What arrived late and what arrived twice (25 min)

1. **Measure the delay.** `julianday()` turns a time into a number of days: the subtraction of two, times 24, gives hours.

   ```sh
   cat consultas/demora.sql
   python3 consultar.py trabajo/semana.db consultas/demora.sql
   ```

2. One of the pairs stands out. Write a query that shows **which event hours** have lines with a delay of more than two hours, and when the first and the last arrived. You can start from `demora.sql`: group by `substr(hora, 1, 13)`, leave out the repeated ones and add to the `WHERE` that the delay is greater than 2.
3. **Go back to Friday.** Imagine you search for gaps on Friday 13 at 18:30. In `huecos.sql`, add the condition `AND h.hora < '2026-11-13T18'` to the `JOIN` with `horas`, and `AND v.hora_llegada <= '2026-11-13T18:30:00Z'` to the `LEFT JOIN`. **Predict** which new rows appear, and run it. What would you have answered that day about `puesto-2`? When you finish, take those two conditions out of `huecos.sql`: in part 6 you’ll use it with another week.
4. **Look for what’s repeated.** Count the rows with `repite IS NOT NULL` by source, machine and hour. Then look at that whole hour:

   ```sh
   python3 consultar.py trabajo/semana.db "SELECT id, hora, hora_llegada, accion, objeto, repite FROM eventos WHERE fuente = 'flujos' AND hora LIKE '2026-11-13T15%' ORDER BY hora, hora_llegada"
   ```

   Are they new events or the same batch again? Say which line makes you decide.
5. Complete `tarde` (late) and `repetido` (repeated) in `respuestas.txt`. Before checking, write down which line you trust least:

   ```sh
   bash check.sh semana
   ```

   It says which value to review, not the answer.

Without Linux or macOS: **output B**.

**To pick up again:** save what you corrected.

## 5. The six answers (25 min)

For each question write:

- the **answer**: “it can be answered”, “partly”, with the part, or “it cannot be answered”;
- what the logs **do answer**, if they answer anything;
- the **count that supports it**: the query, and how many signals and how many events it gave;
- one thing that count **doesn’t** show.

You write the queries. For example, for question 1:

```sh
python3 consultar.py trabajo/semana.db "SELECT hora, actor, en_nombre_de, accion, objeto FROM eventos WHERE objeto LIKE '%socios.csv' AND hora LIKE '2026-11-10%'"
```

`actor` is the account that did the action and `en_nombre_de` (on behalf of), whoever asked the agent for it.

A query that returns zero rows is evidence only if next to it goes the count of signals from that source, that machine and those hours. When you finish, compare with your table from part 2: which prediction changed, and which count changed it?

Without Linux or macOS: **output C**.

**To pick up again:** save the six answers before opening the solution.

## 6. Another week (20 min)

`trabajo/otra.db` is another week at the same library, with other problems. In each round the machines, the days and how many hours they last change. **Any one of the five may be missing.**

1. Use your queries from parts 3 and 4 with `trabajo/otra.db`. Notice which names written by hand you have to change. `catalogo` sends in two sources: if the missing pair is one of those, leave it out by `fuente` and by `equipo`, so as not to hide the other.
2. Complete `trabajo/otra.txt`. Where there’s nothing, write `ninguno` or `none`. “Tranquilas” are always those of `archivos`, and “tarde” means more than two hours.
3. Write down what you expect and run `bash check.sh otra`.

Without Linux or macOS: **output D**, which has round 3.

**To pick up again:** save `otra.txt` and the round number, which is in `trabajo/numero.txt`.

## 7. The night at the sanctuary (20 min)

Both routes do this part the same way, on paper and with **no help**. Fictional case.

A bird sanctuary has doors with a card reader, two photo servers and a motion sensor. Each machine sends one signal per hour. You looked at the logs on Sunday at 10:00 UTC, and the night that matters goes from 20:00 on Saturday to 02:00 on Sunday: six hours. The table was written for the class; it’s not a program’s output.

| Source | Machine | What it records | Signals | Events |
| --- | --- | --- | --- | --- |
| doors | `lector-1` | Each opening, with the card | 6 | 21:10 and 21:25, card T-07 |
| doors | `lector-2` | Each opening, with the card | 4: those of 23 and 00 are missing | 22:40, card T-12 |
| downloads | `fotos` | Each download, with the account | 6 | None |
| downloads | `fotos-viejo` | Each download, with the account | 0 in the whole week | None |
| motion | `pasillo` | Each movement, without saying who | 7 | 20:14, 22:41 and 22:41 |

The `pasillo` lines from 22:00 (`movimiento` is a movement):

```text
hora                  hora_llegada          accion
2026-11-14T22:00:03Z  2026-11-14T22:00:09Z  señal
2026-11-14T22:41:30Z  2026-11-14T22:41:36Z  movimiento
2026-11-14T22:00:03Z  2026-11-14T23:15:02Z  señal
2026-11-14T22:41:30Z  2026-11-14T23:15:02Z  movimiento
```

Someone wrote this summary: “Quiet night. At 23:30 nobody opened door 2, no photos were downloaded, there were three movements in the corridor and Bruno, who has card T-07, came in twice.”

Hand in:

- an answer for each of these questions, with its part, its reason and its count: which cards opened door 1; whether anyone opened door 2 at 23:30; whether photos were downloaded that night; how many movements `pasillo` recorded;
- the summary, corrected sentence by sentence;
- the first fix you’d ask for in the logs, and which question it helps.

**To pick up again:** save your work before opening the solution.

## Saved output

These are real outputs from this lab, run with Python 3.14.3 and SQLite 3.53.4 on macOS on December 23, 2026. `probar.sh` checks on Ubuntu that they still come out the same.

**Output A.** The count by source and machine; which one is missing; the hours with no signal, leaving `bibliobus` out, and the quiet hours of `archivos`:

```text
fuente    equipo    senales  eventos  repetidas
agente    agentes   168      32       0
base      catalogo  120      25       0
flujos    router    169      222      5
ingresos  archivos  163      159      0
ingresos  catalogo  168      6        0
ingresos  puesto-1  168      29       0
ingresos  puesto-2  168      31       0
(7 filas)
```

```text
fuente    equipo
ingresos  bibliobus
(1 fila)
```

```text
fuente    equipo    hora           senales  eventos
ingresos  archivos  2026-11-12T02  0        0
ingresos  archivos  2026-11-12T03  0        0
ingresos  archivos  2026-11-12T04  0        0
ingresos  archivos  2026-11-12T05  0        0
ingresos  archivos  2026-11-12T06  0        0
(5 filas)
```

```text
fuente    equipo    hora           senales  eventos
ingresos  archivos  2026-11-11T02  1        0
ingresos  archivos  2026-11-11T03  1        0
ingresos  archivos  2026-11-11T04  1        0
ingresos  archivos  2026-11-11T05  1        0
ingresos  archivos  2026-11-11T06  1        0
(5 filas)
```

**Output B.** The delay; the event hours of the late lines; the gaps as seen on Friday at 18:30, and the `router` lines from 15:00:

```text
fuente    equipo    demora_maxima
ingresos  puesto-2  19.5
agente    agentes   0.0
base      catalogo  0.0
flujos    router    0.0
ingresos  archivos  0.0
ingresos  catalogo  0.0
ingresos  puesto-1  0.0
(7 filas)
```

```text
hora_reloj     lineas  primera               ultima
2026-11-13T14  2       2026-11-14T09:30:12Z  2026-11-14T09:30:19Z
2026-11-13T15  3       2026-11-14T09:30:16Z  2026-11-14T09:30:20Z
2026-11-13T16  1       2026-11-14T09:30:07Z  2026-11-14T09:30:07Z
2026-11-13T17  2       2026-11-14T09:30:11Z  2026-11-14T09:30:13Z
(4 filas)
```

```text
fuente    equipo    hora           senales  eventos
ingresos  archivos  2026-11-12T02  0        0
ingresos  archivos  2026-11-12T03  0        0
ingresos  archivos  2026-11-12T04  0        0
ingresos  archivos  2026-11-12T05  0        0
ingresos  archivos  2026-11-12T06  0        0
ingresos  puesto-2  2026-11-13T14  0        0
ingresos  puesto-2  2026-11-13T15  0        0
ingresos  puesto-2  2026-11-13T16  0        0
ingresos  puesto-2  2026-11-13T17  0        0
(9 filas)
```

```text
id              hora                  hora_llegada          accion    objeto             repite
flujos.log:271  2026-11-13T15:00:07Z  2026-11-13T15:00:39Z  señal     NULL               NULL
flujos.log:281  2026-11-13T15:00:07Z  2026-11-13T16:20:04Z  señal     NULL               flujos.log:271
flujos.log:272  2026-11-13T15:37:04Z  2026-11-13T15:37:20Z  conexión  198.51.100.22:443  NULL
flujos.log:280  2026-11-13T15:37:04Z  2026-11-13T16:20:01Z  conexión  198.51.100.22:443  flujos.log:272
flujos.log:273  2026-11-13T15:40:27Z  2026-11-13T15:40:59Z  conexión  192.0.2.15:123     NULL
flujos.log:282  2026-11-13T15:40:27Z  2026-11-13T16:20:04Z  conexión  192.0.2.15:123     flujos.log:273
flujos.log:274  2026-11-13T15:55:03Z  2026-11-13T15:55:21Z  conexión  198.51.100.7:443   NULL
flujos.log:283  2026-11-13T15:55:03Z  2026-11-13T16:20:04Z  conexión  198.51.100.7:443   flujos.log:274
flujos.log:275  2026-11-13T15:56:28Z  2026-11-13T15:56:32Z  conexión  198.51.100.7:443   NULL
flujos.log:279  2026-11-13T15:56:28Z  2026-11-13T16:20:00Z  conexión  198.51.100.7:443   flujos.log:275
(10 filas)
```

**Output C.** The queries for questions 1, 4, 5 and 6. Those for 2 and 3 are in output A.

Question 1: the reads of that file on Tuesday, and everything recorded that day, by source:

```text
hora                  actor               en_nombre_de  accion  objeto
2026-11-10T13:04:11Z  asistente-catalogo  irene         leer    archivos:/listas/socios.csv
2026-11-10T17:41:50Z  asistente-catalogo  irene         leer    archivos:/listas/socios.csv
(2 filas)
```

```text
fuente    accion    lineas
agente    leer      9
agente    señal     24
flujos    conexión  39
flujos    señal     24
ingresos  ingreso   34
ingresos  señal     96
(6 filas)
```

Question 4:

```text
hora                  hora_llegada          equipo    actor  objeto
2026-11-09T15:22:40Z  2026-11-09T15:22:54Z  puesto-1  tomas  systemctl restart cups
2026-11-12T18:09:27Z  2026-11-12T18:09:39Z  puesto-1  tomas  systemctl restart cups
2026-11-13T15:12:33Z  2026-11-14T09:30:17Z  puesto-2  rocio  apt upgrade
(3 filas)
```

Question 5: the changes to the record, and since when there are logs for `base`, with its signals up to Thursday:

```text
hora                  actor               en_nombre_de  accion
2026-11-11T14:20:16Z  mostrador           NULL          cambiar
2026-11-12T13:05:52Z  asistente-catalogo  tomas         cambiar
(2 filas)
```

```text
primera               senales
2026-11-11T00:00:08Z  48
(1 fila)
```

Question 6:

```text
objeto             lineas  repetidas
NULL               25      1
192.0.2.15:123     5       1
198.51.100.22:443  13      1
198.51.100.7:443   9       2
203.0.113.40:443   4       0
(5 filas)
```

**Output D.** Round 3 of the other week: the count; which one is missing; the hours with no signal, leaving that machine out; the quiet hours of `archivos`; the delay, and the repeated lines. In this database, too, the only pair with a different `desde` is `base`:

```text
fuente    equipo     senales  eventos  repetidas
agente    agentes    168      32       0
base      catalogo   120      19       0
flujos    router     169      205      2
ingresos  archivos   162      160      0
ingresos  bibliobus  168      22       0
ingresos  catalogo   168      8        0
ingresos  puesto-2   168      29       0
(7 filas)
```

```text
fuente    equipo
ingresos  puesto-1
(1 fila)
```

```text
fuente    equipo    hora           senales  eventos
ingresos  archivos  2026-11-12T16  0        0
ingresos  archivos  2026-11-12T17  0        0
ingresos  archivos  2026-11-12T18  0        0
ingresos  archivos  2026-11-12T19  0        0
ingresos  archivos  2026-11-12T20  0        0
ingresos  archivos  2026-11-12T21  0        0
(6 filas)
```

```text
fuente    equipo    hora           senales  eventos
ingresos  archivos  2026-11-11T16  1        0
ingresos  archivos  2026-11-11T17  1        0
(2 filas)
```

```text
fuente    equipo     demora_maxima
agente    agentes    0.0
base      catalogo   0.0
flujos    router     0.0
ingresos  archivos   0.0
ingresos  bibliobus  0.0
ingresos  catalogo   0.0
ingresos  puesto-2   0.0
(7 filas)
```

```text
fuente  equipo  hora_reloj     lineas
flujos  router  2026-11-15T14  2
(1 fila)
```
