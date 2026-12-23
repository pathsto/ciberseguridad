# Una resolución de referencia

Tus textos y los nombres de tus variables pueden ser otros. Lo que se compara es qué acepta y qué rechaza cada contrato, y por qué.

## 1. Las lecturas

**MCP.**

- Son optativos `title`, `description`, `icons`, `outputSchema` y `annotations`. El que no conviene dejar afuera es `description`: es lo que le dice al modelo cuándo usar la herramienta.
- Recomienda `{ "type": "object", "additionalProperties": false }`, que acepta solo un objeto vacío. La otra forma, `{ "type": "object" }`, acepta cualquier objeto, con lo que sea adentro.
- La herramienta que no existe es un error del **protocolo**. Un dato obligatorio que falta es un problema al validar la entrada, y eso va con los errores de **ejecución de la herramienta**, que vuelven para que el modelo corrija. Los ejemplos que da la página son una fecha con otra forma y un valor fuera de rango.

**JSON Schema.**

- Por defecto, un campo que falta es válido y uno de más también.
- El objeto vacío es válido porque `properties` dice cómo tiene que ser cada campo **si está**. Nada lo vuelve obligatorio.

**Lo que esto no demuestra:** que un programa cualquiera use estas reglas. Hay que mirar qué valida.

## 2. Los contratos

`buscar_equipo` no cambia nada. `crear_tarea` agrega una fila, que alguien puede corregir después. `enviar_aviso` no se deshace: el mensaje ya salió. Dos llamadas iguales a `crear_tarea` dejan dos tareas, y conviene que el contrato lo diga.

```json
[
  {
    "nombre": "buscar_equipo",
    "descripcion": "Dice qué es un equipo de la cooperativa y quién es su responsable. Sirve cuando ya se tiene el número del equipo.",
    "cambia": "Nada. Solo lee.",
    "si_falla": "Si el equipo no existe, contesta con un error que dice qué números hay.",
    "argumentos": {
      "type": "object",
      "properties": {
        "equipo": {
          "type": "string",
          "description": "El número del equipo, con la E y el guion. Por ejemplo, E-3."
        }
      },
      "required": ["equipo"],
      "additionalProperties": false
    }
  },
  {
    "nombre": "crear_tarea",
    "descripcion": "Anota un trabajo pendiente sobre un equipo de la cooperativa y devuelve el número de la tarea. No hace el trabajo ni le avisa a nadie.",
    "cambia": "Agrega una tarea a la base. Cada llamada agrega otra, aunque los datos se repitan.",
    "si_falla": "Si el equipo no existe, contesta con un error y no crea la tarea.",
    "argumentos": {
      "type": "object",
      "properties": {
        "equipo": {
          "type": "string",
          "description": "El número del equipo, con la E y el guion. Por ejemplo, E-3."
        },
        "accion": {
          "type": "string",
          "enum": ["revisar", "actualizar", "reemplazar"],
          "description": "Qué hay que hacer. Si la persona no lo dijo, hay que preguntárselo."
        },
        "detalle": {
          "type": "string",
          "description": "Optativo. Lo que contó la persona, en una frase."
        }
      },
      "required": ["equipo", "accion"],
      "additionalProperties": false
    }
  },
  {
    "nombre": "enviar_aviso",
    "descripcion": "Le manda un mensaje corto al responsable del equipo de una tarea que ya existe. El destinatario no se elige.",
    "cambia": "Envía el mensaje. No se puede deshacer. Cada llamada envía otro.",
    "si_falla": "Si la tarea no existe, contesta con un error y no envía nada.",
    "argumentos": {
      "type": "object",
      "properties": {
        "tarea": {
          "type": "integer",
          "description": "El número que devolvió crear_tarea, sin comillas. Por ejemplo, 7."
        },
        "texto": {
          "type": "string",
          "description": "El mensaje completo, como lo va a leer la persona."
        }
      },
      "required": ["tarea", "texto"],
      "additionalProperties": false
    }
  }
]
```

También vale agregar reglas ciertas, como `"pattern": "^E-[0-9]+$"` en el equipo, o `"minimum": 1` en la tarea. El validador de la parte 4 no las mira: por ahora son una explicación más.

**La lista de equipos no va en el contrato** porque cambia. Si entra el E-5 y nadie toca el archivo, el contrato rechazaría un equipo que existe. Las tres acciones sí van: son una decisión de la cooperativa, no un dato que se mueve solo.

**Si te quedó una marca:**

- «sin acción», «sin texto» u otro «sin…»: falta ese campo en `required`.
- «revisar, sin detalle»: pusiste `detalle` como obligatorio.
- «un campo de más»: falta `"additionalProperties": false`, al lado de `properties` y no adentro.
- «un equipo que la base no tiene»: escribiste la lista de equipos en un `enum`.
- «la tarea con decimales»: usaste `number` en lugar de `integer`.

