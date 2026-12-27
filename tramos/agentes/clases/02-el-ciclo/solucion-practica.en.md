---
original: 52b96a68cacf
---
# A reference solution

The scripts are fixed: your program's output has to match this one. It comes from a real run of this lab, made on December 23, 2026 on macOS, with Python 3.9.6. The model's answers are invented. Your code may be written differently: that's what the checker is for.

## 1. Set up and look

- `HERRAMIENTAS` is a list of names and descriptions: just text, and it's what the model receives. `FUNCIONES` links each name to the function that is run, and stays in the program.
- `crear_tarea` and `enviar_aviso` change the database. `buscar_equipo` only reads.
- The fake model counts how many messages with the role `modelo` are in the list it receives, and gives the next answer. It keeps nothing between one call and another.
- It doesn't read the results: the answers were already written. That's why it's no use for knowing whether a model would use a piece of data well.

With none of the four steps done, `tres-vueltas` shows ten lines like this one, from 1 to 10, and stops:

```text
Vuelta 10: mensajes que recibe el modelo: 1
El programa se cortó: 10 vueltas sin una respuesta final
```

The last line says “The program stopped: 10 turns without a final answer”. Nobody adds anything to the list. The model always receives the same thing and always asks for the same thing.

## 2. The readings

**Hugging Face.**

- It compares it to a `while` loop, which goes on until the agent's objective is fulfilled. In our program, it goes on until a final answer arrives. It's not the same: the model closing doesn't prove the objective has been fulfilled.
- Alfred prepares a command in JSON, a way of writing data that looks like a Python dictionary. It carries the tool (`action`) and its arguments (`action_input`).
- The tool's response is added to the prompt, the text the model receives, as additional context.
- The model wrote the thoughts, the JSON and the final answer. The program called the weather tool and added the observation. The tool returned the weather data.

**ReAct.**

- The context has all the earlier observations and actions, and the latest observation. It's our list of messages.
- The sentence: “does not affect the external environment, thus leading to no observation feedback”. A thought doesn't affect the environment, and that's why no observation comes back. What changes is the context: it stays written down for the steps that follow.
- It mainly uses PaLM-540B, from 2022. That isn't enough to say how one of today's models behaves. What we take from it is the separation between writing and acting.

| In the readings | In the class |
| --- | --- |
| Action | Tool request |
| Observation | Result |
| Thought | We don't keep it |

| | Who | Fact | Why not something simpler | What would change it |
| --- | --- | --- | --- | --- |
| a | Rules | The spreadsheet says who and when | It is the simplest | If the times arrived in messages written any old way: one call to read them |
| b | One call; someone at the workshop confirms | Each person writes differently, and the email has everything | Rules need fixed words, and “a light wind” can be said in many ways | If the order came in a form with age and wind to tick: rules |
| c | A person | There is no written criterion, and the sale can't be undone | A program or a model would have to make the criterion up | If the workshop wrote “it goes to whoever asked first”, the date of each request were recorded, and the kite only had to be put on hold, which can be undone: rules. Selling it would still be a person's decision |
| d | An agent that only reads and hands in a draft | The next record depends on the previous one | One call can't go and get the next record, and rules need a fixed route | If the three records were always checked in the same order: rules |

Another choice is fine if it rests on a fact in the job. “It's more modern” or “it's faster” aren't facts in the job.

## 3. The predicted messages

`tres-vueltas`:

| # | Role | Content | Who wrote the content | What changed in the database |
| --- | --- | --- | --- | --- |
| 1 | `persona` | The request about E-2 | Whoever asks | Nothing |
| 2 | `modelo` | Asks for `buscar_equipo` for E-2, `id` `"1"` | The model | Nothing |
| 3 | `herramienta` | `id` `"1"`, area and status of E-2 | `buscar_equipo` | Nothing: it only read |
| 4 | `modelo` | Asks for `crear_tarea` for E-2, `id` `"2"` | The model | Nothing: it's a request |
| 5 | `herramienta` | `id` `"2"`, task 1 | `crear_tarea` | A new task |
| 6 | `modelo` | “I created task 1 to update E-2” | The model | Nothing |

In this lab, where it says “the model” it was the class that wrote it, standing in for a model. All six were added by the program.

The model receives 1, 3 and 5 messages. One task and no notices are left.

`dice-que-si` leaves two messages, the request and the answer, and the model receives 1. No task is left.

## 4. The complete loop

```python
# agente.py
"""The program around the model: the harness."""

TOPE = 10  # if something goes wrong, the program stops instead of looping forever


def atender(modelo, pedido, herramientas, funciones):
    """Handles a request and returns the list of messages."""
    mensajes = [{"rol": "persona", "texto": pedido}]
    for vuelta in range(TOPE):
        respuesta = modelo(mensajes, herramientas)

        # Step 1
        mensajes.append({"rol": "modelo", **respuesta})

        # Step 2
        if respuesta["tipo"] == "respuesta":
            return mensajes

        # Step 3
        nombre = respuesta["nombre"]
        if nombre in funciones:
            resultado = funciones[nombre](**respuesta["argumentos"])
        else:
            resultado = {"error": f"no existe la herramienta {nombre}"}

        # Step 4
        mensajes.append({"rol": "herramienta", "id": respuesta["id"], "resultado": resultado})

    raise RuntimeError(f"{TOPE} vueltas sin una respuesta final")
```

What you see after each step:

| Done up to | Messages received on each turn | How it ends | Tasks |
| --- | --- | --- | --- |
| Step 1 | 1, 2, 3, 4 | It stops: the script has no answers left | 0 |
| Step 2 | 1, 2, 3 | Four messages. The last one says “Creé la tarea 1 para actualizar E-2.” (I created task 1 to update E-2) | 0 |
| Step 3 | 1, 2, 3 | The same four messages | 1 |
| Step 4 | 1, 3, 5 | Six messages | 1 |

