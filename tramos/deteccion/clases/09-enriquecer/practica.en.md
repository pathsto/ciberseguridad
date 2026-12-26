---
original: 7249c4834574
---
# Twelve alerts from Amancay

The practice adds up to 175 minutes in six parts. You can stop at the end of any of them: the note “To pick up later” says what to keep. If you do it in two sessions, the best break is at the end of part 3.

**Help allowed: documentation** in parts 1 to 5: the class texts, the lab’s README and the linked pages. It’s for looking up how something is used, not for being given the result. In part 6, **no help**. Everything is free and needs no account.

**Before checking** write down what you expect to see. **Afterwards** compare and explain the difference. Close each part with something your evidence shows and something it doesn’t.

**Choose a route** and write it down:

- **With Linux or macOS:** you need Bash and Python 3.9 or later, which already includes SQLite. Nothing else gets installed. On Windows, WSL, the Linux that installs inside Windows, or a virtual machine with Linux will do.
- **Without that:** you do the same work on paper with the saved outputs at the end, and correct yourself with the solution. Next to each result write “read”, not “ran”.

All the data is made up, the list of addresses too. The programs read files from their own folder: none of them uses the network. Don’t visit the addresses in the alerts.

**If something fails, don’t go on to the next step.** Write down the command and the message, and look at “If something fails” in the README.

## 1. The reading and the papers (30 min)

1. Get the lab, if you don’t have it: `git clone --depth 1 https://github.com/pathsto/ciberseguridad`. Without `git`, on that same page, **Code** and **Download ZIP**. If you downloaded the ZIP, the first folder is called `ciberseguridad-main`. Then:

   ```sh
   cd ciberseguridad/tramos/deteccion/labs/09-enriquecer
   python3 --version
   bash preparar.sh
   ls trabajo
   ```

   `python3 --version` has to show 3.9 or a higher number. `preparar.sh` creates `trabajo/` (work), with the database already loaded and three files to complete.
