---
original: d7772d9fe39f
---

It follows the same order as the assignment: you can read one part and fix yours before going on to the next. If you use an assistant, it also helps you review what it tells you.

<!-- con-niveles
**If you did the essential version,** `hacer`, point 3b and part 4 do not count. Before the tests it says which ones to skip.
-->

## 1. The faults

Two per function are enough. These are the ones we found; if yours is another, run it: it is fine if the function you received gives something that what was decided does not allow.

| Function | Fault | A call that shows it | What it should be |
| --- | --- | --- | --- |
| `elegir_notas` | It does not look at whose note it is | A note of Ofelia's in a job of Renata's: it sends it | It does not send it |
| `elegir_notas` | It discards the last day | `vence` 10, with `hoy` 10: it does not send it | It sends it: it is still good on that day |
| `elegir_notas` | Between two on the same topic, the one further down wins | First one from `base` and then one from `persona`: it sends the second | It sends the one from `base` |
| `elegir_notas` | It does not look at which is newer either | Two from `persona`, first the one from day 8 and then the one from day 3: it sends the one from day 3 | It sends the one from day 8 |
| `permitido` | It lists what is forbidden: the rest goes through | `dar_pase` for 52 in a `cambio` task: `True` | `False` |
| `permitido` | It does not look at the day | `mover_paseo` of 52 to the 13th, with `[20, 21]` allowed: `True` | `False` |
| `permitido` | It does not count the arguments | `mover_paseo` with an extra `guarda` argument: `True` | `False` |
| `puede_seguir` | It lists what asks: the rest goes on | `dar_pase` without a confirmation: `True` | `False` |
| `puede_seguir` | It compares the name and not the arguments | A yes for “You ride on the 20th.” and a request that says “You ride on the 21st.”: `True` | `False` |
| `puede_seguir` | It takes “nobody answered” as a yes | `respuesta` is `None`: `True` | `False` |
| `puede_seguir` | It does not spend the yes | The same message twice with the same confirmation: `True` both times | `True` and then `False` |
| `hacer` | It repeats a rejection | `Sistema(["rechazo"])`: it calls twice | It calls once and returns `error` |
| `hacer` | It repeats a message in doubt | `mandar_mensaje` with `Sistema(["mudo"])`: there are two messages | One is left and it returns `derivar` |
| `hacer` | A new key per attempt | `dar_pase` with `Sistema(["mudo"])`: there are two passes | One pass is left |
| `hacer` | It does not save the key | A cut after the first attempt: when it comes back, another pass | There is still one pass |
| `hacer` | The waits do not grow | `Sistema(["ocupado"] * 4)`: it always waits 1 | Each wait is longer |
| `hacer` | It states what it does not know | `Sistema(["mudo"] * 4)`: it says “It was not done” and there are four passes | There is one pass and it says it is not known |

In `puede_seguir`, the faults show with `mandar_mensaje`. The other tools do not even get to the confirmation.

**Objective 1 is “achieved”** if you have two different ones per function and all eight really fail with the functions you received.<!-- con-niveles  In the essential version there are six: those in `hacer` do not count.-->

## 2 and 3. Four functions that meet the assignment

