---
original: 5fe963f9d926
---
# “There were no events” isn’t “there is no data” (8 min)

Look at three hours of one machine in a sign-in log:

| Hour | Events |
| --- | --- |
| 01 | 3 |
| 02 | 0 |
| 03 | 0 |

At 02 nobody signed in. At 03 the program that sends the logs was down, and two people signed in. In the table, the two hours are the same. **With the events alone you can’t tell them apart.**

## A signal that arrives even when nothing happens

The solution is for each source on each machine to send something at a fixed time, no matter what. Here we call it the **signal**: one line per hour that only says “I’m still sending”. With it, the table changes:

| Hour | Signals | Events | What you can say |
| --- | --- | --- | --- |
| 01 | 1 | 3 | There were three events |
| 02 | 1 | 0 | **No events were recorded** |
| 03 | 0 | 0 | **There is no data** |

The NCSC recommends something similar in its step D: raise an automatic alert when a log stops arriving or, if that’s not possible, trigger a test event every so often and check that it was recorded.

## The gap isn’t in the table

To count by hour, the natural thing in SQL is to group. This is the log of one machine, with four expected hours, from 00 to 03 (`señal` is the signal, and `ingreso`, a sign-in):

```text
hora   accion
00     señal
00     ingreso
01     señal
03     señal
03     ingreso
```

`GROUP BY hora` returns **three** rows: 00, 01 and 03. Hour 02 doesn’t come out with a zero, because `GROUP BY` groups the rows that exist and there are none from that hour. Someone reading quickly won’t notice it’s missing.

You have to start from the list of what **should be there** and attach what arrived. That’s a `LEFT JOIN`: it keeps all the rows on the left and fills in with `NULL` those that have no match.

```sql
SELECT h.hora,
       COUNT(CASE WHEN r.accion = 'señal' THEN 1 END) AS senales,
       COUNT(CASE WHEN r.accion <> 'señal' THEN 1 END) AS eventos
FROM horas AS h
LEFT JOIN registro AS r ON r.hora = h.hora
GROUP BY h.hora;
```

- `CASE WHEN … THEN 1 END` gives 1 if the condition is met and `NULL` if not.
- `COUNT(something)` counts the values that aren’t `NULL`. That’s why hour 02 gives 0 and 0.
- `COUNT(*)` would count rows, and would give 1 in hour 02: the row the `LEFT JOIN` filled in with `NULL`.

The result, with a reason to complete:

| hora | senales | eventos | What you can say |
| --- | --- | --- | --- |
| 00 | 1 | 1 | There was one event |
| 01 | 1 | 0 | ______ |
| 02 | 0 | 0 | ______ |
| 03 | 1 | 1 | There was one event |

Write the two that are missing before going on. The same happens with machines as with hours: the list on the left is that of the machines that should be sending.

> **Source:** the alert when a log stops arriving and the test event come from step D of [Introduction to logging for security purposes](https://www.ncsc.gov.uk/guidance/introduction-logging-security-purposes), by the National Cyber Security Centre (UK), [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Changes: summary in Spanish, translated here. The hourly signal, the tables and the query are our own.
