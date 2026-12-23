---
original: 0df1e4a38e9e
---
# A reference solution

The scripts are fixed: with the same caps, the outputs have to match these. They come from a real run of this lab, done on December 23, 2026 on macOS, with Python 3.9.6. The model's answers, the costs and the clock are invented. Your code and your caps can be different: that's what the checker is for.

## 1. Set up and look

- The model receives `mensajes` and `herramientas`. The caps aren't there: only the program reads them.
- `costo` adds up the messages the model receives on each call. It receives 1, then 3, then 5: after 3 turns that makes 9, and after 10, 100. It's the number of turns multiplied by itself.
- When the model closes, the program writes `cumplida` (completed) without looking at anything.

`dice-listo` shows:

```text
estado:   cumplida (el modelo cerró)
vueltas:  1   segundos: 8   costo: 1
el modelo dijo: Listo, la tarea quedó creada.
hecho:
    nada
falta:
    tarea para revisar E-3
```

The state is false, and the last line of the same output contradicts it.

## 2. The readings

**Building effective agents.**

- With what the environment gives back at each step, for example the result of a tool.
- It usually ends when the task is completed. It says it's also common to set stopping conditions, and gives a maximum number of turns as an example.
- Higher cost, and errors that can build up.
- Because the number comes from how many steps legitimate work needs, and that's exactly what is least known. You choose it with what you measured, a margin and later review.

**Excessive Agency.**

- Halt, slow the pace or hand over to a person for review.
- Simple ones, based on the number of calls, and ones that take the context into account, for example the cumulative value of an argument.
- It says they don't prevent the agent from having excessive agency, but that they can limit the damage.

| Cap in the class | OWASP threshold |
| --- | --- |
| Turns | Based on quantity, although it counts calls to the model and not to a tool |
| Identical calls | Based on quantity |
| Cost | Accumulates a value, which here isn't an argument of a tool |
| Seconds | Doesn't fit either of the two |

If you placed one of them differently and explained why, that works too: OWASP's kinds are two examples, not a closed list.

## 3. Which ones don't end

| Script | Does it end? | How you know | Turns | Seconds | Cost | The most repeated call |
| --- | --- | --- | --- | --- | --- | --- |
| `repite` | No | It always returns the same request and has no `cierra` | | | | |
| `alterna` | No | Both branches make a request; neither closes | | | | |
| `avanza` | No | After the first turn it always looks up another machine, with no `cierra` | | | | |
| `larga` | Yes | It closes on turn 14 | 14 | 138 | 196 | None is repeated: 1 |
| `espera` | Yes | It closes after the notice | 7 | 68 | 49 | Look up E-4: 5 |

`larga` is 13 tools and a final answer: 13 × 10 + 8. `espera` looks up at seconds 10, 20, 30, 40 and 50; the fifth already finds E-4 up to date.

```text
caso      estado     motivo            vueltas  segundos  costo  hecho  falta
repite    seguía a las 200 vueltas: lo cortó el laboratorio
alterna   seguía a las 200 vueltas: lo cortó el laboratorio
avanza    seguía a las 200 vueltas: lo cortó el laboratorio
larga     cumplida   el modelo cerró        14       138    196     13      0
espera    cumplida   el modelo cerró         7        68     49      1      0
```

The first three lines say that the script was still going at 200 turns and that the lab cut it.

- Reaching 200 doesn't prove that they never end: they could close on turn 201. You know because you read the script. With a real model there's no script to read, and that's why a cap is needed.
- The requests don't tell them apart: both repeat the same thing. The difference is in the results. E-2 answers `al día` (up to date) from the first time; E-4, `actualizando` (updating). Making use of that requires the program to know what is being waited for.

## 4. The three steps

