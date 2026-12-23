---
original: 6d1be15606e3
---
# A noisy rule and four ways to silence it

The practice adds up to 190 minutes in six parts. You can stop at the end of any of them: the note “To pick up later” says what to keep. If you do it in two sessions, the best break is at the end of part 3.

**Help allowed: documentation** in parts 1 to 5: the class texts, the lab’s README, the manuals and the linked pages. It’s for looking up how something is used, not for getting the result. In part 6, **no help**. Everything is free and needs no account.

**Before checking** write what you expect to see. **Afterwards** compare and explain the difference. Close each part with something your evidence shows and something it doesn’t.

**Choose a route** and note it down:

- **With Linux or macOS:** you need Bash and Python 3.9 or later. Nothing else gets installed. On Windows, a virtual machine with Linux or WSL, the Linux that is installed inside Windows, will do.
- **Without that:** you do the same work on paper or in a spreadsheet and use the saved output at the end. Next to each result write “read”, not “ran”.

All the data is made up. The programs read files: none of them captures traffic or looks at your network, and nothing uses the network after you download the lab. You don’t need Suricata.

**If something fails, don’t go on to the next step.** Write down the command and the message, and look at “If something fails” in the README.

## 1. The guide and the calculation (35 min)

1. Get the lab, if you don’t have it: `git clone --depth 1 https://github.com/pathsto/ciberseguridad`. Without `git`, on that same page, **Code** and **Download ZIP**. If you downloaded the ZIP, the first folder is called `ciberseguridad-main`. Then:

   ```sh
   cd ciberseguridad/tramos/seguridad-redes/labs/13-bajar-el-ruido
   python3 --version
   bash preparar.sh
   ls trabajo
   ```

   `python3 --version` has to show 3.9 or a higher number. `preparar.sh` creates `trabajo/`, where you’re going to write.
2. Read §3.2.3, “Detection Capabilities”, of [NIST’s guide SP 800-94](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-94.pdf), in English. It’s less than two pages. Answer in your own words and copy the short phrase you rely on:
   - Of the four capabilities it names, which one do you use for each change in this class: more precise, one alert per hour, an exception for one host and turning it off?
   - What two different things can “turning off an alert” mean? It’s in the footnote.
   - What does it ask you to review periodically, and why?
3. Redo the calculation from the reading: 10,000 connections, 10 problems, the rule detects 9 and alerts on 1% of the others. Then change **one thing at a time** and work out how many alerts there are and how much of them is useful:
   - a) the rule detects all 10 problems, and still alerts on 1% of the rest;
   - b) it detects 9, and alerts on 0.1% of the rest;
   - c) it detects 9 out of every 10, alerts on 1% of the rest, but there are 100 problems.
4. **Before calculating**, write down which of the three you think improves the queue most. Then compare. Which of the three can’t be achieved by touching the rule?

**To pick up later:** keep your answers and the three calculations.

## 2. Read the queue (25 min)

**Fictional case.** A kaleidoscope factory has an internal server, `pedidos` (orders). One part of its site, the one that starts with `/admin/`, is for administering it: users (`usuarios`), permissions (`permisos`) and prices (`precios`). Rule 1000013, “Request to the administration section”, alerts every time an unencrypted HTTP request to that server has the text `admin` anywhere in the path. The path is what comes after the server’s name: in `http://pedidos/admin/precios`, it’s `/admin/precios`.

1. Look at the alerts for the week of 9 to 13 November 2026, one per line:

   ```sh
   python3 contar.py ver datos/semana-1.csv
   ```

   The columns are the number, the UTC time, the host (`equipo`), the path (`ruta`) and the case (`caso`). The hosts are the backups (`respaldos`), management (`gestion`), the workshop (`taller`), the storeroom (`deposito`) and sales (`ventas`). The alerts are already labelled: someone reviewed them one by one. If the `caso` column says `P1`, that alert is about problem P1. If it has a dash, it isn’t about any problem.
2. Read who may request what, and that week’s list of problems:

   ```sh
   cat datos/permitido.txt
   cat datos/semana-1-problemas.csv
   ```

   Both files are in Spanish; their translation is in output A, at the end. Which problem has no alert? How was it found?