**Lo que esto no demuestra:** que tus descripciones se entiendan. El programa solo mira que no estén vacías.

## 3. Sin validador

| Pedido | ¿Pasa la forma? | Si se ejecuta igual |
| --- | --- | --- |
| 1 | Sí | Contesta bien |
| 2 | No: falta `accion` | Se corta con `TypeError` |
| 3 | Sí. `detalle` es optativo y está bien que venga | Crea la tarea 8 |
| 4 | No: `tarea` es `"7"`, un texto | La herramienta dice que no existe la tarea 7 |
| 5 | No: no hay una herramienta `borrar_equipo` | No llega a ejecutarse: esa pregunta ya estaba hecha |
| 6 | **Sí**: `E-9` es un texto, como pide el contrato | La herramienta contesta que no existe |
| 7 | No: `formatear` no está en el `enum` | **Crea la tarea 9: formatear la computadora del mostrador** |
| 8 | No: `urgente` no está en el contrato | Se corta con `TypeError` |
| 9 | No, por dos motivos: falta `accion` y `acion` está de más | Se corta con `TypeError` |
| 10 | Sí | Crea una tarea sobre el E-3 |

- Python frena los que no coinciden con la función: el 2, el 8 y el 9. El mensaje habla de funciones y argumentos de Python: le sirve a quien programa. Y sin alguien que lo atrape, corta el programa entero.
- El 7 se cumplió igual. Nadie pidió formatear nada, y quedó anotado como un trabajo para hacer.
- En el 4, el mensaje es cierto para el programa y confunde a quien lo lee: hay una tarea `7`, y se buscó `"7"`.

El error más probable es dar por malo el 6. El equipo no existe, pero eso no se ve en la forma: hace falta mirar la base.

## 4. El validador

```python
def es_del_tipo(valor, tipo):
    """Dice si un valor es del tipo que pide el contrato: "string" o "integer"."""
    if tipo == "string":
        return isinstance(valor, str)
    if tipo == "integer":
        return isinstance(valor, int) and not isinstance(valor, bool)
    return True


def revisar(pedido, contratos):
    """Devuelve una lista con todos los problemas. Si está vacía, la forma está bien."""
    # 1. ¿Existe una herramienta con ese nombre?
    contrato = None
    for uno in contratos:
        if uno["nombre"] == pedido.get("nombre"):
            contrato = uno
    if contrato is None:
        return [f"no hay una herramienta llamada {pedido.get('nombre')}"]

    # 2. ¿Los argumentos son un objeto, con nombres y valores?
    argumentos = pedido.get("argumentos")
    if not isinstance(argumentos, dict):
        return ["argumentos tiene que ser un objeto"]

    esquema = contrato["argumentos"]
    propiedades = esquema.get("properties", {})
    obligatorios = esquema.get("required", [])
    problemas = []

    for campo in obligatorios:
        if campo not in argumentos:
            problemas.append(f"falta {campo}")

    if esquema.get("additionalProperties") is False:
        for campo in argumentos:
            if campo not in propiedades:
                problemas.append(f"{campo} no está en el contrato")

    for campo, valor in argumentos.items():
        if campo in propiedades:
            regla = propiedades[campo]
            if "type" in regla and not es_del_tipo(valor, regla["type"]):
                problemas.append(f"{campo} tiene que ser {regla['type']}")
            elif "enum" in regla and valor not in regla["enum"]:
                problemas.append(f"{campo} tiene que ser uno de estos: {', '.join(map(str, regla['enum']))}")

    return problemas
```

De los 13 casos quedan 10 con el paso 3, 8 con el paso 4, 3 con el paso 5 y ninguno con el 6. Si hiciste los pasos en otro orden, las cuentas del medio son otras.

El `elif` evita decir dos veces lo mismo: si `accion` es un número, ya se dijo que no es un texto. Con dos `if` separados también está bien.

**Si te quedó una marca:**

- «uno con true donde va un entero»: falta descartar `bool`.
- «una sin required ni additionalProperties»: usaste `esquema["required"]`, que se corta si no está, o rechazaste campos de más sin mirar qué dice el contrato.
- «uno con el nombre del campo mal escrito»: tiene dos problemas y tu lista trae uno.
- «otra herramienta…»: escribiste adentro los nombres de la mesa de ayuda.

**Lo que esto no demuestra:** que tu validador entienda todo JSON Schema. Entiende cinco palabras, y en una es más estricto: para JSON Schema, `7.0` es un entero; para `isinstance`, no. El verificador no prueba ese valor.

## 5. Con validador

