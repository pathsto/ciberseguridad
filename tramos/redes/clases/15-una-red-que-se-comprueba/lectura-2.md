# De cada fila, una regla

## Escribir al lado de cada regla de dónde sale

Este es el filtro de la carpintería, en nftables. Se lee de arriba abajo. `input` ve lo que va dirigido al router, y `forward`, lo que lo cruza. Dentro de una cadena, decide la primera regla que coincide; si no coincide ninguna, la política, acá `drop`.

```text
table inet filtro {
    chain input {
        type filter hook input priority filter; policy drop;
        ct state established,related accept                              # respuestas a lo que pide el propio router
        icmpv6 type { nd-neighbor-solicit, nd-neighbor-advert } accept   # filas 5, 6 y 7
        iifname "trabajo" tcp dport 22 accept                            # fila 4
    }
    chain forward {
        type filter hook forward priority filter; policy drop;
        ct state established,related accept                                    # lo que sigue de 1, 2 y 3
        iifname "trabajo" ip daddr 10.51.20.30 tcp dport 8080 accept           # fila 1, IPv4
        iifname "trabajo" ip6 daddr 2001:db8:51:20::30 tcp dport 8080 accept   # fila 1, IPv6
        # … y cuatro más para las filas 2 y 3: UDP y TCP, por IPv4 y por IPv6
    }
}
```

El archivo completo es `ejemplo/reglas.nft`, en el laboratorio. No se cargó en ningún equipo. `red.py`, el programa de la práctica, calculó que cumple las diez filas y que no deja pasar nada más de lo que ese programa sabe probar.

La correspondencia sirve en los dos sentidos:

- **Una regla sin fila sobra**, o falta una fila que nadie se animó a escribir.
- **Una fila sin regla no anda.** Las del «no» son la excepción: 8, 9 y 10 las cumple la política. No hay una regla para ellas, y está bien.

La primera regla de `input` no cumple ninguna fila de la tabla. Está para que el router reciba respuestas cuando es él quien pide algo. Una excepción así se deja anotada.

## Qué dice de verdad la guía

La SP 800-41 del NIST es una guía para escribir políticas de firewall. Es de 2009: sirve por el criterio, no por los productos. Esto es lo que dice su §4.1, en nuestras palabras:

| Dónde | Qué dice | Para qué sirve acá |
| --- | --- | --- |
| §4.1, primer párrafo | dejar pasar solo los protocolos necesarios y, si se puede, limitarlos a los equipos y redes que los necesitan | nombrar interfaz, destino y puerto en cada regla |
| §4.1.1, sobre el propio firewall | bloquear lo que le llega dirigido, salvo que dé un servicio que necesite conexiones directas | `input` con política `drop`, y la fila 4 como excepción |
| §4.1.2 | bloquear lo que no se permitió expresamente, sea IPv4 o IPv6 | las dos políticas `drop` en una `table inet` |
| §4.1.4 | en IPv6 hay que permitir varios mensajes de ICMP, en ciertas circunstancias; remite al RFC 4890 | la regla de vecinos |

Y tres cosas que **no** dice:

- **No sabe quién necesita qué.** La guía sostiene el «no» general y la forma de limitar. El «sí» de cada fila sale de la carpintería. Citar el §4.1 al lado de la fila 1 no explica por qué el taller mira el panel.
- **No explica la regla de `established,related`.** El §4.1 trata de qué permitir. Cómo se reconoce una respuesta está en otra parte de la guía, el §2.1.2.
- **Habla del perímetro más veces de las que parece.** Buena parte del §4.1.1 es sobre el borde entre una organización e internet. Que ahí una dirección privada no tenga que pasar no quiere decir que `10.51.10.20` no pueda hablar con `10.51.20.30`: las dos son de adentro.

El §4.1.4 hasta empuja para el otro lado en un punto. Dice que el ICMP entre redes de la misma organización, en general, **no** conviene bloquearlo, salvo que la seguridad pese más. La tabla de la carpintería no tiene una fila para el `ping`, así que no pasa. Es una decisión, y tiene un costo: diagnosticar va a ser más difícil.

## Tres reglas que cumplen la fila y abren de más

Las tres dejan andar lo que tienen que dejar andar. Quien prueba solo las filas del «sí» no nota nada:

| Regla | Qué abre de más |
| --- | --- |
| `iifname "trabajo" tcp dport 8080 accept` | el 8080 de **todos** los equipos de `servicios` e `invitados`, por IPv4 y por IPv6 |
| `iifname "trabajo" ip daddr 10.51.20.30 accept` | **todos** los puertos de `sierra`, también su SSH |
| `ip saddr 10.51.10.0/24 ip daddr 10.51.20.30 tcp dport 8080 accept` | el paso hacia el panel, a pedidos que entran por **otra** interfaz con una dirección de `trabajo` escrita como origen |

En la tercera, la respuesta va a `trabajo` y no a quien mandó el pedido: con eso no alcanza para abrir el panel. Pero el filtro dejó cruzar algo que la fila no permite.

Por eso la fila del «sí» no alcanza: hace falta revisar también lo que nadie permitió.

## Para completar

La carpintería cambia de idea sobre la fila 4: el router lo administra solo `banco`, no toda la red `trabajo`. Completá la regla:

```text
iifname "…" ip saddr 10.51.10.20 tcp dport … accept     # en la cadena …
```

¿Por qué va la interfaz, si ya está la dirección? ¿Y qué pasa con `banco` por IPv6? Escribilo antes de seguir.

> **Fuente:** el §4.1 completo y el §2.1.2 de [SP 800-41 Rev. 1](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-41r1.pdf), de Karen Scarfone y Paul Hoffman, NIST, de dominio público. La sintaxis, de [nft(8)](https://manpages.debian.org/trixie/nftables/nft.8.en.html), que solo se enlaza. El caso, las reglas y las tablas son propios.