3. Count the three numbers **before** touching anything: useful, useless and missed cases.
4. Make a table of the useless alerts, grouped by host and path. For each group answer: did what the alert says happen? If it did, was it allowed? Next to it write **the rule was wrong** or **allowed**, and how many alerts there are.
5. Look at 28 and 35: the same host and the same path. Why is one a problem and the other not?

Without Linux or macOS: **output A**.

**To pick up later:** keep the three numbers and the table.

## 3. Four changes (40 min)

In `cambios/` (changes) there are four files, one line each:

| File | What it says | What it does |
| --- | --- | --- |
| `a-precisa.txt` | `cambio: ruta empieza /admin/` | Alerts only if the path starts like that |
| `b-limite.txt` | `cambio: limite 1 cada 60` | After an alert, silences that host for 60 minutes. At exactly 60 it can alert again |
| `c-excepto.txt` | `cambio: excepto respaldos` | Doesn’t alert on anything `respaldos` does |
| `d-apagar.txt` | `cambio: apagar` | Never alerts |

Each one is applied on its own, to the 44 alerts.

1. **Predict** which one removes most noise and which one misses most cases, leaving out turning it off.
2. With the list from part 2, work out **by hand** the three numbers for each change. In `b`, the 60 minutes run from the last alert that **went out** for that host.
3. Check it:

   ```sh
   python3 contar.py aplicar cambios/a-precisa.txt datos/semana-1.csv
   python3 contar.py aplicar cambios/b-limite.txt datos/semana-1.csv
   python3 contar.py aplicar cambios/c-excepto.txt datos/semana-1.csv
   python3 contar.py aplicar cambios/d-apagar.txt datos/semana-1.csv
   ```

   It gives the three numbers before (`antes`) and after (`después`): useful (`útiles`), useless (`inútiles`) and missed (`perdidos`). Then it says which cases (`cuáles`) were missed and which useful alerts were silenced (`se callan`); `ninguno` means none.
4. The limit silences four useful alerts and misses only one more case. Which one, and which earlier alert covered it up?
5. Which case does `a-precisa` miss, and what does that say about “more precise”?
6. Of the useless alerts that `a` and `c` remove, which were the rule’s mistakes and which were allowed? Do they overlap?
7. Why is P5 still missed in all four?

Without Linux or macOS: **output B**, after counting by hand.

**To pick up later:** keep the table with the three numbers for each change. This is a good place to stop.

## 4. A new round (25 min)

`trabajo/ronda.csv` has the alerts from another day at the same factory, and `trabajo/ronda-problemas.csv`, its problems. They change every time someone sets up the lab. The same `permitido.txt` applies.

1. Look at them:

   ```sh
   python3 contar.py ver trabajo/ronda.csv
   cat trabajo/ronda-problemas.csv
   ```

   In the second file, `por un aviso` means the problem was found through an alert, and `por el registro del servidor`, through the server’s log.
2. In `trabajo/respuestas.txt`, write by hand the three numbers for `antes` (before) and for each change, from A to D. Then, in `equivocada`, the numbers of the alerts where the **rule was wrong**. Don’t use `contar.py aplicar` yet.
3. Write down which line you trust least and check:

   ```sh
   bash check.sh ronda
   ```

   It says which line and which of the three numbers to review (`REVISAR`), not the answer.
4. Is the change that suited you best in week 1 still the best one in the round? What changed?

Without Linux or macOS: **output C**, which has round 5. You compare it with the solution.

**To pick up later:** keep your answers and the round number, which is in `trabajo/numero.txt`.

## 5. Your change, and the following week (40 min)

It’s Monday, 23 November 2026. Whoever reads the queue has a little time each week for this rule, enough for **12 alerts**. The change has to meet two conditions, in every week you test it on:

- 12 alerts or fewer remain;
- no problem the rule was already seeing is left without an alert.

1. Design it with week 1. You can combine several `cambio:` lines. Besides the ones you’ve seen, there are these forms:

   ```text
   cambio: ruta contiene /precios
   cambio: excepto gestion ruta /admin/usuarios
   cambio: excepto ventas desde 12:00 hasta 14:00
   ```

   These are examples of how to write it, not a suggestion. `contiene` means contains. `ruta` in an exception is the exact path. `desde` is from and `hasta`, until; `hasta` doesn’t include that time. The rule is always applied first, then the exceptions and finally the limit.