2. Read [§3.2.7](https://www.rfc-editor.org/rfc/rfc9424.html#section-3.2.7) and [§5.2](https://www.rfc-editor.org/rfc/rfc9424.html#section-5.2) of RFC 9424, with its three parts. An *IoC* is an indicator of compromise; a *false positive*, an alert about something that wasn’t a problem; a *staging server*, a server from which an attack downloads what it still needs; *TTPs*, the attacker’s methods; *PoP*, a pyramid that ranks indicators by how hard they are for the attacker to change. Answer in your own words:
   - Name three reasons why an indicator reaches the end of its useful life. Is there one that depends neither on the attacker nor on the defender?
   - What does it recommend doing with the indicator then, and what for?
   - Put these three addresses in order, from the most precise sign to the least: that of a legitimate site that was attacked, that of a server the attacker owns, that of a cloud service that reassigns addresses.
   - Why does an address say less about a machine today than it used to?

   If the page doesn’t open, use the summary in the second reading and write that down.
3. **The case, fictional.** The Biblioteca Rodante Amancay lends books from a bus and has a main building. Irene Paz, Tomás Luna and Rocío Vera work there. All three people use the account `mostrador` (front desk); `copias` is the backup service and `asistente-catalogo`, an AI agent. It’s Friday 11 December 2026. There are twelve alerts from the week:

   ```sh
   python3 amancay.py mostrar datos/alertas.csv
   ```

   The columns are the time (`hora`), the rule (`regla`), the machine (`equipo`), the account (`actor`), the internet address the alert names (`direccion`) and the log line it came from (`evento`). Some alerts carry no account and others no address, because the log they came from doesn’t say. The rules are: new address (`dirección nueva`), many reads (`muchas lecturas`), unusual sign-in (`ingreso poco habitual`), deletion of many files (`borrado de muchos archivos`) and many changes together (`muchos cambios juntos`).
4. Look at the four papers, and up to which day each one is current:

   ```sh
   python3 amancay.py mostrar datos/inventario.csv
   python3 amancay.py mostrar datos/cuentas.csv
   python3 amancay.py mostrar datos/cambios.csv
   python3 amancay.py mostrar datos/sospechosas.csv
   python3 amancay.py mostrar datos/fuentes.csv
   ```

   | File | What it brings |
   | --- | --- |
   | `inventario.csv` | Each machine’s owner (`dueno`) and importance (`importancia`): high (`alta`), medium (`media`) or low (`baja`) |
   | `cuentas.csv` | Each account’s identity and role (`rol`). `préstamos` is lending; `datos de los socios`, members’ data; `recorridos`, routes. `(compartida)` marks a shared account |
   | `cambios.csv` | The planned changes: the machine, what (`que`) and the account in charge (`cuenta`). In order: weekly backup, update the database, hand the machine over to Tomás, review old records |
   | `sospechosas.csv` | The flagged addresses, their use (`uso`), the reason (`motivo`) and when they expire (`vence`) |
   | `fuentes.csv` | Up to which day each paper is current (`al_dia`) |

   In all of them, `desde` is from, `hasta` is until and `anotado` is the day the row was written. All times are in UTC. A dash is an empty cell. In the list of addresses, `propia` means that only the attacker uses it, and `compartida`, that many sites do.
5. **Predict**, without looking row by row: which paper do you think will give the most trouble when joining it, and why?

**To pick up later:** keep your answers and your prediction.

## 2. Six alerts by hand (30 min)

In `trabajo/filas.csv` (rows) there are seven alerts. AL-02 is done:

```text
alerta,inventario,cuentas,cambios,sospechosas
AL-02,I1,K6,C1,ninguna
```

They are the rows that held on the 8th at 05:20:00Z: `archivos` in the inventory (I1), `copias` in the accounts (K6) and a change planned on `archivos`, from 05:00 to 06:00 (C1). The alert carries no address, so the last cell gets `ninguna` (none).

1. Complete the other six. Each cell gets **the id of the row that held at the time of the alert**, or `ninguna`. In the changes, look it up by machine and by time.
2. Next to it, on paper, write down for each one what you looked at to choose, and in which ones there was more than one possible row.
3. **Don’t run anything yet.** Write down which cell you doubt most. Then:

   ```sh
   bash check.sh filas
   ```

   It says which cell to review, not the answer: `revisá` is “review”, and it names the machine (`el equipo`), the account (`la cuenta`) or the address (`la dirección`). `falta` means it’s missing. If one doesn’t match, find which rule from the readings you didn’t apply, and write it down.
4. Answer: in which alert does the `ninguna` cell worry you more than an id? Why?

Without Linux or macOS: write the table on paper with **outputs A**.

**To pick up later:** keep `filas.csv` and the rules you wrote down.

## 3. The query you inherited (45 min)

`trabajo/contexto.sql` (context) already joins the alerts with the four papers. Someone wrote it in a hurry, and it runs without giving any error.

1. See what it gives. `ver` (see) runs that query and shows the five values, without their sources:

   ```sh
   python3 amancay.py ver
   ```

   The last line says how many rows (`filas`) and how many different alerts (`alertas distintas`) came out. The texts are: `sin dato`, no data; `no trae cuenta`, it carries no account; `ninguno anotado`, none written down; `nada vigente`, nothing in force; `señalada`, flagged; `señalada, pero compartida`, flagged but shared; `no trae dirección`, it carries no address. Compare with your rows from part 2 and with the count you expected. Write down everything that doesn’t match, before touching anything.
2. Look at one alert with its sources:

   ```sh
   python3 amancay.py ver AL-06
   ```

3. Open `trabajo/contexto.sql` with a text editor. At the top are the columns. `COALESCE(a, b)` gives the first of the two that isn’t `NULL`, and `CASE` chooses according to the first condition that is met. Below are the four joins: **the one with `cuentas` is right**, and serves as your model. In the rest there are **four mistakes**: three in the joins and one in the columns.
4. Correct them **one at a time**. Before each change, write down which alerts are going to change and how many rows are going to come out. Then run `python3 amancay.py ver` and compare. Where a value is missing from the inventory, the text is `sin dato`.
5. With all four corrected:

   ```sh
   python3 amancay.py ver
   bash check.sh contexto
   ```

   It tries your query with Amancay’s alerts and with another 40 made-up databases, which bring cases on the edges. If it fails, it says in which alert and which value to look at.
6. Ask for the alerts that are still missing something:

   ```sh
   python3 amancay.py consultar "SELECT id FROM contexto WHERE importancia = 'sin dato' OR cuenta = 'sin dato'"
   ```

   What would you ask Irene to complete first in her papers?
7. Answer: which of the four mistakes did **not** change the number of rows, and how did you find it? Was there more than one?

Without Linux or macOS: **outputs B** have what the inherited query gives, and its joins. Write the corrections on paper and the result you expect.

**To pick up later:** keep `contexto.sql` and your notes. This is a good place to stop.

## 4. What would have changed (25 min)

1. Keep a copy with `cp trabajo/contexto.sql trabajo/contexto-bueno.sql`. In `trabajo/contexto.sql`, replace the inventory’s two date conditions with a single one, `AND i.hasta IS NULL`. **Predict** how many rows come out and what AL-06 says. Then:

   ```sh
   python3 amancay.py ver
   python3 amancay.py ver AL-06
   ```

2. Go back to the good one with `cp trabajo/contexto-bueno.sql trabajo/contexto.sql`. Now delete only the expiry condition, in the join with `sospechosas`, and repeat the prediction: how many rows come out and which alerts change.
3. Go back to the good one again, and check it with `bash check.sh contexto`.
4. Complete this table for the four traps. In the last column write the decision someone would have made with the wrong value:

   | Trap | Alert | With the mistake it says | Correctly, it says | What would have been decided wrongly |
   | --- | --- | --- | --- | --- |
   | A machine that changed owner | … | … | … | … |
   | An expired indicator | … | … | … | … |
   | An address shared by many sites | … | … | … | … |
   | A change planned for another machine | … | … | … | … |

   In the third one, the mistake is reading “flagged” without the rest.
5. Three alerts the query doesn’t fully answer. For each one, write in two sentences what the context says and what is still to be looked at:
   - **AL-02 and AL-03.** Both find C1. Does it explain them equally?
   - **AL-04.** Look at it with `python3 amancay.py ver AL-04`. What does the date of the address tell you?
   - **AL-10.** What do you know and not know about `tablet-1`? Would you send it to the end of the queue?

Without Linux or macOS: make the predictions and the table with **outputs A**. The date of each value is the `anotado` column. Then compare with the solution.

**To pick up later:** keep the table and your sentences.

## 5. What you don’t ask outside (15 min)

Someone wants to find out more and suggests these eight requests. In `trabajo/afuera.csv` (outside), write `si` (yes) when it can be done that way, `no` when it can’t, and the reason (`motivo`). Use the rule from the third reading: don’t do it if the request carries data about the organization or its people, or if it reaches whoever may be behind the problem.

- **Q1.** Uploading `socios.xlsx` (members), one of the files on `archivos`, to a free site that analyses files.
- **Q2.** Opening `http://203.0.113.99/` from `puesto-1`, to see what’s there.
- **Q3.** Searching for `203.0.113.99` in the copy of the list Amancay already has.
- **Q4.** Typing into a search engine: “Irene Paz file deletion Biblioteca Rodante Amancay”.
- **Q5.** Downloading the full list of suspicious addresses, as every Monday, even though only one is of interest today.
- **Q6.** Pasting the twelve enriched alerts into a public AI assistant, to have them summarized.
- **Q7.** Searching the web for “RFC 9424 end of life”.
- **Q8.** Asking about `http://amancay-rocio-vera.ingreso.example/`, which arrived in an email, on a site that publishes the links it receives.

Write down which one made you hesitate. Then:

```sh
bash check.sh afuera
```

The program compares the `si` or the `no`. You compare the reasons with the solution. For each `no`, write how you would find out something similar without that request.

**To pick up later:** keep `afuera.csv` and your alternatives.

## 6. The botanical garden (30 min)

Both routes do this part the same way, on paper and **with no help**. Fictional case.

Abel and Celia work at a botanical garden. Today is 20 October 2026, and all times are in UTC. These are the papers:

| Paper | id | What it says | From | Until, or expires | Written on |
| --- | --- | --- | --- | --- | --- |
| Inventory | I1 | `riego-1`, Abel’s, high importance | 1 Feb 00:00 | 14 Oct 10:00 | 1 Feb |
| Inventory | I2 | `riego-1`, Celia’s, high importance | 14 Oct 10:00 | | 14 Oct |
| Inventory | I3 | `vivero-pc`, Celia’s, importance blank | 1 May 00:00 | | 1 May |
| Accounts | K1 | `abel`: watering | 1 Feb 00:00 | 14 Oct 10:00 | 1 Feb |
| Accounts | K2 | `abel`: purchases | 14 Oct 10:00 | | 14 Oct |
| Changes | C1 | `riego-1`: program the valves, assigned to `celia` | 14 Oct 09:00 | 14 Oct 11:00 | 12 Oct |
| Changes | C2 | `vivero-pc`: delete old photos, assigned to `celia` | 16 Oct 15:00 | 16 Oct 16:00 | 17 Oct |
| Addresses | S1 | `198.51.100.9`, exclusive | 1 Sep 00:00 | 15 Oct 00:00 | 2 Sep |
| Addresses | S2 | `203.0.113.7`, exclusive | 13 Oct 00:00 | 13 Nov 00:00 | 18 Oct |

The four papers are current up to 19 October. And these are the alerts:

| | Time | Machine | Account | Address | What happened |
| --- | --- | --- | --- | --- | --- |
| 1 | 14 Oct 09:30 | `riego-1` | `abel` | | Changed the valves’ program |
| 2 | 14 Oct 10:00 | `riego-1` | `abel` | | Signed in to the machine |
| 3 | 15 Oct 00:00 | `vivero-pc` | | `198.51.100.9` | Connected to that address |
| 4 | 16 Oct 15:20 | `vivero-pc` | `celia` | | Deleted 900 photos |
| 5 | 17 Oct 22:10 | `dron-2` | | `203.0.113.7` | Connected to that address |

Hand in:

1. for each alert, the row that held in each paper, or “none”;
2. the importance you write in 3 and in 5, with its source and its date;
3. what can be written about C1 next to alert 1;
4. what can be written about C2 next to alert 4, and what can’t;
5. your answer to this comment about alert 5: “On the 17th the list didn’t have that address, and the drone isn’t in the inventory. It goes last”;
6. yes or no, with the reason: (a) uploading some of the 900 recovered photos to a public site that says whether a file is harmful; (b) searching your own logs for which other machines connected to `203.0.113.7`; (c) opening `203.0.113.7` with a browser.

**To pick up later:** keep your answer before opening the solution.

## Saved outputs

These are real outputs from this lab, run on 23 December 2026 on macOS with Python 3.14.3 and SQLite 3.53.4. `probar.sh` compares them with what comes out on Ubuntu every time the lab changes. The data is always the same, so on your machine they should be identical.

**Outputs A.** The alerts and the papers:

```text
$ python3 amancay.py mostrar datos/alertas.csv
id     hora                  regla                       equipo     actor               direccion      evento
AL-01  2026-12-07T14:20:00Z  dirección nueva             puesto-1   mostrador           203.0.113.50   flujos.csv:212
AL-02  2026-12-08T05:20:00Z  muchas lecturas             archivos   copias              -              ingresos.log:301
AL-03  2026-12-08T05:40:00Z  muchas lecturas             archivos   irene               -              ingresos.log:304
AL-04  2026-12-08T10:15:00Z  dirección nueva             agentes    -                   198.51.100.77  flujos.csv:240
AL-05  2026-12-08T14:05:00Z  dirección nueva             bibliobus  -                   198.51.100.20  flujos.csv:251
AL-06  2026-12-08T16:40:00Z  ingreso poco habitual       puesto-2   tomas               -              ingresos.log:338
AL-07  2026-12-08T21:30:00Z  borrado de muchos archivos  archivos   irene               -              ingresos.log:352
AL-08  2026-12-08T21:45:00Z  muchos cambios juntos       catalogo   irene               -              base.csv:118
AL-09  2026-12-09T15:00:00Z  ingreso poco habitual       puesto-2   tomas               -              ingresos.log:390
AL-10  2026-12-09T18:30:00Z  dirección nueva             tablet-1   -                   203.0.113.99   flujos.csv:297
AL-11  2026-12-10T13:30:00Z  muchas lecturas             agentes    asistente-catalogo  -              agente.jsonl:140
AL-12  2026-12-11T02:10:00Z  ingreso poco habitual       archivos   prueba              -              ingresos.log:447

$ python3 amancay.py mostrar datos/inventario.csv
id  equipo     dueno       importancia  desde                 hasta                 anotado
I1  archivos   Irene Paz   alta         2026-03-02T12:00:00Z  -                     2026-03-02
I2  catalogo   Irene Paz   alta         2026-03-02T12:00:00Z  -                     2026-03-02
I3  agentes    Tomás Luna  media        2026-10-01T12:00:00Z  -                     2026-10-01
I4  puesto-1   Irene Paz   media        2026-03-02T12:00:00Z  -                     2026-03-02
I5  puesto-2   Rocío Vera  baja         2026-03-02T12:00:00Z  2026-12-09T15:00:00Z  2026-03-02
I6  puesto-2   Tomás Luna  alta         2026-12-09T15:00:00Z  -                     2026-12-09
I7  bibliobus  Rocío Vera  -            2026-08-03T12:00:00Z  -                     2026-08-03

$ python3 amancay.py mostrar datos/cuentas.csv
id  cuenta              identidad               rol                     desde                 hasta                 anotado
K1  irene               irene-paz               administra los equipos  2026-03-02T12:00:00Z  -                     2026-03-02
K2  tomas               tomas-luna              préstamos               2026-03-02T12:00:00Z  2026-12-09T15:00:00Z  2026-03-02
K3  tomas               tomas-luna              datos de los socios     2026-12-09T15:00:00Z  -                     2026-12-09
K4  rocio               rocio-vera              recorridos              2026-03-02T12:00:00Z  -                     2026-03-02
K5  mostrador           mostrador (compartida)  préstamos               2026-03-02T12:00:00Z  -                     2026-03-02
K6  copias              copias                  servicio de copias      2026-03-02T12:00:00Z  -                     2026-03-02
K7  asistente-catalogo  asistente-catalogo      agente de IA            2026-10-01T12:00:00Z  -                     2026-10-01

$ python3 amancay.py mostrar datos/cambios.csv
id  equipo    que                      cuenta              desde                 hasta                 anotado
C1  archivos  copia semanal            copias              2026-12-08T05:00:00Z  2026-12-08T06:00:00Z  2026-12-01
C2  catalogo  actualizar la base       irene               2026-12-08T21:00:00Z  2026-12-08T22:00:00Z  2026-12-04
C3  puesto-2  pasar el equipo a Tomás  irene               2026-12-09T14:00:00Z  2026-12-09T16:00:00Z  2026-12-07
C4  agentes   revisar fichas viejas    asistente-catalogo  2026-12-10T13:00:00Z  2026-12-10T15:00:00Z  2026-12-09

$ python3 amancay.py mostrar datos/sospechosas.csv
id  direccion      uso         motivo                                        desde                 vence                 anotado
S1  203.0.113.50   propia      imitaba una página de ingreso                 2026-10-05T00:00:00Z  2026-12-01T00:00:00Z  2026-10-06
S2  198.51.100.20  compartida  uno de sus sitios repartía un archivo dañino  2026-11-20T00:00:00Z  2026-12-20T00:00:00Z  2026-11-21
S3  203.0.113.99   propia      recibía datos robados                         2026-09-01T00:00:00Z  2026-10-01T00:00:00Z  2026-09-02
S4  203.0.113.99   propia      recibía datos robados                         2026-12-05T00:00:00Z  2027-01-05T00:00:00Z  2026-12-06
S5  198.51.100.77  propia      repartía un archivo dañino                    2026-12-07T00:00:00Z  2027-01-07T00:00:00Z  2026-12-10

$ python3 amancay.py mostrar datos/fuentes.csv
fuente       que_es                                 al_dia
inventario   equipos con su dueño y su importancia  2026-12-11
cuentas      cuentas con su rol                     2026-12-11
cambios      cambios previstos                      2026-12-11
sospechosas  direcciones señaladas                  2026-12-11
```

**Outputs B.** The inherited query:

```text
$ python3 amancay.py ver
id     dueno       importancia  cuenta                             cambio                                      direccion
AL-01  Irene Paz   media        mostrador (compartida): préstamos  ninguno anotado                             señalada
AL-02  Irene Paz   alta         copias: servicio de copias         copia semanal (copias)                      no trae dirección
AL-03  Irene Paz   alta         irene-paz: administra los equipos  copia semanal (copias)                      no trae dirección
AL-04  Tomás Luna  media        no trae cuenta                     ninguno anotado                             señalada
AL-05  Rocío Vera  baja         no trae cuenta                     ninguno anotado                             señalada, pero compartida
AL-06  Rocío Vera  baja         tomas-luna: préstamos              ninguno anotado                             no trae dirección
AL-06  Tomás Luna  alta         tomas-luna: préstamos              ninguno anotado                             no trae dirección
AL-07  Irene Paz   alta         irene-paz: administra los equipos  actualizar la base (irene)                  no trae dirección
AL-08  Irene Paz   alta         irene-paz: administra los equipos  actualizar la base (irene)                  no trae dirección
AL-09  Rocío Vera  baja         tomas-luna: datos de los socios    pasar el equipo a Tomás (irene)             no trae dirección
AL-09  Tomás Luna  alta         tomas-luna: datos de los socios    pasar el equipo a Tomás (irene)             no trae dirección
AL-10  sin dato    baja         no trae cuenta                     ninguno anotado                             señalada
AL-10  sin dato    baja         no trae cuenta                     ninguno anotado                             señalada
AL-11  Tomás Luna  media        asistente-catalogo: agente de IA   revisar fichas viejas (asistente-catalogo)  no trae dirección
AL-12  Irene Paz   alta         sin dato                           ninguno anotado                             no trae dirección
(15 filas, 12 alertas distintas)
```

Its joins:

```sql
LEFT JOIN cuentas AS k
    ON k.cuenta = a.actor
    AND k.desde <= a.hora
    AND (k.hasta IS NULL OR a.hora < k.hasta)
LEFT JOIN inventario AS i
    ON i.equipo = a.equipo
LEFT JOIN cambios AS c
    ON c.desde <= a.hora
    AND a.hora < c.hasta
LEFT JOIN sospechosas AS s
    ON s.direccion = a.direccion
```

And the importance column:

```sql
COALESCE(i.importancia, 'baja') AS importancia,
```
