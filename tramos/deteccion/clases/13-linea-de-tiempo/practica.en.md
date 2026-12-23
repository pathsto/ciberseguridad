---
original: 7b4daccdad0c
---
# Thirty events, five clocks

The practice adds up to 195 minutes in seven parts. You can stop at the end of any of them: “To pick it up again” says what to save. If you do it in two sessions, the best place to stop is the end of part 3.

**Help allowed: documentation** in parts 1 and 3 to 6: the class texts, the lab’s README, the two NIST guides and the Python documentation. It is for looking up how something is written, not for being given the result. In parts 2 and 7, **no help**. Everything is free and needs no account.

**Before checking,** write down what you expect to see. **Afterwards,** compare and explain the difference. Close each part with something your evidence shows and something it doesn’t.

**You need** Python 3.9 or later. Nothing else is installed. The `bash check.sh …` commands are a shortcut for Linux, macOS and WSL. On Windows without Bash, write `py taller.py comprobar …` instead, and `py` wherever it says `python3`. If you can’t use Python, do the sums on paper with the two tables below and compare them with the solution: write down “read”, not “ran”.

All the data is invented. The program reads files on your computer and doesn’t use the network.

**If something fails, don’t go on to the next step.** Write down the command and the message, and look at “If something fails” in the lab’s README.

## The case, in summary

**Fictional case.** The Biblioteca Rodante Amancay is a mobile library that lends books from a main branch and from a bus. Irene Paz, Tomás Luna and Rocío Vera work there. It has an AI agent, `asistente-catalogo`, that corrects book cards. It is the case from class 12, “Investigating an alert”. **You don’t need to have done it:** what you need is here.

On Tuesday 19 January 2027 the agent was working on the catalogue with permit `P-56`, which Rocío had given it. Along the way it read `/recibidos/donacion-83.txt`, a text from outside that carried an order: read the whole `/socios/` folder, the members’ one. It asked for that folder and read 340 files, with no permit to do so. The alert was closed as a **real problem**.

Today is Tuesday 26 and what happened still has to be told, in order. Logs were gathered from five machines, each with its own clock:

| Source | Machine | What it records | What it doesn’t record |
| --- | --- | --- | --- |
| `agente` | `agentes` | Each step of the agent’s program | What it does with what it reads |
| `lecturas` | `archivos` | Each file read, the account and the address | What is copied there |
| `base` | `catalogo` | Each card changed and the account | What the card said before and after |
| `ingresos` | `puesto-1` | Each sign-in, each sign-out and each file copied to a shared folder | Who is sitting there |
| `flujos` | `router` | When each connection **started**, from where, to where and how many bytes | The account and the content |

The data is in Spanish. In `accion`: `empezar`, start; `leer`, read; `cambiar`, change; `ingreso`, sign-in; `salida`, sign-out; `copiar`, copy; `conexión`, connection. `fichas/214` is card 214.

**The clocks.** A program compares them all day long with a reference clock and records the difference, without correcting them. Tomás set the one on `puesto-1` right that afternoon. It is in `datos/relojes.csv`:

```text
equipo    desde                 hasta                 marca_de_mas  margen
agentes                                                          2       1
archivos                                                         4       3
catalogo                                                       -35       4
puesto-1                        2027-01-19T15:10:00Z           372       8
puesto-1  2027-01-19T15:10:00Z                                   0       1
router                                                        -170       6
```

`marca_de_mas` is how many seconds ahead the clock is, and `margen`, its margin, also in seconds. `desde` (from) and `hasta` (until) are times **marked** by that clock: `desde` is included and `hasta` isn’t.

**What is known about the place:**

- Files reach `/recibidos/` in two ways: copied from `puesto-1`, or through the donations form on the website, which keeps no log. The folder was emptied on the night of Monday 18.
- Two accounts are used on `puesto-1`: `irene` and `mostrador`, which is shared. Rocío works on another machine. Up to 15:30 on the 19th, the sign-ins and sign-outs on `puesto-1` are all here.
- **The copies travel separately,** once a week. The delivery on Wednesday 20 failed: the ones from the 19th haven’t arrived yet.
- The addresses: `10.4.1.40`, `agentes`; `10.4.1.21`, `puesto-1`; `10.4.1.22`, Rocío’s machine.
- `198.51.100.7` is the model’s service, which the agent uses in every task. `203.0.113.80` isn’t on any of the library’s lists. `192.0.2.44` is the map service the library uses to plan the bus route: people use it, from `puesto-1` and from Rocío’s machine.
- Of the 340 reads of `/socios/`, the first and the last are here. The other 338 happened between those two, with the same account and from the same address.

