# Cada equipo decide un solo tramo

## El camino no está escrito en ningún lado

Volvamos a la imprenta, ahora con todos sus equipos y sin filas de más. Es un ejemplo armado para la clase.

```text
caja ---------- r1 ---------- r2 ---------- plotter
192.168.10.20   .10.1         10.0.0.2      192.168.20.30
                10.0.0.1      .20.1
```

La caja manda un paquete a `192.168.20.30`. Ninguna tabla dice «caja, r1, r2, plotter». Cada equipo mira **el destino**, elige una fila de **su** tabla y le pasa el paquete al siguiente:

| Equipo | Fila que usa | Le da el paquete a |
| --- | --- | --- |
| caja | `0.0.0.0/0` por `192.168.10.1` | r1 |
| r1 | `192.168.20.0/24` por `10.0.0.2` | r2 |
| r2 | `192.168.20.0/24`, conectada | plotter |

La caja no sabe que existe `r2`. Le alcanza con conocer a un vecino. Por eso el siguiente salto tiene que ser una dirección de una red a la que el equipo **ya está conectado**: la caja no puede poner `10.0.0.2`, porque no tiene cómo entregarle una trama.

## Un equipo con dos interfaces todavía no es un router

Tener dos redes conectadas no alcanza. Un equipo común, si recibe un paquete que no es para él, lo descarta. Un router lo **reenvía** (*forwarding*). En Linux es un ajuste del kernel, y viene apagado:

```sh
sysctl net.ipv4.ip_forward
```

Con 0, no reenvía; con 1, sí. Hay que separar dos fallas que desde afuera se parecen:

- a `r1` **le falta una fila** para ese destino;
- `r1` tiene la fila, pero **el reenvío está apagado**.

En los dos casos el paquete entra a `r1` y no sale. En el segundo, la tabla está perfecta: mirarla mil veces no muestra el problema. Y en los dos, `r1` puede seguir contestando un `ping` dirigido a **su** dirección, porque para eso no tiene que reenviar nada.

Con IPv6 la regla del prefijo más largo es la misma, pero la tabla es otra (`ip -6 route`) y el ajuste también: `net.ipv6.conf.all.forwarding`. Un router que reenvía IPv4 puede no reenviar IPv6.

## Preguntarle al kernel

Dos comandos para mirar sin cambiar nada:

- `ip route` muestra la tabla entera.
- `ip route get 192.168.20.200` muestra qué ruta usaría **este** equipo para ese destino.

El segundo sirve para comprobar una predicción: primero elegís la fila a mano y después comparás. No manda ningún paquete. Tampoco sabe qué va a hacer el siguiente equipo, ni si está encendido.

## Para completar: el enlace viejo

Caso ficticio. Antes de tener el enlace entre `r1` y `r2`, la imprenta usaba un router viejo, `192.168.10.2`, conectado a la red del mostrador. Quedó una fila en `r1`:

| Tabla de r1 | Siguiente salto |
| --- | --- |
| `192.168.10.0/24` | conectada |
| `10.0.0.0/30` | conectada |
| `192.168.20.0/24` | `10.0.0.2` |
| `192.168.20.128/25` | `192.168.10.2` |

El router viejo se desenchufó el lunes. El plotter es `192.168.20.30`. Hay también una guillotina en `192.168.20.150`. Completá la última columna:

| Desde la caja hacia | r1 usa | Qué pasa, y por qué |
| --- | --- | --- |
| `192.168.20.30` | `192.168.20.0/24` | Llega a r2, porque… |
| `192.168.20.150` | … | … |
| `192.168.20.127` | … | … |

Alguien propone agregarle a `r1` una segunda fila `192.168.20.0/24` «para reforzar». ¿Cambiaría algo para la guillotina? Pensalo con los dos pasos del bloque anterior: marcar y después elegir.

> **Fuente:** el envío salto a salto y el router por defecto, del §3.3.4 de [Computer Networks: A Systems Approach](https://book.systemsapproach.org/internetworking/basic-ip.html), de Larry Peterson y Bruce Davie. `ip_forward` y `conf/all/forwarding`, de la [documentación del kernel de Linux](https://docs.kernel.org/networking/ip-sysctl.html). `ip route get`, de [ip-route(8)](https://man7.org/linux/man-pages/man8/ip-route.8.html). Todo eso solo se enlaza. El caso y las tablas son propios.
