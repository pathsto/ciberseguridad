---
original: 4e469f526825
---
# Four weeks at Amancay

The practice adds up to 185 minutes in seven parts. You can stop at the end of any of them: the “To pick up again” note says what to save. If you do it in two sessions, the best place to stop is the end of part 4.

**Help allowed: documentation** in parts 1 to 6: the class texts, the lab’s README and the linked pages. It’s for looking up how something is used, not for getting the result. In part 7, **no help**. Everything is free and needs no account.

**Before checking** write what you expect to see. **Afterwards** compare and explain the difference. Close each part with something your evidence shows and something it doesn’t.

**Choose a route** and write it down:

- **With Linux or macOS:** you need Bash and Python 3.9 or later, which already includes SQLite. Nothing else gets installed. On Windows you can use WSL, the Linux that installs inside Windows, or a virtual machine with Linux.
- **Without that:** you do the same work on paper with the saved outputs at the end, and mark yourself with the solution. Next to each result write “read”, not “run”.

All the data is made up. The programs read files in their folder: none of them uses the network.

The files and outputs are in Spanish. You’ll need these words:

| In the files | Meaning |
| --- | --- |
| `alertas`, `turnos`, `casos`, `reglas` | alerts, shifts, cases, rules |
| `hora`, `regla`, `equipo`, `valor`, `caso`, `cierre`, `minutos` | time, rule, machine, value, case, how it was closed, minutes |
| `sin acción`, `con acción` | closed without doing anything, closed after doing something |
| `dia`, `turno`, `persona`, `desde`, `hasta` | the date the shift starts, which shift, person, from, until |
| `día`, `noche` | day, night |
| `interrupciones`, `repetidas`, `sin_accion` | interruptions, repeats of a cause, closed without doing anything |
| `real`, `espera_horas`, `que_paso` | whether it was a real problem (`sí` or `no`), how many hours it could wait, what happened |
| `umbral`, `motivo`, `responsable`, `revision` | threshold, reason, person responsible, review date |

And these are the eight rules:

| Rule | It alerts when | Its value counts |
| --- | --- | --- |
| `ingreso tras fallos` | an account signs in after five failures in ten minutes | attempts |
| `permiso nuevo` | an account receives permission to administer | permissions |
| `muchas lecturas` | the agent reads another 100 files in the same task | files |
| `copia demorada` | the nightly backup ends and took more than an hour | minutes |
| `equipo sin señal` | a machine goes another hour without sending logs | hours |
| `dirección nueva` | a machine uses an address it didn’t know | times |
| `poco espacio` | at 09:00 a disk is over 80 % full | per cent |
| `cinco fallos` | an account fails five times in ten minutes | attempts |

**If something fails, don’t go on to the next step.** Write down the command and the message, and look at “If something fails” in the README.

## 1. The reading and the papers (30 min)

1. Get the lab, if you don’t have it: `git clone --depth 1 https://github.com/pathsto/ciberseguridad`. Without `git`, on that same page, **Code** and **Download ZIP**. If you downloaded the ZIP, the first folder is called `ciberseguridad-main`. Then:

   ```sh
   cd ciberseguridad/tramos/deteccion/labs/11-turnos-y-alertas
   python3 --version
   bash preparar.sh
   ls trabajo
   ```

   `python3 --version` has to show 3.9 or a higher number. `preparar.sh` creates `trabajo/`, with four files to complete.
