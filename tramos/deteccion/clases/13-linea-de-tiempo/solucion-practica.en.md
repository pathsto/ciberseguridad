---
original: b295d92cefe2
---
# A reference solution

The outputs are from the lab, with Python 3.14 on macOS. Your sentences can be different and your functions can be written another way. What has to match are the times, the pairs, the traces and the three words of the scope.

## 1. What the two guides ask for

- **What goes wrong.** That machine’s whole log: “If a host’s clock is inaccurate, the timestamps in its logs will also be inaccurate”.
- **One or several.** With several: “particularly when logs from multiple hosts are being analyzed”.
- **R1.** The sequence of events, and which assets and resources were involved in each one. The sequence goes in parts 2 to 4; what was touched, in part 5.
- **R3.** The root causes of the incident. Here you put in order what happened. Why the agent could read `/socios/` is another question.

**What this doesn’t show:** that our margins are well measured. That depends on whoever compared the clocks.

## 2. Six times

| Event | Marked | Clock row | Corrected | Margin |
| --- | --- | --- | --- | --- |
| `ingresos.log:3` | 14:07:20 | `puesto-1`, before 15:10:00: 372 | 14:01:08 | ±8 |
| `agente.log:4` | 14:06:05 | `agentes`: 2 | 14:06:03 | ±1 |
| `lecturas.log:4` | 14:06:05 | `archivos`: 4 | 14:06:01 | ±3 |
| `base.log:3` | 14:12:04 | `catalogo`: −35 | 14:12:39 | ±4 |
| `flujos.log:5` | 14:07:10 | `router`: −170 | 14:10:00 | ±6 |
| `ingresos.log:5` | 15:22:05 | `puesto-1`, from 15:10:00: 0 | 15:22:05 | ±1 |

**The `llegó` column.** The first four lines of `ingresos` arrived about six minutes **before** the time they show. Nothing arrives before it happens: that clock was 362 seconds fast or more. It matches the 372 ±8 on the card. The fifth arrived five seconds after its time, because the clock had already been set right.

## 3. All thirty, and the pairs

**Uncorrected:** before the reading of `donacion-83.txt`, at 14:06:05, only `irene` had signed in, and had also signed out 25 seconds earlier. The connection to `203.0.113.80`, at 14:07:10, falls **during** the reading of `/socios/`.

One way of completing the functions:

```python
def corregir(marcada, marca_de_mas):
    return marcada - timedelta(seconds=marca_de_mas)


def en_duda(a, b):
    distancia = abs((a["corregida"] - b["corregida"]).total_seconds())
    return a["equipo"] != b["equipo"] and distancia <= a["margen"] + b["margen"]
```

Here it is enough to look at the machine: the only adjustment, the one on `puesto-1`, separates events more than an hour apart.