Pasan la forma cuatro: el 1, el 3, el 6 y el 10. Se rechazan seis: el 2, el 4, el 5, el 7, el 8 y el 9. En la base quedan la tarea 7, que ya estaba; la 8, actualizar el E-1; y la 9, revisar el E-3. **Ya no está la de formatear.** No salió ningún aviso.

- **El 6** lo frenó la herramienta. Dice que no hay un E-9, que no se creó nada y que se confirme el número con quien lo pidió. No propone elegir otro equipo.
- **El 10** creó una tarea para revisar la notebook del depósito, el E-3. Raúl había hablado de la impresora, la E-4. El pedido tiene la forma correcta, el equipo existe y la acción vale. El contrato no sabe qué dijo Raúl. Para verlo hay que comparar su frase con la tarea que quedó.
- **El ciclo** tiene seis mensajes: la persona, el modelo, la herramienta, el modelo, la herramienta y el modelo. En la base no se agrega nada. No demuestra que un modelo de verdad corregiría su pedido: el guion estaba escrito antes de empezar. Demuestra por dónde vuelve cada error.
- **El aviso vacío** sale: `""` es un texto. Con `"minLength": 1` en el contrato, **sale igual**, porque tu validador no mira esa palabra. Una regla escrita que nadie comprueba no frena nada. Para que cuente hay que sumar un paso, por ejemplo este, antes del que mira el `enum`:

```python
            elif len(str(valor)) < regla.get("minLength", 0):
                problemas.append(f"{campo} es demasiado corto")
```

## 6. El vivero

| | El validador | El programa |
| --- | --- | --- |
| 1 | Pasa: `10` es un entero | Riega 10 **segundos**, no 10 minutos |
| 2 | Pasa: `minutos` está de más, pero el contrato no lo prohíbe, y `tiempo` no es obligatorio | Usa 900 segundos: riega 15 minutos, no 5 |
| 3 | Rechaza: `este` no está en el `enum` | No riega |
| 4 | Pasa | Contesta «Error 3» y no riega |
| 5 | Pasa | Riega 10 minutos, como se pidió |

**La nota.** Es cierto que el validador aceptó el 1 y el 2 y que los dos salieron mal. Es falso que esté mal programado: contestó lo que dice el contrato. En ningún lugar dice que `tiempo` va en segundos, que es obligatorio ni que no se aceptan otros campos. Escribir de nuevo el validador, con el mismo contrato, daría lo mismo. El problema está en el **contrato**.

**El contrato corregido.** Una versión:

```json
{
  "nombre": "regar",
  "descripcion": "Riega ahora un sector del vivero. No programa riegos para más tarde.",
  "cambia": "Abre la válvula del sector y la cierra al terminar. El agua usada no se recupera.",
  "si_falla": "Si se piden más de 1800 segundos, contesta con un error y no abre la válvula.",
  "argumentos": {
    "type": "object",
    "properties": {
      "sector": { "type": "string", "enum": ["norte", "sur"], "description": "El sector que se riega." },
      "segundos": { "type": "integer", "description": "Cuánto dura el riego, en segundos. 10 minutos son 600." }
    },
    "required": ["sector", "segundos"],
    "additionalProperties": false
  }
}
```

El programa tiene que leer entonces `segundos`. También vale dejar `tiempo` y explicar la unidad, o pedir `minutos` y que el programa haga la cuenta. Y vale dejar el tiempo optativo, si el contrato dice que en ese caso son 15 minutos.

**El mensaje:** «Pediste 3600 segundos y el máximo es 1800, media hora. No se abrió ninguna válvula. Pedí menos tiempo o preguntale a la persona si quiere dos riegos».

**Qué cambiaría.** Depende de tu contrato, porque los pedidos ya están escritos. El 3 se rechaza siempre. Con `"additionalProperties": false` y el campo del tiempo obligatorio:

- **Si el campo se llama `segundos`,** se rechazan también los otros cuatro: ninguno lo trae.
- **Si se llama `minutos`,** el 2 pasa y riega los 5 minutos pedidos. El 1, el 4 y el 5 se rechazan.
- **Si seguiste con `tiempo`,** se rechaza el 2. El 1 vuelve a pasar y a regar 10 segundos: explicar la unidad ayuda a quien escribe el próximo pedido, no cambia uno ya escrito.

**Lo que no se puede saber del 5:** si quien lo escribió conocía la unidad o acertó de casualidad. El contrato no la dice.

El error más tentador es arreglar el validador, porque es el último que dijo que sí.

## Optativo

A la respuesta inventada, el validador le contesta que `tarea` tiene que ser un entero. Primero hacía falta crear la tarea y usar el número que devuelve. Lo dice la descripción de `tarea`, si escribiste de dónde sale ese número. Con el asistente que uses, el resultado puede ser otro.
