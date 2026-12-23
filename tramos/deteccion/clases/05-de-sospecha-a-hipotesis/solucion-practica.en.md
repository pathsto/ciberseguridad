---
original: 521cd0fd7247
---
# Solution: three suspicions and a week of logs

Your words may be different. What has to match is the result of each card, the numbers and the limits. The outputs on this page are real: they came from this lab on 23 December 2026, on macOS with Python 3.14.3.

## Part 1: which logs a technique asks for

- **Why not use malware:** with an account that works it isn’t needed, and without it people are less likely to notice the presence. The end of the first paragraph says so.
- **The second paragraph** talks about inactive accounts, such as those of people who no longer work there. Nobody uses them, so nobody is going to say “that wasn’t me”. It’s suspicion 2.
- **On Linux** it asks for process creation (`execve`, from `auditd`) and logins (`sshd` or PAM). The most similar source is `ingresos`, although it only records logins and `sudo`, not every program.
- **To adjust,** any of the three will do, with a value thought out for the library. For example, `UserContext`: Rocío uses `sudo`; another account using it is worth a look.
- **Suspicion 3:** no. The page names logins and processes. Neither says which record was read by an account that was already in.

## Part 2: the three cards

| | 1 | 2 | 3 |
| --- | --- | --- | --- |
| `actor` | `asistente-catalogo` | `pasante` | `mostrador` |
| `accion` | create, change or delete | login, successful or failed | read |
| `fuente` | `base` | `ingresos` | `base`, or `ninguna` if you already read the last column |
| `equipos` | `catalogo` | `archivos, bibliobus, catalogo, puesto-1, puesto-2` | `catalogo` |
| `desde` | `2026-11-16T00:00:00Z` | `2026-11-16T15:00:00Z` | `2026-11-16T00:00:00Z` |
| `hasta` | `2026-11-23T00:00:00Z` | `2026-11-23T00:00:00Z` | `2026-11-23T00:00:00Z` |
| `apoyaria` | A change to something the open task doesn’t name, **or** any change with no open task | A login by `pasante`, successful or failed, from Monday at 15:00 | A read of a record in `socios` (members) with no loan nearby |
| `si_no` | All the agent’s changes inside a task and on what that task names | No rows, with all the signals | Only reads with a loan nearby |
| `habitual` | A task that isn’t one of the usual ones, but was requested: ruled out with the list | That someone logged in before 15:00: ruled out with the time | That the member came to ask for a book: with the loans at that time |

If you put `agente` in 1, think again: that source records what **its program** says it did. If someone uses the account some other way, nothing is left there.

## Part 3: the first one appears

```sql
SELECT e.id, e.hora, e.accion, e.objeto, e.repite
FROM eventos AS e
LEFT JOIN tareas AS t
  ON e.objeto LIKE t.objetos AND e.hora >= t.desde AND e.hora < t.hasta
WHERE e.fuente = 'base' AND e.equipo = 'catalogo'
  AND e.actor = 'asistente-catalogo'
  AND e.hora >= '2026-11-16T00:00:00Z' AND e.hora < '2026-11-23T00:00:00Z'
  AND t.tarea IS NULL
ORDER BY e.hora;
```

```text
$ python3 consultar.py trabajo/semana.db trabajo/h1.sql
id            hora                  accion   objeto      repite
base.log:80   2026-11-18T13:21:10Z  cambiar  socios/118  NULL
base.log:82   2026-11-18T13:21:44Z  cambiar  socios/203  NULL
base.log:85   2026-11-18T13:21:44Z  cambiar  socios/203  base.log:82
base.log:83   2026-11-18T13:22:05Z  cambiar  socios/274  NULL
base.log:101  2026-11-19T02:10:33Z  cambiar  libros/651  NULL
(5 filas)
```

| Line | Answer |
| --- | --- |
| `resultado` | `aparece` |
| `senales` | `168 de 168`: seven days of 24 hours, one machine |
| `huecos` | `ninguno` |
| `encontrado` | base.log:80, base.log:82, base.log:83 and base.log:101 |
| `no_demuestra` | Who did it, whether it was on purpose, which value changed or whether there was any harm |

- **Because of what they touched:** the three records in `socios` on Wednesday. There was an open task, but it was about `libros/%`.
- **Because of the time:** `base.log:101`, on Thursday at 02:10. It’s a book, and there was no open task.
- **`base.log:85`** is the same as `base.log:82`. That’s four certain changes and one repeated line, not five.
- **Friday’s stops** don’t come out because T3 names them and was open. They’re unusual and they were requested. If you searched for “whatever isn’t a book”, you got four rows too many, and you missed the night-time one.

**Step 7.** The log `agente` has the three changes in `socios`, at the request of `irene`, and before them a read of `socios.csv`. It doesn’t have the 02:10 one, and its 48 signals for those two days are there. So:

- Wednesday’s three went through the agent’s program, during Irene’s task. That doesn’t say Irene asked for them: the task was about titles;
- the 02:10 one was made with the agent’s account and its program didn’t record it. It could have been another person or a program with that password, or the agent in an action it didn’t get to record. These logs don’t tell them apart. `base` doesn’t keep the address it was connected from either.

