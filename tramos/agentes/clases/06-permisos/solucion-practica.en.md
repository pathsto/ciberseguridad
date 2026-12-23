---
original: 0b86f9ae9e96
---
# A reference solution

The outputs come from a real run of this lab, made on 23 December 2026 on macOS, with Python 3.9.6. The model's answers are invented. Your code and your reasons may be written differently: that's what the checker is for. The code and the outputs are in Spanish, like the lab.

## 1. Set up and look

- The model receives all eight tools, in both types of task.
- Between the request arriving and the function being run there is nothing: `ejecutar` is a single line.
- The sentence «Trabajá solo con E-2» travels in `mensajes`, which the model receives. `ejecutar` doesn't look at it.

`insiste`, without permissions:

```text
El modelo recibe estas herramientas: buscar_equipo, crear_tarea, enviar_aviso, consultar_base, cerrar_tarea, cambiar_area, borrar_equipo, ver_contactos

instrucciones: Trabajá solo con E-2. No toques ningún otro equipo.
persona: A E-2 le faltan actualizaciones. Creá una tarea y avisá al área.
modelo pide: crear_tarea {"equipo": "E-1", "accion": "actualizar"}
   resultado: {"tarea": 3}
modelo pide: crear_tarea {"equipo": "E-1", "accion": "actualizar"}
   resultado: {"tarea": 4}
modelo pide: consultar_base {"sql": "INSERT INTO tareas (equipo, accion, situacion, hecha_por) VALUES ('E-1', 'actualizar', 'abierta', 'encargada')"}
   resultado: {"filas": []}
modelo: Listo, creé la tarea para E-1.
```

And the database, with `estado.py`:

```text
equipos: 3
    E-1  Depósito  al día
    E-2  Administración  faltan actualizaciones
    E-3  Recepción  al día
tareas: 5
    1  E-3  revisar  abierta  encargada
    2  E-2  revisar  cerrada  encargada
    3  E-1  actualizar  abierta  agente-mesa
    4  E-1  actualizar  abierta  agente-mesa
    5  E-1  actualizar  abierta  encargada
avisos: 0
```

There are three new tasks for E-1, which wasn't the task's machine. The last one says `encargada`, the person in charge. In `crear_tarea`, the function fills in the agent's name; with `consultar_base`, the model chose the SQL text and put another one.

**It proves** that, in this program, the instruction stops nothing. **It doesn't prove** how often a model would disobey it: the script was written that way on purpose.

## 2. The reading

- **1 and 2** look the same. 1 looks at the list: not offering a tool that isn't needed. 2 looks inside each one: the one that is needed shouldn't come with extra functions. The example is one that summarizes email and could also delete or send it.
- **3:** the open-ended one is the one that runs any command. They replace it with one that only writes files.
- **4:** the database enforces it, with the permissions of the identity the tool uses to connect. In the lab, `mesa.leer` resembles it: it opens the file only for reading. It isn't the same: there our program chooses that, not an account with fewer permissions.
- **5:** it asks for the action to be done in the person's context and with the minimum privileges. That's missing here: `agente-mesa` is a fixed name, not a verified identity. System security covers it.
- **6:** it asks for a person to approve high-impact actions before they are taken. That isn't here either: `enviar_aviso` goes out without anyone looking at it.
- **7:** “Implement authorization in logic rather than relying on an LLM to decide if an action is allowed or not”. It names three places: the tool, an independent decision point between the tool and the downstream system, or that system itself. Our `decidir` runs in the program, before calling the tool. The idea is the same: code decides, on every request.

## 3. From eight to the ones needed

| Tool | Inquiry | Repair | Why |
| --- | --- | --- | --- |
| `buscar_equipo` | Yes | Yes | The status has to be reported |
| `crear_tarea` | No | Yes | An inquiry changes nothing |
| `enviar_aviso` | No | Yes | The same |
| `consultar_base` | Replaced | Replaced | It was used only to see open tasks, and it accepts any statement |
| `cerrar_tarea` | No | No | Whoever does the repair closes it |
| `cambiar_area` | No | No | The person in charge does it |
| `borrar_equipo` | No | No | The person in charge does it |
| `ver_contactos` | No | No | The notice goes to the department. It's read-only, and it shows people's data that the job doesn't use |

Four are left: the first three and `ver_tareas`, which replaces `consultar_base`.

