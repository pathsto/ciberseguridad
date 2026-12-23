# La primera regla que coincide decide

## Mirar cada paquete solo no alcanza

La `caja` tiene que poder abrir páginas. Las respuestas llegan desde el puerto 443 de servidores que no conocés de antemano, a un puerto de la `caja` que cambia cada vez. ¿Qué regla las deja entrar?

Si el filtro mira cada paquete por separado, lo único que puede decir es «dejá entrar lo que venga del puerto 443». Pero el puerto de origen lo elige quien manda. Esa regla también deja entrar una conexión **nueva** de cualquiera que use el 443 como origen, hacia cualquier puerto de adentro.

Un filtro **con estado** (*stateful*) recuerda. Usa la tabla del bloque anterior, que Linux lleva también cuando no traduce, y le pone a cada paquete un estado:

| Estado | Qué quiere decir |
| --- | --- |
| `new` | empieza una conversación, o es de una que todavía no tuvo respuesta |
| `established` | es de una conversación que ya tuvo paquetes en los dos sentidos |
| `related` | no es parte de una conversación conocida, pero está ligado a ella: por ejemplo, un aviso de ICMP que la nombra |
| `invalid` | no corresponde a ninguna que conozca: por ejemplo, un `SYN-ACK` que nadie pidió |

Con eso la regla cambia: «dejá entrar las respuestas» en lugar de «dejá entrar lo del puerto 443».

## Leer las reglas de un router

En Linux las reglas se escriben con **nftables**. Este es el filtro de la librería, en una versión corta. Es texto para leer: no se cargó en ningún equipo.

```text
table inet filtro {
    chain forward {
        type filter hook forward priority filter; policy drop;
        ct state established,related accept
        ct state invalid drop
        iifname "dentro" oifname "fuera" tcp dport 443 accept
        iifname "fuera" ip daddr 192.168.30.80 tcp dport 443 accept
    }
}
```

- **La cadena** (*chain*) `forward` ve lo que **cruza** el router. Lo que va dirigido al propio router pasa por otra, `input`. Un paquete pasa por una o por la otra.
- **La política** (*policy*), acá `drop`, es lo que se hace si ninguna regla decidió. Si no se escribe, es `accept`.
- **Cada regla** tiene condiciones y una orden. `iifname` es la interfaz por la que entra, `oifname` por la que sale, `daddr` la dirección de destino, `dport` el puerto de destino y `ct state` el estado. Tienen que cumplirse todas.

Se leen de arriba abajo. **La primera que coincide decide y las siguientes no se miran.** Es lo contrario de la tabla de rutas, donde ganaba la más específica sin importar el orden.

Eso vale dentro de una cadena. Si hay otra cadena en el mismo lugar, un `accept` de la primera no alcanza: la otra también mira el paquete. Un `drop` sí es definitivo.

## Un caso resuelto

Cinco paquetes, en este orden, con la tabla vacía al empezar. Lo calculó `filtro.py`, el programa de la práctica:

| Paquete | Estado | Decide | Pasa |
| --- | --- | --- | --- |
| la `caja` abre `198.51.100.7:443` | `new` | regla 3 | sí |
| le contesta `198.51.100.7:443` | `established` | regla 1 | sí |
| de afuera, `198.51.100.44` abre `203.0.113.5:443` | `new` | regla 4 | sí |
| le contesta el `catalogo` | `established` | regla 1 | sí |
| la `caja` abre `198.51.100.7:25` | `new` | política | no |

Mirá tres cosas:

- La segunda no necesitó una regla propia. La regla 1 vale para las respuestas de cualquier conversación que otra regla haya dejado empezar.
- La regla 4 dice `192.168.30.80` y el paquete decía `203.0.113.5`. La traducción fija se hizo **antes** de llegar a `forward`; la del origen, a la salida, se hace **después**. Por eso el filtro ve siempre las direcciones de adentro.
- Si una conversación no se dejó empezar, no queda anotada, y lo que llegue de ella no es una respuesta.

## Política por defecto

Con `drop`, la lista dice **qué se permite**. Si te olvidás de algo, algo no anda y alguien te avisa. Con `accept`, la lista dice qué se prohíbe. Si te olvidás de algo, queda abierto y nadie te avisa. Por eso se recomienda la primera: descartar todo, menos lo que se permitió a propósito.

## Para completar: la tableta

La librería deja la `tableta` (`192.168.30.21`) en el mostrador, para que la use la gente. No tiene que salir a internet. Alguien agrega esta regla **al final** de la cadena:

```text
ip saddr 192.168.30.21 drop
```

La tableta sigue abriendo páginas. Completá la última columna:

| Dónde está la regla | ¿La tableta abre una página nueva? | Por qué |
| --- | --- | --- |
| al final | sí | la regla 3 coincide antes y ya decidió |
| justo antes de la regla 3 | … | … |
| justo antes de la regla 3, con una descarga de la tableta ya empezada | la descarga … | … |

> **Fuente:** por qué hace falta recordar las conexiones, y descartar todo menos lo permitido, del §8.5.6 de [Computer Networks: A Systems Approach](https://book.systemsapproach.org/security/systems.html), de Larry Peterson y Bruce Davie, y del §2.1.2 de [SP 800-41](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-41r1.pdf), del NIST. Los estados, de [iptables-extensions(8)](https://man7.org/linux/man-pages/man8/iptables-extensions.8.html), el manual de otra herramienta, que usa los mismos estados; que un `SYN-ACK` suelto es inválido, de [`nf_conntrack_proto_tcp.c`](https://github.com/torvalds/linux/blob/v6.12/net/netfilter/nf_conntrack_proto_tcp.c), en Linux 6.12. Las cadenas, la política, qué pasa cuando hay más de una cadena y en qué momento se traduce, de [nft(8)](https://manpages.debian.org/trixie/nftables/nft.8.en.html). El caso, las reglas y las tablas son propios.
