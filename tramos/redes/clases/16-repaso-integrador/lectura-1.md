# ¿Hasta dónde llegó?

En las otras clases sabías dónde mirar: estaba en el título. Acá no. Aparece un mensaje y hay que decidir por dónde empezar.

Un pedido a una página pasa por varias etapas, siempre en el mismo orden: averiguar la dirección, elegir por dónde sale, cruzar los routers, abrir la conexión, comprobar el certificado si es HTTPS y recién ahí pedir. Un mensaje de error te dice en cuál se detuvo. Eso alcanza para dejar de revisar las anteriores.

## Qué ya pasó y qué sigue en duda

| Lo que ves | Qué ya pasó | Qué sigue en duda |
| --- | --- | --- |
| `NXDOMAIN` | un servidor DNS contestó que ese nombre no existe | si es cierto ahora o es una copia guardada |
| *Network is unreachable* | nada salió: tu equipo no tiene ruta | todo lo demás |
| *Host unreachable* | alguien, ya en la red de esa dirección, preguntó por esa dirección y nadie contestó | si el equipo está apagado o si la dirección es otra |
| sin respuesta | nada seguro | si se perdió la ida, si se perdió la vuelta o si alguien lo descartó |
| conexión rechazada | algo contestó que no | **quién** contestó |
| certificado rechazado | se abrió la conexión y del otro lado hablan TLS | si es el servidor que querías |
| `404` o `403` | todo lo anterior, y un programa leyó el pedido | qué decidió ese programa y por qué |
| `502` | contestó un intermediario | qué pasa entre él y el servidor |

*Host unreachable* aparece en muchos programas de Linux como `No route to host`. No confundas ese texto con *Network is unreachable*: en el primero hubo una ruta y falló el último paso.

Hay una fila que engaña más que las otras: **conexión rechazada**. Parece decir «el servidor está y no quiere». Lo único que dice es que volvió una negativa. La pudo mandar el equipo que buscabas, otro que tiene esa dirección o un filtro del camino.

## Un caso resuelto

Caso ficticio. En una relojería, la computadora del mostrador pide `http://taller.relojes.test:8081/`, que está en otra red.

**Primer mensaje:** no se pudo resolver el nombre, y `dig` da `NXDOMAIN`. Una consulta fue y volvió, así que el DNS funciona. Falta el registro. Alguien lo carga.

**Segundo mensaje:** `No route to host`, después de unos segundos. En la captura, el aviso *Host unreachable* viene del router que está en la red del taller.

¿El cambio empeoró las cosas? No. Ahora el nombre tiene dirección, el paquete salió y llegó hasta el último router. Ese router preguntó por ARP quién tiene la dirección, y nadie contestó. Quedan dos causas: el equipo del taller está apagado, o el registro nuevo tiene mal escrita la dirección.

Reiniciar el DNS o revisar el certificado no sirve acá: el pedido ya pasó por el primero y todavía no llegó al segundo. Lo que separa las dos causas es comparar la dirección del registro con la que muestra el propio equipo. Si está apagado, comparar con el plano de la red.

En la relojería era lo segundo: el registro decía `.18` y el equipo es `.81`.

## Lo que un mensaje se calla

- **Cuenta lo último, no todo.** Un nombre puede tener una dirección IPv6 y otra IPv4. Muchos programas prueban una y, si falla, la otra. Si fallan las dos, algunos muestran un solo error. Y si la segunda anda, no muestran ninguno: la primera sigue rota y nadie se entera.
- **No dice quién habla.** Para saberlo, compará la dirección que contestó con el plano, y si podés capturá en el equipo que buscabas. Si ahí no se ve entrar nada, contestó otro.
- **Una copia no parece una copia.** Un resolver que guarda una dirección vieja la entrega igual que una nueva. Se nota en el TTL, que va bajando.

## Para completar

Caso ficticio. Desde una heladería, `https://stock.helados.test/` da «el certificado venció». Alguien propone revisar, en este orden: el registro de DNS, la regla del router para TCP 443 y la fecha del certificado.

¿Qué dos puntos de la lista ya están contestados, al menos en parte, y por qué? ¿Qué le falta saber a quien dice «entonces el DNS está bien»? Escribilo antes de seguir.

> **Fuente:** que TCP contesta con un RST a un segmento que no es de ninguna conexión, del §3.5.2 de [RFC 9293](https://www.rfc-editor.org/rfc/rfc9293.html), que solo se enlaza. El resto repasa las clases 4, 5, 8, 11, 12 y 13. Las tablas y los casos son propios.