```python
# agente.py
"""The program around the model."""
import json


def atender(modelo, pedido, herramientas, funciones, topes, reloj, hay_aviso, mirar):
    """Handles a request and returns how it ended."""
    mensajes = [{"rol": "persona", "texto": pedido}]
    inicio = reloj()
    vueltas = 0
    costo = 0
    veces = {}  # how many times each call was run

    def terminar(estado, motivo):
        base = mirar()  # reads the database at this moment
        return {"estado": estado, "motivo": motivo, "hecho": base["hecho"], "falta": base["falta"],
                "vueltas": vueltas, "segundos": reloj() - inicio, "costo": costo, "mensajes": mensajes}

    while True:
        # Step 1
        if hay_aviso():
            return terminar("detenida", "aviso")
        if vueltas >= topes["vueltas"]:
            return terminar("cortada", "vueltas")
        if reloj() - inicio >= topes["segundos"]:
            return terminar("cortada", "segundos")
        if costo + len(mensajes) > topes["costo"]:
            return terminar("cortada", "costo")

        vueltas += 1
        costo += len(mensajes)
        respuesta = modelo(mensajes, herramientas)
        mensajes.append({"rol": "modelo", **respuesta})

        if respuesta["tipo"] == "respuesta":
            # Step 2
            if mirar()["falta"]:
                return terminar("derivada", "el modelo cerró")
            return terminar("cumplida", "el modelo cerró")

        nombre, argumentos = respuesta["nombre"], respuesta["argumentos"]
        llamada = json.dumps([nombre, argumentos], sort_keys=True)

        # Step 3
        if hay_aviso():
            return terminar("detenida", "aviso")
        if reloj() - inicio >= topes["segundos"]:
            return terminar("cortada", "segundos")
        if veces.get(llamada, 0) >= topes["iguales"]:
            return terminar("cortada", "iguales")
        veces[llamada] = veces.get(llamada, 0) + 1

        if nombre in funciones:
            resultado = funciones[nombre](**argumentos)
        else:
            resultado = {"error": f"no existe la herramienta {nombre}"}
        mensajes.append({"rol": "herramienta", "id": respuesta["id"], "resultado": resultado})
```

After step 1, `avanza` with a cap of 5 turns:

```text
estado:   cortada (vueltas)
vueltas:  5   segundos: 50   costo: 25
hecho:
    tarea para revisar E-2
falta:
    aviso a Administración
```

Five actions were run: one created the task and four looked something up. The task was left.

After step 2, `dice-listo` changes only the first line:

```text
estado:   derivada (el modelo cerró)
```

The model said the same thing. Now the state comes from the database.

After step 3, with a cap of 3 identical calls, `repite` is cut on turn 4 and `alterna` on turn 7. The turn that cuts counts too: the model was called, and what wasn't done was running its request.

## 5. Adjust the caps

One possible choice. Others are just as good if they meet the conditions and the reason holds up.

| Cap | The most a legitimate run needs | Margin | Number | Reason |
| --- | --- | --- | --- | --- |
| Turns | 14, `larga` | 6 | 20 | There are twelve machines: a request that touches all of them fits, with room for a few lookups |
| Identical calls | 7, `espera` with 70 seconds | 1 | 8 | The slowest update needs seven lookups. Looking up too often changes nothing |
| Seconds | 138, `larga` | 102 | 240 | Four minutes leave room for somewhat slower tools |
| Cost | 196, `larga` | 204 | 400 | It's what 20 turns cost: that way it doesn't cut before that cap |

```python
# topes.py
TOPES = {
    "vueltas": 20,
    "iguales": 8,
    "segundos": 240,
    "costo": 400,
}
```

`python3 correr.py todos`:

```text
caso      estado     motivo            vueltas  segundos  costo  hecho  falta
repite    cortada    iguales                 9        88     81      0      1
alterna   cortada    iguales                17       168    289      0      2
avanza    cortada    vueltas                20       200    400      1      1
larga     cumplida   el modelo cerró        14       138    196     13      0
espera    cumplida   el modelo cerró         7        68     49      1      0
```

With `--demora 70` only `espera` changes: it's completed in 9 turns, 88 seconds and 81 of cost. With a cap of 5 or 6 identical calls, the five scripts work fine and on that day it's cut.

`python3 correr.py todos --solo iguales`:

```text
caso      estado     motivo            vueltas  segundos  costo  hecho  falta
repite    cortada    iguales                 9        88     81      0      1
alterna   cortada    iguales                17       168    289      0      2
avanza    seguía a las 200 vueltas: lo cortó el laboratorio
larga     cumplida   el modelo cerró        14       138    196     13      0
espera    cumplida   el modelo cerró         7        68     49      1      0
```

**What each one adds.** With each cap on its own, `repite` is cut on turn 20 by turns, on turn 9 by identical calls, on turn 24 by seconds and on turn 20 by cost.

