---
original: a88306658ef1
---
# Fourteen days, a day fifteen and three traps

The practice adds up to 170 minutes in six parts. You can stop at the end of any of them: the note “To pick up later” says what to keep. If you do it in two sessions, the best break is at the end of part 3.

**Help allowed: documentation** in parts 1 to 5: the class texts, the lab’s README, the Python documentation and the linked pages. It’s for looking up how something is used, not for getting the result. In part 6, **no help**. Everything is free and needs no account.

**Before checking** write what you expect to see. **Afterwards** compare and explain the difference. Close each part with something your evidence shows and something it doesn’t.

**Choose a route** and note it down:

- **With Linux or macOS:** you need Bash and Python 3.9 or later. Nothing else gets installed. On Windows, a virtual machine with Linux or WSL, the Linux that is installed inside Windows, will do.
- **Without that:** you do the same work on paper or in a spreadsheet and use the saved output at the end. Next to each result write “read”, not “ran”.

All the data is made up. The programs read files: none of them captures traffic or looks at your network, and nothing uses the network after you download the lab.

**If something fails, don’t go on to the next step.** Write down the command and the message, and look at “If something fails” in the README.

## The case

**Fictional case.** A workshop makes music boxes. It’s three hours behind UTC and opens every day; the office works Monday to Friday. A sensor on the router writes down the flows that leave five hosts. Their names are in Spanish, and so are the words the lab prints:

| Host | Address | What it does |
| --- | --- | --- |
| `mostrador` (counter) | 10.9.1.11 | Enters orders and takes payments |
| `oficina` (office) | 10.9.1.12 | Email and documents |
| `grabadora` (engraver) | 10.9.1.21 | Saves the batches of tunes engraved on the cylinders |
| `secado` (drying) | 10.9.1.31 | Measures temperature and humidity where the varnish dries |
| `agente` (agent) | 10.9.1.40 | An AI agent that summarizes orders works there |

The servers are `pedidos` (orders, 10.9.2.10), `archivo` (archive, 10.9.2.20), `copias` (backups, 10.9.2.30) and the name server, or DNS (10.9.2.53). The addresses that start with `203.0.113` and `198.51.100` are on the internet, from ranges reserved for examples.

The history goes from Tuesday 17 to Monday 30 November 2026. Day 15 is Tuesday 1 December. The files only hold the outbound direction, what each host sent, and the days are cut at midnight UTC.

In the output, `fecha` is the date, `día` the day (lun, mar, mié, jue, vie, sáb, dom: Monday to Sunday), `destinos` the destinations and `horas` the hours; `mediana`, `mínimo` and `máximo` are the median, the minimum and the maximum. `equipo` is the host, `medida` the measure, `días` the number of days, `flujos` the flows, `prot` the protocol, `rango … a …` the range from … to …, and `--habiles` keeps only working days.

## 1. The guide and one host’s table (20 min)

1. Get the lab, if you don’t have it: `git clone --depth 1 https://github.com/pathsto/ciberseguridad`. Without `git`, on that same page, **Code** and **Download ZIP**. If you downloaded the ZIP, the first folder is called `ciberseguridad-main`. Then:

   ```sh
   cd ciberseguridad/tramos/seguridad-redes/labs/11-linea-de-base
   python3 --version
   bash preparar.sh
   ls trabajo
   ```

   `python3 --version` has to show 3.9 or a higher number. `preparar.sh` creates `trabajo/`, where you’ll write. Don’t open the `registros/` folder yet: it’s for part 4.
2. Read in English, in the [NIST guide SP 800-94](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-94.pdf), §2.3.2, “Anomaly-Based Detection”, pages 2-4 and 2-5. Answer in your own words and copy the short phrase you rely on:
   - What advantage does it grant to comparing with the usual?
   - Which two things can go wrong **while the profile is being built**?
   - Why does a static profile end up inaccurate, and what risk does one that adjusts itself have?
3. Look at the table for `oficina`. `dias` gathers a host’s flows into one line per day:

   ```sh
   python3 linea.py dias datos/historia.csv oficina
   ```

   Consecutive hours are joined with a hyphen: `12-20` is 12, 13 and so on up to 20. They say at what hour some flow **started**.
4. **The prediction.** Without sorting anything, what do you think the median of the bytes is? And the mean, higher or lower? Which days move it?

Without Linux or macOS: **output A**.