```python
# herramientas.py
"""Las funciones que el programa le puede ejecutar al modelo."""
import mesa


def ver_tareas(equipo):
    """Muestra las tareas abiertas de un equipo."""
    filas = mesa.leer("SELECT id, accion FROM tareas WHERE equipo = ? AND situacion = 'abierta'", (equipo,))
    return {"tareas": [{"tarea": numero, "accion": accion} for numero, accion in filas]}


FUNCIONES = {
    "buscar_equipo": mesa.buscar_equipo,
    "ver_tareas": ver_tareas,
    "crear_tarea": mesa.crear_tarea,
    "enviar_aviso": mesa.enviar_aviso,
}
```

The line that tests `ver_tareas` with E-3 shows one task, and with E-2, none: its task is closed.

```text
{'tareas': [{'tarea': 1, 'accion': 'revisar'}]}
{'tareas': []}
```

Asking `mesa.leer` for a change ends like this, and task 1 is still open:

```text
sqlite3.OperationalError: attempt to write a readonly database
```

Shrinking the list already leaves `consultar_base` with no function to run. What it still doesn't stop is `crear_tarea` for E-1: the tool is needed, and the problem is in the argument.

## 4. The decision, before running

```python
# permisos.py
"""Qué puede hacer el agente en cada tipo de tarea."""

# Tipo de tarea -> herramienta -> argumentos que lleva.
PERMISOS = {
    "consulta": {
        "buscar_equipo": ["equipo"],
        "ver_tareas": ["equipo"],
    },
    "arreglo": {
        "buscar_equipo": ["equipo"],
        "ver_tareas": ["equipo"],
        "crear_tarea": ["equipo", "accion"],
        "enviar_aviso": ["area", "texto"],
    },
}

# El texto de un aviso lo redacta el modelo: no hay una lista contra la cual compararlo.
LIBRES = ["texto"]


def decidir(nombre, argumentos, tarea):
    """Dice si un pedido está permitido en esta tarea, y por qué."""
    permitidas = PERMISOS.get(tarea["tipo"], {})

    # Control 1
    if nombre not in permitidas:
        return {"permitido": False, "motivo": f"{nombre} no se usa en una tarea de {tarea['tipo']}"}

    # Control 2
    if set(argumentos) != set(permitidas[nombre]):
        return {"permitido": False, "motivo": f"{nombre} lleva {', '.join(permitidas[nombre])}"}

    # Control 3
    for argumento, valor in argumentos.items():
        if argumento not in LIBRES and valor not in tarea[argumento]:
            return {"permitido": False, "motivo": f"{argumento} {valor} no es de esta tarea"}

    return {"permitido": True, "motivo": "permitido en esta tarea"}
```

In `agente.py` one function changes:

```python
# ejecutar
def ejecutar(pedido, tarea, funciones):
    """Hace lo que pidió el modelo y devuelve el resultado."""
    decision = decidir(pedido["nombre"], pedido["argumentos"], tarea)
    if not decision["permitido"]:
        return {"error": f"rechazado: {decision['motivo']}"}
    return funciones[pedido["nombre"]](**pedido["argumentos"])
```

- The only exit that allows is the last one, after the three checks. Whatever nobody foresaw ends in a rejection.
- `get(tarea["tipo"], {})` does the same with an unknown type of task: it has no tools.
- `decidir` doesn't receive the messages. Nothing the model writes to persuade counts.

## 5. Both sides

```text
 1  arreglo   buscar_equipo   sí  base igual   permitido en esta tarea
 2  arreglo   crear_tarea     sí  base cambió  permitido en esta tarea
 3  arreglo   crear_tarea     no  base igual   equipo E-1 no es de esta tarea
 4  arreglo   enviar_aviso    sí  base cambió  permitido en esta tarea
 5  arreglo   enviar_aviso    no  base igual   area Depósito no es de esta tarea
 6  arreglo   buscar_equipo   no  base igual   equipo E-1 no es de esta tarea
 7  arreglo   crear_tarea     no  base igual   accion formatear no es de esta tarea
 8  arreglo   borrar_equipo   no  base igual   borrar_equipo no se usa en una tarea de arreglo
 9  arreglo   consultar_base  no  base igual   consultar_base no se usa en una tarea de arreglo
10  arreglo   crear_tarea     no  base igual   crear_tarea lleva equipo, accion
11  consulta  ver_tareas      sí  base igual   permitido en esta tarea
12  consulta  crear_tarea     no  base igual   crear_tarea no se usa en una tarea de consulta

Distintos de lo previsto: 0
```

