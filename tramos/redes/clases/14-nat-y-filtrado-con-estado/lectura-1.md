# Dos direcciones para la misma conexión

## La librería y su única dirección

Caso ficticio. Una librería de barrio tiene tres equipos: la `caja` (`192.168.30.20`), una `tableta` (`192.168.30.21`) y el `catalogo` (`192.168.30.80`), un servidor web donde se busca si un libro está. Su proveedor le da **una sola** dirección pública, `203.0.113.5`, y la tiene el router.

Las que empiezan con `192.168.` son **privadas**: se pueden repetir en cualquier casa u oficina, y por eso en internet no hay un camino hacia ellas. Si la `caja` le escribe a un servidor con su dirección privada como origen, la respuesta no tiene cómo volver.

El router lo resuelve cambiando direcciones: **NAT** (*Network Address Translation*). Como tres equipos comparten una dirección, necesita algo más para distinguirlos: el **puerto**.

Dos cosas que ya usaste, recordadas en una línea. Una conexión se reconoce por cinco datos: protocolo, dirección y puerto de origen, dirección y puerto de destino. Y TCP empieza con un paquete `SYN`, que se contesta con un `SYN-ACK`; `tcpdump` los escribe `[S]` y `[S.]`.

## Un pedido, visto de los dos lados

La `caja` abre una conexión con `198.51.100.7`, puerto 443. Es el mismo paquete antes y después del router:

| | Origen | Destino |
| --- | --- | --- |
| Ida, adentro | `192.168.30.20:51000` | `198.51.100.7:443` |
| Ida, afuera | **`203.0.113.5:51000`** | `198.51.100.7:443` |
| Vuelta, afuera | `198.51.100.7:443` | **`203.0.113.5:51000`** |
| Vuelta, adentro | `198.51.100.7:443` | `192.168.30.20:51000` |

En la ida cambia el **origen**. En la vuelta cambia el **destino**. El servidor no se entera: para él, le escribió `203.0.113.5`.

¿Cómo sabe el router, a la vuelta, que era para la `caja`? Porque lo anotó. Con el primer paquete crea una **entrada** en una tabla:

| Adentro | Afuera | Con quién habla |
| --- | --- | --- |
| `192.168.30.20:51000` | `203.0.113.5:51000` | `198.51.100.7:443` |

Los demás paquetes de esa conexión, en los dos sentidos, usan esa entrada.

## Cuando dos eligen el mismo puerto

La `tableta` también abre una conexión con `198.51.100.7:443`, y su sistema eligió, por casualidad, el puerto 51000. Si el router lo dejara igual, las dos respuestas llegarían a `203.0.113.5:51000` y no habría manera de separarlas. Entonces cambia también el puerto:

| Adentro | Afuera | Con quién habla |
| --- | --- | --- |
| `192.168.30.20:51000` | `203.0.113.5:51000` | `198.51.100.7:443` |
| `192.168.30.21:51000` | `203.0.113.5:1024` | `198.51.100.7:443` |

Linux trata de conservar el puerto y lo cambia si hace falta, por otro libre que elige al azar. Otros routers lo cambian siempre. Así que el puerto que se ve afuera **no dice** qué puerto usó el equipo, ni cuál equipo fue: eso está solo en la tabla.

Un `ping` no tiene puertos. Su número de identificación hace el mismo papel.

## Lo que empieza afuera

Alguien de afuera quiere abrir el `catalogo`. Escribe a `203.0.113.5:443`. No contesta a nada, así que la tabla no tiene una entrada. Para que llegue, alguien tuvo que escribir antes una regla fija: «lo que llegue a `203.0.113.5`, puerto 443, es para `192.168.30.80`». En ese caso cambia primero el destino, y a la vuelta, el origen.

¿Y si no hay entrada ni regla fija? El paquete dice `203.0.113.5`, que es la dirección **del propio router**. No hay nada que traducir: es para él. El router no se lo pasa a ninguno de los tres.

## Eso no es un filtro

En la clase 6 separaste dos preguntas: si a un equipo se lo puede nombrar y si se lo deja entrar. NAT toca la primera.

Parece una protección, y lo es a medias. Mirá qué la produce: el router no sabe a quién dárselo. Nadie decidió que ese paquete no tenía que pasar. Por eso falla en cuanto cambia algo:

- **El paquete ya dice a quién.** Un equipo conectado al mismo cable de afuera, por ejemplo el del proveedor, puede mandarle al router un paquete con destino `192.168.30.20`. No hay nada que traducir y el router sabe llegar. Si ninguna regla lo frena, lo reenvía.
- **La entrada está abierta para más de uno.** Linux busca los cinco datos: solo entra quien ya estaba en la conversación. Otros routers, con UDP, dejan que cualquiera le escriba a un puerto que está en uso.
- **No mira lo que sale.** Traduce cualquier conexión que empiece adentro.

La guía del NIST sobre firewalls lo dice así: hay que pensar NAT como una forma de enrutar, no como un tipo de firewall. La misma guía reconoce lo que NAT aporta, que alguien de afuera no pueda empezar una conversación, y dice que un filtro con estado lo logra igual. Lo que decide qué pasa es un filtro, y es el tema del bloque que sigue.

## Las entradas vencen

La tabla no guarda todo para siempre. En Linux, según su documentación, una entrada de UDP sin respuesta se olvida a los 30 segundos, y la de una conexión TCP abierta, a los 5 días sin uso. Otros routers usan otros tiempos. Si una entrada venció, o el router se reinició, lo que llega de afuera para esa conversación ya no tiene a quién ir, aunque los dos programas sigan esperando.

> **Fuente:** el recorrido de ida y vuelta, el `ping` y que lo que no tiene entrada se toma como dirigido al router, del §2.2 de [RFC 3022](https://www.rfc-editor.org/rfc/rfc3022.html). Las direcciones privadas, del §3 de [RFC 1918](https://www.rfc-editor.org/rfc/rfc1918.html). Los distintos modos de aceptar lo que llega a un puerto en uso, del §5 de [RFC 4787](https://www.rfc-editor.org/rfc/rfc4787.html). Que NAT no es un firewall, de los §§2.4 y 3.2 de [SP 800-41](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-41r1.pdf), del NIST. Cómo elige Linux el puerto, de [`nf_nat_core.c`](https://github.com/torvalds/linux/blob/v6.12/net/netfilter/nf_nat_core.c), en Linux 6.12. Los tiempos, de la [documentación del kernel](https://docs.kernel.org/networking/nf_conntrack-sysctl.html). La guía del NIST es de dominio público; lo demás solo se enlaza. El caso y las tablas son propios.