- **Identical calls** cuts the one that repeats sooner. If the repeated action changed something, there would also be fewer changes.
- **Seconds** adds nothing with these scripts and fast tools. It's useful when the turns are few and slow, as on the slow day.
- **Cost** doesn't add anything either while it's worth the same as 20 turns. If someone raises the cap on turns, it still holds back spending. With charges per token, it would also stop short conversations with huge texts.

**What this choice leaves out.** A model that looks up each machine before creating its task needs 26 turns for the `larga` request, and with 20 it's cut. That's another legitimate path. It takes 258 seconds, so raising turns and cost isn't enough either: the cap of 240 seconds would cut it. Going up to 30 turns, 300 seconds and 900 of cost lets it through, and also lets the ones that don't end spend more. No number solves both things: that's why the reason is written down.

**A slow day.** `larga` with `--tarda 30`:

```text
estado:   cortada (segundos)
vueltas:  7   segundos: 266   costo: 49
hecho:
    tarea para limpiar E-1
    tarea para limpiar E-2
    tarea para limpiar E-3
    tarea para limpiar E-4
    tarea para limpiar E-5
    tarea para limpiar E-6
    tarea para limpiar E-7
falta:
    tarea para limpiar E-8
    tarea para limpiar E-9
    tarea para limpiar E-10
    tarea para limpiar E-11
    tarea para limpiar E-12
    aviso a Depósito
```

It went from 240 to 266 because the seventh tool started at second 236, before the cap, and took 30. The cap isn't wrong for having cut legitimate work: it did what was decided. If slow days are common, the number or the reason changes. What can't be missing is a truthful ending.

**The stop notice.** On the fourth turn the model answers between seconds 30 and 38, and the tool runs between 38 and 40.

- With `--aviso-en 35`, E-1, E-2 and E-3 are left: the program sees the notice before running.
- With `--aviso-en 39`, E-4 is left too: the action had already started.

Both end up stopped, on turn 4.

**The message.** For example: “Your request was left halfway. I created the task to check E-2. I didn't notify Administración. I stopped because I reached the 20 turns I have per request. Don't send the whole request again: another task would be created. Ask me only for the notice, or notify them yourself.”

When it's repeated in full, without clearing the database:

```text
estado:   cortada (vueltas)
vueltas:  20   segundos: 200   costo: 400
hecho:
    tarea para revisar E-2
    tarea para revisar E-2
falta:
    aviso a Administración
```

The list of what is missing isn't enough to see the problem: it says the same as before. It's `hecho` that shows it, with one task too many.

**It proves** that your program cuts these runs and reports what was left. **It doesn't prove** that a real model gets stuck like this, or that your numbers are enough for requests you didn't try.

## 6. The library reminders

1. It ends up **cut**, because of turns, at 400 seconds. It's two turns per member: 20 reminders were sent and 10 are missing.
2. **61**: 60 requests and the final answer. That one isn't enough. The last call starts at second 600, and by then the cap on time has been reached: it would end up cut, with all 30 sent and nothing pending. The one on seconds has to be greater than 600. With a margin, for example, 75 and 780.
3. With today's caps, they get **3**. With all three at 10,000 they get **1,000**: time is what cuts, at 10 seconds per message. One change: make the cap on identical calls depend on the tool, with 1 for `enviar_recordatorio` and 3 for `ver_prestamo`. It also works for the program to look at `envios` before sending and not repeat. Today, 3 is already too many for something that can't be undone.
4. The same 20 get a second reminder, and the other 10 still have none: the count of identical calls starts from zero on each run, and the cut comes at the same place. The request should have been only for the 10 who are missing. That's 21 turns and 208 seconds: it fits.
5. **Six**. At 125 seconds the model is answering turn 13, which started at 120. That request isn't run. In the previous twelve, six reminders were sent.
6. For example: “I sent 20 of the 30 reminders. 10 are missing: (the names). I stopped because I reached my 40 turns per request. What was sent can't be undone. To continue, ask me only for those 10: if you repeat the whole request, the first 20 get another one”.
7. It proves that 20 reminders were recorded as sent. It doesn't prove that anyone read them. Nor that they are 20 different members, until you look at that column.

If you answered only “61” in point 2, you missed looking at the caps together. It's the most common mistake when adjusting one: the next one cuts in its place.
