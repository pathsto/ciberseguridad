# Cuánto creerle a un registro

## Un paquete que llega antes de salir

El lugar está bien elegido y el registro está guardado. Falta saber si la hora es buena y si no falta nada.

Caso ficticio. En la sombrerería, el mismo paquete quedó anotado dos veces:

```text
en mostrador         09:31:50.000Z   SYN   10.3.1.11:40100 > 198.51.100.7:443
router, antes NAT    09:30:05.000Z   SYN   10.3.1.11:40100 > 198.51.100.7:443
```

Según esas horas, el router lo recibió 1 minuto y 45 segundos **antes** de que `mostrador` lo mandara. No puede ser: uno de los dos relojes está mal.

Las dos anotaciones dicen cuánto se separan los relojes, no cuál tiene razón. Para eso hace falta una **referencia**. El router toma la hora de servidores por **NTP** (*Network Time Protocol*), el protocolo con el que un equipo ajusta su reloj por la red. `mostrador` no lo hace. Entonces el que está mal es `mostrador`, que **adelanta** 105 segundos. A todas sus horas hay que **restarles** 105.

Dos cuidados:

- **Usá el mismo paquete**, no dos parecidos. Tienen que coincidir direcciones, puertos, flags y tamaño.
- **Un reloj mal puesto se puede seguir corriendo.** La diferencia de hoy no sirve para corregir un registro de hace un mes. Se mide cerca del momento que importa, y mejor con dos paquetes.

El arreglo es que todos los equipos tomen la hora de la misma referencia. La corrección a mano es para lo que ya quedó guardado.

## La zona no es el reloj

La `Z` del final quiere decir **UTC**, la hora de referencia, igual en todo el mundo. Un registro también puede traer la hora local con su diferencia:

| Escrito | En UTC |
| --- | --- |
| `2026-11-18T09:30:05Z` | 09:30:05 |
| `2026-11-18T06:30:05-03:00` | 09:30:05: la hora local está tres horas detrás, así que se **suman** tres |
| `2026-11-18 06:30:05` | No se sabe, hasta averiguar en qué zona estaba quien lo escribió |

Para armar una línea de tiempo se pasa todo a UTC y recién después se ordena. Si se cruza la medianoche, cambia también el día: las 22:00 del 18 en Argentina son la 01:00 del 19 en UTC.

Son dos problemas distintos. La **zona** es una manera de escribir la hora, y se convierte. El **reloj corrido** es una hora mal medida, y se corrige con una referencia. Un registro puede tener los dos.

## Lo que el sensor vio pasar y no guardó

Si llegan más paquetes de los que el sensor alcanza a procesar, algunos se pierden. `tcpdump`, el programa que captura tráfico, muestra tres contadores al terminar. Estos son inventados:

```text
940 packets captured
1000 packets received by filter
60 packets dropped by kernel
```

La última línea es la que hay que buscar: 60 paquetes se descartaron por falta de lugar en la memoria donde esperan. La captura tiene 940 y le faltan, por lo menos, esos. El manual aclara que el significado de la segunda línea cambia según el sistema.

Un **0** es una buena noticia con límites. El manual dice que, si el sistema no informa el dato, también aparece 0. Y el contador no sabe nada de lo que nunca llegó al sensor: lo que un puerto espejo sobrecargado no copió, o lo que va por otro camino.

Hay otra pista, adentro de la captura. Si se ve que un equipo confirma datos que la captura no muestra, esos datos pasaron y el sensor no los guardó. Zeek, un programa que analiza tráfico, estima así cuánto está perdiendo.

## Cuatro motivos para no ver algo

Buscás un paquete y no está. Antes de escribir «no pasó», descartá:

1. **No pasa por ese lugar.** Se mira el plano.
2. **Pasa y no se puede leer.** Va adentro de un túnel o con otra dirección.
3. **Pasó y se perdió.** Se mira el contador, y otra captura.
4. **Está a otra hora.** Se miran el reloj y la zona.

Recién si ninguno explica el hueco, «no pasó por acá en ese rato» es una frase que se sostiene.

## Para decidir sin ayuda

Caso ficticio. Un taller de vitrales tiene un sensor en su router, del lado de adentro, con hora por NTP y el contador en 0. El registro del `horno`, sin zona, dice que alguien cambió la temperatura a las 21:40. En el sensor no hay ninguna conexión con `horno` a las 21:40. El `horno` y las tres computadoras del taller están en la misma subred. «Fue desde el propio panel del horno: por la red no entró nadie», dice alguien.

Antes del chequeo, escribí qué dos motivos de la lista siguen en pie, y qué mirarías para descartar cada uno. La lectura no lo resuelve.

## Para llevarte

- Un sensor muestra lo que pasa por su lugar y se puede leer ahí. Lo demás se anota como punto ciego.
- El segundo sensor se elige por las preguntas que suma.
- Se guarda el registro más chico que contesta, por un plazo, con un para qué y con alguien que lo lee.
- Antes de decir «no pasó», revisá lugar, túnel o NAT, pérdidas y hora.

> **Fuente:** la `Z`, la diferencia con la hora local y el problema de una hora sin zona, de los §§4.2 a 4.4 del [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339.html). Los tres contadores, de [tcpdump(1)](https://www.tcpdump.org/manpages/tcpdump.1.html). Cómo estima Zeek lo que pierde, de [capture_loss.log](https://docs.zeek.org/en/master/reference/logs/capture-loss-and-reporter.html), del Proyecto Zeek. Los tres solo se enlazan. Que el espejo puede no copiar todo, del §4.2.2 de [SP 800-94](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-94.pdf), del NIST, de dominio público en Estados Unidos. Tomar la hora de una fuente precisa y anotar en UTC, del paso C de [Introduction to logging for security purposes](https://www.ncsc.gov.uk/guidance/introduction-logging-security-purposes), del NCSC, [OGL v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Cambios: paráfrasis en español. Los casos y la lista de motivos son propios.
