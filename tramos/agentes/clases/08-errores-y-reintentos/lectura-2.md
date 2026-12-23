# Esperar, corregir, preguntar o derivar

## Las preguntas, en orden

Cuando una acción falla, el programa tiene cuatro salidas. Estas preguntas eligen una:

1. **¿La herramienta dijo que el pedido está mal?** → **Corregir.** El motivo vuelve al modelo como resultado, y el modelo puede pedir otra cosa. Mandar lo mismo no sirve.
2. **¿Dijo que no hizo nada y que puede andar más tarde?** → **Esperar y repetir.**
3. **¿No se sabe si se hizo?** Entonces, ¿hacerlo dos veces deja lo mismo que hacerlo una?
   - Sí → **Esperar y repetir.**
   - No, pero se puede consultar cómo quedó → **Preguntar por el estado.**
4. **¿Nada de lo anterior se puede, o ya se intentó demasiado?** → **Derivar a una persona**, con lo que se sabe y lo que no.

## Cuando repetir da lo mismo

Una acción es **idempotente** (*idempotent*) si hacerla varias veces tiene el mismo efecto buscado que hacerla una.

- «Poné el estado de la tarea 5 en *terminada*» lo es: la segunda vez ya estaba terminada.
- «Creá una tarea» no lo es: cada vez agrega otra.
- Leer no cambia nada, así que repetir una consulta no duplica nada.

El §9.2.2 del RFC 9110, el documento que define HTTP, usa esta idea para decir qué puede repetir solo un programa cuando se corta la conexión. Lo vas a leer en la práctica.

## Esperar tiene reglas

Si la mesa está ocupada y cien programas insisten sin pausa, la ocupan más. Por eso:

- **Se espera entre un intento y otro, y cada vez más.** Por ejemplo, 1, 2 y 4 segundos. Se lo llama *backoff*.
- **Hay un tope.** En esta clase, cuatro intentos en total. Es una elección nuestra: el factor 9 de 12-Factor Agents habla de unos tres.
- **Repite uno solo.** Si el programa intenta cuatro veces y el modelo, al recibir el error, pide lo mismo cuatro veces, son dieciséis.

## Preguntar tiene un límite

Preguntar por el estado es leer: «¿hay una tarea para esto?». Si aparece, se hizo. Si no aparece, falta la historia 3 de la lectura anterior: el pedido puede estar atrasado y llegar después. «No está» quiere decir «no está ahora».

También hay que poder reconocerla. Si la mesa tiene tres tareas para actualizar E-2, ¿cuál es la tuya? La lectura que sigue lo resuelve.

## Un caso para completar

La mesa tiene otra herramienta, `enviar_aviso`, que manda un mensaje al teléfono de un área. No guarda copia, no hay ninguna consulta sobre lo enviado y la documentación no dice nada sobre repetir. Recepción suma un equipo a su cuenta por cada mensaje que recibe. El programa pide avisarle «Entró un equipo más para reparar», y hay timeout.

| Pregunta | Respuesta |
| --- | --- |
| 1. ¿Dijo que el pedido está mal? | No: no dijo nada |
| 2. ¿Dijo que no hizo nada? | No |
| 3. ¿Hacerlo dos veces deja lo mismo que una? | ______ |
| 3. ¿Se puede consultar cómo quedó? | ______ |
| Entonces | ______ |

Completala en papel. Después escribí la frase que le mandarías a la persona. Una pista: «no se pudo avisar» afirma algo que el programa no sabe.

> **Fuente:** la definición de idempotente y cuándo repetir, del [§9.2.2 del RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2), de Roy Fielding, Mark Nottingham y Julian Reschke, solo enlazado. Las esperas que crecen, el tope y las repeticiones que se multiplican, de [Timeouts, retries, and backoff with jitter](https://builder.aws.com/content/3EumjoZascWd1oZiEgL8ORlv3qE/timeouts-retries-and-backoff-with-jitter), en AWS Builder Center, solo enlazado. Contar los errores y derivar a una persona adapta el [factor 9 de 12-Factor Agents](https://github.com/humanlayer/12-factor-agents/blob/main/content/factor-09-compact-errors.md), de HumanLayer, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen con palabras propias. El orden de las preguntas y los casos son propios.