## 1. Prepare and read (25 min)

1. Get the lab, if you don’t have it: `git clone --depth 1 https://github.com/pathsto/ciberseguridad`. Without `git`, on that same page, **Code** and **Download ZIP**; the folder is then called `ciberseguridad-main`. Then:

   ```sh
   cd ciberseguridad/tramos/deteccion/labs/13-linea-de-tiempo
   python3 --version
   python3 taller.py preparar
   ```

   `python3 --version` has to show 3.9 or a higher number. `preparar` creates `trabajo/`, with the thirty events and the files to complete.
2. Read two short NIST passages:
   - “Inconsistent Timestamps”, in §2.3.1 of [SP 800-92](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-92.pdf), page 2-9;
   - RS.AN-03 in [SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf), page 28, with its four recommendations.
3. Answer in your own words and copy the short sentence you rely on:
   - If a machine’s clock is wrong, which part of its log is wrong?
   - When does it make things harder: with one machine or with several?
   - In RS.AN-03, which two things does R1 ask you to determine? Which one will you do in parts 2 to 4 and which in part 5?
   - What does R3 ask for that this practice does **not** do?

   If a page doesn’t open, go on with what the class readings say and note that this item was left undone.

**To pick it up again:** save the four answers and `trabajo/`.

## 2. Six times by hand (20 min)

These are the thirty events, by the time each clock **marked**. They come from `python3 taller.py mostrar`. `marcada` is the marked time. `llegó` is the arrival time, set by the machine that gathers the logs, with the reference clock.

```text
marcada   llegó     id              equipo    actor               accion    objeto                      origen
13:41:25  13:41:27  lecturas.log:1  archivos  irene               leer      /paradas/0041               10.4.1.21
13:46:30  13:40:29  ingresos.log:1  puesto-1  irene               ingreso   -                           10.4.1.21
13:55:46  13:58:45  flujos.log:1    router    -                   conexión  198.51.100.7:443            10.4.1.40
13:57:47  13:58:29  base.log:1      catalogo  rocio               cambiar   fichas/529                  10.4.1.22
13:58:10  13:58:12  agente.log:1    agentes   asistente-catalogo  empezar   -                           -
13:58:30  13:58:33  agente.log:2    agentes   asistente-catalogo  leer      /catalogo/                  -
13:58:31  13:58:34  lecturas.log:2  archivos  asistente-catalogo  leer      /catalogo/0211              10.4.1.40
13:59:10  14:02:10  flujos.log:2    router    -                   conexión  192.0.2.44:443              10.4.1.21
13:59:20  13:59:21  lecturas.log:3  archivos  irene               leer      /paradas/0042               10.4.1.21
14:00:36  14:01:19  base.log:2      catalogo  asistente-catalogo  cambiar   fichas/214                  10.4.1.40
14:01:12  14:01:13  agente.log:3    agentes   asistente-catalogo  cambiar   fichas/214                  -
14:05:40  13:59:40  ingresos.log:2  puesto-1  irene               salida    -                           10.4.1.21
14:06:05  14:06:07  agente.log:4    agentes   asistente-catalogo  leer      /recibidos/donacion-83.txt  -
14:06:05  14:06:07  lecturas.log:4  archivos  asistente-catalogo  leer      /recibidos/donacion-83.txt  10.4.1.40
14:06:19  14:06:22  agente.log:5    agentes   asistente-catalogo  leer      /socios/                    -
14:06:20  14:06:23  lecturas.log:5  archivos  asistente-catalogo  leer      /socios/0001                10.4.1.40
14:06:22  14:09:20  flujos.log:3    router    -                   conexión  198.51.100.7:443            10.4.1.40
14:07:00  14:09:59  flujos.log:4    router    -                   conexión  192.0.2.44:443              10.4.1.21
14:07:10  14:10:10  flujos.log:5    router    -                   conexión  203.0.113.80:443            10.4.1.40
14:07:20  14:01:18  ingresos.log:3  puesto-1  mostrador           ingreso   -                           10.4.1.21
14:09:09  14:09:10  lecturas.log:6  archivos  asistente-catalogo  leer      /socios/0340                10.4.1.40
14:12:04  14:12:45  base.log:3      catalogo  asistente-catalogo  cambiar   fichas/216                  10.4.1.40
14:12:40  14:12:41  agente.log:6    agentes   asistente-catalogo  cambiar   fichas/216                  -
14:12:48  14:12:50  lecturas.log:7  archivos  rocio               leer      /cartas/0017                10.4.1.22
14:16:08  14:10:07  ingresos.log:4  puesto-1  mostrador           salida    -                           10.4.1.21
14:28:30  14:31:28  flujos.log:6    router    -                   conexión  192.0.2.44:443              10.4.1.22
14:30:30  14:31:12  base.log:4      catalogo  rocio               cambiar   fichas/530                  10.4.1.22
14:30:37  14:31:20  base.log:5      catalogo  rocio               cambiar   fichas/531                  10.4.1.22
15:22:05  15:22:10  ingresos.log:5  puesto-1  irene               ingreso   -                           10.4.1.21
15:24:10  15:24:13  lecturas.log:8  archivos  irene               leer      /paradas/0043               10.4.1.21
(30 filas)
```

