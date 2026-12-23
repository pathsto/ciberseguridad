# Solución: de una reunión a una red probada

Comparala con lo tuyo después de escribirlo. Lo que dice «calculado» salió de `red.py`. Las órdenes de la parte optativa **no se corrieron**, y ninguna regla se cargó en un equipo.

## 1. Qué dice la guía

| Idea | Dónde | Palabras del texto |
| --- | --- | --- |
| a | §4.1.2, primer párrafo | «regardless of whether or not the traffic has an IPv4 or IPv6 address» |
| b | §4.1, primer párrafo | «restricted whenever possible to the specific hosts and networks» |
| c | §4.1.1, último punto de la primera lista | «destination address of the firewall itself should be blocked unless» |
| d | **al revés**, §4.1.4, último párrafo | «ICMP within an organization’s network generally should not be blocked» |
| e | §4.1.3, primer párrafo | «DNS lookups can occur on UDP port 53 or TCP port 53» |
| f | **no está** | la guía no sabe qué equipos tenés ni quién los usa |

La **d** tiene su matiz: el texto habla de los firewalls que no están en el perímetro y agrega «unless security needs outweigh network operational needs». La **f** es razonable y es tuya: es una necesidad, y va en la columna del porqué.

**Punto 2.** Hablan del perímetro las recomendaciones sobre direcciones externas inválidas y sobre direcciones privadas, y la lista que empieza «Organizations should also block the following types of traffic at the perimeter». También el último párrafo, que empieza «Firewalls at the network perimeter». La que se lee mal es la de las direcciones privadas: aplicada a `10.62.x.x`, cortaría todo el tráfico entre las tres redes. El texto habla de que no crucen el borde con internet.

**Punto 3.** Aparece antes, en la introducción del capítulo 4. Dentro del §4.1 está la idea, y la expresión vuelve en el §4.1.3, para el TCP y el UDP que entra.

## 2. La tabla

Una que pasa el comprobador:

| # | Desde | Hacia | Qué | Por | ¿Pasa? | Por qué |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `trabajo` | `socios` | TCP 8443 | los dos | sí | nota 1 |
| 2 | `trabajo` | `cartelera` | TCP 8080 | los dos | sí | nota 2 |
| 3 | `invitados` | `cartelera` | TCP 8080 | los dos | sí | nota 2 |
| 4 | `trabajo` | `nombres` | UDP y TCP 53 | los dos | sí | nota 3 |
| 5 | `invitados` | `nombres` | UDP y TCP 53 | los dos | sí | nota 3 |
| 6 | `tesoreria` | `copias` | TCP 9000 | los dos | sí | nota 5 |
| 7 | `trabajo` | router | TCP 22 | los dos | sí | nota 6 |
| 8 a 10 | cada red | router | vecinos | IPv6 | sí | nota 7 |
| 11 | `invitados` | `copias` | TCP 9000 | los dos | no | ahí están los datos de todos |
| 12 | `invitados` | `socios` | TCP 8443 | los dos | no | datos personales |
| 13 | `secretaria` | `copias` | TCP 9000 | los dos | no | la nota 5 dice «nadie más» |
| 14 | `cartelera` | `secretaria` | TCP 22 | los dos | no | nota 8: nadie dijo para qué |
| 15 | `invitados` | router | TCP 22 | los dos | no | la nota 6 dice desde trabajo |

- **La nota 4 no produce ninguna fila.** `socios` y `copias` están en la misma red: ese pedido no cruza el router. No hay que permitirlo ni se lo puede frenar ahí.
- **La nota 8 produce la fila 14.** «Por las dudas» no es una necesidad. Si mañana alguien explica para qué, la fila cambia con su porqué.
- **Las filas del «no» no tienen que ser estas.** El comprobador pide la de la nota 8 y cuatro pedidos distintos en total, a puertos donde algo escucha. Que sean los que más daño harían lo decidís vos: ¿están `copias`, `socios` y el SSH del router?
- **El `ping`.** Las dos decisiones sirven si están escritas. Permitirlo desde `trabajo` hacia `servicios` ayuda a diagnosticar, y el §4.1.4 va en esa dirección. No permitirlo desde `invitados` también se defiende: es gente de paso, y ahí la seguridad puede pesar más.
- **Los errores más comunes:** olvidar TCP en el 53, poner `servicios` entero donde iba un equipo, y dar las copias a todo `trabajo`.

Son 15 filas y, calculado, 21 pruebas que tienen que pasar y 10 que tienen que fallar.

## 3. Las reglas

Unas que cumplen esa tabla:

```text
table inet filtro {
    chain input {
        type filter hook input priority filter; policy drop;            # todo lo demás: §4.1.1 y §4.1.2
        ct state established,related accept                              # sin fila: respuestas al propio router
        icmpv6 type { nd-neighbor-solicit, nd-neighbor-advert } accept   # filas 8 a 10: §4.1.4
        iifname "trabajo" tcp dport 22 accept                            # fila 7: la excepción del §4.1.1
    }
    chain forward {
        type filter hook forward priority filter; policy drop;                          # todo lo demás: §4.1.2
        ct state established,related accept                                              # lo que sigue de 1 a 6; el §4.1 no la explica
        iifname "trabajo" ip daddr 10.62.20.10 tcp dport 8443 accept                     # fila 1: §4.1
        iifname "trabajo" ip6 daddr 2001:db8:62:20::10 tcp dport 8443 accept             # fila 1: §4.1
        iifname { "trabajo", "invitados" } ip daddr 10.62.20.20 tcp dport 8080 accept    # filas 2 y 3: §4.1
        iifname { "trabajo", "invitados" } ip6 daddr 2001:db8:62:20::20 tcp dport 8080 accept
        iifname { "trabajo", "invitados" } ip daddr 10.62.20.53 udp dport 53 accept      # filas 4 y 5: §4.1 y §4.1.3
        iifname { "trabajo", "invitados" } ip daddr 10.62.20.53 tcp dport 53 accept
        iifname { "trabajo", "invitados" } ip6 daddr 2001:db8:62:20::53 udp dport 53 accept
        iifname { "trabajo", "invitados" } ip6 daddr 2001:db8:62:20::53 tcp dport 53 accept
        iifname "trabajo" ip saddr 10.62.10.21 ip daddr 10.62.20.40 tcp dport 9000 accept    # fila 6: §4.1
        iifname "trabajo" ip6 saddr 2001:db8:62:10::21 ip6 daddr 2001:db8:62:20::40 tcp dport 9000 accept
    }
}
```

Hay otras que también valen: una `table ip` y una `table ip6`, política `accept` con un `drop` al final de cada cadena, `reject` en lugar de `drop`. El comprobador mira qué pasa y qué no, no cómo está escrito.

- **Las filas del «no» no tienen regla.** Las cumple la política. Una regla que descarta algo que la política ya descarta no agrega nada.
- **La fila 6 depende de una dirección.** `tesoreria` tiene que conservar la suya. Por IPv6, un equipo puede armar otras para salir, y con una de esas la regla no la reconoce. El §4.1.1 avisa algo parecido de las direcciones que se quieren bloquear: cambian con el tiempo. La regla tampoco prueba quién está sentado ahí: eso lo decide `copias`, pidiendo usuario.
- **La regla de vecinos no lleva direcciones.** Un equipo pregunta con su link-local o con una global, según el caso. Limitarla a `fe80::/10` corta una parte. Y aceptar **todo** lo que venga de `fe80::/10` es peor: cualquier equipo de `invitados` tiene una dirección así, y con ella llegaría al SSH del router.
- **La interfaz va igual en la fila 6.** Sin ella, un paquete que entre por `invitados` con la dirección de `tesoreria` escrita como origen también coincide. El programa lo muestra como «de invitados, con una dirección de trabajo».

**Punto 5, calculado.** Sin el destino en la regla de IPv4 de `socios`, ninguna fila deja de cumplirse, y aparece de más el 8443 de todos los otros equipos, también por IPv6 y también en `invitados`. Una regla que perdía una condición pasó a valer para las dos familias. Sin `related` fallan las filas 1 a 6, por las dos familias, y no aparece nada de más. El pedido y su respuesta siguen pasando: lo que se corta son los avisos de ICMP que hablan de ellos, como el de que un paquete es demasiado grande. En una red de verdad casi todo parecería andar.

## 4. ¿Lo frenó la regla?

| Caso | Con reglas | Sin reglas | En la entrada | En la salida | `cartelera`, con reglas |
| --- | --- | --- | --- | --- | --- |
| a | sin respuesta | contesta | el pedido | nada | contesta |
| b | sin respuesta | **sin respuesta** | el pedido | **el pedido** | contesta |
| c | sin respuesta | **sin respuesta** | el pedido | nada | **sin respuesta** |
| d | **rechazada** | rechazada | el pedido y un rechazo | el pedido y un rechazo | contesta |

- **a: lo frenó el filtro.** Sin reglas anda y con reglas no, y no cambió nada más.
- **b: no lo frenó.** El pedido salió hacia `servicios`. Lo que no vuelve es la respuesta: a `copias` le falta la ruta por defecto de IPv4. `cartelera` anda, y no alcanza: prueba el camino de **otro** equipo.
- **c: no se puede saber.** Sin reglas tampoco anda, y en la salida no aparece nada, igual que en `a`. El router no reenvía IPv6. `cartelera` da la pista: tampoco anda, y tendría que andar.
- **d: no lo frenó.** El rechazo vino del servidor, porque nadie escucha en el 9000. Estas reglas no usan `reject`.

Los casos donde `cartelera` anda y que `copias` falle no prueba nada de la regla son `b` y `d`. En `b` falta la vuelta; en `d` nadie escucha.

