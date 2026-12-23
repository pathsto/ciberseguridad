# Una tabla y una regla

## La caja y el plotter

Caso ficticio. Una imprenta de barrio tiene dos redes. En el mostrador, `192.168.10.0/24`, está la caja. En el taller, `192.168.20.0/24`, está el plotter, la impresora de carteles. Desde ayer la caja no puede mandarle trabajos. Alguien probó un `ping`, no tuvo respuesta y dijo: «el plotter está apagado».

Antes de creerlo hay que saber por dónde tenía que ir ese paquete. Eso no lo decide la caja sola: lo decide cada equipo del camino, en su turno, con su propia **tabla de rutas** (*routing table*).

Dos ideas para leer esas tablas:

- **El prefijo.** En `192.168.20.0/24`, el `/24` dice que los primeros 24 bits son fijos: los tres primeros números. Entran las direcciones de `192.168.20.0` a `192.168.20.255`. Cuanto más grande es el número después de la barra, menos direcciones entran: `192.168.20.128/25` es solo la mitad alta, de `.128` a `.255`.
- **La entrega.** Si el destino está en una red a la que el equipo está conectado, le manda la trama directo. Si no, se la manda a un router vecino. En ese caso la trama va dirigida al router, pero el paquete que lleva adentro sigue diciendo la dirección IP del destino final.

## Qué dice cada fila

Esta es la tabla de `r1`, uno de los routers de la imprenta. Es un ejemplo armado para la clase.

| Destino | Siguiente salto | Interfaz |
| --- | --- | --- |
| `0.0.0.0/0` | `192.168.10.254` | mostrador |
| `192.168.10.0/24` | conectada | mostrador |
| `10.0.0.0/30` | conectada | enlace |
| `192.168.20.0/24` | `10.0.0.2` | enlace |
| `192.168.20.128/25` | `192.168.10.2` | mostrador |

- **Destino** es un prefijo: a qué direcciones se aplica la fila.
- **Siguiente salto** (*next hop*) es el router vecino al que hay que darle el paquete. «Conectada» quiere decir que no hace falta ninguno: el destino está en esa misma red.
- **Interfaz** es por dónde sale.

La fila de una red conectada aparece sola cuando se le pone una dirección a la interfaz y se la activa. Las demás las agrega alguien, a mano o con un programa.

La fila `0.0.0.0/0` es la **ruta por omisión** (*default route*). Tiene cero bits fijos, así que incluye a todas las direcciones IPv4. En Linux se la ve como `default`.

## La regla: el prefijo más largo

Un destino puede entrar en varias filas. La regla es una sola: **de las filas que incluyen al destino, se usa la del prefijo más largo** (*longest match*), la que tiene más bits fijos. El orden en que están escritas no importa.

Un caso resuelto, con cuatro destinos:

| Destino | Filas que lo incluyen | Se usa | Por qué |
| --- | --- | --- | --- |
| `192.168.20.30` | `/0` y `192.168.20.0/24` | `192.168.20.0/24`, por `10.0.0.2` | 24 es más que 0. En la `/25` no entra: 30 es menor que 128 |
| `192.168.20.200` | `/0`, `192.168.20.0/24` y `192.168.20.128/25` | `192.168.20.128/25`, por `192.168.10.2` | 25 es más que 24 |
| `192.168.10.7` | `/0` y `192.168.10.0/24` | `192.168.10.0/24`, directo | Está en una red conectada |
| `198.51.100.9` | `/0` | `0.0.0.0/0`, por `192.168.10.254` | Es la única que lo incluye |

Mirá los dos primeros. Son dos direcciones de la misma red del taller y `r1` las manda por lados distintos. Una fila más específica le saca un pedazo a la más general.

El método tiene dos pasos y conviene hacerlos siempre en este orden:

1. **Marcá** todas las filas que incluyen al destino, sin elegir todavía.
2. **Elegí** la de número más grande después de la barra.

## Lo que la regla no hace

- **No prueba si la fila sirve.** Si la más larga lleva a un router apagado, el paquete va hacia ahí igual. Mientras la fila siga en la tabla, el equipo no pasa a la que le sigue.
- **No inventa un camino.** Si ninguna fila incluye al destino, no hay ruta. Si el paquete lo creó ese mismo equipo, Linux le devuelve un error al programa: `Network is unreachable`. Si venía de otro, lo descarta.
- **No desempata.** Dos filas pueden tener el mismo prefijo. Ahí decide otro dato, como la métrica (`metric`), un número de preferencia: gana el más bajo. En esta clase no hay empates.

En la tabla de `r1` no aparece la palabra «taller» ni el nombre de ningún equipo. El router no sabe si el plotter existe: solo sabe a qué vecino darle los paquetes de ese grupo de direcciones.

> **Fuente:** la regla del prefijo más largo y las tablas con siguiente salto, de los §§3.3.4 y 3.3.5 de [Computer Networks: A Systems Approach](https://book.systemsapproach.org/internetworking/basic-ip.html), de Larry Peterson y Bruce Davie, y del §5.1 de [RFC 4632](https://www.rfc-editor.org/rfc/rfc4632.html). El error que recibe el programa cuando no hay ruta y la métrica, de [ip-route(8)](https://man7.org/linux/man-pages/man8/ip-route.8.html). Todo eso solo se enlaza. El caso, las tablas y las explicaciones son propios.