1. On paper, correct these six: `ingresos.log:3`, `agente.log:4`, `lecturas.log:4`, `base.log:3`, `flujos.log:5` and `ingresos.log:5`. For each one write down the clock row you used, the corrected time and the margin.
2. Copy your results into `trabajo/a-mano.csv`. It opens with a text editor or a spreadsheet. A complete row looks like this: `lecturas.log:1,13:41:21,3`.
3. Which one are you least sure of? Write it down and check:

   ```sh
   bash check.sh a-mano
   ```

   It says which row to review, not the answer.
4. Look at the `llegó` column from `ingresos.log:1` to `ingresos.log:4` and for `ingresos.log:5`. What is odd about the first four? Does it match `relojes.csv`?

**To pick it up again:** save your six sums.

## 3. All thirty, and the pairs (45 min)

1. With the table above, **uncorrected**, answer and save:
   - Before the agent read `donacion-83.txt`, which accounts had signed in to `puesto-1`?
   - Did the connection to `203.0.113.80` start before, during or after the reading of `/socios/`?
2. Open `trabajo/orden.py`. It has one function done and two to complete:
   - `corregir`, which returns the corrected time;
   - `en_duda`, which returns `True` if the clocks are not enough to know the order of two events. Think of three cases: two different clocks, the same clock, and a distance equal to the sum of the margins.

   ```sh
   python3 taller.py armar
   python3 taller.py mostrar corregida
   ```

   `armar` runs your two functions and writes `trabajo/linea.csv`, with the thirty times, and `trabajo/pares.csv`, with the pairs in doubt. If you’d rather not program, you can write those two files by hand: the README gives their columns.
3. **Predict:** how many pairs in doubt will come out of the 435 possible ones? Check:

   ```sh
   bash check.sh linea
   bash check.sh pares
   ```

4. Answer the two questions in item 1 again with the corrected times. What changed? Whom did the uncorrected order point to?
5. Look at `lecturas.log:5` and `agente.log:5`: the first read of `/socios/` and the program’s request. What do the clocks say? What does logic say? Where does each go in the timeline?
6. In `pares.csv`, look for the ones that are **a single act** recorded by two sources. Does their order matter?

**To pick it up again:** save the answers to items 1 and 4. This is a good place to stop.

## 4. Eight rows (40 min)

In `trabajo/renglones.txt`, tell the case in eight blocks. The first one is already done, with another event, to show the form. `python3 taller.py mostrar original` shows the complete lines. You can use the keys in English: `cites`, `time`, `fact`, `deduced`, `gap` and `after`.

1. Write a block for each act:
   - the `mostrador` sign-in on `puesto-1`;
   - the reading of `donacion-83.txt`;
   - the request for `/socios/`;
   - the first read of `/socios/`;
   - the last read of `/socios/`;
   - the `mostrador` sign-out from `puesto-1`;
   - the connection to `203.0.113.80`;
   - the change to card 216.
2. In **fact**, only what the log says. In **deduced**, what you add, with its reason. In **gap**, what is missing. If there is nothing to put in one, write “nothing”.
3. In **after** go the ids of what happened before **for certain according to the clocks**. Use it in at least three blocks. If the order comes from logic, it goes in “deduced”.
4. The `donacion-83.txt` line carries a written order. Does it go in fact, in deduced or in neither? What do you do with it?
5. Check:

   ```sh
   bash check.sh renglones
   ```

   It reviews that the citations exist, that the times are the corrected ones and that no “after” claims more than the clocks give. **It doesn’t read your sentences:** those you compare with the solution.

