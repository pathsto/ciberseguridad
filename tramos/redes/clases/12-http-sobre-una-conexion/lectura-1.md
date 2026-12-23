# Dónde termina un mensaje

## El programa que siempre tardaba cinco segundos

Caso ficticio. El sobrino de Marta escribió un programa que le pide el precio del caño al servidor de la ferretería y lee **hasta que la conexión se cierra**. Funciona, pero tarda cinco segundos para traer un renglón. El precio llega enseguida. Lo que tarda es el cierre: el servidor deja la conexión abierta un rato, por si hay otro pedido (*request*).

Dos recordatorios, porque la clase se apoya en ellos:

- **DNS** traduce un nombre a una dirección IP. Se consulta antes de conectarse y no participa en lo que sigue.
- Una **conexión TCP** une dos programas, cada uno con su dirección y su puerto. Lo que uno escribe le llega al otro en orden y sin huecos; si eso no se puede cumplir, la conexión falla.

Fijate en lo que TCP no promete: no dice dónde termina un mensaje. Entrega una fila de bytes. Quien lee puede recibir medio mensaje, o el final de uno pegado al comienzo del siguiente. Tampoco sirve mirar las pausas, porque una pausa puede caer en el medio de un mensaje. Entonces, el largo lo tiene que decir el mensaje mismo.

**HTTP** es el conjunto de reglas con el que un cliente pide algo y un servidor le manda una respuesta (*response*). Acá usamos HTTP/1.1, que se puede leer y escribir como texto. HTTP/2 lleva los mismos pedidos y respuestas en tramas binarias, y HTTP/3 los lleva sobre QUIC en lugar de TCP.

## Un pedido, byte por byte

Esto es un pedido completo. `\r\n` son dos bytes que no se ven, el fin de línea de HTTP:

```text
GET /precio HTTP/1.1\r\n
Host: ferreteria.test\r\n
\r\n
```

1. **La primera línea** dice qué se pide: `GET`, traer; `/precio`, la ruta, y la versión.
2. **Las cabeceras** (*headers*) van una por línea, con un nombre, dos puntos y un valor. `Host` es obligatoria en HTTP/1.1: dice por qué nombre preguntás, porque un mismo servidor puede atender varios.
3. **Una línea vacía** termina la cabeza del mensaje.

Este pedido no trae nada más, así que termina ahí. La línea vacía no es un adorno: mientras no llega, el servidor no sabe si falta otra cabecera, y espera.

## La respuesta dice su largo

```text
HTTP/1.1 200 OK\r\n
Server: ferreteria\r\n
Content-Type: text/plain; charset=utf-8\r\n
Content-Length: 17\r\n
\r\n
Caño: 4200 pesos
```

La forma es la misma. La primera línea trae el **código de estado** (*status code*), 200, que quiere decir que el pedido salió bien. Después de la línea vacía viene el **cuerpo** (*body*): lo que se pidió.

`Content-Length: 17` dice cuántos **bytes** mide el cuerpo, contados desde después de la línea vacía. Son bytes y no letras. «Caño: 4200 pesos» tiene 16 letras, contando espacios y signos, pero la `ñ` ocupa dos bytes en UTF-8, la forma más común de guardar texto. Con ese número, el programa del sobrino puede dejar de leer en el byte 17 sin esperar ningún cierre.

Un servidor real manda además la fecha, en la cabecera `Date`. El del laboratorio la omite para que las salidas se puedan comparar.

## Un caso resuelto: dos respuestas pegadas

En HTTP/1.1 la conexión queda abierta después de cada respuesta, salvo que alguno avise lo contrario con `Connection: close`. Así se ahorra abrir otra. El sobrino manda dos pedidos juntos, `/precio` y `/horario`, y llegan los 248 bytes de abajo. (Muchos programas esperan una respuesta antes de mandar el pedido siguiente; las respuestas se separan con la misma regla.)

```text
HTTP/1.1 200 OK\r\n
Server: ferreteria\r\n
Content-Type: text/plain; charset=utf-8\r\n
Content-Length: 17\r\n
\r\n
Caño: 4200 pesosHTTP/1.1 200 OK\r\n
Server: ferreteria\r\n
Content-Type: text/plain; charset=utf-8\r\n
Content-Length: 12\r\n
Connection: close\r\n
\r\n
Abre a las 9
```

Mirá la sexta línea: `pesosHTTP/1.1`. No hay ningún separador. ¿Cómo se cortan?

1. La primera cabeza llega hasta la primera línea vacía. Mide 100 bytes, con todos los `\r\n`.
2. Su `Content-Length` dice 17. El primer mensaje termina en el byte 100 + 17 = **117**.
3. El segundo empieza en el byte 118, justo en la `H`. Se repite lo mismo: hasta la línea vacía, y 12 bytes más.

**Comprobación:** en el byte 118 tiene que empezar una primera línea. Si contás letras en vez de bytes, el corte cae uno antes y la segunda respuesta empieza con `sHTTP/1.1`.

¿Y cuál respuesta es de cuál pedido? El mensaje no lo dice. Vale el orden: la primera respuesta es la del primer pedido.

> **Fuente:** la forma del pedido y de la respuesta, adaptado de [Mensajes HTTP](https://developer.mozilla.org/es/docs/Web/HTTP/Guides/Messages), de los colaboradores de MDN, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/deed.es); cambios: resumen y ejemplos propios. La relación entre HTTP y TCP, de [An overview of HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview), de MDN, con la misma licencia. Que `Host` es obligatoria, que la conexión sigue abierta y que las respuestas van en orden, de los §§3.2, 9.3 y 9.2 del [RFC 9112](https://www.rfc-editor.org/rfc/rfc9112.html); para qué sirve `Host`, que `Content-Length` cuenta bytes y quién manda `Date`, de los §§7.2, 8.6 y 6.6.1 del [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html). Los RFC solo se enlazan. El caso es propio, y los mensajes son salidas reales del laboratorio de esta clase, que muestra los `\r\n` escritos.
