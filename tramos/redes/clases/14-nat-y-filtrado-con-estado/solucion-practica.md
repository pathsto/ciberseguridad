# Solución: qué entra y qué no

Comparala con lo tuyo después de escribirlo. Lo que dice «calculado» salió de `filtro.py`. Las órdenes de la parte optativa **no se corrieron**, y ninguna regla se cargó en un equipo.

## 1. La traducción en la fuente

| | Origen | Destino |
| --- | --- | --- |
| Ida, adentro | `10.0.0.10:3017` | `138.76.29.7:23` |
| Ida, afuera | `138.76.28.4:1024` | `138.76.29.7:23` |
| Vuelta, afuera | `138.76.29.7:23` | `138.76.28.4:1024` |
| Vuelta, adentro | `138.76.29.7:23` | `10.0.0.10:3017` |

A la ida cambia el origen; a la vuelta, el destino. El equipo usó el puerto 3017 y el router le asignó el 1024. Para un `ping` se usa el identificador de la consulta. Lo que empieza afuera se toma como dirigido **al router**, salvo que el puerto esté asignado de forma fija a un equipo de adentro.

**Punto 3.** Es una consecuencia. El RFC describe cómo se arma la correspondencia cuando sale el primer paquete; sin ese paquete no hay correspondencia. La excepción lo confirma: para dejar entrar algo se agrega una correspondencia fija, no se levanta una prohibición.

## 2. Dos capturas del mismo rato

| Adentro | Afuera | Qué cambió |
| --- | --- | --- |
| d1 | f1 | dirección de origen; el puerto quedó igual |
| d2 | f2 | dirección de destino |
| d3 | f3 | dirección y puerto de origen: 51000 pasó a 1024 |
| d4 | f4 | dirección y puerto de destino |
| d5 | f5 | dirección de origen |
| d6 | f6 | dirección de destino, por la regla fija |
| d7 | f7 | dirección de destino |
| d8 | f8 | dirección de origen |
| d9 | f10 | dirección de origen |

La tabla que sale de ahí:

| Protocolo | Adentro | Afuera | Con quién habla | Empezó |
| --- | --- | --- | --- | --- |
| TCP | `192.168.30.20:51000` | `203.0.113.5:51000` | `198.51.100.7:443` | adentro |
| TCP | `192.168.30.21:51000` | `203.0.113.5:1024` | `198.51.100.7:443` | adentro |
| UDP | `192.168.30.21:40500` | `203.0.113.5:40500` | `198.51.100.9:53` | adentro |
| TCP | `192.168.30.80:443` | `203.0.113.5:443` | `198.51.100.44:39000` | afuera |

**Sin pareja:** `f9` y `f11`. `f9` viene del servidor de nombres, pero al puerto 40501, y la entrada es del 40500: un número de diferencia y ya no es una respuesta. `f11` va al 8080, y la regla fija es solo para el 443. Las dos quedaron dirigidas al router.

**`f3`:** la tableta usó el mismo puerto que la caja, contra el mismo puerto del mismo servidor, y el 51000 de afuera ya estaba ocupado para esa conversación. El programa toma el primero libre desde el 1024; Linux elige uno al azar. Con `fuera.txt` sola no se puede saber qué equipo mandó `f1`: dice `203.0.113.5`.

**Las dos entradas de más** son `f9` y `f11`. El router las anota porque las recibió, pero la ida y la vuelta tienen la misma dirección suya: no hay traducción. En la tabla dicen «todavía sin respuesta».

**Sin entrada.** El primero va a `203.0.113.5:5432`: lo recibe el router y no llega a nadie de adentro. El segundo llega por el cable de afuera con destino `192.168.30.20:5432` y **pasa**. No hay nada que traducir, el router sabe llegar y nadie le dijo que no. Entonces: que lo de afuera no llegue adentro depende de a qué dirección venga escrito, no de una decisión. NAT esconde a quién escribirle; no frena a quien ya lo sabe y tiene cómo entregarle el paquete al router.

**Lo que esto no demuestra:** que tu router de casa haga lo mismo. Muchos traen, además de NAT, un filtro. Eso se mira en sus reglas.

## 3. Qué regla decide

Calculado con `reglas/orden.nft`:

| # | Estado | Cadena | Decide | Pasa |
| --- | --- | --- | --- | --- |
| 1 | `new` | forward | 5 | sí |
| 2 | `established` | forward | 4 | sí |
| 3 | `new` | forward | 2 | sí |
| 4 | `new` | forward | 3 | no |
| 5 | `new` | forward | 6 | sí |
| 6 | `established` | forward | 4 | sí |
| 7 | `new` | forward | 6 | sí |
| 8 | `invalid` | input | política | no |
| 9 | `new` | forward | 7 | sí |
| 10 | `new` | input | 2 | sí |

