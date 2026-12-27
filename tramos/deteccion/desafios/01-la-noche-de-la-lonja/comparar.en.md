---
original: ad68cfd91a38
---

It follows the same order as the assignment: you can read one part and fix yours before going on to the next. If you use an assistant, it also helps you review what it tells you.

## 1. One same shape

| File | Lines | Events | Rejected | Repeat another |
| --- | --- | --- | --- | --- |
| `puerta.txt` | 25 | 25 | 0 | 3 |
| `ingresos.csv` | 25, without the header | 25 | 0 | 0 |
| `agente.jsonl` | 10 | 9 | 1 | 0 |
| **Total** | **60** | **59** | **1** | **3** |

- **The rejected one** is the seventh of `agente.jsonl`: it is cut off at `pedido_por`. The time can still be read, 22:20:33 in zone −03:00: that is **01:20:33 UTC on May 6**. Rejected does not mean lost: you are going to need it in part 4.
- **The repeated ones** are from `lector-camara`: the 23:00:02 UTC signal and the 23:05:40 and 23:44:10 openings. They arrived again at 23:58:31. The signal is repeated too, and there is one per hour: it is the same batch again, not three new facts.
- **`bloqueado`** (blocked) is not on the data sheet. It goes in as “unknown”, or with the value as it came and flagged. It is not a success, and we do not know whether it is a failure either.
- **The last opening of the office** is the one at **03:05:00 UTC on May 6**. The last line of the file is from 00:18:05: it arrived late.

Counts that include the header of `ingresos.csv`, or that count the rejected line another way, are also valid if you made that clear.

**Objective 1 is “achieved”** if the counts, the three repeated lines and the two times match, if you said why that line is rejected and what shows that it is the same batch, and if `bloqueado` was not left as a success or as a failure.

## 2. Who is behind it

| Identity | Events, without the signals |
| --- | --- |
| Ofelia | 9 |
| Silvio | 8 |
| Tadea | 4 |
| Ramiro | 3 |
| `pregonero` | 3 |
| **With an identity** | **27** |
| `caja`, shared: it stays in doubt | 1 |
| `soporte`, with no known owner | 1 |
| **Total** | **29** |

The total comes from the 59 events minus 30 signals, counting the repeated one. The two repeated openings are counted. Without them there are 27 in total, 8 for Ofelia and 7 for Silvio: that is also valid, if you made it clear.

**Card `T-30`** changed hands at 23:30:00 UTC. The 22:41:00 opening is Ramiro’s. The 23:52:30 and 03:05:00 ones are Tadea’s.

**Objective 2 is “achieved”** if the counts match, if the three openings with `T-30` belong to the right person and if `caja` and `soporte` were not left in the name of one person.

## 3. The eleven sign-ins

| UTC time | Machine | Account | Group | Reason |
| --- | --- | --- | --- | --- |
| 22:09:30 | `balanza` | `osalas` | with an opening | Ofelia, 22:05:10 |
| 22:25:11 | `facturas` | `osalas` | without an opening | The 22:05:10 one was left out by one second. There is a signal for 22 |
| 22:50:00 | `facturas` | `rquinto` | with an opening | Ramiro, 22:41:00: `T-30` was still his card |
| 23:30:20 | `facturas` | `silvio` | with an opening | Silvio, 23:10:20: exactly 20 minutes |
| 23:58:00 | `balanza` | `rquinto` | without an opening | The 23:52:30 opening with `T-30` was already Tadea’s. There is a signal for 23 |
| 00:25:00 | `facturas` | `osalas` | with an opening | Ofelia, 00:18:05 |
| 00:30:00 | `balanza` | `caja` | cannot be decided | The account belongs to two people. Ofelia had opened and Silvio had not |
| 01:12:00 | `facturas` | `silvio` | cannot be decided | The 01 signal is missing |
| 02:08:00 | `balanza` | `silvio` | with an opening | Silvio, 02:03:40. The 01 signal is missing, and it does not matter: the opening is there |
| 02:15:00 | `facturas` | `tmora` | cannot be decided | The 20 minutes start at 01:55, and there is no data for that hour |
| 03:20:00 | `facturas` | `soporte` | cannot be decided | Nobody knows whose account it is |

That is 5 with an opening, 2 without an opening and 4 that cannot be decided. `bloqueado`, at 02:50, and the failure at 22:08:50 do not go in: they are not successful sign-ins.

**At 00:50 UTC** you would have answered “cannot be decided” for the 00:25 sign-in. The 00:18:05 opening arrived at 03:20:10, together with the 00 signal. At 00:50 neither of them was there: there was no data for that hour. Saying one of the two things is enough: that the signal was missing or that no data for 00 had arrived.

**An explanation with nothing strange in it** for one “without an opening”: Ramiro had opened at 22:41 and may have stayed inside. Ramiro may also have gone in when someone else opened. The reader does not record who leaves or how many people go through. Any other explanation the reader cannot rule out is valid.

### A rule in SQL

It assumes a view `con_identidad` (with identity), with the events that are not signals joined to the identity that was valid at their time, and the `tipo` column from `identidades.csv`. The names and values are in Spanish: `abierta` is opened, `éxito` is success, `repite` is the line it repeats, `señal` is signal, `con apertura` is with an opening, `sin apertura` is without an opening and `no se puede decidir` is cannot be decided.

