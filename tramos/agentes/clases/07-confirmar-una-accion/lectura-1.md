# Qué acciones esperan a una persona

## De dónde partimos

En un agente, el modelo no ejecuta nada: escribe qué herramienta (*tool*) quiere usar y con qué argumentos. El programa que lo rodea, el *harness*, decide si la ejecuta y le devuelve el resultado.

Esa decisión empieza por los **permisos**: antes de cada ejecución, el programa mira la herramienta, los argumentos y la tarea, y rechaza lo que no está permitido. Se lo pregunta a sus propias reglas, no al modelo.

Hoy sumamos una segunda pregunta. De lo que sí está permitido, ¿qué conviene que espere el sí de una persona? El orden importa: confirmar no da permiso. Si una acción está prohibida, un sí no la habilita.

## Preguntar siempre no es gratis

Podríamos frenar en cada paso. Sería fácil de programar, y tiene un costo: cada pregunta le lleva tiempo a alguien, y la que importa queda mezclada con las que no.

Tampoco sirve elegir por cómo suena el verbo. «Borrar» asusta y a veces no rompe nada. «Actualizar» suena tranquilo y puede mandar cien mensajes. Hay que mirar qué queda distinto.

## Dos preguntas

1. **¿Se puede deshacer del todo?** Quiere decir que todo vuelve a como estaba y no queda ningún rastro que le importe a alguien.
2. **¿A quién le llega antes de que se pueda corregir?** Solo a quien usa el agente, o a otras personas.

En esta clase usamos una regla corta:

| | Le llega solo a quien usa el agente | Le llega a alguien más |
| --- | --- | --- |
| **Se deshace del todo** | Sigue sin preguntar | Espera |
| **No se deshace del todo** | Espera | Espera |

Hay una sola casilla que sigue. Lo que no cambia nada, como leer un dato que el agente tiene permitido leer, también sigue: no hay nada que deshacer.

Es una regla nuestra, y se puede ser más estricto. La guía de seguridad de agentes de OWASP, una organización que publica guías abiertas de seguridad, pide aprobación explícita para las acciones de alto impacto o irreversibles. En su ejemplo de código, además, escribir un archivo también espera.

## El caso resuelto

Caso ficticio. Un centro vecinal prueba un agente que ayuda a quien atiende la secretaría.

| Acción | ¿Se deshace del todo? | ¿A quién le llega? | Decisión |
| --- | --- | --- | --- |
| Ver qué salones están libres | No cambia nada | A nadie | Sigue |
| Escribir un borrador del cartel de la semana, que ve solo la secretaría | Sí: se borra | Solo a la secretaría | Sigue |
| Borrar ese borrador, que el programa rehace igual en un segundo | Sí: se rehace | Solo a la secretaría | Sigue |
| Mandarles el cartel a los 80 socios | No: el mensaje ya salió | A los 80 | Espera |
| Cambiar el horario de yoga en la página, que se corrige en un minuto | El texto sí; que alguien lo haya leído, no | A quien lo lea en ese minuto | Espera |

Las dos filas de abajo no se parecen. Un mensaje enviado no vuelve. El horario sí se corrige, pero quien lo leyó mal ya organizó su tarde. Por eso hacen falta las dos preguntas.

Mirá también la tercera fila: borrar, en este caso, no le quita nada a nadie. Si el borrador tuviera cambios hechos a mano que el programa no puede rehacer, la respuesta sería otra.

## Lo que nadie clasificó

Mañana alguien suma una herramienta y se olvida de decidir si pregunta. ¿Qué hace el programa con ella?

Lo prudente es que **espere**. Se escribe la lista de lo que sigue sin preguntar, y todo lo que no figura ahí pregunta. Si la lista fuera la de lo peligroso, un olvido dejaría pasar la acción sin que nadie se entere. Con la otra, el olvido cuesta una pregunta de más, y esa se nota.

OWASP pide lo mismo con otras palabras: si falla la clasificación del riesgo o la comprobación del permiso, la acción no se ejecuta. En inglés se dice *fail closed*.

> **Fuente:** las acciones que piden aprobación, el ejemplo de código y *fail closed* están adaptados de «Human-in-the-Loop Controls» y «High-Impact Action Integrity Controls», en [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), del equipo de OWASP Cheat Sheet Series, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: traducción, resumen y ejemplos propios. La tabla de dos preguntas y el centro vecinal son propios.
