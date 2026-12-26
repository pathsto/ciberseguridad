# Cuando no se puede escribir la lista

## Cualquier página pública

El taller tiene un agente con una herramienta, «abrir página». Si Ana deja un comentario con un enlace a un blog, Tomás le pide al agente que lo abra. Nadie puede anotar de antemano todos los blogs.

Entonces la regla cambia: **cualquier dirección pública, y ninguna de adentro**. Es más débil que una lista, porque hay que describir bien qué es «adentro». Lo que te olvides queda abierto. Por eso se usa solo cuando la lista no es posible.

## Se mira la dirección, no el texto

Rechazar los enlaces que digan `127.0.0.1` o `localhost` no sirve. Un nombre cualquiera puede tener detrás una dirección interna, porque quien es dueño de un nombre elige qué contesta el DNS por él. Y una misma dirección se puede escribir de varias maneras.

El servidor se conecta a una **dirección IP**. Esa es la que hay que mirar. El orden es:

1. Separar el enlace en partes.
2. Preguntar al DNS qué direcciones tiene ese nombre.
3. Revisar esas direcciones.
4. Recién entonces, conectarse.

## Qué es una dirección pública

En Python, `ipaddress` sabe leer una dirección. `is_global` dice si, según los registros de IANA, la organización que reparte los bloques de direcciones, se llega a ella por internet. Da falso para estas:

| Dirección | Qué es |
| --- | --- |
| `127.0.0.1`, `::1` | la propia máquina |
| `10.0.0.5`, `192.168.1.20` | una red privada |
| `fd12:3456:789a::5` | una red local, en IPv6 |
| `169.254.0.9`, `fe80::5` | solo el tramo de red al que está conectado |

Preguntar por `is_global` es mejor que preguntar por `is_private`. No son exactamente opuestas: hay un bloque compartido, `100.64.0.0/10`, donde las dos dan falso. Si rechazás lo privado, ese pasa. Si exigís que sea global, no.

Quedan dos casos que `is_global` solo no resuelve:

- **Multicast.** `224.0.0.1` no es un equipo: es un grupo de equipos. Con `is_global` puede dar verdadero, así que se mira aparte, con `is_multicast`.
- **Una IPv4 escrita como IPv6.** `::ffff:127.0.0.1` es `127.0.0.1` con otra forma, y lleva al mismo lugar. Hay que sacar la IPv4 de adentro, que está en `ipv4_mapped`, y revisar esa. Lo que contesta `ipaddress` sobre la forma larga cambió entre versiones de Python. Sobre la IPv4, no hay esa duda.

Si tu red tiene un traductor de IPv6 a IPv4, hay que rechazar además `64:ff9b::/96`: `is_global` da verdadero, y adentro puede ir una IPv4 interna. La red de la práctica no tiene ninguno.

## Todas las direcciones

Un nombre puede tener varias direcciones, en IPv4 y en IPv6. Un cliente común prueba la primera; si no contesta, sigue con la próxima. Si revisaste solo la primera, puede terminar conectándose a una que nadie miró.

Así queda la revisión. Falta una parte:

```python
def revisar(direcciones):
    for texto in direcciones:
        ip = ip_address(texto)
        if ip.version == 6 and ip.ipv4_mapped is not None:
            ip = ip.ipv4_mapped
        if not ip.is_global or ____:
            raise Rechazado("dirección no pública")
```

Leé la condición en voz alta: «si no es global, **o**…, se rechaza». Pensá qué va en el hueco, y qué pasaría si dijera `and` en lugar de `or`.

Una sola dirección mala alcanza para rechazar el nombre. Un sitio público no tiene motivo para dar una dirección de tu red.

> **Fuente:** el caso en que no se puede tener una lista, revisar todas las direcciones de un nombre, rechazar multicast y mirar la IPv4 de adentro, adaptados de «Case 2» y «Deny-list (Last Resort)» en [Server-Side Request Forgery Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen, traducción, tabla y ejemplos propios. Qué dicen `is_global`, `is_private` e `ipv4_mapped`, y qué cambió en Python 3.13, de [ipaddress](https://docs.python.org/3/library/ipaddress.html), de Python Software Foundation, solo enlace. El caso y el programa son propios.