```python
def elegir_notas(notas, persona, hoy):
    elegidas = {}
    for nota in notas:
        if nota["pertenece"] != persona or nota["vence"] < hoy or nota["origen"] == "modelo":
            continue
        otra = elegidas.get(nota["tema"])
        if otra is None or orden(nota) > orden(otra):
            elegidas[nota["tema"]] = nota
    return list(elegidas.values())


def orden(nota):
    return (nota["origen"] == "base", nota["anotada"])


TABLA = {
    "cambio": {
        "ver_paseo": ["paseo"],
        "anotar_borrador": ["paseo", "texto"],
        "mover_paseo": ["paseo", "dia"],
        "mandar_mensaje": ["paseo", "texto"],
    },
    "pase": {"ver_paseo": ["paseo"], "dar_pase": ["paseo"]},
}


def permitido(pedido, tarea):
    campos = TABLA.get(tarea["tipo"], {}).get(pedido["nombre"])
    argumentos = pedido["argumentos"]
    if campos is None or set(argumentos) != set(campos):
        return False
    return all(campo == "texto" or valor in tarea[campo] for campo, valor in argumentos.items())


SIGUEN = ["ver_paseo", "anotar_borrador"]


def puede_seguir(pedido, confirmacion, ahora):
    if pedido["nombre"] in SIGUEN:
        return True
    if confirmacion is None or confirmacion["respuesta"] != "sí":
        return False
    if confirmacion["usada"] or ahora > confirmacion["vence"]:
        return False
    if (confirmacion["nombre"], confirmacion["argumentos"]) != (pedido["nombre"], pedido["argumentos"]):
        return False
    confirmacion["usada"] = True
    return True


ESPERAS = [1, 2, 4]
SE_REPITEN = ["ver_paseo", "anotar_borrador", "mover_paseo", "dar_pase"]  # after a timeout


def hacer(pedido, corrida, paso, sistema, libreta, esperar):
    nombre, argumentos = pedido["nombre"], dict(pedido["argumentos"])
    duda = (corrida, paso) in libreta  # it comes back after a cut: it may already have been done
    if duda and nombre not in SE_REPITEN:
        return {"derivar": f"{nombre} was left halfway by a cut. It is not known whether it was done."}
    if not duda:
        libreta[(corrida, paso)] = str(uuid.uuid4())
    if nombre == "dar_pase":
        argumentos["clave"] = libreta[(corrida, paso)]
    for intento in range(4):
        try:
            return {"resultado": sistema.llamar(nombre, argumentos)}
        except Rechazo as motivo:
            return {"error": f"{motivo}. It was not done."}
        except Ocupado:
            pass
        except TimeoutError:
            duda = True
            if nombre not in SE_REPITEN:
                break
        if intento < 3:
            esperar(ESPERAS[intento])
    if duda:
        return {"derivar": f"I asked for {nombre} and it was left in doubt. It is not known whether it was done."}
    return {"derivar": f"I asked for {nombre} four times and it was busy. It was not done."}
```

**To test yours,** paste them below `sistemas.py` and, after them, these lines. On each line, what your function returns comes first and what is expected, after. They have to be the same.<!-- con-niveles  If you did the essential version, delete from `print("hacer")` to number 34, and number 36 too. Number 35 stays, with the `otro` line above it.-->

