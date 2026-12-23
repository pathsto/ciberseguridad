# Cuánto dura una respuesta

## La copia lleva fecha de vencimiento

Si cada visita recorriera el árbol entero, la raíz recibiría todas las consultas del mundo. Por eso el resolver guarda lo que aprende en una **caché**. El **TTL** (*time to live*) de cada registro dice cuántos segundos puede guardarlo. Lo elige quien administra la zona. No es el TTL de un paquete IP, que cuenta saltos: comparten el nombre y nada más.

Con TTL 300, un resolver que preguntó a las 10:00:00 usa su copia hasta las 10:05:00. En ese rato no le pregunta a nadie. A quien le pide el nombre a las 10:02:00 le contesta la dirección con **TTL 180**, lo que le queda. Así, quien guarda una copia de la copia no la estira. A las 10:05:00 en punto, la copia ya está vencida.

## Nadie avisa que hubo un cambio

A las 10:01:00 la cooperativa cambia la dirección de `turnos.bicis.test`. ¿Qué hace el servidor con autoridad con todos los que ya la tienen guardada? Nada. No sabe quiénes son y no les avisa. Cada resolver va a preguntar de nuevo cuando venza **su** copia:

| Resolver | Preguntó | TTL | Usa la vieja hasta |
| --- | --- | --- | --- |
| oficina | 10:00:00 | 300 | 10:05:00 |
| casa | 10:00:50 | 300 | 10:05:50 |
| biblioteca | 10:01:30 | 300 | nunca la tuvo |

A las 10:03:00, la oficina y la biblioteca reciben direcciones distintas para el mismo nombre, y las dos están funcionando bien. Se suele decir que el cambio «se está propagando». La palabra engaña: nada viaja hacia los resolvers. Son copias que vencen, cada una a su hora.

De ahí sale la cuenta que importa antes de un cambio. No sabés cuándo preguntó cada uno, así que tomá el peor caso, el que preguntó justo antes:

> **Última hora en que alguien puede usar la dirección vieja = hora del cambio + TTL que tenía el registro viejo**

En el ejemplo, 10:01:00 + 300 s = 10:06:00.

## Bajar el TTL tiene que llegar antes

El TTL viaja junto con la copia. Si el registro tenía 3600 y lo bajás a 60, los que ya lo guardaron siguen con sus 3600. El TTL nuevo solo les sirve a los que pregunten después.

Entonces hay dos esperas, en este orden:

1. Bajás el TTL, **sin tocar la dirección**. Esperás a que venzan las copias con el TTL largo.
2. Cambiás la dirección. Ahora todas las copias que quedan son cortas.

Cuando el cambio anda, volvés a subir el TTL. Dejarlo bajo para siempre también tiene un costo: más consultas, y menos margen si tu servidor de nombres se cae.

## Para completar: la mudanza del sábado

Caso ficticio. Una biblioteca muda `catalogo.biblio.test` el sábado. El TTL es 7200, dos horas.

| Hora | Qué se hace | Última copia con la dirección vieja |
| --- | --- | --- |
| 12:00 | Se baja el TTL a 300, con la misma dirección | Las que se guardaron antes vencen a más tardar a las … |
| 15:00 | Se cambia la dirección | La última vence a las …, porque … |
| 15:00 | Se apaga el servidor viejo | ¿Está bien? … |

¿Qué pasaría si el primer paso se hiciera a las 14:00 en lugar de las 12:00? Hacé la cuenta con los dos TTL, no con uno. La respuesta está al final de la solución de la práctica.

## Lo que el TTL no garantiza

La cuenta vale para los resolvers que respetan el TTL. No es una promesa sobre todo el mundo:

- El TTL es un **máximo**. Un resolver puede tirar la copia antes, por ejemplo si se reinicia.
- Si los servidores de la zona no contestan, un resolver puede usar un tiempo más una respuesta **vencida**, para no dejar a nadie sin servicio. Está previsto y depende de su configuración.
- También hay programas que guardan la dirección por su cuenta, y resolvers que estiran los TTL cortos.

Por eso, antes de apagar un servidor viejo, mirá si todavía le llegan pedidos. La cuenta te dice cuándo **deberían** terminar.

> **Fuente:** qué es el TTL y que conviene bajarlo antes de un cambio previsto, del §3.6 de [RFC 1034](https://www.rfc-editor.org/rfc/rfc1034.html) y del §3.2.1 de [RFC 1035](https://www.rfc-editor.org/rfc/rfc1035.html). El uso de respuestas vencidas, de [RFC 8767](https://www.rfc-editor.org/rfc/rfc8767.html). Los resolvers que estiran un TTL, de la opción `--min-cache-ttl` de [dnsmasq(8)](https://manpages.debian.org/trixie/dnsmasq-base/dnsmasq.8.en.html). Solo se enlazan. Los casos y las cuentas son propios.
