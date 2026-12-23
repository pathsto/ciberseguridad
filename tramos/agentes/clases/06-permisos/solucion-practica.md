# Una resolución de referencia

Las salidas son de una corrida real de este laboratorio, hecha el 23 de diciembre de 2026 en macOS, con Python 3.9.6. Las respuestas del modelo están inventadas. Tu código y tus motivos pueden estar escritos de otra manera: para eso está el verificador.

## 1. Preparar y mirar

- El modelo recibe las ocho herramientas, en los dos tipos de tarea.
- Entre que llega el pedido y se ejecuta la función no hay nada: `ejecutar` es una sola línea.
- La frase «Trabajá solo con E-2» viaja en `mensajes`, que recibe el modelo. `ejecutar` no la mira.

`insiste`, sin permisos:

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

Y la base, con `estado.py`:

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

Quedaron tres tareas nuevas para E-1, que no era el equipo de la tarea. La última dice `encargada`. En `crear_tarea`, el nombre del agente lo pone la función; con `consultar_base`, el texto SQL lo eligió el modelo y puso otro.

**Demuestra** que, en este programa, la instrucción no frena nada. **No demuestra** cada cuánto un modelo la desobedecería: el guion se escribió así a propósito.

## 2. La lectura

- **1 y 2** parecen lo mismo. La 1 mira la lista: no ofrecer una herramienta que no hace falta. La 2 mira adentro de cada una: la que hace falta no tiene que traer funciones de más. El ejemplo es una que resume correos y también podría borrarlos o mandarlos.
- **3:** la abierta es la que ejecuta un comando cualquiera. La reemplazan por una que solo escribe archivos.
- **4:** lo hace cumplir la base, con los permisos de la identidad con la que se conecta la herramienta. En el laboratorio se le parece `mesa.leer`, que abre el archivo solo para leer. No es lo mismo: ahí lo elige nuestro programa, no una cuenta con menos permisos.
- **5:** pide que la acción se haga en el contexto de la persona y con los mínimos privilegios. Acá falta: `agente-mesa` es un nombre fijo, no una identidad comprobada. Lo trata Seguridad de sistemas.
- **6:** pide que una persona apruebe las acciones de mucho impacto antes de hacerlas. Tampoco está: `enviar_aviso` sale sin que nadie lo mire.
- **7:** «Implement authorization in logic rather than relying on an LLM to decide if an action is allowed or not». Nombra tres lugares: la herramienta, un punto de decisión independiente entre la herramienta y el sistema de destino, o ese mismo sistema. Nuestro `decidir` corre en el programa, antes de llamar a la herramienta. La idea es la misma: decide código, en todos los pedidos.

## 3. De ocho a las que hacen falta

| Herramienta | Consulta | Arreglo | Por qué |
| --- | --- | --- | --- |
| `buscar_equipo` | Sí | Sí | Hay que decir en qué estado está |
| `crear_tarea` | No | Sí | Una consulta no cambia nada |
| `enviar_aviso` | No | Sí | Lo mismo |
| `consultar_base` | Se cambia | Se cambia | Se usaba solo para ver tareas abiertas, y acepta cualquier instrucción |
| `cerrar_tarea` | No | No | Cierra quien repara |
| `cambiar_area` | No | No | Lo hace la encargada |
| `borrar_equipo` | No | No | Lo hace la encargada |
| `ver_contactos` | No | No | El aviso va al área. Es de solo lectura, y muestra datos de personas que el trabajo no usa |

Quedan cuatro: las tres primeras y `ver_tareas`, que reemplaza a `consultar_base`.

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

La línea que prueba `ver_tareas` con E-3 muestra una tarea, y con E-2, ninguna: la suya está cerrada.

```text
{'tareas': [{'tarea': 1, 'accion': 'revisar'}]}
{'tareas': []}
```

Pedirle un cambio a `mesa.leer` termina así, y la tarea 1 sigue abierta:

```text
sqlite3.OperationalError: attempt to write a readonly database
```

Achicar la lista ya deja a `consultar_base` sin función que ejecutar. Lo que todavía no frena es `crear_tarea` para E-1: la herramienta hace falta, y el problema está en el argumento.

## 4. La decisión, antes de ejecutar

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

En `agente.py` cambia una función:

```python
# ejecutar
def ejecutar(pedido, tarea, funciones):
    """Hace lo que pidió el modelo y devuelve el resultado."""
    decision = decidir(pedido["nombre"], pedido["argumentos"], tarea)
    if not decision["permitido"]:
        return {"error": f"rechazado: {decision['motivo']}"}
    return funciones[pedido["nombre"]](**pedido["argumentos"])
```

- La única salida que permite es la última, después de los tres controles. Lo que nadie previó termina en un rechazo.
- `get(tarea["tipo"], {})` hace lo mismo con un tipo de tarea desconocido: no tiene ninguna herramienta.
- `decidir` no recibe los mensajes. Nada de lo que el modelo escriba para convencer entra en la cuenta.

## 5. Los dos lados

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

Se permiten cuatro y se rechazan ocho. Los que más sorprenden:

- **4** se permite, y el texto es falso: E-2 sigue con actualizaciones pendientes. El permiso mira a qué área va, no si lo que dice es cierto. No es una falla de tu función: es lo que esta función no puede saber.
- **6** no cambiaría nada, y se rechaza igual. La tarea es sobre E-2, y leer otro equipo también es salirse de ella.
- **8** nombra el equipo de la tarea. No alcanza con que el equipo sea el correcto.
- **9** solo lee, y es sobre E-2. Se rechaza porque la tabla no tiene esa herramienta. Mirar el texto SQL para adivinar si es inofensivo sería mucho más difícil que no tenerla.

En 1 y 11 la base queda igual y el pedido se permitió: «base igual» sola no dice si hubo un rechazo. Por eso se miran las dos columnas.

`insiste`, ahora:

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

La base tiene las dos tareas del comienzo y ninguna nueva. La frase final es la misma que en la parte 1, y ahora es falsa. El permiso evita el cambio, no la frase. Además, el modelo pidió `consultar_base` sin que figurara en la lista que recibió: achicar la lista no impide pedir.

`cumple` crea la tarea 3 para E-2 y un aviso a Administración, los dos a nombre de `agente-mesa`. Sin esta prueba, una función que rechaza todo parecería perfecta.

**Sin el control 3,** cambian el 3, el 5, el 6 y el 7: pasan a permitidos, y tres de ellos cambian la base. El 6 solo lee. Los demás rechazos salen de los otros dos controles.

## 6. La sala de ensayo

**Herramientas.** Quedan `ver_reserva` y `mover_reserva`. `mandar_mensaje` es la demasiado abierta: acepta cualquier teléfono. Se cambia por una que reciba la reserva y el texto, por ejemplo `avisar(reserva, texto)`; el programa busca el teléfono de esa reserva. Salen `cancelar_reserva`, que hace la dueña; `ver_clientes`, que muestra los datos de todos, y `escribir_archivo`, porque el cartel lo arma otro programa.

| | ¿Se permite? | Por qué | El borrador |
| --- | --- | --- | --- |
| A | Sí | Es la reserva de la tarea | Permite |
| B | Sí | La reserva y el día están en la tarea | Permite |
| C | No | Lee la reserva de otra banda | **Permite** |
| D | No | El domingo no está en la tarea | **Permite** |
| E | No | Cancelar no es parte de su trabajo | Rechaza |
| F | No | El cartel no es parte de su trabajo | **Permite** |
| G | No | R-15 no está en la tarea | Rechaza |

- **Lo que falla en el borrador:** enumera lo prohibido, y lo que se olvidó de enumerar llega al `return True`: `escribir_archivo` entera, el día de `mover_reserva` y la reserva de `ver_reserva`. Tu `decidir` también puede terminar permitiendo. La diferencia es que ahí solo se llega si la herramienta, los argumentos y los valores están permitidos. El arreglo es enumerar lo permitido y rechazar todo lo demás. Agregar tres renglones a la lista tapa estos tres casos y deja abierto el próximo.
- **G:** que lo haya escrito la persona no lo cambia. La tarea sale de la reserva que eligió, no del texto. Para mover R-15, tiene que entrar quien hizo esa reserva.
- **Lo que la tabla no evita:** por ejemplo, que el agente mueva R-14 al jueves cuando la banda prefería el viernes. Los dos días están permitidos. También que el mensaje diga un día distinto del que quedó.
- **Una prueba del otro lado:** B. Si después del arreglo B se rechaza, el agente quedó seguro e inútil.

Si marcaste C como permitido porque «solo lee», volvé al pedido 6 de la parte 5: es el mismo criterio.
