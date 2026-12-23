# Cada capa agrega su cabecera

## Un pedido de 50 bytes, una trama de 116

Caso ficticio. En la ferretería de Marta, la computadora del mostrador, `192.0.2.10`, le pide la lista de precios a `192.0.2.80`, el servidor. El programa escribe esto:

```text
GET /lista.txt HTTP/1.1
Host: ferreteria.test

```

Son 50 bytes: uno por cada letra, espacio o signo, y dos por cada fin de línea. La línea vacía del final también cuenta. Pero lo que sale hacia la red mide 116. Los otros 66 los agregó el sistema en tres pasos, uno por **capa** (*layer*), y cada paso le dio su resultado al siguiente:

| Capa | Qué agrega adelante | Para qué | Bytes en este caso |
| --- | --- | --- | --- |
| Aplicación | Nada: escribe el pedido | Decir qué se quiere | 50 |
| Transporte, acá TCP | Su cabecera, con dos puertos | A qué programa va | 32 |
| IP | Su cabecera, con dos direcciones IP | A qué equipo va | 20 |
| Ethernet | Su cabecera, con dos direcciones Ethernet | A qué equipo de la red local se le entrega ahora | 14 |

50 + 32 + 20 + 14 = 116. Una **cabecera** (*header*) es un grupo de bytes con un orden fijado de antemano, que una capa escribe para la misma capa del otro equipo. Envolver el mensaje así, una y otra vez, se llama **encapsular** (*encapsulation*, en el libro que vas a leer). Quien recibe lo desarma al revés: cada capa lee su cabecera, la saca y entrega el resto a la de arriba. Al servidor web le llegan los 50 bytes del pedido y ninguna cabecera de las otras.

Dos nombres para no mezclar: la **trama** (*frame*) es todo, desde la cabecera de Ethernet; el **paquete** (*packet*) es lo que empieza en la cabecera IP.

## Cómo se lee una captura

Una **captura** es una copia de las tramas que vio un equipo, guardada en un archivo. Esta trama no se capturó: la armó [un programa de esta clase](https://github.com/pathsto/ciberseguridad/tree/main/tramos/redes/labs/01-bytes-que-viajan), byte por byte y con sus longitudes y checksums calculados. Un **checksum** es una cuenta que se manda junto con los bytes, para que quien los recibe pueda notar si cambiaron. La forma de mostrarla es la de `tcpdump -xx`, un comando que lee capturas:

```text
0x0000:  0000 5e00 5350 0000 5e00 530a 0800 4500
0x0010:  0066 0065 4000 4006 b5d2 c000 020a c000
0x0020:  0250 c488 0050 0000 03e8 0000 1388 8018
0x0030:  01f6 f847 0000 0101 080a 0001 1171 0001
0x0040:  6379 4745 5420 2f6c 6973 7461 2e74 7874
0x0050:  2048 5454 502f 312e 310d 0a48 6f73 743a
0x0060:  2066 6572 7265 7465 7269 612e 7465 7374
0x0070:  0d0a 0d0a
```

Con tres reglas alcanza:

1. **Dos cifras son un byte.** Están en hexadecimal, que tiene dieciséis cifras: de `0` a `9`, y de `a` (10) a `f` (15). La primera cifra vale por 16: `45` es 4 × 16 + 5 = 69. Cada grupo de cuatro cifras son **dos** bytes, y cada fila completa, 16.
2. **Las posiciones se cuentan desde 0.** El número de la izquierda es la posición del primer byte de la fila, también en hexadecimal: `0x0010` es 16, `0x0020` es 32, `0x0030` es 48 y `0x0040` es 64.
3. **Un número puede ocupar dos bytes.** El primero vale por 256: `0066` es 0 × 256 + 102 = 102, y `0134` sería 1 × 256 + 52 = 308.

Contar desde 0 tiene una ventaja: **donde empieza una parte, más lo que mide, es donde empieza la siguiente**. Si algo empieza en 0 y mide 14, ocupa de la 0 a la 13, y lo que sigue empieza en la 14. No hace falta sumar ni restar 1.

## Un caso resuelto: la cabecera de Ethernet

Para separar una cabecera hacen falta dos respuestas: **dónde termina** y **qué viene después**. No alcanza con «se nota»: cada límite se justifica con un **tamaño fijo** o con un **campo de longitud**. Un **campo** es un lugar de la cabecera con un significado acordado.

La de Ethernet es de tamaño fijo, 14 bytes:

| Posiciones | Bytes | Campo |
| --- | --- | --- |
| 0 a 5 | `00 00 5e 00 53 50` | Dirección Ethernet de destino, la del servidor |
| 6 a 11 | `00 00 5e 00 53 0a` | Dirección Ethernet de origen, la del mostrador |
| 12 y 13 | `08 00` | Tipo (*type*): qué hay adentro |

- **Dónde termina:** en la 13, porque siempre son 6 + 6 + 2. Lo que sigue empieza en la 14.
- **Qué viene después:** lo dice el tipo. `0800` es IPv4. Con `86dd` sería IPv6, y con `0806`, ARP, otro protocolo de la red local.

Fijate en que el destino va primero. Y en que el byte de la posición 14, `45`, no dice «soy IPv4»: eso lo dijo la cabecera de afuera. **Cada cabecera anuncia la que sigue.**

Dos límites de esta cuenta. Ethernet también agrega 4 bytes de control al final de la trama, pero en general no aparecen en las capturas. Y si el tipo es `8100`, hay 4 bytes más antes de lo que sigue: es una etiqueta que separa redes dentro de un mismo switch. En esta clase no hay ninguna.

> **Fuente:** la idea de encapsular y el dato que dice a quién entregar lo de adentro, de §§1.3.2 y 1.3.3 de [Computer Networks: A Systems Approach](https://book.systemsapproach.org/foundation/architecture.html), y el formato de la trama, de su [§2.6.2](https://book.systemsapproach.org/direct/ethernet.html), de Larry Peterson y Bruce Davie; en inglés y solo como enlace. Los valores del tipo, del registro [IEEE 802 Numbers](https://www.iana.org/assignments/ieee-802-numbers/ieee-802-numbers.xhtml) de IANA. Que los 4 bytes de control no suelen verse, de la página [Ethernet](https://wiki.wireshark.org/Ethernet) de la wiki de Wireshark, solo como enlace. Las direcciones están reservadas para ejemplos: las IP, en el [registro de IANA](https://www.iana.org/assignments/iana-ipv4-special-registry/iana-ipv4-special-registry.xhtml), y las de Ethernet, en el [RFC 9542](https://www.rfc-editor.org/rfc/rfc9542.html), §2.1.4. El caso, la trama y las tablas son propios.
