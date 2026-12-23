# La dirección cambia de manos (8 min)

El error más caro de este cruce es acusar al equipo equivocado. Pasa cuando se busca quién tiene **hoy** una dirección, en lugar de quién la tenía **a esa hora**.

La guía de DNS del NIST, el instituto de estándares de Estados Unidos, lo pide sin vueltas: para saber a qué equipo corresponde una dirección hace falta la **historia** de sus asignaciones, por ejemplo los préstamos de DHCP. La lista de ahora no alcanza.

> **Fuente:** §2.1.3 de [SP 800-81r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-81r3.pdf), de Scott Rose, Cricket Liu y Ross Gibson, NIST. Solo se enlaza; la frase es una paráfrasis.

## Para completar

**Caso ficticio.** En la cerería, `10.9.1.26` tuvo dos préstamos el mismo día:

| | Préstamo, hora local (`-03:00`) | En UTC | Equipo |
| --- | --- | --- | --- |
| K4 | 09:02:00 a 12:30:00 | 12:02:00 a 15:30:00 | `pedidos` |
| K7 | 12:45:00 a 18:00:00 | … a … | `horno-2` |

Llega una pregunta por `10.9.1.26` a las **15:20:10 UTC** y otra a las **16:20:10 UTC**.

Completá la fila de K7, y después escribí qué equipo hizo cada pregunta y por qué. Fijate qué habrías contestado si comparabas las 15:20 con las horas locales, sin convertirlas. La respuesta está al final de la solución de la práctica.

El cuidado es siempre el mismo: **primero la zona horaria, después la comparación**. Una hora escrita como `2026-10-07T12:45:00-03:00` ya dice cuánto le falta: `-03:00` es «tres horas detrás de UTC». La `Z` del final quiere decir que ya está en UTC. Si un registro no aclara la zona, eso se averigua antes de usarlo.

## Qué prueba un préstamo

Prueba que el servidor de DHCP le prestó esa dirección a la placa de red que se identificó con cierta **dirección MAC**, el número que usan los equipos dentro de una red local. Eso alcanza para casi todos los casos, y tiene tres límites:

- Un equipo puede usar una dirección escrita a mano, sin pedirla. No va a figurar en los préstamos.
- DHCP no comprueba la identidad de quien pide. Un equipo puede hacerse pasar por otro.
- El nombre del equipo tampoco dice quién lo estaba usando.

Al revés, un mismo equipo puede pasar por dos direcciones en un día. Si la MAC coincide, los dos préstamos cuentan la historia de uno solo.

> **Solo consulta:** que DHCP no autentica y que un cliente puede hacerse pasar por otro, en el [§7 de RFC 2131](https://www.rfc-editor.org/rfc/rfc2131.html#section-7), en inglés. Paráfrasis.

## Una dirección, varios nombres

Falta un cuidado con el otro extremo del cruce. La cerería tiene estas dos consultas, de dos equipos distintos:

```text
id   hora UTC      cliente    nombre                resultado  respuestas
D20  17:02:41.100  10.9.1.31  mechas.example        NOERROR    198.51.100.12
D21  17:09:15.700  10.9.1.40  velas-gratis.example  NOERROR    198.51.100.12
```

Los dos nombres llevan a la **misma** dirección. Es muy común: un servidor puede atender muchos sitios, y sabe cuál le piden porque el pedido trae el nombre. Un flujo no lo trae.

Si después hay un flujo de `10.9.1.31` hacia `198.51.100.12`, ¿visitó `velas-gratis.example`? El flujo solo muestra la dirección. Lo que lo hace **compatible** con `mechas.example` es que ese equipo preguntó por ese nombre un momento antes. Que el otro nombre comparta la dirección no lo acerca.

También pasa lo contrario: una respuesta puede traer varias direcciones para un nombre, y el programa usa una. Al buscar el flujo hay que probar con todas.

> **Solo consulta:** que un servidor distingue entre varios nombres por un campo del pedido, en el [§7.2 de RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html#section-7.2), en inglés. Paráfrasis. Los registros de la cerería son inventados.
