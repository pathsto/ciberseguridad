# La cabecera que dice cuánto mide

## IPv4 no mide siempre lo mismo

La cabecera de Ethernet se corta con un tamaño fijo. La de IPv4 no: puede llevar **opciones** al final, así que mide entre 20 y 60 bytes. ¿Cómo sabe quien recibe dónde termina? La cabecera lo dice en su primer byte.

Ese byte guarda dos números, uno en cada cifra. En la trama del pedido es `45`:

- `4` es la versión: IPv4.
- `5` es el **IHL** (*Internet Header Length*), lo que mide la cabecera, pero **contado en grupos de 4 bytes**. 5 × 4 = 20 bytes.

Con una sola cifra, el máximo es `f`: 15 × 4 = 60. El mínimo es 5, sin opciones, que es lo más común.

Estos son los campos que vas a usar. La segunda columna cuenta desde el principio de la cabecera IP y la tercera, desde el principio de la trama:

| Campo | En la cabecera IP | En la trama | En el pedido |
| --- | --- | --- | --- |
| Versión e IHL | 0 | 14 | `45`: IPv4, 20 bytes |
| Longitud total (*Total Length*; en el libro, *Length*) | 2 y 3 | 16 y 17 | `0066`: 102 bytes |
| Protocolo (*Protocol*) | 9 | 23 | `06`: TCP |
| Dirección de origen | 12 a 15 | 26 a 29 | `c000 020a`: 192.0.2.10 |
| Dirección de destino | 16 a 19 | 30 a 33 | `c000 0250`: 192.0.2.80 |

La tercera columna es la segunda más 14. Protocolo cumple la función que cumplía el tipo en Ethernet: anuncia lo que sigue. `06` es TCP y `11`, que en decimal es 17, es UDP.

## Un caso resuelto: hasta los datos del pedido

Seguimos con la trama de 116 bytes de la lectura anterior.

1. **IPv4 empieza en la 14**, porque Ethernet mide 14. El primer byte es `45`: IHL 5, o sea 20 bytes. 14 + 20 = **34**.
2. **En la 34 empieza TCP**, porque el protocolo es `06`. TCP también puede llevar opciones y también dice cuánto mide: está en la primera cifra de su byte 12, otra vez en grupos de 4 bytes. 34 + 12 = 46, y en la 46 hay `80`: 8 × 4 = 32 bytes. 34 + 32 = **66**.
3. **En la 66 empiezan los datos.** La fila `0x0040` arranca en 64, así que la 66 es el tercer byte de esa fila: `47`. Los tres primeros, `47 45 54`, son las letras `GET`.

De TCP, en esta clase, solo importa dónde empieza y dónde termina. Lo demás de su cabecera no hace falta.

UDP, el otro protocolo de transporte, es más simple: su cabecera mide **siempre 8 bytes**.

| Cabecera | Cómo se justifica dónde termina |
| --- | --- |
| Ethernet | Tamaño fijo: 14 |
| IPv4 | Campo: IHL × 4 |
| TCP | Campo: primera cifra de su byte 12 × 4 |
| UDP | Tamaño fijo: 8 |

Una condición: esto vale si el paquete viaja entero. IPv4 puede partir uno grande en fragmentos, y solo el primero trae la cabecera de transporte. Las tramas de esta clase llevan paquetes enteros.

## Para completar: la trama 2

Caso ficticio. Otro programa del mostrador pregunta por los tornillos, esta vez con UDP. También la armó el programa de la clase, y mide 66 bytes:

```text
0x0000:  0000 5e00 5350 0000 5e00 530a 0800 4600
0x0010:  0034 0066 4000 4011 20f4 c000 020a c000
0x0020:  0250 9404 0000 c4f4 c6d4 001c 23fa 7374
0x0030:  6f63 6b20 6465 2074 6f72 6e69 6c6c 6f73
0x0040:  3f0a
```

Completá la columna del medio y, sobre todo, la de la derecha:

| Parte | Empieza en | Por qué termina donde termina |
| --- | --- | --- |
| Ethernet | 0 | Tamaño fijo: 14 |
| IPv4 | 14 | … |
| UDP | … | … |
| Datos | … | Lo ves en la lectura que sigue |

Lleva una opción de IP, para que haya que mirar el IHL. En esta clase aparecen a propósito mucho más que en una red corriente: en 3 de las 9 tramas y en al menos una de cada ronda. En una red casi no se usan, y ahí está el riesgo: quien se acostumbra a sumar 20 acierta casi siempre y, el día que hay una opción, lee otra cosa **sin que nada le avise**. El chequeo te pide esas posiciones.

> **Fuente:** los campos de IPv4, que HLen cuenta grupos de 4 bytes, que sin opciones son 20 y que las opciones se usan poco, de «Packet Format», §3.3.2 de [Computer Networks: A Systems Approach](https://book.systemsapproach.org/internetworking/basic-ip.html), que llama HLen al IHL; ahí están también los números 6 y 17 y los fragmentos. El campo que dice cuánto mide la cabecera de TCP, de su [§5.2.2](https://book.systemsapproach.org/e2e/tcp.html) y del [RFC 9293](https://www.rfc-editor.org/rfc/rfc9293.html), §3.1. Los 8 bytes de UDP, del [RFC 768](https://www.rfc-editor.org/rfc/rfc768.html). Todo está en inglés y solo se enlaza. Las tramas, las tablas y las cuentas son propias.