2. Read, in chapter 11 of *Site Reliability Engineering*, [“Balance in Quality”](https://sre.google/sre-book/being-on-call/#balance-in-quality) and [“Operational Overload”](https://sre.google/sre-book/being-on-call/#xref_oncall_overload). A *page* is the alert that interrupts a person; *on-call*, being on duty; *postmortem*, the report written after a problem; *root cause*, the underlying cause. Answer in your own words:
   - Which two numbers does the maximum of two per shift come from?
   - What does it say will happen if the same problem sets off an alert every day?
   - What effect do unimportant alerts that go off every hour have?
   - What does it suggest when a single problem generates many alerts?

   If the page doesn’t open, use the summary in the readings and write that down.
3. **The case, fictional.** The Biblioteca Rodante Amancay lends books from a bus and has an office. Irene Paz, Tomás Luna and Rocío Vera take turns dealing with the alerts. There are two shifts: **day**, from 11:00 to 23:00 UTC, and **night**, from 23:00 to 11:00 UTC. At the office it’s three hours earlier: from 8 to 20 and from 20 to 8. Today is Tuesday 1 December 2026, and the four weeks that began on Monday 2 November have to be reviewed.

   ```sh
   python3 guardia.py mostrar datos/reglas.csv
   python3 guardia.py mostrar datos/turnos.csv
   ```

   There are eight rules. Each one compares a `valor` with its `umbral` and alerts if it reaches it. Today all eight interrupt whoever is on shift.
4. Look at two days’ alerts. The second time isn’t included:

   ```sh
   python3 guardia.py mostrar datos/alertas.csv 2026-11-10T23:00:00Z 2026-11-12T23:00:00Z
   ```

   They come already grouped: `caso` is the same in alerts that have the same cause. `cierre` says whether the person on shift did something, and `minutos`, how long they took to close it.
5. **Predict**, without counting: in four weeks there were 112 alerts in 56 shifts. How many do you think the busiest shift had?

**To pick up again:** save your answers and your prediction.

## 2. Three shifts by hand (20 min)

In `trabajo/mano.csv` there are four shifts. The first one is done:

```text
dia,turno,interrupciones,repetidas,sin_accion
2026-11-12,día,3,2,3
```

Between 11:00 and 23:00 UTC on the 12th three alerts went off, all from case C21: the first brings the news and the other two repeat it. All three were closed without doing anything.

1. With the list from the previous step, complete the other three. `dia` is the date the shift **starts**.
2. Alongside, on paper, write down the time of the first and the last alert of each shift.
3. **Don’t run anything yet.** Write which count you doubt most. Then:

   ```sh
   bash check.sh mano
   ```

   It says which count to review, not the answer.
4. Answer: if you had counted by date, how many alerts would the 11th get and how many the 12th? What do you lose sight of?

Without Linux or macOS: write the table on paper with **output A**.

**To pick up again:** save `mano.csv`.

## 3. The query, for all 56 shifts (35 min)

`trabajo/por_turno.sql` should do the same with the four weeks. It runs without any error, and it’s no use yet.

1. See what it gives. `ver` runs that query. The last line counts the shifts and adds up the interruptions:

   ```sh
   python3 guardia.py ver
   ```

   Compare that line with what you know: there are 56 shifts and 112 alerts. Look too for the shifts you did by hand. Write down everything that doesn’t match, before touching anything.
2. Open `trabajo/por_turno.sql` with a text editor. There are four things to do. Before each one, write down what will change; afterwards run `python3 guardia.py ver`:
   - **The join compares the alert’s date with the shift’s.** `turnos` has the times `desde` and `hasta`: use them. The start (`desde`) is included and the end (`hasta`) isn’t.
   - **Shifts with no alerts don’t appear.** They have to come out, with 0 in all three counts.
   - **`repetidas` always says 0.** It’s the number of alerts in the shift minus the number of different cases. `COUNT(DISTINCT x)` counts the different values of `x`.
   - **`sin_accion` always says 0.** It’s how many have `sin acción` in `cierre`. `COUNT(CASE WHEN … THEN 1 END)` counts the rows that meet a condition.
3. With all four done:

   ```sh
   bash check.sh turnos
   ```

   It tests your query with Amancay and with another 30 made-up lists, which include empty shifts and alerts right on the boundaries. If it fails, it says which shift to look at.
4. Answer: why were two alerts being lost, if the query gives no error? Look for the last ones in `datos/alertas.csv`.

Without Linux or macOS: **output B** has the query. Write the corrections on paper, and what each one gives for the shifts you did by hand.

**To pick up again:** save `por_turno.sql`.

## 4. The average and the limit (20 min)

`consultar` runs another query. Inside it, `por_turno` is the result of yours.

1. Look at the average and, after that, at how many shifts of each size there were:

   ```sh
   python3 guardia.py consultar "SELECT SUM(interrupciones) AS total, AVG(interrupciones) AS promedio, MAX(interrupciones) AS maximo FROM por_turno"
   python3 guardia.py consultar "SELECT interrupciones, COUNT(*) AS turnos FROM por_turno GROUP BY interrupciones"
   ```

   Compare the maximum with your prediction from part 1.
2. Add up by shift and by person. `peor_turno` is each person’s worst shift:

   ```sh
   python3 guardia.py consultar "SELECT turno, SUM(interrupciones) AS interrupciones, SUM(repetidas) AS repetidas, SUM(sin_accion) AS sin_accion FROM por_turno GROUP BY turno"
   python3 guardia.py consultar "SELECT persona, SUM(interrupciones) AS interrupciones, MAX(interrupciones) AS peor_turno FROM por_turno GROUP BY persona"
   ```

3. **Set the limit.** At Amancay, a case that has to be dealt with takes 90 minutes, between looking at it, fixing it and writing it down. They agreed that being on call shouldn’t take up more than 3 hours of each shift: the rest is their own work, or sleep. Do the calculation, write the number in `trabajo/limite.txt` and check it:

   ```sh
   bash check.sh limite
   ```

4. How many shifts went over that limit, counting interruptions and not cases? List them, replacing the 0 with your number:

   ```sh
   python3 guardia.py consultar "SELECT dia, turno, persona, interrupciones, repetidas, sin_accion FROM por_turno WHERE interrupciones > 0 ORDER BY interrupciones DESC, dia"
   ```

5. Write two sentences for Irene: one with the average and another with what the average doesn’t show.

Without Linux or macOS: **outputs C**.

**To pick up again:** save `limite.txt` and your sentences. This is a good place to stop.

## 5. Eight decisions (40 min)

1. See, for each rule, how often it went off and what it turned out to be:

   ```sh
   python3 guardia.py consultar "SELECT a.regla, c.real, COUNT(*) AS alertas, COUNT(DISTINCT a.caso) AS casos, SUM(a.cierre = 'sin acción') AS sin_accion, MIN(a.valor) AS menor, MAX(a.valor) AS mayor FROM alertas AS a JOIN casos AS c ON c.caso = a.caso GROUP BY a.regla, c.real"
   ```

   `real` says whether the case was a genuine problem. `menor` and `mayor` are the lowest and highest values at which it went off.
2. Look at the seven real cases. `espera_horas` is how long each one could wait without getting worse, according to what they wrote down at Amancay when it was over:

   ```sh
   python3 guardia.py consultar "SELECT a.caso, a.regla, a.hora, a.valor, a.cierre, c.espera_horas, c.que_paso FROM alertas AS a JOIN casos AS c ON c.caso = a.caso WHERE c.real = 'sí' ORDER BY a.hora"
   ```

   | Case | What happened |
   | --- | --- |
   | C12 | Someone from outside guessed the password for `mostrador` |
   | C19 | The agent read members’ data, outside its task |
   | C31 | `tablet-1` kept its notes on a service nobody had approved |
   | C33 | The backup got stuck and was left half done |
   | C36 | The disk on `catalogo` is filling up little by little |
   | C40 | `archivos` stopped sending logs |
   | C44 | A supplier’s closed account got permissions again |

3. Decide for each rule and complete `trabajo/decisiones.csv`. This is how the program reads them. You can also write them in English:

   | Decision | In English | What it does |
   | --- | --- | --- |
   | `interrumpir` | `interrupt` | It always goes off, as today |
   | `horario` | `working hours` | It goes to a queue looked at Monday to Friday at 12:00 UTC, 9 o’clock at the office |
   | `agrupar` | `group` | In each shift the first alert of each case goes off, and the others are added to it |
   | `corregir` | `fix` | The threshold is raised: it goes off only if the value reaches the number you put in `umbral` |
   | `retirar` | `retire` | It no longer goes off |

   In `motivo`, write what you saw and what stops being seen. In `responsable`, one of the three people. In `revision`, a date after today. A complete row, from another organization, looks like this. It says that a high-temperature rule went off at 28 degrees, normal in summer, and that a rise stopping at 34 won’t be seen:

   ```text
   temperatura alta,corregir,35,"Sonaba con 28 grados, lo normal en verano. No se ve una suba que pare en 34",Abel,2026-12-15
   ```

4. **Predict**: how many interruptions will be left, which will be the busiest shift and which real case will be seen latest. Then run the four weeks again:

   ```sh
   python3 guardia.py pasar
   ```

   `antes` is before and `después`, after. `se ve más tarde` is how much later each real case is seen, and `puede esperar`, how long it could wait.

   In the first table, `de noche` is at night, `el turno más cargado`, the busiest shift, and `turnos sobre el límite`, shifts over the limit. `Cola de horario` is the working-hours queue. `check.sh` can answer `quedan 3 interrupciones` (3 interruptions are left), `se queda sin ningún aviso` (it’s left with no alert) or `podía esperar … y se ve … más tarde` (it could wait … and is seen … later). `Todavía no` means not yet.
5. If a shift goes over the limit or a case is left without an alert, change **one decision at a time** and write down what changed. When you’re happy with it:

   ```sh
   bash check.sh decisiones
   ```

   It checks that no shift goes over the limit, that each real case keeps an alert and that it arrives within the time it could wait. Many combinations pass. The program checks that there is a reason, a person responsible and a date, but doesn’t read them: you compare them with the solution yourself.
6. Try three tempting changes, one at a time, going back to your version each time:
   - `copia demorada` to `horario`;
   - `muchas lecturas` with `corregir` and a threshold of 401, which silences every planned task;
   - `equipo sin señal` to `corregir`, with threshold 4.

   For each one, write down which check fails and why.

Without Linux or macOS: with **outputs D**, complete the eight decisions on paper. Then run again only the shifts that went over the limit, which are the only ones that have to come down, and work out the delay for the seven real cases.

**To pick up again:** save `decisiones.csv` and what each test showed.

## 6. The poster (15 min)

On Monday 16 November at 11:00 UTC, Irene put up a poster showing who closed alerts fastest, and offered a prize.

1. **Predict** what happened to the minutes. Then (`antes` is before and `con cartel`, with the poster):

   ```sh
   python3 guardia.py consultar "SELECT CASE WHEN hora < '2026-11-16T11:00:00Z' THEN '1. antes' ELSE '2. con cartel' END AS cuando, cierre, COUNT(*) AS alertas, ROUND(AVG(minutos), 1) AS minutos FROM alertas GROUP BY cuando, cierre"
   ```

2. Go back to the list of real cases in part 5. Which ones had an alert closed without doing anything? Separate those before the poster from those after it.
3. Look at C40, hour by hour. How long did it take for something to be done, from the first alert? And C19, which was before the poster: what else was going on that night?
4. Write for Irene, in four or five sentences: what the number of minutes shows, what it doesn’t show, why rewarding fast closing invites people to close without looking and what you would look at instead.

Without Linux or macOS: **outputs A, D and E**.

**To pick up again:** save your text.

## 7. The music school (25 min)

Both routes do this part the same way, on paper and with **no help**. Fictional case.

At a music school, Beto and Lila take turns from 8 to 20 and from 20 to 8. A case takes an hour, and they agreed to spend up to two hours per shift on call work: the limit is 2 interruptions. The working-hours queue is looked at Monday to Friday at 9:00. This is one week, Monday to Sunday, in 14 shifts:

| Rule | When it went off | Cases written down | Closed without doing anything | What it was |
| --- | --- | --- | --- | --- |
| **A.** Sign-in from another country | Tuesday 15:00 and Saturday 02:10 | 2 | 1 | On Tuesday, a teacher travelling. On Saturday, an outsider: it could wait 1 hour |
| **B.** Update pending | Once at the start of each shift | 1 | 14 | It still has to be installed. It can wait 10 days |
| **C.** The backup didn’t finish | Friday 23:00 and 23:30, and Saturday 00:00 | 1 | 2 | The backup disk was full. It could wait 24 hours |
| **D.** Camera disconnected | Thursday, from 21:00 to 21:10: once for each of the 10 cameras | 10 | 10 | Someone unplugged the device that connects them all, and plugged it back in |
| **E.** All recordings were deleted | Never | 0 | 0 | |
| **F.** One wrong password | Once a day, Monday to Saturday, always at 10:00 | 6 | 6 | People in a hurry |

Hand in:

1. the total, the average per shift, and which shifts went over the limit, with how many;
2. what is wrong with rule D’s “10 cases”, and what consequence it has when grouping;
3. a decision for each rule, with a reason, a person responsible and a date;
4. the week run again: how many interruptions are left in the shifts that had gone over the limit, and how much later each real problem is seen;
5. your answer to this comment: “E never went off, so we don’t need it. And Lila closes in 30 seconds what takes Beto 9 minutes: Beto should learn from Lila”;
6. something your new week doesn’t prove.

**To pick up again:** save your answer before opening the solution.

## Saved outputs

These are real outputs from this lab, run on 23 December 2026 on macOS with Python 3.14.3 and SQLite 3.53.4. `probar.sh` compares them with what comes out on Ubuntu every time the lab changes. The data is always the same, so on your machine they have to match.

**Output A.** The rules, and two days’ alerts:

```text
$ python3 guardia.py mostrar datos/reglas.csv
regla                avisa_cuando                                              valor       umbral
ingreso tras fallos  una cuenta entra después de cinco fallos en diez minutos  intentos    6
permiso nuevo        una cuenta recibe permiso para administrar                permisos    1
muchas lecturas      el agente lee otros 100 archivos en la misma tarea        archivos    100
copia demorada       la copia de la noche termina y tardó más de una hora      minutos     60
equipo sin señal     un equipo pasa otra hora sin mandar registros             horas       1
dirección nueva      un equipo usa una dirección que no conocía                veces       1
poco espacio         a las 09:00 un disco pasa el 80 %                         por ciento  81
cinco fallos         una cuenta falla cinco veces en diez minutos              intentos    5

$ python3 guardia.py mostrar datos/alertas.csv 2026-11-10T23:00:00Z 2026-11-12T23:00:00Z
id    hora                  regla             equipo     valor  caso  cierre      minutos
A032  2026-11-11T06:16:19Z  copia demorada    archivos   76     C02   sin acción  9
A033  2026-11-11T23:25:12Z  dirección nueva   agentes    1      C16   sin acción  1
A034  2026-11-12T00:40:07Z  equipo sin señal  bibliobus  1      C17   sin acción  2
A035  2026-11-12T01:40:08Z  equipo sin señal  bibliobus  2      C17   sin acción  1
A036  2026-11-12T02:15:56Z  cinco fallos      archivos   6      C18   sin acción  3
A037  2026-11-12T03:20:04Z  muchas lecturas   archivos   100    C19   sin acción  2
A038  2026-11-12T03:47:01Z  muchas lecturas   archivos   200    C19   sin acción  1
A039  2026-11-12T04:21:54Z  muchas lecturas   archivos   300    C19   sin acción  1
A040  2026-11-12T06:06:05Z  copia demorada    archivos   66     C02   sin acción  1
A041  2026-11-12T07:52:28Z  dirección nueva   archivos   1      C20   sin acción  1
A042  2026-11-12T14:08:05Z  muchas lecturas   catalogo   100    C21   sin acción  9
A043  2026-11-12T14:19:45Z  muchas lecturas   catalogo   200    C21   sin acción  15
A044  2026-11-12T14:31:16Z  muchas lecturas   catalogo   300    C21   sin acción  10
```

**Output B.** The query before correcting it, and the last line of what it gives:

```sql
SELECT
    t.dia,
    t.turno,
    t.persona,
    COUNT(*) AS interrupciones,
    0 AS repetidas,
    0 AS sin_accion
FROM turnos AS t
JOIN alertas AS a
    ON date(a.hora) = t.dia
    AND t.turno = CASE
        WHEN time(a.hora) >= '11:00:00' AND time(a.hora) < '23:00:00' THEN 'día'
        ELSE 'noche'
    END
GROUP BY t.dia, t.turno, t.persona
ORDER BY t.desde;
```

```text
$ python3 guardia.py ver | tail -n 1
(47 turnos, 110 interrupciones)
```

**Outputs C.** With the corrected query:

```text
$ python3 guardia.py consultar "SELECT SUM(interrupciones) AS total, AVG(interrupciones) AS promedio, MAX(interrupciones) AS maximo FROM por_turno"
total  promedio  maximo
112    2.0       9

$ python3 guardia.py consultar "SELECT interrupciones, COUNT(*) AS turnos FROM por_turno GROUP BY interrupciones"
interrupciones  turnos
0               8
1               23
2               11
3               5
4               2
5               3
6               2
8               1
9               1

$ python3 guardia.py consultar "SELECT turno, SUM(interrupciones) AS interrupciones, SUM(repetidas) AS repetidas, SUM(sin_accion) AS sin_accion FROM por_turno GROUP BY turno"
turno  interrupciones  repetidas  sin_accion
día    66              29         61
noche  46              9          41

$ python3 guardia.py consultar "SELECT persona, SUM(interrupciones) AS interrupciones, MAX(interrupciones) AS peor_turno FROM por_turno GROUP BY persona"
persona     interrupciones  peor_turno
Irene Paz   36              8
Rocío Vera  43              9
Tomás Luna  33              5

$ python3 guardia.py consultar "SELECT dia, turno, persona, interrupciones, repetidas, sin_accion FROM por_turno WHERE interrupciones > 2 ORDER BY interrupciones DESC, dia"
dia         turno  persona     interrupciones  repetidas  sin_accion
2026-11-11  noche  Rocío Vera  9               3          9
2026-11-24  noche  Irene Paz   8               5          7
2026-11-19  día    Rocío Vera  6               4          6
2026-11-26  día    Irene Paz   6               3          5
2026-11-03  día    Tomás Luna  5               3          4
2026-11-10  día    Rocío Vera  5               3          4
2026-11-17  día    Irene Paz   5               3          5
2026-11-05  día    Irene Paz   4               2          4
2026-11-24  día    Tomás Luna  4               2          4
2026-11-04  día    Rocío Vera  3               1          3
2026-11-06  día    Tomás Luna  3               1          3
2026-11-07  noche  Tomás Luna  3               1          1
2026-11-12  día    Tomás Luna  3               2          3
2026-11-18  día    Tomás Luna  3               1          3
```

**Outputs D.** The rules and the real cases:

```text
$ python3 guardia.py consultar "SELECT a.regla, c.real, COUNT(*) AS alertas, COUNT(DISTINCT a.caso) AS casos, SUM(a.cierre = 'sin acción') AS sin_accion, MIN(a.valor) AS menor, MAX(a.valor) AS mayor FROM alertas AS a JOIN casos AS c ON c.caso = a.caso GROUP BY a.regla, c.real"
regla                real  alertas  casos  sin_accion  menor  mayor
cinco fallos         no    5        5      5           5      7
cinco fallos         sí    1        1      0           5      5
copia demorada       no    21       1      21          62     78
copia demorada       sí    1        1      0           215    215
dirección nueva      no    14       14     14          1      1
dirección nueva      sí    2        1      2           1      2
equipo sin señal     no    16       8      16          1      2
equipo sin señal     sí    6        1      5           1      6
ingreso tras fallos  no    2        2      0           6      7
ingreso tras fallos  sí    1        1      0           6      6
muchas lecturas      no    29       8      29          100    400
muchas lecturas      sí    3        1      3           100    300
permiso nuevo        no    2        2      0           1      1
permiso nuevo        sí    1        1      0           1      1
poco espacio         sí    8        1      7           81     88

$ python3 guardia.py consultar "SELECT a.caso, a.regla, a.hora, a.valor, a.cierre, c.espera_horas, c.que_paso FROM alertas AS a JOIN casos AS c ON c.caso = a.caso WHERE c.real = 'sí' ORDER BY a.hora"
caso  regla                hora                  valor  cierre      espera_horas  que_paso
C12   cinco fallos         2026-11-08T04:12:25Z  5      con acción  1             Alguien de afuera adivinó la clave de mostrador
C12   ingreso tras fallos  2026-11-08T04:15:54Z  6      con acción  1             Alguien de afuera adivinó la clave de mostrador
C19   muchas lecturas      2026-11-12T03:20:04Z  100    sin acción  4             El agente leyó datos de los socios, fuera de su tarea
C19   muchas lecturas      2026-11-12T03:47:01Z  200    sin acción  4             El agente leyó datos de los socios, fuera de su tarea
C19   muchas lecturas      2026-11-12T04:21:54Z  300    sin acción  4             El agente leyó datos de los socios, fuera de su tarea
C31   dirección nueva      2026-11-19T17:40:24Z  1      sin acción  72            tablet-1 guardaba sus notas en un servicio que nadie había aprobado
C31   dirección nueva      2026-11-19T21:55:07Z  2      sin acción  72            tablet-1 guardaba sus notas en un servicio que nadie había aprobado
C33   copia demorada       2026-11-21T08:35:18Z  215    con acción  20            La copia se trabó y quedó a medias
C36   poco espacio         2026-11-23T09:00:25Z  81     sin acción  100           El disco de catalogo se llena de a poco
C36   poco espacio         2026-11-24T09:00:26Z  82     sin acción  100           El disco de catalogo se llena de a poco
C40   equipo sin señal     2026-11-25T01:10:15Z  1      sin acción  8             archivos dejó de mandar registros
C40   equipo sin señal     2026-11-25T02:10:45Z  2      sin acción  8             archivos dejó de mandar registros
C40   equipo sin señal     2026-11-25T03:10:06Z  3      sin acción  8             archivos dejó de mandar registros
C40   equipo sin señal     2026-11-25T04:10:00Z  4      sin acción  8             archivos dejó de mandar registros
C40   equipo sin señal     2026-11-25T05:10:03Z  5      sin acción  8             archivos dejó de mandar registros
C40   equipo sin señal     2026-11-25T06:10:29Z  6      con acción  8             archivos dejó de mandar registros
C36   poco espacio         2026-11-25T09:00:13Z  83     sin acción  100           El disco de catalogo se llena de a poco
C36   poco espacio         2026-11-26T09:00:00Z  84     sin acción  100           El disco de catalogo se llena de a poco
C44   permiso nuevo        2026-11-26T20:30:02Z  1      con acción  2             Una cuenta de proveedor dada de baja volvió a tener permisos
C36   poco espacio         2026-11-27T09:00:17Z  85     sin acción  100           El disco de catalogo se llena de a poco
C36   poco espacio         2026-11-28T09:00:55Z  86     sin acción  100           El disco de catalogo se llena de a poco
C36   poco espacio         2026-11-29T09:00:51Z  87     sin acción  100           El disco de catalogo se llena de a poco
C36   poco espacio         2026-11-30T09:00:37Z  88     con acción  100           El disco de catalogo se llena de a poco
```

The shifts with more than two interruptions, rule by rule:

```text
$ python3 guardia.py consultar "SELECT h.dia, h.turno, a.regla, COUNT(*) AS alertas, COUNT(DISTINCT a.caso) AS casos, MIN(a.valor) AS menor, MAX(a.valor) AS mayor FROM por_turno AS t JOIN turnos AS h ON h.dia = t.dia AND h.turno = t.turno JOIN alertas AS a ON a.hora >= h.desde AND a.hora < h.hasta WHERE t.interrupciones > 2 GROUP BY h.desde, a.regla"
dia         turno  regla                alertas  casos  menor  mayor
2026-11-03  día    muchas lecturas      4        1      100    400
2026-11-03  día    permiso nuevo        1        1      1      1
2026-11-04  día    dirección nueva      1        1      1      1
2026-11-04  día    equipo sin señal     2        1      1      2
2026-11-05  día    cinco fallos         1        1      5      5
2026-11-05  día    muchas lecturas      3        1      100    300
2026-11-06  día    dirección nueva      1        1      1      1
2026-11-06  día    equipo sin señal     2        1      1      2
2026-11-07  noche  cinco fallos         1        1      5      5
2026-11-07  noche  copia demorada       1        1      78     78
2026-11-07  noche  ingreso tras fallos  1        1      6      6
2026-11-10  día    ingreso tras fallos  1        1      6      6
2026-11-10  día    muchas lecturas      4        1      100    400
2026-11-11  noche  cinco fallos         1        1      6      6
2026-11-11  noche  copia demorada       1        1      66     66
2026-11-11  noche  dirección nueva      2        2      1      1
2026-11-11  noche  equipo sin señal     2        1      1      2
2026-11-11  noche  muchas lecturas      3        1      100    300
2026-11-12  día    muchas lecturas      3        1      100    300
2026-11-17  día    cinco fallos         1        1      7      7
2026-11-17  día    muchas lecturas      4        1      100    400
2026-11-18  día    dirección nueva      1        1      1      1
2026-11-18  día    equipo sin señal     2        1      1      2
2026-11-19  día    dirección nueva      2        1      1      2
2026-11-19  día    muchas lecturas      4        1      100    400
2026-11-24  día    cinco fallos         1        1      5      5
2026-11-24  día    muchas lecturas      3        1      100    300
2026-11-24  noche  copia demorada       1        1      62     62
2026-11-24  noche  equipo sin señal     6        1      1      6
2026-11-24  noche  poco espacio         1        1      83     83
2026-11-26  día    dirección nueva      1        1      1      1
2026-11-26  día    muchas lecturas      4        1      100    400
2026-11-26  día    permiso nuevo        1        1      1      1
```

**Output E.** The poster:

```text
$ python3 guardia.py consultar "SELECT CASE WHEN hora < '2026-11-16T11:00:00Z' THEN '1. antes' ELSE '2. con cartel' END AS cuando, cierre, COUNT(*) AS alertas, ROUND(AVG(minutos), 1) AS minutos FROM alertas GROUP BY cuando, cierre"
cuando         cierre      alertas  minutos
1. antes       con acción  4        50.3
1. antes       sin acción  46       9.7
2. con cartel  con acción  6        52.3
2. con cartel  sin acción  56       1.7
```