```sql
WITH entradas AS (
  SELECT *, CAST(strftime('%s', hora) AS INTEGER) AS s FROM con_identidad
  WHERE accion = 'ingreso' AND resultado = 'éxito' AND repite IS NULL
), aperturas AS (
  SELECT *, CAST(strftime('%s', hora) AS INTEGER) AS s FROM con_identidad
  WHERE equipo = 'lector-oficina' AND accion = 'abierta'
)
SELECT n.id, n.hora, n.equipo, n.actor, n.identidad,
  CASE
    WHEN n.identidad IS NULL OR n.tipo LIKE 'compartida%' THEN 'no se puede decidir'
    WHEN EXISTS (SELECT 1 FROM aperturas AS a
                 WHERE a.identidad = n.identidad AND n.s - a.s BETWEEN 0 AND 1200) THEN 'con apertura'
    WHEN (SELECT COUNT(DISTINCT substr(v.hora, 1, 13)) FROM eventos AS v
          WHERE v.equipo = 'lector-oficina' AND v.accion = 'señal'
            AND substr(v.hora, 1, 13) IN (substr(n.hora, 1, 13), strftime('%Y-%m-%dT%H', n.hora, '-1200 seconds')))
       < CASE WHEN substr(n.hora, 1, 13) = strftime('%Y-%m-%dT%H', n.hora, '-1200 seconds') THEN 1 ELSE 2 END
      THEN 'no se puede decidir'
    ELSE 'sin apertura'
  END AS grupo
FROM entradas AS n ORDER BY n.hora;
```

Steps are just as valid:

1. Take a successful sign-in. Look up who the account belongs to at that time. If it has no owner or is shared: cannot be decided.
2. Subtract 20 minutes. Look for an opening of `lector-oficina` from there up to the sign-in, both ends included, whose card belonged to that person at the time of the opening. If there is one: with an opening.
3. If there is none, look at which clock hours that window touches: one or two. If the `lector-oficina` signal is missing for any of them: cannot be decided. If they are all there: without an opening.

### Test yours

Another night, with the same identities. `lector-oficina` has the signals for 22, 23, 00 and 02. The 01 one is missing.

| | Openings at `lector-oficina` | Successful sign-in | Group |
| --- | --- | --- | --- |
| A | `T-30`, 23:28:00 | `tmora`, 23:45:00 | without an opening: at 23:28 the card was Ramiro’s |
| B | `T-21`, 22:30:00 and 22:34:00 | `osalas`, 22:40:00 | with an opening, once only |
| C | `T-12`, 22:50:30 | `silvio`, 22:50:00 | without an opening: Silvio opened afterwards |
| D | none | `osalas`, 02:20:00 | without an opening: the 20 minutes start right at 02:00:00, which has a signal |
| E | none | `osalas`, 02:19:59 | cannot be decided: the first second falls in the hour with no data |
| F | none | `caja`, 23:10:00 | cannot be decided |
| G | none. At `lector-camara`, `T-12`, 22:50:00 | `silvio`, 23:00:00 | without an opening: Silvio opened the cold room, not the office |

The day is May 5 up to 23:59 and May 6 from 00:00. Each row is a separate case.

**Objective 3 is “achieved”** if the eleven match, each with a reason that can be looked up, if your rule gives these seven and if you explained the 00:25 sign-in and the one “without an opening”.

## 4. The six questions

| | Answer | What supports it |
| --- | --- | --- |
| 1 | **It can be answered:** 4 times | `lector-camara`, at 22:30:15, 23:05:40, 23:44:10 and 02:40:00. It has all six signals. With the repeated ones you would get 6, which is wrong |
| 2 | **Partly:** `T-21`, `T-30` and `T-12` | There is no data for the hour from 01:00 to 02:00: the signal is missing |
| 3 | **It cannot be answered** | `lector-muelle` sent nothing, not even a signal |
| 4 | **It can be answered:** no account recorded | `balanza` has the 01:00:01 signal and no sign-in in that hour |
| 5 | **Partly:** `tmora` asked for the 23:40:12 one | The rejected line shows another reading of the same file, at 01:20:33, and it is cut off right where it said who asked for it |
| 6 | **It cannot be answered** | That source records readings and not changes. That no changes are recorded says nothing |

Questions 3 and 6 cannot be answered for different reasons. In 3, the reader has to start sending. In 6, someone has to record the changes.

If in 4 you wrote “nobody signed in”, fix it: there were no **recorded** sign-ins. It is enough to make clear that you mean what was recorded, or that there is a signal for that hour.

**Objective 4 is “achieved”** if the six answers match and each one has its line, its count or what is missing.

## 5. How to go on

- **All four objectives “achieved”:** the challenge is complete. Keep your work.
- **Any of them “not yet”:** fix it and repeat the part it belongs to. If you had to copy the solution, close it and write it again another day, without looking.
- **If an assistant told you something else,** look up the line in the file. What is there is what counts.

**What this does not prove:** the counts and the eleven groups were checked with a program over these files, and so were the seven new cases. They do not prove that the rule works with any log: for example, it assumes that one signal stands for the whole hour.

> **Source:** the case, the logs and the queries are our own.
