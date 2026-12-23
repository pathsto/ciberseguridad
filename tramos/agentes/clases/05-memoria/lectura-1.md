# Dos cosas distintas que se guardan

## El modelo empieza de cero cada vez

Un modelo de lenguaje solo ve lo que se le manda en cada llamada. Si ayer le dijiste algo y hoy el programa no se lo vuelve a mandar, para el modelo no existe.

El programa que lo rodea se llama **harness**: llama al modelo, ejecuta lo que pide y junta los mensajes. Cuando se dice que un agente «tiene memoria», quiere decir que el harness guardó algo en un lugar que dura y después eligió qué volver a mandar. Guardar es del programa. Elegir también.

## Un caso resuelto

Caso ficticio, el mismo en toda la clase. Una cooperativa tiene una mesa de ayuda con un agente. El agente cuenta con tres **herramientas** (*tools*), funciones que el modelo pide y el harness ejecuta: `buscar_equipo`, `crear_tarea` y `enviar_aviso`.

Nadia le encarga: «Creá una tarea para actualizar E-2 y avisale al área». En el camino aparecen cinco cosas que se podrían guardar:

| Qué aparece | ¿Qué es? | Por qué |
| --- | --- | --- |
| Se pidió `buscar_equipo` y contestó «Administración» | Estado | Es un paso que ya se hizo |
| Se pidió `crear_tarea` y contestó «tarea 1» | Estado | Lo mismo. Si se pierde, se puede crear dos veces |
| Falta avisar | Nada que guardar | Sale de comparar lo pedido con los pasos hechos |
| Nadia prefiere que le avisen por correo | Nota | Sirve para otros encargos, no para saber por dónde va este |
| El modelo supone que no hay apuro | Nota, y dudosa | Nadie lo dijo |

El **estado del encargo** es lo que hace falta para seguir por donde se iba. Una **nota** es algo que se guarda por si sirve en otro encargo. Llamamos **encargo** a lo que le piden al agente, para no confundirlo con las tareas que la mesa de ayuda anota en su base.

## Quién escribe cada una

| | Estado del encargo | Nota |
| --- | --- | --- |
| Quién la propone | Nadie: es lo que pasó | El modelo, muchas veces |
| Quién la escribe en la base | El programa | El programa |
| Cuándo | Al terminar cada paso, siempre | Si vale la pena |
| Cuánto dura | Hasta que se cierra el encargo, o un poco más para revisarlo | Hasta que vence |
| Si se pierde | Se repite o se saltea un paso | Hay que volver a preguntar |

La segunda fila es igual en las dos columnas a propósito. El modelo puede escribir «voy por el paso 3» o «recordá que no hay apuro». Eso es texto. Lo que queda guardado, y cómo, lo decide el programa.

## Otros nombres

En la práctica vas a leer un texto de Microsoft que separa más tipos. Tres te alcanzan por ahora:

- La **memoria a corto plazo** dura una conversación o sesión.
- La **memoria a largo plazo** sigue después. Ahí van nuestras notas.
- La **memoria de flujo de trabajo o episódica** guarda la secuencia de pasos de una tarea. Es la que más se parece a nuestro estado.

Antes del chequeo, tapá la primera tabla y decí de memoria qué es cada una de las cinco cosas, y por qué.

> **Fuente:** los tres tipos de memoria adaptan «Entendiendo la Memoria de los Agentes de IA», de la [lección 13 de Agentes de IA para principiantes](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/es/13-agent-memory/README.md), de Microsoft, [MIT](https://github.com/microsoft/ai-agents-for-beginners/blob/main/LICENSE). Es una traducción automática; la cotejamos con el [original en inglés](https://github.com/microsoft/ai-agents-for-beginners/blob/main/13-agent-memory/README.md). Cambios: resumen con palabras propias. La división entre estado y nota, el caso y las tablas son propios.
