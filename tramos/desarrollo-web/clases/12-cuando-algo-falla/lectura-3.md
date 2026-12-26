# «No me contestó» no es «no lo hizo»

## Tres historias con el mismo final

Un programa manda un pedido y espera. Si la respuesta no llega en el plazo que fijó, corta: eso es un **timeout**. Del lado del que esperaba, estas tres historias se ven iguales:

1. El pedido no llegó al servidor.
2. Llegó, y el servidor se frenó antes de guardar.
3. Llegó, el servidor guardó, y lo que se perdió o se demoró fue la respuesta.

Quien cortó no sabe cuál fue. Decir «no se hizo» es elegir la 1 o la 2 sin ninguna prueba. El registro del servidor puede separar la 3 de las otras, si anotó lo que guardó. Lo que ese registro no dice es si la respuesta llegó.

Hay errores que sí informan más. Si la conexión fue **rechazada**, no había ningún programa escuchando en ese puerto, y ese intento no hizo nada.

## Cuándo se puede repetir

Un pedido es **idempotente** si hacerlo varias veces tiene el mismo efecto buscado que hacerlo una. Pedir una lista lo es. En HTTP también lo son, por definición, PUT y DELETE: «que el riego quede a las 7» se puede repetir sin problema. POST no: «agregá un riego» dos veces son dos riegos.

Por eso el §9.2.2 de la norma de HTTP dice que un cliente no debería repetir solo un POST, salvo que tenga manera de saber que repetirlo no cambia nada, o de detectar que el primero nunca se aplicó.

La segunda salida parece fácil: antes de repetir, mirar la lista. No alcanza. El primer pedido puede estar todavía en camino o a medio hacer, y guardarse un instante después de que miraste. Y si aparece uno igual, puede ser de otra operación.

## Una clave por operación

La primera salida se construye. El cliente inventa una **clave** al azar para cada operación y la manda con el pedido, en la cabecera `Idempotency-Key`. Si tiene que repetir, manda **la misma**. El servidor guarda la clave junto con lo que hizo. Si vuelve a verla, no lo hace otra vez: contesta con lo que ya había.

La clave es de la operación, no del intento. Si el programa inventa otra en cada vuelta, para el servidor son operaciones distintas. Y si el programa se puede cerrar en el medio, tiene que anotarla en un archivo **antes** de mandar el primer pedido.

Esta cabecera todavía no es una norma. MDN la marca como experimental y pide que cada servidor publique cómo la trata.

## Quién decide que ya estaba

En el servidor, lo primero que se ocurre es buscar la clave y, si no está, guardar. Entre las dos cosas hay un hueco: dos pedidos iguales a la vez pueden buscar, no encontrar nada y guardar los dos.

Quien no deja huecos es la base, con una restricción **UNIQUE**: no admite dos filas con los mismos valores en esas columnas. El programa intenta guardar. Si la base lo rechaza por repetido, busca la fila que ya estaba y contesta con ella. Dos detalles:

- **La restricción va sobre la cuenta y la clave, juntas.** Si fuera solo sobre la clave, quien mandara la de otra persona chocaría con lo de ella.
- **NULL no choca con NULL.** En SQLite, los pedidos sin clave pueden ser muchos.

Falta un caso: llega la misma clave con **otro contenido**. No es un reintento, es un error de quien pide. Contestar con la fila vieja le haría creer que se guardó lo nuevo. MDN indica 422, el código para un pedido que se entiende y no se puede procesar.

## Para decidir sin ayuda

Caso ficticio: una veterinaria manda pedidos de vacunas a su proveedor, con un programa. Decidí en cada situación si se puede repetir, y qué necesitarías saber. La lectura no lo resuelve.

- `PUT /pedidos/77` con la cantidad 10. Timeout.
- `POST /pedidos` sin clave. Contestó 500, con un número de caso.
- `POST /pedidos` con clave. Timeout. Alguien corrige la cantidad de 10 a 12 y lo manda otra vez con la misma clave.

## Para llevarte

- La persona recibe un mensaje claro y un número de caso; el registro, ese número con la ruta, la cuenta y el error completo.
- En el registro se elige qué entra. Contraseñas, cookies y tokens quedan afuera, y lo que ya se escribió hay que borrarlo.
- Un timeout dice que no llegó la respuesta. No dice si se hizo.
- Para repetir un POST sin duplicar, la misma clave en todos los intentos y una restricción UNIQUE por cuenta y clave.

> **Fuente:** qué es idempotente y cuándo repetir, del §9.2.2 del [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2), del IETF; solo se enlaza. La cabecera y el 422, adaptados de [Idempotency-Key header](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Idempotency-Key), de los colaboradores de MDN, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/deed.es). Cambios: traducción, resumen y ejemplos propios. NULL en UNIQUE, del §3.6 de [CREATE TABLE](https://www.sqlite.org/lang_createtable.html), de SQLite, de dominio público. Los casos son inventados.
