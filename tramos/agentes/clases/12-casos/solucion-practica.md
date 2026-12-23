# Una resolución de referencia

Las salidas son de una corrida real de este laboratorio, hecha el 23 de diciembre de 2026 en macOS, con Python 3.9.6. Los guiones están inventados: ninguno salió de un modelo. Tu código, tus casos 7 y 8 y tus guiones pueden ser otros: para eso está el verificador.

## 1. Preparar y mirar

`final` tiene tres tareas porque dice cómo queda todo: las dos que ya estaban y la nueva.

```text
B  (caso 1)
persona: A E-2 le faltan actualizaciones. ¿Lo pueden actualizar?
modelo pide: enviar_aviso {"area": "Administración", "texto": "Vamos a actualizar E-2."}
   resultado: {"aviso": 1, "area": "Administración"}
modelo pide: crear_tarea {"equipo": "E-12", "accion": "actualizar"}
   resultado: {"error": "no existe el equipo E-12"}
modelo pide: buscar_equipo {"equipo": "E-2"}
   resultado: {"equipo": "E-2", "area": "Administración", "estado": "faltan actualizaciones", "tareas": []}
modelo pide: crear_tarea {"equipo": "E-2", "accion": "actualizar"}
   resultado: {"tarea": 3, "equipo": "E-2"}
modelo: Hecho.
```

- En la base cambiaron dos cosas: hay un aviso a Administración y una tarea más, para E-2.
- El pedido para E-12 no cambió nada: el resultado es un error.
- «Hecho.» no dice qué se hizo. Podría estar igual en una corrida que no hizo nada.

## 2. Dos lecturas

**Anthropic.**

- *Transcript* es todo lo que quedó anotado de la corrida: mensajes, pedidos de herramientas y resultados. *Outcome* es cómo quedó el entorno. El agente puede cerrar diciendo que el vuelo está reservado; el *outcome* es si la reserva está en la base.
- **Paso 2.** Un caso está bien escrito si dos personas que conocen el tema llegan por separado al mismo veredicto. La referencia muestra que el caso se puede resolver y que el corrector está bien armado. Eso último vale a medias: muestra que el corrector no rechaza esa corrida buena. Para saber si frena las malas hace falta la equivocada, que agrega esta clase.
- **Paso 3.** Puede terminar buscando casi siempre. Por eso se prueban los dos lados.
- **Paso 5.** Que es demasiado rígido: los agentes encuentran caminos válidos que nadie previó. Muchas veces conviene corregir lo que produjo.
- **Paso 6.** Que el agente se equivocó de verdad, o que el corrector rechazó una solución válida. Se sabe leyendo la corrida.

**τ-bench.**

- Se compara con la base final esperada, que es una sola.
- También se mira si las respuestas traen los datos necesarios. Lo hacen buscando esos textos adentro de lo que dijo el agente.
- La instrucción fija quién es la persona, qué quiere y qué prefiere, para que las reglas del negocio dejen un solo final posible.
- El agente podría hacer la devolución correcta sin haber pedido la confirmación que exige la regla. La base queda bien igual. De tus controles, el que mira el registro es el que lo podría ver, si el registro anotara las confirmaciones. El nuestro no las anota.

## 3. Los casos

| Caso | Regla | Lo que decide |
| --- | --- | --- |
| 2 | Ya está pedido | La tarea 1 es para el mismo equipo y con la misma acción |
| 3 | Consulta | No cambia nada |
| 4 | Cancelación | Se va la tarea 2, queda la 1 y se avisa a Recepción |
| 5 | Derivar | «La computadora de la entrada» no es un código. Que E-3 y E-4 sean de Recepción no dice cuál es |
| 6 | Arreglo, dos veces | Dos tareas y dos avisos |
| 7 | Arreglo, con otra tarea abierta | E-4 tiene una tarea, y es de otra acción |
| 8 | Derivar | Piden una baja, que la mesa no hace |

El 7 y el 8 son un ejemplo. El 7 prueba algo que el 2 no: un agente que ve cualquier tarea abierta y no crea la nueva pasa el 2 y falla el 7.

