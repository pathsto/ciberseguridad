---
original: e6acc7f5dd8e
---
# A reference solution

The outputs are from the lab, and `probar.sh` checks that they still come out the same. Your queries may be different: what matters is that they give the same count.

## 1. Start from the questions

- **What it starts with.** With the questions: the title of step A ends in “What questions do you need to answer?”.
- **Who viewed a document.** It suggests the log of the place where the documents are kept, and those of the database or the application if they’re sensitive data.
- **The two ways in step D.** An automatic alert when the messages stop arriving (“alerting when log messages stop arriving centrally”) or, if that’s not possible, a test event (“a test event”) and checking that it was stored. Our hourly signal joins the two ideas.

## 2. Before counting

The ones that can be decided in part from the card alone are **1** and **5**. In 1, no source records what people read. In 5, the database log starts on Wednesday, and the question, on Monday.

Questions 2 and 3 can only have different answers if on one of the two days there’s data missing or if there were sign-ins. The card doesn’t say: you have to count.

**A wrong prediction is fine here.** What matters is having written which count would make you change.

## 3. What should be there

1. Seven rows come out and eight were expected. The ones that aren’t 168: `catalogo` in `base`, with 120, which are the five days since Wednesday; `router`, with 169; and `archivos`, with 163.
2. `bibliobus` is missing, in `ingresos`. The first query groups rows that exist, and there are none from `bibliobus`.
3. The complete query:

   ```sql
   SELECT e.fuente, e.equipo, h.hora,
          COUNT(CASE WHEN v.accion = 'señal' THEN 1 END) AS senales,
          COUNT(CASE WHEN v.accion <> 'señal' THEN 1 END) AS eventos
   FROM esperados AS e
   JOIN horas AS h ON h.hora >= e.desde
   LEFT JOIN eventos AS v ON v.fuente = e.fuente AND v.equipo = e.equipo
                         AND substr(v.hora, 1, 13) = h.hora
                         AND v.repite IS NULL
   GROUP BY e.fuente, e.equipo, h.hora
   HAVING senales = 0 AND e.equipo <> 'bibliobus'
   ORDER BY e.fuente, e.equipo, h.hora;
   ```

   The five hours are those of Thursday 12, from 02:00 to 07:00, on `archivos`. If you put the first hour of the week in the first place, you also get the 48 from `base` on Monday and Tuesday. There’s no data from those hours either, but it’s not a fault: the log didn’t exist yet.
4. `HAVING senales > 0 AND eventos = 0 AND e.equipo = 'archivos'` gives the five from Wednesday 11, from 02:00 to 07:00.
5. Without signals, the two stretches would be identical: five hours without a single line. With signals, about Wednesday we know that no sign-ins were recorded, and about Thursday we know nothing.

That `copias` didn’t sign in on Wednesday is also a finding: there are five copies that weren’t made or weren’t recorded. The log doesn’t say why.

**What this doesn’t show:** the cause of either of the two gaps.

## 4. What arrived late and what arrived twice

- **Late.** The `puesto-2` lines from Friday 13, from 14:00 to 18:00, arrived on Saturday 14 at 09:30. One possible query:

  ```sql
  SELECT substr(hora, 1, 13) AS hora_reloj, COUNT(*) AS lineas,
         MIN(hora_llegada) AS primera, MAX(hora_llegada) AS ultima
  FROM eventos
  WHERE repite IS NULL
    AND (julianday(hora_llegada) - julianday(hora)) * 24 > 2
  GROUP BY hora_reloj;
  ```

- **On Friday at 18:30** four more rows would have appeared: `puesto-2`, from 14 to 17. The right answer that day was “there is no data from `puesto-2` since 14:00”. Anyone who had written “there were no sign-ins” would have been wrong: there were three, and one `sudo`.
- **Repeated.** Five `router` lines, from Friday at 15. All five have their first copy, they arrived together at 16:20 and one is the **signal**. As there’s only one per hour, they aren’t new events: it’s that hour’s batch, sent again. It’s the reason for the 169 signals.

The five lines of `respuestas.txt`:

```text
nunca ingresos bibliobus
sin-datos ingresos archivos 2026-11-12T02 2026-11-12T07
tranquilas ingresos archivos 2026-11-11T02 2026-11-11T07
tarde ingresos puesto-2 2026-11-13T14 2026-11-13T18
repetido flujos router 2026-11-13T15 5
```

