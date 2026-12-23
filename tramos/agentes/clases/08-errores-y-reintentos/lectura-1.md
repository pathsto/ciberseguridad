# ¿Se hizo o no se hizo?

## Un pedido que no volvió

Caso ficticio, el mismo en las tres lecturas. Una cooperativa tiene una mesa de ayuda con un agente. El ciclo de un agente, en una frase: el modelo escribe qué herramienta quiere usar, y el programa que lo rodea la ejecuta y le devuelve el resultado.

El modelo pide `crear_tarea` para actualizar el equipo E-2. El programa le manda el pedido a la mesa, que es otro sistema, y espera. Para no esperar para siempre, tiene un **timeout**: un tiempo máximo de espera. Pasan cinco segundos, no llegó nada y el programa deja de esperar.

¿Se creó la tarea? Hay más de una historia posible:

1. El pedido se perdió en el camino. No hay tarea.
2. La mesa creó la tarea y lo que se perdió fue la respuesta. Hay una tarea.
3. La mesa está atrasada y va a crear la tarea dentro de un rato. Todavía no hay, y va a haber.

El programa ve lo mismo en las tres: nada. El timeout cuenta algo del programa, que dejó de esperar. De la tarea no dice nada.

## Tres maneras de fallar

No todas las fallas dejan esa duda. La mesa de este caso promete avisar de dos maneras cuando no hizo nada:

| Qué recibe el programa | Qué se sabe | ¿Y si manda lo mismo otra vez? |
| --- | --- | --- |
| **Rechazo:** «no existe el equipo E-9» | No se hizo, y el pedido está mal | Va a dar lo mismo |
| **Ocupada:** «probá más tarde, no se hizo nada» | No se hizo, y el pedido está bien | Puede funcionar dentro de un rato |
| **Timeout:** no llegó respuesta | No se sabe si se hizo | Puede hacerlo por segunda vez |

Las dos primeras son respuestas. La tercera es la falta de una. Un programa que trata a las tres como «falló» pierde justo el dato que necesita para decidir.

Que «ocupada» quiera decir «no hice nada» es una promesa de esta mesa, escrita en su documentación. Otra herramienta puede cortar por la mitad y contestar un error parecido. Si la documentación no lo dice, tratalo como un timeout.

## Un caso resuelto

El programa pide la tarea para E-2 y hay timeout. Alguien escribió esta regla: «si algo falla, probar de nuevo». El programa prueba de nuevo y esta vez la mesa contesta `{"tarea": 2}`.

1. **Qué parece:** falló una vez y después anduvo. Una tarea.
2. **Qué dato no encaja:** el número. Al empezar no había ninguna tarea, y nadie más usa la mesa. La primera tendría que ser la 1.
3. **Qué pasó:** el primer intento sí había creado una tarea. La historia 2.
4. **Dónde se comprueba:** en la base de la mesa. Hay dos tareas para actualizar E-2.

A esto se le dice **repetir a ciegas**: volver a mandar una acción sin saber si la anterior se hizo. Con una tarea repetida, alguien va dos veces a la misma oficina. Con un pago, sale el dinero dos veces.

La regla anduvo bien con «ocupada». El problema fue usarla igual para todo.

Antes del chequeo, tapá la tabla y decí de memoria qué se sabe en cada una de las tres fallas.

> **Fuente:** que un timeout no quiere decir que la acción no se hizo, de [Timeouts, retries, and backoff with jitter](https://builder.aws.com/content/3EumjoZascWd1oZiEgL8ORlv3qE/timeouts-retries-and-backoff-with-jitter), en AWS Builder Center, en inglés y solo enlazado. La mesa, sus tres avisos y el caso son propios.