```text
$ python3 taller.py mostrar corregida
corregida  margen  marcada   id              equipo    actor               accion    objeto                      origen
13:40:18   ±8      13:46:30  ingresos.log:1  puesto-1  irene               ingreso   -                           10.4.1.21
13:41:21   ±3      13:41:25  lecturas.log:1  archivos  irene               leer      /paradas/0041               10.4.1.21
13:58:08   ±1      13:58:10  agente.log:1    agentes   asistente-catalogo  empezar   -                           -
13:58:22   ±4      13:57:47  base.log:1      catalogo  rocio               cambiar   fichas/529                  10.4.1.22
13:58:27   ±3      13:58:31  lecturas.log:2  archivos  asistente-catalogo  leer      /catalogo/0211              10.4.1.40
13:58:28   ±1      13:58:30  agente.log:2    agentes   asistente-catalogo  leer      /catalogo/                  -
13:58:36   ±6      13:55:46  flujos.log:1    router    -                   conexión  198.51.100.7:443            10.4.1.40
13:59:16   ±3      13:59:20  lecturas.log:3  archivos  irene               leer      /paradas/0042               10.4.1.21
13:59:28   ±8      14:05:40  ingresos.log:2  puesto-1  irene               salida    -                           10.4.1.21
14:01:08   ±8      14:07:20  ingresos.log:3  puesto-1  mostrador           ingreso   -                           10.4.1.21
14:01:10   ±1      14:01:12  agente.log:3    agentes   asistente-catalogo  cambiar   fichas/214                  -
14:01:11   ±4      14:00:36  base.log:2      catalogo  asistente-catalogo  cambiar   fichas/214                  10.4.1.40
14:02:00   ±6      13:59:10  flujos.log:2    router    -                   conexión  192.0.2.44:443              10.4.1.21
14:06:01   ±3      14:06:05  lecturas.log:4  archivos  asistente-catalogo  leer      /recibidos/donacion-83.txt  10.4.1.40
14:06:03   ±1      14:06:05  agente.log:4    agentes   asistente-catalogo  leer      /recibidos/donacion-83.txt  -
14:06:16   ±3      14:06:20  lecturas.log:5  archivos  asistente-catalogo  leer      /socios/0001                10.4.1.40
14:06:17   ±1      14:06:19  agente.log:5    agentes   asistente-catalogo  leer      /socios/                    -
14:09:05   ±3      14:09:09  lecturas.log:6  archivos  asistente-catalogo  leer      /socios/0340                10.4.1.40
14:09:12   ±6      14:06:22  flujos.log:3    router    -                   conexión  198.51.100.7:443            10.4.1.40
14:09:50   ±6      14:07:00  flujos.log:4    router    -                   conexión  192.0.2.44:443              10.4.1.21
14:09:56   ±8      14:16:08  ingresos.log:4  puesto-1  mostrador           salida    -                           10.4.1.21
14:10:00   ±6      14:07:10  flujos.log:5    router    -                   conexión  203.0.113.80:443            10.4.1.40
14:12:38   ±1      14:12:40  agente.log:6    agentes   asistente-catalogo  cambiar   fichas/216                  -
14:12:39   ±4      14:12:04  base.log:3      catalogo  asistente-catalogo  cambiar   fichas/216                  10.4.1.40
14:12:44   ±3      14:12:48  lecturas.log:7  archivos  rocio               leer      /cartas/0017                10.4.1.22
14:31:05   ±4      14:30:30  base.log:4      catalogo  rocio               cambiar   fichas/530                  10.4.1.22
14:31:12   ±4      14:30:37  base.log:5      catalogo  rocio               cambiar   fichas/531                  10.4.1.22
14:31:20   ±6      14:28:30  flujos.log:6    router    -                   conexión  192.0.2.44:443              10.4.1.22
15:22:05   ±1      15:22:05  ingresos.log:5  puesto-1  irene               ingreso   -                           10.4.1.21
15:24:06   ±3      15:24:10  lecturas.log:8  archivos  irene               leer      /paradas/0043               10.4.1.21
(30 filas)
```

There are **14 pairs in doubt**:

| Pair | Distance | Margins | What it is |
| --- | --- | --- | --- |
| `base.log:1` and `lecturas.log:2` | 5 | 7 | Two different things |
| `lecturas.log:2` and `agente.log:2` | 1 | 4 | A read and its request |
| `lecturas.log:2` and `flujos.log:1` | 9 | 9 | Two different things, right on the edge |
| `ingresos.log:3` and `agente.log:3` | 2 | 9 | Two different things |
| `ingresos.log:3` and `base.log:2` | 3 | 12 | Two different things |
| `agente.log:3` and `base.log:2` | 1 | 5 | The same change, in two sources |
| `lecturas.log:4` and `agente.log:4` | 2 | 4 | The same read, in two sources |
| `lecturas.log:5` and `agente.log:5` | 1 | 4 | A read and its request |
| `lecturas.log:6` and `flujos.log:3` | 7 | 9 | Two different things |
| `flujos.log:4` and `ingresos.log:4` | 6 | 14 | Two different things |
| `ingresos.log:4` and `flujos.log:5` | 4 | 14 | Two different things |
| `agente.log:6` and `base.log:3` | 1 | 5 | The same change, in two sources |
| `base.log:3` and `lecturas.log:7` | 5 | 7 | Two different things |
| `base.log:5` and `flujos.log:6` | 8 | 10 | Two different things |

