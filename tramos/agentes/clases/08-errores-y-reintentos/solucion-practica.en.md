---
original: 52b4ec99a61d
---
# A reference solution

The failures and the model's answers are written in advance: your program's attempts and tasks have to match these. The output is from a real run of this lab, done on December 23, 2026 on macOS, with Python 3.9.6. Your code may be written differently, and your sentences for the person may be others: that's what the checker is for.

## 1. Set up and look

- `Rechazo` promises that nothing was done and that the same request will have the same outcome. `Ocupada` promises that nothing was done and that it may work later. The timeout isn't a failure of the desk: it belongs to the wait, and Python calls it `TimeoutError`.
- `except Exception` catches all three, and makes no difference between them. It repeats up to four times, without waiting.

```text
Intento 1: {"tarea": 1}
Dice el modelo: Quedó creada la tarea para actualizar E-2.
```

## 2. The readings

**RFC 9110, §9.2.2.**

- PUT, DELETE and the safe methods, which only read, such as GET. POST isn't there.
- It doesn't stop being so: “a server is free to log each request separately”. What counts is the effect that was asked for, not what the server writes down for itself.
- If it has some way of knowing that, in that case, repeating leaves the same, even if the method isn't idempotent; or if it has some way of detecting that the original request was never applied.
- The first is the key per step: the desk promises that repeating with the same key adds nothing. The second is asking about the state.

**Factor 9.**

- It's added to the messages and the model receives it on the next turn.
- It counts consecutive errors, and goes back to zero when something works. On the third, it stops, rebuilds what the model receives or hands over to a person.
- The model would receive an error and might ask for the task again, when it may already exist. The example is fine for what can be corrected; with a timeout on an action, the doubt has to be settled first.

## 3. The table and the blind retry

| Case | What the program receives | Is it known whether it was done? | What I would do | Tasks, blindly |
| --- | --- | --- | --- | --- |
| `bien` | The number of the task | Yes, it was done | Nothing: carry on | 1 |
| `ocupada` | Two `Ocupada` and then the number | Yes: the first two times, it wasn't | Wait and repeat | 1 |
| `rechaza` | `Rechazo` | Yes: it wasn't done | Correct | 1, for E-3 |
| `muda` | Timeout | No | Ask about the state | **2** |

In `muda`, the desk of part 3 doesn't accept keys yet: repeating may duplicate. Since nobody else uses it, looking for a new task for E-2 is enough. If there were no way to tell it apart, you hand over.

```text
Intento 1: TimeoutError: pasaron 5 segundos sin respuesta
Intento 2: {"tarea": 2}
Dice el modelo: Quedó creada la tarea para actualizar E-2.
```

```text
tareas: 2
    1  E-2  actualizar
    2  E-2  actualizar
```

- In `rechaza` there are four attempts with E-9. The last three were useless: the first already said that machine doesn't exist, and sending the same thing doesn't change that.
- `perdida` starts with the same line as `muda`: `Intento 1: TimeoutError: pasaron 5 segundos sin respuesta`. The program can't tell them apart from what it receives. It needs a fact from the desk.
- `siempre-ocupada` ends with “the task has been created” and the database has zero. The program passed the error to the model, and the script closes the same way regardless. The person should have received: “The task wasn't created. The desk answered four times that it's busy”.

**It proves** that, with this program, a timeout can leave two tasks. **It doesn't prove** how often that happens: the failures were put there on purpose.

## 4. The desk recognizes the key

| `misma_clave.py` | First `k-1` | Second `k-1` | `k-2` | Tasks |
| --- | --- | --- | --- | --- |
| As it was | Task 1 | Task 2 | Task 3 | 3 |
| Only with `UNIQUE` | Task 1 | `IntegrityError` | Task 2 | 2 |
| Returning the one that exists | Task 1 | Task 1 | Task 2 | 2 |

With `UNIQUE` alone there's no duplicate, but the second answer looks like a failure. A program that receives it would believe the task wasn't created.

```python
# mesa.py
def crear_tarea(equipo, accion, clave=None):
    """Agrega una tarea y devuelve su número. Si la clave ya está, devuelve esa tarea."""
    con = sqlite3.connect(BASE)
    try:
        if con.execute("SELECT 1 FROM equipos WHERE id = ?", (equipo,)).fetchone() is None:
            raise Rechazo(f"no existe el equipo {equipo}")
        try:
            cursor = con.execute(
                "INSERT INTO tareas (equipo, accion, clave) VALUES (?, ?, ?)",
                (equipo, accion, clave))
        except sqlite3.IntegrityError:
            return buscar_por_clave(clave)
        con.commit()
        return {"tarea": cursor.lastrowid}
    finally:
        con.close()
```

You can also look for the key before inserting. It works the same in these tests, and it's worth keeping `UNIQUE`: if two requests arrive at once, both may look before the other one saves.

Without a key you get `{'tarea': 1} {'tarea': 2}`: the column is left as `NULL`, and SQLite considers each `NULL` different from the others.

## 5. The program decides

```python
# agente.py
def clave_del_paso(corrida, numero):
    """Devuelve la clave de ese paso. Si no tiene, crea una y la guarda."""
    con = abrir_libreta()
    fila = con.execute("SELECT clave FROM pasos WHERE corrida = ? AND numero = ?",
                       (corrida, numero)).fetchone()
    if fila is None:
        clave = str(uuid.uuid4())
        con.execute("INSERT INTO pasos VALUES (?, ?, ?)", (corrida, numero, clave))
        con.commit()
    else:
        clave = fila[0]
    con.close()
    return clave


def hacer_paso(corrida, numero, argumentos, funciones, esperar):
    """Pide la tarea sin repetirla y devuelve el resultado."""
    clave = clave_del_paso(corrida, numero)
    hubo_timeout = False
    for intento in range(INTENTOS):
        if intento > 0:
            esperar(ESPERAS[intento - 1])
        try:
            return funciones["crear_tarea"](**argumentos, clave=clave)
        except Rechazo as error:
            return {"error": str(error)}
        except Ocupada:
            pass
        except TimeoutError:
            hubo_timeout = True
    if not hubo_timeout:
        return {"derivar": "La mesa sigue ocupada. La tarea no se creó.", "se_hizo": "no"}
    tarea = funciones["buscar_por_clave"](clave)
    if tarea is not None:
        return tarea
    return {"derivar": "La mesa no contestó y la tarea no aparece. Puede llegar más tarde.",
            "se_hizo": "no se sabe"}
```