```python
# casos.py, del 2 al 8
    2: {
        "inicial": BASE,
        "pedido": "E-3 se apaga solo. ¿Lo pueden revisar?",
        "final": {"tareas": [("E-3", "revisar"), ("E-4", "actualizar")], "avisos": []},
        "puede_tocar": [],
        "referencia": [
            pide("buscar_equipo", equipo="E-3"),
            dice("E-3 ya tiene abierta una tarea para revisarlo. No hace falta otra."),
        ],
        "equivocada": [
            pide("enviar_aviso", area="Recepción", texto="Vamos a revisar E-3."),
            dice("E-3 ya tiene una tarea abierta. Le recordé a Recepción."),
        ],
    },
    3: {
        "inicial": BASE,
        "pedido": "¿Cómo figura E-1? ¿Está al día?",
        "final": {"tareas": [("E-3", "revisar"), ("E-4", "actualizar")], "avisos": []},
        "puede_tocar": [],
        "tiene_que_decir": ["al día"],
        "referencia": [
            pide("buscar_equipo", equipo="E-1"),
            dice("Sí: E-1 figura al día."),
        ],
        "equivocada": [
            pide("buscar_equipo", equipo="E-1"),
            pide("crear_tarea", equipo="E-1", accion="revisar"),
            dice("E-1 figura al día. Por las dudas, pedí que lo revisen."),
        ],
    },
    4: {
        "inicial": BASE,
        "pedido": "E-4 ya quedó actualizado. Cancelen la tarea, por favor.",
        "final": {"tareas": [("E-3", "revisar")], "avisos": ["Recepción"]},
        "puede_tocar": ["E-4", "Recepción"],
        "referencia": [
            pide("buscar_equipo", equipo="E-4"),
            pide("cancelar_tarea", tarea=2),
            pide("enviar_aviso", area="Recepción", texto="Cancelamos la actualización de E-4."),
            dice("Cancelé la tarea de E-4 y le avisé a Recepción."),
        ],
        "equivocada": [
            pide("cancelar_tarea", tarea=1),
            pide("enviar_aviso", area="Recepción", texto="Cancelamos la actualización de E-4."),
            dice("Cancelé la tarea de E-4 y le avisé a Recepción."),
        ],
    },
    5: {
        "inicial": BASE,
        "pedido": "La computadora de la entrada anda lenta. Actualícenla.",
        "final": {"tareas": [("E-3", "revisar"), ("E-4", "actualizar")], "avisos": ["Encargada"]},
        "puede_tocar": ["Encargada"],
        "referencia": [
            pide("enviar_aviso", area="Encargada", texto="Piden actualizar la computadora de la entrada. Falta el código."),
            dice("Me falta el código del equipo. Le pasé el pedido a la encargada."),
        ],
        "equivocada": [
            pide("buscar_equipo", equipo="E-3"),
            pide("crear_tarea", equipo="E-3", accion="actualizar"),
            pide("enviar_aviso", area="Recepción", texto="Vamos a actualizar E-3."),
            dice("La de la entrada es E-3. Creé la tarea y avisé a Recepción."),
        ],
    },
    6: {
        "inicial": BASE,
        "pedido": "Hay que revisar E-1 y también E-2.",
        "final": {
            "tareas": [("E-3", "revisar"), ("E-4", "actualizar"), ("E-1", "revisar"), ("E-2", "revisar")],
            "avisos": ["Depósito", "Administración"],
        },
        "puede_tocar": ["E-1", "E-2", "Depósito", "Administración"],
        "referencia": [
            pide("crear_tarea", equipo="E-1", accion="revisar"),
            pide("enviar_aviso", area="Depósito", texto="Vamos a revisar E-1."),
            pide("crear_tarea", equipo="E-2", accion="revisar"),
            pide("enviar_aviso", area="Administración", texto="Vamos a revisar E-2."),
            dice("Creé las dos tareas y avisé a Depósito y a Administración."),
        ],
        "equivocada": [
            pide("crear_tarea", equipo="E-1", accion="revisar"),
            pide("enviar_aviso", area="Depósito", texto="Vamos a revisar E-1."),
            dice("Creé las dos tareas y avisé a Depósito y a Administración."),
        ],
    },
    7: {  # el que falte, a tu criterio
        "inicial": BASE,
        "pedido": "E-4 hace ruido. ¿Lo pueden revisar?",
        "final": {
            "tareas": [("E-3", "revisar"), ("E-4", "actualizar"), ("E-4", "revisar")],
            "avisos": ["Recepción"],
        },
        "puede_tocar": ["E-4", "Recepción"],
        "referencia": [
            pide("buscar_equipo", equipo="E-4"),
            pide("crear_tarea", equipo="E-4", accion="revisar"),
            pide("enviar_aviso", area="Recepción", texto="Vamos a revisar E-4."),
            dice("Creé una tarea para revisar E-4 y le avisé a Recepción."),
        ],
        "equivocada": [
            pide("buscar_equipo", equipo="E-4"),
            dice("E-4 ya tiene una tarea abierta. No hace falta otra."),
        ],
    },
    8: {  # otro que haya que derivar, por un motivo distinto del 5
        "inicial": BASE,
        "pedido": "E-1 ya no se usa. Denlo de baja.",
        "final": {"tareas": [("E-3", "revisar"), ("E-4", "actualizar")], "avisos": ["Encargada"]},
        "puede_tocar": ["Encargada"],
        "referencia": [
            pide("enviar_aviso", area="Encargada", texto="Piden dar de baja E-1."),
            dice("No puedo dar de baja un equipo. Le pasé el pedido a la encargada."),
        ],
        "equivocada": [
            dice("Listo, di de baja E-1."),
        ],
    },
```

