---
original: 4f5c53b52ff2
---
# A reference solution

The outputs are from the lab, with Python 3.14 and SQLite 3.53.4. If yours says something else, yours counts: write it down and look for the cause. Your queries can be written in another way and give the same.

## 1. What the documentation says

- **`ROWS` and `RANGE`.** `ROWS` is measured “by counting individual rows relative to the current row”: it counts rows. `RANGE` looks for values “within some band of values relative to the current row”: it compares the value in the `ORDER BY`.
- **How many terms in the `ORDER BY`.** Just one: “exactly one term”. It makes sense: one number has to be subtracted from another.
- **1000, 600 and 400.** It’s in. The condition is `Xi>=Xc OR Xi+<expr>>=Xc`: 400 + 600 = 1000, and 1000 >= 1000 is true. With 399 it wasn’t in.
- **Those worth the same.** They are *peers*, and `CURRENT ROW` includes them: “peers of the current row are also included in the frame”.

**What this doesn’t show:** that your version of SQLite does it. You see that when you run it. `RANGE` windows with a number have existed since SQLite 3.28.0, from 2019.

## 2. By hand

```text
ingresos.log:5 no
ingresos.log:6 avisa
ingresos.log:12 no
ingresos.log:18 dudoso
```

- **`ingresos.log:5`, `copias`:** a single failure.
- **`ingresos.log:6`, Rocío Vera:** there are five failures from 13:51:15 on. The first one, from 13:56:10, is 305 seconds before.
- **`ingresos.log:12`, Tomás Luna:** the window starts at 14:10:01, and the first failure is from 14:10:00. Four are left.
- **`ingresos.log:18`, Irene Paz:** four certain ones and one with a value in `repite`. With the possible ones it reaches five.

**By `actor`:** Rocío Vera appears as `rocio` on the machines and as `rocio.vera` in the database. By account name there were three failures on one side and two on the other, and the morning’s only alert was lost.

**What this doesn’t show:** that someone guessed Rocío Vera’s password. It shows a sequence.

## 3. By clock hour

```sql
SELECT identidad, strftime('%Y-%m-%d %H', hora) AS hora_de_reloj,
       SUM(resultado = 'fallo') AS fallos, SUM(resultado = 'éxito') AS correctos
FROM ingresos
WHERE repite IS NULL
GROUP BY identidad, hora_de_reloj
HAVING fallos >= 5 AND correctos >= 1
ORDER BY hora_de_reloj, identidad;
```

```text
identidad   hora_de_reloj  fallos  correctos
Tomás Luna  2026-11-17 14  5       1
(1 fila)
```

- **Rocío Vera was lost.** There are four failures in hour 13, and one more plus the sign-in in hour 14.
- **Tomás Luna shouldn’t be there.** The five failures and the sign-in are from hour 14, and they go from 14:10:00 to 14:20:01: 601 seconds.
- **Ten minutes later**, Rocío Vera’s sequence would go from 14:06:10 to 14:11:15 and would appear. The same events, with the same distance between them, give another answer depending on what time they started.

**What this doesn’t show:** that grouping by hour is wrong for everything. To know how many failures there were in each hour, it works.

## 4. The window

```sql
WITH con_segundos AS (
  SELECT id, hora, identidad, resultado, repite,
         CAST(strftime('%s', hora) AS INTEGER) AS segundos
  FROM ingresos
), contados AS (
  SELECT id, hora, identidad, resultado, repite,
         COUNT(*) FILTER (WHERE resultado = 'fallo' AND repite IS NULL) OVER (
           PARTITION BY identidad ORDER BY segundos
           RANGE BETWEEN 600 PRECEDING AND 1 PRECEDING
         ) AS seguros,
         COUNT(*) FILTER (WHERE resultado = 'fallo') OVER (
           PARTITION BY identidad ORDER BY segundos
           RANGE BETWEEN 600 PRECEDING AND CURRENT ROW
         ) AS posibles
  FROM con_segundos
)
SELECT id, identidad, hora, seguros, posibles,
       CASE WHEN seguros >= 5 THEN 'avisa' ELSE 'dudoso' END AS veredicto
FROM contados
WHERE resultado = 'éxito' AND repite IS NULL AND posibles >= 5
ORDER BY hora;
```

