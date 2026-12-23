---
original: 5b3c95a99650
---
# A reference solution

The output is from round 16 (`bash preparar.sh 16` and `python3 muestra.py sortear 16`), run on 23 December 2026 on macOS with Python 3.14.3 and SQLite 3.53.4. On every change, `probar.sh` compares it with what comes out on Ubuntu. With another round, your numbers will be different: what counts is what your evidence shows.

## 1. The two definitions

- **Precision:** “The proportion of events detected that were significant”. You divide by the events **detected**, that is, the alerts.
- **Sensitivity:** “The proportion of significant events detected”. You divide by the **significant** events, that is, the problems.
- **The translation:** “retrieved document” is “event that raised an alert” and “relevant document” is “problem”.
- **The search engine:** it returned 30, of which 20 were useful: precision 20/30, two thirds. The relevant ones were 20 + 40 = 60: sensitivity 20/60, one third.
- **The false half is “neither noise”.** A rule that **always** raises an alert has a sensitivity of 1: no problem gets past it. And it’s pure noise. With a sensitivity of 1 there’s no silence, but there can be all the noise you like. That’s why neither of the two measures is enough on its own.

**What this doesn’t show:** that the page is wrong about the rest. The formulas are correct; the sentence that comments on them isn’t.

## 2. From the test to an ordinary day

1. Problems with an alert: 90 in every 100 of 4 is 3.6.
2. Normal events: 20,000 − 4 = 19,996.
3. Normal ones with an alert: 2 in every 100 is 399.9.
4. Total: 403.5, about 404 alerts.
5. Precision: 3.6 out of 403.5, 0.9%. In every 100 alerts, one.

The three lines of `cuenta.py`:

```python
    utiles = problemas * avisa_problema
    inutiles = normales * avisa_normal
    perdidos = problemas - utiles
```

The columns are events, problems, alerts, useful ones, and useful ones in every 100 alerts:

```text
eventos  problemas  alertas  útiles  de cada 100 alertas, útiles
    200        100     92.0    90.0                         97.8
  20000       2000   2160.0  1800.0                         83.3
  20000        200    576.0   180.0                         31.2
  20000          4    403.5     3.6                          0.9
```

**A possible sentence:** “In a test that was half problems, 90 of 92 alerts were true. On an ordinary day, with 4 problems in 20,000 events, we expect about 404 alerts, and about 4 will matter. We have to decide whether anyone can read 404 a day.”

**What to find out:** how many problems there really are per day, and whether the 100 normal ones in the test are like the everyday ones. If in real life the rule makes a mistake on 4 in every 100 instead of 2, there are twice as many alerts.

**What this doesn’t show:** how many alerts there will be on a given day. They’re expected amounts, and 3.6 isn’t a number of alerts you can count.

## 3. The criterion, before the draw

The rule gives 400 rows. It asks for five things: that it comes from the database, that it’s a change, that it isn’t a copy, that the time is before 11 or from 23 UTC on, and that the record arrived at most one hour later.

```text
$ python3 consultar.py "SELECT COUNT(*) AS cambios FROM eventos WHERE accion = 'cambiar' AND repite IS NULL"
cambios
5600
(1 fila)
```

400 out of 5,600 is about 7%.

**A possible criterion:**

```text
util: no task meets everything in “no”
no: ONE SINGLE task names the account and the machine, covers the time and was written down before the change
borde: at the start time it's already in, at the end time it's already out; if I can't decide, I write duda
```

| | Decision | Why |
| --- | --- | --- |
| 1 | `util` | At 01:00:00 the task has already ended: the end time isn’t included |
| 2 | `no` | At 01:00:00 the task starts: the start time is included |
| 3 | `util` | The task was written down at 13:05, after the change |
| 4 | `util` | At that time the task is `irene`’s. The agent’s ended at 03:00 |
| 5 | `no` | The task on `catalogo` meets everything. Another one on `puesto-1` does no harm |

## 4. Forty alerts

Drawing until you like the result is choosing the sample: the range assumes that chance chose it, once.

In round 16 there are 8 useful ones. The other 32 are covered by a task:

| Alert | Why it’s useful |
| --- | --- |
| A006 | T03 was written down after the change |
| A012, A247, A326 and A365 | At that time, no task names that account |
| A073 | T18 is `rocio`’s, and the change was made by the agent at their request |
| A117 | `copias`, at 02:47: its task starts at 05:00 |
| A214 | T47 is for another machine |

```text
$ python3 rango.py 8 40 400
8 en 40, sorteadas de 400: 20,0 % de la muestra
rango del 95 %: de 39 a 139 en las 400
en porcentaje:  de 9,8 % a 34,8 %
```

**Two sentences:** “Of 40 alerts drawn from the month’s 400, 8 were useful. With 95% confidence, between 10% and 35% are useful: between 39 and 139. The 95% means that, out of every 100 draws made this way, about 95 or more give a range that contains the real number.”

**What this doesn’t show:** anything about the changes that raised no alert, or about another month.

## 5. What gets away

The rule raises an alert on all 30. The ceiling is 3 ÷ 30 = 10%. Without the shortcut:

```text
$ python3 rango.py 0 30
0 en 30: 0,0 %
rango del 95 %: de 0,0 % a 9,5 %
```