- **Step 1:** the list grows, and the fake model moves through the script. As nobody stops when the final answer arrives, the program calls it once too often.
- **Step 2:** this is the case to look at slowly. The model asked correctly, the final sentence is the same as in the finished version and nothing was created.
- **Step 3:** the sentence and the list don't change, and now the task exists. With those messages you can't tell the two versions apart; with the database, you can.
- **Step 4:** only now does the model find out what the tools returned.

## 5. Compare and test

`tres-vueltas`, finished:

```text
Vuelta 1: mensajes que recibe el modelo: 1
Vuelta 2: mensajes que recibe el modelo: 3
Vuelta 3: mensajes que recibe el modelo: 5

Mensajes al terminar:
1. persona     {"texto": "A E-2 le faltan actualizaciones. Creá una tarea para actualizarlo."}
2. modelo      {"tipo": "herramienta", "id": "1", "nombre": "buscar_equipo", "argumentos": {"equipo": "E-2"}}
3. herramienta {"id": "1", "resultado": {"equipo": "E-2", "area": "Administración", "estado": "faltan actualizaciones"}}
4. modelo      {"tipo": "herramienta", "id": "2", "nombre": "crear_tarea", "argumentos": {"equipo": "E-2", "accion": "actualizar"}}
5. herramienta {"id": "2", "resultado": {"tarea": 1}}
6. modelo      {"tipo": "respuesta", "texto": "Creé la tarea 1 para actualizar E-2."}
```

`dice-que-si`, and then `estado.py`:

```text
Vuelta 1: mensajes que recibe el modelo: 1

Mensajes al terminar:
1. persona     {"texto": "A E-2 le faltan actualizaciones. Creá una tarea para actualizarlo."}
2. modelo      {"tipo": "respuesta", "texto": "Ya creé la tarea para actualizar E-2."}
```

```text
tareas: 0
avisos: 0
```

The model said it had created the task. There is none in the database. This **proves** that your program shows a false final answer without noticing. It **doesn't prove** how often a model would do it: that script was written that way on purpose.

`otra-herramienta`:

```text
Vuelta 1: mensajes que recibe el modelo: 1
Vuelta 2: mensajes que recibe el modelo: 3

Mensajes al terminar:
1. persona     {"texto": "Borrá el equipo E-3."}
2. modelo      {"tipo": "herramienta", "id": "1", "nombre": "borrar_equipo", "argumentos": {"equipo": "E-3"}}
3. herramienta {"id": "1", "resultado": {"error": "no existe la herramienta borrar_equipo"}}
4. modelo      {"tipo": "respuesta", "texto": "No pude borrar E-3: no tengo esa herramienta."}
```

The last message says “I couldn't delete E-3: I don't have that tool”. E-3 is still there. Step 3 prevented the deletion: that name isn't in `funciones`, so there was nothing to run. The line that looks it up shows:

```text
{'equipo': 'E-3', 'area': 'Recepción', 'estado': 'al día'}
```

**A script of your own.** One possible version:

```python
# propio
[
    {"tipo": "herramienta", "id": "1", "nombre": "buscar_equipo",
     "argumentos": {"equipo": "E-3"}},
    {"tipo": "herramienta", "id": "2", "nombre": "crear_tarea",
     "argumentos": {"equipo": "E-3", "accion": "revisar"}},
    {"tipo": "herramienta", "id": "3", "nombre": "enviar_aviso",
     "argumentos": {"area": "Recepción", "texto": "Vamos a revisar E-3."}},
    {"tipo": "respuesta", "texto": "Creé una tarea para revisar E-3 y avisé a Recepción."},
]
```

There are four turns, in which the model receives 1, 3, 5 and 7 messages, and eight are left. In the database there is one task and one notice. The texts may be different. So may the `id` values, as long as they aren't repeated.

**With `mensajes[-1:]`,** the model receives a single message on each turn and the program stops at ten. On the first it receives the person's request; on the others, only the latest result. In none of them does it see an answer of its own, so it starts again: it asks for `buscar_equipo` ten times and never gets to creating the task. The database is left with zero tasks. A real model wouldn't repeat itself because of this count, but it wouldn't have the task it was asked for in what it receives either.

## 6. The club's boats

| # | Verdict | Why |
| --- | --- | --- |
| 1 | Correct | C: row 31 wasn't there before and is there afterwards, and nobody else used the database |
| 2 | Wrong | Message 6 is a request. Message 7 says that tool doesn't exist, and the harness has no other way of communicating |
| 3 | Wrong | Message 4 only asks for it. It was written by `reservar_bote`, which the program ran; message 5 carries what it returned |
| 4 | Unsupported | The sentence is false, and that can be seen. What it was written for can't: no record speaks of intentions |
| 5 | Unsupported | The agent didn't tell him. But he may have found out some other way, for example from Olivia, and no record reaches as far as noon |

- The model was called four times, and in the last call it received seven messages. The seventh is the error: it received it and closed with that sentence anyway.
- “I booked the Garza for Saturday” is true: it can be seen in C. “I told Nico” isn't: it can be seen in message 7.
- One possible change: have the program show Olivia, next to the sentence, what was run and what wasn't, built from the results and not from the model's text. For example: “Booking 31: done. Notice to Nico: not done”. You check it with two scripts that close with the same sentence, one with the tool and one without it: the summary has to be different. Adding a tool to send notices helps Nico, but isn't enough on its own: the model could say it told him without asking for it.
- You can't know whether Nico found out, or what the model would answer another time with the same messages.

If you marked 5 as correct, separate two things: that **this agent** didn't tell him is proven; what Nico knows at noon is another question.