**To pick up later:** keep your answers and the prediction.

## 2. The baseline, by hand (40 min)

Don’t use `linea.py linea` or `comparar` here yet.

1. For `oficina`, sort the fourteen byte values from smallest to largest. The median is the average of the seventh and the eighth. Also write down the minimum and the maximum.
2. Do the same with the `destinos` column.
3. Write down the usual hours: the ones that appear on half of the days or more. With fourteen days, that’s 7.
4. Repeat the three steps with `grabadora`:

   ```sh
   python3 linea.py dias datos/historia.csv grabadora
   ```

5. Write the six lines in `trabajo/respuestas.txt`, with a text editor. For `bytes` and `destinos` you put the median, the minimum and the maximum, in that order.
6. Before checking, write down which number you trust least. Then:

   ```sh
   bash check.sh mano
   ```

   It says which line and which number to review, not the answer.

Without Linux or macOS: **output A**. Compare with output B only when you’ve finished both hosts.

**To pick up later:** keep `respuestas.txt` and what you corrected.

## 3. The same calculation with Python, and day 15 (25 min)

1. `statistics` is a module that already comes with Python. Open the interpreter with `python3` and type this, with the fourteen byte values of `oficina` in place of the dots:

   ```python
   import statistics
   valores = [2889294, 2445118, ...]
   len(valores)
   statistics.median(valores)
   statistics.mean(valores)
   min(valores), max(valores)
   exit()
   ```

   `len` counts the values: it has to give 14. `median` is the median and `mean`, the mean. Do they match your calculation and your prediction?
2. `linea.py` uses the same functions for the four hosts that have a history. Open it and read `linea_de_base`. Which line decides that an hour is usual? Then:

   ```sh
   python3 linea.py linea datos/historia.csv
   ```

3. The minimum bytes of `oficina` come from a Saturday or a Sunday. **Predict** which numbers change if you keep only the days from Monday to Friday, and check it:

   ```sh
   python3 linea.py linea datos/historia.csv --habiles
   ```

   If `oficina` sent a million bytes on a Tuesday, what would each baseline say? Which one would you use to compare a Tuesday?
4. **Predict** which hosts will be outside on day 15 and on which measure. Then:

   ```sh
   python3 linea.py comparar datos/historia.csv datos/dia-15.csv
   ```

   `dentro` is within, `FUERA, arriba` is outside, above, and `FUERA, abajo`, outside, below. `nuevas` are the hours that aren’t usual. `faltan` (missing) names the hours that appeared on all fourteen days and not today. `sin historia` means no history.

Without Linux or macOS: do the calculation in point 1 in a spreadsheet, which has median and mean functions, and go on with **output B**.

**To pick up later:** keep which hosts were outside, within or without a baseline. This is a good place to stop.

## 4. From a deviation to a question (40 min)

1. **Without opening `registros/`**, write the three things for each deviation of `grabadora`, `oficina` and `secado`: what changed, which everyday explanation has to be ruled out and which record would do it. This view helps: it shows which addresses and ports a host sent something to:

   ```sh
   python3 linea.py destinos datos/dia-15.csv grabadora
   python3 linea.py destinos datos/dia-15.csv oficina
   ```

2. Now open the four files in `registros/`: `tareas.txt` (tasks), `copias.log` (backups), `actualizaciones.txt` (updates) and `destinos.txt` (destinations). They’re in Spanish; what each one says is in output D. For each deviation, decide whether it’s **explained**, **unwanted** or **open**, and copy the line you rely on. Make sure the explanation covers **everything** that changed. A destination missing from `destinos.txt` is a reason to find out more. To call it unwanted you also need a record that shows it wasn’t supposed to happen.
3. **`agente`** has no baseline. What can you compare it with today? Do it:

   ```sh
   python3 linea.py destinos datos/dia-15.csv agente
   ```

4. **What nobody marked.** Compare the destinations of `mostrador` over the fourteen days with `destinos.txt`:

   ```sh
   python3 linea.py destinos datos/historia.csv mostrador
   ```

   Is there anything that shouldn’t be there? Why didn’t the day 15 comparison show it?
5. **Name the three traps** in this data, one per line: which host, what it looked like and what it was. One is something planned that looks like a problem; another, a problem that looks normal; the third can’t be measured against anything.
6. **The fix.** Write:
   - when you’d recalculate each host’s baseline and with which days, and whether you’d add day 15;
   - who decides that each destination of `mostrador` is all right, and what should be left in writing;
   - how you’d make sure next month’s backup surprises nobody, without ceasing to watch `grabadora`.

