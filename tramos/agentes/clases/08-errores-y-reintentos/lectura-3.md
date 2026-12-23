# Una clave por paso

La tabla anterior: repetir el aviso no deja lo mismo, porque Recepción sumaría dos equipos, y no hay dónde consultar. Se deriva. Una frase posible: «Pedí avisarle a Recepción que entró un equipo más y no tuve respuesta. No sé si les llegó. ¿Les podés preguntar?».

## Que la mesa reconozca el pedido

Crear una tarea no es idempotente. Se puede lograr que repetir el pedido no duplique, si la mesa sabe que es el mismo. Para eso, cada pedido lleva una **clave**: un texto único que dice «soy este paso».

Hacen falta los dos lados:

| Quién | Qué hace |
| --- | --- |
| **El programa** | Crea la clave, la guarda **antes** del primer intento y manda la misma en cada repetición |
| **La mesa** | Guarda la clave junto con la tarea. Si llega una que ya tiene, no crea otra: devuelve la tarea que ya estaba |

Con eso, el timeout deja de dar miedo. Si la tarea no se había creado, el segundo intento la crea. Si ya estaba, la mesa contesta su número. En los dos casos queda una.

En la web existe un lugar para mandarla: la cabecera `Idempotency-Key`. Todavía no es un estándar, y cada servicio dice si la acepta y cómo.

## Por qué antes

Si el programa manda el pedido y se corta la luz, al volver tiene que mandar **la misma** clave. Si la había dejado solo en la memoria, se perdió. Crea otra, y para la mesa es un pedido nuevo: dos tareas. Por eso va primero a la base del programa y después al pedido.

## Por qué en la base de la mesa

La columna `clave` lleva `UNIQUE`: la base rechaza una fila si ese valor ya está en otra. La regla la cumple la base, aunque lleguen dos pedidos a la vez.

`UNIQUE` sola no alcanza para que el reintento salga bien. La base rechaza la segunda fila con un error, `IntegrityError`. Si la mesa lo deja pasar, el programa cree que falló algo que ya estaba hecho. Hay que atraparlo y contestar la tarea que existe.

Y tiene un hueco: en SQLite, una clave que falta (`NULL`) se considera distinta de cualquier otra. Pedidos sin clave entran todos.

## La clave nombra el paso, no el contenido

Alguien propone ahorrarse la clave: «si el equipo y la acción son iguales, es la misma tarea». Pero una persona puede pedir que limpien E-1 hoy y otra vez el viernes. Son dos tareas legítimas con el mismo contenido, y esa regla borraría una.

La clave se arma con **qué paso es**: esta corrida, este número de paso. Otro paso, otra clave, aunque pida lo mismo.

El `id` que trae el pedido del modelo no sirve solo: en otra corrida también puede haber un pedido con `id` `"1"`.

## Quién repite

El programa, adentro del mismo paso. Si le devuelve al modelo «falló» después de un timeout y el modelo lo pide otra vez, eso es un paso nuevo, con otra clave: dos tareas. Con un timeout, el programa resuelve la duda antes de contestarle al modelo. Si no puede, deriva.

## Para decidir

Caso ficticio. El agente de una editorial le encarga a una imprenta 200 ejemplares de un libro y hay timeout. La imprenta acepta claves, y las olvida a las 24 horas. El programa estuvo cortado todo el fin de semana y recién vuelve el lunes. Antes de seguir, escribí si alcanza con mandar la misma clave y qué harías primero.

## Para llevarte

- Un timeout dice que no llegó la respuesta. No dice si se hizo.
- Un rechazo se corrige. Una falla pasajera se espera y se repite, con tope. Una duda se resuelve antes de repetir, o se deriva.
- Con una clave por paso, guardada antes del primer intento y reconocida por la herramienta, repetir no duplica.
- Al derivar, se dice qué se sabe y qué no.

> **Fuente:** para qué sirve la clave, que se repite igual en cada reintento, que el servicio puede hacerla vencer y que la cabecera no es estándar adaptan [Idempotency-Key](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Idempotency-Key), de los colaboradores de MDN, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/deed.es). Cambios: resumen con palabras propias, aplicado a una herramienta. Qué impide `UNIQUE` y qué pasa con `NULL`, del §3.6 de [CREATE TABLE](https://www.sqlite.org/lang_createtable.html), de SQLite, dominio público. Los casos son propios.
