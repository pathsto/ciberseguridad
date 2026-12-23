---
original: f1100a8ebed3
---
# Reference solution

Your sentences may be different. What has to match are the rows, the numbers and which piece of data decides each case. The outputs are real, from macOS with Python 3.14.3, on 23 December 2026.

**The rowing club, from reading 3.** It holds up that the 340 events came out once each and that the groups add up. It doesn’t hold up that the 310 attributions are correct: the count doesn’t look at that. First, find out which time zone the 18:00 closing is in, and review that account’s events around that time.

## 1. The reading and the papers

- **What is logged for each lease:** the IP address, the MAC address, which identifies the network card, and the time.
- **How far it gets:** to a machine. It doesn’t name a person or an account.
- **What to be careful about:** someone inside the network may have falsified their MAC or their IP address.
- **The predictions:** three names lead to Irene: `ipaz` in the sign-ins, `irene` in the database and `P-21` in the agent. `fichas` means different things in the sign-ins and in the database: it’s a person in the first and the agent in the second.

## 2. The table

There are 17 rows: the three that were already there and 14 new ones. The order doesn’t matter.

```text
identidad,fuente,nombre,desde,hasta
irene-paz,ingresos,ipaz,2026-03-02T12:00:00Z,
tomas-luna,ingresos,tluna,2026-03-02T12:00:00Z,
mostrador (compartida),ingresos,mostrador,2026-03-02T12:00:00Z,
copias,ingresos,copias,2026-03-02T12:00:00Z,
rocio-vera,ingresos,fichas,2026-08-03T12:00:00Z,2026-12-02T13:00:00Z
tomas-luna,ingresos,fichas,2026-12-02T13:00:00Z,
irene-paz,base,irene,2026-03-02T12:00:00Z,
rocio-vera,base,rocio,2026-03-02T12:00:00Z,2026-12-02T21:00:00Z
asistente-catalogo,base,fichas,2026-10-01T12:00:00Z,
puesto-1,flujos,10.6.1.20,2026-11-30T11:00:00Z,2026-12-01T21:00:00Z
bibliobus,flujos,10.6.1.20,2026-12-01T22:30:00Z,2026-12-03T15:00:00Z
puesto-1,flujos,10.6.1.21,2026-12-01T22:40:00Z,
bibliobus,flujos,10.6.1.22,2026-12-03T15:05:00Z,
asistente-catalogo,agente,asistente-catalogo,2026-10-01T12:00:00Z,
irene-paz,agente,P-21,2026-12-01T13:00:00Z,2026-12-01T15:00:00Z
tomas-luna,agente,P-22,2026-12-03T13:00:00Z,2026-12-03T14:00:00Z
mostrador (compartida),agente,P-23,2026-12-02T17:00:00Z,2026-12-02T18:00:00Z
```

The ones most prone to error:

- **`fichas`, in the sign-ins.** The closing of Rocío’s (`M10`) and the opening of Tomás’s (`M11`) are at 10:00 local: 13:00 UTC. The same time goes in the `hasta` of one row and in the `desde` of the other, and they don’t overlap, because `hasta` isn’t included.
- **`fichas`, in the database.** It’s the agent’s account (`M8`). It has the same name as the other one and nothing to do with it.
- **`rocio`, in the database.** `M12` closes it at 18:00 local: 21:00 UTC.
- **`mostrador`.** A single row, marked. `P-23` was requested from that account, so it has the same identity.
- **`10.6.1.20`.** Between 21:00 and 22:30 on 1 December nobody had it. You don’t fill that stretch with the machine before or the one after.
- **The addresses lead to machines.** The papers don’t say who was using each computer.

`fichas` isn’t marked because one person used it at a time, and the time it changed is known. What makes `mostrador` shared is that nobody wrote down who was using it at each moment.

## 3. The twelve predictions

| Event | Who acted | At whose request | Group | What decides it |
| --- | --- | --- | --- | --- |
| `ingresos.log:41` | irene-paz | | one identity | `ipaz` has been Irene’s since March |
| `base.csv:15` | irene-paz | | one identity | `irene` in the database, in force |
| `ingresos.log:48` | mostrador (compartida) | | doubtful | Three people use it, without writing down when |
| `agente.jsonl:16` | asistente-catalogo | irene-paz | one identity | `P-21` was in force at 14:30 |
| `base.csv:17` | asistente-catalogo | | one identity | In the database, `fichas` is the agent’s. That source doesn’t say at whose request |
| `flujos.csv:22` | puesto-1 | | one identity | `D1` ends at 21:00, ten minutes later |
| `flujos.csv:24` | none | | no identity | It falls between `D1` and `D2` |
| `ingresos.log:115` | rocio-vera | | one identity | At 12:41 it hadn’t changed owner yet. The line also brings an address, but it’s the account that acted |
| `ingresos.log:119` | tomas-luna | | one identity | Exactly 13:00:00 already belongs to the second period |
| `flujos.csv:42` | bibliobus | | one identity | `D2`. It’s the same address as in `flujos.csv:22`, with another machine |
| `agente.jsonl:44` | asistente-catalogo | mostrador (compartida) | one identity | The agent acted; what’s doubtful is who requested it |
| `base.csv:64` | none | | no identity | The account `rocio` had been closed since the day before |