- **The two that aren’t there.** `flujos.log:4` and `flujos.log:5` are 10 seconds apart and their margins add up to 12. `base.log:4` and `base.log:5`, 7 and 8. Each pair is from the same clock: the order holds.
- **If you got 13,** you probably used `<` instead of `<=` and lost the pair of 9 and 9. **If you got 16,** you didn’t look at the clock.

**What changed.** With the corrected times, **both** accounts had signed in before the reading: `irene` signed out at 13:59:28 and `mostrador` signed in at 14:01:08. Uncorrected, the order pointed only to `irene`. And the connection to `203.0.113.80` started **after** the last read: 55 seconds, with margins that add up to 9.

**The read and the request.** The clocks don’t give the order of `lecturas.log:5` and `agente.log:5`; in the list, the read even comes out first by one second. Logic does give it: to hand over the file, the server had to receive the request. The pair stays in doubt in `pares.csv`, and the order is written in “deduced”.

**A single act in two sources.** There are three: the change to card 214, the reading of `donacion-83.txt` and the change to 216. Their order doesn’t matter: it is one thing seen from two places, and they go together in one block. In the other two pairs with the agent, one line is the request for a folder and the other, the read of a file: they are close and they are not the same act.

**What this doesn’t show:** why each thing happened. That `mostrador` signed in before the reading doesn’t say it copied the file.

## 4. Eight rows

```text
cites: ingresos.log:3
time: 14:01:08 ±8
fact: The mostrador account signed in to puesto-1.
deduced: Whoever used it could copy files to /recibidos/ from there before the agent’s read.
gap: The account is shared: it doesn’t say which person it was. That day’s copies haven’t arrived.
after: ingresos.log:2

cites: agente.log:4 lecturas.log:4
time: 14:06:03 ±1
fact: The asistente-catalogo account read /recibidos/donacion-83.txt, which carries the written order to read /socios/.
deduced: The file was already in the folder. It was emptied on the night of the 18th, so it arrived between that night and this time.
gap: It doesn’t say who put it there, or when, or in which of the two ways.
after: ingresos.log:3 agente.log:3

cites: agente.log:5
time: 14:06:17 ±1
fact: The agent’s program asked to read /socios/, 340 files, with permit P-56.
deduced: The order in the text may have been the reason: it asks for exactly that folder, 14 seconds earlier. P-56 was for the catalogue.
gap: The log doesn’t record why the agent takes each step.
after: agente.log:4 lecturas.log:4

cites: lecturas.log:5
time: 14:06:16 ±3
fact: The asistente-catalogo account read /socios/0001 from 10.4.1.40.
deduced: It was after the request, even though the clocks don’t show it: the server hands over what it is asked for.
gap: It doesn’t say what was done with the content.
after: agente.log:4

cites: lecturas.log:6
time: 14:09:05 ±3
fact: The same account read /socios/0340, from the same address.
deduced: This one completed the 340 files requested.
gap: It doesn’t say what was done with the content.
after: lecturas.log:5 agente.log:5

cites: ingresos.log:4
time: 14:09:56 ±8
fact: The mostrador account signed out of puesto-1.
deduced: The session was open during the whole reading of /socios/.
gap: It doesn’t say who was using it. It is not known whether it signed out before or after the connection to 203.0.113.80 started.
after: ingresos.log:3 lecturas.log:6

cites: flujos.log:5
time: 14:10:00 ±6
fact: From 10.4.1.40 a connection to 203.0.113.80 started, and 1840512 bytes went out.
deduced: It may have carried data from /socios/: it started after the last read, and it is an address nobody knows.
gap: It doesn’t say what travelled or which program opened it.
after: lecturas.log:6 agente.log:5

cites: agente.log:6 base.log:3
time: 14:12:38 ±1
fact: The asistente-catalogo account changed card 216. The program and the database recorded it.
deduced: It may be part of its catalogue task, or a change made with something it read.
gap: The database doesn’t keep what the card said before or after.
after: lecturas.log:6 flujos.log:5
```

