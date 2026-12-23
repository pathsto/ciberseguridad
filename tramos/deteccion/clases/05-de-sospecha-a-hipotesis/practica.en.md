---
original: c02df5bd7fff
---
# Three suspicions and a week of logs

The practice adds up to 165 minutes in five parts. You can stop after any of them: the note “To pick up again” says what to save. If you do it in two sessions, the best place to stop is at the end of part 3.

**Help allowed: documentation** in parts 1 to 4: the class’s texts, the lab’s README, the SQLite documentation and the linked pages. It’s for looking up how something is used, not for being given the result. In part 5, **no help**, except your own queries and the README. Everything is free and needs no account.

**Choose a path** and write it down:

- **With Linux or macOS:** you need Bash and Python 3.9 or later, which already brings SQLite. Nothing else gets installed. On Windows, a virtual machine with Linux or WSL, the Linux you install inside Windows, will do.
- **Without that:** you write the same cards on paper, search by hand in the saved outputs at the end and mark yourself with the solution. Next to each result write “read”, not “run”.

All the data is invented. Nothing uses the network after you download the lab.

**If something fails, don’t go on to the next step.** Write down the command and the message, and look at “If something fails” in the README.

## The case

**Fictional case.** The Biblioteca Rodante Amancay, a travelling library, lends books at a branch and on a bus. Irene Paz, Tomás Luna and Rocío Vera work there. There is an account they share, `mostrador` (front desk); a service that copies files every hour, `copias`; and an AI agent that tidies up the catalogue, `asistente-catalogo`. On Monday 16 November 2026 an internship ended, and that day at 15:00 the account `pasante` (intern) was supposed to be closed.

The logs are from the week of Monday 16 to Sunday 22. All times are in UTC, and so are the days. The copy was taken on Monday 23 at midday, so everything had already arrived.

| Source | Machines that send | What it records | What it doesn’t record |
| --- | --- | --- | --- |
| `ingresos` (logins) | `archivos`, `bibliobus`, `catalogo`, `puesto-1`, `puesto-2` | Each login, with its account and whether it worked (`éxito`) or not (`fallo`), and each use of `sudo`, which runs a command with administrator permissions | What is opened after logging in |
| `flujos` (flows) | `router` | Each connection that goes out to the internet: to which address and port | Which machine it left from, and what happens inside the library |
| `base` (database) | `catalogo` | What an account creates, changes or deletes in the database, and in which record | Queries that only read, and where the account connected from |
| `agente` (agent) | `agentes` | What the agent’s program says it did: read, create, change or delete, and at whose request | What people do, and whatever is done with the agent’s account without going through that program |

The agent’s tasks are written on a list **before** starting, with what it can touch and the hours. Nobody can ask it for something any other way. There were three that week:

| Task | Requested by | It can touch | From | To | Request |
| --- | --- | --- | --- | --- | --- |
| T1 | `rocio` | `libros/%` (books) | Monday 16, 13:00 | 15:00 | Fill in the missing authors |
| T2 | `irene` | `libros/%` | Wednesday 18, 13:00 | 14:00 | Unify repeated titles |
| T3 | `tomas` | `paradas/%` (stops) | Friday 20, 14:00 | 16:00 | Load next week’s stops |

The three suspicions:

1. “Someone is using the agent’s permission outside the task it was given.”
2. “Someone is logging in, or trying to, with the account `pasante` after it was supposed to be closed.”
3. “Someone is looking, with the account `mostrador`, at a member’s record without needing it for a loan.”

## 1. Which logs a technique asks for (25 min)

1. Get the lab, if you don’t have it: `git clone --depth 1 https://github.com/pathsto/ciberseguridad`. Without `git`, on that same page, **Code** and **Download ZIP**. If you downloaded the ZIP, the first folder is called `ciberseguridad-main`. Then:

   ```sh
   cd ciberseguridad/tramos/deteccion/labs/05-hipotesis
   python3 --version
   bash preparar.sh
   ls trabajo
   ```

   `python3 --version` has to show 3.9 or a higher number. `preparar.sh` creates `trabajo/`, with `semana.db`, this case’s week; `otra.db`, for part 5; and four cards to complete.