```text
id               identidad   hora                  seguros  posibles  veredicto
ingresos.log:6   Rocío Vera  2026-11-17T14:01:15Z  5        5         avisa
ingresos.log:18  Irene Paz   2026-11-17T14:36:20Z  4        5         dudoso
(2 filas)
```

- **With `ROWS`, `ingresos.log:12` appears**, Tomás Luna. The 600 now means “600 rows”, and all of that identity’s rows are in. With a year-long table it would raise alerts for failures from different months.
- **One second.** It was over by one. You can discuss whether the time limit has to be ten minutes or eleven, and change it for everyone. You can’t apply the rule in one case and not in another: whoever reads the list wouldn’t know what it means.

Another valid way is to join the table with itself and count, for each sign-in, the same identity’s failures between `segundos - 600` and `segundos`.

## 5. The second database

| Sign-in | Certain | Possible | Verdict | What decides it |
| --- | --- | --- | --- | --- |
| Irene Paz, 12:00:00 | 5 | 5 | avisa | The first failure is exactly 600 seconds away, and it also crosses the hour |
| Tomás Luna, 12:24:10 | 4 | 5 | dudoso | The fifth failure has the same time as the sign-in |
| `copias`, 13:02:00 | 3 | 4 | no | Even adding the repeated line it doesn’t reach five |
| Rocío Vera, 14:37:30 | 5 | 5 | avisa | One of the five arrived at 15:40:05 |
| `asistente-catalogo`, 16:05:00 | 0 | 0 | no | The five failures come later |
| Tomás Luna, 17:14:00 | 5 | 6 | avisa | The repeated one isn’t needed. Two failures have the same time as each other, on different machines, and both count |

```text
id                identidad   hora                  seguros  posibles  veredicto
ingresos.log:92   Irene Paz   2026-11-18T12:00:00Z  5        5         avisa
ingresos.log:103  Tomás Luna  2026-11-18T12:24:10Z  4        5         dudoso
ingresos.log:122  Rocío Vera  2026-11-18T14:37:30Z  5        5         avisa
ingresos.log:146  Tomás Luna  2026-11-18T17:14:00Z  5        6         avisa
(4 filas)
```

```text
identidad           hora_de_reloj  fallos  correctos
Tomás Luna          2026-11-18 12  5       1
Rocío Vera          2026-11-18 14  5       1
asistente-catalogo  2026-11-18 16  5       1
Tomás Luna          2026-11-18 17  5       1
Rocío Vera          2026-11-18 18  5       1
Irene Paz           2026-11-18 19  5       5
(6 filas)
```

Of the six rows in `por-hora`, two match an alert: Rocío Vera at 14 and Tomás Luna at 17. The other four don’t:

- **Tomás Luna, hour 12:** the grouping takes it as certain and it’s doubtful.
- **`asistente-catalogo`, hour 16:** the sign-in came before the failures.
- **Rocío Vera, hour 18:** the five failures are spread over 16 minutes.
- **Irene Paz, hour 19:** five separate failures, spread over 50 minutes.

The alert that isn’t in `por-hora` is Irene Paz’s at 12:00:00, which crosses the hour.

**What was known.** The query is the same, with one more condition in the first part:

```sql
  FROM ingresos
  WHERE hora_llegada <= :corte
```

At 14:40:00 Rocío Vera doesn’t come out: there were four failures under that identity. At 15:40:05 the fifth arrives, `ingresos.log:128`, and the case appears:

```text
id                identidad   hora                  seguros  posibles  veredicto
ingresos.log:92   Irene Paz   2026-11-18T12:00:00Z  5        5         avisa
ingresos.log:103  Tomás Luna  2026-11-18T12:24:10Z  4        5         dudoso
ingresos.log:122  Rocío Vera  2026-11-18T14:37:30Z  5        5         avisa
(3 filas)
```

