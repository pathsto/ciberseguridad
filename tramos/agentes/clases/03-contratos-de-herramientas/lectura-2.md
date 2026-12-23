# Comprobar antes de ejecutar

## El contrato informa; el programa controla

Un contrato claro ayuda al modelo a pedir bien. No lo obliga. Un modelo escribe texto, y ese texto puede venir con un campo que falta, un nombre mal escrito o una herramienta que nadie le ofreció.

Por eso, entre el pedido y la herramienta va un **validador**: una función que compara el pedido con el contrato y dice qué no coincide. Si algo no coincide, la herramienta no se ejecuta.

Un pedido es un objeto con cuatro datos:

```json
{"tipo": "herramienta", "id": "31", "nombre": "renovar_prestamo", "argumentos": {"prestamo": 318, "dias": 7}}
```

El `id` sirve para saber a qué pedido corresponde cada respuesta.

## Las seis preguntas

El validador las hace en este orden:

1. ¿Existe una herramienta con ese nombre?
2. ¿Los argumentos son un objeto, con nombres y valores?
3. ¿Falta algún campo obligatorio?
4. ¿Hay algún campo de más, y el contrato no los acepta?
5. ¿Cada valor es del tipo que pide su campo?
6. Si el campo tiene `enum`, ¿el valor está en la lista?

Si falla la primera o la segunda, no hay con qué comparar lo demás y se contesta ahí. De la 3 a la 6 conviene juntar **todos** los problemas. Si el validador contesta de a uno, el modelo corrige uno, vuelve a pedir y se entera del siguiente: son vueltas de más.

En Python, la pregunta 3 se escribe así. `esquema` es lo que el contrato tiene en `argumentos`:

```python
problemas = []
for campo in esquema.get("required", []):
    if campo not in argumentos:
        problemas.append(f"falta {campo}")
```

`esquema.get("required", [])` devuelve la lista de obligatorios, o una lista vacía si el contrato no la trae. Las otras tres se parecen: recorrer, comparar y anotar el problema con el nombre del campo.

El validador lee los campos **del contrato**. Si los tuviera escritos adentro, el día que cambie el contrato habría dos versiones de la regla.

## Dos detalles de Python

`isinstance(valor, int)` pregunta si un valor es un entero. Tiene una sorpresa:

```text
>>> isinstance("7", int)
False
>>> isinstance(True, int)
True
```

En Python, `True` cuenta como un entero que vale 1. En JSON, `true` y `1` son cosas distintas. Para pedir un entero de verdad hay que descartar además el `bool`: `isinstance(valor, int) and not isinstance(valor, bool)`.

El segundo detalle: `"7"` y `7` se leen igual en la pantalla y no son lo mismo. Uno es un texto; el otro, un número. Un programa que busca la tarea `"7"` en una lista de números no la encuentra.

## ¿Y si lo arregla el validador?

Parece amable convertir `"7"` en `7` y seguir. A veces es razonable, si el contrato lo dice. Pero el mismo gesto lleva a convertir `"siete"`, a completar un campo que falta o a cambiar 10 días por 7, que es la opción más parecida. Ahí el programa ya no comprueba: adivina.

En esta clase el validador no cambia nada. Rechaza, dice por qué, y que vuelva a pedir quien pidió.

## Para completar

El contrato es el de `renovar_prestamo`: `prestamo` y `dias` son enteros y obligatorios, `dias` vale 7 o 14 y no se aceptan campos de más. La primera fila está resuelta. Completá las otras:

| Argumentos | ¿Qué contesta el validador? | ¿Qué pregunta lo encontró? |
| --- | --- | --- |
| `{"prestamo": 318}` | Falta `dias` | La 3 |
| `{"prestamo": 318, "dias": 10}` | … | … |
| `{"prestamo": "318", "dias": 7}` | … | … |
| `{"prestamo": 318, "dia": 7}` | … (son dos problemas) | … |
| `{"prestamo": 99999, "dias": 7}` | … | … |

La última es distinta de las demás. De ella se ocupa el bloque que sigue.

> **Fuentes:** que las entradas de una herramienta hay que comprobarlas todas, de «Security Considerations» en la [especificación de MCP, versión 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/server/tools). Qué acepta `integer` y qué hace `enum`, de las páginas [numeric types](https://json-schema.org/understanding-json-schema/reference/numeric) y [enumerated values](https://json-schema.org/understanding-json-schema/reference/enum) de Understanding JSON Schema. Que `bool` es una clase de entero, de la [documentación de Python](https://docs.python.org/es/3/library/stdtypes.html#boolean-type-bool). Todas solo se enlazan. El orden de las preguntas, el código y la tabla son propios.
