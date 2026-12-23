# Cuatro maneras de quedarse sin dirección

## «No anda el DNS» no dice nada

Un programa pidió una dirección y no la tiene. En la pantalla se parece siempre. Pero pudieron pasar cuatro cosas, y cada una se arregla en un lugar distinto:

| Qué se recibió | Qué quiere decir | Quién lo dijo |
| --- | --- | --- |
| **NXDOMAIN** | Ese nombre no existe, para ningún tipo | Casi siempre, un servidor con autoridad, directo o a través de la caché |
| **NODATA** | El nombre existe, pero no tiene registros del tipo pedido | Lo mismo |
| **SERVFAIL** | El resolver no pudo conseguir la respuesta | El resolver |
| **Silencio** | No llegó ninguna respuesta | Nadie |

Las dos primeras son respuestas completas: alguien que sabe dijo que no. Las otras dos no dicen nada del nombre. Puede existir y estar perfecto.

**NODATA no aparece escrito en la respuesta.** Llega como «sin error» (`NOERROR`) y sin registros, y hay que deducirlo. Es muy común: `turnos.bicis.test` tiene un `A` y ningún `AAAA`, así que quien pregunta por IPv6 recibe NODATA. Eso no impide usar la dirección IPv4.

**SERVFAIL y silencio se separan por quién habló.** Con SERVFAIL, tu resolver está vivo: te contestó, y te dice que él no pudo. La causa suele estar más allá: los servidores de la zona no contestan, la delegación apunta a uno que no la atiende o falta una dirección de ayuda. Con silencio, lo primero a revisar es el camino hasta tu resolver. Como viste con UDP, el silencio solo dice que en ese plazo no llegó nada.

## El «no» también se guarda

Si el resolver guardara solo los sí, un nombre mal escrito en un programa haría el recorrido completo cada vez. Por eso también guarda NXDOMAIN y NODATA. Es la **caché negativa** (*negative caching*).

¿Cuánto tiempo, si no hay un registro que traiga TTL? Lo dice otro registro de la zona, el **SOA** (*start of authority*), que viaja con la respuesta negativa. Se usa **el menor** de dos números: el TTL del SOA y su último campo, `MINIMUM`. Si son 600 y 120, el «no» dura 120 segundos.

La consecuencia sorprende a quien crea un nombre nuevo:

1. 10:03:00: alguien prueba `fichas.bicis.test`, que no existe. Su resolver guarda NXDOMAIN hasta las 10:05:00.
2. 10:04:00: la cooperativa crea el registro.
3. 10:04:30: esa persona prueba otra vez y sigue viendo que no existe. Otra, con otro resolver, ya entra.

El registro está bien. Borrarlo y crearlo de nuevo no cambia nada, porque la copia está en otro lado. Lo que sirve es esperar, o crear el nombre **antes** de que alguien lo pruebe.

Las fallas también se pueden recordar, pero menos: entre un segundo y cinco minutos.

## Cómo se separan

Hay dos preguntas que ubican casi todo:

1. **¿Qué contesta mi resolver?** Una dirección, un «no» o un SERVFAIL. Si contesta algo, el camino hasta él anda.
2. **¿Qué contesta un servidor con autoridad si le pregunto directo?** Es el dato de ahora, sin copias en el medio.

Si no coinciden, ya sabés dónde buscar: en una copia que no venció o en la delegación. Preguntar mil veces al resolver no agrega nada, porque contesta lo que guardó.

Un cuidado: hay resolvers que cambian respuestas a propósito, por ejemplo para bloquear sitios. También está recomendado que contesten por su cuenta que los nombres terminados en `.test` no existen, porque están reservados para pruebas. Si un NXDOMAIN lo da solo tu resolver, puede ser eso, una copia vieja o una delegación que falta: preguntale directo a quien tiene la zona.

## Para decidir sin ayuda

Caso ficticio. En un vivero, `riego.vivero.test` da SERVFAIL desde la mañana. `stock.vivero.test`, del mismo dominio y con el mismo resolver, contesta bien. «Entonces los servidores de `vivero.test` andan, y el problema es que falta el registro de riego», dice alguien.

Antes del chequeo, escribí qué recibirías si de verdad faltara el registro, y qué explicación tiene que `stock` conteste aunque los servidores estén caídos. La lectura no lo resuelve.

## Para llevarte

- El programa hace una consulta y el resolver, el recorrido. Una derivación no es un error: es la respuesta de quien delegó.
- Un cambio no se propaga: vencen copias. La última vence a la hora del cambio más el TTL **viejo**.
- NXDOMAIN y NODATA son respuestas. SERVFAIL y silencio no dicen nada del nombre.
- El «no» también se guarda, el tiempo que diga el SOA.

> **Fuente:** NXDOMAIN, NODATA, la caché negativa y el menor de los dos números del SOA, de los §§2 a 5 de [RFC 2308](https://www.rfc-editor.org/rfc/rfc2308.html). SERVFAIL y los resolvers que aplican una política, de [RFC 9499](https://www.rfc-editor.org/rfc/rfc9499.html). Qué se recomienda para `.test`, del §6.2 de [RFC 6761](https://www.rfc-editor.org/rfc/rfc6761.html). Cuánto se recuerda una falla, del §3.2 de [RFC 9520](https://www.rfc-editor.org/rfc/rfc9520.html). Solo se enlazan. Los casos y las tablas son propios.