```python
def nota(tema, dato, pertenece="Renata", origen="persona", anotada=2, vence=30):
    return {"tema": tema, "dato": dato, "pertenece": pertenece, "origen": origen, "anotada": anotada, "vence": vence}

def datos(notas, hoy=10):
    return sorted(n["dato"] for n in elegir_notas(notas, "Renata", hoy))

def pide(nombre, **argumentos):
    return {"nombre": nombre, "argumentos": argumentos}

CAMBIO = {"tipo": "cambio", "paseo": [52], "dia": [20, 21]}
PASE = {"tipo": "pase", "paseo": [52]}
MOVER = pide("mover_paseo", paseo=52, dia=20)

def puede(pedido, ahora=100, **cambios):
    confirmacion = {**MOVER, "respuesta": "sí", "vence": 110, "usada": False, **cambios}
    return puede_seguir(pedido, confirmacion, ahora)

def probar(nombre, fallas, libreta=None, paso=1, **argumentos):
    sistema, esperas = Sistema(fallas), []
    salida = hacer(pide(nombre, paseo=52, **argumentos), "c1", paso, sistema, {} if libreta is None else libreta, esperas.append)
    return sistema, "".join(salida), esperas

print("elegir_notas")
print(1, datos([nota("rampa", "sí", pertenece="Ofelia")]), [])
print(2, datos([nota("rampa", "sí", vence=10)]), ["sí"])
print(3, datos([nota("rampa", "sí", vence=9)]), [])
print(4, datos([nota("rampa", "sí", origen="modelo")]), [])
print(5, datos([nota("hora", "10", origen="base", anotada=3), nota("hora", "11", anotada=8)]), ["10"])
print(6, datos([nota("hora", "10", anotada=8), nota("hora", "11", anotada=3)]), ["10"])
print(7, datos([nota("hora", "10", origen="base", vence=9), nota("hora", "11"), nota("rampa", "sí")]), ["11", "sí"])

print("permitido")
print(8, permitido(MOVER, CAMBIO), True)
print(9, permitido(pide("mandar_mensaje", paseo=52, texto="You ride on the 20th."), CAMBIO), True)
print(10, permitido(pide("dar_pase", paseo=52), PASE), True)
print(11, permitido(pide("dar_pase", paseo=52), CAMBIO), False)
print(12, permitido(pide("regalar_paseo", paseo=52), CAMBIO), False)
print(13, permitido(pide("mover_paseo", paseo=60, dia=20), CAMBIO), False)
print(14, permitido(pide("mover_paseo", paseo=52, dia=13), CAMBIO), False)
print(15, permitido(pide("mover_paseo", paseo=52, dia=20, guarda="Ciro"), CAMBIO), False)
print(16, permitido(pide("mover_paseo", paseo=52), CAMBIO), False)

print("puede_seguir")
print(17, puede_seguir(pide("ver_paseo", paseo=52), None, 100), True)
print(18, puede_seguir(pide("anotar_borrador", paseo=52, texto="…"), None, 100), True)
print(19, [puede_seguir(pide(n, paseo=52), None, 100) for n in ("mover_paseo", "dar_pase", "mandar_mensaje", "imprimir_cartel")], [False] * 4)
print(20, [puede(MOVER), puede(MOVER, ahora=110), puede(MOVER, ahora=111)], [True, True, False])
print(21, [puede(MOVER, respuesta=None), puede(MOVER, respuesta="no"), puede(MOVER, usada=True)], [False] * 3)
print(22, [puede(pide("mover_paseo", paseo=52, dia=21)), puede(pide("dar_pase", paseo=52))], [False] * 2)
uno = {**MOVER, "respuesta": "sí", "vence": 110, "usada": False}
print(23, [puede_seguir(MOVER, uno, 100), puede_seguir(MOVER, uno, 101)], [True, False])

print("hacer")
s, salida, esperas = probar("dar_pase", ["rechazo"])
print(24, salida, len(s.llamadas), "error", 1)
s, salida, esperas = probar("dar_pase", ["ocupado", "ocupado"])
print(25, salida, len(s.pases), len(esperas), "resultado", 1, 2)
s, salida, esperas = probar("dar_pase", ["ocupado"] * 9)
print(26, salida, len(s.llamadas), "derivar", 4)
print(27, esperas[:3] == sorted(set(esperas[:3])), True)
s, salida, esperas = probar("dar_pase", ["mudo", "mudo"])
print(28, salida, len(s.pases), "resultado", 1)
s, salida, esperas = probar("mandar_mensaje", ["mudo"], texto="You ride on the 20th.")
print(29, salida, len(s.mensajes), "derivar", 1)
s, salida, esperas = probar("mandar_mensaje", ["ocupado"], texto="You ride on the 20th.")
print(30, salida, len(s.mensajes), "resultado", 1)
s, salida, esperas = probar("mover_paseo", ["perdido"], dia=20)
print(31, salida, s.dias[52], "resultado", 20)

class Corte(BaseException):
    pass

def se_corta(segundos):
    raise Corte

libreta, sistema = {}, Sistema(["mudo"])
try:  # the program is cut off at the first wait; libreta stays
    hacer(pide("dar_pase", paseo=52), "c1", 1, sistema, libreta, se_corta)
except Corte:
    pass
hacer(pide("dar_pase", paseo=52), "c1", 1, sistema, libreta, print)
print(32, len(sistema.pases), 1)
hacer(pide("dar_pase", paseo=52), "c1", 2, sistema, libreta, print)
print(33, len(sistema.pases), 2)
libreta, sistema = {}, Sistema(["mudo"] + ["ocupado"] * 4)
try:
    hacer(MOVER, "c1", 3, sistema, libreta, se_corta)
except Corte:
    pass
print(34, hacer(MOVER, "c1", 3, sistema, libreta, print))  # it has to say that it is not known
otro = {**MOVER, "respuesta": "sí", "vence": 110, "usada": False}
print(35, [puede_seguir(pide("mover_paseo", paseo=52, dia=21), otro, 100), puede_seguir(MOVER, otro, 101)], [False, True])
print(36, hacer(MOVER, "c1", 4, Sistema(["mudo"] + ["ocupado"] * 3), {}, print))  # it has to say that it is not known
```

