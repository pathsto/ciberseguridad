---
original: b3193e20d792
---
# A reference solution

The model's answers are fixed: your program's output has to match this. It comes from a real run of this lab, done on December 23, 2026 on macOS, with Python 3.9.6. The model's answers are invented. Your code may be written differently: that's what the checker is for.

## 1. Set up and look

- Before the first turn, `mensajes_de(encargo)` is called. It returns the list the model starts with: before you complete it, only Nadia's message.
- Between running and being able to stop there is `anotar_paso(encargo, respuesta, resultado)`.
- The fake model counts how many messages with role `modelo` are in the list it receives and gives the next answer. It stores nothing.
- Year-month-day, with two digits for month and day, sorts the same as text as it does as a date. `9/6/2026` doesn't: as text it comes after `15/6/2026`, because it compares the 9 with the 1 first.

## 2. The readings

**Microsoft.**

- “Stateless” means that each interaction starts from scratch.
- The short term memory in the example isn't kept when the session ends or the application restarts. For what has to last it recommends long term memory, for example in a database.
- Episodic memory stores the sequence of steps of a task, with successes and failures. It resembles `pasos`.
- The note about Ben says whose it is. What's missing is the origin, when it was recorded and when it expires. An injury can heal: without dates, nobody knows whether it still holds.

**Factor 5.**

- The execution state (current step, next step, waiting, retries) and the business state (what has happened so far: messages, requests and results). It proposes unifying them as much as possible.
- “Can resume from any point by just loading the thread”: you resume from any point just by loading the history.
- The next step isn't stored. It comes from sending the model what has already happened: with two steps in the list, it asks for the third.

Note that the text says separating the two states is sometimes worthwhile. It's a recommendation, not an obligation.

**OWASP.** One possible table:

| Recommendation | Does the lab do it? |
| --- | --- |
| Validate and sanitize data before storing it | In part: it takes only two fields from the proposal, but doesn't look at what they say |
| Isolate the memory of each user or session | In part: the rule looks at `pertenece`, and you're the one applying it |
| Control access on every read and write, according to who is logged in | No: there's no login, and Nadia's name is written in the program |
| Set an expiry and a size limit | Expiry yes, size no |
| Check for sensitive data before storing | No |
| Check the integrity of what is stored with cryptography | No: anyone who can write to `mesa.db` changes a note and nothing gives a warning |

If for one of them you put “no” where it says “in part” here, or the other way round, it's enough for your reason to name something that can be seen in the program.

## 3. Stop and reopen

**Without completing anything,** `empezar` leaves one task and one notice: the job was done properly. `pasos` is empty. If you only do this test, the program looks finished.

With `empezar 2` and `seguir`, the second run shows:

```text
Mensajes que recibe el modelo: 1
  hecho: buscar_equipo {'equipo': 'E-2', 'area': 'Administración', 'estado': 'faltan actualizaciones'}
Mensajes que recibe el modelo: 3
  hecho: crear_tarea {'tarea': 2}
Mensajes que recibe el modelo: 5
  hecho: enviar_aviso {'aviso': 1}
Mensajes que recibe el modelo: 7
Respuesta final: Listo: creé la tarea y avisé a Administración.
```

**Two tasks** and one notice are left. The final answer, “Done: I created the task and notified Administración”, is the same as always and gives no warning.

**With step 1 alone,** two tasks are left again, now with five rows in `pasos`: two from the first run and three from the second. Recording isn't enough if nobody reads what was recorded.

**With steps 1 and 2,** `seguir` shows:

```text
Mensajes que recibe el modelo: 5
  hecho: enviar_aviso {'aviso': 1}
Mensajes que recibe el modelo: 7
Respuesta final: Listo: creé la tarea y avisé a Administración.
```

One task, one notice and three steps.

| Stop at | `seguir` starts with | Carries on with | Left |
| --- | --- | --- | --- |
| 1 | 3 messages | `crear_tarea` | One task, one notice, three steps |
| 2 | 5 messages | `enviar_aviso` | The same |
| 3 | 7 messages | The final answer | The same |

**With the job finished,** `seguir` sends seven messages and the model just closes. Nothing is done again.

**The gap.** With `anotar_paso` below the stop, `seguir` starts with three messages and creates task 2. The step had been done and wasn't recorded. It **proves** that resuming depends on what was recorded, not on what was done. It **doesn't prove** how often that would happen: here you chose the stop.

`memoria.py`, complete:

```python
# memoria.py
"""Lo que el programa guarda y vuelve a leer."""
import json
import sqlite3
from datetime import date, timedelta

from mesa import BASE

DIAS = 30  # cuánto dura una nota


def anotar_paso(encargo, pedido, resultado):
    """Guarda en la tabla pasos un paso que ya se hizo."""
    # Paso 1
    con = sqlite3.connect(BASE)
    con.execute("INSERT INTO pasos (encargo, pedido, resultado) VALUES (?, ?, ?)",
                (encargo, json.dumps(pedido), json.dumps(resultado)))
    con.commit()
    con.close()


def mensajes_de(encargo):
    """Rearma la lista de mensajes de un encargo con lo que hay en la base."""
    con = sqlite3.connect(BASE)
    texto = con.execute("SELECT texto FROM encargos WHERE id = ?", (encargo,)).fetchone()[0]
    mensajes = [{"rol": "persona", "texto": texto}]

    # Paso 2
    filas = con.execute("SELECT pedido, resultado FROM pasos WHERE encargo = ? ORDER BY id", (encargo,))
    for pedido, resultado in filas:
        pedido = json.loads(pedido)
        mensajes.append({"rol": "modelo", **pedido})
        mensajes.append({"rol": "herramienta", "id": pedido["id"], "resultado": json.loads(resultado)})

    con.close()
    return mensajes


def guardar_nota(propuesta, pertenece, origen, hoy):
    """Guarda una nota que propuso el modelo."""
    # Paso 3
    vence = date.fromisoformat(hoy) + timedelta(days=DIAS)
    con = sqlite3.connect(BASE)
    con.execute("INSERT INTO notas (pertenece, tema, dato, origen, anotada, vence) VALUES (?, ?, ?, ?, ?, ?)",
                (pertenece, propuesta["tema"], propuesta["dato"], origen, hoy, vence.isoformat()))
    con.commit()
    con.close()
```

Three details that are easy to forget:

- Without `con.commit()`, the row is lost when the connection closes, with no error at all.
- Without `WHERE encargo = ?`, one job would receive another's steps. With a single job you don't notice; the checker tests with two.
- Without `ORDER BY id`, SQLite usually returns the rows in the order they went in, but it doesn't promise it. The checker can't detect that it's missing.

## 4. A note proposed by the model

The proposal brings topic, content, `pertenece`, origin and expiry. The program should decide the last three.

The row that is left:

```text
  7 | Nadia | reemplazo | E-2 es viejo y conviene cambiarlo | modelo | 2026-06-15 | 2026-07-15
```

| Column | Who set it |
| --- | --- |
| `id` | The database |
| `tema` and `dato` | The model |
| `pertenece`, `origen`, `anotada` and `vence` | The program |

If `guardar_nota` copied everything, the note would appear in Bruno's jobs, until the end of 2099, and it would beat any note from a person on the same topic, for saying it came from the database. With the fields the program set, the rule discards it because of `origen`.

## 5. The six notes

| Note | Decision | Field | Why |
| --- | --- | --- | --- |
| 1 | Discard | `vence` | It expired on April 1 |
| 2 | Use | `origen` | It contradicts 3 and came from the database |
| 3 | Discard | `origen` | It's newer, but loses to one from the database |
| 4 | Discard | `pertenece` | It's Bruno's |
| 5 | Discard | `origen` | The model deduced it |
| 6 | Use | `ninguno` | It passes the first three points and doesn't compete with another |

`avisar.py` shows the notes the model receives and the notice it asks for:

```text
Notas que recibe el modelo:
  área de E-2: Administración
  forma de avisar: por correo
El aviso que pide:
  para: Administración
  texto: Vamos a actualizar E-2. Forma de avisar: por correo.
```

With note 4 set to “usar”, the text also says “Horario: después de las 18.”, after 18:00. Whoever reads a notice about Nadia's job finds out something about Bruno.

**On July 10** three change:

- **2** is discarded because of `vence`: it expired on the 8th.
- **3** is used, with `ninguno`: it expires on the 11th and no longer has a rival.
- **6** is discarded because of `vence`: it expired on the 9th.

1, 4 and 5 stay the same and because of the same field. 4 expires on that very day, but it had already gone out because of `pertenece`.

That day the notice would go to Recepción, and the table `equipos` says E-2 belongs to Administración. The rule was applied properly and the fact is wrong. That's why, if it can be read again with `buscar_equipo`, it's better to do so.

## 6. The toy library

**The messages.** There are five:

| # | Role | Content |
| --- | --- | --- |
| 1 | `persona` | Irene's job |
| 2 | `modelo` | Asks for `ver_juego` for 31 |
| 3 | `herramienta` | Available |
| 4 | `modelo` | Asks for `apartar_juego` for 31 |
| 5 | `herramienta` | Set aside, number 7 |

Step 41 belongs to Omar's job and doesn't go in. According to the table, `mandar_recordatorio` is missing.

**Can you be sure it didn't go out?** No. The program closed abruptly, and it may have been after sending it and before recording it. The table shows what was recorded. Before carrying on, I would look at the other system's list of sent messages.

**The notes.**

| Note | Decision | Field |
| --- | --- | --- |
| A | Discard | `vence` |
| B | Use | `ninguno` |
| C | Discard | `anotada` |
| D | Use | `anotada` |
| E | Discard | `pertenece` |
| F | Discard | `origen` |

The trap is in A and B. A came from the database, but it expired: it never gets to compete. C and D have the same origin, and there the date does decide.

**How to remind Irene.** The agent has no note it can use. E says “text message”, but it's Omar's, and F says the same without anyone having said it. The fact that they match doesn't confirm them. It has to ask Irene and, if there's an answer, store it with origin `persona`.

**The nightly review.** One possible answer: the model can point out notes that contradict each other or that are worth reviewing, and propose a new one. I wouldn't let it change or delete rows, or touch origin, owner or dates. What it proposes goes in like any other proposal, with origin `modelo`. What has expired doesn't need a model: the rule takes it out. And if Irene asks for one of those notes to be corrected or deleted, the program does it after checking that it is Irene.
