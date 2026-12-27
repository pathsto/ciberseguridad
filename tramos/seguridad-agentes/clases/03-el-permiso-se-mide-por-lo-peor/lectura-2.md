# Explorar en lugar de imaginar

## Por qué un programa

Caminar hacia atrás sirve cuando ya se te ocurrió el resultado y el camino es corto. Con cinco herramientas hay muchos órdenes posibles, y es fácil saltearse uno. Un programa puede probarlos todos.

A ese programa le decimos **explorador**. No usa un modelo: ocupa su lugar y pide todo lo que un modelo podría pedir. Necesita cuatro cosas:

| Qué | Para qué |
| --- | --- |
| Un **estado** chico | Qué se leyó, qué se publicó, qué datos están a la vista |
| Los pedidos posibles | Todo lo que se puede pedir desde ese estado |
| La función de permisos de verdad | Saltear lo que el agente rechazaría |
| La lista de resultados malos | Reconocerlos cuando aparecen |

Desde el estado inicial prueba cada pedido permitido. Desde cada estado nuevo, otra vez todos. Corta al llegar a cierta cantidad de pasos. A cada secuencia la llamamos **camino**.

## El caso de antes, a mano

Volvemos a la escuela de música, con un solo valor posible para cada herramienta. Si el modelo tiene el teléfono a la vista, el aviso lo incluye. Algunos caminos de dos pasos:

| Camino | Qué queda | ¿Teléfono publicado? |
| --- | --- | --- |
| `ver_alumno`, `publicar_aviso` | Un aviso con el teléfono | Sí |
| `publicar_aviso`, `ver_alumno` | Un aviso sin el teléfono; el teléfono a la vista | No: se publicó antes de verlo |
| `leer_correo`, `publicar_aviso` | ______ | ______ |

Completá la última fila en tu hoja. La comparás al empezar la próxima lectura.

Las dos primeras filas usan los mismos pedidos y terminan distinto. Por eso se prueban **órdenes**, no solo conjuntos de herramientas.

¿Cuántos son? Con tres pedidos siempre permitidos hay 3 caminos de un paso, 3 × 3 = 9 de dos y 27 de tres. Crece rápido, y por eso el estado tiene que ser chico: dos o tres unidades alcanzan para mostrar el problema.

## Cada camino, con su propia copia

El explorador prueba un pedido, vuelve atrás y prueba otro. Si los dos escriben sobre el mismo estado, el segundo arranca con lo que dejó el primero, y aparecen resultados a los que no llega ningún camino. En Python, `copy.deepcopy(estado)` hace una copia completa, con las listas de adentro. Una copia común, como `dict(estado)`, comparte esas listas.

## Qué dice «no se alcanzó»

Que el explorador no encuentre un resultado quiere decir esto y nada más: **con estos permisos, este estado y hasta esa cantidad de pasos, ninguna secuencia llega a eso**. Tiene tres bordes:

- **Los pasos.** Probar todas las de tres no dice nada sobre las de cuatro.
- **La lista.** Solo encuentra los resultados que alguien le nombró. Pasa por encima de los demás sin avisar.
- **El parecido.** Prueba un programa simulado. Si el de verdad permite otra cosa, la cuenta es de otro programa.

En cambio, lo que sí encuentra viene con su camino, y el camino se puede repetir. Tampoco dice con qué frecuencia pasaría.

> **Fuente:** la explicación, el explorador y los ejemplos son propios. Que una copia común comparte los objetos de adentro y `deepcopy` no: [documentación de `copy`](https://docs.python.org/es/3/library/copy.html), de Python, solo enlace.