El 8 es el que más engaña. Parece la respuesta del 2, y viene de `198.51.100.8`, no de `.7`. No corresponde a ninguna entrada, así que no se traduce y sigue dirigido al router: lo mira `input`, no `forward`. La regla 1 de `forward` ni lo ve.

- **Si se intercambian la 2 y la 3**, la tableta no abre nada nuevo: la regla que descarta coincide primero. En la lista solo cambia el resultado del paquete 3.
- **La regla 6 abre más que el catálogo**, y lo muestra el 7: entra a la caja por el 443. Falta `ip daddr 192.168.30.80`. Si además hay IPv6 y esta tabla es `inet`, la 6 abre el 443 de **todos** los equipos.

**La ronda** cambia cada vez. Si te equivocaste, fijate en el estado que muestra el comprobador. Un error común es dar por anotada una conversación que otra regla no dejó empezar.

## 4. Permitir solo lo previsto

**`solo-ipv4.nft`:** los dos paquetes de IPv4 los descarta la política. Los seis de IPv6 pasan, y en todos el programa dice lo mismo: no hay ninguna cadena que los mire. Entre ellos están el SSH al router y una conexión de afuera a un equipo de adentro. Los de vecinos también pasan, pero nadie los permitió: pasa todo.

Una solución. Los 48 casos dan bien con el programa; `nft` no la vio:

```text
table inet filtro {
    chain input {
        type filter hook input priority filter; policy drop;            # fila 6
        iifname "lo" accept                                              # el router consigo mismo
        ct state established,related accept                              # filas 3 y 5
        icmpv6 type { nd-router-solicit, nd-router-advert, nd-neighbor-solicit, nd-neighbor-advert } accept   # fila 4
        iifname "dentro" tcp dport 22 accept                             # fila 3
    }
    chain forward {
        type filter hook forward priority filter; policy drop;          # fila 6
        ct state established,related accept                              # respuestas de 1 y 2, y fila 5
        ct state invalid drop                                            # fila 6
        iifname "dentro" oifname "fuera" tcp dport 443 accept            # fila 1
        iifname "dentro" oifname "fuera" udp dport 53 accept             # fila 1
        iifname "fuera" ip daddr 192.168.30.80 tcp dport 443 accept      # fila 2, IPv4
        iifname "fuera" ip6 daddr 2001:db8:30::80 tcp dport 443 accept   # fila 2, IPv6
    }
}
```

Hay otras que también valen: una `table ip` y una `table ip6`, política `accept` con un `drop` al final de cada cadena, o sin la línea de `invalid`, que acá la política descarta igual.

- **`iifname "lo"`** no cumple ninguna fila y no se probó: es para que los programas del propio router se hablen entre ellos. El programa no tiene ese tráfico. Es la excepción que conviene dejar comentada.
- **El RFC 4890 pide más** que los cuatro tipos de la fila 4: en el §4.4.1 están también los mensajes de grupos (`mld-…`), los avisos de error y el `ping`. Antes de usar reglas así en una red de verdad, leé la lista completa.
- **La regla de IPv4 del catálogo** deja pasar también un paquete que llegue ya escrito a `192.168.30.80:443`. Es el mismo servicio que ya está abierto.
- **Aceptar todo `icmpv6`** en `forward`, sin descartar antes lo `invalid`, no cumple la fila 5: deja pasar avisos de conexiones que nadie abrió. En `input` pasa los casos, pero es más amplio que la fila 4. Si lo elegís ahí, tiene que ser una decisión.
- **Una regla sin puerto,** como `ip daddr 192.168.30.80 accept`, abre todo el catálogo a quien llegue por el cable de afuera. La página sigue andando y nadie te avisa.

**Sin la regla de vecinos** fallan los seis casos de la fila 4. En una red de verdad podrías no notarlo enseguida: los equipos recuerdan un rato la dirección física que ya tenían.

**Si hiciste la parte optativa,** lo que se espera es: contesta el primero y contesta el segundo; el tercero corta a los cinco segundos. Sin la regla de vecinos, después de vaciar, el segundo tampoco contesta. En las capturas, el paquete que en `fuera` va a `203.0.113.5` en `dentro` va a `192.168.30.80`. Si no fue así, vale lo que viste: contalo.

## 5. El informe de la radio

**Punto por punto.**