Of the twelve, nine have one identity, two have none and one is doubtful.

`agente.jsonl:16` and `base.csv:17` seem to tell of the same change: the same record, five seconds apart. It’s a good suspicion, but it comes from closeness in time, not from the identity table. That’s why Irene isn’t copied into `base.csv:17`.

## 4. The join

The two complete joins:

```sql
LEFT JOIN identidades AS a
    ON a.fuente = e.fuente
    AND a.nombre = COALESCE(e.actor, e.origen)
    AND a.desde <= e.hora
    AND (a.hasta IS NULL OR e.hora < a.hasta)
LEFT JOIN identidades AS p
    ON p.fuente = e.fuente
    AND p.nombre = e.en_nombre_de
    AND p.desde <= e.hora
    AND (p.hasta IS NULL OR e.hora < p.hasta)
```

**Without completing it**, the query joins each event with all the identities in its source:

```text
filas  eventos
92     20
(1 fila)
```

**Complete**, it gives this:

```text
id                quien                   a_pedido_de             grupo
ingresos.log:19   copias                  NULL                    una identidad
ingresos.log:41   irene-paz               NULL                    una identidad
base.csv:15       irene-paz               NULL                    una identidad
ingresos.log:48   mostrador (compartida)  NULL                    dudoso
agente.jsonl:16   asistente-catalogo      irene-paz               una identidad
base.csv:17       asistente-catalogo      NULL                    una identidad
flujos.csv:22     puesto-1                NULL                    una identidad
flujos.csv:24     NULL                    NULL                    sin identidad
ingresos.log:115  rocio-vera              NULL                    una identidad
ingresos.log:119  tomas-luna              NULL                    una identidad
flujos.csv:42     bibliobus               NULL                    una identidad
agente.jsonl:44   asistente-catalogo      mostrador (compartida)  una identidad
ingresos.log:168  copias                  NULL                    una identidad
ingresos.log:169  copias                  NULL                    una identidad
base.csv:61       NULL                    NULL                    sin identidad
base.csv:64       NULL                    NULL                    sin identidad
agente.jsonl:65   asistente-catalogo      tomas-luna              una identidad
agente.jsonl:66   asistente-catalogo      NULL                    una identidad
flujos.csv:68     puesto-1                NULL                    una identidad
ingresos.log:209  mostrador (compartida)  NULL                    dudoso
(20 filas)
```

**The control count:**

```text
eventos
20
(1 fila)
filas  eventos
20     20
(1 fila)
grupo          eventos
dudoso         2
sin identidad  3
una identidad  15
(3 filas)
```

15 + 3 + 2 = 20, and there are as many rows as distinct events. When parts 2, 3 and 4 are finished, `bash check.sh` shows:

```text
Tabla: todos los nombres y los períodos coinciden con los papeles.
Predicción: los doce eventos coinciden.
Unión: cada evento sale una vez y con quien corresponde, en Amancay y en 40 bases más.
```

That is: the names and the periods agree with the papers; the twelve events match; and each event comes out once and with whom it belongs, at Amancay and in 40 more databases.

**What leads to Irene:**

```text
id               hora                  fuente    actor               a_pedido_de
ingresos.log:41  2026-12-01T12:05:10Z  ingresos  ipaz                NULL
base.csv:15      2026-12-01T13:40:00Z  base      irene               NULL
agente.jsonl:16  2026-12-01T14:30:00Z  agente    asistente-catalogo  irene-paz
(3 filas)
```

About the first two you can write that Irene’s account did it. About `agente.jsonl:16`, you can’t: the agent did it, with a permission Irene requested.

### What happens when you break it

**With `<=`**, `ingresos.log:119` comes out twice, because 13:00:00 is included in both periods:

```text
filas  eventos
21     20
(1 fila)
```

**Without `a.hasta IS NULL OR`**, everything in force is left with no identity:

```text
grupo          eventos
sin identidad  17
una identidad  3
(2 filas)
```

It’s the one that doesn’t show when you compare rows with events: they are still 20 and 20. It shows in the groups, and when you look for an event you already know.

**Without the source**, three events come out twice, because `fichas` exists in the sign-ins and in the database:

```text
filas  eventos
23     20
(1 fila)
id                veces
base.csv:17       2
ingresos.log:115  2
ingresos.log:119  2
(3 filas)
id           quien
base.csv:17  asistente-catalogo
base.csv:17  rocio-vera
(2 filas)
```

The agent did `base.csv:17`. Without that condition, Rocío appears too.

## 5. Breaking the table

**With the time not converted**, the control count gives the same as before, 20 and 20, and Rocío disappears:

```text
id                quien
ingresos.log:115  tomas-luna
ingresos.log:119  tomas-luna
(2 filas)
```

`ingresos.log:115` is from 12:41 UTC. With the change set at 10:00 UTC, it already goes to Tomás. Nothing warns you: `pisados.sql` doesn’t give any rows for `fichas` either, because the two periods moved together.

**Without the closing of Rocío’s**, `ingresos.log:119` comes out twice, and the count gives 21 rows for 20 events:

```text
id                quien
ingresos.log:115  rocio-vera
ingresos.log:119  rocio-vera
ingresos.log:119  tomas-luna
(3 filas)
```

`pisados.sql` shows the pair:

```text
fuente    nombre  una         otra
ingresos  fichas  rocio-vera  tomas-luna
(1 fila)
```

If nobody had used `fichas` after the change, the control count would have added up just the same. `pisados.sql` finds it without needing an event. With the good table, it gives no rows:

```text
fuente  nombre  una  otra
(0 filas)
```

**In two sentences, for example:** the control count finds lost or repeated events, and `pisados.sql`, periods that overlap even if there are no events. Neither of them finds a time copied wrong, a shared account left unmarked or a paper that says something false.

## 6. The bird observatory

**1. The rows.** There are four: three periods for the card and a single row for the account.

| identidad | fuente | nombre | desde | hasta |
| --- | --- | --- | --- | --- |
| delia | door | card 30 | 2026-09-21T10:00:00Z | 2026-09-21T11:00:00Z |
| ada | door | card 30 | 2026-09-21T13:00:00Z | 2026-09-21T14:30:00Z |
| bruno | door | card 30 | 2026-09-21T14:00:00Z | 2026-09-21T15:00:00Z |
| bruno (compartida) | station | `bruno` | March 2026 | |

**2. The events.**

| | Who acted | At whose request | Group | What decides it |
| --- | --- | --- | --- | --- |
| 1 | delia | | one identity | She signed from 10:00 to 11:00 |
| 2 | bruno (compartida) | | doubtful | All three use it, without writing it down |
| 3 | none | | no identity | Bruno returned it at exactly 12:00, and Ada received it at 15:00 |
| 4 | avisador | delia | one identity | `K-3` held until 13:00 |
| 5 | ada or bruno | | doubtful | The two periods overlap from 14:00 to 14:30 |
| 6 | avisador | none | one identity | Who acted is known. `K-3` had already ended |
| 7 | delia | | one identity | The account is hers alone and is in force |

**3. The control count.** One identity: 4 (1, 4, 6 and 7). No identity: 1 (3). Doubtful: 2 (2 and 5). 4 + 1 + 2 = 7.

**4. Event 5.** The join would give two rows, one with Ada and another with Bruno, and the count would stop adding up: 8 rows for 7 events. You would have to ask what time Ada returned the card and what time Bruno took it, and correct the notebook if possible. If not, it goes only once to the doubtful ones, with both names as candidates. You don’t choose the last one who signed.

**5. Event 7.** “At 16:05, the account `delia` changed count 9.” The leave doesn’t change the table: the account was still hers. It doesn’t prove it wasn’t her either, because she could have signed in anyway. It’s a reason to ask.

**6. The comment.** It’s the other way round. Several people use card 30, one at a time and signing for it, so you almost always know who had it. `bruno` carries one person’s name, and three use it without writing it down. What the label says doesn’t decide; what does is whether you can separate when each one had it.

## Reservation 52

Read this after going back to your answer, in the final submission step.

It isn’t known who deleted it: the account `rocio` had been closed since the day before. `fichas` signed in on the bus when it was already Tomás’s. Three people use `mostrador`. `10.6.1.20` belonged to `puesto-1` and later to `bibliobus`: without the time you can’t tell which. The first thing is to find out whether `rocio` was really closed.