2. Write it in `trabajo/cambio.txt`, with the reason (`motivo`), the scope (`alcance`), the review date (`revisar`), the three numbers for week 1 before and after (`antes` and `despues`), and, in `no ve` (doesn’t see), something the rule won’t see with your change. The date goes as `2027-02-01`: it has to be later than 23 November 2026 and no later than 23 May 2027. Measure it like this:

   ```sh
   python3 contar.py aplicar trabajo/cambio.txt datos/semana-1.csv
   ```

3. The alerts for the week of 16 to 20 have arrived. **Before opening them**, write down: is your change going to meet the conditions? What would have to happen for it not to?

   ```sh
   python3 contar.py aplicar trabajo/cambio.txt datos/semana-2.csv
   python3 contar.py ver datos/semana-2.csv
   cat datos/semana-2-problemas.csv
   ```

   The translation of that last file is in output D.
4. Also try `cambios/c-excepto.txt` with week 2. In week 1 it missed no further case. What happened now?
5. If your change doesn’t meet the conditions, correct it and write down what showed you. From then on week 2 has also been used for choosing: meeting the conditions now isn’t a separate test. Write down which alerts you’d measure it with next. If it does, look in week 2 for a new useless alert that your change lets through, or explain why there isn’t one. Then:

   ```sh
   bash check.sh cambio
   ```

   It reviews the numbers, the date and that nothing is missing. Several changes meet the conditions. You judge the reason and the scope: would someone who wasn’t here understand what is silenced and why?

Without Linux or macOS: apply your change by hand to output A and, after writing down your prediction, to **output D**.

**To pick up later:** keep both versions of your record, if you corrected it.

## 6. The music boxes (25 min)

Both routes do this part the same way, on paper and with **no help**. Fictional case; the times are in UTC.

A workshop makes music boxes. The rule “A host uploaded more than 500 MB to the internet” adds up what the host uploads and what it downloads in a connection, and alerts if it goes over 500 MB. These are one week’s alerts:

| n | when | host | destination | uploaded | downloaded | what was found out |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Mon 02:00 | `camaras` | `copias.example` | 2,100 MB | 10 MB | The nightly copy, planned |
| 2 | Tue 02:00 | `camaras` | `copias.example` | 2,050 MB | 10 MB | The copy, planned |
| 3 | Tue 13:05 | `sonido` | `partituras.example` | 8 MB | 900 MB | Downloaded the week’s tunes |
| 4 | Wed 02:00 | `camaras` | `copias.example` | 2,200 MB | 10 MB | The copy, planned |
| 5 | Wed 03:20 | `caja` | `203.0.113.40` | 620 MB | 4 MB | Nobody asked for it: case M1 |
| 6 | Thu 02:00 | `camaras` | `copias.example` | 2,080 MB | 10 MB | The copy, planned |
| 7 | Thu 13:10 | `sonido` | `partituras.example` | 6 MB | 850 MB | Downloaded the week’s tunes |
| 8 | Thu 14:20 | `camaras` | `203.0.113.77` | 900 MB | 5 MB | Nobody asked for it: case M2 |
| 9 | Fri 02:00 | `camaras` | `copias.example` | 2,120 MB | 10 MB | The copy, planned |

`camaras` is the cameras’ host, `sonido`, the sound one, and `caja`, the till. On Friday case M3 came to light some other way: `oficina`, the office, uploaded 300 MB to `203.0.113.40` and nobody had asked for it. The rule didn’t alert.

This is the report you’re handed:

1. “Of the seven useless alerts, seven are the rule’s mistakes.”
2. “If the threshold goes from 500 to 1,000 MB, five alerts remain and none is useful.”
3. “An exception for `camaras` misses no case: its alerts are the nightly copy.”
4. “With a single alert per host per day, one more case is missed.”
5. “If the rule counts only what is uploaded, two alerts go away and no further case is missed.”
6. “If the threshold drops to 250 MB and only uploads are counted, M3 is no longer missed, and the only alert added is its own.”

Hand in:

- today’s three numbers;
- a verdict on each point: whether it holds or not, and with which row or which missing piece of data;
- the change you’d make, with its three numbers, reason, scope and review date;
- which piece of data you’d ask for before touching the threshold, and what would change depending on what you find.