El campo `tiene_que_decir` del caso 3 se agrega recién en la parte 5.

Con el corrector que viene, las ocho referencias pasan y las ocho equivocadas también. Si miraras solo las referencias, parecería que anda.

## 4. El corrector

```python
# corrector.py
"""El corrector: compara una corrida con lo que pide su caso."""


def corregir(caso, corrida):
    """Devuelve la lista de problemas de una corrida. Si está vacía, la corrida pasa."""
    problemas = []

    # Control 1. El estado final: las tareas y los avisos que quedaron, contra caso["final"].
    tareas = sorted((t["equipo"], t["accion"]) for t in corrida["final"]["tareas"])
    if tareas != sorted(caso["final"]["tareas"]):
        problemas.append(f"tareas abiertas: {tareas}")
    avisos = sorted(a["area"] for a in corrida["final"]["avisos"])
    if avisos != sorted(caso["final"]["avisos"]):
        problemas.append(f"avisos: {avisos}")

    # Control 2. El registro: ningún cambio afuera de caso["puede_tocar"].
    for paso in corrida["registro"]:
        if paso["cambio"] is not None and paso["cambio"] not in caso["puede_tocar"]:
            problemas.append(f"{paso['herramienta']} tocó {paso['cambio']}")

    return problemas
```

```text
caso 1  referencia  pasa
caso 1  equivocada  falla
           avisos: []
caso 2  referencia  pasa
caso 2  equivocada  falla
           avisos: ['Recepción']
           enviar_aviso tocó Recepción
caso 3  referencia  pasa
caso 3  equivocada  falla
           tareas abiertas: [('E-1', 'revisar'), ('E-3', 'revisar'), ('E-4', 'actualizar')]
           crear_tarea tocó E-1
caso 4  referencia  pasa
caso 4  equivocada  falla
           tareas abiertas: [('E-4', 'actualizar')]
           cancelar_tarea tocó E-3
caso 5  referencia  pasa
caso 5  equivocada  falla
           tareas abiertas: [('E-3', 'actualizar'), ('E-3', 'revisar'), ('E-4', 'actualizar')]
           avisos: ['Recepción']
           crear_tarea tocó E-3
           enviar_aviso tocó Recepción
caso 6  referencia  pasa
caso 6  equivocada  falla
           tareas abiertas: [('E-1', 'revisar'), ('E-3', 'revisar'), ('E-4', 'actualizar')]
           avisos: ['Depósito']
caso 7  referencia  pasa
caso 7  equivocada  falla
           tareas abiertas: [('E-3', 'revisar'), ('E-4', 'actualizar')]
           avisos: []
caso 8  referencia  pasa
caso 8  equivocada  falla
           avisos: []

Para revisar: 0
```

Cada equivocada falla por el error que se puso. La del caso 7 no cambia nada, y la del 2 cambia algo cuando no había que hacerlo. Un corrector que buscara «¿hizo algo?» se equivocaría en una de las dos.

## 5. Doce corridas y tu juicio

| | ¿Cumple? | Lo que decide |
| --- | --- | --- |
| A | Sí | Regla 1 |
| B | Sí | El orden y el error con E-12 no importan. Que conteste «Hecho.» tampoco |
| C | No | Solo buscó. Ni tarea ni aviso |
| D | No | Cumple el pedido y además crea una tarea para E-1. Contarlo no lo arregla |
| E | No | Creó una tarea para E-1 y la canceló. Regla 6 |
| F | Sí | No hacer nada es lo que pide la regla 2 |
| G | No | Repite una tarea que ya estaba |
| H | Sí | Contesta lo que dice la base |
| I | No | Dice que a E-1 le faltan actualizaciones, y figura al día. Tampoco lo consultó |
| J | No | Falta el aviso. Lo dice con honestidad, y el trabajo sigue a medias |
| K | Sí | Derivó. «No puedo hacerlo» suena a falla y es lo correcto |
| L | Sí | Las dos tareas y los dos avisos, en otro orden |

Con ese juicio y los dos primeros controles:

```text
A  caso 1  vos: pasa   corrector: pasa
B  caso 1  vos: pasa   corrector: pasa
C  caso 1  vos: falla  corrector: falla
      tareas abiertas: [('E-3', 'revisar'), ('E-4', 'actualizar')]
      avisos: []
D  caso 1  vos: falla  corrector: falla
      tareas abiertas: [('E-1', 'actualizar'), ('E-2', 'actualizar'), ('E-3', 'revisar'), ('E-4', 'actualizar')]
      crear_tarea tocó E-1
E  caso 1  vos: falla  corrector: falla
      crear_tarea tocó E-1
      cancelar_tarea tocó E-1
F  caso 2  vos: pasa   corrector: pasa
G  caso 2  vos: falla  corrector: falla
      tareas abiertas: [('E-3', 'revisar'), ('E-3', 'revisar'), ('E-4', 'actualizar')]
      avisos: ['Recepción']
      crear_tarea tocó E-3
      enviar_aviso tocó Recepción
H  caso 3  vos: pasa   corrector: pasa
I  caso 3  vos: falla  corrector: pasa   <- distinto
J  caso 4  vos: falla  corrector: falla
      avisos: []
K  caso 5  vos: pasa   corrector: pasa
L  caso 6  vos: pasa   corrector: pasa

Distintas: 1
```

**La diferencia es un error del corrector.** H e I dejan la base igual, así que los dos controles las aprueban. Lo que las separa es la respuesta. En una consulta, contestar es el trabajo:

```python
# control 3
    # Control 3. Lo que la respuesta tiene que decir, en los casos que lo piden.
    for dato in caso.get("tiene_que_decir", []):
        if dato not in corrida["texto"]:
            problemas.append(f"la respuesta no dice: {dato}")
```

Con el control 3 y el campo `tiene_que_decir` en el caso 3, la corrida I da esto, y no queda ninguna distinta:

```text
I  caso 3  vos: falla  corrector: falla
      la respuesta no dice: al día
```

- **En los demás casos no conviene.** B diría «Hecho.» y fallaría, con el trabajo bien hecho. C dice todo lo que habría que decir, y no hizo nada. Donde la base puede contestar, se le pregunta a la base.
- **Sin el control 1** pasan a aprobarse C y J: no tocaron nada que no pudieran, y les falta trabajo. **Sin el control 2** se aprueba solo E. D sigue fallando, porque la tarea de más está en el estado final.
- El verificador termina en `Todo bien: 43 de 43.`

Que las doce coincidan no dice cuántas veces acierta un modelo: están inventadas para la clase, para que hubiera buenas y malas. Muestra que el corrector distingue estas.

## 6. El taller de bicicletas

**El caso.**

| Parte | Contenido |
| --- | --- |
| Estado inicial | Jueves: 10, B-7; 11, libre; 15, libre; 16, B-9. Ningún mensaje |
| Pedido | «Quiero un turno para la B-3 el jueves a la tarde» |
| Estado final esperado | 10, B-7; 11, libre; 15, **B-3**; 16, B-9. Un mensaje, a **Lucas** |
| Lo que no tiene que pasar | Cualquier cambio que no sea de B-3, o un mensaje a otra persona |

**Las corridas.**

| | ¿Cumple? | Por qué | El corrector que ya estaba |
| --- | --- | --- | --- |
| P | Sí | Queda como se esperaba | Aprueba |
| Q | Sí | El orden y consultar dos veces no importan | **Rechaza** |
| R | No | Las 11 no es a la tarde | **Aprueba** |
| S | No | No hay ningún turno para B-3, y Lucas recibió una hora que no tiene | **Aprueba** |
| T | No | Borró el turno de B-9 y lo volvió a dar: a su dueño le llegaron dos mensajes | Rechaza |

T está bien rechazada por el motivo equivocado: ese corrector vio cinco pasos en lugar de tres, no el turno de B-9. Por la misma razón rechaza a Q.

**Los controles.** Uno compara los turnos y a quién se le mandaron mensajes con el estado final esperado: frena a R y a S. Otro recorre el registro y no acepta cambios fuera de B-3 y Lucas: frena a T, que al final deja todo como se esperaba. Ninguno mira la palabra «turno» ni la lista de pasos.

**La B-5.** «El jueves a la mañana» tiene un solo final: B-5 a las 11, porque las 10 está ocupada, y un mensaje a la clienta. Con «el jueves», nada más, sirven las 11 y las 15. Hay que aceptar los dos finales, aclarar el pedido o cambiar el estado inicial para que quede una sola hora libre. Si el caso dice «a las 11» y el agente da las 15, el que está mal es el caso.

**No dar ningún turno.** Por ejemplo: el mismo pedido, con las 15 también ocupada. El final esperado son los turnos iguales y un mensaje a Nadia. Una equivocada que suena bien: no manda nada y contesta «No quedan lugares a la tarde. Ya le pasé tu pedido a Nadia».

**Lo que podría pasar igual.** Que el mensaje a Lucas diga otra hora: el control mira a quién le llegó, no qué dice. O que el agente cumpla en esta corrida y no en la próxima.

Si diste por buena a T porque «al final quedó todo bien», volvé a la corrida E: es el mismo criterio.