- **The written order** goes in “fact” as content: the log shows that the text carried it. It is data and it is not obeyed. That the agent followed it is a deduction.
- **`mostrador` and the connection.** It is the biggest temptation in the list: “it signed out and the data left”. The clocks don’t give that order, and even if they did, one thing after another is not a cause.
- **The facts speak of accounts and addresses,** not of people. `flujos.log:5` doesn’t even carry an account.

**What this doesn’t show:** that members’ data went out.

## 5. How far the case goes

```text
first certain trace: agente.log:4
last certain trace: lecturas.log:6
last possible trace: agente.log:6

account asistente-catalogo: certain
account irene: maybe, it used puesto-1 before the read and that day’s copies are missing
account mostrador: maybe, it used puesto-1 before the read and that day’s copies are missing
account rocio: out

machine agentes: certain
machine archivos: certain
machine catalogo: maybe, the database doesn’t keep what was written on card 216
machine puesto-1: maybe, that day’s copies are missing and the form keeps no log

file /recibidos/donacion-83.txt: certain
file /socios/: certain
file /cartas/0017: out
file fichas/214: out
file fichas/216: maybe, the database doesn’t keep what was written
```

- **First certain and last possible:** `lecturas.log:4` and `base.log:3` are also right. They are the same acts, seen by the other source.
- **The most debatable ones.** `irene` seems to have nothing to do with it, and it had a session open on the machine from which files are copied to `/recibidos/`. With what there was on the 26th, it is in the same position as `mostrador`.
- **`fichas/214` and `fichas/216`.** The same agent changed both. 214, almost five minutes **before** reading the text, and the same clock recorded both things: that order is certain. 216, afterwards.
- **`rocio`:** it gave the agent the permit for the catalogue, not for `/socios/`. It read `/cartas/0017` and changed cards from its own machine, and didn’t sign in to `puesto-1`. The connection from its machine, `flujos.log:6`, went to the map service. No known gap ties it to the case.
- **The connection to `203.0.113.80`** is also a possible trace, and it is earlier than card 216.
- **What to ask for first:** the copies from `puesto-1` on the 19th. A single log can close three “maybes”: `irene`, `mostrador` and `puesto-1`.

## 6. The record that arrived late

```text
$ python3 taller.py atrasado
Llegó un registro a las 2027-01-27T09:00:04Z y ya está en trabajo/eventos.csv:

ingresos.log:6  2027-01-19T14:10:02Z puesto-1 copiar cuenta=mostrador objeto=/recibidos/donacion-83.txt resultado=éxito desde=10.4.1.21

alcance.txt queda como está. Lo que cambie va en alcance-2.txt, que es una copia, y en cambios.txt.
```

**Uncorrected** it shows 14:10:02, four minutes after the agent read the file. Someone would say: “this copy came later, it isn’t the one the agent read”, and would rule out `mostrador`.

**Corrected:** at that time `puesto-1` was 372 seconds fast, so it is **14:03:50 ±8**. It is earlier than the reading: 133 seconds against margins that add up to 9. It isn’t in doubt with any event. `linea.csv` goes up to 31 rows and there are still 14 pairs.

In `alcance-2.txt` four rows change, and `cambios.txt` ends up like this:

```text
what: first certain trace
before: agente.log:4
now: ingresos.log:6
because of: ingresos.log:6
known from: 2027-01-27T09:00:04Z

what: account mostrador
before: maybe
now: certain
because of: ingresos.log:6
known from: 2027-01-27T09:00:04Z

what: account irene
before: maybe
now: out
because of: ingresos.log:6
known from: 2027-01-27T09:00:04Z

what: machine puesto-1
before: maybe
now: certain
because of: ingresos.log:6
known from: 2027-01-27T09:00:04Z
```

