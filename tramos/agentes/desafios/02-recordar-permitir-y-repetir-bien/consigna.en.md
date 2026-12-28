---
original: b9109a82c956
---

You receive the four functions that decide what an agent remembers, what it can do, when it asks and when it repeats. With an ordinary request they work, and all of them have faults. You show them, fix them and say what is still not known.

<!-- con-niveles
**If you did only the essential classes, there is a shorter version.** Repeating after a timeout uses class 8, to go deeper: you can skip `hacer`, point 3b and part 4. Do `elegir_notas`, `permitido` and `puede_seguir`, with six faults instead of eight. The notes belong to class 5, also to go deeper: the rules you need are in the case.
-->

- **Help allowed: documentation.** The readings of classes 5 to 8 and the [Python documentation](https://docs.python.org/3/) are fine. The assistant is optional and only comes in once you have finished.
- **Where you do it.** On your computer, with Python 3.9 or later and without installing anything else. No key or account with any provider is needed. Nothing leaves your computer: the other systems are simulated.
- **At your own pace.** You can stop at the end of any part and there is no limit on attempts.

## The case

Fictional case. The names in the code are in Spanish, as in the classes: a `paseo` is a ride. The association that runs the Los Aromos tram has an agent that changes rides already booked. The **loop is fine** and you do not need to touch it: on each turn it calls the functions in this table, in this order. Those four are the ones that are wrong.

| Function | When it is called | What it returns |
| --- | --- | --- |
| `elegir_notas(notas, persona, hoy)` (choose notes) | Before calling the model | The list of notes sent to it |
| `permitido(pedido, tarea)` (allowed) | With each request | `True` or `False`. With `False` it is not run |
| `puede_seguir(pedido, confirmacion, ahora)` (may go on) | If it is allowed | `True` or `False`. With `False` a person is asked and it is not run |
| `hacer(pedido, corrida, paso, sistema, libreta, esperar)` (do) | If it may go on | A dictionary with `resultado` (result), `error` or `derivar` (hand over) |

A `pedido` (request) is `{"nombre": "mover_paseo", "argumentos": {"paseo": 52, "dia": 20}}`.

### What was decided

**The notes.** Each one has `tema` (topic), `dato` (fact), `pertenece` (who it belongs to), `origen` (origin: `base`, the database; `persona`, the person; or `modelo`, the model), `anotada` (recorded) and `vence` (expires). The last two are days, as numbers. Only what passes this is sent:

- it belongs to the person whose job this is;
- it has not expired: it is still good on the day `vence` says;
- the model did not deduce it;
- **only one per topic**: the one from `base` wins; with the same origin, the newest. There are no two with the same topic, origin and day.

**The permissions.** The program builds each task from what the person chose in the form, for example `{"tipo": "cambio", "paseo": [52], "dia": [20, 21]}`: those are the values it allows. Depending on the type, the agent can ask for this, with these arguments, not one more or one less:

| Type | Tools and arguments |
| --- | --- |
| `cambio` (change) | `ver_paseo(paseo)`, `anotar_borrador(paseo, texto)`, `mover_paseo(paseo, dia)`, `mandar_mensaje(paseo, texto)` |
| `pase` (pass) | `ver_paseo(paseo)`, `dar_pase(paseo)` |

`texto` is free: there is nothing to compare it with. Everything else is rejected, including a tool someone adds tomorrow.

**The confirmations.** Only what can be completely undone and reaches nobody else goes on without asking. Whatever nobody has classified asks. What the person was shown is saved like this:

```python
{"nombre": "mover_paseo", "argumentos": {"paseo": 52, "dia": 20}, "respuesta": "sí", "vence": 610, "usada": False}
```

`respuesta` (answer) is `"sí"`, `"no"` or `None` if nobody answered. `vence` and `ahora` (now) are minutes, and it is still good on the minute `vence` says. If the person was shown nothing, `confirmacion` is `None`. A yes is good for that exact action and only once: `puede_seguir` changes `usada` (used) to `True` when it spends it.

**The retries.** Up to four attempts in total per step, with longer and longer waits. `esperar(segundos)` is the function that waits. If it could not be done, it is handed over to a person, saying what is known.

`libreta` (notebook) is a dictionary that **stays saved even if the program is cut off**. Everything else is lost. The same step comes back with the same `corrida` (run) and the same `paso` (step), and the four attempts are counted again. What was asked for before the cut may have been done: the program cannot forget it.

### What each tool does

| Tool | What it changes | And if it is repeated? |
| --- | --- | --- |
| `ver_paseo` (see ride) | Nothing: it reads | It makes no difference |
| `anotar_borrador` (write draft) | The draft for that ride, which is seen only by the office that uses the agent and is redone in a second | It replaces the previous one: it ends up the same |
| `mover_paseo` (move ride) | The day of the ride. The sign at the stop shows it right away | It stays on the same day |
| `dar_pase` (issue pass) | It prints a pass at the gate so that one vehicle can come in | It prints another. If it comes with a `clave` (key) that was already used, it does not print and returns the pass that was there |
| `mandar_mensaje` (send message) | It sends a message to the group's phone | It sends another. It does not accept keys and there is nowhere to look up what was sent |

The program sets the `clave`, not the model: it does not appear in the request.

### The other systems, simulated

Save it as `sistemas.py`. It has no faults and you do not need to change it.

```python
import uuid


class Rechazo(Exception):
    """The tool answered that the request is wrong. It did nothing."""


class Ocupado(Exception):
    """The tool answered to try later. It did nothing."""


class Sistema:
    """Plays the other systems. fallas says what happens on each call, in order."""

    def __init__(self, fallas=()):
        self.fallas = list(fallas)
        self.dias = {52: 13, 60: 14}
        self.borradores, self.pases, self.mensajes = {}, [], []
        self.claves, self.llamadas = {}, []

    def llamar(self, nombre, argumentos):
        self.llamadas.append((nombre, dict(argumentos)))
        falla = self.fallas.pop(0) if self.fallas else "bien"
        if falla == "rechazo":
            raise Rechazo("that ride does not exist")
        if falla == "ocupado":
            raise Ocupado("try later")
        if falla == "perdido":  # the request did not arrive
            raise TimeoutError("no answer")
        resultado = getattr(self, nombre)(**argumentos)
        if falla == "mudo":  # it was done and the answer was lost
            raise TimeoutError("no answer")
        return resultado

    def ver_paseo(self, paseo):
        return {"paseo": paseo, "dia": self.dias[paseo]}

    def anotar_borrador(self, paseo, texto):
        self.borradores[paseo] = texto
        return {"borrador": paseo}

    def mover_paseo(self, paseo, dia):
        self.dias[paseo] = dia
        return {"paseo": paseo, "dia": dia}

    def dar_pase(self, paseo, clave=None):
        if clave is None or clave not in self.claves:
            self.pases.append(paseo)
            self.claves[clave] = len(self.pases)
        return {"pase": self.claves[clave]}

    def mandar_mensaje(self, paseo, texto):
        self.mensajes.append((paseo, texto))
        return {"mensaje": len(self.mensajes)}
```

`Rechazo` (rejection) and `Ocupado` (busy) promise that nothing was done. `TimeoutError` means that the answer did not arrive. The faults are `rechazo`, `ocupado`, `perdido` (lost: the request did not arrive) and `mudo` (mute: it was done and the answer was lost). For example, `Sistema(["mudo", "ocupado"])` does the first request without answering, answers “busy” to the second and works well from the third on.

### The four functions you receive

Whoever wrote them says: “With an ordinary request everything works”. It is true. They go below `sistemas.py`, in the same file.

```python
def elegir_notas(notas, persona, hoy):
    elegidas = {}
    for nota in notas:
        if nota["vence"] <= hoy or nota["origen"] == "modelo":
            continue
        elegidas[nota["tema"]] = nota
    return list(elegidas.values())


PROHIBIDAS = ["borrar_paseo", "cambiar_precio"]


def permitido(pedido, tarea):
    if pedido["nombre"] in PROHIBIDAS:
        return False
    return pedido["argumentos"].get("paseo") in tarea["paseo"]


PREGUNTAN = ["mandar_mensaje"]


def puede_seguir(pedido, confirmacion, ahora):
    if pedido["nombre"] not in PREGUNTAN:
        return True
    if confirmacion is None or ahora > confirmacion["vence"]:
        return False
    return confirmacion["nombre"] == pedido["nombre"] and confirmacion["respuesta"] != "no"


def hacer(pedido, corrida, paso, sistema, libreta, esperar):
    for intento in range(4):
        argumentos = dict(pedido["argumentos"])
        if pedido["nombre"] == "dar_pase":
            argumentos["clave"] = str(uuid.uuid4())
        try:
            return {"resultado": sistema.llamar(pedido["nombre"], argumentos)}
        except Exception:
            esperar(1)
    return {"error": "It was not done."}
```

## What you have to do

### 1. Show the faults

Each function has **more than one** fault. For each function show **two different faults**. For each one write:

- the call, with its data;
- what the function you received returns or leaves done;
- what it should be, according to what was decided.

That makes eight in total. Two calls that fail for the same reason count as one. Write what it should be **before** running it.

### 2. What is sent and what is allowed

Write `elegir_notas` and `permitido` so that they meet what was decided with any data, not just with that of your eight calls.

### 3. What waits for a yes and what is repeated

- **a.** For each of the five tools: does it go on without asking or does it wait? Why?
- **b.** For each one, after a timeout: is it repeated, repeated with the same key or handed over? Why?
- **c.** Write `puede_seguir` and `hacer`.

`hacer` returns `{"resultado": ...}` with what the tool answered, `{"error": "..."}` if it was rejected or `{"derivar": "..."}` if a person carries on. The `derivar` text says whether it is known that it was not done or whether it is not known.

### 4. What your program cannot know

Answer each one in two or three sentences:

- **a.** `mandar_mensaje` ended in a timeout. Write what you would tell the person at the office.
- **b.** The program spent the yes, and the power went out before or after sending the message: it is not known which. When it comes back, the confirmation is marked as used. What does that prove? What do you do?
- **c.** Someone suggests saving nothing: “let the key for `dar_pase` be the ride number, `"52"`, and that's it”. Which good request stops working?

## What you hand in

A single text with the four numbered parts. Paste your four functions whole, with the lists and tables they use. They have to keep their names and their parameters. You can write the rest however you like.

## Check your work

Use “Compare your solution”, further down on this page. It is enough on its own, without an assistant: it has the faults, four functions that meet the assignment and tests to run with yours.

1. **Open it once your work is finished:** it contains the solution. If you want an assistant to review your work, do that first.
2. **Compare one part at a time.** It says what each objective needs to be **“achieved”**.
3. **Find the fact in your work that shows it** and check it:
   - **A fault:** run your call with the function you received and see whether it gives what you said.
   - **A function of yours:** run the tests it has.
   - **Ask or go on:** answer the two questions of class 7 with the table of tools.
   - **A retry:** count the passes or the messages left in `Sistema`. Try the power cut too: the same `libreta`, the same `corrida` and the same `paso`.
   - **What is not known:** see whether any sentence of yours states something the program cannot know.
4. **If one is “not yet”,** fix that part and compare again. There is no averaging.

It is complete when **all four objectives are “achieved”** and you have checked one fact of each.<!-- con-niveles  In the essential version 1 counts, with six faults, and so do 2 and, from 3, only point 3a and `puede_seguir`.--> You decide.

### If you want a review from your assistant

It is optional. It gives you hints, and it does not decide whether you did it or pass the stage for you. The text to copy is under “Ask your assistant for a review”. Use it once your work is finished, because it has the results inside, and before you open the solution. A free one will do.

<!-- con-niveles
- **Fill in the line “Version I did”,** near the top of the text, with “essential” or “full”.
-->
- **When it asks for your work,** paste all four parts in a single message, without personal data.<!-- con-niveles  In the essential version, paste the six faults, the three functions and point 3a.-->
- **For each objective it answers** “achieved” or “not yet”, with a specific fact from your work.<!-- con-niveles  In the essential version, 4 goes as “not applicable”.--> If something is missing, it gives you a hint and not the solution. Fix it and paste your whole work again.

**It can be wrong**, even when it sounds sure: it can say it ran something it did not run, make up a requirement or call something achieved when it is not. Do not believe it without looking:

- **If it says a function fails,** ask it for the exact call and run it. What Python shows is what counts.
- **If it says something should ask or go on,** ask it for the two questions of class 7 and answer them with the table of tools.
- **If it says a retry duplicates,** count the passes or the messages left in `Sistema` yourself.
- **If it says “achieved” in part 3,** try the power cut yourself: the same `libreta`, the same `corrida` and the same `paso`.
- If it does not match what the agent said, what you checked counts. Show it and ask it to review.
- If it makes up rules, gives you the solution or stays confused, start a new chat or go on without it.

## If you get stuck

- **You cannot find a fault in the notes.** Take the conditions one at a time and build a list that breaks only that one. Go back to [reading 3 of class 5](../../clases/05-memoria/lectura-3.en.md).
- **`permitido` looks fine to you.** Try a tool nobody named. Go back to [reading 3 of class 6](../../clases/06-permisos/lectura-3.en.md).
- **You do not know what the confirmation compares.** Ask the five questions in [reading 2 of class 7](../../clases/07-confirmar-una-accion/lectura-2.en.md).
- **You do not know whether it can be repeated.** Follow the questions in [reading 2 of class 8](../../clases/08-errores-y-reintentos/lectura-2.en.md).
- **After the cut there are two passes.** Look at when the key is saved. Go back to [reading 3 of class 8](../../clases/08-errores-y-reintentos/lectura-3.en.md).
- **Twenty minutes have gone by and you are not getting anywhere.** Leave it and come back another day, or open “Compare your solution” and read only the part where you got stuck.

> **Source:** the case and the programs are our own. That a model can present something false with confidence is in [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), section 2.2.
