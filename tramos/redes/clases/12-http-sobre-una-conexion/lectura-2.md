# Cuando el largo no se sabe al empezar

## Mandar en partes

A veces el servidor empieza a contestar antes de saber cuánto va a mandar: arma la lista mientras la lee. No puede escribir `Content-Length`. Entonces usa `Transfer-Encoding: chunked` y manda el cuerpo en **chunks**: partes que avisan, cada una, su propio tamaño:

```text
HTTP/1.1 200 OK\r\n
Server: ferreteria\r\n
Content-Type: text/plain; charset=utf-8\r\n
Transfer-Encoding: chunked\r\n
Connection: close\r\n
\r\n
c\r\n
Caño: 4200\n
\r\n
a\r\n
Codo: 950\n
\r\n
14\r\n
Llave de paso: 7800\n
\r\n
0\r\n
\r\n
```

El tamaño está en **hexadecimal**, que cuenta de a dieciséis: después del 9 siguen `a` (10), `b` (11), `c` (12), `d` (13), `e` (14) y `f` (15). Con dos cifras, la primera vale dieciséis veces más: `14` es 1 × 16 + 4 = 20.

| Tamaño escrito | Bytes | Chunk |
| --- | --- | --- |
| `c` | 12 | `Caño: 4200` y su fin de línea `\n`, de un byte |
| `a` | 10 | `Codo: 950` y su fin de línea |
| `14` | 20 | `Llave de paso: 7800` y su fin de línea |
| `0` | 0 | No hay más: después viene una línea vacía y termina el mensaje |

El contenido mide 12 + 10 + 20 = **42 bytes**. Los tamaños y los `\r\n` que rodean a cada chunk son el **framing**: los bytes que marcan dónde empieza y dónde termina cada uno. No forman parte de la lista. El final lo marca el chunk de tamaño 0. No lo marca una pausa: este servidor espera dos décimas de segundo entre chunk y chunk, y durante ese silencio la respuesta sigue sin terminar.

## Las cuatro maneras de terminar

Para saber dónde termina una respuesta a un `GET`, se pregunta en este orden:

1. ¿El código es 204, 304 o empieza con 1? **No hay cuerpo**: termina en la línea vacía.
2. ¿Dice `Transfer-Encoding: chunked`? Termina con el **chunk de tamaño 0** y su línea vacía.
3. ¿Dice `Content-Length`? Termina después de esa cantidad de **bytes**.
4. ¿No dice nada de eso? Termina cuando **el servidor cierra** la conexión.

La cuarta existe sobre todo por servidores viejos y tiene dos problemas. Por esa conexión no puede venir otra respuesta. Además, quien lee no puede distinguir un final normal de un corte a mitad de camino.

En un pedido no existe la cuarta: si no trae ninguna de las dos cabeceras, no tiene cuerpo.

## Completa o cortada

Con las maneras 2 y 3 sí se nota un corte. Si la conexión termina y llegaron menos bytes que los anunciados, o nunca apareció el chunk de tamaño 0, la respuesta está **incompleta**.

El código de estado no ayuda en esto. Viaja en la primera línea, antes que el cuerpo. Una respuesta puede empezar con `200 OK` y cortarse después: el 200 no promete que haya llegado todo.

¿Y si un mensaje dice su largo de dos maneras, con `Content-Length` y `chunked` a la vez? Dos programas podrían cortarlo en lugares distintos y no ponerse de acuerdo en dónde empieza el siguiente. Quien manda no debe hacerlo. El estándar permite que un servidor rechace un pedido así, y en cualquier caso le exige cerrar la conexión después de contestar. El del laboratorio contesta 400 y cierra.

## Para completar

La primera fila está resuelta. Completá las otras tres con **dónde termina** y **por qué**, usando las cuatro preguntas en orden:

| Lo que dice la cabeza de la respuesta | Termina | Por qué |
| --- | --- | --- |
| 200, `Content-Length: 12` | 12 bytes después de la línea vacía | No es 204, 304 ni 1xx, y no es chunked: vale el largo |
| 204, sin más cabeceras | … | … |
| 200, `Transfer-Encoding: chunked` | … | … |
| 200, con `Content-Type` y nada sobre el largo | … | … |

Después marcá en cuáles de las cuatro podrías darte cuenta de que la respuesta llegó cortada.

> **Fuente:** el orden de las reglas, los chunks, los mensajes incompletos y qué hacer con dos largos, de los §§6.1 a 6.3, 7.1 y 8 del [RFC 9112](https://www.rfc-editor.org/rfc/rfc9112.html). Solo se enlaza. El §6.3 trae dos casos más, para los métodos `HEAD` y `CONNECT`, que esta clase no usa. La respuesta chunked es una salida real del laboratorio de esta clase; la tabla para completar es propia.