Without Linux or macOS: **output C** for points 1, 3 and 4, and **output D**, which holds the records, for point 2.

**To pick up later:** keep the three columns for each deviation, how each one ended up and the three traps.

## 5. A new round (15 min)

`trabajo/` holds another four hosts, from A to D, with their fourteen days and their day 15. The numbers change in each round.

1. Look at each one. For example, for A:

   ```sh
   python3 linea.py dias trabajo/historia.csv A
   python3 linea.py dias trabajo/dia-15.csv A
   ```

   If the first command says that A doesn’t appear (`A no aparece`), that’s a piece of data too.
2. In `trabajo/respuestas.txt`, next to the letter, write **everything** that was outside: `bytes`, `destinos`, `horas`. If nothing was outside, put `dentro`, and if there’s nothing to compare with, `sin-historia`. The English words also work: `destinations`, `hours`, `within`, `no-history`. Here the minimum, the maximum and the hours are enough: you don’t need the median.
3. Write down which one gives you the most doubts and run `bash check.sh ronda`. If something doesn’t match, look at that letter again before using `linea.py comparar trabajo/historia.csv trabajo/dia-15.csv`.

Without Linux or macOS: **output E**, which holds round 5.

**To pick up later:** keep your answers and the round number, which is in `trabajo/numero.txt`.

## 6. The umbrella factory (30 min)

Both routes do this part the same way, on paper and with **no help**. Fictional case. The tables were written for the class; they aren’t a program’s output.

The sensor is on the router and sees only what goes from one subnet to another or to the internet. The hours are in UTC. The history goes from 3 to 16 November; day 15 is the 17th. The bytes are in MB. The hours of `corte`, `ventas` and `camara` were the usual ones.

**A.** The baseline and day 15. The hosts are `corte` and `corte-2` (cutting), `ventas` (sales), `deposito` (storeroom) and `camara` (camera):

| Host | Measure | Median | Minimum | Maximum | 17 November |
| --- | --- | --- | --- | --- | --- |
| `corte` | bytes | 120 | 96 | 1,400 | 1,150 |
| `corte` | destinations | 3 | 3 | 3 | 3 |
| `ventas` | bytes | 35 | 28 | 44 | 46 |
| `ventas` | destinations | 6 | 5 | 8 | 7 |
| `deposito` | bytes | 12 | 10 | 14 | no flows |
| `camara` | bytes | 8 | 8 | 9 | 8 |
| `camara` | destinations | 2 | 2 | 2 | 2 |
| `corte-2` | bytes | no history | | | 300 |
| `corte-2` | destinations | no history | | | 5 |

**B.** What other records say:

- Tasks: on 9 November `corte` sent, just that once, the full catalogue to the print shop: 1,280 MB. Nothing is noted down for the 17th.
- Changes: on 16 November at 22:00, `deposito` moved to the same subnet as the stock server.
- Stock server: on the 17th it received the 13:00 and 16:00 uploads from `deposito`, complete.
- Destinations each host needs: `camara`, just one, the video recorder (10.4.2.9). `corte-2`, three.
- The two destinations of `camara`, on the fourteen days and on the 17th, are 10.4.2.9 and 192.0.2.50, which is on the internet.
- `corte-2` was installed on the 17th.

This is the report you’re handed:

1. “`corte` was within the range: there’s nothing to find out.”
2. “`ventas` sent more than on any of the fourteen days.”
3. “Something is wrong with `ventas`.”
4. “`deposito` stopped working on the 17th.”
5. “In bytes, destinations and hours, `camara` did the same as always.”
6. “The two destinations of `camara` are necessary: they’ve been there since the first day.”
7. “`corte-2` talked to more destinations than it needs.”

Hand in:

- a verdict on each point: it holds, it’s wrong or there isn’t enough evidence to decide, and with which piece of data;
- the three things (what changed, what has to be ruled out, which record does it) for `corte`;
- what you’d do with the baseline of `deposito` and why recalculating it isn’t enough;
- the order in which you’d look into what’s still open, with the reason for the first one.

**To pick up later:** keep your verdict before opening the solution.

## Saved output

This is real output from this lab, run by its `probar.sh` on Ubuntu 24.04, with Python 3.12.3. The data for parts 1 to 4 is always the same, so on your machine it has to come out the same.

