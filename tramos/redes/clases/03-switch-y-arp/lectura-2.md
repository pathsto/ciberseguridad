# ARP: a quién se le entrega ahora

## Falta una dirección

`edicion` quiere mandarle una foto a la impresora. Sabe su IP, `192.168.30.30`. Para armar la trama necesita otra cosa: la dirección Ethernet de destino.

La averigua con **ARP** (*Address Resolution Protocol*). Son dos mensajes, y viajan de manera distinta:

1. **La pregunta va a todos.** `edicion` manda un broadcast: «¿quién tiene `192.168.30.30`? Contestale a `192.168.30.20`». No puede mandarla solo a la impresora, porque su dirección Ethernet es justo lo que no sabe.
2. **La respuesta va a uno.** La pregunta les llega a todos, pero contesta solo quien tiene esa IP. Y como la pregunta traía la dirección Ethernet de `edicion`, la respuesta va directo a ella.

`edicion` guarda la pareja en su **tabla de vecinos**, también llamada tabla ARP, y recién entonces manda el paquete. La próxima vez no pregunta.

La impresora también guarda la pareja de `edicion`: le hablaron a ella, así que es probable que tenga que contestar. `notebook` y `router` escucharon la misma pregunta. Si ya tenían a `edicion`, actualizan la entrada; si no, no agregan nada.

Mirá qué ve cada uno. Quien captura en `notebook` ve la pregunta y **no ve la respuesta**: el switch ya sabía en qué puerto estaba `edicion`.

## Por quién se pregunta

ARP sirve dentro de una red local. Un broadcast no cruza el router. Entonces, antes de preguntar, el equipo decide a quién le va a entregar el paquete:

- Si el destino **está en su red**, se lo entrega directo. Pregunta por la IP del destino.
- Si el destino **está en otra red**, se lo entrega a su router. Pregunta por la IP **del router**.

Para saber si está en su red usa su **prefijo**. `edicion` tiene `192.168.30.20/24`: el `/24` dice que los tres primeros números son la red. `192.168.30.30` empieza igual, así que está adentro. `198.51.100.7` no.

Un caso resuelto. `edicion` tiene como **default gateway**, su router por defecto, a `192.168.30.1`. Así quedan las tramas que llevan sus paquetes:

| Destino final | Pregunta por | Ethernet de destino | IP de destino |
| --- | --- | --- | --- |
| `192.168.30.30`, la impresora | `192.168.30.30` | `impresora` | `192.168.30.30` |
| `198.51.100.7`, un servidor de otra red | `192.168.30.1` | **`router`** | **`198.51.100.7`** |

La segunda fila es el centro de la clase. La trama va al router y el paquete, al servidor. No es una contradicción: **la dirección Ethernet dice a quién se le entrega ahora, y la IP, a dónde tiene que llegar al final.** El router saca el paquete, tira esa trama y arma otra para el tramo que sigue.

`edicion` nunca pregunta por `198.51.100.7`, y nunca va a saber su dirección Ethernet. No la necesita.

## Cuando nadie contesta

Si nadie tiene la IP buscada, no hay un «no existe». Hay silencio. El equipo insiste unas pocas veces y se rinde. En Linux, `ip neigh` muestra la entrada como `INCOMPLETE` mientras espera y como `FAILED` cuando se rindió. El paquete IP nunca salió: no había a quién dirigir la trama.

Ese silencio puede querer decir que el equipo está apagado o que nadie usa esa IP. Hay una tercera posibilidad, más tramposa: que se esté preguntando por alguien que está en **otra** red, y que no podía escuchar.

## Para completar: el prefijo equivocado

Caso ficticio. En el estudio, alguien configuró `notebook` con `192.168.30.40/16`. Con `/16`, solo los **dos** primeros números son la red. El router es `192.168.30.1`. En otra sala, detrás de ese router, está el servidor `192.168.77.5`. La primera fila está hecha. Completá la segunda en papel, y escribí **por qué**:

| Decide | Su prefijo | ¿`192.168.77.5` está en su red? | Pregunta por | ¿Quién contesta? |
| --- | --- | --- | --- | --- |
| `edicion` | /24 | No: 30 no es 77 | `192.168.30.1` | `router` |
| `notebook` | /16 | … | … | … |

> **Fuente:** la pregunta por broadcast, la respuesta a quien preguntó, quién guarda qué y que un equipo pregunta por el router cuando el destino está afuera, de §3.3.6 de [Computer Networks: A Systems Approach](https://book.systemsapproach.org/internetworking/basic-ip.html), de Larry Peterson y Bruce Davie, y de «Packet Generation» y «Packet Reception» del [RFC 826](https://www.rfc-editor.org/rfc/rfc826.html). Los estados de una entrada, de [ip-neighbour(8)](https://man7.org/linux/man-pages/man8/ip-neighbour.8.html). Todo eso solo se enlaza. Algunos routers pueden contestar por equipos de otra red (*proxy ARP*): en esta clase ninguno lo hace. Los casos y las tablas son propios.