1. **Sostiene poco.** El intento va a `203.0.113.60:8080`. No hay una regla fija para ese puerto, así que el paquete es para el router y lo descarta la política de `input`. **Nunca se acercó a la consola.** Prueba que por ahí, por IPv4, no se abre. No prueba nada de la regla 3 de `forward` ni de IPv6.
2. **Falso.** La tabla ve los dos, pero `ip daddr` solo lo cumple un paquete de IPv4. Uno de IPv6 no coincide con ninguna regla y decide la política, que es `accept`.
3. **Cierto, y no prueba lo que hace falta.** La cabina y la consola están en la misma red: sus paquetes no cruzan el router y ninguna regla los mira.
4. **No se sigue.** El corte llegó después de cargar las reglas, y la 3 de `input` descarta los mensajes de vecinos y los pedidos de anuncio. Los equipos siguen con lo que recordaban y, cuando tienen que preguntar de nuevo, el router no contesta. Explica por qué anduvo un rato, por qué se cortó en todos y por qué IPv4 sigue. Es una hipótesis fuerte y falta comprobarla.
5. **La prueba no separa.** Sin la regla 3, esos mensajes llegan al final de la cadena y los descarta la **política**. El resultado es el mismo con la causa puesta y con la causa sacada a medias.

**La consola:** por IPv4 a `203.0.113.60:8080`, `input`, política `drop`: no entra. Por IPv6, `forward`, política `accept`: **el filtro lo deja pasar**. Mientras IPv6 está cortado puede no llegar, porque el router no encuentra a la consola. Pero nadie la cerró: si se arregla primero el corte, queda abierta para cualquiera que tenga la dirección. Por eso el cambio de `forward` va antes.

**Los cambios, en orden.** Primero lo que está abierto:

| Cambio | Prueba | Qué espero |
| --- | --- | --- |
| 1. `forward` con política `drop`, y una regla que permita a los de adentro empezar conexiones hacia afuera | Desde afuera, por IPv6: `[2001:db8:40::10]:8000` y después `[2001:db8:40::30]:8080` | El primero abre y el segundo no. Si no abre ninguno, no probé el filtro: puede que no haya camino |
| 2. En `input`, cambiar la regla 3 por una que **acepte** los de vecinos y los de anuncios | Desde la cabina, una página por IPv6 y, unos diez segundos después, `ip -6 neigh`. Todo otra vez al rato | La página abre y el router figura `REACHABLE`. Al rato vuelve a abrir |

Para el primero también sirve agregar `iifname "fuera" ip6 daddr 2001:db8:40::/64 drop` al final. Cierra la consola con menos cambios, y deja la política abierta para la próxima cosa que alguien se olvide.

La prueba del cambio 1 puede fallar por el problema del 2, porque el router tampoco encuentra a los equipos. Por eso va con el intento que tiene que andar al lado. Si no anda ninguno, hacé el 2 y volvé a probar el 1.

**Lo que el informe no menciona.** La regla 2 de `forward` no dice hacia quién: por IPv6 deja entrar al TCP 8000 de **cualquier** equipo, no solo de `aire`. Van dos, una con `ip daddr 192.168.40.10` y otra con `ip6 daddr 2001:db8:40::10`. Además, con la política `accept` está abierto por IPv6 todo lo demás de la red, no solo la consola.

**Qué me haría cambiar de idea.** Que `sudo nft list ruleset` en el router mostrara otras reglas. O que una captura en la interfaz `dentro` del router mostrara que la cabina pregunta por él y que **el router le contesta**, mientras IPv6 sigue cortado: entonces los mensajes de vecinos llegan y hay que buscar en otro lado. Ver la dirección física del router en `ip -6 neigh` no alcanza. El filtro corta lo que el router recibe, no lo que manda: la cabina puede haberla aprendido de un anuncio, y queda como `STALE`, sin confirmar.

**Lo que no se puede saber.** Si alguien ya entró a la consola, si pide contraseña, si el proveedor además tiene un problema y si hay otro filtro en el camino.

Calculado: con cualquiera de los dos arreglos de `forward` y el de `input`, `paquetes/radio.txt` da que pasan los dos oyentes, la salida de la cabina con su respuesta y los tres mensajes de vecinos, y que no pasa ninguno de los tres intentos hacia el 8080. El de la cabina a la consola no cruza el router.

> **Fuente:** los cuatro grupos y a quién va lo que empieza afuera, del §2.2 de [RFC 3022](https://www.rfc-editor.org/rfc/rfc3022.html). La lista de ICMPv6, del §4.4.1 de [RFC 4890](https://www.rfc-editor.org/rfc/rfc4890.html). La política y las familias de tabla, de [nft(8)](https://manpages.debian.org/trixie/nftables/nft.8.en.html). Que un anuncio deja la dirección como `STALE`, de [`ndisc.c`](https://github.com/torvalds/linux/blob/v6.12/net/ipv6/ndisc.c), en Linux 6.12. Todo eso solo se enlaza. El resto es propio.