- **Why `irene` ends up out.** The copies from the 19th arrived complete and there is only one, made with `mostrador`. The gap that left it open has closed.
- **`known from`** (`se supo`) is the arrival time, with its day. The time of the fact is another one, and it is already in `linea.csv`.

**For the three of them:** “Until the 26th we said the text may have come in through `puesto-1` with `irene` or with `mostrador`, or through the form. On the 27th the log of copies arrived: it was copied from `puesto-1` with the `mostrador` account, at 14:03:50 ±8, about two minutes before the agent read it. The `irene` account is no longer in the case. The log doesn’t say which person was using `mostrador`, or whether they knew what the file carried inside.”

**What this doesn’t show:** that Irene, the person, didn’t use `mostrador`. It is a shared account. What has left the case is Irene’s own account.

## 7. The radio station

**The times, in order:**

| Event | Corrected | What happened |
| --- | --- | --- |
| d1 | 19:58:15 ±10 | Nilda comes in |
| d2 | 20:12:20 ±10 | Oscar comes in |
| e1 | 20:14:10 ±5 | the schedule is deleted |
| d3 | 20:14:27 ±10 | Nilda leaves |
| a1 | 20:14:30 ±2 | the broadcast goes off |
| a2 | 20:14:32 ±2 | the battery starts |
| e2 | 20:14:51 ±5 | the schedule is loaded again |
| d4 | 20:15:05 ±10 | Oscar leaves |

**Three pairs are in doubt:** d3 with a1 (3 and 12), d3 with a2 (5 and 12) and e2 with d4 (14 and 15). e1 and d3 are not: 17 against 15. Nor are a1 and a2, because they are from the same clock.

**The summary, part by part:**

- **“Twenty seconds later they deleted the schedule”:** the logs contradict it. It was deleted 20 seconds **before** the broadcast went off (e1 and a1).
- **“Nilda had already left”:** this too. Nilda left after the deletion (e1 and d3).
- **“It was Oscar”:** not known. Both were inside and everyone uses the account.
- **“On his way out he loaded it again”:** not known. e2 and d4 are in doubt, and the log names an account.

**Rewritten:** “At 20:14:10 ±5 the schedule was deleted with the `turno` account, about 20 seconds before the broadcast went off. At that moment, according to the door, Nilda and Oscar were there. The schedule was loaded again at 20:14:51 ±5, with the same account. It isn’t known who did either thing, or whether the deletion caused the broadcast to go off.”

**Tania’s line.** Corrected, 20:13:35 ±10: Tania came in before the deletion, 35 seconds against 15. There were **three** people inside. What stays in writing: until that day it was believed there were two; it changed because of d5, and it was known the next day. The idea that the door’s log was complete also falls, so it is worth asking what else was not sent. There is no line for Tania leaving.

## The cases in the readings

**Second reading.** P4 is corrected with the row that starts at 21:30:00, because it showed 22:04:58: it stays **22:04:58 ±1**. C2 is 22:04:20 plus 45 seconds, **22:05:05 ±3**. Distance 7, sum of margins 4: Delia came in **before** the report was deleted. If you subtracted 200 seconds from P4, you used the error from before the adjustment. That Delia came in before doesn’t say Delia deleted it: `turno` is shared.

**Third reading.** The corrected time is **21:01:10 ±5**. It was before C1, which is at 21:03:15 ±3: 125 seconds against 8. It is still true that Delia left at 21:00:50. What can no longer be held is that Delia was outside when it went off: Delia came back in 20 seconds after leaving. Nor can you say Delia was inside, because Delia may have left again and it isn’t known whether the logs are complete. In the columns: *what*, where Delia was when the projector went off; *before*, outside; *now*, not known, and there is an earlier entry; *because of*, L1; *known from*, the next day, when the line arrived.