## Part 4: the second one does not appear

```sql
SELECT id, hora, equipo, accion, resultado
FROM eventos
WHERE fuente = 'ingresos' AND accion = 'ingreso' AND actor = 'pasante'
  AND hora >= '2026-11-16T15:00:00Z' AND hora < '2026-11-23T00:00:00Z'
ORDER BY hora;
```

```text
$ python3 consultar.py trabajo/semana.db trabajo/h2.sql
id  hora  equipo  accion  resultado
(0 filas)
```

- **Control test:** with the start at `2026-11-16T00:00:00Z` you get `ingresos.log:88`, `pasante`’s login on Monday at 13:05 on `puesto-2`. The query can recognize it. The zero rows come from the data.
- **Signals:** from Monday at 15:00 to the end of Sunday is 9 + 6 × 24 = 153 hours. Times five machines, `765 de 765`. Gaps: `ninguno`.
- **Result:** `no aparece`. In `flujos` a stretch is missing on Thursday, and here it doesn’t matter: it’s another source.
- **Was it closed?** `ingresos.log:97` shows that Rocío ran `usermod --expiredate 1 pasante` on `catalogo`: it gives the account an expiry date that has already passed. On the other four no such command can be seen. That doesn’t prove it’s still open, because it could have been closed another way. It proves that “nobody logged in” and “it’s closed” are two claims, and that the second has to be looked at on each machine.
- **`no_demuestra`:** that the account is closed; that the person didn’t log in with another account, such as `mostrador`; anything before or after those dates.

## Part 4: the third one cannot be seen

```sql
SELECT fuente, accion, COUNT(*) AS cuantas
FROM eventos
GROUP BY fuente, accion
ORDER BY fuente, accion;
```

The output is the last one in outputs B. Only `agente` has `leer`, and those are the agent’s reads. In `base` there are `crear`, `cambiar` and `borrar` (create, change and delete), and the card explains why: it doesn’t record queries that only read.

- **Result:** `no se puede ver`. `base`’s signals are `168 de 168`, and that isn’t enough: they say the log worked, not that it records reads. A thousand reads by `mostrador` would have left this same table.
- **`haria_falta`:** a log of the reads of `socios`, with account, record and time. Cost: many rows a day, and one more place that tells who looked up which member, and that also has to be protected. Since `mostrador` is a shared account, not even that would tell which person it was.

**For Rocío**, an example:

1. It appears. With the agent’s account, three members’ records were changed on Wednesday 18, from 13:21:10 to 13:22:05, during a task that was about books, and one book on Thursday 19 at 02:10, with no open task. We don’t know who or why.
2. No login or attempt with `pasante` appears on the five machines, between Monday 16 at 15:00 and the end of Sunday 22 (UTC). On four machines we still have to look at whether the account is closed.
3. It cannot be seen. The database doesn’t keep who reads. If we need to know from now on, we have to start recording it.

## Part 5: round 1

Your round may be a different one; `check.sh` reviews it. This is the one in outputs C.

```sql
SELECT e.id, e.hora, e.objeto
FROM eventos AS e
LEFT JOIN destinos AS d ON d.destino = e.objeto
WHERE e.fuente = 'flujos' AND e.accion = 'conexión'
  AND e.hora >= '2026-11-23T00:00:00Z' AND e.hora < '2026-11-30T00:00:00Z'
  AND d.destino IS NULL
ORDER BY e.hora;
```

- **`actor`:** `no se anota` (not recorded). `flujos` doesn’t keep the account.
- **Found:** `nada`. The four destinations with connections are on the list.
- **Signals:** `163 de 168`. **Gap:** `2026-11-27T05:00:00Z a 2026-11-27T10:00:00Z`.
- **Result:** `no aparece`, with the gap declared. `no se puede ver` doesn’t fit: `flujos` records connections, and the 163 hours with a log do answer. Without the gap, `no aparece` isn’t valid either.
- **For Rocío:** “In `flujos`, from Monday 23 to Sunday 29 (UTC), no connection outside the list appears. For Friday 27, from 05:00 to 10:00, there is no log and it can’t be known”.
- **`no_demuestra`:** which machine made each connection, because the source doesn’t record it, or that what was sent to a known destination is what it should be.

In those five hours the copies, which go out every hour, can’t be seen either. That doesn’t mean they weren’t made.

If in your round something appears and there’s also a gap, the result is `aparece`, and the gap is declared all the same: there may have been more during that time.

## “To complete”, from the second reading

**Control test:** the same query with the start before 20 July, for example 1 July. The movement on the 20th has to come out. If it doesn’t, the query may be failing or July’s log may be missing: you look into which of the two it is before going on.

**The complete answer:** “No movement by the account `omar` appears in the `control` log of `cupula`, between 3 August at 00:00 and 10 August at 00:00 (UTC, not including that last time), with 168 signals out of 168”.