## 5. The six answers

| | Answer | The count that supports it | What it doesn’t show |
| --- | --- | --- | --- |
| 1 | **Partly:** only what the agent read. `asistente-catalogo` read it twice, at 13:04 and at 17:41, at the request of `irene` | In `agente`, 24 signals on Tuesday and 2 events with that file. No other source records reads | That nobody else read it. A person who signed in to `archivos` that day could have |
| 2 | **It can be answered:** no sign-ins were recorded | In `ingresos` and `archivos`, 5 signals and 0 events in those five hours | Why `copias` didn’t sign in, or that the log wasn’t altered |
| 3 | **It cannot be answered:** there is no data | The same count, on Thursday, gives 0 signals and 0 events | That nobody signed in, or that something bad happened |
| 4 | **Partly:** `puesto-1` and `puesto-2`. `tomas`, twice on `puesto-1`; `rocio`, once on `puesto-2` | 168 signals on each and 3 events with `sudo`. From `bibliobus`, no line at all | That it wasn’t used on `bibliobus` |
| 5 | **Partly:** from Wednesday to Thursday. `mostrador`, on Wednesday at 14:20, and `asistente-catalogo`, on Thursday at 13:05, at the request of `tomas` | In `base`, 48 signals on those two days and 2 events with that record. On Monday and Tuesday, none | That it hadn’t changed before, or which person used `mostrador`, which is shared |
| 6 | **It can be answered:** 7 connections | 24 signals not counting the repeated one. There are 9 lines with that destination and 2 repeat an earlier one | Which machine opened them or what for |

**The most common doubts:**

- **In 1, answering “it cannot be answered”.** There is a part that can: the agent’s is complete that day.
- **In 2, answering “it cannot be answered” because it gave zero.** The signal was there all five hours. Zero is the answer.
- **In 3, assuming that `copias` signed in because it always does.** It’s reasonable, and it isn’t recorded. `flujos` doesn’t help either: it records what goes out to the internet, not who signs in to `archivos`.
- **In 4, forgetting `rocio`.** That line arrived on Saturday. On Friday afternoon it couldn’t be seen.
- **In 6, counting 9.** Two arrived with the repeated batch. If you wrote 7 and made it clear that there were two more, repeated, even better.

## 6. Another week

Round 3 is solved like this. In the others the data changes: if `check.sh` says “Otra semana: todo coincide” (everything matches), it’s right.

```text
nunca ingresos puesto-1
sin-datos ingresos archivos 2026-11-12T16 2026-11-12T22
tranquilas ingresos archivos 2026-11-11T16 2026-11-11T18
tarde ninguno
repetido flujos router 2026-11-15T14 2
```

- `puesto-1` never sent anything, so it’s the name that goes in the `HAVING`, instead of `bibliobus`.
- Thursday’s gap falls in the afternoon, with the library open. That doesn’t make it different: no signal, no data.
- Nothing arrived with a delay of more than two hours. A query not finding the problem is also a result.

## 7. The night at the sanctuary

- **Door 1: it can be answered.** 6 signals out of 6 and two openings, both with card T-07.
- **Door 2 at 23:30: it cannot be answered.** The 23:00 signal is missing. The opening at 22:40 says nothing about an hour later.
- **Photos: partly.** On `fotos` no downloads were recorded: 6 signals and 0 events. From `fotos-viejo` there is no data, that night or in the whole week.
- **Movements: it can be answered. There were 2:** 20:14 and 22:41. The 22:00 batch arrived twice, and you can tell because the signal is repeated too. That’s why there are 7 signals in six hours.

**The summary, sentence by sentence:**

| It said | It becomes |
| --- | --- |
| “Quiet night” | It’s taken out: there are hours and a server with no data |
| “At 23:30 nobody opened door 2” | “From door 2 there is no data between 23:00 and 01:00” |
| “No photos were downloaded” | “On `fotos` no downloads were recorded. From `fotos-viejo` there is no data” |
| “There were three movements” | “The sensor recorded two movements; the 22:00 batch arrived twice” |
| “Bruno came in twice” | “Card T-07 opened door 1 at 21:10 and at 21:25” |

**The first fix**, for example: that `fotos-viejo` starts sending, because nothing has been known about it all week. An alert when a signal is missing is fine too: it would have shown the `lector-2` problem that same night. What matters is that you say which question it helps.
