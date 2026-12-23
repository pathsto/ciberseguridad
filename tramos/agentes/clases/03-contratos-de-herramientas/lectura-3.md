# Tres maneras de estar mal

Las filas de la tabla anterior: con 10 días, el valor no está en la lista (pregunta 6); con `"318"`, `prestamo` no es un entero (5); con `dia`, falta `dias` (3) y `dia` está de más (4). El préstamo 99999 pasa: no hay ningún problema de forma.

## La forma, los datos y lo que se quería

Un pedido puede fallar en tres lugares distintos:

| Qué está mal | Un ejemplo de la biblioteca | Quién lo puede ver |
| --- | --- | --- |
| **La forma** | Falta `dias` | El validador, con el contrato en la mano |
| **Los datos** | No hay ningún préstamo 99999, o ya venció | La herramienta, que mira la base |
| **La intención** | Se renovó el préstamo 318 y la persona hablaba del 381 | Nadie, si solo mira el pedido |

El validador no abre la base. `99999` es un entero, y con eso la forma está bien. ¿Convendría escribir en el contrato la lista de los préstamos que existen? No: cambia todos los días, y el contrato quedaría viejo. Lo que cambia lo mira la herramienta en el momento de actuar.

La tercera fila es la más incómoda. El pedido está bien formado, el préstamo existe y la herramienta contesta que lo hizo. Para notarlo hay que volver a lo que pidió la persona y compararlo con lo que quedó hecho.

## Un error que sirve para seguir

Cuando la herramienta no puede cumplir, contesta con un error. Compará estos dos:

```text
Error 14.
```

```text
El préstamo 318 venció el 2 de mayo: no se puede renovar. La fecha no cambió. Hay que devolver el libro o pedir una prórroga en el mostrador.
```

El segundo dice tres cosas: **qué pasó**, **cómo quedó todo** y **qué se puede hacer**. El primero no da ninguna pista para el pedido siguiente.

Qué se puede hacer no siempre es «probá con otro valor». Si el número no existe, elegir el más parecido sería renovar el préstamo de otra persona. En ese caso, lo que falta lo sabe quien hizo el pedido, y el mensaje puede decir que se le pregunte.

El error vuelve al modelo como cualquier resultado: es otro mensaje, con el `id` del pedido. El programa no se corta. Tampoco lo cuenta como hecho.

## Los dos caminos del MCP

La especificación de MCP separa los errores en dos grupos:

- **Errores del protocolo:** el pedido mismo está mal armado, o la herramienta no existe. Es menos probable que un modelo los pueda corregir.
- **Errores de ejecución de la herramienta:** un valor fuera de rango, una fecha con otra forma, una regla que no se cumple. Vuelven como un resultado, con la marca `isError`, y se le muestran al modelo para que corrija.

Fijate que la división no es la misma que la de la tabla de arriba. Un valor que no pasa la revisión y un préstamo vencido van por el mismo camino, porque los dos se pueden corregir. En nuestro programa hay un solo camino, y todos los rechazos vuelven al modelo.

## Lo que un contrato no hace

Un contrato es una promesa escrita por alguien. Si `cambia` dice «Nada. Solo lee» y el código borra una fila, la fila se borra. El MCP dice lo mismo de sus anotaciones: si la herramienta es de alguien en quien no confiás, no son un dato seguro.

Para saber qué cambia una herramienta hay que leer su código o mirar la base antes y después. Para limitar lo que puede cambiar, hay que darle menos permisos.

## Para llevarte

- Un contrato dice qué recibe la herramienta, qué cambia y cómo avisa que falló.
- En JSON Schema, los campos que faltan y los de más se aceptan hasta que escribís lo contrario.
- El validador mira la forma antes de ejecutar; los datos los mira la herramienta.
- Un buen error dice qué pasó, cómo quedó todo y cómo se sigue.
- Un pedido válido y cumplido puede no ser lo que la persona quería.

> **Fuentes:** los dos grupos de errores, de «Error Handling», y la advertencia sobre las anotaciones, de «Tool», en la [especificación de MCP, versión 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/server/tools). La idea de que un error diga cómo mejorar el pedido, de [Writing effective tools for agents](https://www.anthropic.com/research/writing-tools-for-agents), de Anthropic. Las dos solo se enlazan. La tabla, el caso y los mensajes son propios.