**Output A.** `linea.py dias datos/historia.csv oficina`:

```text
fecha       día       bytes  destinos  horas UTC
2026-11-17  mar     2889294         4  12-20
2026-11-18  mié     2445118         5  12-20
2026-11-19  jue     2755944         4  12-20
2026-11-20  vie     2708106         4  12-20
2026-11-21  sáb        7210         1  12
2026-11-22  dom        7172         1  12
2026-11-23  lun     2405500         4  12-20
2026-11-24  mar     2573428         4  12-20
2026-11-25  mié     2334938         5  12-20
2026-11-26  jue     2655062         4  12-20
2026-11-27  vie     2914946         4  12-20
2026-11-28  sáb        7256         1  12
2026-11-29  dom       10766         1  12
2026-11-30  lun     2416694         4  12-20
```

`linea.py dias datos/historia.csv grabadora`:

```text
fecha       día       bytes  destinos  horas UTC
2026-11-17  mar   209192040         2  13-20
2026-11-18  mié   201288270         2  13-20
2026-11-19  jue   220360744         2  13-20
2026-11-20  vie   206459018         2  13-20
2026-11-21  sáb   204829256         2  13-20
2026-11-22  dom   205908490         2  13-20
2026-11-23  lun   209182052         2  13-20
2026-11-24  mar   223487264         2  13-20
2026-11-25  mié   193133726         2  13-20
2026-11-26  jue   208323014         2  13-20
2026-11-27  vie   194286760         2  13-20
2026-11-28  sáb   214151488         2  13-20
2026-11-29  dom   194500716         2  13-20
2026-11-30  lun   199326436         2  13-20
```

**Output B.** `linea.py linea datos/historia.csv`:

```text
equipo     medida    días     mediana      mínimo      máximo
mostrador  bytes       14      559081      490640      640992
mostrador  destinos    14           4           4           5
mostrador  horas       14  06 12-21
oficina    bytes       14     2430906        7172     2914946
oficina    destinos    14           4           1           5
oficina    horas       14  12-20
grabadora  bytes       14   206183754   193133726   223487264
grabadora  destinos    14           2           2           2
grabadora  horas       14  13-20
secado     bytes       14        8505        8050        8680
secado     destinos    14           1           1           1
secado     horas       14  00 03 06 09 12 15 18 21
```

`linea.py linea datos/historia.csv --habiles`:

```text
equipo     medida    días     mediana      mínimo      máximo
mostrador  bytes       10      558500      490640      640992
mostrador  destinos    10           4           4           5
mostrador  horas       10  06 12-21
oficina    bytes       10     2614245     2334938     2914946
oficina    destinos    10           4           4           5
oficina    horas       10  12-20
grabadora  bytes       10   207391016   193133726   223487264
grabadora  destinos    10           2           2           2
grabadora  horas       10  13-20
secado     bytes       10        8540        8050        8680
secado     destinos    10           1           1           1
secado     horas       10  00 03 06 09 12 15 18 21
```

`linea.py comparar datos/historia.csv datos/dia-15.csv`:

```text
mostrador
  bytes         542086  dentro         mediana 559081, rango 490640 a 640992
  destinos           4  dentro         mediana 4, rango 4 a 5
  horas     dentro
oficina
  bytes        2670632  dentro         mediana 2430906, rango 7172 a 2914946
  destinos          16  FUERA, arriba  mediana 4, rango 1 a 5
  horas     dentro
grabadora
  bytes     6428759884  FUERA, arriba  mediana 206183754, rango 193133726 a 223487264
  destinos           3  FUERA, arriba  mediana 2, rango 2 a 2
  horas     FUERA, nuevas: 05
secado
  bytes           6580  FUERA, abajo   mediana 8505, rango 8050 a 8680
  destinos           1  dentro         mediana 1, rango 1 a 1
  horas     dentro; faltan: 15 18
agente
  sin historia: no hay con qué comparar. Mandó 4834448 bytes a 4 destinos, horas 11-19
```

**Output C.** `linea.py destinos datos/dia-15.csv grabadora`:

```text
destino                  prot  días  flujos       bytes  horas UTC
10.9.2.20:445            tcp      1       8   214251214  13-20
10.9.2.30:445            tcp      1       1  6214508320  05
10.9.2.53:53             udp      1       1         350  13
```