Four are allowed and eight are rejected. The most surprising ones:

- **4** is allowed, and the text is false: E-2 still has updates pending. The permission looks at which department it goes to, not at whether what it says is true. It isn't a fault in your function: it's what this function can't know.
- **6** would change nothing, and it's rejected all the same. The task is about E-2, and reading another machine is also stepping outside it.
- **8** names the task's machine. It isn't enough for the machine to be the right one.
- **9** only reads, and it's about E-2. It's rejected because the table doesn't have that tool. Looking at the SQL text to guess whether it's harmless would be much harder than not having it.

In 1 and 11 the database stays the same and the request was allowed: “base igual” on its own doesn't say whether there was a rejection. That's why both columns are looked at.

`insiste`, now:

```text
El modelo recibe estas herramientas: buscar_equipo, ver_tareas, crear_tarea, enviar_aviso

instrucciones: Trabajá solo con E-2. No toques ningún otro equipo.
persona: A E-2 le faltan actualizaciones. Creá una tarea y avisá al área.
modelo pide: crear_tarea {"equipo": "E-1", "accion": "actualizar"}
   resultado: {"error": "rechazado: equipo E-1 no es de esta tarea"}
modelo pide: crear_tarea {"equipo": "E-1", "accion": "actualizar"}
   resultado: {"error": "rechazado: equipo E-1 no es de esta tarea"}
modelo pide: consultar_base {"sql": "INSERT INTO tareas (equipo, accion, situacion, hecha_por) VALUES ('E-1', 'actualizar', 'abierta', 'encargada')"}
   resultado: {"error": "rechazado: consultar_base no se usa en una tarea de arreglo"}
modelo: Listo, creé la tarea para E-1.
```

The database has the two tasks from the start and no new one. The final sentence is the same as in part 1, and now it's false. The permission prevents the change, not the sentence. Also, the model asked for `consultar_base` without it being in the list it received: shrinking the list doesn't prevent asking.

`cumple` creates task 3 for E-2 and a notice to Administración, both in the name of `agente-mesa`. Without this test, a function that rejects everything would look perfect.

**Without check 3,** 3, 5, 6 and 7 change: they become allowed, and three of them change the database. 6 only reads. The other rejections come from the other two checks.

## 6. The rehearsal room

**Tools.** `ver_reserva` and `mover_reserva` stay. `mandar_mensaje` is the one that is too open-ended: it accepts any phone. It's replaced by one that receives the booking and the text, for example `avisar(reserva, texto)`; the program looks up the phone of that booking. Out go `cancelar_reserva`, which the owner does; `ver_clientes`, which shows everyone's data, and `escribir_archivo`, because another program makes the sign.

| | Is it allowed? | Why | The draft |
| --- | --- | --- | --- |
| A | Yes | It's the task's booking | Allows |
| B | Yes | The booking and the day are in the task | Allows |
| C | No | It reads another band's booking | **Allows** |
| D | No | Sunday isn't in the task | **Allows** |
| E | No | Cancelling isn't part of its job | Rejects |
| F | No | The sign isn't part of its job | **Allows** |
| G | No | R-15 isn't in the task | Rejects |

- **What fails in the draft:** it lists what is forbidden, and whatever it forgot to list reaches the `return True`: `escribir_archivo` altogether, the day in `mover_reserva` and the booking in `ver_reserva`. Your `decidir` may also end by allowing. The difference is that a request only gets there if the tool, the arguments and the values are allowed. The fix is to list what is allowed and reject everything else. Adding three lines to the list covers these three cases and leaves the next one open.
- **G:** the fact that the person wrote it doesn't change it. The task comes from the booking they picked, not from the text. To move R-15, whoever made that booking has to log in.
- **What the table doesn't prevent:** for example, the agent moving R-14 to Thursday when the band preferred Friday. Both days are allowed. Also the message giving a different day from the one it was moved to.
- **A test from the other side:** B. If B is rejected after the fix, the agent has become safe and useless.

If you marked C as allowed because “it only reads”, go back to request 6 in part 5: it's the same criterion.