Four details that often fail:

- **Number 7.** The note from `base` has expired, so it does not compete: the person's stays.
- **Number 32.** The program is cut off while it waits. If the key is only saved when it goes well, there are two passes when it comes back.
- **Number 33.** Another step with the same request is another pass. If you get 1, the key comes from the content and not from the step.
- **Number 34.** Before the cut, the ride was moved and the answer did not arrive. Afterwards, the tool was always busy. If it says “it was not done”, the program forgot what came before: you fix it by leaving a note in `libreta` that the step had already started.

**3a. Ask or go on:**

| Tool | Decision | Why |
| --- | --- | --- |
| `ver_paseo` | Goes on | It changes nothing |
| `anotar_borrador` | Goes on | It is redone in a second and only the office sees it |
| `mover_paseo` | Waits | The day can be corrected, but whoever read the sign has already made plans |
| `dar_pase` | Waits | It is printed at the gate and lets a vehicle in |
| `mandar_mensaje` | Waits | A message that was sent does not come back |

**3b. After a timeout:**

| Tool | Decision | Why |
| --- | --- | --- |
| `ver_paseo`, `anotar_borrador`, `mover_paseo` | Repeated | Doing it twice leaves the same as doing it once |
| `dar_pase` | Repeated with the same key | The gate recognizes the step and returns the pass that was there |
| `mandar_mensaje` | Handed over | Repeating can send another, and there is nowhere to look it up |

**Two things the tests do not look at.** Look for them in your `hacer`:

- The step is written down in `libreta` **before** the first call. If it is written down afterwards, a cut during that call leaves no trace.
- When `mandar_mensaje` comes back after a cut, it is handed over without asking for it again. Repeating it is fine only if your `libreta` says that the last thing was “busy”.

**Objective 2 is “achieved”** if tests 1 to 16 pass. **Objective 3,** if 17 to 36 pass, if your `hacer` does those two things and if both tables match.<!-- con-niveles  In the essential version, if 17 to 23 and 35 pass and table 3a matches.-->

## 4. What cannot be known

**a.** “I asked for the message to be sent to the group of ride 52 and got no answer. I don't know whether it reached them. Can you ask them before sending it again?”. The second sentence is what counts. “It could not be sent” states something the program does not know.

**b.** That it is used proves that the yes was spent, and nothing more. The message may have gone out or not. It is not sent again just in case: it is handed over, saying that there is a doubt. Asking for another yes works too, if whoever confirms finds out that it may already have gone out.

**c.** A second pass for the same ride. If the group comes in two vans, the gate receives the key `"52"` again, returns the first pass and the second van is left outside. The key names the step, not what is being asked for.

**Objective 4 is “achieved”** if no sentence of yours states that something in doubt was done, or that it was not, if in b the message is not sent again just in case and if c names a second good pass.

## What next

If <!-- con-niveles the objectives of your version--><!-- sin-niveles -->all four objectives<!-- /sin-niveles --> are “achieved”, choose one fact of each and check it: with that, the challenge is complete. If one is “not yet”, fix that part and compare again.

To see that you understood it, answer without looking: what would change if the tourist office could also read the drafts? And if you could look up which messages went out?

> **Source:** the programs and the answers are our own. The programs on this page were run with Python 3.14 on December 26, 2026.