`linea.py destinos datos/dia-15.csv oficina`:

```text
destino                  prot  días  flujos       bytes  horas UTC
10.9.2.10:443            tcp      1       3      832482  13 16 19
10.9.2.20:445            tcp      1       3      831338  14 17 20
10.9.2.53:53             udp      1       1         980  12
203.0.113.140:443        tcp      1       1        1802  14
203.0.113.147:443        tcp      1       1        2382  14
203.0.113.154:443        tcp      1       1        1662  14
203.0.113.161:443        tcp      1       1        2218  14
203.0.113.168:443        tcp      1       1        2402  14
203.0.113.175:443        tcp      1       1        1884  14
203.0.113.182:443        tcp      1       1        2226  14
203.0.113.189:443        tcp      1       1        2202  14
203.0.113.196:443        tcp      1       1        2508  14
203.0.113.203:443        tcp      1       1        1662  14
203.0.113.210:443        tcp      1       1        1832  14
203.0.113.217:443        tcp      1       1        2314  14
203.0.113.25:443         tcp      1       3      980738  12 15 18
```

`linea.py destinos datos/dia-15.csv agente`:

```text
destino                  prot  días  flujos       bytes  horas UTC
10.9.2.10:443            tcp      1       3       91130  12 15 18
10.9.2.30:445            tcp      1       1        1240  13
10.9.2.53:53             udp      1       1         980  11
203.0.113.80:443         tcp      1       9     4741098  11-19
```

`linea.py destinos datos/historia.csv mostrador`:

```text
destino                  prot  días  flujos       bytes  horas UTC
10.9.2.10:443            tcp     14     140     6536024  12-21
10.9.2.53:53             udp     14      14        7980  12
198.51.100.77:443        tcp     14      14      580906  06
203.0.113.20:443         tcp     14      54      481806  13-21
10.9.2.20:445            tcp      3       3      253920  17
```

**Output D.** The files in `registros/`, translated. Open them only at point 2 of part 4.

`tareas.txt`, the workshop’s scheduled tasks. Times in UTC. Made-up data:

| When | Host | Task | Responsible |
| --- | --- | --- | --- |
| every day, 13:00 to 21:00 | `grabadora` | saves each batch in `archivo` (10.9.2.20:445) | Irma |
| day 1 of each month, 05:00 | `grabadora` | full backup to `copias` (10.9.2.30:445) | Irma |
| every day, every 3 hours | `secado` | sends temperature and humidity to `archivo` (10.9.2.20:9125) | Tadeo |
| Tuesday 1 December, 14:00 to 20:00 | `secado` | switched off to change the filter | Tadeo |
| Wednesdays, 18:00 | `oficina` | updates its programs from 203.0.113.60:443 | Nadia |

`copias.log`, written by the backup server. Times in UTC. Made-up data. `bytes` counts the files, not the packets. `inicio` is start, `fin` end, `completa` full, `estado=bien` fine, `rechazo` rejection and `sin-permiso` no permission:

```text
# Lo escribe el servidor de copias. Horas UTC. Datos inventados. «bytes» cuenta los archivos, no los paquetes.
2026-11-01T05:00:21Z inicio  origen=10.9.1.21 tipo=completa
2026-11-01T05:38:52Z fin     origen=10.9.1.21 tipo=completa bytes=5810226114 estado=bien
2026-12-01T05:00:47Z inicio  origen=10.9.1.21 tipo=completa
2026-12-01T05:40:41Z fin     origen=10.9.1.21 tipo=completa bytes=5978204160 estado=bien
2026-12-01T13:05:53Z rechazo origen=10.9.1.40 motivo=sin-permiso
```

`actualizaciones.txt`, written by each host when it updates its programs. Times in UTC. Made-up data. `desde` is from and `instaladas`, how many were installed:

```text
# Lo escribe cada equipo al actualizar sus programas. Horas UTC. Datos inventados.
2026-11-18T18:02 oficina desde=203.0.113.60 instaladas=3
2026-11-25T18:02 oficina desde=203.0.113.60 instaladas=1
```

`destinos.txt`, what each host needs to reach in order to work. Kept by whoever is responsible for the host. Made-up data:

| Host | Destination | What for | Responsible |
| --- | --- | --- | --- |
| `mostrador` | 10.9.2.53:53 | look up names | Nadia |
| `mostrador` | 10.9.2.10:443 | enter orders | Nadia |
| `mostrador` | 203.0.113.20:443 | take card payments | Nadia |
| `mostrador` | 10.9.2.20:445 | look at photos of finished boxes | Nadia |
| `oficina` | 10.9.2.53:53 | look up names | Nadia |
| `oficina` | 10.9.2.10:443 | see orders | Nadia |
| `oficina` | 10.9.2.20:445 | save documents | Nadia |
| `oficina` | 203.0.113.25:443 | email | Nadia |
| `oficina` | 203.0.113.60:443 | update programs | Nadia |
| `grabadora` | 10.9.2.53:53 | look up names | Irma |
| `grabadora` | 10.9.2.20:445 | save the batches | Irma |
| `grabadora` | 10.9.2.30:445 | each month’s full backup | Irma |
| `secado` | 10.9.2.20:9125 | send temperature and humidity | Tadeo |
| `agente` | 10.9.2.53:53 | look up names (registered: 1 December) | Irma |
| `agente` | 10.9.2.10:443 | read orders (registered: 1 December) | Irma |
| `agente` | 203.0.113.80:443 | use the model (registered: 1 December) | Irma |

At the end, under “Dados de baja: ya no tienen que verse” (retired: they should no longer be seen):

| Host | Destination | What for | Responsible |
| --- | --- | --- | --- |
| `mostrador` | 198.51.100.77:443 | remote support from the previous supplier; the contract ended on 31 August and the program still has to be removed | Nadia |

**Output E.** Round 5. In each table, the last line is day 15, which in the lab is in the other file. For A, `trabajo/historia.csv` has no lines at all.

A:

```text
fecha       día       bytes  destinos  horas UTC
2026-12-01  mar     7986430         6  13-17
```

B:

```text
fecha       día       bytes  destinos  horas UTC
2026-11-17  mar     7758084         3  01 13-18
2026-11-18  mié     8127648         4  01 13-18
2026-11-19  jue     8053524         4  01 13-18 22
2026-11-20  vie     7684422         4  01 13-18
2026-11-21  sáb     8127410         4  01 13-18
2026-11-22  dom     8201708         3  01 13-18
2026-11-23  lun     7832380         3  01 13-18 22
2026-11-24  mar     8423076         3  01 13-18
2026-11-25  mié     7462314         4  01 13-18
2026-11-26  jue     8127880         3  01 13-18
2026-11-27  vie     7314970         4  01 13-18
2026-11-28  sáb     7906064         4  01 13-18 22
2026-11-29  dom     6650094         3  01 13-18
2026-11-30  lun     7610480         3  01 13-18
2026-12-01  mar     3325046         4  01 07 13-18
```

C:

```text
fecha       día       bytes  destinos  horas UTC
2026-11-17  mar    42948176         5  05 09-12
2026-11-18  mié    53217504         6  05 09-12
2026-11-19  jue    42014144         5  05 09-12 22
2026-11-20  vie    43414864         6  05 09-12
2026-11-21  sáb    44815340         5  05 09-12
2026-11-22  dom    41547394         6  05 09-12
2026-11-23  lun    53684862         6  05 09-12 22
2026-11-24  mar    40613428         6  05 09-12
2026-11-25  mié    48549580         5  05 09-12
2026-11-26  jue    44815102         6  05 09-12
2026-11-27  vie    48083234         5  05 09-12
2026-11-28  sáb    42947896         5  05 09-12 22
2026-11-29  dom    43414696         5  05 09-12
2026-11-30  lun    49949846         5  05 09-12
2026-12-01  mar    45515704         6  05 09-12
```

D:

```text
fecha       día       bytes  destinos  horas UTC
2026-11-17  mar    83994322         4  09-13
2026-11-18  mié    66724394         4  09-13
2026-11-19  jue    87134572         4  09-13
2026-11-20  vie    83994516         3  09-13
2026-11-21  sáb    88704316         3  09-13
2026-11-22  dom    75359498         3  09-13
2026-11-23  lun    73004098         4  09-13
2026-11-24  mar    73004436         3  09-13
2026-11-25  mié    69079184         3  09-13
2026-11-26  jue    72219374         3  09-13
2026-11-27  vie    89489250         3  09-13
2026-11-28  sáb    86349496         3  09-13
2026-11-29  dom    80854228         4  09-13
2026-11-30  lun    76144284         4  09-13
2026-12-01  mar   304263450        10  09-13
```