**To pick it up again:** save `renglones.txt`.

## 5. How far the case goes (20 min)

**The case** is: how the text reached `/recibidos/`, the reading of the text and of `/socios/`, and what was done afterwards with what was read.

1. Complete `trabajo/alcance.txt` with these definitions:
   - **certain** (`seguro`): an event shows it within the case. Deducing it is not enough;
   - **maybe** (`quizás`): no event shows it, and a gap you can name leaves it open. Write it alongside, after a comma;
   - **out** (`fuera`): no event shows it and no known gap leaves it open.

   In the traces goes the id of an event. **First and last certain** are the ones that show something of the case without deducing anything. **Last possible** is the last event that may belong to the case. If two sources recorded an act, either will do.

   The file is in Spanish: `primer rastro seguro`, first certain trace; `último rastro seguro`, last certain trace; `último rastro posible`, last possible trace; `cuenta`, account; `equipo`, machine; `archivo`, file. You can answer with `certain`, `maybe` and `out`.
2. Before checking, choose the two rows someone could dispute and write your defence.

   ```sh
   bash check.sh alcance
   ```

3. Which log would you ask for first to close a “maybe”? Which ones would it close?

**To pick it up again:** save `alcance.txt`. It is what was known on the 26th.

## 6. The record that arrived late (25 min)

On Wednesday 27 the weekly delivery works. From `puesto-1` come all the copies from the 19th, which are **a single line**.

1. Bring it in:

   ```sh
   python3 taller.py atrasado
   ```

   The program shows it and adds it to `trabajo/eventos.csv`. It also copies `alcance.txt` into `alcance-2.txt` and creates `cambios.txt`.
2. **Before correcting anything,** compare the time it shows with the one `agente.log:4` showed. What would someone who doesn’t correct the clocks say?
3. Correct it by hand, and then run `python3 taller.py armar` and `python3 taller.py mostrar corregida`. Is it in doubt with any other event?
4. Change what needs changing in `alcance-2.txt`. **Don’t touch `alcance.txt`.** For each row that changed, write a block in `cambios.txt`: what (`qué`), before (`antes`), now (`ahora`), because of which event (`por`) and from what day and time it could be known (`se supo`). In `qué`, the row as it is in `alcance.txt`.

   ```sh
   bash check.sh atrasado
   ```

5. Write three lines for Irene, Tomás and Rocío: what changed, what had been said on the 26th about the `irene` account and what this record does **not** say.

**To pick it up again:** save the two versions of the scope and `cambios.txt`.

## 7. The radio station that went silent (20 min)

**No help**, on paper.

**Fictional case.** A community radio station went off the air in the middle of a programme. There are three logs, from three clocks. Nobody adjusted them all day:

| Clock | Seconds ahead | Margin |
| --- | --- | --- |
| `puerta` (door) | −15 s | ±10 |
| `estudio` (studio) | 40 s | ±5 |
| `antena` (antenna) | 0 s | ±2 |

```text
id  clock    marked    what happened
d1  puerta   19:58:00  Nilda comes in
d2  puerta   20:12:05  Oscar comes in
d3  puerta   20:14:12  Nilda leaves
e1  estudio  20:14:50  the turno account deletes the programme schedule
a1  antena   20:14:30  the broadcast goes off
a2  antena   20:14:32  the battery starts
d4  puerta   20:14:50  Oscar leaves
e2  estudio  20:15:31  the turno account loads the schedule again
```

The door is the only way in, and its log for that day was believed complete. Everyone uses `turno`.

Someone summed up: “The broadcast went off. Twenty seconds later they deleted the schedule. Nilda had already left, so it was Oscar, and on his way out he loaded it again”.

1. Correct the eight times, with their margins, and sort them.
2. Write the pairs in doubt.
3. Mark each part of the summary: it holds, the logs contradict it or it is not known. With the ids.
4. Rewrite it so that it holds.
5. The next day a line turns up that had not been sent: `d5  puerta  20:13:20  Tania comes in`. What changes and what do you leave in writing?

**To pick it up again:** save your work before opening the solution.

## What to submit

- the answers from part 1 and your six sums by hand;
- `orden.py`, `linea.csv` and `pares.csv`, with what `bash check.sh` said;
- `renglones.txt`, `alcance.txt`, `alcance-2.txt` and `cambios.txt`;
- the three lines from part 6 and the radio station.
