# Quién avisa, a quién y qué dice

## La recepción y las placas

Caso ficticio. Una clínica veterinaria tiene dos redes unidas por dos routers. En una está la computadora de `recepcion`. En la otra está `placas`, el servidor que guarda las radiografías.

```text
recepcion ---------- r1 ------------ r2 ---------- placas
192.168.50.20        .50.1           10.5.0.2      192.168.60.30
                     10.5.0.1        .60.1
```

`recepcion` manda todo lo que no es de su red a `r1`. `r1` tiene una fila para `192.168.60.0/24`, hacia `r2`, y ninguna ruta por defecto. `r2` tiene una fila para volver a `192.168.50.0/24`. Una idea de las tablas de rutas que hace falta: cada equipo elige solo el siguiente salto, y la respuesta hace su propio viaje.

IP no promete que un paquete llegue. Cuando un equipo descarta uno, puede avisar con otro protocolo: **ICMP** (*Internet Control Message Protocol*). También es ICMP el `ping`, que manda un pedido (*echo request*) y espera una respuesta (*echo reply*).

De cada aviso conviene leer tres cosas:

- **Quién lo manda:** el equipo que no pudo seguir. Su dirección es el origen del aviso.
- **A quién:** al origen del paquete descartado. Nadie más tiene por qué enterarse, tampoco el destino.
- **Qué dice:** un **tipo** y un **código**. Trae además el comienzo del paquete descartado, para que quien lo mandó sepa de cuál se habla.

## Cuatro fallas, cuatro avisos

`recepcion` manda cuatro paquetes y ninguno llega:

| Qué manda | Quién lo nota, y cómo | Qué dice el aviso | Tipo y código |
| --- | --- | --- | --- |
| A `192.168.70.9` | `r1`: ninguna fila incluye a ese destino | *Net unreachable*: no hay ruta | 3 y 0 |
| A `192.168.60.99` | `r2`: está conectado a esa red, pregunta por la dirección y nadie contesta | *Host unreachable*: falta el equipo | 3 y 1 |
| A `placas`, con TTL 2 | `r2`: el TTL se agota ahí | *Time exceeded*: se agotó el TTL | 11 y 0 |
| A `placas`, 1428 bytes que no se pueden partir | `r1`: el enlace que sigue admite 1400 | *Fragmentation needed*: no entra | 3 y 4 |

Los cuatro avisos van a `recepcion`. La cuarta falla es la de la próxima lectura. Veamos las otras tres.

## Sin ruta no es lo mismo que ausente

Las dos primeras se confunden porque las dos dicen *unreachable*. Pasan en momentos distintos:

- **Sin ruta.** `r1` busca una fila y no encuentra. No sabe a quién darle el paquete. Se arregla en **una tabla**, la de quien avisó, si es que esa red existe.
- **Ausente.** `r2` sí encontró la fila: es su red conectada. Para entregar una trama pregunta en esa red quién tiene `192.168.60.99`. Esa pregunta se llama **ARP**. Nadie contesta. La tabla está bien: hay que mirar **del lado del destino** si el equipo está encendido, conectado y con esa dirección.

El aviso dice qué notó ese equipo, no la causa. Un *host unreachable* también puede salir de un router del medio, si el que no contesta es el próximo router.

¿Y si el equipo que falta está en la propia red? `recepcion` le manda a `192.168.50.99`. No interviene ningún router: es `recepcion` la que pregunta y no tiene respuesta. El error se lo da **su propio sistema**. `ping` lo escribe con las mismas palabras, *Destination Host Unreachable*, pero la dirección que figura como remitente es la suya. Lo mismo pasa si a ella le falta la ruta: el error es inmediato y no sale nada. Por eso lo primero que se lee es **quién** avisó.

## TTL: cuántos routers más

Todo paquete IPv4 lleva un número, el **TTL** (*Time to Live*). Linux lo empieza en 64, salvo que se cambie. Cada router que lo reenvía le resta uno. Si llega a cero, lo descarta y avisa. En IPv6 el campo se llama *Hop Limit* y funciona igual.

El caso resuelto, de `recepcion` a `placas`:

| Sale con | `r1` | `r2` | Resultado |
| --- | --- | --- | --- |
| TTL 1 | 1 − 1 = 0 | — | Avisa `r1` |
| TTL 2 | 2 − 1 = 1, lo pasa | 1 − 1 = 0 | Avisa `r2` |
| TTL 3 | 3 − 1 = 2, lo pasa | 2 − 1 = 1, lo pasa | Llega: `placas` lo recibe y no resta, porque no lo reenvía |

¿Para qué sirve? Si dos routers se señalan uno al otro, un paquete daría vueltas entre los dos para siempre. El TTL lo corta. Por eso, si un paquete que salió con 64 vuelve con un *time exceeded*, no alcanza con pensar «el destino está lejos»: conviene buscar primero un bucle.

> **Fuente:** los tipos, los códigos, a quién va el aviso y qué copia trae, de «Destination Unreachable Message» y «Time Exceeded Message», en [RFC 792](https://www.rfc-editor.org/rfc/rfc792.html). Cuándo un router dice que falta la red y cuándo el equipo, y que cada uno resta al menos uno del TTL, de los §§5.2.7.1 y 5.3.1 de [RFC 1812](https://www.rfc-editor.org/rfc/rfc1812.html). El valor 64, de `ip_default_ttl` en la [documentación del kernel de Linux](https://docs.kernel.org/networking/ip-sysctl.html). *Hop Limit*, del §3 de [RFC 8200](https://www.rfc-editor.org/rfc/rfc8200.html). El texto de `ping`, de su [código](https://github.com/iputils/iputils/blob/20250605/ping/ping.c). Todo eso solo se enlaza. El caso y las tablas son propios.