- **What they have in common:** they’re all with the library closed and no task covers them. Among them the account, the machine and the night change.
- **Two kinds the rule doesn’t see, line by line.** `hora`: a change without permission **during the day**, for example an account touching data it has no business with. `hora_llegada`: one at night whose record **arrives more than an hour late**. One made outside the database (`fuente`) or one with another action, such as reading or deleting (`accion`), is also fine.
- **What the ceiling says.** About the daytime ones, nothing: there are none among the 30. The ones that arrive late are subtler: the planted cases came in by the same path, so one of them could have been delayed. None was, and that’s exactly what the ceiling is about: how many night changes could be lost to something that didn’t turn up in 30 cases. The lab always builds a set of 30 with no late arrivals, so that you practise with 0 missed; at work that would have been luck, and you wouldn’t know.
- **Drawing 40 from the ones with no alert.** They’re 5,600 − 400 = 5,200. With 0 problems in 40, there could be up to 373, about 7%. You can’t tell “there are none left” from “there are hundreds left”.

**What this doesn’t show:** that anything gets away. The ceiling is what you can’t rule out.

## 6. Opening the list

The first block says how many alerts were useful: your sample, your range, the full list, whether the range contains the real value and whether your decisions match. The second says how many problems got away: at night (`de noche`), during the day (`de día`) and in the whole month (`en todo el mes`), with and without an alert (`con aviso`, `sin aviso`). The indented lines give the reason: at night, the record arrived more than an hour late; during the day, the agent changed members’ data, when it may only touch the books, and `copias`, which only works at night, made changes.

```text
== Las alertas: cuántas sirven
Tu muestra: 8 útiles en 40.
Tu rango: de 39 a 139 útiles en las 400, de 9,8 % a 34,8 %.
La lista completa: 99 útiles en 400, 24,8 %.
Tu rango contiene el valor real.
Tus 40 decisiones coinciden con la lista.

== Los problemas: cuántos se escaparon
De noche, como los 30 puestos: 103 problemas, 99 con aviso. Sin aviso: 4, el 3,9 %.
  Lo que se escapó de noche llegó más de una hora tarde: la regla ya había pasado.
De día: 17 problemas, 0 con aviso.
  13 veces el agente cambió datos de socios, y solo puede tocar los libros; 4 veces hizo cambios «copias», que solo trabaja de noche.
En todo el mes: 99 de 120 problemas con aviso. Sensibilidad (recall): 82,5 %.
```

- **First estimate.** The sample said 20% and the truth is 24.8%. The single number missed; the range didn’t. If yours doesn’t contain the real value and your decisions match the list, you did nothing wrong: it happens in a few out of every 100 draws.
- **Second estimate.** At night 3.9% got away, below the ceiling of 10%. In the whole month 21 of 120 got away, 17.5%, well above it. It isn’t a contradiction: the daytime ones aren’t like the ones you planted, and the ceiling never spoke about them.
- **A possible measurement,** written without looking at the list: “We measured the rule for changes with the library closed, over four weeks. Of its 400 alerts we drew 40 and 8 were useful: between 39 and 139 in total. Of 30 changes planted at night all 30 raised an alert: of cases like that, up to about 10% could get away. We didn’t measure changes without permission made during the day.”

## 7. The kayaks

| | Verdict | Why |
| --- | --- | --- |
| 1 | It holds | 48 + 4 = 52 alerts, 48 true |
| 2 | It’s wrong | In the sample it was 6 out of 60. The range goes up to 51 out of 265, fewer than 2 in every 10 |
| 3 | It holds | 48 out of 50 |
| 4 | It’s wrong | The test was from the office, and 2 out of 50 got past it |
| 5 | Evidence is missing | The 51 is about those that raised an alert. Nobody reviewed the 2,735 that didn’t |
| 6 | Evidence is missing | No export from a phone was tested |
| 7 | It holds | True alerts go down and alerts by mistake stay the same |

- **Point 4, rewritten:** “From the office, the rule detected 48 of the 50 exports without permission in the test.”
- **Point 5.** It looks wrong because some get past the rule. But nothing that was measured shows that there were more than 51: there could have been 30. It isn’t known, and that’s the verdict.
- **Point 6.** Plant cases without permission from phones, on different days, accounts and models, and count how many raise an alert. With 30 and none missed, the ceiling is about 10%; with 60, about 5%. How many it takes depends on what percentage would change the decision.
- **Point 7, with numbers:** 27 true alerts and 238 by mistake give 10%. With half, 13 and 238 give 5%.

## The sums from the reading

**Block 2, the workshop.** They took out the 6 doubts, and the sample stopped being a draw from all of them: it’s of the ones they could find out about. The 6 useful ones are 6 out of 30, and there are 6 doubts. The range is worked out twice: if no doubt were useful, 6 in 30, and if they all were, 12 in 30. You take the lowest end of the first and the highest of the second: from 25 to 175 of the 300. It’s very wide, and that’s information: before drawing more, it’s worth finding out what happened in those 6.

**Block 3, the bakery.** About till 1: “of 60 test changes all 60 raised an alert; of cases like that, up to about 5% could get away”, because 3 ÷ 60 = 0.05. About till 2 and the online shop: “not measured”. The 5% can’t be lent to them.