**Con la red reparada,** calculado: `b` y `d` quedan **abiertos**; `c` sigue sin respuesta, y ahora sin reglas contesta: recién ahí se puede decir que lo frena el filtro. En `b`, la regla 3 de `forward` incluye a `copias`. En `d`, la regla 2 incluye a `invitados`.

**Punto 5.** Primero la regla. Mientras falta la ruta, el pedido no se completa; si se agrega la ruta antes, `copias` queda abierto hasta que alguien corrija la regla. Y sin ruta no se puede hacer la prueba de control, así que después de reparar hay que probar de nuevo.

**Si hiciste la parte optativa,** lo que se espera es: sin reglas, los cuatro contestan; con las tuyas, los dos de `cartelera` contestan y los dos de `copias` cortan a los cinco segundos. En las capturas del tercero, el pedido aparece en `invitados` y no en `servicios`. Puede aparecer repetido: TCP vuelve a intentar. Si no fue así, vale lo que viste: contalo.

## 5. El informe del planetario

1. **Se sostiene, para ese puerto.** `cupula` contesta a `oficina`, así que está prendida y escuchando. `tablet` llega a `entradas`, así que tiene camino hasta `servicios`. Es buena evidencia y no la completa: falta el mismo pedido sin reglas, en una red de prueba. No dice nada de otros puertos de `cupula`.
2. **No se sostiene.** El punto 3 da la razón: desde `oficina`, `cupula` tampoco contesta por IPv6. Lo que falla es la vuelta, y le falla a todos. El bloqueo no está probado.
3. **El diagnóstico es bueno y el plan abre la cúpula.** Que el pedido salga hacia `servicios` y no vuelva nada cuadra con una ruta que falta. Pero la regla 6 no dice por dónde entra: acepta también a `tablet`. Hoy lo tapa la ruta. **El lunes, desde la red del público se va a llegar por IPv6 al puerto que maneja el proyector.**
4. **No se sostiene.** Que ande desde `oficina` prueba la fila del «sí». La regla 3 de `input` no nombra una interfaz: el SSH del router está abierto también para `invitados` y para `servicios`.
5. **Las dos partes están mal.** El §4.1.1 habla de direcciones privadas en el **perímetro**. Acá las dos redes son internas; si valiera, tampoco podría pasar `oficina`. Y la regla 2 no protege nada que la política no proteja: sin ella, ese pedido no coincide con ninguna otra y lo descarta la política.

**Quién decide.** Por IPv4, `forward`, regla 2: no pasa. Por IPv6, `forward`, regla 6: **pasa**.

**Los cambios, en orden:**

| Cambio | Prueba | Qué espero |
| --- | --- | --- |
| 1. En `input`, `iifname "trabajo"` en la regla del SSH | SSH al router desde `tablet` y desde `oficina`, por las dos familias | Desde `oficina` anda, y desde `tablet` ya no. Probalo también **antes** del cambio: según las reglas, anda desde los dos. Ese es el control |
| 2. En `forward`, `iifname "trabajo"` en la regla 6 | Con lo que hay hoy, por IPv6: mirar la interfaz `servicios` mientras `tablet` lo intenta | El pedido no sale. Probalo también **antes** del cambio: según las reglas, sale. Ese es el control |
| 3. Recién entonces, la ruta de `cupula` | `cupula` por IPv6, desde `oficina` y desde `tablet` | Desde `oficina` contesta. Desde `tablet`, no |

El 1 y el 2 pueden ir en cualquier orden: según las reglas, el SSH está abierto ahora mismo, y conviene empezar por ahí. Lo que no se puede cambiar es que el 2 va **antes** que el 3. La regla 2 se puede sacar o dejar, pero no como la que protege.

**La fila que falta en el informe** es la de `invitados` al SSH del router. Tampoco hay ninguna prueba que empiece en `servicios`.

**Qué me haría cambiar de idea.** Que `sudo nft list ruleset` mostrara otras reglas. O que, con el pedido de `tablet` a `cupula` por IPv6, no se viera salir nada hacia `servicios`: entonces algo lo frena antes.

**Lo que no se puede saber.** Si alguien ya entró al router por SSH, si `cupula` pide contraseña y si tiene un filtro propio.

Calculado con `informe/`: fallan la fila 8 por IPv6 y la 9 por las dos, y pasa de más el SSH del router desde `servicios`. Con los cambios 1 y 2 la tabla se cumple, con la regla 2 o sin ella.

> **Fuente:** las citas de la parte 1, del §4.1 de [SP 800-41 Rev. 1](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-41r1.pdf), de Karen Scarfone y Paul Hoffman, NIST, de dominio público. La política, `reject` y las familias de tabla, de [nft(8)](https://manpages.debian.org/trixie/nftables/nft.8.en.html), que solo se enlaza. El resto es propio.