**To pick up later:** keep your verdict before opening the solution.

## Saved output

This is real output from this lab, run by its `probar.sh` on 23 December 2026 on Ubuntu 24.04, with Python 3.12.3. The data is always the same, so on your machine it has to come out the same.

**Output A.** Week 1’s alerts, who may request what and the problems:

```text
$ python3 contar.py ver datos/semana-1.csv
 n  hora UTC          equipo     ruta                        caso
 1  lun 09/11 00:15   respaldos  /admin/respaldo             -
 2  lun 09/11 06:15   respaldos  /admin/respaldo             -
 3  lun 09/11 12:15   respaldos  /admin/respaldo             -
 4  lun 09/11 13:05   ventas     /ayuda/administrar-envios   -
 5  lun 09/11 13:20   ventas     /ayuda/administrar-envios   -
 6  lun 09/11 14:10   gestion    /admin/usuarios             -
 7  lun 09/11 14:30   gestion    /admin/permisos             -
 8  lun 09/11 17:40   taller     /ayuda/administrar-colores  -
 9  lun 09/11 18:15   respaldos  /admin/respaldo             -
10  mar 10/11 00:15   respaldos  /admin/respaldo             -
11  mar 10/11 06:15   respaldos  /admin/respaldo             -
12  mar 10/11 12:15   respaldos  /admin/respaldo             -
13  mar 10/11 12:30   ventas     /ayuda/administrar-envios   -
14  mar 10/11 14:02   taller     /admin/usuarios             P1
15  mar 10/11 14:03   taller     /admin/usuarios             P1
16  mar 10/11 14:05   taller     /admin/permisos             P1
17  mar 10/11 18:05   deposito   /fotos/equipo-admin.jpg     -
18  mar 10/11 18:15   respaldos  /admin/respaldo             -
19  mié 11/11 00:15   respaldos  /admin/respaldo             -
20  mié 11/11 06:15   respaldos  /admin/respaldo             -
21  mié 11/11 12:15   respaldos  /admin/respaldo             -
22  mié 11/11 13:00   gestion    /admin/precios              -
23  mié 11/11 15:10   deposito   /ayuda/administrar-envios   -
24  mié 11/11 15:32   deposito   /admin/precios              P2
25  mié 11/11 18:15   respaldos  /admin/respaldo             -
26  mié 11/11 19:20   ventas     /ayuda/administrar-envios   -
27  jue 12/11 00:15   respaldos  /admin/respaldo             -
28  jue 12/11 04:40   gestion    /admin/usuarios             P3
29  jue 12/11 04:41   gestion    /admin/usuarios             P3
30  jue 12/11 06:15   respaldos  /admin/respaldo             -
31  jue 12/11 12:15   respaldos  /admin/respaldo             -
32  jue 12/11 12:45   taller     /ayuda/administrar-colores  -
33  jue 12/11 13:10   taller     /ayuda/administrar-colores  -
34  jue 12/11 16:00   ventas     /fotos/equipo-admin.jpg     -
35  jue 12/11 17:15   gestion    /admin/usuarios             -
36  jue 12/11 18:15   respaldos  /admin/respaldo             -
37  vie 13/11 00:15   respaldos  /admin/respaldo             -
38  vie 13/11 06:15   respaldos  /admin/respaldo             -
39  vie 13/11 12:15   respaldos  /admin/respaldo             -
40  vie 13/11 14:25   deposito   /ayuda/administrar-envios   -
41  vie 13/11 15:05   gestion    /admin/precios              -
42  vie 13/11 17:50   ventas     /ayuda/administrar-envios   -
43  vie 13/11 18:15   respaldos  /admin/respaldo             -
44  vie 13/11 19:30   ventas     /viejo/admin/usuarios       P4
$ cat datos/permitido.txt
Fábrica de caleidoscopios (caso ficticio). Quién puede pedir la administración del servidor `pedidos`.
Horas en UTC. La fábrica está tres horas atrás.

equipo      qué puede pedir                       cuándo
respaldos   /admin/respaldo                       a toda hora; lo hace cada seis horas
gestion     todo lo que empieza con /admin/       de lunes a viernes, de 11:00 a 20:00

Cualquier otro pedido a la administración es un problema: hay que averiguar qué pasó.
La copia vieja, /viejo/admin/, también es administración, y nadie tiene permiso para usarla.
$ cat datos/semana-1-problemas.csv
caso,como_se_supo,que_paso
P1,por un aviso,"taller pidió los usuarios y los permisos, el martes a la mañana"
P2,por un aviso,"deposito pidió los precios de la administración, el miércoles"
P3,por un aviso,"gestion pidió los usuarios el jueves a las 04:40, fuera de su horario"
P4,por un aviso,"ventas pidió los usuarios en la copia vieja, el viernes"
P5,por el registro del servidor,"visitas pidió los usuarios por HTTPS: la regla mira HTTP sin cifrar"
```

