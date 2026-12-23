---
original: 324ae6d2b2db
---
# Reference solution

Your sentences and your decisions can be different. What has to match are the counts and the three checks. The outputs are real, from macOS with Python 3.14.3, on 23 December 2026.

## 1. The reading and the papers

- **Where the 2 comes from:** a 12-hour shift divided by the 6 it takes, on average, to deal with a problem and everything that follows.
- **If something goes off every day:** at some point something else will break as well, and then the limit is exceeded. That’s why it expects a median of zero.
- **Unimportant ones every hour:** they interrupt the work and tire people out, and with that tiredness the serious ones get less attention than they need.
- **Many alerts from a single problem:** group them, silence the ones that repeat and get closer to one alert per problem.

A detail: in one place the chapter gives a maximum of two per shift and, in another, uses “fewer than two” as an example of a goal. They are two examples, not an exact rule.

## 2. Three shifts by hand

| Shift | Interruptions | Repeats | No action | How it’s counted |
| --- | --- | --- | --- | --- |
| 10th, night | 1 | 0 | 1 | Only A032, at 06:16 on the 11th |
| 11th, day | 0 | 0 | 0 | Nothing went off between 11:00 and 23:00 |
| 11th, night | 9 | 3 | 9 | From A033, at 23:25, to A041, at 07:52 on the 12th. That’s 6 cases |

By date, the 11th would have 2 alerts and the 12th, 11. You lose sight of the two things that matter: that one person, Rocío, got 9 in a row at night, and that the day of the 11th was quiet.

## 3. The query

The final line said “47 turnos, 110 interrupciones”: 47 shifts and 110 interruptions. Shifts were missing for two reasons: the ones with no alerts and the nights that got mixed up with another date. A corrected query:

```sql
SELECT
    t.dia,
    t.turno,
    t.persona,
    COUNT(a.id) AS interrupciones,
    COUNT(a.id) - COUNT(DISTINCT a.caso) AS repetidas,
    COUNT(CASE WHEN a.cierre = 'sin acción' THEN 1 END) AS sin_accion
FROM turnos AS t
LEFT JOIN alertas AS a
    ON a.hora >= t.desde
    AND a.hora < t.hasta
GROUP BY t.dia, t.turno, t.persona
ORDER BY t.desde;
```

- **The times** fix the nights. The one that had 9 alerts said 2.
- **`LEFT JOIN`** brings in the empty shifts, and forces you to change `COUNT(*)` to `COUNT(a.id)`. Otherwise, a shift with no alerts says 1.
- **The two lost alerts** were A111 and A112, from the early hours of 30 November. They belong to the night of the 29th. Since no row in `turnos` has the date 30, the join by date found no match for them.

## 4. The average and the limit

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
```

**The limit is 2:** 180 minutes divided by 90. It matches the book’s by chance, because the times are different. A limit of 1 would be more comfortable, but with these rules it can’t be met: during the day on 26 November two different matters went off, from “muchas lecturas” and “permiso nuevo”, and both rules have to keep interrupting because of C19 and C44.

Counting interruptions, **14 of the 56 shifts** went over the limit, and the average is exactly 2. Counting cases it would be 3: the night of the 11th, the night of the 24th and the day of the 26th. In the other 11, what’s surplus repeats a cause:

```text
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

**For Irene:** “On average there were two interruptions per shift, which is what can be dealt with. But one in four shifts went over that limit, and two nights had 9 and 8, while in eight shifts nothing went off.”

## 5. Eight decisions

One version that passes:

| Rule | Decision | Reason, and what stops being seen | Responsible | Review |
| --- | --- | --- | --- | --- |
| ingreso tras fallos | interrupt | One in three was an outsider signing in, and it could wait 1 hour | Irene Paz | 29/12 |
| permiso nuevo | interrupt | It rarely goes off. C44 could wait 2 hours | Irene Paz | 29/12 |
| muchas lecturas | group | Each task goes off 3 or 4 times. If a planned task goes astray, the second alert stays quiet | Tomás Luna | 15/12 |
| copia demorada | fix, 120 | Normal is 62 to 78 minutes and the threshold is out of date. A backup with problems that takes under 2 hours isn’t seen | Irene Paz | 15/12 |
| equipo sin señal | group | It goes off every hour for the same cause. You don’t hear how long it drags on | Rocío Vera | 15/12 |
| dirección nueva | working hours | 14 of 15 cases were known, and the other could wait 72 hours. An urgent case would be seen late | Tomás Luna | 29/12 |
| poco espacio | working hours | The disk fills up over days. No good if it fills up in an hour | Irene Paz | 15/12 |
| cinco fallos | retire | If they then get in, “ingreso tras fallos” alerts. Someone trying passwords without success isn’t seen | Tomás Luna | 29/12 |

```text
$ python3 guardia.py pasar
56 turnos, con un límite de 2 interrupciones por turno

                        antes  después
interrupciones          112    25
de noche                46     5
promedio por turno      2,00   0,45
el turno más cargado    9      2
turnos sobre el límite  14     0

Cola de horario: se miró 15 días. El más cargado, 2026-11-09, tuvo 2 casos.

Los casos reales:
caso  se ve más tarde  puede esperar  qué pasó
C12   0 h 03 min       1 h            Alguien de afuera adivinó la clave de mostrador
C19   0 h 00 min       4 h            El agente leyó datos de los socios, fuera de su tarea
C31   18 h 19 min      72 h           tablet-1 guardaba sus notas en un servicio que nadie había aprobado
C33   0 h 00 min       20 h           La copia se trabó y quedó a medias
C36   2 h 59 min       100 h          El disco de catalogo se llena de a poco
C40   0 h 00 min       8 h            archivos dejó de mandar registros
C44   0 h 00 min       2 h            Una cuenta de proveedor dada de baja volvió a tener permisos
```