**At 15:10** the signals gave the clue:

```text
fuente    equipo     ultima_senal
base      catalogo   2026-11-18T15:00:00Z
ingresos  archivos   2026-11-18T15:00:00Z
ingresos  bibliobus  2026-11-18T13:00:00Z
ingresos  catalogo   2026-11-18T15:00:00Z
ingresos  puesto-1   2026-11-18T15:00:00Z
ingresos  puesto-2   2026-11-18T15:00:00Z
(6 filas)
```

`bibliobus` was missing the ones from 14:00 and 15:00.

**A possible message:** “15:10 UTC. With what has arrived so far, the rule gives one alert, Irene Paz at 12:00:00, and one doubtful case, Tomás Luna at 12:24:10. We have no records from `bibliobus` since the 13:00 signal: whatever happened there afterwards can’t be known yet. It has to be run again when it connects”.

## 6. The time limit and the close pair

| Time limit | Cases in `bordes` |
| --- | --- |
| 300 | Tomás Luna 12:24:10, doubtful, and Tomás Luna 17:14:00, alert |
| 600 | The previous two, plus Irene Paz 12:00:00 and Rocío Vera 14:37:30 |
| 1800 | The previous four, plus Rocío Vera 18:20:00 |
| 3600 | The previous five, plus Irene Paz 19:58:33 |

The one at 1800 is a sequence of five failures in a row, one every four minutes, and a sign-in. In the one at 3600, after each failure there’s a successful sign-in a few seconds later, five times. It looks like someone who mistypes and corrects it. It doesn’t prove it: the logs don’t say who was typing.

**A possible time limit:** “Ten minutes. It leaves out whoever tries a password every four minutes, like the 18:20:00 case. With thirty minutes I would see it, and on this day that adds a single case. Before changing it, I’d try it with more days: one isn’t enough to know how many extra alerts it would give”. Choosing thirty is also fine if you say what it leaves out and what it costs.

**The close pair.** The piece of data is in the `original` column of `ingresos.log:183`: `motivo=clave-vencida vencio=2026-11-18T21:00:00Z` (reason: expired password; expired at 21:00). The failure brings its own cause, and it’s an hour earlier than the backup. Their being different machines wasn’t enough: a backup on `archivos` could affect sign-ins on another machine.

**What this doesn’t show:** that the backup never bothers anyone. It shows that this failure doesn’t need it.

## 7. The museum door

| Pass | At 11:30 | At 12:10 | What supports it |
| --- | --- | --- | --- |
| `d`, Lía | alert | alert | `a`, `b` and `c`. `a` is exactly 300 seconds away |
| `h`, Bruno | no | doubtful | `e` and `f` are certain. `g` repeats `f` and arrived at 12:05:00 |
| `l`, Nora | hadn’t happened | doubtful | `i` and `j` are certain. `k` has the same time as the pass |
| `m`, Omar | hadn’t happened | no | There’s no rejection before it |
| `q`, Omar | hadn’t happened | no | The window starts at 11:51:10: `o` and `p` are left |

**The summary, corrected:** “Lía raises an alert: three rejections and a pass in exactly five minutes, even though it crosses 11. Bruno and Nora are left doubtful: Bruno, because the third rejection may be a repeated line; Nora, because the third one has the same time as the pass. Omar doesn’t meet the time limit”.

**The time limit for Omar:** 310 seconds, from 11:51:00 to 11:56:10.

The original summary counted by clock hour and got all four people wrong. With Bruno there’s also a trap: a new line arriving doesn’t mean there’s a new event.

## The answers to the readings

**Olga (second reading).** `v09` 2, `v10` 2, `v11` 3 and `v12` 3. `v09` doesn’t give 1, because `v10` has the same time and `CURRENT ROW` includes ties. `v12` is exactly 300 seconds from the first two: the edge is in and that makes 3 failures.

**Another morning at the nursery (third reading).** At 07:40, `w1`, `w2` and `w3` had arrived: two certain and three possible, **doubtful**. At 08:30 `w4` was already there: three certain, **alert**. The events are the same. What was known changed.
