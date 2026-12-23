# Lo que cerraste en IPv4

## Las mismas puertas, por el otro lado

En IPv4, la librería tenía dos cosas a favor: el filtro y, sin que nadie lo decidiera, las direcciones privadas. En IPv6 cada equipo tiene una dirección que vale en todo internet: la `caja` es `2001:db8:30::20`. No hay traducción que se quede sin saber a quién darle el paquete. **Queda solo el filtro**, y tiene que mirar IPv6.

Hay dos maneras de escribir reglas que parecen cerrar todo y no lo hacen:

- **Una tabla `ip`.** En nftables, `table ip` ve solo IPv4. Un paquete de IPv6 no pasa por ninguna de sus cadenas, ni siquiera por su política `drop`. Hace falta una `table ip6`, o una sola `table inet`, que ve los dos.
- **Una tabla `inet` con una regla que habla de `ip`.** `ip daddr 192.168.30.0/24 drop` está en una tabla que ve los dos, pero esa condición la cumple solo un paquete de IPv4. Uno de IPv6 sigue de largo hasta la política. Si es `accept`, entró.

La segunda es más difícil de ver, porque la tabla «es de los dos». La pregunta que sirve no es de qué familia es la tabla, sino **qué regla decide este paquete**.

## Lo que no se puede cerrar

Con todo en `drop`, IPv6 deja de andar aunque hayas permitido el puerto 443. IPv6 usa **ICMPv6** para funcionar. De la lista larga que da el RFC 4890, hay dos grupos que conviene entender:

| Mensaje | Para qué | Por dónde pasa en tu router | Si se descarta |
| --- | --- | --- | --- |
| Los de vecinos (*Neighbor Solicitation* y *Advertisement*) y los de anuncios del router (*Router Solicitation* y *Advertisement*) | averiguar la dirección física de un vecino, que en IPv4 hacía ARP; encontrar al router | `input`: son para el router, no lo cruzan | los equipos dejan de encontrar al router, y el router a ellos |
| *Packet Too Big* | avisarle al origen que un paquete no entra en un enlace; en IPv6 los routers no lo parten | `forward`: viene de un router lejano y va hacia el equipo que mandó el paquete | se abre la conexión, pasa lo chico y lo grande desaparece |

En IPv4 esto no se nota, porque ARP no es un paquete IP y estas cadenas no lo ven.

El estado ayuda con uno y no con el otro:

- **El aviso de tamaño** habla de una conversación anotada: es `related`. Lo cubre `ct state established,related accept`, si está **antes** de cualquier regla que descarte ICMPv6. Si alguien escribió solo `established`, no lo cubre.
- **Los de vecinos** no son parte de ninguna conversación. Linux no los sigue y los marca `untracked`. Ninguna regla de `established` los deja pasar: necesitan la suya, en `input`.

```text
icmpv6 type { nd-neighbor-solicit, nd-neighbor-advert } accept
```

La falla de los vecinos engaña. Los equipos recuerdan un tiempo la dirección física que ya tenían, así que después de cargar las reglas IPv6 puede seguir andando un rato. Quien prueba enseguida ve que anda, y cuando se corta le echa la culpa a otra cosa.

Los mensajes de vecinos no traen firma, así que dejarlos pasar no los vuelve confiables. Pero no cruzan routers: el que los manda está en el mismo cable.

## Desde dónde se prueba

Una regla de `forward` decide solo sobre lo que cruza el router. Probar el `catalogo` desde la `caja` no la prueba: los dos están en la misma red y sus paquetes no pasan por ahí. Tampoco sirve probar desde el propio router, porque lo que él crea sale por otra cadena.

Para comprobar que algo está cerrado hay que intentarlo **desde el otro lado**, en tu propia red, **por IPv4 y por IPv6**, y con un intento que tiene que andar al lado del que tiene que fallar. Si los dos fallan, puede ser que no haya camino y que el filtro no tenga nada que ver. Y en lo que esperás ver cerrado tiene que haber algo que conteste: un puerto donde nadie escucha tampoco abre, con filtro o sin él.

## Para decidir sin ayuda

Caso ficticio. Un club tiene en su router una `table inet` con dos cadenas en `drop`. En `forward`, la primera regla acepta `established` y la segunda permite que los de adentro abran TCP 443 afuera. En `input` hay una regla para los mensajes de vecinos. Por IPv6 las páginas de texto abren. Un sitio al que se le suben fotos se queda cargando y no termina. Por IPv4 las fotos suben. «Hay que permitir más puertos», dice alguien.

Antes del chequeo, escribí qué descartan los datos, qué mensaje sospechás que falta, en qué cadena y qué cambio probarías. La lectura no lo resuelve.

## Para llevarte

- NAT cambia direcciones y puertos con una tabla. Lo que no tiene entrada no se traduce, y eso no es lo mismo que filtrarlo.
- En cada cadena, la primera regla que coincide decide. Si ninguna coincide, decide la política: conviene `drop`.
- `established,related` deja volver las respuestas y los avisos sin abrir puertos.
- Lo que cerraste en IPv4 hay que cerrarlo y probarlo en IPv6, sin cortar los mensajes de vecinos ni el aviso de tamaño.

> **Fuente:** qué paquetes ve cada familia de tabla y cada cadena, de [nft(8)](https://manpages.debian.org/trixie/nftables/nft.8.en.html). Qué mensajes no se deben descartar, del §4.3.1 (lo que cruza) y del §4.4.1 (lo que va al router) de [RFC 4890](https://www.rfc-editor.org/rfc/rfc4890.html). El aviso de tamaño, del §3.2 de [RFC 4443](https://www.rfc-editor.org/rfc/rfc4443.html). Que Linux no sigue los mensajes de vecinos, de [`nf_conntrack_proto_icmpv6.c`](https://github.com/torvalds/linux/blob/v6.12/net/netfilter/nf_conntrack_proto_icmpv6.c), en Linux 6.12; que un aviso de ICMP es `related`, de [iptables-extensions(8)](https://man7.org/linux/man-pages/man8/iptables-extensions.8.html), el manual de otra herramienta con los mismos estados. Que hay que filtrar igual por IPv4 y por IPv6, del §4.1.2 de [SP 800-41](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-41r1.pdf), del NIST. Los casos y la tabla son propios.