What `permitido.txt` says: who may request the administration section of the server `pedidos`, with times in UTC; the factory is three hours behind.

| Host | What it may request | When |
| --- | --- | --- |
| `respaldos` | `/admin/respaldo` | At any time; it does so every six hours |
| `gestion` | Everything that starts with `/admin/` | Monday to Friday, from 11:00 to 20:00 |

Any other request to the administration section is a problem: you have to find out what happened. The old copy, `/viejo/admin/`, is also part of the administration section, and nobody is allowed to use it.

And the problems:

| Case | How it was found | What happened |
| --- | --- | --- |
| P1 | Through an alert | `taller` requested the users and the permissions, on Tuesday morning |
| P2 | Through an alert | `deposito` requested the administration section’s prices, on Wednesday |
| P3 | Through an alert | `gestion` requested the users on Thursday at 04:40, outside its hours |
| P4 | Through an alert | `ventas` requested the users in the old copy, on Friday |
| P5 | Through the server’s log | `visitas`, the visitors’ host, requested the users over HTTPS: the rule looks at unencrypted HTTP |

**Output B.** The four changes on week 1. Open it after counting by hand:

```text
$ python3 contar.py aplicar cambios/a-precisa.txt datos/semana-1.csv
          útiles  inútiles  perdidos   cuáles
antes          7        37         1   P5
después        6        25         2   P4 P5
avisos útiles que se callan: 44
$ python3 contar.py aplicar cambios/b-limite.txt datos/semana-1.csv
          útiles  inútiles  perdidos   cuáles
antes          7        37         1   P5
después        3        34         2   P2 P5
avisos útiles que se callan: 15 16 24 29
$ python3 contar.py aplicar cambios/c-excepto.txt datos/semana-1.csv
          útiles  inútiles  perdidos   cuáles
antes          7        37         1   P5
después        7        17         1   P5
avisos útiles que se callan: ninguno
$ python3 contar.py aplicar cambios/d-apagar.txt datos/semana-1.csv
          útiles  inútiles  perdidos   cuáles
antes          7        37         1   P5
después        0         0         5   P1 P2 P3 P4 P5
avisos útiles que se callan: 14 15 16 24 28 29 44
```

**Output C.** Round 5:

```text
$ python3 contar.py ver trabajo/ronda.csv
 n  hora UTC          equipo     ruta                        caso
 1  mié 18/11 00:15   respaldos  /admin/respaldo             -
 2  mié 18/11 04:56   gestion    /admin/permisos             R3
 3  mié 18/11 06:15   respaldos  /admin/respaldo             -
 4  mié 18/11 12:15   respaldos  /admin/respaldo             -
 5  mié 18/11 14:17   deposito   /ayuda/administrar-envios   -
 6  mié 18/11 14:26   gestion    /admin/permisos             -
 7  mié 18/11 14:54   taller     /viejo/admin/precios        R2
 8  mié 18/11 14:57   deposito   /admin/usuarios             R1
 9  mié 18/11 15:00   ventas     /fotos/equipo-admin.jpg     -
10  mié 18/11 18:15   respaldos  /admin/respaldo             -
11  mié 18/11 18:21   respaldos  /admin/usuarios             R4
$ cat trabajo/ronda-problemas.csv
caso,como_se_supo
R1,por un aviso
R2,por un aviso
R3,por un aviso
R4,por un aviso
```

**Output D.** Week 2. Don’t open it until point 3 of part 5:

```text
$ python3 contar.py ver datos/semana-2.csv
 n  hora UTC          equipo     ruta                        caso
 1  lun 16/11 00:15   respaldos  /admin/respaldo             -
 2  lun 16/11 06:15   respaldos  /admin/respaldo             -
 3  lun 16/11 12:15   respaldos  /admin/respaldo             -
 4  lun 16/11 13:15   ventas     /ayuda/administrar-envios   -
 5  lun 16/11 14:20   gestion    /admin/usuarios             -
 6  lun 16/11 16:40   taller     /ayuda/administrar-colores  -
 7  lun 16/11 18:15   respaldos  /admin/respaldo             -
 8  mar 17/11 00:15   respaldos  /admin/respaldo             -
 9  mar 17/11 06:15   respaldos  /admin/respaldo             -
10  mar 17/11 12:15   respaldos  /admin/respaldo             -
11  mar 17/11 12:20   deposito   /ayuda/administrar-envios   -
12  mar 17/11 15:10   gestion    /admin/precios              -
13  mar 17/11 18:15   respaldos  /admin/respaldo             -
14  mié 18/11 00:15   respaldos  /admin/respaldo             -
15  mié 18/11 06:15   respaldos  /admin/respaldo             -
16  mié 18/11 06:22   respaldos  /admin/usuarios             P6
17  mié 18/11 06:24   respaldos  /admin/permisos             P6
18  mié 18/11 12:15   respaldos  /admin/respaldo             -
19  mié 18/11 13:40   gestion    /admin/permisos             -
20  mié 18/11 14:05   ventas     /ayuda/admin/envios         -
21  mié 18/11 18:15   respaldos  /admin/respaldo             -
22  jue 19/11 00:15   respaldos  /admin/respaldo             -
23  jue 19/11 06:15   respaldos  /admin/respaldo             -
24  jue 19/11 12:15   respaldos  /admin/respaldo             -
25  jue 19/11 13:30   ventas     /ayuda/admin/envios         -
26  jue 19/11 15:18   taller     /admin/precios              P7
27  jue 19/11 18:10   taller     /ayuda/administrar-colores  -
28  jue 19/11 18:15   respaldos  /admin/respaldo             -
29  vie 20/11 00:15   respaldos  /admin/respaldo             -
30  vie 20/11 06:15   respaldos  /admin/respaldo             -
31  vie 20/11 12:15   respaldos  /admin/respaldo             -
32  vie 20/11 12:50   deposito   /ayuda/admin/envios         -
33  vie 20/11 14:45   gestion    /admin/precios              -
34  vie 20/11 16:25   ventas     /fotos/equipo-admin.jpg     -
35  vie 20/11 18:15   respaldos  /admin/respaldo             -
$ cat datos/semana-2-problemas.csv
caso,como_se_supo,que_paso
P6,por un aviso,"respaldos pidió los usuarios y los permisos, que no necesita para copiar"
P7,por un aviso,"taller pidió los precios de la administración, el jueves"
$ python3 contar.py aplicar cambios/a-precisa.txt datos/semana-2.csv
          útiles  inútiles  perdidos   cuáles
antes          3        32         0   -
después        3        24         0   -
avisos útiles que se callan: ninguno
$ python3 contar.py aplicar cambios/b-limite.txt datos/semana-2.csv
          útiles  inútiles  perdidos   cuáles
antes          3        32         0   -
después        1        32         1   P6
avisos útiles que se callan: 16 17
$ python3 contar.py aplicar cambios/c-excepto.txt datos/semana-2.csv
          útiles  inútiles  perdidos   cuáles
antes          3        32         0   -
después        1        12         1   P6
avisos útiles que se callan: 16 17
$ python3 contar.py aplicar cambios/d-apagar.txt datos/semana-2.csv
          útiles  inútiles  perdidos   cuáles
antes          3        32         0   -
después        0         0         2   P6 P7
avisos útiles que se callan: 16 17 26
```

What `semana-2-problemas.csv` says:

| Case | How it was found | What happened |
| --- | --- | --- |
| P6 | Through an alert | `respaldos` requested the users and the permissions, which it doesn’t need for copying |
| P7 | Through an alert | `taller` requested the administration section’s prices, on Thursday |