2. Read the three paragraphs that open the technique [T1078, Valid Accounts](https://attack.mitre.org/techniques/T1078/). Answer in your own words and copy the short sentence you’re relying on:
   - Why would someone choose not to use malware along with the account?
   - Which accounts does the second paragraph name, and why are they harder to notice? Which of the three suspicions does it resemble?
3. Read its detection strategy, [DET0560](https://attack.mitre.org/detectionstrategies/DET0560/). Open the **Linux** part (AN1544) and look at two tables: *Log Sources*, the logs that are needed, and *Mutable Elements*, what has to be adjusted in each place.
   - Which two logs does it ask for? Which of the library’s four sources is most like them?
   - Choose one element to adjust and write down what value it would have in the library.
   - Would any of the logs the page names be useful for suspicion 3?

   If a page doesn’t open, go on to part 2 and come back later: what you need is in the sources’ card.

**To pick up again:** save your answers.

## 2. Three cards, before searching (35 min)

Don’t query the database yet.

1. Open `trabajo/h1.sql` with a text editor. It’s a query file with a card at the top. The lines that start with `--` are comments: SQLite doesn’t read them. Complete the nine under «ANTES DE BUSCAR» (before searching):

   | Line | What goes there |
   | --- | --- |
   | `actor` | The account. If the source doesn’t keep it, `no se anota` (not recorded) |
   | `accion` | What it does |
   | `fuente` | **One** source: the one that would record it. If you think none would, `ninguna` |
   | `equipos` | The machines that send that source and are part of the suspicion, by name: `puesto-1, puesto-2` |
   | `desde`, `hasta` | The period, from and to, like this: `2026-11-16T15:00:00Z`. The end isn’t included: the end of Sunday 22 is `2026-11-23T00:00:00Z` |
   | `apoyaria` | The row you would see if it were true |
   | `si_no` | What you would see if it weren’t |
   | `habitual` | The ordinary explanation that would have to be ruled out, and with which data |

   If a text doesn’t fit on one line, go on in the one below starting with `--`.
2. In suspicion 1 there are **two ways** of being outside the task. Write both in `apoyaria`.
3. Do the same with `trabajo/h2.sql` and `trabajo/h3.sql`. For each `fuente`, go back to the card and read the column “What it doesn’t record” too.
4. **Predict** on your sheet how each one ends: “it appears”, “it does not appear” or “it cannot be seen”. Which one are you least sure of?
5. Save a copy of what you thought before looking:

   ```sh
   bash check.sh antes
   ```

   It copies the three cards into `trabajo/antes/`. Later you can change what you wrote, saying what and why.

Without Linux or macOS: write the three cards on paper and don’t change them afterwards: add corrections beside them.

**To pick up again:** save `trabajo/` and your predictions.

## 3. The first search (40 min)

This is how you run a query, written in the command or saved in a file:

```sh
python3 consultar.py trabajo/semana.db "SELECT tarea, pedida_por, objetos, desde, hasta FROM tareas"
python3 consultar.py trabajo/semana.db trabajo/h1.sql
```

`consultar.py` opens the database read-only: you can’t break anything. The table `eventos` (events) has one row per log line, and the columns are in the README. Today you use `id`, `hora` (time), `fuente` (source), `equipo` (machine), `actor`, `accion` (action), `objeto` (object) and `repite` (repeats).

1. **Write the query** at the end of `trabajo/h1.sql`, without `--`. It’s the form from the last reading, with `eventos` instead of movements and `tareas` (tasks) instead of shifts. Complete the three `____`:

   ```sql
   SELECT e.id, e.hora, e.accion, e.objeto, e.repite
   FROM eventos AS e
   LEFT JOIN tareas AS t
     ON e.objeto LIKE t.objetos AND ____
   WHERE e.fuente = 'base' AND e.equipo = 'catalogo'
     AND e.actor = 'asistente-catalogo'
     AND e.hora >= '2026-11-16T00:00:00Z' AND e.hora < ____
     AND ____
   ORDER BY e.hora;
   ```

2. Before running it, write down how many rows you expect. Run it and compare.
3. **Look at the rows.** Which ones are outside because of what they touched and which because of the time? One has something in `repite`: it’s the same as another line from the same source that arrived earlier. It may be the same line sent twice or two events in the same second. Don’t count it as one more event.
4. **Look for the ordinary explanation.** On Friday 20 the agent created four stops, something it almost never does. Why don’t they come out in your query?
5. **Count the signals** for that source, that machine and that period, with `accion = 'señal'`. How many should there be?
6. Complete «DESPUÉS DE BUSCAR» (after searching):

   | Line | What goes there |
   | --- | --- |
   | `resultado` | `aparece` (it appears), `no aparece` (it does not appear) or `no se puede ver` (it cannot be seen) |
   | `senales` | How many signals there are and how many there should be: `20 de 24` (20 of 24) |
   | `huecos` | The gaps: `ninguno` (none), or from what time to what time is missing: `2026-01-05T03:00:00Z a 2026-01-05T06:00:00Z` |
   | `encontrado` | The `id` of each row that supports it, or `nada` (nothing) |
   | `no_demuestra` | What isn’t proven |
   | `cambios` | If after searching you corrected something above, what and why |

   ```sh
   bash check.sh 1
   ```

   It doesn’t compare your query with a model one. It runs it, and then adds test rows to a copy of the logs to see whether it finds them. So any query that searches for the same thing is valid. It doesn’t read the free text.
7. **One more question.** Search the source `agente` for what the agent’s program did on Wednesday 18 and Thursday 19. Are the changes you found in `base` there? Count `agente`’s signals over those two days before drawing a conclusion. Write down what the difference says and what it doesn’t.

Without Linux or macOS: **outputs A**.

**To pick up again:** save `h1.sql` and your answer to step 7. This is a good place to stop.

## 4. Zero rows twice (35 min)

1. **Suspicion 2.** Write the query in `trabajo/h2.sql`, this time in full. Include the logins that failed: the suspicion says “or trying to”. Write down what you expect and run it.
2. **Control test.** Copy the query into the command and change only the start to the beginning of Monday, `2026-11-16T00:00:00Z`. What comes out? What does that tell you about the query?
3. Count the signals per machine, with `GROUP BY equipo`. The period starts on Monday at 15:00: work out beforehand how many there should be on each one and in total. Complete the card and check it with `bash check.sh 2`.
4. **Was the account closed?** Look for the uses of `sudo` on Monday 16. Say on which machine you can see that someone closed it, and what can be said about the other four. Correct your `no_demuestra` if needed.
5. **Suspicion 3.** Before looking for reads by `mostrador`, find out what each source can answer. Write in `trabajo/h3.sql` a query that counts the rows by `fuente` and `accion`. Which source has reads (`leer`), and whose?
6. `base`’s signals are complete. Is that enough to write “it does not appear”? Decide on the result and complete `haria_falta` (what would be needed): which log would answer the question, and what it would cost to keep it. Check it with `bash check.sh 3`.
7. Write to Rocío, who asked the three questions, one line per suspicion. Every “it does not appear” has to say where and between which dates you searched.

Without Linux or macOS: **outputs B**.

**To pick up again:** save the two cards and the three lines.

## 5. Another week, with no guide (30 min)

`trabajo/otra.db` has the following week, from Monday 23 to Sunday 29 November. It changes according to the number in `trabajo/numero.txt`: there may or may not be something odd, and a stretch of the log may or may not be missing.

The suspicion: “a connection goes out from the library to a destination that isn’t on the list of known destinations”. A destination is the address **with** the port. The list is in the table `destinos`, with the columns `destino` and `para_que` (what for).

1. Complete `trabajo/otra.sql`: what goes before, the query and what goes after.
2. Write down what you trust least and check it:

   ```sh
   bash check.sh otra
   ```

3. Write one line for Rocío, with what can be said and what can’t.

If it goes well and you want another one, rename `trabajo/` and run `bash preparar.sh` again.

Without Linux or macOS: **outputs C**, which are from round 1.

**To pick up again:** save the card and the round number.

## Saved outputs

These are real outputs from this lab, run on 23 December 2026 on macOS with Python 3.14.3 and SQLite 3.53.4. `probar.sh` compares them on each change with what comes out on Ubuntu 24.04. The case’s week is always the same; the other one is round 1 (`bash preparar.sh 1`).

**Outputs A**, for the first suspicion. Search by hand for which changes in `base` don’t fit any task:

```text
$ python3 consultar.py trabajo/semana.db "SELECT tarea, pedida_por, objetos, desde, hasta FROM tareas"
tarea  pedida_por  objetos    desde                 hasta
T1     rocio       libros/%   2026-11-16T13:00:00Z  2026-11-16T15:00:00Z
T2     irene       libros/%   2026-11-18T13:00:00Z  2026-11-18T14:00:00Z
T3     tomas       paradas/%  2026-11-20T14:00:00Z  2026-11-20T16:00:00Z
(3 filas)

$ python3 consultar.py trabajo/semana.db "SELECT id, hora, accion, objeto, repite FROM eventos WHERE fuente = 'base' AND actor = 'asistente-catalogo' ORDER BY hora"
id            hora                  accion   objeto       repite
base.log:16   2026-11-16T13:09:25Z  cambiar  libros/1204  NULL
base.log:17   2026-11-16T13:17:48Z  cambiar  libros/1211  NULL
base.log:18   2026-11-16T13:26:02Z  cambiar  libros/1219  NULL
base.log:20   2026-11-16T13:41:37Z  cambiar  libros/1302  NULL
base.log:22   2026-11-16T14:08:15Z  cambiar  libros/1377  NULL
base.log:23   2026-11-16T14:52:06Z  cambiar  libros/1398  NULL
base.log:78   2026-11-18T13:07:40Z  cambiar  libros/642   NULL
base.log:79   2026-11-18T13:12:29Z  cambiar  libros/651   NULL
base.log:80   2026-11-18T13:21:10Z  cambiar  socios/118   NULL
base.log:82   2026-11-18T13:21:44Z  cambiar  socios/203   NULL
base.log:85   2026-11-18T13:21:44Z  cambiar  socios/203   base.log:82
base.log:83   2026-11-18T13:22:05Z  cambiar  socios/274   NULL
base.log:84   2026-11-18T13:34:53Z  cambiar  libros/703   NULL
base.log:86   2026-11-18T13:48:11Z  cambiar  libros/716   NULL
base.log:101  2026-11-19T02:10:33Z  cambiar  libros/651   NULL
base.log:142  2026-11-20T14:10:45Z  crear    paradas/41   NULL
base.log:143  2026-11-20T14:11:20Z  crear    paradas/42   NULL
base.log:144  2026-11-20T14:12:02Z  crear    paradas/43   NULL
base.log:146  2026-11-20T14:58:36Z  crear    paradas/44   NULL
(19 filas)

$ python3 consultar.py trabajo/semana.db "SELECT id, hora, accion, objeto, en_nombre_de FROM eventos WHERE fuente = 'agente' AND accion <> 'señal' ORDER BY hora"
id              hora                  accion   objeto                        en_nombre_de
agente.log:15   2026-11-16T13:04:10Z  leer     archivos:/listas/autores.csv  rocio
agente.log:16   2026-11-16T13:09:25Z  cambiar  libros/1204                   rocio
agente.log:17   2026-11-16T13:17:48Z  cambiar  libros/1211                   rocio
agente.log:18   2026-11-16T13:26:02Z  cambiar  libros/1219                   rocio
agente.log:19   2026-11-16T13:41:37Z  cambiar  libros/1302                   rocio
agente.log:21   2026-11-16T14:08:15Z  cambiar  libros/1377                   rocio
agente.log:22   2026-11-16T14:52:06Z  cambiar  libros/1398                   rocio
agente.log:70   2026-11-18T13:03:18Z  leer     archivos:/listas/titulos.csv  irene
agente.log:71   2026-11-18T13:07:40Z  cambiar  libros/642                    irene
agente.log:72   2026-11-18T13:12:29Z  cambiar  libros/651                    irene
agente.log:73   2026-11-18T13:20:58Z  leer     archivos:/listas/socios.csv   irene
agente.log:74   2026-11-18T13:21:10Z  cambiar  socios/118                    irene
agente.log:75   2026-11-18T13:21:44Z  cambiar  socios/203                    irene
agente.log:76   2026-11-18T13:22:05Z  cambiar  socios/274                    irene
agente.log:77   2026-11-18T13:34:53Z  cambiar  libros/703                    irene
agente.log:78   2026-11-18T13:48:11Z  cambiar  libros/716                    irene
agente.log:128  2026-11-20T14:02:09Z  leer     archivos:/listas/paradas.csv  tomas
agente.log:129  2026-11-20T14:10:45Z  crear    paradas/41                    tomas
agente.log:130  2026-11-20T14:11:20Z  crear    paradas/42                    tomas
agente.log:131  2026-11-20T14:12:02Z  crear    paradas/43                    tomas
agente.log:132  2026-11-20T14:58:36Z  crear    paradas/44                    tomas
(21 filas)

$ python3 consultar.py trabajo/semana.db "SELECT fuente, equipo, COUNT(*) AS senales FROM eventos WHERE accion = 'señal' GROUP BY fuente, equipo"
fuente    equipo     senales
agente    agentes    168
base      catalogo   168
flujos    router     163
ingresos  archivos   168
ingresos  bibliobus  168
ingresos  catalogo   168
ingresos  puesto-1   168
ingresos  puesto-2   168
(8 filas)
```

**Outputs B**, for the second and the third:

```text
$ python3 consultar.py trabajo/semana.db "SELECT id, hora, equipo, accion, resultado FROM eventos WHERE actor = 'pasante'"
id               hora                  equipo    accion   resultado
ingresos.log:88  2026-11-16T13:05:20Z  puesto-2  ingreso  éxito
(1 fila)

$ python3 consultar.py trabajo/semana.db "SELECT id, hora, equipo, actor, objeto FROM eventos WHERE accion = 'sudo'"
id                hora                  equipo    actor  objeto
ingresos.log:97   2026-11-16T14:55:10Z  catalogo  rocio  usermod --expiredate 1 pasante
ingresos.log:563  2026-11-19T17:22:48Z  catalogo  rocio  apt upgrade
(2 filas)

$ python3 consultar.py trabajo/semana.db "SELECT equipo, COUNT(*) AS senales FROM eventos WHERE fuente = 'ingresos' AND accion = 'señal' AND hora >= '2026-11-16T15:00:00Z' GROUP BY equipo"
equipo     senales
archivos   153
bibliobus  153
catalogo   153
puesto-1   153
puesto-2   153
(5 filas)

$ python3 consultar.py trabajo/semana.db "SELECT fuente, accion, COUNT(*) AS cuantas FROM eventos GROUP BY fuente, accion ORDER BY fuente, accion"
fuente    accion    cuantas
agente    cambiar   13
agente    crear     4
agente    leer      4
agente    señal     168
base      borrar    2
base      cambiar   23
base      crear     13
base      señal     168
flujos    conexión  175
flujos    señal     163
ingresos  ingreso   194
ingresos  señal     840
ingresos  sudo      2
(13 filas)
```

**Outputs C**, the other week. The last one shows only Friday 27:

```text
$ python3 consultar.py trabajo/otra.db "SELECT destino, para_que FROM destinos"
destino            para_que
198.51.100.7:443   Guardar las copias de cada hora
198.51.100.22:443  Correo
203.0.113.40:443   Catálogo colectivo de bibliotecas
192.0.2.15:123     Poner en hora los equipos
(4 filas)

$ python3 consultar.py trabajo/otra.db "SELECT objeto, COUNT(*) AS cuantas FROM eventos WHERE fuente = 'flujos' AND accion = 'conexión' GROUP BY objeto"
objeto             cuantas
192.0.2.15:123     6
198.51.100.22:443  22
198.51.100.7:443   163
203.0.113.40:443   15
(4 filas)

$ python3 consultar.py trabajo/otra.db "SELECT substr(hora, 1, 10) AS dia, COUNT(*) AS senales FROM eventos WHERE fuente = 'flujos' AND accion = 'señal' GROUP BY dia"
dia         senales
2026-11-23  24
2026-11-24  24
2026-11-25  24
2026-11-26  24
2026-11-27  19
2026-11-28  24
2026-11-29  24
(7 filas)

$ python3 consultar.py trabajo/otra.db "SELECT substr(hora, 12, 2) AS hora_del_dia, COUNT(*) AS senales FROM eventos WHERE fuente = 'flujos' AND accion = 'señal' AND hora LIKE '2026-11-27%' GROUP BY hora_del_dia"
hora_del_dia  senales
00            1
01            1
02            1
03            1
04            1
10            1
11            1
12            1
13            1
14            1
15            1
16            1
17            1
18            1
19            1
20            1
21            1
22            1
23            1
(19 filas)
```