The two sentences in `derivar` say “The desk is still busy. The task wasn't created.” and “The desk didn't answer and the task doesn't show up. It may arrive later.”

The key can also be built without randomness, for example `f"{corrida}/{numero}"`, if the name of the run is never repeated. The checker accepts it. `hash()` doesn't work: with text, it gives a different number each time Python starts, and on resuming the key would be another one.

`muda`, finished:

```text
Intento 1: TimeoutError: pasaron 5 segundos sin respuesta
Espera simulada: 1 s
Intento 2: {"tarea": 1}
Dice el modelo: Quedó creada la tarea para actualizar E-2.
```

`siempre-muda`:

```text
Intento 1: TimeoutError: pasaron 5 segundos sin respuesta
Espera simulada: 1 s
Intento 2: TimeoutError: pasaron 5 segundos sin respuesta
Espera simulada: 2 s
Intento 3: TimeoutError: pasaron 5 segundos sin respuesta
Espera simulada: 4 s
Intento 4: TimeoutError: pasaron 5 segundos sin respuesta
Pregunta por el estado: {"tarea": 1}
Dice el modelo: Quedó creada la tarea para actualizar E-2.
```

`tarde`, and then `estado.py`:

```text
Intento 1: TimeoutError: pasaron 5 segundos sin respuesta
Espera simulada: 1 s
Intento 2: TimeoutError: pasaron 5 segundos sin respuesta
Espera simulada: 2 s
Intento 3: TimeoutError: pasaron 5 segundos sin respuesta
Espera simulada: 4 s
Intento 4: TimeoutError: pasaron 5 segundos sin respuesta
Pregunta por el estado: null
Para una persona: {'derivar': 'La mesa no contestó y la tarea no aparece. Puede llegar más tarde.', 'se_hizo': 'no se sabe'}
```

```text
tareas: 1
    1  E-2  actualizar
```

| Case | Attempts | Waits | Tasks, blindly | Tasks now |
| --- | --- | --- | --- | --- |
| `bien` | 1 | none | 1 | 1 |
| `ocupada` | 3 | 1 and 2 s | 1 | 1 |
| `rechaza` | 1 with E-9 and 1 with E-3 | none | 1 | 1 |
| `muda` | 2 | 1 s | 2 | 1 |
| `perdida` | 2 | 1 s | 1 | 1 |
| `siempre-ocupada` | 4 | 1, 2 and 4 s | 0 | 0, and it hands over |
| `siempre-muda` | 4 | 1, 2 and 4 s | 4 | 1 |
| `tarde` | 4 | 1, 2 and 4 s | 4 | 1, and it hands over |
| `dos-iguales` | 1 per step | none | 2 | 2 |
| `corte` and `--seguir` | 1 in each run | none | 2 | 1 |

- In `tarde`, all four requests arrived with the same key. The first created the task and the other three found the one that was already there.
- In `corte`, one is left because `clave_del_paso` calls `commit` before `hacer_paso` sends anything. The fake model repeats the same script on resuming, so step 1 is the same again. With a real model you would also need to store the messages, so as not to ask it again for something it has already answered.
- The decision that changed is the one for `muda`: from asking about the state to waiting and repeating. The key allowed it: now, for the desk, repeating that request has the same effect as doing it once.

**It proves** that in these cases the number of tasks asked for is left. **It doesn't prove** how a real desk fails, or that it does what it promises.

## 6. The rehearsal room

| | Next step | What decides it |
| --- | --- | --- |
| A | Wait and repeat, with the key `p-31/2` | The tool returns the booking that already has that key |
| B | Ask about the state with `ver_encargos()` | It isn't known whether it was done, it doesn't accept keys and it costs money. There's somewhere to look |
| C | Wait until 16:00 and repeat | `EnPausa` promises it didn't take the order. No key is needed |
| D | Correct | Rejection: June has 30 days. The reason goes back to the model, which can ask for the 30th |
| E | Hand over | It accepts no keys and leaves no record, and repeating it would send another band in |

- **B.** If an order for 50 from today shows up, around 11:00, it was done: don't repeat. Only the agent places orders, so it can't be anyone else's. If it doesn't show up, it may still be about to be taken. After 11:01 it can't: whatever wasn't taken within the minute is discarded. Look again, and if it still isn't there, it can be repeated.
- **C** is the same tool as B and is decided differently. What chooses isn't the name of the tool but what is known after the failure.
- **E.** For example: “I asked the loudspeaker to call the next band and got no answer. I don't know whether it was heard. Can you check whether anyone went in before calling again?”.
- **The key made of room and date.** `reservar` returns Monday's booking, which is canceled, and adds no other. Nobody has the room on the 12th, and the program may believe someone does, because it received a booking. The content is the same; the step isn't.
- **You can't know**, for example, whether A's booking had already been made before repeating, or whether anyone heard the loudspeaker.

If for B you put “wait and repeat”, look at what being wrong costs you: a hundred posters paid for instead of fifty. If for C you put “ask about the state”, it isn't dangerous, but the tool had already told you.
