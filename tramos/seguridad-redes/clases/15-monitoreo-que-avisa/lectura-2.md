# Seguir un pedido y ver dónde se corta (8 min)

Para cada paso hay un lugar donde mirar. La pregunta siempre es la misma: **¿el pedido está acá?**

| Paso | Dónde se mira |
| --- | --- |
| Filtro | Lo que vio quien pidió y el registro del servidor |
| Sensor | La captura: `tcpdump -nn -r captura.pcap` |
| Regla | Suricata otra vez, a mano, sobre esa misma captura y con una carpeta nueva |
| Registro | El `eve.json` **que lee el script**: si tiene la alerta y de qué hora es su último renglón |
| Aviso | La lista de avisos |

El tercero merece una explicación. Si corrés Suricata a mano y avisa, la regla está bien y el problema viene después. Si tampoco avisa, está en la regla o en cómo Suricata leyó la captura. Es **repetir un solo paso** con una entrada conocida.

## La marca de cada ronda

`eve.json` crece: si Suricata escribe dos veces en la misma carpeta, las alertas nuevas quedan debajo de las viejas. Un script que busque «¿hay una alerta de prueba?» va a encontrar la de ayer y decir que hoy está todo bien.

Por eso cada prueba lleva una **marca** que no se repite: `/prueba-del-sensor?ronda=41`, después `ronda=42`. El script busca la de esta ronda. Las otras no cuentan.

## Un caso para completar

**Caso ficticio.** Una fábrica de dedales manda dos pruebas en la ronda 42, una por zona. No llegó ningún aviso.

| | Prueba de `estampado` | Prueba de `ventas` |
| --- | --- | --- |
| Quien pidió | 200 | 200 |
| Registro del servidor | está, 15:00:02 | está, 15:00:03 |
| Captura | no está | está, 15:00:03 |
| Suricata a mano | ninguna alerta | una alerta, `ronda=42` |
| `eve.json` que lee el script | sin alerta de `estampado` | última alerta: `ronda=41`, de las 14:00 |
| Avisos | nada | nada |
| **Se cortó en** | **el sensor** | ______ |

En la primera columna, el pedido llegó al servidor y no a la captura. Completá la segunda y escribí qué dos renglones comparaste.

Fijate que son **dos** fallas. Arreglar la primera no hace llegar el aviso de `ventas`.

## Los paquetes que se pierden

El sensor puede estar en su lugar y aun así perder paquetes. Si el programa que captura no los retira a tiempo, el **kernel**, el núcleo del sistema operativo, se queda sin lugar y descarta los nuevos. `tcpdump` cuenta esos descartes al terminar: `packets dropped by kernel`.

Suricata también puede capturar por su cuenta. En ese caso los cuenta en `stats.log` como `capture.kernel_drops`. Su documentación recomienda que quede por debajo del 1 % de `capture.kernel_packets`, porque perder mucho da menos eventos y menos alertas. En esta clase captura `tcpdump`, así que se mira el contador de `tcpdump`.

Dos cuidados al leerlo:

- **Poco no es nada.** Con 0,5 % de pérdida, uno de los paquetes perdidos puede ser el que buscabas. El número dice cuánto falta, no qué falta.
- **Cero no es todo.** Ese contador no sabe de lo que descartó la placa de red, ni de lo que nunca pasó por esa interfaz.

> **Solo consulta:** [Performance Analysis](https://docs.suricata.io/en/suricata-7.0.10/performance/analysis.html), §11.11.2, y [Statistics](https://docs.suricata.io/en/suricata-7.0.10/performance/statistics.html), §§11.6.1.1 y 11.6.2, de la documentación de Suricata 7.0.10, y [tcpdump(1)](https://www.tcpdump.org/manpages/tcpdump.1.html), en inglés: qué cuenta cada número. Paráfrasis; los casos son propios.