**Your version can be different.** For example, leaving “cinco fallos” in working hours keeps a list of who is trying passwords, and fixing “equipo sin señal” at 5 hours silences the bus routes: in exchange, C40 is seen almost 4 hours later. For “dirección nueva”, a threshold of 2 passes too. It’s a fragile decision: it works because the only real case went off twice, and that was known only afterwards.

**What can’t be done.** “Permiso nuevo” can’t go to working hours: C44 would be seen 15 and a half hours later, and it could wait 2. And of the eight, only one of the two that saw C12 can be retired: without any one of the other six, a real case is left with no alert.

**Tomás’s idea.** Two rules were always closed without doing anything, “muchas lecturas” and “dirección nueva”. Both had a real case in them, C19 and C31, which no other rule saw.

**The three tempting changes:**

- **`copia demorada` to working hours:** C33 went off on a Saturday at 08:35 and would be seen on Monday, 51 hours later. It could wait 20.
- **`muchas lecturas` with threshold 401:** it silences the planned tasks and C19 too, which reached 300. The real case was no bigger than an ordinary task: what made it serious was what it read, and the threshold looks at how much.
- **`equipo sin señal` with threshold 4:** on the night of the 24th the values 4, 5 and 6 go off, three interruptions for a single case. Raising the threshold removes the first ones and leaves the repeats.

**What none of the five fixes.** Grouping leaves one interruption for each of the agent’s planned tasks. To remove it you have to compare the alert with the list of tasks, and that means writing another rule. The queue isn’t free either: here it’s 15 days with one or two cases each, and someone has to look at them.

## 6. The poster

```text
$ python3 guardia.py consultar "SELECT CASE WHEN hora < '2026-11-16T11:00:00Z' THEN '1. antes' ELSE '2. con cartel' END AS cuando, cierre, COUNT(*) AS alertas, ROUND(AVG(minutos), 1) AS minutos FROM alertas GROUP BY cuando, cierre"
cuando         cierre      alertas  minutos
1. antes       con acción  4        50.3
1. antes       sin acción  46       9.7
2. con cartel  con acción  6        52.3
2. con cartel  sin acción  56       1.7
```

- **The minutes.** Closes without action went from almost 10 minutes to under 2. Closes with action kept taking the same, around 50.
- **Real cases with alerts closed without action.** Before: C19, three times. After: C31, twice; C36, seven, and C40, five. In C36 it wasn’t serious, because it could wait 100 hours and the disk still wasn’t close to full.
- **C40.** The first alert went off at 01:10 and only with the one at 06:10 did someone do something: five hours, with five one-minute closes in between.
- **C19.** It was before the poster, on the night with 9 alerts, and it was also closed in one or two minutes. So people can close without looking because of haste or because of overload, and the spreadsheet shows the same.

**For Irene:** “Since the poster, closing without doing anything went from almost 10 minutes to under 2. That doesn’t show whether anyone looked: in those two weeks there were three real problems with alerts closed that way, and one went on for five hours. It isn’t proven that the poster caused it. But the prize pays the same for a close done well as for one without looking, and the second is faster. I suggest taking it down and looking at other things: how many shifts go over the limit, and ten closed alerts a week, picked at random, to review again.”

## 7. The music school

1. **The load.** There are 35 in 14 shifts: 2.5 on average. Three went over the limit: Tuesday day, with 3 (A, B and F); Thursday night, with 11 (B and the 10 cameras); and Friday night, with 5 (B, the three from C and the A on Saturday at 02:10, which belongs to that shift).
2. **Rule D.** One case per camera was written down, and there is a single cause: the unplugged device. If you group by the case written down, 10 still go off. First you have to correct how it’s grouped: by the device that connects them, not by camera.
3. **The decisions:**
   - **A, interrupt.** The real case could wait an hour.
   - **B, working hours.** It still has to be installed, and it can wait 10 days. Silencing it until the date it gets installed works too.
   - **C, group.** Three alerts for the same cause. Working hours won’t do: from Friday at 23:00 to Monday at 9:00 is 58 hours, and it could wait 24.
   - **D, group by the device.** One interruption. Ten cameras disconnected at once deserve someone’s look.
   - **E, interrupt, as it is.** It costs no attention, and no other rule would see that deletion.
   - **F, retire or working hours.** There is nothing to do about one mistake. If it’s retired, nobody notices someone trying one password a day.

   Each one also names Beto or Lila and a date.
4. **The week again.** Tuesday day, 1. Thursday night, 1. Friday night, 2: C at 23:00 and A at 02:10. The outsider’s sign-in and the backup are seen at the same time as before. The update, which went off on Monday at 8:00, is seen at 9:00.
5. **The comment.** E not having gone off says that no deletion was seen that week, not that the rule isn’t needed. What should be done is test it with a pretend deletion. And Lila’s and Beto’s times don’t say who works better: we still need to know what each one got and whether, on looking again at some closed alerts, they were correctly closed.
6. **What it doesn’t prove.** That next week will be the same, because the decisions were chosen with this one. Nor that there weren’t other problems: you can only run again what some rule saw.

## The museum in the third reading

We still need to know whether the case seen 30 hours later could wait that long, and to repeat the count with April: “it works” was said looking at the same month used to choose the threshold. The sentence that doesn’t hold up is the last one. Closing time dropping by half says that alerts are closed sooner, not that anyone looks more carefully. The busiest shift ending up at 2 is indeed a point in favour, because that’s their limit.
